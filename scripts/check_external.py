#!/usr/bin/env python3
"""外链可达性抽样检查（可选，不进默认 CI 门禁）。

用法：
    python3 scripts/check_external.py                # 全量探测外链
    python3 scripts/check_external.py --sample 100   # 随机抽 100 条
    python3 scripts/check_external.py --scheme http  # 只看 http:// 链接
    python3 scripts/check_external.py --strict       # 有不可达外链时退出码 1

说明：
- 仅做可达性探测（HEAD 优先，405/501 回退 GET），不校验页面内容与文书有效性。
- 结果分桶：OK 2xx / REDIRECT 3xx / DEAD 404·410 / BLOCKED 401·403·412·429 /
  SERVER 5xx / OTHER_HTTP / TLS_FAIL / UNREACHABLE / ERROR。
- 默认退出码恒为 0，避免公网波动把 CI 染红；`--strict` 才按 DEAD/TLS_FAIL/ERROR/UNREACHABLE 判失败。
- 探测结果受本机网络 / 站点反爬影响，单次失败不等于链接永久失效，需二次复核。
"""
import argparse
import concurrent.futures as cf
import glob
import random
import re
import socket
import ssl
import urllib.error
import urllib.request
from collections import Counter
from urllib.parse import quote, urlsplit

ROOT = __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__)))

URL_RE = re.compile(r"\]\((https?://[^)\s]+)")
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36",
      "Accept": "text/html,application/pdf,*/*"}
CTX = ssl.create_default_context()


def collect_urls(scheme: str | None):
    urls = set()
    for path in glob.glob(ROOT + "/Spec/**/*.md", recursive=True):
        try:
            text = open(path, encoding="utf-8").read()
        except (UnicodeDecodeError, OSError):
            continue
        for u in URL_RE.findall(text):
            if scheme is None or urlsplit(u).scheme == scheme:
                urls.add(u)
    return sorted(urls)


DEAD_CODE = {404, 410}          # 页面不存在 / 已下线
BLOCK_CODE = {401, 403, 412, 429}  # 反爬 / 鉴权 / 限流，不代表死链


REDIRECT_CODE = {301, 302, 303, 307, 308}


def _http_bucket(code: int) -> str:
    if code in DEAD_CODE:
        return "DEAD"
    if code in BLOCK_CODE:
        return "BLOCKED"
    if code in REDIRECT_CODE:
        return "REDIRECT"
    if 500 <= code < 600:
        return "SERVER"
    return "OTHER_HTTP"


def probe(url: str, timeout: int):
    # 含中文 / 非 ASCII 的 query 与路径先做百分号编码，避免 urllib 抛 UnicodeEncodeError
    safe_url = quote(url, safe=":/?&=%#@!$'()*+,;~")
    req = urllib.request.Request(safe_url, headers=UA, method="HEAD")
    try:
        r = urllib.request.urlopen(req, timeout=timeout, context=CTX)
        return url, "OK", r.status
    except urllib.error.HTTPError as e:
        if e.code in (405, 501, 404):
            return _get(url, timeout)
        return url, _http_bucket(e.code), e.code
    except (ssl.SSLError, ssl.SSLCertVerificationError):
        return url, "TLS_FAIL", ""
    except (urllib.error.URLError, socket.timeout, ConnectionError, OSError) as e:
        return url, "UNREACHABLE", type(e).__name__
    except Exception as e:  # 兜底，单条异常不拖垮整批
        return url, "ERROR", type(e).__name__


def _get(url: str, timeout: int):
    req = urllib.request.Request(quote(url, safe=":/?&=%#@!$'()*+,;~"), headers=UA)
    try:
        r = urllib.request.urlopen(req, timeout=timeout, context=CTX)
        return url, "OK", r.status
    except urllib.error.HTTPError as e:
        return url, _http_bucket(e.code), e.code
    except Exception as e:
        return url, "UNREACHABLE", type(e).__name__


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", type=int, default=0, help="随机抽样条数，0 = 全量")
    ap.add_argument("--scheme", choices=["http", "https"], default=None)
    ap.add_argument("--timeout", type=int, default=8)
    ap.add_argument("--concurrency", type=int, default=8)
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()

    urls = collect_urls(args.scheme)
    if args.sample and args.sample < len(urls):
        random.seed(20261203)
        urls = random.sample(urls, args.sample)

    print(f"external urls: {len(urls)} | scheme={args.scheme or 'all'} | timeout={args.timeout}s")
    results = []
    with cf.ThreadPoolExecutor(max_workers=args.concurrency) as ex:
        for r in ex.map(lambda u: probe(u, args.timeout), urls):
            results.append(r)

    bucket = Counter(k for _, k, _ in results)
    print("reachable(2xx):", bucket["OK"])
    print("redirect(301/302/303/307/308):", bucket["REDIRECT"])
    print("dead(404/410):", bucket["DEAD"])
    print("blocked(401/403/412/429):", bucket["BLOCKED"])
    print("server(5xx):", bucket["SERVER"])
    print("other-http:", bucket["OTHER_HTTP"])
    print("tls-fail:", bucket["TLS_FAIL"])
    print("unreachable:", bucket["UNREACHABLE"])
    print("error:", bucket["ERROR"])

    # 状态码分布（仅 HTTP 类桶）
    code_hist = Counter(c for _, k, c in results if k.endswith("HTTP") or k in ("DEAD", "BLOCKED", "SERVER", "OTHER_HTTP"))
    if code_hist:
        print("http 状态码分布:", dict(sorted(code_hist.items(), key=lambda x: str(x[0]))))

    bad = [(u, k, c) for u, k, c in results if k in ("DEAD", "UNREACHABLE", "TLS_FAIL", "ERROR")]
    dead = [(u, c) for u, k, c in results if k == "DEAD"]
    if dead:
        print("\n=== 真死链（404/410，最多列 40 条）===")
        for u, c in dead[:40]:
            print(f"  {c} {u}")

    if bad:
        print("\n=== 死链 / 不可达 / 证书异常（最多列 30 条）===")
        for u, k, c in bad[:30]:
            print(f"  {k:12s} {c} {u}")

    if args.strict and bad:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
