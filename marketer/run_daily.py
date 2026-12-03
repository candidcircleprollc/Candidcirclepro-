"""One daily run: find places, post to your channels, pitch approved contacts, email the report.

  python -m marketer.run_daily              normal run
  python -m marketer.run_daily --dry-run    write the posts but do not send anything
"""
import argparse
import datetime as dt
import random
import sys

from . import discover, pitch, report, post as poster
from .common import (append_line, iso, load_approvals, load_catalog, load_config, read_json, read_lines, sha,
                     write_json, now, DATA)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-discover", action="store_true")
    ap.add_argument("--no-email", action="store_true")
    args = ap.parse_args()

    cfg, catalog = load_config(), load_catalog()
    author = catalog["author"]
    today = now().date()
    day = today.isoformat()
    day_index = today.toordinal()
    errors, today_posts, new_opps = [], [], []
    log = lambda m: print(m, flush=True)

    # 1. Find new places
    if not args.no_discover:
        try:
            new_opps, errs = discover.run(cfg, catalog, day_index, log)
            errors += errs
        except Exception as e:
            errors.append(f"discovery failed: {type(e).__name__}: {e}")

    # 2. Post to your own channels
    history = read_lines("posts.jsonl")
    sellable = [i for i in catalog["items"] if not i.get("sample")]
    channels = poster.active_channels(cfg)
    rng = random.Random(day_index)
    for ch in channels:
        plat = ch.name
        done_today = [p for p in history if p["platform"] == plat and p["ts"].startswith(day) and p["kind"] == "post"]
        if len(done_today) >= cfg["limits"]["posts_per_channel_per_day"]:
            continue
        cutoff = (now() - dt.timedelta(days=cfg["limits"]["repost_cooldown_days"])).strftime("%Y-%m-%dT%H:%M:%SZ")
        last = {}
        for p in history:
            if p["platform"] == plat and p["kind"] == "post":
                last[p["item_id"]] = max(last.get(p["item_id"], ""), p["ts"])
        eligible = [i for i in sellable if last.get(i["id"], "") < cutoff]
        if not eligible:
            errors.append(f"{plat}: every title is inside the {cfg['limits']['repost_cooldown_days']}-day cooldown, nothing posted")
            continue
        item = min(eligible, key=lambda i: last.get(i["id"], ""))
        text = None
        if cfg.get("use_claude"):
            text = pitch.compose_with_claude(item, cfg["store_url"], plat, author, cfg["claude_model"])
        text = text or pitch.compose(item, cfg["store_url"], plat, author, rng)
        if any(p["platform"] == plat and p["text_sha"] == sha(text) for p in history):
            text = pitch.compose(item, cfg["store_url"], plat, author, random.Random(day_index + 1))
        if args.dry_run:
            log(f"[dry-run] {plat} would post: {text}")
            today_posts.append({"ts": iso(), "kind": "post", "platform": plat, "channel": "(dry run)", "item_id": item["id"],
                                "text": text, "text_sha": sha(text), "post_id": "-", "url": "", "verified": False,
                                "detail": "dry run"})
            continue
        try:
            res = ch.post(text)
            rec = {"ts": iso(), "kind": "post", "platform": plat, "channel": res["channel"], "item_id": item["id"],
                   "text": text, "text_sha": sha(text), "post_id": res["id"], "url": res["url"],
                   "verified": res["verified"], "detail": res["detail"]}
            append_line("posts.jsonl", rec)
            history.append(rec)
            today_posts.append(rec)
            log(f"posted to {plat}: {res['url']}")
        except Exception as e:
            errors.append(f"{plat}: post failed ({type(e).__name__}: {str(e)[:120]})")

    # 3. Pitch emails, only to contacts you approved
    opps = read_json("opportunities.json", {})
    items_by_id = {i["id"]: i for i in catalog["items"]}
    sent_today = 0
    for a in load_approvals():
        oid, iid, to = a.get("id"), a.get("item"), a.get("email")
        if not (oid in opps and iid in items_by_id and to):
            continue
        if any(p["kind"] == "outreach" and p["channel"] == to and p["item_id"] == iid for p in history):
            continue
        if sent_today >= cfg["limits"]["outreach_emails_per_day"]:
            break
        subject, body = pitch.pitch_email(items_by_id[iid], opps[oid], cfg["store_url"], author, cfg["outreach_footer"])
        if args.dry_run:
            log(f"[dry-run] would email {to}: {subject}")
            continue
        try:
            mid = report.send_pitch(cfg, to, subject, body)
            rec = {"ts": iso(), "kind": "outreach", "platform": "email", "channel": to, "item_id": iid, "text": body,
                   "text_sha": sha(body), "post_id": mid, "url": "", "verified": True,
                   "detail": "SMTP accepted the message; a copy was Bcc'd to the report address"}
            append_line("posts.jsonl", rec)
            history.append(rec)
            today_posts.append(rec)
            opps[oid]["status"] = "pitched"
            sent_today += 1
        except Exception as e:
            errors.append(f"pitch to {to} failed ({type(e).__name__})")
    write_json("opportunities.json", opps)

    # 4. Optional screenshots as extra proof
    attachments = []
    if cfg.get("screenshots") and not args.dry_run:
        try:
            from .screenshot import capture
            for p in today_posts:
                if p["url"] and p["platform"] in ("bluesky", "mastodon"):
                    png = capture(p["url"], DATA / "proof" / day / f"{p['platform']}-{sha(p['post_id'])[:8]}.png")
                    if png:
                        attachments.append((png.name, png.read_bytes(), "image/png"))
        except Exception as e:
            errors.append(f"screenshots failed: {type(e).__name__}")

    # 5. Report
    pending = [o for o in opps.values() if o["status"] == "new"][-10:]
    shown = today_posts if args.dry_run else [p for p in history if p["ts"].startswith(day)]
    subject, text, html_body = report.build(day, args.dry_run, shown, history, new_opps, len(opps), pending, errors,
                                            [c.name for c in channels], cfg["store_url"])
    attachments.append(("ledger.csv", report.ledger_csv(history).encode("utf-8"), "text/csv"))
    report.save(day, text, html_body)
    write_json("last_run.json", {"day": day, "posts": len(today_posts), "errors": errors})
    print(text)
    if args.dry_run or args.no_email:
        print("\n(report not emailed)")
        return 0
    try:
        ok, msg = report.send(cfg, subject, text, html_body, attachments)
        print(msg)
    except Exception as e:
        print(f"email failed: {type(e).__name__}: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
