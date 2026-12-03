"""Writes the wording for posts and pitch emails. Templates by default, Claude when enabled."""
import os
import random

import requests

LIMITS = {"bluesky": 280, "mastodon": 480, "telegram": 3500, "discord": 1800}

TAGS = {
    "Crime thriller": "#crimefiction #thriller #amreading",
    "Horror": "#horrorbooks #horrorfiction #amreading",
    "Children's stories": "#kidlit #middlegrade #bookstoread",
    "Graphic novel": "#graphicnovel #middlegrade #bookish",
    "Fine art print": "#artprint #artforsale #homedecor",
}

OPENERS = [
    "{title}: {line}",
    "New on the shelf at Candid Circle Pro: {title}. {line}",
    "{line} That is {title}.",
    "Looking for something to read next? {title}. {line}",
    "From Orlando, Florida: {title} by {author}. {line}",
    "Meet {title}. {line}",
]


def _line(item):
    base = item.get("blurb") or item.get("subtitle") or ""
    if item.get("audience") == "adult":
        base += " Adults 18+."
    elif item.get("audience") == "kids" and item.get("ages"):
        base += f" Ages {item['ages']}."
    if item.get("status") == "soon":
        base += " Coming soon."
    return " ".join(base.split())


def _clip(text, limit, tail):
    room = limit - len(tail) - 1
    if len(text) > room:
        text = text[: room - 1].rstrip() + "…"
    return f"{text} {tail}".strip()


def compose(item, store_url, platform, author, rng=None):
    """Returns the post text. The link and hashtags always survive trimming."""
    rng = rng or random
    tags = TAGS.get(item.get("genre", ""), "#books #amreading")
    link = f"{store_url}#{item['id']}" if store_url else ""
    text = rng.choice(OPENERS).format(title=item["title"], line=_line(item), author=author)
    tail = f"{link} {tags}".strip()
    return _clip(text, LIMITS.get(platform, 280), tail)


def compose_with_claude(item, store_url, platform, author, model):
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        return None
    limit = LIMITS.get(platform, 280)
    prompt = (
        f"Write one social post, under {limit - 60} characters, promoting this title. Plain, warm, specific, no hype words, "
        f"no emoji. Do not invent plot details beyond what is given. Output the post text only.\n"
        f"Title: {item['title']}\nBy: {author}\nGenre: {item.get('genre')}\nAbout: {item.get('blurb')}\n"
        f"Audience: {item.get('audience')} {item.get('ages', '')}\nStatus: {item.get('status')}"
    )
    try:
        r = requests.post("https://api.anthropic.com/v1/messages", timeout=40,
                          headers={"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"},
                          json={"model": model, "max_tokens": 300, "messages": [{"role": "user", "content": prompt}]})
        r.raise_for_status()
        body = r.json()["content"][0]["text"].strip()
    except Exception:
        return None
    tags = TAGS.get(item.get("genre", ""), "#books #amreading")
    link = f"{store_url}#{item['id']}" if store_url else ""
    return _clip(body, limit, f"{link} {tags}".strip())


def pitch_email(item, opp, store_url, author, footer):
    link = f"{store_url}#{item['id']}" if store_url else ""
    subject = f"Review request: {item['title']} by {author}"
    lines = [
        f"Hello,",
        "",
        f"I found {opp.get('domain')} while looking for places that cover {item.get('genre', 'books').lower()}, "
        f"and I think {item['title']} could suit your readers.",
        "",
        _line(item),
        "",
        f"Details and cover: {link}" if link else "",
        "",
        "I can send a review copy if that is useful. Thank you for your time.",
        "",
        author,
        "",
        footer,
    ]
    return subject, "\n".join(x for x in lines if x is not None)
