"""统计一个 html 里用到的 class 名。"""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

for p in sys.argv[1:]:
    t = open(p, encoding="utf-8", errors="ignore").read()
    cls = set()
    for m in re.finditer(r'class=["\']([^"\']+)', t):
        for c in m.group(1).split():
            cls.add(c)
    print("=====", p)
    print(" ", ", ".join(sorted(cls))[:2000])
    # 也找内联样式用的颜色
    hexes = re.findall(r"#[0-9a-fA-F]{3,6}", t)
    from collections import Counter
    print("  colors:", Counter(h.lower() for h in hexes).most_common(12))
