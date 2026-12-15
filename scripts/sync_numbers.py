#!/usr/bin/env python3
"""把 README / quick-lookup / coverage-matrix / backlog 里手写的数字，统一改写成当前真实值。

背景：这批数字以前靠人记，改完正文忘了改首页，结果 README 写 331 页、实际 341 页。
现在的口径是——**所有能算出来的数字都从仓库现状算，不手写**；CI 跑一遍本脚本，
只要 `git diff` 不为空就说明有人手改了数字或忘了跑，直接失败。

能同步的：
  1. README 顶部「数字：…」整行（页数 / 完成数 / A·B·C / 外链 / 图片张数）
  2. README 目录列表各「—— N 页」
  3. README 第 2 步「N 条场景速查」
  4. quick-lookup 开头两处「N 条高频场景（五张表）」
  5. quick-lookup 第六节「全量页入口（N 页）」与各 `### 标题（dir，N 页）`
  6. coverage-matrix 两处总页数
  7. backlog 第一节标题的总页数

用法：python3 scripts/sync_numbers.py [--check]
  --check 只比对不改写，有差异返回 1（CI 用）
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import status as st  # noqa: E402

CHECK = "--check" in sys.argv

DIRS = ["01-food", "02-clothing", "03-living", "04-travel",
        "05-daily-use", "06-kids", "07-services", "08-boycott", "09-reference"]


def read(p):
    return open(os.path.join(ROOT, p), encoding="utf-8").read()


def write(p, s):
    with open(os.path.join(ROOT, p), "w", encoding="utf-8") as f:
        f.write(s)


def page_files():
    out = []
    for root, _, files in os.walk(os.path.join(ROOT, "Spec")):
        for f in files:
            if not f.endswith(".md"):
                continue
            p = os.path.relpath(os.path.join(root, f), ROOT).replace(os.sep, "/")
            if p in st.NON_PAGE:
                continue
            out.append(p)
    return sorted(out)


def stats():
    pages = page_files()
    a = b = c = 0
    links = off = rep = md_links = 0
    for p in pages:
        whole = read(p)
        # 外链按全页算（与 STATUS.md 的“全库外链”同口径）；等级只看「资料来源」节
        md_only = len(re.findall(r"\]\((https?://[^)]+)\)", whole))
        auto = len(re.findall(r"<(https?://[^>]+)>", whole))
        links += md_only + auto
        md_links += md_only
        n, o, r, lv = st.evidence(st.source_segment(whole))
        off += o
        rep += r
        a += lv == "A"
        b += lv == "B"
        c += lv == "C"
    per_dir = {d: sum(1 for p in pages if p.split("/")[1] == d) for d in DIRS}
    cards = len(glob.glob(os.path.join(ROOT, "Spec/09-reference/assets/verdict-card-*.png")))
    return dict(total=len(pages), a=a, b=b, cc=c, links=links, md_links=md_links, off=off, rep=rep,
                per_dir=per_dir, cards=cards)


def link_stats():
    """站内互链 / 配图条数：与 check_links.py 同口径（全库 .md，跳过 .git 与 .github）。"""
    LINK_RE = re.compile(r"\]\((?!https?://)([^)\s]+?\.md)(?:#[^)]*)?\)")
    IMG_RE = re.compile(r"!\[[^\]]*\]\((?!https?://)([^)\s]+)\)")
    links = images = 0
    for dirpath, dirnames, files in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in (".git", ".github")]
        for name in files:
            if not name.endswith(".md"):
                continue
            try:
                text = open(os.path.join(dirpath, name), encoding="utf-8").read()
            except (UnicodeDecodeError, OSError):
                continue
            links += len(LINK_RE.findall(text))
            images += len(IMG_RE.findall(text))
    return dict(links=links, images=images)


def cities_stats():
    """地级市底册计数：直接读 data/cities-2026.csv，不手写。"""
    import csv
    from collections import Counter
    path = os.path.join(ROOT, "data/cities-2026.csv")
    if not os.path.exists(path):
        return None
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    c = Counter(r["status"] for r in rows)
    return dict(total=len(rows), full=c.get("已核·数齐", 0), issue=c.get("已核·仅期号", 0),
                part=c.get("部分", 0), none=c.get("未核", 0),
                stale=sum(1 for r in rows if r["stale90"].strip() == "1"))


def table_rows(md, section_start, section_end=None):
    """数某个二级标题下、以 | 开头且非表头/分隔行的行数。"""
    body = md[section_start:section_end]
    n = 0
    for line in body.splitlines():
        if not line.startswith("|"):
            continue
        cells = [x.strip() for x in line.strip().strip("|").split("|")]
        if not cells or cells[0] in ("",) or set(cells[0]) <= set("-: "):
            continue
        if cells[0] in ("场景", "品类", "入口", "表"):
            continue
        n += 1
    return n


def main():
    s = stats()
    changed = []
    # 总局期页数 = samr-2026-*.md 减去索引页（期数不再手写）
    periods = len(glob.glob(os.path.join(ROOT, "Spec/09-reference/samr/samr-2026-*.md"))) - 1

    # ---- 1/3 README ----
    rd = read("README.md")
    old = rd
    rd = re.sub(
        r"> 数字：\*\*\d+ 页\*\*（✅ 完成 \d+｜🟡 \d+｜📄 \d+，\d+%）｜证据 \*\*A \d+ · B \d+ · C \d+\*\*｜外链 \*\*\d+\*\* 条，图片 \*\*\d+\*\* 张",
        f"> 数字：**{s['total']} 页**（✅ 完成 {s['total']}｜🟡 0｜📄 0，100%）"
        f"｜证据 **A {s['a']} · B {s['b']} · C {s['cc']}**｜外链 **{s['links']}** 条，图片 **{s['cards']}** 张",
        rd)
    for d, n in s["per_dir"].items():
        rd = re.sub(rf"(\]\(Spec/{d}\) —— )\d+( 页)", rf"\g<1>{n}\g<2>", rd)
    ql_md = read("Spec/09-reference/quick-lookup.md")
    # 场景速查条数 = 前五节表格行数合计
    starts = [m.start() for m in re.finditer(r"^## [一二三四五]、", ql_md, re.M)]
    sec6 = ql_md.index("## 六、")
    scenes = 0
    for i, st_pos in enumerate(starts):
        end = starts[i + 1] if i + 1 < len(starts) else sec6
        scenes += table_rows(ql_md, st_pos, end)
    rd = re.sub(r"—— \d+ 条场景速查", f"—— {scenes} 条场景速查", rd)
    if periods > 0:
        rd = re.sub(r"\d+ 期通报页的", f"{periods} 期通报页的", rd)
    if rd != old:
        changed.append("README.md")
        if not CHECK:
            write("README.md", rd)

    # ---- 4/5 quick-lookup ----
    ql = read("Spec/09-reference/quick-lookup.md")
    old = ql
    ql = re.sub(r"本页共收录 \d+ 条高频场景（五张表）", f"本页共收录 {scenes} 条高频场景（五张表）", ql)
    # 全量入口页数 = 第六节的项目符号条数
    tail = ql[ql.index("## 六、"):]
    entries = len(re.findall(r"^- \[", tail, re.M))
    ql = re.sub(r"## 六、全量页入口（\d+ (?:页|条)，按目录）",
                f"## 六、全量页入口（{entries} 条，按目录）", ql)
    for d, n in s["per_dir"].items():
        ql = re.sub(rf"(（{d}，)\d+( 页）)", rf"\g<1>{n}\g<2>", ql)
    if ql != old:
        changed.append("Spec/09-reference/quick-lookup.md")
        if not CHECK:
            write("Spec/09-reference/quick-lookup.md", ql)

    # ---- 6 coverage-matrix ----
    cm = read("Spec/09-reference/coverage-matrix.md")
    old = cm
    # 批次 411：这里原来回写「（YYYY-MM-DD，N 页）」。日期取的是**跑脚本那天**，
    # 一旦「本地跑脚本」与「提交」跨零点（批次 409 就是这样：12-14 跑、12-15 提交），
    # CI 必红。日期对读者没有增量信息（STATUS.md 自带生成日），直接去掉，只留页数。
    cm = re.sub(r"（(?:\d{4}-\d{2}-\d{2}，)?\d+ 页）", f"（{s['total']} 页，口径与 STATUS.md 同源）", cm)
    cm = re.sub(r"为准：\*\*\d+ 页\*\*", f"为准：**{s['total']} 页**", cm)
    cm = re.sub(r"为准：A \d+ / B \d+ / C \d+", f"为准：A {s['a']} / B {s['b']} / C {s['cc']}", cm)
    if cm != old:
        changed.append("Spec/09-reference/coverage-matrix.md")
        if not CHECK:
            write("Spec/09-reference/coverage-matrix.md", cm)

    # ---- 7 backlog ----
    bl = read("Spec/09-reference/backlog.md")
    old = bl
    bl = re.sub(r"## 一、现状（\d+ 页", f"## 一、现状（{s['total']} 页", bl)
    if bl != old:
        changed.append("Spec/09-reference/backlog.md")
        if not CHECK:
            write("Spec/09-reference/backlog.md", bl)

    # ---- 8 ROADMAP 现状基线（与 STATUS 同一口径，一律由本脚本回写） ----
    ls = link_stats()
    rm = read("ROADMAP.md")
    old = rm
    per = " / ".join(f"{d} {s['per_dir'][d]}" for d in DIRS)
    rm = re.sub(r"\| 页面总数／完成状态 \| \*\*\d+ 页，✅ \d+ / 🟡 \d+ / 📄 \d+\*\*（[^）]*）",
                f"| 页面总数／完成状态 | **{s['total']} 页，✅ {s['total']} / 🟡 0 / 📄 0**（{per}）", rm)
    rm = re.sub(r"\| 链接校验 \| `links OK（[\d,]+ 链接、\d+ 图、死链 \d+）`",
                f"| 链接校验 | `links OK（{ls['links']:,} 链接、{ls['images']} 图、死链 0）`", rm)
    if periods > 0:
        rm = re.sub(r"2026 年 \d+ 期全年全量", f"2026 年 {periods} 期全年全量", rm)
    if rm != old:
        changed.append("ROADMAP.md")
        if not CHECK:
            write("ROADMAP.md", rm)

    # ---- 9 QA-REVIEW 基线表（同一口径；本地复核记录不入库，文件不存在时跳过） ----
    if not os.path.exists(os.path.join(ROOT, "QA-REVIEW.md")):
        qa = ""
    else:
        qa = read("QA-REVIEW.md")
    old = qa
    qa = re.sub(r"`Spec/` 全部 \d+ 个正文页", f"`Spec/` 全部 {s['total']} 个正文页", qa)
    qa = re.sub(r"\| 正文页数 \| \*\*\d+\*\*（✅\d+／🟡\d+／📄\d+，\d+%）",
                f"| 正文页数 | **{s['total']}**（✅{s['total']}／🟡0／📄0，100%）", qa)
    qa = re.sub(r"\| 证据分级 \| \*\*A \d+ · B \d+ · C \d+\*\*",
                f"| 证据分级 | **A {s['a']} · B {s['b']} · C {s['cc']}**", qa)
    qa = re.sub(r"\| 外链 \| \*\*\d+\*\* 条", f"| 外链 | **{s['links']}** 条", qa)
    qa = re.sub(r"\| 站内互链 \| \*\*\d+\*\* 条，死链 \*\*0\*\*",
                f"| 站内互链 | **{ls['links']}** 条，死链 **0**", qa)
    qa = re.sub(r"\| 配图 \| \*\*\d+\*\* 张", f"| 配图 | **{ls['images']}** 张", qa)
    if periods > 0:
        qa = re.sub(r"\| 总局期页 \| \*\*\d+\*\* 期", f"| 总局期页 | **{periods}** 期", qa)
    qa = re.sub(r"只数前者会少 \d+ 条（\d+ → \d+）",
                f"只数前者会少 {s['links'] - s['md_links']} 条（{s['md_links']} → {s['links']}）", qa)
    cs = cities_stats()
    if cs:
        qa = re.sub(r"\| 地级市底册 \| \*\*\d+\*\* 行：已核 \d+（数齐 \d+／仅期号 \d+）、部分 \d+、未核 \d+",
                    f"| 地级市底册 | **{cs['total']}** 行：已核 {cs['full'] + cs['issue']}（数齐 {cs['full']}／仅期号 {cs['issue']}）、部分 {cs['part']}、未核 {cs['none']}", qa)
    if qa and qa != old:
        changed.append("QA-REVIEW.md")
        if not CHECK:
            write("QA-REVIEW.md", qa)

    # ---- 10 standard-audit（标准号覆盖审计页，数字全由扫描回写） ----
    sa = read("Spec/09-reference/standard-audit.md")
    old = sa
    STD = re.compile(
        r"(GB(?:/T)?\s?\d{3,5}(?:\.\d+)?(?:-\d{4})?|QB/T\s?\d{3,5}(?:-\d{4})?"
        r"|FZ/T\s?\d{3,5}(?:-\d{4})?|NY/T\s?\d{3,5}(?:-\d{4})?"
        r"|T/[A-Z0-9]+\s?\d{3,5}(?:-\d{4})?|Q/[A-Z0-9]{2,10}\s?\d{2,6}(?:-\d{4})?)")
    cnt, miss = {}, {}
    freq = {"GB": 0, "GB/T": 0, "QB/T": 0, "FZ/T": 0, "Q/": 0, "NY/T": 0, "T/": 0}
    for p in page_files():
        d = p.split("/")[1]
        cnt[d] = cnt.get(d, 0) + 1
        hits = STD.findall(read(p))
        if not hits:
            miss[d] = miss.get(d, 0) + 1
        for h in hits:
            if h.startswith("GB/T"):
                freq["GB/T"] += 1
            elif h.startswith("GB "):
                freq["GB"] += 1
            elif h.startswith("QB/T"):
                freq["QB/T"] += 1
            elif h.startswith("FZ/T"):
                freq["FZ/T"] += 1
            elif h.startswith("NY/T"):
                freq["NY/T"] += 1
            elif h.startswith("Q/"):
                freq["Q/"] += 1
            elif h.startswith("T/"):
                freq["T/"] += 1
    total_sa = sum(cnt.values())
    zero_sa = sum(miss.values())
    has_sa = total_sa - zero_sa
    pct_sa = round(zero_sa * 100 / total_sa) if total_sa else 0
    sa = re.sub(r"全库 \d+ 页里，\d+ 页至少引了一个标准号，\d+ 页一个都没有",
                f"全库 {total_sa} 页里，{has_sa} 页至少引了一个标准号，{zero_sa} 页一个都没有", sa)
    LAB = {"01 食品": "01-food", "02 穿": "02-clothing", "03 家电／家居": "03-living",
           "04 出行": "04-travel", "05 日用": "05-daily-use", "06 儿童": "06-kids",
           "07 服务": "07-services", "08 抵制": "08-boycott", "09 索引": "09-reference"}
    for lab, d in LAB.items():
        c, n = cnt.get(d, 0), miss.get(d, 0)
        pct_row = round(n * 100 / c) if c else 0
        nb = f"**{n}**" if n == 0 else str(n)
        sa = re.sub(
            r"(\| " + re.escape(lab) + r" \| )\d+( \| )\*{0,2}\d+\*{0,2}( \| )\d+%( \|)",
            lambda m, c=c, nb=nb, pct_row=pct_row: f"{m.group(1)}{c}{m.group(2)}{nb}{m.group(3)}{pct_row}%{m.group(4)}",
            sa)
    sa = re.sub(r"\| \*\*合计\*\* \| \*\*\d+\*\* \| \*\*\d+\*\* \| \*\*\d+%\*\* \|",
                f"| **合计** | **{total_sa}** | **{zero_sa}** | **{pct_sa}%** |", sa)
    sa = re.sub(
        r"GB \d+ 处、GB/T \d+ 处、QB/T \d+ 处、FZ/T \d+ 处、Q/ \d+ 处、NY/T \d+ 处、T/ \d+ 处",
        f"GB {freq['GB']} 处、GB/T {freq['GB/T']} 处、QB/T {freq['QB/T']} 处、"
        f"FZ/T {freq['FZ/T']} 处、Q/ {freq['Q/']} 处、NY/T {freq['NY/T']} 处、T/ {freq['T/']} 处", sa)
    sa = re.sub(r"`Spec/\*\*/\*\.md` 全部 \d+ 页", f"`Spec/**/*.md` 全部 {total_sa} 页", sa)
    if sa != old:
        changed.append("Spec/09-reference/standard-audit.md")
        if not CHECK:
            write("Spec/09-reference/standard-audit.md", sa)

    # ---- 一致性：第六节入口必须覆盖每个正文页（台账页除外） ----
    tail = read("Spec/09-reference/quick-lookup.md")
    tail = tail[tail.index("## 六、"):]
    linked = {p[3:] for p in re.findall(r"\]\((\.\./[^)]+\.md)\)", tail)}
    # 台账页不登记入口；quick-lookup 自己不给自己的入口
    need = {p.split("Spec/", 1)[1] for p in page_files()} - set(st.NON_PAGE) - {"09-reference/quick-lookup.md"}
    lacking = sorted(need - linked)
    if lacking:
        print("以下正文页没有第六节入口：" + "、".join(lacking), file=sys.stderr)
        return 1

    # ---- 一致性：图层数也要对上 verdict-card.md ----
    vc = read("Spec/09-reference/verdict-card.md")
    m = re.search(r"(\d+) 张竖版 3:4", vc)
    if m and int(m.group(1)) != s["cards"]:
        print(f"verdict-card.md 写 {m.group(1)} 张图卡，assets 实际 {s['cards']} 张", file=sys.stderr)
        return 1

    if CHECK:
        if changed:
            print("数字与仓库现状不一致：" + "、".join(changed), file=sys.stderr)
            return 1
        print("numbers OK")
        return 0
    print("synced " + (", ".join(changed) if changed else "0 file"))
    return 0


def st_date():
    """取最近一次提交日期，作为 coverage-matrix 的“数据取自”日期。"""
    import subprocess
    try:
        return subprocess.check_output(["git", "log", "-1", "--format=%ad", "--date=short"],
                                       cwd=ROOT, text=True).strip() or "—"
    except Exception:
        return "—"


if __name__ == "__main__":
    sys.exit(main())