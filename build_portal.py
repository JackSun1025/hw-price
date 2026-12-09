"""构建 portal：生成 hw + 改图片路径 + 准备好推送。"""
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")

PY = sys.executable
HW = r"E:\dsh-home\tools\hw-price"
PORTAL = r"E:\dsh-home\tools\portal"


def main():
    # 1. 重新生成 hw
    r = subprocess.run([PY, f"{HW}\\make_site5.py"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    print((r.stdout or "")[:200])

    # 2. 读到 portal，替换图片路径
    src = f"{HW}\\out\\index.html"
    dst = f"{PORTAL}\\apps\\hw\\index.html"
    t = open(src, encoding="utf-8").read()
    t2 = t.replace('"img/', '"../../img/')
    open(dst, "w", encoding="utf-8").write(t2)
    print("hw index written:", len(t2), "| img/ replaced:", t.count('"img/'))

    # 3. 确保根 img 存在（从 hw-price/out/img 复制新图）
    src_img = f"{HW}\\out\\img"
    dst_img = f"{PORTAL}\\img"
    os.makedirs(dst_img, exist_ok=True)
    n = 0
    if os.path.isdir(src_img):
        import shutil

        for f in os.listdir(src_img):
            s = os.path.join(src_img, f)
            d = os.path.join(dst_img, f)
            if not os.path.exists(d):
                shutil.copy2(s, d)
                n += 1
    print("new images copied:", n, "| total:", len(os.listdir(dst_img)))


if __name__ == "__main__":
    main()
