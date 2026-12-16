"""测试门户开场动效：字进场 / 停顿 / 字退场 / 圆形揭示 / 结束。"""
import sys

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
OUT = r"E:\dsh-home\media\onebot"
URL = "http://127.0.0.1:8899/index.html"

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, args=["--disable-gpu"])
    ctx = b.new_context(viewport={"width": 1280, "height": 900})
    pg = ctx.new_page()
    pg.goto(URL, wait_until="domcontentloaded")
    # 0.6s: 文字在场
    pg.wait_for_timeout(600)
    pg.screenshot(path=rf"{OUT}\intro-1-in.png")
    print("t=0.6s intro present:", pg.evaluate("!!document.getElementById('intro')"), "out:", pg.evaluate("document.getElementById('intro')?.classList.contains('out')"))
    # 1.55s: 文字退场中
    pg.wait_for_timeout(950)
    pg.screenshot(path=rf"{OUT}\intro-2-out.png")
    print("t=1.55s:", pg.evaluate("document.getElementById('intro')?.className"))
    # 1.85s: 圆形揭示中
    pg.wait_for_timeout(300)
    pg.screenshot(path=rf"{OUT}\intro-3-circle.png")
    print("t=1.85s intro:", pg.evaluate("!!document.getElementById('intro')"))
    # 2.8s: 结束
    pg.wait_for_timeout(1000)
    pg.screenshot(path=rf"{OUT}\intro-4-done.png")
    print("t=2.8s intro:", pg.evaluate("!!document.getElementById('intro')"),
          "| session:", pg.evaluate("sessionStorage.getItem('intro-seen')"))
    # 刷新同会话：不应再播
    pg.reload(wait_until="domcontentloaded")
    pg.wait_for_timeout(500)
    print("after reload intro:", pg.evaluate("!!document.getElementById('intro')"))
    b.close()
