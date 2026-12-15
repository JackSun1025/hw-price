"""预览终末地风门户：桌面浅/深、手机、打开一个应用。"""
import sys

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
OUT = r"E:\dsh-home\media\onebot"
URL = "http://127.0.0.1:8899/index.html"

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, args=["--disable-gpu"])
    errors = []

    pg = b.new_page(viewport={"width": 1440, "height": 980})
    pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(URL, wait_until="networkidle", timeout=60000)
    pg.wait_for_timeout(2000)
    pg.screenshot(path=rf"{OUT}\ef-light.png", full_page=True)
    print("light ok")

    pg.evaluate("document.querySelector('[data-theme-toggle]').click()")
    pg.wait_for_timeout(1200)
    pg.screenshot(path=rf"{OUT}\ef-dark.png", full_page=True)
    print("dark ok")

    # 打开一个应用（点记录行）
    pg.evaluate("location.hash = 'quiz'")
    pg.wait_for_timeout(2500)
    print("viewer on:", pg.evaluate("document.getElementById('viewer').classList.contains('on')"))
    pg.screenshot(path=rf"{OUT}\ef-viewer.png")
    print("viewer ok")

    # 手机
    m = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    mp = m.new_page()
    mp.goto(URL, wait_until="networkidle", timeout=60000)
    mp.wait_for_timeout(2000)
    mp.screenshot(path=rf"{OUT}\ef-mobile.png", full_page=True)
    print("mobile ok")

    print("errors:", errors[:6] if errors else "none")
    b.close()
