"""查线上新资源是否到位。"""
import sys

import requests

sys.stdout.reconfigure(encoding="utf-8")

for u in [
    "https://jacksun1025.github.io/hw-price/assets/ef-app.css",
    "https://jacksun1025.github.io/hw-price/apps/quiz/index.html",
    "https://jacksun1025.github.io/hw-price/apps/hw/index.html",
]:
    try:
        r = requests.get(u, timeout=30)
        print(r.status_code, len(r.content), u)
        if "quiz" in u:
            print("  ef-app:", "ef-app.css" in r.text, "| body ef:", 'class="ef app-quiz"' in r.text)
        if "hw" in u:
            print("  ef-app:", "ef-app.css" in r.text, "| body ef:", 'class="ef app-hw"' in r.text)
    except Exception as e:
        print("ERR", str(e)[:60])
