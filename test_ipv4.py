"""强制 IPv4 测试 GitHub Pages。"""
import socket
import sys

import requests

sys.stdout.reconfigure(encoding="utf-8")

# 强制 IPv4
_orig = socket.getaddrinfo


def ipv4_only(host, port, family=0, type=0, proto=0, flags=0):
    return _orig(host, port, socket.AF_INET, type, proto, flags)


socket.getaddrinfo = ipv4_only

try:
    r = requests.get("https://jacksun1025.github.io/hw-price/", timeout=20)
    print("status:", r.status_code, "len:", len(r.content))
except Exception as e:
    print("err:", str(e)[:150])
