"""检查线上 assets 是否到位。"""
import sys

import requests

sys.stdout.reconfigure(encoding="utf-8")

for u in [
    "https://jacksun1025.github.io/hw-price/assets/endfield.css",
    "https://jacksun1025.github.io/hw-price/assets/fx.js",
    "https://jacksun1025.github.io/hw-price/fonts/Saira.ttf",
]:
    try:
        r = requests.get(u, timeout=30)
        print(r.status_code, len(r.content), u)
    except Exception as e:
        print("ERR", str(e)[:60], u)

r = requests.get("https://api.github.com/repos/JackSun1025/hw-price/contents/assets", timeout=20)
j = r.json()
print("api:", r.status_code, [i["name"] for i in j] if isinstance(j, list) else j.get("message"))
