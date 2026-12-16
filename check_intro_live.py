"""查线上 index.html 是否已含 intro。"""
import sys
import time

import requests

sys.stdout.reconfigure(encoding="utf-8")
r = requests.get("https://jacksun1025.github.io/hw-price/?_=" + str(int(time.time())), timeout=30)
t = r.text
print(r.status_code, len(t))
print("has intro:", 'id="intro"' in t, "| no-intro:", "no-intro" in t)
