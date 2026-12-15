"""统一 hw 的主题存储 key 为 theme（与 portal 一致）。"""
import sys

sys.stdout.reconfigure(encoding="utf-8")

p = r"E:\dsh-home\tools\hw-price\make_site5.py"
t = open(p, encoding="utf-8").read()
n = t.count("hw-theme")
print("hw-theme count:", n)
t = t.replace("'hw-theme'", "'theme'")
open(p, "w", encoding="utf-8").write(t)
print("replaced:", n)
