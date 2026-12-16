"""验证线上门户开场动效。"""
import sys

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
OUT = r"E:\dsh-home\media\onebot"
URL = "https://jacksun1025.github.io/hw-price/"

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, args=["--disable-gpu"])
    ctx = b.new_context(viewport={"width": 1280, "height": 900})
    pg = ctx.new_page()
    pg.goto(URL, wait_until="domcontentloaded", timeout=60000)
    pg.wait_for_timeout(500)
    pg.screenshot(path=rf"{OUT}\intro-live-1.png")
    print("t=0.5s intro:", pg.evaluate("!!document.getElementById('intro')"))
    pg.wait_for_timeout(1900)
    print("t=2.4s intro:", pg.evaluate("!!document.getElementById('intro')"))
    pg.screenshot(path=rf"{OUT}\intro-live-2.png")
    b.close()
