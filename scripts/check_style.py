#!/usr/bin/env python3
"""样式与结构守门：CI 跑这一个脚本，管住四件事。

1. **不许出现“可买”**——本仓库只出“不能买 / 谨慎买 / 少买”，不给正面推荐。
   （`不可买` / `不可以买` 属正常表述，放行；`backlog.md` 的历史批次记录放行。）
2. **每个页面都要进 catalog**——新增页忘了登记目录，读者就找不到。
3. **章节中文序号必须连续**——`## 一、` `## 二、` … 不许跳号、不许重复、不许“一一一”。
4. **quick-lookup 第六节要覆盖每个正文页**（台账页与自身除外）。

用法：python3 scripts/check_style.py
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import status as st  # noqa: E402

# 历史记录页：正文是过去的批次流水，里面的“可买 7”是当时的事实描述，不改
HISTORY_PAGES = {"Spec/09-reference/backlog.md"}

CN_DIGITS = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5,
             "六": 6, "七": 7, "八": 8, "九": 9}


def cn2int(s):
    """中文序号转整数：一 → 1，十 → 10，十一 → 11，二十三 → 23。"""
    if s == "十":
        return 10
    if s.startswith("十"):
        return 10 + CN_DIGITS[s[1:]]
    if "十" in s:
        tens, ones = s.split("十")
        return CN_DIGITS[tens] * 10 + (CN_DIGITS[ones] if ones else 0)
    return CN_DIGITS[s]


def read(p):
    return open(os.path.join(ROOT, p), encoding="utf-8").read()


def md_files():
    """Spec 下全部 md（相对仓库根），台账页也算——它同样要进 catalog、要序号连续。"""
    out = []
    for root, _, files in os.walk(os.path.join(ROOT, "Spec")):
        for f in files:
            if f.endswith(".md"):
                out.append(os.path.relpath(os.path.join(root, f), ROOT).replace(os.sep, "/"))
    return sorted(out)


def main():
    problems = []
    pages = md_files()

    # 1) 禁止“可买”
    targets = pages + ["README.md", "BRANDS.md"]
    for p in targets:
        path = os.path.join(ROOT, p)
        if not os.path.exists(path) or p in HISTORY_PAGES:
            continue
        for i, line in enumerate(read(p).splitlines(), 1):
            for m in re.finditer(r"可买", line):
                if line[max(0, m.start() - 1):m.start()] == "不":
                    continue
                problems.append(f"{p}:{i} 出现“可买”（本仓库只写不能买 / 谨慎买 / 少买）")
                break

    # 2) catalog 覆盖
    cat = read("Spec/09-reference/catalog.md")
    for p in pages:
        if p == "Spec/09-reference/catalog.md":
            continue
        if p not in cat:
            problems.append(f"{p} 没有登记进 Spec/09-reference/catalog.md")

    # 3) 章节中文序号连续
    for p in pages:
        nums = [cn2int(m.group(1)) for m in
                re.finditer(r"^## ([一二三四五六七八九十]+)、", read(p), re.M)]
        if nums and nums != list(range(1, len(nums) + 1)):
            problems.append(f"{p} 章节序号不连续：{nums}")

    # 4) quick-lookup 第六节覆盖
    ql = read("Spec/09-reference/quick-lookup.md")
    tail = ql[ql.index("## 六、"):]
    linked = {x[3:] for x in re.findall(r"\]\((\.\./[^)]+\.md)\)", tail)}
    need = ({p.split("Spec/", 1)[1] for p in pages}
            - {os.path.relpath(x, "Spec").replace(os.sep, "/") for x in st.NON_PAGE}
            - {"09-reference/quick-lookup.md"})
    for m in sorted(need - linked):
        problems.append(f"{m} 没有第六节入口（quick-lookup.md）")

    if problems:
        for x in problems:
            print(f"::error::{x}")
        return 1
    n_page = len([x for x in pages if x not in st.NON_PAGE])  # 与 status.py 同口径，台账不计页
    print(f"style OK: {n_page} 页（另台账 {len(pages) - n_page} 个，已检未计入）/ 无“可买” / catalog 全覆盖 / 序号连续")
    return 0


if __name__ == "__main__":
    sys.exit(main())