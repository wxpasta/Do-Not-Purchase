#!/usr/bin/env python3
"""批量体检「页面之间」的重复与入口缺口——纯静态，只报告不改文件。

为什么有这个脚本（批次 424 的教训）：
    皂类先塞进沐浴露页，只补了点名单，挑选标准 / 不能买清单 / 三条验货还停在旧口径；
    等皂类单开一页，旧页又留下整行重复点名。ci_local 查的是死链、术语、条目数，
    查不出"同一批产品被两页各写一遍"这类结构问题。

只做能静态判定的三类（其余靠人工，不要假装脚本能判语义）：
    B 跨页重复点名：同一具体产品（含数字/型号/克重）出现在两页点名单，应主类详写、其余跳转。
    C 标题撞车：两页 H1 共用同一品类词。判定顺序：先看产品执行标准——同标准应合并（见 CONTRIBUTING「品类边界」），不同标准属正常拆分。
    D 速查缺页：Spec 下品类页在 quick-lookup.md 找不到入口。
    E 跳转缺失：B 命中的次要页里，同一行没有出现"主类见"字样。

用法：
    python3 scripts/audit_branches.py            # 报告，退出码恒 0（可挂进 ci_local）
    python3 scripts/audit_branches.py --strict   # 有问题退出 1
"""
import os
import re
import sys
import glob
import collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPEC = os.path.join(ROOT, "Spec")
QL = os.path.join(SPEC, "09-reference/quick-lookup.md")

SECTION = re.compile(r"^##\s+([一二三四五六七])、", re.M)
H1 = re.compile(r"^#\s+(.+)$", re.M)
SUFFIX = re.compile(r"[：:]\s*哪些(不能买|不能住|不能去|不能吃).*$")
HEADER_WORDS = ("产品", "品牌", "主体", "品类", "销售者", "地点", "时间", "抽查", "型号", "子类")


def load(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def split_title(title):
    t = SUFFIX.sub("", title)
    t = t.replace("（", "/").replace("）", "/").replace("、", "/")
    out = []
    for p in t.split("/"):
        p = re.sub(r"^(少买|附)[—\-－]\s*", "", p.strip(" 　·"))
        if "：" in p or ":" in p or "—" in p or len(p) > 10:
            continue
        if len(p) >= 2 and p not in out:
            out.append(p)
    return out


def sections(text):
    marks = [(m.start(), m.group(1)) for m in SECTION.finditer(text)]
    body = {"0": text[: marks[0][0]] if marks else text}
    for i, (pos, num) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(text)
        body[num] = text[pos:end]
    return body


def point_rows(text):
    """返回 §二 点名单的 (产品名, 整行)；跳过表头与分隔行。"""
    rows = []
    for line in sections(text).get("二", "").splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if not cells:
            continue
        name = cells[0].strip("*` ")
        if len(name) < 4 or set(name) <= set("-: "):
            continue
        if name in HEADER_WORDS or any(w in name for w in HEADER_WORDS) and len(name) <= 6:
            continue
        if "/" in name or "·" in name:
            continue
        rows.append((name, line))
    return rows


def main():
    pages = []
    for path in sorted(glob.glob(os.path.join(SPEC, "**", "*.md"), recursive=True)):
        rel = os.path.relpath(path, ROOT)
        if "/09-reference/" in rel.replace(os.sep, "/"):
            continue
        text = load(path)
        m = H1.search(text)
        if m:
            pages.append((rel, m.group(1).strip(), text))

    issues = collections.defaultdict(list)

    # B 跨页重复点名 + E 跳转缺失
    owner = collections.defaultdict(list)
    for rel, _, text in pages:
        for name, line in point_rows(text):
            if len(name) < 8 or not re.search(r"[0-9A-Za-z０-９]", name):
                continue
            if re.search(r"（20\d\d", name) or "批" in name:
                continue
            owner[name].append((rel, line))
    for name, hits in owner.items():
        rels = sorted({r for r, _ in hits})
        if len(rels) < 2:
            continue
        issues["B"].append(f"「{name}」出现在：" + "、".join(rels))
        for rel, line in hits:
            if "主类" not in line:
                issues["E"].append(f"{rel}　「{name}」未标「主类见」")

    # C 标题撞车
    holder = collections.defaultdict(set)
    for rel, title, _ in pages:
        for term in split_title(title):
            holder[term].add(rel)
    for term, rels in sorted(holder.items()):
        if term in ("少买", "少买（高糖 / 高热量）"):
            continue
        if len(rels) > 1:
            issues["C"].append(f"「{term}」：" + "、".join(sorted(rels)))

    # D 速查缺页
    ql = load(QL)
    for rel, _, _ in pages:
        if ("05-daily-use" in rel or "06-kids" in rel) and os.path.basename(rel) not in ql:
            issues["D"].append(f"{rel} 未在 quick-lookup.md 找到入口")

    titles = {"B": "跨页重复点名", "E": "跳转缺失", "C": "标题撞车（需人工判）", "D": "速查缺页"}
    total = sum(len(v) for v in issues.values())
    print(f"扫描 {len(pages)} 页，命中 {total} 条")
    for k in ("B", "E", "C", "D"):
        print(f"\n[{k}] {titles[k]}：{len(issues[k])}")
        for line in issues[k]:
            print("  - " + line)

    if "--strict" in sys.argv and (issues["B"] or issues["D"] or issues["E"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
