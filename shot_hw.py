"""截图 portal 硬件页（检查图片显示）。"""
import sys

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, args=["--disable-gpu"])
    page = b.new_page(viewport={"width": 1440, "height": 950})
    page.goto("https://jacksun1025.github.io/hw-price/", wait_until="networkidle", timeout=90000)
    page.wait_for_timeout(5000)
    page.screenshot(path=r"E:\dsh-home\media\onebot\portal-hw-1010.png")
    print("cards:", page.evaluate('document.querySelectorAll(".card").length'))
    print("imgs loaded:", page.evaluate('Array.from(document.querySelectorAll(".card img")).filter(i=>i.naturalWidth>0).length'))
    b.close()
    print("saved")
