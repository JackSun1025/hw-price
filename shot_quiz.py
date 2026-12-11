"""手机视口截图：能力自测页 + 门户页。"""
import sys

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
OUT = r"E:\dsh-home\media\onebot"

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, args=["--disable-gpu"])
    # 手机视口
    ctx = b.new_context(
        viewport={"width": 390, "height": 844},
        device_scale_factor=2,
        is_mobile=True,
        has_touch=True,
        user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1",
    )
    page = ctx.new_page()
    page.goto("https://jacksun1025.github.io/hw-price/apps/quiz/index.html", wait_until="networkidle", timeout=90000)
    page.wait_for_timeout(4000)
    print("title:", page.title())
    print("body head:", page.evaluate("document.body.innerText.slice(0,160)").replace("\n", " | "))
    page.screenshot(path=rf"{OUT}\quiz-mobile.png")
    print("saved quiz-mobile")
    b.close()
