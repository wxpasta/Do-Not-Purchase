#!/usr/bin/env python3
"""本地一条命令跑完 CI 全链：顺序由脚本负责，不再靠人记。

为什么有这个脚本（批次 409 的教训）：
    那次 CI 红在 `sync_numbers.py --check`，内容本身没错。错的是流程——
    「先跑同步脚本 → 再编辑 backlog → 直接 commit」。编辑改了链接数，
    同步脚本的输出就过期了，而人以为"我刚才跑过"。
    结论：**生成物之间是有依赖顺序的**，靠记忆排顺序一定会错，交给脚本。

顺序（不能颠倒）：
    check_links → check_style → check_item_coverage   # 静态校验，先暴露真错误
    status → gen_cite_index → sync_numbers → gen_cities  # 生成物，从叶子往根
    收敛：生成物之间会互相影响（落点节加链接 → 数字变），因此循环到稳定为止。

退出码：
    0 全部通过
    1 校验失败（真错误：死链、样式、条目覆盖等）
    2 生成物被自动回写，但还没 git add —— 请 `git add -A` 后重新 commit

用法：
    python3 scripts/ci_local.py          # 本地提交前跑
    SKIP_CI=1 git commit -m "..."        # 应急跳过（pre-commit 钩子用）

注意：`git diff --exit-code -- STATUS.md` 那条命令是给 CI 的（比对库内版本）；
本地在提交前跑必然非零，所以本脚本改用「生成后是否还有未 add 的改动」来判定。
"""
import subprocess
import sys
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STATIC = [
    ("外链与内链", ["scripts/check_links.py"]),
    ("样式与术语", ["scripts/check_style.py"]),
    ("条目覆盖", ["scripts/check_item_coverage.py"]),
    ("跨页一致性", ["scripts/audit_branches.py"]),
    ("生产属性（只报告）", ["scripts/audit_production.py"]),
]

GEN = [
    ("STATUS 看板", ["scripts/status.py"]),
    ("期页落点索引", ["scripts/gen_cite_index.py"]),
    ("各处数字回写", ["scripts/sync_numbers.py"]),
    ("地级市底册", ["scripts/gen_cities.py"]),
]

VERIFY = [
    ("落点索引", ["scripts/gen_cite_index.py", "--check"]),
    ("数字一致", ["scripts/sync_numbers.py", "--check"]),
    ("地级市底册", ["scripts/gen_cities.py", "--check"]),
]

GENERATED = [
    "STATUS.md",
    "ROADMAP.md",
    "README.md",
    "Spec/09-reference/",
]


def run(args):
    return subprocess.run(
        [sys.executable] + args, cwd=ROOT, capture_output=True, text=True
    )


def main():
    for label, args in STATIC:
        r = run(args)
        if r.returncode != 0:
            print(f"FAIL  {label}")
            print((r.stdout + r.stderr).strip()[-2000:])
            return 1
        print(f"OK    {label}")

    for _ in range(5):
        for label, args in GEN:
            r = run(args)
            if r.returncode != 0:
                print(f"FAIL  {label}（生成失败）")
                print((r.stdout + r.stderr).strip()[-2000:])
                return 1
        dirty = [v for v in VERIFY if run(v[1]).returncode != 0]
        if not dirty:
            break
    else:
        print("FAIL  生成物 5 轮仍未收敛：" + "、".join(x[0] for x in dirty))
        return 1
    print("OK    生成物已收敛")

    r = subprocess.run(
        ["git", "diff", "--name-only", "--"] + GENERATED,
        cwd=ROOT, capture_output=True, text=True,
    )
    pending = [x for x in r.stdout.split("\n") if x.strip()]
    if pending:
        print("PENDING  生成物已自动回写，尚未 git add：")
        for p in pending:
            print("  " + p)
        print("→ 执行 `git add -A` 后重新 commit（内容不用改）")
        return 2

    print("CI OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
