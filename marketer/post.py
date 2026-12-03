"""Posts to your own channels through their official APIs, then fetches each post back as proof.

A channel is active only when its secret is set. Every adapter returns:
  {channel, id, url, verified, detail}
"""
import os
import re
import time
import datetime as dt

import requests

TIMEOUT = 25


# ---------------- Bluesky ----------------
def _bsky_facets(text):
    facets = []
    b = text.encode("utf-8")
    for m in re.finditer(rb"https?://[^\s]+", b):
        facets.append({"index": {"byteStart": m.start(), "byteEnd": m.end()},
                       "features": [{"$type": "app.bsky.richtext.facet#link", "uri": m.group().decode()}]})
    for m in re.finditer(rb"(?<!\w)#([A-Za-z0-9_]+)", b):
        facets.append({"index": {"byteStart": m.start(), "byteEnd": m.end()},
                       "features": [{"$type": "app.bsky.richtext.facet#tag", "tag": m.group(1).decode()}]})
    return facets


class Bluesky:
    name = "bluesky"

    @staticmethod
    def enabled():
        return bool(os.environ.get("BLUESKY_HANDLE") and os.environ.get("BLUESKY_APP_PASSWORD"))

    def post(self, text):
        handle = os.environ["BLUESKY_HANDLE"].lstrip("@")
        s = requests.post("https://bsky.social/xrpc/com.atproto.server.createSession", timeout=TIMEOUT,
                          json={"identifier": handle, "password": os.environ["BLUESKY_APP_PASSWORD"]})
        s.raise_for_status()
        sess = s.json()
        record = {"$type": "app.bsky.feed.post", "text": text,
                  "createdAt": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
                  "facets": _bsky_facets(text)}
        r = requests.post("https://bsky.social/xrpc/com.atproto.repo.createRecord", timeout=TIMEOUT,
                          headers={"Authorization": "Bearer " + sess["accessJwt"]},
                          json={"repo": sess["did"], "collection": "app.bsky.feed.post", "record": record})
        r.raise_for_status()
        uri = r.json()["uri"]
        rkey = uri.rsplit("/", 1)[-1]
        url = f"https://bsky.app/profile/{handle}/post/{rkey}"
        verified, detail = False, "not checked"
        for _ in range(3):
            time.sleep(2)
            v = requests.get("https://public.api.bsky.app/xrpc/app.bsky.feed.getPosts", timeout=TIMEOUT, params={"uris": uri})
            if v.ok and v.json().get("posts"):
                verified, detail = True, "public API returned the post"
                break
        return {"channel": handle, "id": uri, "url": url, "verified": verified, "detail": detail}


# ---------------- Mastodon ----------------
class Mastodon:
    name = "mastodon"

    @staticmethod
    def enabled():
        return bool(os.environ.get("MASTODON_BASE_URL") and os.environ.get("MASTODON_TOKEN"))

    def post(self, text):
        base = os.environ["MASTODON_BASE_URL"].rstrip("/")
        r = requests.post(base + "/api/v1/statuses", timeout=TIMEOUT,
                          headers={"Authorization": "Bearer " + os.environ["MASTODON_TOKEN"]},
                          data={"status": text, "visibility": "public"})
        r.raise_for_status()
        j = r.json()
        v = requests.get(f"{base}/api/v1/statuses/{j['id']}", timeout=TIMEOUT)
        ok = v.ok and v.json().get("id") == j["id"]
        return {"channel": base.replace("https://", "") + " " + j.get("account", {}).get("acct", ""),
                "id": str(j["id"]), "url": j.get("url", ""), "verified": ok,
                "detail": "public API returned the post" if ok else "public fetch failed"}


# ---------------- Telegram channel ----------------
class Telegram:
    name = "telegram"

    @staticmethod
    def enabled():
        return bool(os.environ.get("TELEGRAM_BOT_TOKEN") and os.environ.get("TELEGRAM_CHAT_ID"))

    def post(self, text):
        tok, chat = os.environ["TELEGRAM_BOT_TOKEN"], os.environ["TELEGRAM_CHAT_ID"]
        r = requests.post(f"https://api.telegram.org/bot{tok}/sendMessage", timeout=TIMEOUT,
                          json={"chat_id": chat, "text": text})
        r.raise_for_status()
        res = r.json()["result"]
        user = res.get("chat", {}).get("username")
        url = f"https://t.me/{user}/{res['message_id']}" if user else ""
        ok, detail = True, "Telegram confirmed delivery"
        if url:
            v = requests.get(url + "?embed=1", timeout=TIMEOUT)
            ok = v.ok and "tgme_widget_message" in v.text
            detail = "public embed page shows the post" if ok else "public embed check failed"
        return {"channel": str(chat), "id": str(res["message_id"]), "url": url, "verified": ok, "detail": detail}


# ---------------- Discord webhook (your own server) ----------------
class Discord:
    name = "discord"

    @staticmethod
    def enabled():
        return bool(os.environ.get("DISCORD_WEBHOOK_URL"))

    def post(self, text):
        hook = os.environ["DISCORD_WEBHOOK_URL"]
        g = requests.get(hook, timeout=TIMEOUT)
        info = g.json() if g.ok else {}
        r = requests.post(hook + ("&" if "?" in hook else "?") + "wait=true", timeout=TIMEOUT, json={"content": text})
        r.raise_for_status()
        m = r.json()
        guild, chan = info.get("guild_id", "@me"), m.get("channel_id", "")
        url = f"https://discord.com/channels/{guild}/{chan}/{m['id']}"
        v = requests.get(f"{hook}/messages/{m['id']}", timeout=TIMEOUT)
        return {"channel": f"discord {chan}", "id": str(m["id"]), "url": url, "verified": v.ok,
                "detail": "webhook returned the stored message" if v.ok else "message fetch failed"}


ADAPTERS = {"bluesky": Bluesky, "mastodon": Mastodon, "telegram": Telegram, "discord": Discord}


def active_channels(cfg):
    return [ADAPTERS[n]() for n, on in cfg["channels"].items() if on and n in ADAPTERS and ADAPTERS[n].enabled()]
