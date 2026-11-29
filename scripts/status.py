#!/usr/bin/env python3
# 生成全局进度看板 STATUS.md。用法：python3 scripts/status.py
import os, re, subprocess
from collections import defaultdict, OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 本轮 P0/P1 任务清单与路径（与 Spec/09-reference/backlog.md 对应）
TASKS = [
    ("P0", "儿童安全座椅", "Spec/06-kids/safety-seat.md"),
    ("P0", "婴儿推车", "Spec/06-kids/stroller.md"),
    ("P0", "儿童玩具", "Spec/06-kids/toys.md"),
    ("P0", "婴儿纸尿裤", "Spec/06-kids/diapers.md"),
    ("P0", "学生文具/书包/书皮", "Spec/06-kids/school-supplies.md"),
    ("P0", "护眼台灯", "Spec/06-kids/study-lamp.md"),
    ("P0", "充电宝/锂电池", "Spec/05-daily-use/power-bank.md"),
    ("P0", "燃气灶/热水器", "Spec/03-living/gas-appliance.md"),
    ("P0", "家用净水器", "Spec/03-living/water-purifier.md"),
    ("P0", "保健品", "Spec/01-food/supplements.md"),
    ("P0", "宠物食品", "Spec/01-food/pet-food.md"),
    ("P1", "食用油", "Spec/01-food/cooking-oil.md"),
    ("P1", "大米", "Spec/01-food/rice.md"),
    ("P1", "酱油", "Spec/01-food/soy-sauce.md"),
    ("P1", "蜂蜜", "Spec/01-food/honey.md"),
    ("P1", "月饼粽子包装", "Spec/01-food/mooncake-packaging.md"),
    ("P1", "空气炸锅", "Spec/03-living/air-fryer.md"),
    ("P1", "电饭煲/压力锅", "Spec/03-living/rice-cooker.md"),
    ("P1", "取暖器", "Spec/03-living/heater.md"),
    ("P1", "加湿器", "Spec/03-living/humidifier.md"),
    ("P1", "洗手液/消毒液", "Spec/05-daily-use/hand-wash.md"),
    ("P1", "防晒霜", "Spec/05-daily-use/sunscreen.md"),
    ("P1", "面膜", "Spec/05-daily-use/mask.md"),
    ("P1", "儿童牙膏", "Spec/05-daily-use/kids-toothpaste.md"),
    ("P1", "头盔", "Spec/03-living/helmet.md"),
    ("P1", "儿童泳圈", "Spec/03-living/swim-ring.md"),
    ("P1", "滑板车/平衡车", "Spec/03-living/scooter.md"),
    ("P1", "板材/涂料", "Spec/03-living/board-paint.md"),
    ("P1", "床垫", "Spec/03-living/mattress.md"),
    ("P1", "瓷砖/石材", "Spec/03-living/tile.md"),
    ("P1", "智能门锁", "Spec/03-living/smart-lock.md"),
]

CAT_NAMES = {
    "01-food": "食品 / 入口",
    "02-clothing": "服装",
    "03-living": "居家 / 家电 / 出行硬件",
    "04-travel": "出行",
    "05-daily-use": "日化 / 日用",
    "06-kids": "儿童",
    "07-services": "服务 / 预付",
    "08-boycott": "抵制类",
    "09-reference": "方法与索引",
}

def last_commit_date(path):
    try:
        return subprocess.check_output(
            ["git", "log", "-1", "--format=%ad", "--date=short", "--", path],
            cwd=ROOT, text=True).strip()
    except Exception:
        return "—"

def parse(path):
    """读取页内版本头；没有头的旧页按 ✅ v1.0 处理。"""
    s = open(path, encoding="utf-8").read()
    m = re.search(r"版本：v(\d+(?:\.\d+)?)\s*｜\s*状态：(📄|🟡|✅)?\s*([^｜\n]*)", s)
    if m:
        ver = "v" + m.group(1)
        icon = m.group(2) or ""
        return icon or ("✅" if ver >= "v1.0" else "📄"), ver
    return "✅", "v1.0"

def main():
    pages = []
    for root, _, files in os.walk(os.path.join(ROOT, "Spec")):
        for f in files:
            if f.endswith(".md"):
                p = os.path.relpath(os.path.join(root, f), ROOT)
                pages.append(p)
    pages.sort()

    cat = defaultdict(lambda: defaultdict(int))
    detail = OrderedDict()
    for p in pages:
        icon, ver = parse(os.path.join(ROOT, p))
        d = p.split(os.sep)[1] if os.sep in p else "Spec"
        cat[d]["total"] += 1
        cat[d][icon] += 1
        detail.setdefault(d, []).append((p, icon, ver, last_commit_date(p)))

    total = len(pages)
    done = sum(v["✅"] for v in cat.values())
    part = sum(v["🟡"] for v in cat.values())
    skel = sum(v["📄"] for v in cat.values())

    L = []
    L.append("# 全局进度看板")
    L.append("")
    L.append(f"> 自动生成：`python3 scripts/status.py`。共 **{total}** 页：✅ 完成 **{done}**｜🟡 部分点名 **{part}**｜📄 骨架 **{skel}**，完成率 **{done*100/total:.0f}%**。")
    L.append("> 版本规则：v0.1 骨架（无点名）→ v0.5 部分点名（≥1 主体）→ v1.0 完成（≥3 主体＋官方来源）→ 每轮 +0.1。")
    L.append("")
    L.append("## 一、按分类统计")
    L.append("")
    L.append("| 分类 | 总页 | ✅ 完成 | 🟡 部分 | 📄 骨架 | 完成率 |")
    L.append("| ---- | ---: | ---: | ---: | ---: | ---: |")
    for d in sorted(cat):
        v = cat[d]
        L.append(f"| {CAT_NAMES.get(d, d)}（`{d}`） | {v['total']} | {v['✅']} | {v['🟡']} | {v['📄']} | {v['✅']*100/v['total']:.0f}% |")
    L.append(f"| **合计** | **{total}** | **{done}** | **{part}** | **{skel}** | **{done*100/total:.0f}%** |")
    L.append("")
    L.append("## 二、P0 / P1 任务完成情况")
    L.append("")
    L.append("| 优先级 | 专题 | 页面 | 状态 | 版本 | 更新 |")
    L.append("| ---- | ---- | ---- | ---- | ---- | ---- |")
    for pri, name, p in TASKS:
        full = os.path.join(ROOT, p)
        if not os.path.exists(full):
            L.append(f"| {pri} | {name} | `{p}` | ❌ 未建 | — | — |")
            continue
        icon, ver = parse(full)
        L.append(f"| {pri} | {name} | [{os.path.basename(p)}]({p}) | {icon} | {ver} | {last_commit_date(p)} |")
    L.append("")
    L.append("## 三、全部页面明细")
    L.append("")
    for d in sorted(detail):
        L.append(f"### {CAT_NAMES.get(d, d)}（`{d}`）")
        L.append("")
        L.append("| 页面 | 状态 | 版本 | 最近更新 |")
        L.append("| ---- | ---- | ---- | ---- |")
        for p, icon, ver, date in detail[d]:
            L.append(f"| [{os.path.basename(p)}]({p}) | {icon} | {ver} | {date} |")
        L.append("")

    open(os.path.join(ROOT, "STATUS.md"), "w", encoding="utf-8").write("\n".join(L))
    print(f"{total} pages | done {done} part {part} skeleton {skel}")

if __name__ == "__main__":
    main()
