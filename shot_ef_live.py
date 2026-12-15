"""验证线上新门户（终末地风格）。"""
import sys

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
OUT = r"E:\dsh-home\media\onebot"
URL = "https://jacksun1025.github.io/hw-price/"

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, args=["--disable-gpu"])
    pg = b.new_page(viewport={"width": 1440, "height": 980})
    bad = []
    pg.on("response", lambda r: bad.append((r.status, r.url)) if r.status >= 400 else None)
    pg.goto(URL, wait_until="networkidle", timeout=90000)
    pg.wait_for_timeout(2500)
    pg.screenshot(path=rf"{OUT}\ef-live.png", full_page=True)
    print("title:", pg.title())
    print("count:", pg.evaluate("document.querySelectorAll('.ef-record').length"))
    print("wordmark:", pg.evaluate("document.querySelector('.ef-wordmark')?.innerText"))
    # 点开一个应用
    pg.click('.ef-record[href="#hw"]')
    pg.wait_for_timeout(4000)
    print("viewer on:", pg.evaluate("document.getElementById('viewer').classList.contains('on')"))
    print("iframe src:", pg.evaluate("document.getElementById('viewerFrame').src"))
    pg.screenshot(path=rf"{OUT}\ef-live-viewer.png")
    # 返回
    pg.click('#backBtn')
    pg.wait_for_timeout(1500)
    print("viewer closed:", not pg.evaluate("document.getElementById('viewer').classList.contains('on')"))
    print("bad:", bad[:8])
    b.close()
