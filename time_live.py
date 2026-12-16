"""测门户线上加载耗时。"""
import sys
import time

import requests

sys.stdout.reconfigure(encoding="utf-8")
BASE = "https://jacksun1025.github.io/hw-price/"
files = ["", "assets/endfield.css", "assets/fx.js", "assets/ef-app.css", "fonts/Saira.ttf"]
for f in files:
    t0 = time.time()
    try:
        r = requests.get(BASE + f, timeout=30)
        print(f"{f or '(index)':24s} {r.status_code} {len(r.content):>8}B {time.time()-t0:.2f}s")
    except Exception as e:
        print(f, "ERR", str(e)[:60])
