"""把能力自测网站装进 portal/apps/quiz，并检查依赖。"""
import os
import re
import shutil
import sys

sys.stdout.reconfigure(encoding="utf-8")

SRC = r"E:\dsh-home\tools\能力自测"
DST = r"E:\dsh-home\tools\portal\apps\quiz"

html = open(os.path.join(SRC, "index.html"), encoding="utf-8", errors="replace").read()
print("sw register:", "serviceWorker" in html)
print("script srcs:", re.findall(r'<script[^>]*src="([^"]+)"', html)[:6])
print("link hrefs:", re.findall(r'<link[^>]*href="([^"]+)"', html)[:4])
print("local file refs:", sorted(set(re.findall(r'(?:src|href)="(?!http)([^"]+)"', html)))[:12])

os.makedirs(DST, exist_ok=True)
copied = 0
for name in os.listdir(SRC):
    src = os.path.join(SRC, name)
    if not os.path.isfile(src):
        continue
    if name.endswith((".html", ".js", ".json", ".css", ".png", ".svg", ".ico", ".webp")):
        shutil.copy2(src, os.path.join(DST, name))
        copied += 1
print("copied:", copied)
total = sum(os.path.getsize(os.path.join(DST, f)) for f in os.listdir(DST))
print("size MB:", round(total / 1024 / 1024, 2))
