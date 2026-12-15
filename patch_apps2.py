"""收尾补丁：主题桥默认 light；dsp 主题 key 同步；hw 图表换中性色。"""
import sys

sys.stdout.reconfigure(encoding="utf-8")

BASE = r"E:\dsh-home\tools\portal\apps"
FILES = [
    BASE + r"\quiz\index.html",
    BASE + r"\ui\demo.html",
    BASE + r"\ui\index.html",
    BASE + r"\goose\index.html",
    BASE + r"\dsp\index.html",
]

OLD_BRIDGE = 'try{var t=localStorage.getItem("theme");if(t)document.documentElement.dataset.theme=t;}catch(e){}'
NEW_BRIDGE = 'try{document.documentElement.dataset.theme=localStorage.getItem("theme")||"light";}catch(e){}'

for p in FILES:
    t = open(p, encoding="utf-8").read()
    if OLD_BRIDGE in t:
        t = t.replace(OLD_BRIDGE, NEW_BRIDGE)
        print("bridge updated:", p.split("\\apps\\")[1])
    # dsp 主题 key 同步
    if p.endswith("dsp\\index.html"):
        t = t.replace("localStorage.setItem('dsq-theme', next);",
                      "localStorage.setItem('dsq-theme', next);localStorage.setItem('theme', next);")
    open(p, "w", encoding="utf-8").write(t)

# hw 模板：bridge + 图表中性色
hw = r"E:\dsh-home\tools\hw-price\make_site5.py"
t = open(hw, encoding="utf-8").read()
t = t.replace(
    '<script>try{var t=localStorage.getItem("theme");if(t)document.documentElement.dataset.theme=t;}catch(e){}</script>',
    '<script>try{document.documentElement.dataset.theme=localStorage.getItem("theme")||"light";}catch(e){}</script>',
)
# 柱状图 + 折线配色换成中性灰阶
t = t.replace("itemStyle: {color: '#5b6bff', borderRadius: [3,3,0,0]}", "itemStyle: {color: '#7a7a7a'}")
t = t.replace("['#5b6bff','#e5534b','#2da44e','#f59e0b','#8b5cf6']", "['#161616','#5c5c5c','#8a8a8a','#a6a6a6','#c0c0c0']")
t = t.replace("color: '#8a8f98'", "color: '#8a8a8a'")
t = t.replace("color:'#ececf0'", "color:'#d9d9d6'")
t = t.replace("color:'#f3f4f6'", "color:'#ececea'")
t = t.replace("color: '#c5c8ce'", "color: '#a0a0a0'")
t = t.replace("fill: '#c5c8ce'", "fill: '#a0a0a0'")
open(hw, "w", encoding="utf-8").write(t)
print("hw template patched")
