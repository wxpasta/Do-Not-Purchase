#!/usr/bin/env python3
"""给每篇期页补一节「被哪些品类页引用」，数据全部来自品类页自己的引用。

方向说明：期页里的「对应页」列是手写的目录，覆盖率约三分之一；而品类页点名单里
每一行都写着〔2026〕N 号第（M）项，反向统计就能得到可靠得多的引用清单。
本脚本只做反向统计，不改品类页，也不猜任何品类归属。

幂等：期页里已有「## 六、被哪些品类页引用」一节时整节替换。

用法：python3 scripts/gen_cite_index.py          生成/刷新
      python3 scripts/gen_cite_index.py --check  只校验，过期则退出 1（门禁用）
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPEC = os.path.join(ROOT, "Spec")
TITLE = "品类页里的落点（显式引用）"
CN = ["一", "二", "三", "四", "五", "六", "七", "八", "九", "十"]


def period_pages():
    out = {}
    for f in glob.glob(os.path.join(SPEC, "09-reference", "samr", "samr-2026-*.md")):
        base = os.path.basename(f)
        if "index" in base:
            continue
        out[int(re.search(r"-(\d+)\.md$", base).group(1))] = f
    return out


def citations():
    """{(品类页名, 期号): {条号集合}} —— 只认 21 期之内的期号。"""
    valid = set(period_pages())
    data = {}
    for f in sorted(glob.glob(os.path.join(SPEC, "01-food", "*.md"))):
        page = os.path.basename(f)[:-3]
        text = open(f, encoding="utf-8").read()
        # 〔2026〕N 号 会被地方文书撞号（浏农（农产品）罚〔2026〕2 号、深市监通告〔2026〕103 号…），
        # 判据：文号前 12 字内出现「罚」「通告」「公告」「公示」的，不算总局通报。
        for m in re.finditer(r"〔2026〕\s*(\d+)\s*号([^|｜\n]{0,24})", text):
            look = text[max(0, m.start() - 12):m.start()]
            if any(k in look for k in ("罚", "通告", "公告", "公示")):
                continue
            no = int(m.group(1))
            if no not in valid:
                continue
            slot = data.setdefault((page, no), set())
            k = re.search(r"第\s*[（(]?\s*([一二三四五六七八九十百\d]+)\s*[）)]?\s*(?:项|条)", m.group(2))
            if k:
                slot.add(k.group(1))
    return data


def section(no, data, num):
    hits = sorted((p, ids) for (p, n), ids in data.items() if n == no)
    if not hits:
        body = "本库还没有品类页引用这一期。"
    else:
        lines = []
        for p, ids in hits:
            tag = f"{len(ids)} 条" if ids else "未标条号"
            lines.append(f"- [{p}](../../01-food/{p}.md)（{tag}）")
        body = "\n".join(lines)
    return f"""## {CN[num - 1]}、{TITLE}

本期被 **{len(hits)}** 个品类页显式引用（只统计点名单里写了「〔2026〕{no} 号」的行，不是手写目录）：

{body}

> 口径：本节由 `scripts/gen_cite_index.py` 从品类页反向统计，可复跑。**早期期页（5／8／20／26／30／32／40／49／60／70／73／84／92／111／116 号）的条目，品类页多用地方处罚文书作证据，未必写总局期号**，所以这里的页数会明显少于该期实际涉及的品类——它是"谁把这期写进了自家点名单"，不是"这期涉及几个品类"。逐条式落表的 81／103／124／136／141 五期最完整。
"""


def build():
    """算出每篇期页应得的正文，返回 {路径: 新正文}，不写盘。"""
    data = citations()
    out = {}
    for no, path in sorted(period_pages().items()):
        text = open(path, encoding="utf-8").read()
        # 幂等：按正文签名（gen_cite_index.py）整节摘除，标题或序号变了也能重跑
        lines = text.split("\n")
        kept, i = [], 0
        while i < len(lines):
            if lines[i].startswith("## ") and "品类页里的落点" in lines[i]:
                j = i + 1
                while j < len(lines) and not lines[j].startswith("## "):
                    j += 1
                if any("gen_cite_index.py" in x for x in lines[i:j]):
                    i = j
                    continue
            kept.append(lines[i])
            i += 1
        text = "\n".join(kept)
        nums = [CN.index(m) + 1 for m in re.findall(r"^## ([一二三四五六七八九十])、", text, re.M)]
        sec = section(no, data, (max(nums) + 1) if nums else 1)
        if "\n## 资料来源" in text:
            text = text.replace("\n## 资料来源", "\n" + sec + "\n## 资料来源", 1)
        else:
            text = text.rstrip("\n") + "\n\n" + sec
        out[path] = text
    return out, data


def main():
    check = "--check" in sys.argv[1:]
    built, data = build()
    stale = []
    for path, text in built.items():
        if open(path, encoding="utf-8").read() == text:
            continue
        if check:
            stale.append(os.path.basename(path))
        else:
            open(path, "w", encoding="utf-8").write(text)
    if check:
        if stale:
            print(f"落点节过期：{len(stale)} 篇（{', '.join(stale[:5])}{'…' if len(stale) > 5 else ''}）")
            raise SystemExit(1)
        print(f"落点 OK：{len(built)} 期与品类页引用一致")
    else:
        for no in sorted(period_pages()):
            print(f"samr-2026-{no:02d}.md: {len([1 for (p, n) in data if n == no])} 页")


if __name__ == "__main__":
    main()
