"""截 6 个模块的皮肤效果（浅色 + 深色）。"""
import sys

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
OUT = r"E:\dsh-home\media\onebot"
BASE = "http://127.0.0.1:8899/apps/"
PAGES = [
    ("quiz", "quiz/index.html"),
    ("uikb", "ui/index.html"),
    ("ui", "ui/demo.html"),
    ("goose", "goose/index.html"),
    ("dsp", "dsp/index.html"),
    ("hw", "hw/index.html"),
]

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, args=["--disable-gpu"])
    for theme in ("light", "dark"):
        for name, url in PAGES:
            ctx = b.new_context(viewport={"width": 1280, "height": 900})
            ctx.add_init_script(f"localStorage.setItem('theme','{theme}')")
            pg = ctx.new_page()
            try:
                pg.goto(BASE + url, wait_until="load", timeout=60000)
                pg.wait_for_timeout(1500)
                pg.screenshot(path=rf"{OUT}\skin-{theme}-{name}.png")
                print("ok", theme, name)
            except Exception as e:
                print("ERR", theme, name, str(e)[:60])
            ctx.close()
    b.close()
