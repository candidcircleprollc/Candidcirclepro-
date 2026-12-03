"""Optional proof screenshot of a public post. Needs: pip install playwright && playwright install chromium"""
from pathlib import Path


def capture(url, out):
    from playwright.sync_api import sync_playwright
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 700, "height": 900})
        pg.goto(url, wait_until="networkidle", timeout=30000)
        pg.screenshot(path=str(out))
        b.close()
    return out if out.exists() else None
