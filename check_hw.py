"""检查 hw 图片路径。"""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

p = r"E:\dsh-home\tools\portal\apps\hw\index.html"
t = open(p, encoding="utf-8").read()
print("len:", len(t))
print("imgLocal:", t.count("imgLocal"))
print("../../img:", t.count("../../img"))
print('"img/:', t.count('"img/'))
m = re.search(r'imgLocal[^,]{0,80}', t)
print("sample:", m.group(0) if m else None)
m2 = re.search(r'"img/[a-z]+-\d+\.webp"', t)
print("sample2:", m2.group(0) if m2 else None)
# 数据里有没有 imgLocal 值
m3 = re.search(r'"imgLocal":"[^"]+"', t)
print("sample3:", m3.group(0) if m3 else None)
