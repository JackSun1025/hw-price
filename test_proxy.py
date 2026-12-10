"""测代理连通性。"""
import sys

import requests

sys.stdout.reconfigure(encoding="utf-8")

PROXY = {"http": "http://127.0.0.1:7897", "https": "http://127.0.0.1:7897"}

tests = [
    ("github.com", "https://github.com"),
    ("api.github.com", "https://api.github.com"),
    ("pages", "https://jacksun1025.github.io/hw-price/"),
    ("google", "https://www.google.com"),
    ("youtube", "https://www.youtube.com"),
]

for name, u in tests:
    try:
        r = requests.get(u, timeout=15, proxies=PROXY)
        print(f"{name}: {r.status_code}")
    except Exception as e:
        print(f"{name}: ERR {str(e)[:80]}")
