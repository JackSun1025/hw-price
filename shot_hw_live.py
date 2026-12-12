"""线上门户 + 硬件页截图，验证分类数量。"""
import sys

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
OUT = r"E:\dsh-home\media\onebot"

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, args=["--disable-gpu"])
    pg = b.new_page(viewport={"width": 1440, "height": 980})
    pg.goto("https://jacksun1025.github.io/hw-price/apps/hw/index.html", wait_until="networkidle", timeout=120000)
    pg.wait_for_timeout(5000)
    txt = pg.evaluate("document.body.innerText.slice(0,400)")
    print(txt.replace("\n", " | ")[:300])
    pg.screenshot(path=rf"{OUT}\hw-live-1212.png")
    print("saved")
    b.close()
