"""线上手机 + 深色验证。"""
import sys

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
OUT = r"E:\dsh-home\media\onebot"
URL = "https://jacksun1025.github.io/hw-price/"

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, args=["--disable-gpu"])
    m = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    mp = m.new_page()
    mp.goto(URL, wait_until="networkidle", timeout=90000)
    mp.wait_for_timeout(2000)
    mp.screenshot(path=rf"{OUT}\ef-live-mobile.png", full_page=True)
    print("mobile ok, scrollW:", mp.evaluate("document.documentElement.scrollWidth"), "innerW:", mp.evaluate("window.innerWidth"))

    pg = b.new_page(viewport={"width": 1440, "height": 980})
    pg.goto(URL, wait_until="networkidle", timeout=90000)
    pg.wait_for_timeout(1500)
    pg.evaluate("document.querySelector('[data-theme-toggle]').click()")
    pg.wait_for_timeout(1000)
    pg.screenshot(path=rf"{OUT}\ef-live-dark.png", full_page=True)
    print("dark ok:", pg.evaluate("document.documentElement.dataset.theme"))
    b.close()
