"""线上抽查：门户首屏 + 6 个模块是否套上皮肤。"""
import sys

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
OUT = r"E:\dsh-home\media\onebot"
BASE = "https://jacksun1025.github.io/hw-price/apps/"

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, args=["--disable-gpu"])
    pg = b.new_page(viewport={"width": 1440, "height": 980})
    pg.goto("https://jacksun1025.github.io/hw-price/", wait_until="networkidle", timeout=90000)
    pg.wait_for_timeout(2000)
    pg.screenshot(path=rf"{OUT}\ef-live2.png", full_page=True)
    print("portal ok")

    for name, url in [
        ("quiz", "quiz/index.html"),
        ("hw", "hw/index.html"),
        ("goose", "goose/index.html"),
    ]:
        pg2 = b.new_page(viewport={"width": 1280, "height": 900})
        pg2.goto(BASE + url, wait_until="load", timeout=90000)
        pg2.wait_for_timeout(1500)
        body = pg2.evaluate("document.body.className")
        bg = pg2.evaluate("getComputedStyle(document.body).backgroundColor")
        print(name, "| class:", body, "| bg:", bg)
        pg2.close()
    b.close()
