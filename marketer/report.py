"""Builds the daily report and emails it. The report is also saved under data/reports/."""
import csv
import html
import io
import os
import smtplib
import ssl
from email.message import EmailMessage
from email.utils import make_msgid

from .common import DATA, iso


def _e(x):
    return html.escape(str(x))


def ledger_csv(posts):
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["time_utc", "kind", "platform", "channel", "item", "url", "verified", "post_id", "text_sha256"])
    for p in posts:
        w.writerow([p["ts"], p["kind"], p["platform"], p["channel"], p["item_id"], p["url"], p["verified"], p["post_id"], p["text_sha"]])
    return buf.getvalue()


def build(day, dry, today_posts, all_posts, new_opps, opps_total, pending, errors, channels_on, store_url):
    ok = sum(1 for p in today_posts if p["verified"])
    head = f"Daily marketing report {day}" + (" (DRY RUN, nothing was posted)" if dry else "")
    summary = (f"{len(today_posts)} post(s) today, {ok} verified. {len(new_opps)} new place(s) found "
               f"({opps_total} on your list in total). Channels active: {', '.join(channels_on) or 'none'}.")
    if not store_url:
        errors = list(errors) + ["STORE_URL is not set, so posts carry no link back to your store."]

    # ---- plain text ----
    t = [head, "", summary, ""]
    t.append("PROOF OF POSTS TODAY")
    if not today_posts:
        t.append("  No posts today." + (" No channel is connected yet." if not channels_on else ""))
    for p in today_posts:
        t += [f"  [{p['platform']}] {p['ts']}  verified={p['verified']} ({p.get('detail', '')})",
              f"    {p['url'] or '(no public link)'}", f"    id: {p['post_id']}  text sha256: {p['text_sha'][:16]}",
              f"    \"{p['text']}\"", ""]
    t.append("NEW PLACES FOUND")
    for o in new_opps[:15]:
        t.append(f"  {o['id']}  {o['category']:<14} {o['region']:<6} {o['domain']}  {o['contact_link'] or o['url']}")
    if not new_opps:
        t.append("  None today.")
    if pending:
        t += ["", "WAITING FOR YOUR OK (add the id to marketer/approvals.yml to send a pitch)"]
        t += [f"  {o['id']}  {o['domain']}  {o['contact_link'] or o['url']}" for o in pending[:10]]
    if errors:
        t += ["", "PROBLEMS"] + [f"  {x}" for x in errors]

    # ---- html ----
    def link(url, label, none=""):
        return f'<a href="{_e(url)}">{label}</a>' if url else none

    rows = "".join(
        f"<tr><td>{_e(p['platform'])}</td><td>{_e(p['ts'])}</td>"
        f"<td>{link(p['url'], 'open post', 'no public link')}</td>"
        f"<td>{'yes' if p['verified'] else 'NO'}<br><small>{_e(p.get('detail', ''))}</small></td>"
        f"<td><small>{_e(p['post_id'])}<br>sha256 {_e(p['text_sha'][:16])}</small></td></tr>"
        f"<tr><td colspan=5 style='color:#555'>{_e(p['text'])}</td></tr>"
        for p in today_posts) or "<tr><td colspan=5>No posts today.</td></tr>"
    opp_rows = "".join(
        f"<tr><td>{_e(o['id'])}</td><td>{_e(o['category'])}</td><td>{_e(o['region'])}</td>"
        f"<td><a href=\"{_e(o['url'])}\">{_e(o['domain'])}</a></td>"
        f"<td>{link(o['contact_link'], 'contact/submit')}</td></tr>"
        for o in new_opps[:15]) or "<tr><td colspan=5>None today.</td></tr>"
    pend = "".join(f"<li>{_e(o['id'])} · <a href=\"{_e(o['url'])}\">{_e(o['domain'])}</a></li>" for o in pending[:10])
    err = "".join(f"<li>{_e(x)}</li>" for x in errors)
    h = f"""<!DOCTYPE html><html><body style="font-family:Arial,sans-serif;max-width:760px;margin:auto;color:#1a1a2e">
<h2>{_e(head)}</h2><p>{_e(summary)}</p>
<h3>Proof of posts today</h3>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;width:100%;font-size:14px">
<tr style="background:#eee"><th>Platform</th><th>Time (UTC)</th><th>Link</th><th>Verified</th><th>IDs</th></tr>{rows}</table>
<p style="font-size:12px;color:#555">Verified means the platform returned the post when fetched back after publishing. The full history is attached as ledger.csv.</p>
<h3>New places found</h3>
<table border="1" cellpadding="6" cellspacing="0" style="border-collapse:collapse;width:100%;font-size:14px">
<tr style="background:#eee"><th>ID</th><th>Type</th><th>Region</th><th>Site</th><th>Contact</th></tr>{opp_rows}</table>
{('<h3>Waiting for your OK</h3><p>Add an id to marketer/approvals.yml to send a pitch.</p><ul>' + pend + '</ul>') if pend else ''}
{('<h3>Problems</h3><ul>' + err + '</ul>') if err else ''}
</body></html>"""
    return head, "\n".join(t), h


def send(cfg, subject, text, html_body, attachments):
    user, pw = os.environ.get("GMAIL_USER"), os.environ.get("GMAIL_APP_PASSWORD")
    if not (user and pw):
        return False, "GMAIL_USER / GMAIL_APP_PASSWORD not set, report saved but not emailed"
    msg = EmailMessage()
    msg["Subject"], msg["From"], msg["To"] = subject, user, cfg["report_to"]
    msg["Message-ID"] = make_msgid()
    msg.set_content(text)
    msg.add_alternative(html_body, subtype="html")
    for name, data, mime in attachments:
        main, sub = mime.split("/")
        msg.add_attachment(data, maintype=main, subtype=sub, filename=name)
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=ssl.create_default_context(), timeout=40) as s:
        s.login(user, pw)
        s.send_message(msg)
    return True, "emailed to " + cfg["report_to"]


def send_pitch(cfg, to_addr, subject, body):
    """Sends one approved outreach email. Bcc to the report address keeps a copy for you. Returns the Message-ID."""
    user, pw = os.environ.get("GMAIL_USER"), os.environ.get("GMAIL_APP_PASSWORD")
    if not (user and pw):
        raise RuntimeError("GMAIL_USER / GMAIL_APP_PASSWORD not set")
    msg = EmailMessage()
    msg["Subject"], msg["From"], msg["To"], msg["Bcc"] = subject, user, to_addr, cfg["report_to"]
    mid = make_msgid()
    msg["Message-ID"] = mid
    msg.set_content(body)
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=ssl.create_default_context(), timeout=40) as s:
        s.login(user, pw)
        s.send_message(msg)
    return mid


def save(day, text, html_body):
    d = DATA / "reports"
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{day}.html").write_text(html_body, encoding="utf-8")
    (d / f"{day}.txt").write_text(text, encoding="utf-8")
