"""复现：点 6 个入口，再关闭，重复点，看有没有加载不出来。"""
import sys

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
URL = "https://jacksun1025.github.io/hw-price/"
KEYS = ["hw", "quiz", "ui", "uikb", "goose", "dsp"]

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    pg = b.new_page(viewport={"width": 1280, "height": 900})
    bad = []
    pg.on("console", lambda m: bad.append(m.text[:120]) if m.type == "error" else None)
    pg.goto(URL, wait_until="networkidle", timeout=60000)
    pg.wait_for_timeout(1500)

    for round_i in range(2):
        for k in KEYS:
            pg.click(f'.ef-record[href="#{k}"]')
            pg.wait_for_timeout(1200)
            on = pg.evaluate("document.getElementById('viewer').classList.contains('on')")
            src = pg.evaluate("document.getElementById('viewerFrame').src")
            # 检查 iframe 内容
            try:
                fr = pg.frame_locator("#viewerFrame")
                title = fr.locator("title").first.inner_text(timeout=2500)
            except Exception as e:
                title = "EMPTY/" + str(e)[:40]
            print(f"r{round_i} {k}: on={on} src={src.split('/')[-1] if src else ''} title={title!r}")
            pg.keyboard.press("Escape")
            pg.wait_for_timeout(400)
            on2 = pg.evaluate("document.getElementById('viewer').classList.contains('on')")
            h = pg.evaluate("location.hash")
            print(f"    after esc: on={on2} hash={h!r}")

    print("errors:", bad[:8] if bad else "none")
    b.close()
