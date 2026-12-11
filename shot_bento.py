"""预览便当盒门户（桌面 + 手机 + 深色）。"""
import sys

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
OUT = r"E:\dsh-home\media\onebot"
URL = "file:///E:/dsh-home/tools/portal/index-v2-bento.html"

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, args=["--disable-gpu"])

    # 桌面浅色
    pg = b.new_page(viewport={"width": 1440, "height": 980}, device_scale_factor=1)
    pg.goto(URL, wait_until="load", timeout=60000)
    pg.wait_for_timeout(2500)
    pg.screenshot(path=rf"{OUT}\bento-light.png", full_page=True)
    print("light ok")

    # 桌面深色
    pg.evaluate("document.getElementById('themeBtn').click()")
    pg.wait_for_timeout(1200)
    pg.screenshot(path=rf"{OUT}\bento-dark.png", full_page=True)
    print("dark ok")

    # 手机
    m = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    mp = m.new_page()
    mp.goto(URL, wait_until="load", timeout=60000)
    mp.wait_for_timeout(2000)
    mp.screenshot(path=rf"{OUT}\bento-mobile.png", full_page=True)
    print("mobile ok")
    b.close()
