"""直接打开 hw 应用，看图片加载 + 排查。"""
import sys

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, args=["--disable-gpu"])
    page = b.new_page(viewport={"width": 1400, "height": 900})
    errs = []
    page.on("pageerror", lambda e: errs.append(str(e)[:200]))
    page.goto("https://jacksun1025.github.io/hw-price/apps/hw/index.html", wait_until="networkidle", timeout=90000)
    page.wait_for_timeout(4000)
    print("errs:", errs[:3])
    print("cards:", page.evaluate('document.querySelectorAll(".card").length'))
    print("imgs in DOM:", page.evaluate('document.querySelectorAll(".card img").length'))
    print("imgs loaded:", page.evaluate('Array.from(document.querySelectorAll(".card img")).filter(i=>i.naturalWidth>0).length'))
    # 检查第一张卡的 src
    print("first src:", page.evaluate('(document.querySelector(".card img") || {}).src || "none"'))
    # 检查数据里 imgLocal
    print("data imgLocal sample:", page.evaluate('(function(){ for(const c of Object.keys(DATA)){ const arr=DATA[c]; if(Array.isArray(arr)){ for(const r of arr){ if(r.imgLocal) return c+" => "+r.imgLocal; } } } return "none"; })()'))
    page.screenshot(path=r"E:\dsh-home\media\onebot\hw-direct.png")
    b.close()
