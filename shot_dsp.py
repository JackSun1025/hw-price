"""截 DSQ 在 portal 里的效果。"""
import sys

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, args=["--disable-gpu"])
    page = b.new_page(viewport={"width": 1440, "height": 900})
    page.goto("https://jacksun1025.github.io/hw-price/#/dsp", wait_until="networkidle", timeout=90000)
    page.wait_for_timeout(5000)
    page.screenshot(path=r"E:\dsh-home\media\onebot\portal-dsp.png", full_page=False)
    print("url:", page.url)
    # 看 iframe 里
    fr = page.frames
    print("frames:", len(fr))
    for f in fr:
        try:
            t = f.evaluate("document.title")
            print("frame title:", t[:50])
        except Exception:
            pass
    b.close()
