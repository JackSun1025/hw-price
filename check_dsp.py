"""检查 DSQ 的脚本引用。"""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

t = open(r"E:\dsh-home\tools\portal\apps\dsp\index.html", encoding="utf-8", errors="replace").read()
print("len:", len(t))
for m in re.finditer(r'<script[^>]*src="([^"]+)"', t):
    print("script:", m.group(1))
for m in re.finditer(r'<link[^>]*href="([^"]+)"', t):
    print("link:", m.group(1))
print("--- 尾部 script ---")
idx = t.rfind("<script")
print(t[idx:idx + 800])
