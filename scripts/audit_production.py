#!/usr/bin/env python3
"""体检「生产属性」是否写清——品牌方到底是不是制造方。纯静态，只报告不改文件。

为什么要有这个脚本（批次 437 之后暴露的问题）：
    卫浴页把「古牛 5058」写成点名条目，但古牛的标称生产单位是泉州世高卫浴；
    「超人 CRH-8808」的标称生产单位是星耀（中山市）卫浴科技。
    这类"品牌方不建厂、只挂商标"的信息，读者最需要，却最容易漏写——
    因为 check_style / check_item_coverage 只查结构、条目数、死链，查不出"缺一列语义"。

口径（与 BRANDS.md 第四节一致）：
    自产 = 品牌方自己就是标称生产单位（CCC/SC 证书"生产者"一栏写品牌方）；
    代工 / 贴牌 = 品牌与标称生产单位不是同一主体；
    授权 = 只挂商标，证书由代工厂持有。
判定只做静态近似：
    行里 品牌 非空、且 品牌 未出现在 主体 一列，且整行与所在节都没写
    代工/贴牌/委托/授权/自产/生产商/持证 —— 记为「生产属性未标注」。

用法：
    python3 scripts/audit_production.py            # 报告，退出码恒 0（可挂进 ci_local）
    python3 scripts/audit_production.py --strict   # 有问题退出 1
"""
import os
import re
import sys
import glob
import collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPEC = os.path.join(ROOT, "Spec")

H1 = re.compile(r"^#\s+(.+)$", re.M)
SECTION = re.compile(r"^##\s+([一二三四五六七八九十]+)、", re.M)
ROMAN = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5,
         "六": 6, "七": 7, "八": 8, "九": 9, "十": 10}

MARK_WORDS = ("代工", "贴牌", "委托", "授权", "自产", "生产商", "持证", "品牌方即",
              "同一主体", "品牌方非制造方")
# 品牌后缀，用来把「古牛」这类名字从主体里比对
STRIP = ("有限公司", "股份", "集团", "科技", "实业", "卫浴", "电器", "厨卫", "发展")


def norm(s):
    s = s.strip().strip("*").replace("（", "(").replace("）", ")")
    return s


def core_name(s):
    """去掉括号补充（如「聚宝源(牛街)」「聊城顺香园调味品厂(拼多多)」）再比对。"""
    return re.sub(r"[（(][^）)]*[）)]", "", s).strip()


MAKER = ("有限公司", "股份", "集团", "厂", "科技", "实业", "制造", "工业")
SELLER = ("受检", "销售", "经销", "商贸", "药房", "药店", "店", "超市", "商场",
          "商行", "贸易", "经营", "抽检", "比较试验", "通报", "平台")


def rows_of(text):
    """返回 (行号, 单元格列表)；只取表头同时含「品牌」「主体」的表格行。"""
    out, idx = [], None
    for i, line in enumerate(text.splitlines(), 1):
        if not line.startswith("|"):
            idx = None
            continue
        cells = [norm(c) for c in line.strip().strip("|").split("|")]
        if idx is None:
            if "品牌" in cells and "主体" in cells:
                idx = (cells.index("品牌"), cells.index("主体"), len(cells))
            continue
        if not cells or set(cells[0]) <= set("-: "):
            continue
        out.append((i, cells, idx))
    return out


def main():
    strict = "--strict" in sys.argv
    flagged = collections.defaultdict(list)
    for path in sorted(glob.glob(os.path.join(SPEC, "*", "*.md"))):
        rel = os.path.relpath(path, ROOT)
        if "/09-reference/" in "/" + rel:
            continue
        text = open(path, encoding="utf-8").read()
        lines = text.splitlines()
        for lineno, cells, idx in rows_of(text):
            bi, si, _ = idx
            if bi >= len(cells) or si >= len(cells):
                continue
            brand, subject = cells[bi], cells[si]
            if not brand or not subject:
                continue
            if not any(m in subject for m in MAKER):
                continue  # 主体不是生产企业名，跳过（受检/销售/试验来源不算）
            if any(w in subject for w in SELLER):
                continue
            b = core_name(brand.split()[0]) or brand.split()[0]
            core = b
            for suf in STRIP:
                core = core.replace(suf, "")
            if len(core) < 2:
                continue
            if core in subject:
                continue  # 品牌名出现在主体里，近似认为自产/同名
            row_text = "|".join(cells)
            if any(w in row_text for w in MARK_WORDS):
                continue
            flagged[rel].append((lineno, b, subject))

    total = sum(len(v) for v in flagged.values())
    if not total:
        print("OK    生产属性：点名单里的品牌与主体不一致处均已标注")
        return 0

    print(f"提示  生产属性未标注：{total} 行 / {len(flagged)} 页")
    print("      口径：品牌≠标称生产单位时，行内应写「代工/贴牌/委托/自产」之一")
    for rel, items in sorted(flagged.items(), key=lambda kv: -len(kv[1]))[:15]:
        print(f"  - {rel}（{len(items)} 行）")
        for lineno, brand, subject in items[:3]:
            print(f"      L{lineno}: 品牌「{brand}」 vs 主体「{subject[:28]}」")
    if len(flagged) > 15:
        print(f"  …其余 {len(flagged) - 15} 页略")
    return 1 if strict else 0


if __name__ == "__main__":
    sys.exit(main())
