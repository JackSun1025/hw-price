"""线上新版门户截图（桌面 + 点击进入）。"""
import sys

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
OUT = r"E:\dsh-home\media\onebot"

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, args=["--disable-gpu"])
    pg = b.new_page(viewport={"width": 1440, "height": 980})
    pg.goto("https://jacksun1025.github.io/hw-price/", wait_until="networkidle", timeout=90000)
    pg.wait_for_timeout(3000)
    pg.screenshot(path=rf"{OUT}\bento-live.png", full_page=True)
    print("tiles:", pg.evaluate("document.querySelectorAll('.card').length"))

    # 点第一张卡，看是否进入全屏
    pg.click(".card")
    pg.wait_for_timeout(4000)
    pg.screenshot(path=rf"{OUT}\bento-live-app.png")
    print("viewer on:", pg.evaluate("document.getElementById('viewer').classList.contains('on')"))
    print("hash:", pg.evaluate("location.hash"))
    b.close()
