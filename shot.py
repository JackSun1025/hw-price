"""截图 portal 验证。"""
import sys

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, args=["--disable-gpu"])
    page = b.new_page(viewport={"width": 1400, "height": 900})
    page.goto("https://jacksun1025.github.io/hw-price/", wait_until="networkidle", timeout=90000)
    page.wait_for_timeout(4000)
    page.screenshot(path=r"E:\dsh-home\media\onebot\portal-home.png", full_page=False)
    print("nav:", page.evaluate('Array.from(document.querySelectorAll(".nav a")).map(a=>a.textContent)'))
    page.click("text=UI 知识库")
    page.wait_for_timeout(3000)
    page.screenshot(path=r"E:\dsh-home\media\onebot\portal-uikb.png", full_page=False)
    print("url:", page.url)
    b.close()
