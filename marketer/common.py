"""Shared helpers: config, catalog, and the on-disk memory of what was found and posted."""
import hashlib
import json
import os
import re
import datetime as dt
from pathlib import Path

import json5
import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = Path(os.environ.get("MARKETER_DATA", ROOT / "data"))


def now():
    return dt.datetime.now(dt.timezone.utc)


def iso(t=None):
    return (t or now()).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_config():
    cfg = yaml.safe_load((ROOT / "marketer" / "config.yml").read_text(encoding="utf-8"))
    cfg["store_url"] = (os.environ.get("STORE_URL") or cfg.get("store_url") or "").strip()
    cfg["report_to"] = os.environ.get("REPORT_TO") or cfg["report_to"]
    return cfg


def load_catalog():
    """Reads catalog.js, the same file the storefront uses, so there is one place to edit."""
    raw = (ROOT / "catalog.js").read_text(encoding="utf-8")
    body = raw[raw.index("window.STORE"):]
    body = body.split("=", 1)[1].strip().rstrip(";")
    return json5.loads(body)


def load_approvals():
    p = ROOT / "marketer" / "approvals.yml"
    if not p.exists():
        return []
    return (yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("approved", []) or []


# ---- memory files (plain JSON so you can read them on a phone) ----

def _path(name):
    DATA.mkdir(parents=True, exist_ok=True)
    return DATA / name


def read_json(name, default):
    p = _path(name)
    if not p.exists():
        return default
    return json.loads(p.read_text(encoding="utf-8"))


def write_json(name, obj):
    _path(name).write_text(json.dumps(obj, indent=2, ensure_ascii=False, sort_keys=True), encoding="utf-8")


def read_lines(name):
    p = _path(name)
    if not p.exists():
        return []
    return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]


def append_line(name, obj):
    with open(_path(name), "a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False, sort_keys=True) + "\n")


def domain_of(url):
    m = re.match(r"https?://([^/:?#]+)", url or "", re.I)
    d = (m.group(1) if m else "").lower()
    return d[4:] if d.startswith("www.") else d
