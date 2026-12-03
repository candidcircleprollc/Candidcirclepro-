"""Searches the web, region by region, for book and art places worth pitching, and remembers them.

It only finds and lists places. It never posts into someone else's site on its own.
"""
import os
import re
import time
import urllib.robotparser
from urllib.parse import urljoin

import requests

from .common import domain_of, iso, read_json, sha, write_json

UA = "CandidCircleBot/1.0 (+book outreach research; contact: see storefront)"
GOOD = ["book", "review", "blog", "indie", "author", "reader", "novel", "fiction", "bookish", "podcast",
        "promo", "submit", "graphic", "libro", "reseña", "livre", "critique", "resenha", "buch", "rezension",
        "libri", "recensioni", "本", "책", "书", "كتب", "art", "print", "gallery"]
CATEGORIES = [
    ("podcast", ["podcast"]),
    ("promo site", ["promotion", "promote", "promo", "advertis", "feature your book", "divulg", "promocion"]),
    ("review blog", ["review", "reseña", "critique", "resenha", "rezension", "recension", "書評", "书评", "서평", "مراجعة"]),
    ("bookstagram/social", ["bookstagram", "booktok", "booktube"]),
    ("art outlet", ["art print", "gallery", "artwork", "illustration"]),
    ("directory", ["directory", "list of", "top 10", "best "]),
]
SUBMIT_HINTS = ["submit", "review-request", "review_request", "request-a-review", "contact", "pitch", "work-with", "advertis", "about"]


def region_to_lang(region):
    tail = region.split("-")[-1]
    return {"en": "en", "es": "es", "fr": "fr", "pt": "pt", "de": "de", "it": "it", "zh": "zh", "ar": "ar", "tzh": "zh"}.get(
        tail, {"jp": "jp", "kr": "kr"}.get(region.split("-")[0], "en"))


def pick_regions(cfg, day_index):
    regions = cfg["regions"]
    n = min(cfg["limits"]["regions_per_day"], len(regions))
    start = (day_index * n) % len(regions)
    return [regions[(start + i) % len(regions)] for i in range(n)]


def search(query, region, max_results=15):
    """Uses Serper or Brave when a key is set, else DuckDuckGo. Returns [{title, url, snippet}]."""
    if os.environ.get("SERPER_API_KEY"):
        r = requests.post("https://google.serper.dev/search", timeout=20,
                          headers={"X-API-KEY": os.environ["SERPER_API_KEY"]},
                          json={"q": query, "gl": region.split("-")[0][:2], "num": max_results})
        r.raise_for_status()
        return [{"title": x.get("title", ""), "url": x.get("link", ""), "snippet": x.get("snippet", "")}
                for x in r.json().get("organic", [])]
    from ddgs import DDGS
    with DDGS() as d:
        return [{"title": x.get("title", ""), "url": x.get("href", ""), "snippet": x.get("body", "")}
                for x in d.text(query, region=region, max_results=max_results)]


def score(res, cfg):
    dom = domain_of(res["url"])
    if not dom or any(dom == b or dom.endswith("." + b) for b in cfg["blocked_domains"]):
        return 0
    text = (res["title"] + " " + res["snippet"] + " " + res["url"]).lower()
    return sum(1 for g in GOOD if g.lower() in text)


def categorize(res):
    text = (res["title"] + " " + res["snippet"] + " " + res["url"]).lower()
    for name, keys in CATEGORIES:
        if any(k in text for k in keys):
            return name
    return "book site"


def find_contact_link(url, delay):
    """Politely looks on the page for a submit or contact link. Respects robots.txt."""
    try:
        rp = urllib.robotparser.RobotFileParser()
        rp.set_url(urljoin(url, "/robots.txt"))
        rp.read()
        if not rp.can_fetch(UA, url):
            return ""
        time.sleep(delay)
        html = requests.get(url, headers={"User-Agent": UA}, timeout=15).text[:400000]
    except Exception:
        return ""
    for href in re.findall(r'href=["\']([^"\']+)["\']', html, re.I):
        if any(h in href.lower() for h in SUBMIT_HINTS) and not href.lower().startswith(("mailto:", "javascript:")):
            return urljoin(url, href)
    return ""


def genres_from(catalog):
    g = sorted({i.get("genre", "").lower() for i in catalog["items"] if i.get("type") == "book" and not i.get("sample")})
    return [x for x in g if x] or ["fiction"]


def run(cfg, catalog, day_index, log):
    opps = read_json("opportunities.json", {})
    cap = cfg["limits"]["new_opportunities_per_day"]
    seen_domains = {o["domain"] for o in opps.values()}
    added, errors = [], []
    genres = genres_from(catalog)
    for region in pick_regions(cfg, day_index):
        lang = region_to_lang(region)
        templates = cfg["queries"].get(lang) or cfg["queries"]["en"]
        queries = []
        for tpl in templates:
            if "{genre}" in tpl:
                queries.append(tpl.format(genre=genres[day_index % len(genres)]))
            else:
                queries.append(tpl)
        for q in queries:
            if len(added) >= cap:
                break
            try:
                results = search(q, region)
            except Exception as e:  # one failed search must not stop the day
                errors.append(f"search failed [{region}] {q[:40]}: {type(e).__name__}")
                continue
            for res in sorted(results, key=lambda r: -score(r, cfg)):
                if len(added) >= cap:
                    break
                dom = domain_of(res["url"])
                if score(res, cfg) < 2 or dom in seen_domains:
                    continue
                oid = sha(dom)[:10]
                rec = {"id": oid, "domain": dom, "url": res["url"], "title": res["title"][:140],
                       "category": categorize(res), "region": region, "found": iso(), "status": "new",
                       "contact_link": find_contact_link(res["url"], cfg["limits"]["fetch_delay_seconds"])}
                opps[oid] = rec
                seen_domains.add(dom)
                added.append(rec)
                log(f"found {dom} ({rec['category']}, {region})")
    write_json("opportunities.json", opps)
    return added, errors
