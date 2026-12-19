#!/usr/bin/env python3
# 生成全局进度看板 STATUS.md。用法：python3 scripts/status.py
import os
import re
import subprocess
from datetime import datetime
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


OFFICIAL_HOST = ("gov.cn", "samrdprc.org.cn", "cpsc.gov", "justice.gov", "europa.eu", "gov.cy", "opss", "admin.ch", "fsai.ie", "fda.gov", "canada.ca", "conso.gouv.fr",
                # 批次 103：官方原文域（确认均直接承载官方文书，非二手镜像；openstd/std/eur-lex 与已有 gov.cn、europa.eu 重叠，写上便于审计）
                "eur-lex.europa.eu", "ecfr.gov", "federalregister.gov", "codex.fao.org", "codexalimentarius.org", "openstd.samr.gov.cn", "std.samr.gov.cn",
                # 批次 140：逐条核实后的境外监管 / 政府公共机构 / 国家级公益事业单位
                "gov.hk", "gov.uk", "gov.mo", "gov.sg", "oag.ca.gov", "nhtsa.gov", "elsakerhetsverket.se", "ccpc.ie",
                "meti.go.jp", "economie.gouv.fr", "cfsa.net.cn", "cdr-adr.org.cn", "who.int", "ciss.go.kr")
# 批次 283：商业数据库（企业信息 / 招投标 / 工商聚合）只能当线索，不能当证据——
# 它们是对官方文书的二次汇编，页面引用了也只能算 B 级上限。
COMMERCIAL_HOST = ("tianyancha.com", "qcc.com", "shuidi.cn", "aiqicha.baidu.com", "qixin.com", "qimai.cn", "iprdb.com")

REPOST_HOST = ("iesdouyin.com", "douyin.com", "toutiao.com", "weibo.cn", "weibo.com", "baijiahao.baidu.com", "xiaohongshu.com")
MEDIA_HOST = ("cctv.com", "cnr.cn", "gmw.cn", "news.cn", "xinhuanet.com", "people.com.cn", "thepaper.cn", "sina.com.cn", "caixin.com", "jiemian.com",
              # 批次 140：核实为主管单位直属 / 中央主流新闻网站
              "chinanews.com", "ce.cn", "bjd.com.cn", "huanqiu.com", "southcn.com", "nfnews.com", "cctv.cn", "cqn.com.cn",
              "stcn.com", "cs.com.cn", "cnstock.com", "jjckb.cn", "chinadaily.com.cn", "jcrb.com", "legaldaily.com.cn", "ycwb.com",
              "chinanews.com.cn")

# ---- 证据存量分级（E-2）----
# 线索 = 页内标注"（转载摘要，无官方原文链接，仅作线索）"的条目；
# 分类只按关键词与字段特征判定，条目明细不硬编码，人工只维护下面这几组词。
CLUE_MARK = "（转载摘要，无官方原文链接，仅作线索）"
CLUE_S2_KW = r"消委会|消保委|消费者协会|消费者委员会"
CLUE_S2_TEST = r"比较试验|测评|测试|抽查"
CLUE_S1_KW = r"自购|送检|实测|自测|测评|拆解|实验|读数|比较试验"
CLUE_S5_KW = r"致歉|声明|自查|个案|投诉|舆情|财报|业绩|撤店|失联|回应"
CLUE_S3_DOC = r"〔|第\s*\d+\s*期|号|公告|通告|抽查|判决|案例"
CLUE_S3_HINT = r"需登录|不可达|未公开|未上网|已下线|附件|详情页|登录态|无收录|封死"
CLUE_LABEL = {
    "S1": "媒体自购送检 / 实测",
    "S2": "消委会・消保委比较试验",
    "S3": "官方文书未上网 / 检索不可达",
    "S5": "企业声明 / 个案舆情",
    "S9": "未分类（解读 / 科普 / 方法学）",
}
CLUE_ACTION = {
    "S1": "永久保留档（无机关文书，不做点名依据）",
    "S2": "永久保留档（机构比较试验，非行政文书）",
    "S3": "可升级存量：进 `Spec/09-reference/evidence-backlog.md` 逐条取证",
    "S5": "永久保留档（企业单方 / 消费者个案）",
    "S9": "永久保留档（方法学与解读类）",
}

def backlog_split():
    """从 S3 取证台账里读“可升级 / 封死”两档条数，台账不存在则返回 (None, None)。"""
    path = os.path.join(ROOT, "Spec/09-reference/evidence-backlog.md")
    if not os.path.exists(path):
        return None, None
    up = dead = 0
    for line in open(path, encoding="utf-8"):
        if not re.match(r"^\|\s*\d+\s*\|", line):
            continue
        if "**可升级" in line:
            up += 1
        elif "**封死" in line:
            dead += 1
    return up, dead

def classify_clue(s):
    """把一条线索归入 S1 / S2 / S3 / S5 / S9。顺序即优先级。"""
    if re.search(CLUE_S2_KW, s) and re.search(CLUE_S2_TEST, s):
        return "S2"
    if re.search(CLUE_S1_KW, s):
        return "S1"
    if re.search(CLUE_S5_KW, s):
        return "S5"
    m = re.search(r"文号/期号：([^；）]*)", s)
    if m and m.group(1).strip() not in ("无", "—", "") and re.search(CLUE_S3_DOC, m.group(1)):
        return "S3"
    if re.search(CLUE_S3_HINT, s):
        return "S3"
    return "S9"


def _host(u):
    """从 URL 提取主机名：去协议 / 路径 / 端口，剥离尾部标点与中文残留。"""
    h = re.sub(r"^https?://", "", u).split("/")[0].lower()
    h = h.split(":")[0]
    return re.sub(r"[^a-z0-9.\-]", "", h)


def source_segment(t):
    """提取「资料来源」章节正文（到下一个二级标题为止）；无该节则返回全文。"""
    m = re.search(r"^##+ .*资料来源.*$", t, re.M)
    if not m:
        return t
    seg = t[m.end():]
    nx = re.search(r"^## ", seg, re.M)
    return seg[: nx.start()] if nx else seg


def grade_page(t):
    """页面证据等级：只按「资料来源」节内链接判定，与 CI E6 守门口径一致。"""
    return evidence(source_segment(t))[3]


def evidence(s):
    """返回 (外链数, 官方数, 转载数, 等级)。A=官方≥2；B=官方1或权威媒体≥1；C=仅转载/无外链。"""
    urls = re.findall(r"\]\((https?://[^)]+)\)", s) + re.findall(r"<(https?://[^>]+)>", s)
    off = rep = med = com = 0
    for u in urls:
        h = _host(u)
        if any(h.endswith(x) for x in COMMERCIAL_HOST):
            com += 1
            continue
        if any(h.endswith(x) for x in OFFICIAL_HOST):
            off += 1
        elif any(h.endswith(x) for x in REPOST_HOST):
            rep += 1
        elif any(h.endswith(x) for x in MEDIA_HOST):
            med += 1
    # 商业数据库不能单独把页面撑到 A：只要引用过，最高 B
    if off >= 2 and com == 0:
        lv = "A"
    elif off >= 1 or med >= 1 or com >= 1:
        lv = "B"
    else:
        lv = "C"
    return len(urls), off, rep, lv

# ---- 行级引用覆盖率（启发式，只用来定位“行内没复述文号”的页，不参与 A/B/C 分级）----
ROW_STRICT = re.compile(
    r"〔\d{4}〕|第\s*\d+\s*期|决定书|判决|裁定"
    r"|https?://[^)\s]*(gov\.cn|samr|europa\.eu|ecfr\.gov|fda\.gov|canada\.ca|gov\.uk|who\.int)")
ROW_DOC = re.compile(r"通报|通告|公告|公示|召回|处罚|责令|立案|核查处置|风险监测|抽检|检验|约谈")


def named_rows(t):
    """取每个「点名」小节下表格的数据行。

    表头判定改为按结构：**紧挨分隔行（|---|）上面那一行就是表头**，不再靠首列白名单。
    批次 407 用例：`kids-clothing.md` 2.1 把表头首列从「产品」改成「标称生产单位」后，
    白名单认不出表头，表头被当成数据行，全库点名行凭空 +1；结构性判定可避免这类漂移。
    """
    rows = []
    for m in re.finditer(r"^##+ .*点名.*$", t, re.M):
        seg = t[m.end():]
        nx = re.search(r"^## ", seg, re.M)
        seg = seg[: nx.start()] if nx else seg
        lines = seg.split("\n")
        header = set()
        for i, line in enumerate(lines):
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cells and set("".join(cells)) <= set("-: "):
                for j in range(i - 1, -1, -1):
                    if lines[j].startswith("|"):
                        header.add(j)
                        break
        for i, line in enumerate(lines):
            if i in header or not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not cells or set("".join(cells)) <= set("-: "):
                continue
            rows.append(line)
    return rows


def row_stats(pages):
    """按目录汇总点名行的行内引用情况。"""
    tot = strict = doc = 0
    per = defaultdict(lambda: [0, 0, 0])
    thin = []
    for p in pages:
        try:
            t = open(os.path.join(ROOT, p), encoding="utf-8").read()
        except Exception:
            continue
        rows = named_rows(t)
        if not rows:
            continue
        a = sum(1 for r in rows if ROW_STRICT.search(r))
        b = sum(1 for r in rows if ROW_DOC.search(r))
        tot += len(rows)
        strict += a
        doc += b
        d = p.split(os.sep)[1] if os.sep in p else "Spec"
        per[d][0] += len(rows)
        per[d][1] += a
        per[d][2] += b
        if len(rows) >= 6:
            thin.append((len(rows) - a, len(rows), a, p))
    thin.sort(reverse=True)
    return tot, strict, doc, per, thin


def page_date(path):
    """看板日期＝页内版本头声明的「更新：YYYY-MM-DD」。

    批次 402：原实现取该页最后一次 git 提交日期，但本地是“改页 → 跑 status.py → 提交”，
    生成看板时新版还没进库，CI 里同一页却能取到新提交日，于是每个改页的提交都会把 CI 染红
    （2026-12-14 批次 401 实测失败）。改为以页内版本头为主口径：本地与 CI 读到同一份文件，
    结果必然一致；老页没写「更新」时再退回 git 提交日期、最后退回 mtime。
    """
    try:
        head = open(path, encoding="utf-8").read(1200)
    except Exception:
        head = ""
    m = re.search(r"更新：(\d{4}-\d{2}-\d{2})", head)
    if m:
        return m.group(1)
    return last_commit_date(path)

def last_commit_date(path):
    """兜底：取该页最后一次提交日期；取不到（浅克隆 / 未提交）时退回文件 mtime，避免看板出现空日期。"""
    try:
        d = subprocess.check_output(
            ["git", "log", "-1", "--format=%ad", "--date=short", "--", path],
            cwd=ROOT, text=True).strip()
    except Exception:
        d = ""
    if not d:
        try:
            d = datetime.fromtimestamp(os.path.getmtime(path)).strftime("%Y-%m-%d")
        except Exception:
            d = "—"
    return d

def _ver_tuple(v):
    return tuple(int(x) for x in v.split("."))

def parse(path):
    """读取页内版本头；没有头的旧页按 ✅ v1.0 处理。"""
    s = open(path, encoding="utf-8").read()
    m = re.search(r"版本：v(\d+(?:\.\d+)?)\s*｜\s*状态：(📄|🟡|✅)?\s*([^｜\n]*)", s)
    if m:
        ver = "v" + m.group(1)
        done = _ver_tuple(m.group(1)) >= (1, 0)
        icon = m.group(2) or ("✅" if done else "📄")
        return icon, ver
    return "✅", "v1.0"

# 台账页：只登记线索取证结论，不计入正文页数，也不参与 A/B/C 与官方占比统计
NON_PAGE = (
    "Spec/09-reference/evidence-backlog.md",
    "Spec/09-reference/coverage-plan.md",  # 台账页：记录批次进度，本身不是品类页
)

def main():
    pages = []
    for root, _, files in os.walk(os.path.join(ROOT, "Spec")):
        for f in files:
            if f.endswith(".md"):
                p = os.path.relpath(os.path.join(root, f), ROOT)
                if p.replace(os.sep, "/") in NON_PAGE:
                    continue
                pages.append(p)
    pages.sort()

    cat = defaultdict(lambda: defaultdict(int))
    detail = OrderedDict()
    for p in pages:
        icon, ver = parse(os.path.join(ROOT, p))
        d = p.split(os.sep)[1] if os.sep in p else "Spec"
        cat[d]["total"] += 1
        cat[d][icon] += 1
        detail.setdefault(d, []).append((p, icon, ver, page_date(p)))

    ev = []
    ev_tot = defaultdict(int)
    rep_pages = []
    for p in pages:
        whole = open(os.path.join(ROOT, p), encoding="utf-8").read()
        e = evidence(whole)
        ev.append((e[0], e[1], e[2], grade_page(whole)))
        ev_tot[ev[-1][3]] += 1
        if e[2] > 0:
            rep_pages.append(p)
    clue_counts = defaultdict(int)
    clue_pages = defaultdict(set)
    for p in pages:
        for line in open(os.path.join(ROOT, p), encoding="utf-8"):
            if CLUE_MARK in line:
                code = classify_clue(line)
                clue_counts[code] += 1
                clue_pages[code].add(p)

    total = len(pages)
    done = sum(v["✅"] for v in cat.values())
    part = sum(v["🟡"] for v in cat.values())
    skel = sum(v["📄"] for v in cat.values())

    L = []
    L.append("# 全局进度看板")
    L.append("")
    L.append(f"> 自动生成：`python3 scripts/status.py`。共 **{total}** 页：✅ 完成 **{done}**｜🟡 部分点名 **{part}**｜📄 骨架 **{skel}**，完成率 **{done*100/total:.0f}%**。")
    L.append("> 版本规则：v0.1 骨架（无点名）→ v0.5 部分点名（≥1 主体）→ v1.0 完成（≥3 主体＋官方来源）→ 每轮 +0.1。")
    L.append("> 当前阶段：**E**（E1 发布闭环 → E2 证据存量分级 → E3 覆盖矩阵＋补页 → E4 月度官方 feed → E5 可读性 → E6 质量守门）；阶段 A–D 已收尾，设计见 `ROADMAP.md` v2.0。")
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
    L.append("## 二、证据质量看板")
    L.append("")
    L.append("> 定义：分级只统计「资料来源」章节内链接——**A** = 来源节含 ≥2 条官方原始文书链接（gov.cn / 总局 / 召回中心 / 海外监管）；**B** = 1 条官方或权威媒体（央视、央广、新华社、人民网、光明网）；**C** = 仅有自媒体/短视频转载或无外链。官方原文域含欧盟 EUR-Lex、美国 eCFR/Federal Register、Codex 官方文本域（codex.fao.org / codexalimentarius.org），另含国家标准全文公开系统（openstd/std.samr）。")
    L.append("")
    L.append("| 证据等级 | 页数 | 占比 | 含义 |")
    L.append("| ---- | ---: | ---: | ---- |")
    for lv, note in (("A", "可直接引用原始文书"), ("B", "权威媒体转述，可作依据"), ("C", "需补官方文书（下一阶段 P0）")):
        n = ev_tot.get(lv, 0)
        L.append(f"| {lv} | {n} | {n*100/total:.0f}% | {note} |")
    L.append(f"| **合计** | **{total}** | **100%** | — |")
    L.append("")
    L.append("- 分级以**页**为单位：A 级只表示该页「资料来源」节有 ≥2 条官方原文，**不代表点名表每一行都有文书**——`08-boycott` 的用工歧视 / 价值观类条目多以媒体调查为据，按行引用前须回到原链核对。")
    L.append(f"- 全库外链 **{sum(e[0] for e in ev)}** 条；官方原始链接 **{sum(e[1] for e in ev)}** 条；自媒体/短视频转载链接 **{sum(e[2] for e in ev)}** 条。")
    L.append(f"- 仍含转载来源的页面 **{len(rep_pages)}** 页，清单见 `README.md` 末尾说明；优先处理清单：")
    L.append("")
    for p in rep_pages[:12]:
        L.append(f"  - `{p}`")
    if len(rep_pages) > 12:
        L.append(f"  - 其余 {len(rep_pages)-12} 页见 `Spec/09-reference/backlog.md` 阶段 A 清单")
    L.append("")
    rt, rs, rd_, rper, thin = row_stats(pages)
    L.append("### 行级引用覆盖率（启发式，不参与分级）")
    L.append("")
    L.append("> 口径：以「点名」小节表格的**数据行**为单位，看行内有没有写清出处——**强锚点**＝文号（`〔2026〕N 号`）/ 期号 / 决定书・判决・裁定 / 官方域链接；**文书用语**＝通报、通告、公告、公示、召回、处罚、责令、立案、核查处置、风险监测、抽检、检验。两者都不带的行走「只写了事实、出处留在本页资料来源节」，引用前须回来源节核对。**本节只用来定位行内引用最薄的页，不改变 A/B/C 分级**（分级仍只看「资料来源」节）。")
    L.append("")
    L.append("| 目录 | 点名行 | 强锚点 | 至少含文书用语 |")
    L.append("| ---- | ---: | ---: | ---: |")
    for d in sorted(rper):
        n, a, b = rper[d]
        L.append(f"| `{d}` | {n} | {a}（{a*100/n:.0f}%） | {b}（{b*100/n:.0f}%） |")
    L.append(f"| **合计** | **{rt}** | **{rs}（{rs*100/rt:.0f}%）** | **{rd_}（{rd_*100/rt:.0f}%）** |")
    L.append("")
    L.append(f"- 全库点名行 **{rt}** 条：行内带强锚点 **{rs}** 条、带文书用语 **{rd_}** 条；其余行靠本页来源节回溯。")
    L.append("- 行内引用缺口最大的 6 页（≥6 行、不含索引目录，按无锚点行数降序），补文号优先从这里挑：")
    L.append("")
    shown = 0
    for gap, n, a, p in thin:
        if p.replace(os.sep, "/").startswith("Spec/09-reference/"):
            continue
        L.append(f"  - `{p}`（{n} 行，其中 {gap} 行无强锚点）")
        shown += 1
        if shown >= 6:
            break
    L.append("")
    clue_total = sum(clue_counts.values())
    keep = sum(clue_counts.get(c, 0) for c in ("S1", "S2", "S5", "S9"))
    upg = clue_counts.get("S3", 0)
    L.append("## 三、证据存量分级")
    L.append("")
    L.append("> 口径：**线索** = 页内标注“（转载摘要，无官方原文链接，仅作线索）”的条目；按关键词与“文号/期号 / 机关 / 试过入口”字段特征自动归类——**S1** 媒体自购送检与实测、**S2** 消委会・消保委比较试验、**S3** 官方文书未上网或检索不可达、**S5** 企业声明与个案舆情、**S9** 解读 / 科普 / 方法学等无法归入前四类者。")
    L.append("")
    L.append("| 档 | 含义 | 条数 | 涉及页 | 处置 |")
    L.append("| ---- | ---- | ---: | ---: | ---- |")
    for code in ("S1", "S2", "S3", "S5", "S9"):
        L.append(f"| {code} | {CLUE_LABEL[code]} | {clue_counts.get(code, 0)} | {len(clue_pages.get(code, []))} | {CLUE_ACTION[code]} |")
    L.append(f"| **合计** | 线索总数 | **{clue_total}** | — | — |")
    L.append("")
    up_n, dead_n = backlog_split()
    if up_n is None:
        L.append(f"- **可升级存量（S3）**：**{upg}** 条 —— 逐条机关、文号、已试入口与结论见 `Spec/09-reference/evidence-backlog.md`。")
    else:
        L.append(f"- **可升级存量（S3）**：**{upg}** 条 —— 其中**需登录态可升级 {up_n}** 条、**已封死 {dead_n}** 条（KPI 线：需登录态 ≤10，当前 {up_n}）。逐条机关、文号、已试入口与结论见 `Spec/09-reference/evidence-backlog.md`。")
    L.append(f"- **永久保留量（S1＋S2＋S5＋S9）**：**{keep}** 条（S1 {clue_counts.get('S1', 0)} / S2 {clue_counts.get('S2', 0)} / S5 {clue_counts.get('S5', 0)} / S9 {clue_counts.get('S9', 0)}）——这些档位不产机关文书，永久作线索保留，不参与点名。")
    L.append(f"- 线索总数 **{clue_total}** 条 ＝ 各档之和，随页面增删自动重算。")
    L.append("- 本节是 S1–S9 各档条数的**唯一出处**；`backlog.md`、`ROADMAP.md` 等处只引用本节，不另存数字。")
    L.append("")
    L.append("## 四、P0 / P1 任务完成情况")
    L.append("")
    L.append("| 优先级 | 专题 | 页面 | 状态 | 版本 | 更新 |")
    L.append("| ---- | ---- | ---- | ---- | ---- | ---- |")
    for pri, name, p in TASKS:
        full = os.path.join(ROOT, p)
        if not os.path.exists(full):
            L.append(f"| {pri} | {name} | `{p}` | ❌ 未建 | — | — |")
            continue
        icon, ver = parse(full)
        L.append(f"| {pri} | {name} | [{os.path.basename(p)}]({p}) | {icon} | {ver} | {page_date(p)} |")
    L.append("")
    L.append("## 五、全部页面明细")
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
