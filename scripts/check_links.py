#!/usr/bin/env python3
"""仓库内链 / 图片链接校验：扫描所有 .md，检查相对链接与相对图片是否指向真实存在的文件。

用法（在仓库根目录）：python3 scripts/check_links.py
退出码：0 = 全部有效；1 = 存在死链。CI 用这个退出码判红。
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINK_RE = re.compile(r"\]\((?!https?://)([^)\s]+?\.md)(?:#[^)]*)?\)")
IMG_RE = re.compile(r"!\[[^\]]*\]\((?!https?://)([^)\s]+)\)")

links = 0
images = 0
dead = []

for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in (".git", ".github")]
    for name in filenames:
        if not name.endswith(".md"):
            continue
        path = os.path.join(dirpath, name)
        try:
            text = open(path, encoding="utf-8").read()
        except (UnicodeDecodeError, OSError):
            continue
        for raw in LINK_RE.findall(text):
            links += 1
            target = os.path.normpath(os.path.join(dirpath, raw))
            if not os.path.exists(target):
                dead.append((os.path.relpath(path, ROOT), raw))
        for raw in IMG_RE.findall(text):
            images += 1
            target = os.path.normpath(os.path.join(dirpath, raw))
            if not os.path.exists(target):
                dead.append((os.path.relpath(path, ROOT), raw))

print(f"links checked {links} | images checked {images} | dead {len(dead)}")
for page, target in dead[:30]:
    print(f"  DEAD: {page} -> {target}")
if dead:
    print("links FAIL")
    sys.exit(1)
print("links OK")
