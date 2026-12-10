"""检查各 app 公网状态（走代理）。"""
import sys

import requests

sys.stdout.reconfigure(encoding="utf-8")

P = {"http": "http://127.0.0.1:7897", "https": "http://127.0.0.1:7897"}
BASE = "https://jacksun1025.github.io/hw-price/"

for p in ["", "apps/hw/index.html", "apps/ui/index.html", "apps/ui/demo.html", "apps/goose/index.html", "apps/dsp/index.html"]:
    try:
        r = requests.get(BASE + p, timeout=20, proxies=P)
        print(f"{p or '(root)'}: {r.status_code} {len(r.content)}")
    except Exception:
        print(f"{p or '(root)'}: err")
