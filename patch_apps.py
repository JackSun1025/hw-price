"""给 5 个模块页接入 endfield 皮肤：body class + 字体 + 样式链接 + 主题桥。"""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

BASE = r"E:\dsh-home\tools\portal\apps"
PAGES = {
    r"quiz\index.html": "app-quiz",
    r"ui\demo.html": "app-ui",
    r"ui\index.html": "app-uikb",
    r"goose\index.html": "app-goose",
    r"dsp\index.html": "app-dsp",
}

HEAD_ADD = (
    '<script>try{var t=localStorage.getItem("theme");if(t)document.documentElement.dataset.theme=t;}catch(e){}</script>\n'
    '<link rel="stylesheet" href="../../assets/endfield.css">\n'
    '<link rel="stylesheet" href="../../assets/ef-app.css">\n'
)

for rel, cls in PAGES.items():
    p = BASE + "\\" + rel
    t = open(p, encoding="utf-8").read()
    if "ef-app.css" in t:
        print("skip (already patched):", rel)
        continue
    if "</head>" not in t:
        print("NO </head>:", rel)
        continue
    t = t.replace("</head>", HEAD_ADD + "</head>", 1)
    # body class
    def add_cls(m):
        tag = m.group(0)
        if "class=" in tag:
            return re.sub(r'class="([^"]*)"', lambda x: f'class="{x.group(1)} ef {cls}"', tag, count=1)
        return tag[:-1] + f' class="ef {cls}">'
    t2 = re.sub(r"<body[^>]*>", add_cls, t, count=1)
    if t2 == t:
        print("WARN no body changed:", rel)
    open(p, "w", encoding="utf-8").write(t2)
    print("patched:", rel, "| body:", re.search(r"<body[^>]*>", t2).group(0)[:90])
