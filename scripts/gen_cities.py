#!/usr/bin/env python3
"""地级市底册的单一数据源工具。

data/cities-2026.csv 是 333 行的唯一事实来源；本脚本负责：
  1) 默认：把 CSV 的聚合结果回写到 27 个省级文件（覆盖小表、结论句）与总览索引表；
  2) --check：校验 md 与 CSV 一致（行数、状态、覆盖数、总览索引数），CI 用。

用法：
    python3 scripts/gen_cities.py           # 回写
    python3 scripts/gen_cities.py --check   # 只校验
"""
import argparse
import csv
import os
import re
import sys
from collections import Counter, OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(ROOT, "data", "cities-2026.csv")
CITY_DIR = os.path.join(ROOT, "Spec", "09-reference", "cities")
OVERVIEW = os.path.join(ROOT, "Spec", "09-reference", "city-2026.md")

COLS = ["province", "province_slug", "city_no", "city", "issue_raw", "date_iso",
        "batches", "fails", "status", "stale90", "source_url"]


def load():
    with open(CSV_PATH, encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for r in rows:
        for k in COLS:
            r.setdefault(k, "")
    return rows


def agg(rows):
    out = OrderedDict()
    for r in rows:
        a = out.setdefault(r["province"], dict(slug=r["province_slug"], n=0, ok=0, q=0, part=0, no=0))
        a["n"] += 1
        if r["status"].startswith("已核"):
            a["ok"] += 1
            if r["status"] == "已核·数齐":
                a["q"] += 1
        elif r["status"] == "部分":
            a["part"] += 1
        else:
            a["no"] += 1
    return out


def fresh(rows):
    """返回（已核且 <2026-09-13, 已核且 09-13–09-30）两个城市名列表。"""
    stale, late = [], []
    for r in rows:
        d = r["date_iso"]
        if not d or not r["status"].startswith("已核"):
            continue
        if d < "2026-09-13":
            stale.append(r["city"])
        elif d < "2026-10-01":
            late.append(r["city"])
    return stale, late


def md_rows(text):
    out = []
    for line in text.split("\n"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) == 5 and c[0].isdigit() and not all(re.fullmatch(r"\d+", x) for x in c):
            out.append(c)
    return out


def check(rows):
    a = agg(rows)
    problems = []
    # CSV 自身
    nos = [r["city_no"] for r in rows]
    if len(rows) != 333 or len(set(nos)) != 333:
        problems.append(f"CSV 行数 {len(rows)}／唯一编号 {len(set(nos))}，应为 333")
    for prov, v in a.items():
        f = os.path.join(CITY_DIR, f"{v['slug']}-cities-2026.md")
        if not os.path.exists(f):
            problems.append(f"缺文件：{prov} → {v['slug']}")
            continue
        t = open(f, encoding="utf-8").read()
        mr = md_rows(t)
        if len(mr) != v["n"]:
            problems.append(f"{prov}：md 行 {len(mr)} ≠ CSV {v['n']}")
            continue
        mc = Counter(x[4].split("（")[0] for x in mr)
        if mc["已核·数齐"] != v["q"] or mc["部分"] != v["part"] or mc["未核"] != v["no"] or mc["已核·仅期号"] != v["ok"] - v["q"]:
            problems.append(f"{prov}：md 状态分布 {dict(mc)} ≠ CSV 数齐{v['q']}／仅期号{v['ok']-v['q']}／部分{v['part']}／未核{v['no']}")
        m = re.search(r"\| 地级数 \| 已核 \| 其中数齐 \| 部分 \| 未核 \|\n\| --- \| --- \| --- \| --- \| --- \|\n\| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|", t)
        if not m:
            problems.append(f"{prov}：覆盖小表结构不符")
        elif tuple(map(int, m.groups())) != (v["n"], v["ok"], v["q"], v["part"], v["no"]):
            problems.append(f"{prov}：覆盖小表 {m.groups()} ≠ 聚合 {(v['n'], v['ok'], v['q'], v['part'], v['no'])}")
        # 逐行状态一致
        for c in mr:
            hit = [r for r in rows if r["city_no"] == c[0]]
            if not hit:
                problems.append(f"{prov}：md 编号 {c[0]} 不在 CSV")
            elif hit[0]["status"] != c[4].split("（")[0]:
                problems.append(f"{prov}·{c[1]}：md 状态 {c[4]} ≠ CSV {hit[0]['status']}")
    # 总览索引
    ov = open(OVERVIEW, encoding="utf-8").read()
    for prov, v in a.items():
        pat = re.compile(r"^\| " + re.escape(prov) + r" \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|", re.M)
        m = pat.search(ov)
        if not m:
            problems.append(f"总览索引缺 {prov} 行")
        elif tuple(map(int, m.groups())) != (v["n"], v["ok"], v["q"], v["part"], v["no"]):
            problems.append(f"总览索引 {prov} {m.groups()} ≠ 聚合 {(v['n'], v['ok'], v['q'], v['part'], v['no'])}")
    tot = dict(n=len(rows), ok=sum(v["ok"] for v in a.values()), q=sum(v["q"] for v in a.values()),
               part=sum(v["part"] for v in a.values()), no=sum(v["no"] for v in a.values()))
    if f"已核 {tot['ok']}（其中数齐 {tot['q']}、仅期号 {tot['ok']-tot['q']}）、部分 {tot['part']}、未核 {tot['no']}" not in ov:
        problems.append(f"总览结论句与聚合不符：应为 已核 {tot['ok']}／数齐 {tot['q']}／部分 {tot['part']}／未核 {tot['no']}")
    stale, late = fresh(rows)
    gsum = sum(int(m) for m in re.findall(r"^- \*\*\d{1,2} 月 (\d+) 个\*\*", ov, re.M))
    if gsum != len(stale):
        problems.append(f"第六节月度分组合计 {gsum} ≠ 逾 90 天 {len(stale)} 城")
    if f"- **9 月中下旬 {len(late)} 个" not in ov or "、".join(late) not in ov:
        problems.append(f"第六节「9 月中下旬」名单不符（应为 {len(late)} 城）")
    if f"合计 **{len(stale)+len(late)} 个已核城市" not in ov:
        problems.append(f"总览时效段合计不符（应为 {len(stale)+len(late)}）")
    if f"| 已核（有原文） | **{tot['ok']}**" not in ov:
        problems.append(f"总览进度表「已核」行不符（应为 {tot['ok']}）")
    if f"| 部分 | **{tot['part']}**" not in ov:
        problems.append(f"总览进度表「部分」行不符（应为 {tot['part']}）")
    if f"| 未核 | **{tot['no']}**" not in ov:
        problems.append(f"总览进度表「未核」行不符（应为 {tot['no']}）")
    if f"带 `⚠` 的 **{len(stale)} 个**" not in ov or f"另有 **{len(late)} 个**" not in ov:
        problems.append(f"总览时效段不符（应为 {len(stale)}／{len(late)}）")
    return tot, problems


def write(rows):
    a = agg(rows)
    for prov, v in a.items():
        f = os.path.join(CITY_DIR, f"{v['slug']}-cities-2026.md")
        t = open(f, encoding="utf-8").read()
        line = (f'> 结论：**{prov} {v["n"]} 个地级单位，已核 {v["ok"]} 个（其中数齐 {v["q"]} 个、仅期号 {v["ok"]-v["q"]} 个）、'
                f'部分 {v["part"]} 个、未核 {v["no"]} 个。**"已核·数齐"＝期号、日期、批次数、不合格数四项齐；'
                f'"已核·仅期号"＝有原文但数字在附件／未载明；"部分"＝只到较早一期／仅转载／官网拦截；'
                f'"未核"＝按栏目与检索词查过、未命中 2026 年市级通告，不等于没抽检。')
        t, n = re.subn(r"^> 结论：.*$", line, t, count=1, flags=re.M)
        assert n == 1, prov
        t = re.sub(r"\| 地级数 \| 已核 \| 其中数齐 \| 部分 \| 未核 \|\n\| --- \| --- \| --- \| --- \| --- \|\n\| \d+ \| \d+ \| \d+ \| \d+ \| \d+ \|",
                   f"| 地级数 | 已核 | 其中数齐 | 部分 | 未核 |\n| --- | --- | --- | --- | --- |\n| {v['n']} | {v['ok']} | {v['q']} | {v['part']} | {v['no']} |", t)
        open(f, "w", encoding="utf-8").write(t)
    ov = open(OVERVIEW, encoding="utf-8").read()
    tot = dict(n=len(rows), ok=sum(v["ok"] for v in a.values()), q=sum(v["q"] for v in a.values()),
               part=sum(v["part"] for v in a.values()), no=sum(v["no"] for v in a.values()))
    oline = (f'> 结论：**333 个地级行政区已逐市查过：已核 {tot["ok"]}（其中数齐 {tot["q"]}、仅期号 {tot["ok"]-tot["q"]}）、'
             f'部分 {tot["part"]}、未核 {tot["no"]}。**"已核"只代表找到 2026 年市级官方原文，不等于四个数都拿到——'
             f'数字齐全、可直接引用的只有 {tot["q"]} 个。明细按省拆成 27 个独立文件（每省一个），本页只做总览、口径与索引。')
    ov, n = re.subn(r"^> 结论：.*$", oline, ov, count=1, flags=re.M)
    assert n == 1, "overview"
    for prov, v in a.items():
        pat = re.compile(r"^\| " + re.escape(prov) + r" \| \d+ \| \d+ \| \d+ \| \d+ \| \d+ \|", re.M)
        ov = pat.sub(f"| {prov} | {v['n']} | {v['ok']} | {v['q']} | {v['part']} | {v['no']} |", ov, count=1)
    stale, late = fresh(rows)
    for pat, rep in [
        (r"^\| 已核（有原文） \|.*$", f"| 已核（有原文） | **{tot['ok']}**：数齐 **{tot['q']}**／仅期号 **{tot['ok']-tot['q']}** |"),
        (r"^\| 部分 \|.*$", f"| 部分 | **{tot['part']}**（只到较早一期／仅转载／官网拦截／附件不可读） |"),
        (r"^\| 未核 \|.*$", f"| 未核 | **{tot['no']}**（查过栏目与检索词，2026 年市级无汇总通告或取数不通） |"),
        (r"^\*\*时效\*\*：.*$", f"**时效**：已核 {tot['ok']} 个城市里，期号列带 `⚠` 的 **{len(stale)} 个**最新一期早于 2026-09-13（逾 90 天），另有 **{len(late)} 个**在 9 月中下旬（未满 90 天，未标）——合计 **{len(stale)+len(late)} 个已核城市 10 月以来没发新一期**。另有 19 个「部分」城市本就停在更早一期或取数不通、38 个「未核」城市未找到 2026 年市级通告，均不计入这 {len(stale)+len(late)} 个。"),
        (r"^- \*\*9 月中下旬 .*$", f"- **9 月中下旬 {len(late)} 个（未满 90 天）**：{'、'.join(late)}"),
    ]:
        ov, n = re.subn(pat, rep, ov, count=1, flags=re.M)
        assert n == 1, pat
    open(OVERVIEW, "w", encoding="utf-8").write(ov)
    return tot


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    rows = load()
    if args.check:
        tot, problems = check(rows)
        if problems:
            for p in problems[:20]:
                print("::error::" + p)
            print(f"cities check FAILED：{len(problems)} 处不一致（333 行）")
            return 1
        print(f"cities OK：333 行／已核 {tot['ok']}（数齐 {tot['q']}）／部分 {tot['part']}／未核 {tot['no']}")
        return 0
    tot = write(rows)
    print(f"cities written：333 行／已核 {tot['ok']}（数齐 {tot['q']}）／部分 {tot['part']}／未核 {tot['no']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())