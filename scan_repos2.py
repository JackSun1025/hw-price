"""深度扫 tools 下各目录的 package.json repository / 远端信息。"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
root = r"E:\dsh-home\tools"

for d in sorted(os.listdir(root)):
    p = os.path.join(root, d)
    if not os.path.isdir(p):
        continue
    found = []
    for sub in ("", "package.json"):
        pass
    for dirpath, dirs, files in os.walk(p):
        dirs[:] = [x for x in dirs if x not in ("node_modules", ".git", "__pycache__", "venv", "dist", "build")]
        if dirpath.count(os.sep) - p.count(os.sep) > 2:
            dirs[:] = []
        if "package.json" in files:
            try:
                j = json.load(open(os.path.join(dirpath, "package.json"), encoding="utf-8", errors="ignore"))
                repo = j.get("repository")
                if isinstance(repo, dict):
                    repo = repo.get("url")
                if repo:
                    found.append(str(repo))
            except Exception:
                pass
    if found:
        print(f"{d:32s} {sorted(set(found))[:3]}")
