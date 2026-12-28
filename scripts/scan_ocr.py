#!/usr/bin/env python3
"""扫描版（纯图片）抽检通告 PDF → 行记录。macOS 专用，走 Apple Vision OCR。

用法：
    python3 scripts/scan_ocr.py <pdf或页范围> [--json out.json]

输出字段：page / seq / unit（被抽样单位）/ food（食品名称）/ value（项目║结果║标准）
value 里的分隔符统一成 "║"，数字经三次不同缩放 OCR 投票，票数不足的标 【待核】。

为什么这么绕：这类 PDF 没有文本层（pdfplumber 取 0 字符），整页 OCR 数字会错
（2.07→2.室7、0.104→0.101B），列裁条+二值化更糟。可行解是
① 整页 6x 渲染做一次 OCR 定行、取单位/食品；
② 只把「不合格项目」列裁出来，2 倍超采样后再 OCR 一遍读数值；
③ 同一列用 6x / 6x+2x 超采样 / 9x 三种渲染各 OCR 一次，按数字位投票。
依赖：pypdfium2、numpy、Pillow、macOS 自带 Vision（osascript）。
"""
import argparse
import json
import os
import re
import subprocess
import tempfile

JXA = r'''
ObjC.import('Cocoa');
function run(){
  const args = $.NSProcessInfo.processInfo.arguments;
  const p = args.objectAtIndex(args.count-1).js;
  ObjC.import('Vision');
  const url = $.NSURL.fileURLWithPath($(p));
  const req = $.VNRecognizeTextRequest.alloc.init;
  req.recognitionLevel = 0;
  req.usesLanguageCorrection = false;
  req.recognitionLanguages = $(['zh-Hans']);
  const handler = $.VNImageRequestHandler.alloc.initWithURLOptions(url, $({}));
  handler.performRequestsError($([req]), null);
  const res = req.results; const n = res.count; const out=[];
  for (let i=0;i<n;i++){
    const o = res.objectAtIndex(i);
    const c = o.topCandidates(1).objectAtIndex(0);
    out.push({y:o.boundingBox.origin.y, x:o.boundingBox.origin.x, w:o.boundingBox.size.width, t:c.string.js});
  }
  return JSON.stringify(out);
}
'''

JXA_PATH = "/tmp/vision_ocr.js"
NUMPAT = re.compile(r"\d+(?:\.\d+)?")
BAD_SEP = "1Il|丨!！①」込下MmSs"


def _write_jxa():
    with open(JXA_PATH, "w") as f:
        f.write(JXA)


def ocr(png):
    out = subprocess.run(["osascript", "-l", "JavaScript", JXA_PATH, png],
                         capture_output=True, text=True, timeout=900).stdout
    return json.loads(out.strip() or "[]")


def render_page(doc, i, scale):
    from PIL import Image  # noqa: F401
    img = doc[i].render(scale=scale).to_pil().convert("RGB")
    fn = os.path.join(tempfile.mkdtemp(), f"p{i}_{scale}.png")
    img.save(fn)
    return img, fn


def vlines(img):
    """表内竖线 x 位置（页面宽归一化），用来定位「不合格项目」列。"""
    import numpy as np
    from PIL import Image  # noqa: F401
    a = np.array(img.convert("L"))
    H, W = a.shape
    band = a[int(0.16 * H):int(0.90 * H), :]
    dark = (band < 170).mean(axis=0)
    idx = [j for j, v in enumerate(dark) if v > 0.5]
    out, cur = [], []
    for j in idx:
        if cur and j - cur[-1] <= 4:
            cur.append(j)
        else:
            if cur:
                out.append(int(sum(cur) / len(cur)) / W)
            cur = [j]
    if cur:
        out.append(int(sum(cur) / len(cur)) / W)
    return out


def cluster(blocks, gap):
    blocks = sorted(blocks, key=lambda b: -b["y"])
    out, cur = [], []
    for b in blocks:
        if cur and cur[-1]["y"] - b["y"] > gap:
            out.append(cur)
            cur = [b]
        else:
            cur.append(b)
    if cur:
        out.append(cur)
    return out


def join(col, key=lambda b: (-round(b["y"], 3), b["x"])):
    return "".join(b["t"] for b in sorted(col, key=key))


def fix_sep(s):
    """把 OCR 成 1/I/①/込 之类字符的分隔符还原成 ║。"""
    s = s.replace("║", "║")
    out = []
    for i, ch in enumerate(s):
        nxt = s[i + 1:i + 3]
        prev = s[i - 1:i]
        if ch in BAD_SEP and (nxt[:1].isdigit() or nxt.startswith(("≤", "s", "不得"))):
            if prev in ("）", ")", "量", "素", "g", "计") or prev.isdigit() or prev in "kg":
                out.append("║")
                continue
        out.append(ch)
    s = "".join(out)
    s = s.replace("S0.", "≤0.").replace("s0.", "≤0.").replace("込", "║")
    s = re.sub(r"║\s*", "║", s)
    s = re.sub(r"║+", "║", s).strip("║")
    return s


def sep_num(t):
    """项目名后面被读成 1/I 的分隔符还原成 ║（如「酸计）10.210」→「酸计）║0.210」）。"""
    t = re.sub(r"(?<=[）)])[1Il|!》」①込：:]?\s*(?=[1Il|!》」①込：:]?\s*0\.\d)", "║", t)
    t = re.sub(r"(?<=[\u4e00-\u9fa5])[1Il|!》」①込：:](?=0\.\d)", "║", t)
    t = re.sub(r"(?<=[gGkK])[1Il|!](?=kg|/kg|/100g)", "║", t)
    return t


def gather(page_blocks, bands, lo, hi, off_top, off_bot):
    """把某列在三个 pass 里的块按行带归位；band 用页面 y 归一化。"""
    res = []
    for band in bands:
        vals = []
        for blocks, (t0, t1) in zip(page_blocks, [(0, 1), (off_top, off_bot), (0, 1)]):
            def py(b):
                return b["y"] if t0 == 0 and t1 == 1 else (
                    (1 - (t0 + (1 - b["y"]) * (t1 - t0))) if False else b["y"])
            sel = [b for b in blocks
                   if band[0] <= b["y"] <= band[1] and lo <= b["x"] < hi]
            vals.append(join(sel))
        res.append(vals)
    return res


def vote(nums_list):
    """逐位投票：长度一致或多数一致才采用，否则整串标【待核】。"""
    lists = [l for l in nums_list if l]
    if not lists:
        return None
    n = min(len(l) for l in lists)
    out = []
    unsure = False
    for i in range(n):
        cands = [l[i] for l in lists]
        best = max(set(cands), key=cands.count)
        if cands.count(best) * 2 <= len(cands):
            unsure = True
        out.append(best)
    if len({len(l) for l in lists}) > 1:
        unsure = True
    return out, unsure


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("--json")
    ap.add_argument("--scale", type=int, default=6)
    a = ap.parse_args()
    _write_jxa()
    import pypdfium2 as pdfium
    doc = pdfium.PdfDocument(a.pdf)

    rows = []
    for i in range(len(doc)):
        img6, f6 = render_page(doc, i, a.scale)
        W, H = img6.size
        blocks = ocr(f6)
        # 表头在 y≈0.90 以上（Vision 坐标原点是左下）
        body = [b for b in blocks if b["y"] < 0.895]
        bands = []
        for c in cluster(body, 0.018):
            ys = [b["y"] for b in c]
            bands.append((min(ys) - 0.004, max(ys) + 0.004))
        vl = vlines(img6)
        def interval(probe, default):
            cands = [(vl[j], vl[j + 1]) for j in range(len(vl) - 1)
                     if vl[j] <= probe < vl[j + 1]]
            return cands[0] if cands else default
        lo, hi = interval(0.80, (0.766, 0.910))
        ulo, uhi = interval(0.33, (0.275, 0.378))
        flo, fhi = interval(0.535, (0.507, 0.565))
        lo = lo + 0.002
        # 三种渲染做数值列 OCR
        from PIL import Image  # noqa: F401
        strip = img6.crop((int(lo * W), int(0.03 * H), int(hi * W), int(0.98 * H)))
        passes = []
        for up in (1, 2):
            sp = strip.resize((strip.width * up, strip.height * up), Image.LANCZOS)
            fn = os.path.join(tempfile.mkdtemp(), f"v{up}.png")
            sp.save(fn)
            passes.append(ocr(fn))
        img9, f9 = render_page(doc, i, 9)
        W9, H9 = img9.size
        s9 = img9.crop((int(lo * W9), int(0.03 * H9), int(hi * W9), int(0.98 * H9)))
        f9b = os.path.join(tempfile.mkdtemp(), "v9.png")
        s9.save(f9b)
        passes.append(ocr(f9b))
        # 三个 pass 的 y 归一化到页面坐标
        for bi, (crop_top, crop_bot, h) in enumerate([(0.03, 0.98, 1), (0.03, 0.98, 1), (0.03, 0.98, 1)]):
            for b in passes[bi]:
                b["yp"] = (1 - crop_bot) + b["y"] * (crop_bot - crop_top)
        # 行带：以 6x 整页 OCR 的行为准
        pageno = i + 1
        # 行锚点：单独 OCR「序号」列（窄条 + 2 倍超采样，数字最不容易丢）
        v0, v1 = vl[0], vl[1] if len(vl) > 1 else (0.0, 0.05)
        sseq = img6.crop((int((v0 - 0.002) * W), int(0.03 * H), int((v1 + 0.004) * W), int(0.98 * H)))
        sseq = sseq.resize((sseq.width * 2, sseq.height * 2), Image.LANCZOS)
        fseq = os.path.join(tempfile.mkdtemp(), "seq.png")
        sseq.save(fseq)
        anchors = []
        for b in ocr(fseq):
            t = b["t"].strip().replace(" ", "")
            if re.fullmatch(r"\d{1,3}", t):
                anchors.append((0.02 + 0.95 * b["y"], int(t)))
        for b in body:                     # 整页 OCR 里的序号也收一份
            t = b["t"].strip().replace(" ", "")
            if b["x"] < 0.05 and re.fullmatch(r"\d{1,3}", t):
                anchors.append((b["y"], int(t)))
        # 同一个序号去重（取 y 更接近表体的那版）
        dedup = {}
        for y, n in anchors:
            dedup.setdefault(n, y)
        anchors = sorted(((y, n) for n, y in dedup.items()), key=lambda a: -a[0])
        if not anchors:
            continue
        # 缺号按等距补齐（两版 OCR 都漏的行，用上下相邻序号线性插值补锚点）
        filled = []
        for k, (y, n) in enumerate(anchors):
            filled.append((y, n))
            if k + 1 < len(anchors):
                y2, n2 = anchors[k + 1]
                gap = n2 - n
                if 1 < gap <= 6:
                    for j in range(1, gap):
                        ty = y + (y2 - y) * j / gap
                        filled.append((ty, n + j))
        anchors = sorted(set(filled), key=lambda a: -a[0])
        bounds = []
        for k, (ay, _) in enumerate(anchors):
            top = (ay + anchors[k - 1][0]) / 2 if k else min(0.97, ay + 0.030)
            bot = (ay + anchors[k + 1][0]) / 2 if k + 1 < len(anchors) else max(0.005, ay - 0.033)
            bounds.append((bot, top, anchors[k][1]))
        for bot, top, seqno in bounds:
            def cx(b):
                return b["x"] + b.get("w", 0) / 2
            band = [b for b in body if bot <= b["y"] < top]
            unit = join([b for b in band if ulo - 0.002 <= cx(b) < uhi])
            food = join([b for b in band if flo - 0.002 <= cx(b) < fhi + 0.004])
            vals = []
            for pk in passes:
                sel = [b for b in pk if bot - 0.004 <= b["yp"] < top + 0.004]
                vals.append(join(sel, key=lambda b: (-round(b["yp"], 3), b["x"])))
            norm = [sep_num(fix_sep(v)) for v in vals]
            token_sets = [NUMPAT.findall(v) for v in norm]
            nonempty = [t for t in token_sets if t]
            father = max(set(norm), key=norm.count) if norm else ""
            unsure = False
            if nonempty and len({tuple(t) for t in nonempty}) > 1:
                base = sorted(norm, key=len)[-1]
                agreed, unsure = vote(nonempty)
                if agreed:
                    parts, last = [], 0
                    for k, mo in enumerate(NUMPAT.finditer(base)):
                        parts.append(base[last:mo.start()])
                        parts.append(agreed[k] if k < len(agreed) else mo.group(0))
                        last = mo.end()
                    parts.append(base[last:])
                    father = "".join(parts)
            if unsure:
                father += "（数值待核）"
            rows.append({"page": pageno, "seq": str(seqno),
                         "unit": unit.replace(" ", ""), "food": food.replace(" ", ""),
                         "value": father.strip()})
    out = json.dumps(rows, ensure_ascii=False, indent=1)
    if a.json:
        open(a.json, "w").write(out)
        print(f"rows={len(rows)} → {a.json}")
    else:
        print(out)


if __name__ == "__main__":
    main()
