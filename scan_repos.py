"""扫 tools 目录下各工具是否有 GitHub 来源线索。"""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
root = r"E:\dsh-home\tools"

for d in sorted(os.listdir(root)):
    p = os.path.join(root, d)
    if not os.path.isdir(p):
        continue
    hits = set()
    for f in ("README.md", "readme.md", "README.txt", "package.json", "pyproject.toml", "manifest.json"):
        fp = os.path.join(p, f)
        if os.path.exists(fp):
            try:
                t = open(fp, encoding="utf-8", errors="ignore").read()[:8000]
                for m in re.findall(r"https?://github\.com/[\w\-\.]+/[\w\-\.]+", t):
                    hits.add(m.rstrip("/"))
            except Exception:
                pass
    if hits:
        print(f"{d:32s} {sorted(hits)[:3]}")
