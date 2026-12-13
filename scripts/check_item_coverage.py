#!/usr/bin/env python3
"""第 5 道门禁：21 期通报页的条目编号、不合格率，以及品类页引期是否写到条。

期页（`Spec/09-reference/samr/samr-2026-NN.md`）的「分簇」表有一列「条目编号」，
它把每一条不合格产品按项目归类。这一列最容易出错，而且错了没人看得出来：
同一条被写进两个簇（重复），或者某条压根没进任何簇（缺口）——总数照样能凑对。

本脚本做三件事：
1. **重复**：同一编号出现两次及以上 → 报错。
2. **跳号**：编号集合不等于 1..max → 报错，并列出缺哪几号。
3. **对账**：「条数」列加总应等于编号个数；与「不合格批次」的差额必须能在页内
   找到「含 2 批」这类说明（一条编号对应多个批次是允许的，但要写明）。

4. **不合格率**：期页结论句与索引表里的「不合格率 X%」必须等于 不合格批次 ÷ 抽检批次（四舍五入两位），写错一个数字读者就算不出同一结果。索引表 21 行全查；期页结论句 17 期能按固定句式解析，另 4 期（84／103／124／141）措辞各异，只由索引行兜住。

05／81／92 三期已于批次 358 补齐编号列；若将来新增期页没写编号列，只提示不报错。

用法：python3 scripts/check_item_coverage.py
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CN = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}


def cn2int(s):
    if s == "十":
        return 10
    if s.startswith("十"):
        return 10 + CN[s[1]]
    if "十" in s:
        a, b = s.split("十")
        return CN[a] * 10 + (CN[b] if b else 0)
    return CN.get(s, 0)


def tokens(cell):
    """把「13、15、19」「第（一）—（十）项」「一至九」之类拆成整数列表。"""
    out = []
    for part in re.split(r"[、,，]", cell):
        part = part.strip()
        if not part:
            continue
        m = re.fullmatch(r"[（(]?([一二三四五六七八九十]+)[）)]?\s*[—\-~至]\s*[（(]?([一二三四五六七八九十]+)[）)]?", part)
        if m:
            out += list(range(cn2int(m.group(1)), cn2int(m.group(2)) + 1))
            continue
        m = re.fullmatch(r"(\d+)\s*[—\-~至]\s*(\d+)", part)
        if m:
            out += list(range(int(m.group(1)), int(m.group(2)) + 1))
            continue
        m = re.search(r"\d+", part)
        if m:
            out.append(int(m.group()))
            continue
        m = re.search(r"[一二三四五六七八九十]+", part)
        if m:
            out.append(cn2int(m.group()))
    return out


def audit(path):
    text = open(path, encoding="utf-8").read()
    m = re.search(r"不合格批次 \| (\d+)", text)
    batches = int(m.group(1)) if m else None

    ids, declared, has_table = [], 0, False
    inside = False
    for line in text.split("\n"):
        if line.startswith("|") and "条目编号" in line:
            inside, has_table = True, True
            continue
        if not inside:
            continue
        if not line.startswith("|"):
            inside = False
            continue
        cells = [c.strip().replace("*", "") for c in line.strip("|").split("|")]
        m = re.match(r"(\d+)", cells[1]) if len(cells) >= 3 else None
        if not m:  # 「条数」写成「6（含 2 条比例之和）」「2 条 / 3 批次」也算，取开头的数
            continue
        ids += tokens(cells[2])
        declared += int(m.group(1))

    return batches, ids, declared, has_table, text


def seq_rows(text):
    """另一种结构：逐条表，第一列就是 1、2、3… 的序号。返回 (序号列表, 是否有表)。"""
    nums = []
    for line in text.split("\n"):
        if not line.startswith("|"):
            continue
        cells = line.strip("|").split("|")
        if not cells:
            continue
        first = cells[0].strip().replace("*", "")
        if re.fullmatch(r"\d+", first):
            nums.append(int(first))
    return nums


def main():
    problems, notes = [], []
    files = [f for f in sorted(glob.glob(os.path.join(ROOT, "Spec/09-reference/samr/samr-2026-*.md")))
             if "index" not in os.path.basename(f)]
    for f in files:
        no = re.search(r"-(\d+)\.md$", f).group(1)
        batches, ids, declared, has_table, text = audit(f)
        if not has_table:
            seq = seq_rows(text)
            if seq and seq == list(range(1, len(seq) + 1)):
                if batches is not None and batches != len(seq) and not re.search(r"含 ?\d+ ?批", text):
                    problems.append(
                        f"{no} 号：逐条表 {len(seq)} 行 ≠ 批次 {batches}，且未见「含 N 批」说明")
                continue
            if seq:
                problems.append(f"{no} 号：逐条表序号不连续 {seq}")
                continue
            notes.append(f"{no} 号：既无「条目编号」列也无逐条表，未纳入覆盖核对")
            continue
        if not ids:
            problems.append(f"{no} 号：有表头但解析不到编号")
            continue

        dup = sorted({x for x in ids if ids.count(x) > 1})
        if dup:
            problems.append(f"{no} 号：条目编号重复 {dup}")
        missing = [i for i in range(1, max(ids) + 1) if i not in set(ids)]
        if missing:
            problems.append(f"{no} 号：条目编号跳号，缺 {missing}")
        if declared != len(ids):
            problems.append(f"{no} 号：「条数」合计 {declared} ≠ 编号个数 {len(ids)}")
        if batches is not None and batches != declared:
            gap = batches - declared
            if gap and not re.search(r"含 ?\d+ ?批", text):
                problems.append(
                    f"{no} 号：批次 {batches} ＞ 条数 {declared}，但页内未见「含 N 批」说明")

    # 4) 不合格率：期页结论句 + 索引表
    for f in files:
        no = re.search(r"-(\d+)\.md$", f).group(1)
        text = open(f, encoding="utf-8").read()
        m = re.search(r"抽检 ([\d,]+) 批次、不合格 (\d+) 批次，不合格率 ([\d.]+)%", text)
        if not m:
            continue
        b, n, stated = int(m.group(1).replace(",", "")), int(m.group(2)), float(m.group(3))
        calc = round(n / b * 100, 2)
        if abs(calc - stated) > 0.005:
            problems.append(f"{no} 号：不合格率写 {stated}%，实算 {n}/{b}＝{calc}%")

    idx = os.path.join(ROOT, "Spec/09-reference/samr/samr-2026-index.md")
    if os.path.exists(idx):
        for line in open(idx, encoding="utf-8"):
            c = [x.strip().replace("*", "") for x in line.strip().strip("|").split("|")]
            if len(c) < 5 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", c[0]):
                continue
            if not (c[2].isdigit() and c[3].isdigit()):
                continue
            mm = re.search(r"([\d.]+)%", c[4])
            if not mm:
                continue
            b, n, stated = int(c[2]), int(c[3]), float(mm.group(1))
            calc = round(n / b * 100, 2)
            if abs(calc - stated) > 0.005:
                problems.append(f"索引 {c[1]}：不合格率写 {stated}%，实算 {n}/{b}＝{calc}%")

    # 5) 总局期号引用有没有写条号（只认「市监食检发〔2026〕N 号」，地方局文号如「柳南市监处罚〔2026〕20 号」不算）
    tracked = set()
    for line in open(os.path.join(ROOT, "Spec", "09-reference", "samr", "samr-2026-index.md"), encoding="utf-8"):
        m = re.search(r"samr-2026-(\d+)\.md", line)
        if m:
            tracked.add(int(m.group(1)))
    missing = []
    for f in sorted(glob.glob(os.path.join(ROOT, "Spec", "01-food", "*.md"))):
        for lineno, line in enumerate(open(f, encoding="utf-8"), 1):
            if not line.startswith("|"):
                continue
            m = re.search(r"市监食检发〔2026〕\s*(\d+)\s*号", line)
            if not m or int(m.group(1)) not in tracked:
                continue
            if re.search(r"第\s*[（(]?\s*[一二三四五六七八九十百\d]{1,3}\s*[）)]?\s*(?:项|条)", line):
                continue
            missing.append(f"{os.path.basename(f)[:-3]}:{lineno}")
    if missing:
        print(f"FAIL: 品类页有 {len(missing)} 行引了总局期号却没写第（N）项：{', '.join(missing[:8])}")
        raise SystemExit(1)

    for n in notes:
        print(f"note: {n}")
    if problems:
        for p in problems:
            print(f"FAIL: {p}")
        print(f"条目覆盖：{len(problems)} 处问题")
        return 1
    print(f"条目覆盖 OK：{len(files)} 期（{len(files) - len(notes)} 期按条目编号核对，{len(notes)} 期无编号列）")
    return 0


if __name__ == "__main__":
    sys.exit(main())