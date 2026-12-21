#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第98弾(r397統合後): タグ開閉の不備（deep #160）を修復する。冪等・--check対応。

script/style の中身は同じ長さの空白に置き換えて走査し、オフセットを保つ。
余分な閉じタグは除去し、未閉じタグは </body> の前で閉じる。
"""
from __future__ import annotations
import argparse, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
VOID = {"area","base","br","col","embed","hr","img","input","link","meta","param","source","track","wbr"}


def mask(raw: str) -> str:
    def sp(m): return " " * len(m.group(0))
    out = re.sub(r"<script\b.*?</script>", sp, raw, flags=re.S)
    out = re.sub(r"<style\b.*?</style>", sp, out, flags=re.S)
    return out


def tokens(raw: str):
    scan = mask(raw)
    svg = 0
    for m in re.finditer(r"<(/?)([a-zA-Z0-9]+)([^>]*)>", scan):
        closing, tag, rest = m.group(1), m.group(2).lower(), m.group(3)
        if tag == "svg":
            svg += -1 if closing else 1
            continue
        if svg > 0 or tag in VOID or rest.rstrip().endswith("/"):
            continue
        yield m.start(), m.end(), bool(closing), tag


def analyze(raw: str):
    stack = []
    stray = []
    for s, e, closing, tag in tokens(raw):
        if not closing:
            stack.append(tag)
        elif tag in stack:
            while stack and stack[-1] != tag:
                stack.pop()
            if stack:
                stack.pop()
        else:
            stray.append((s, e, tag))
    return stray, stack


def fix(raw: str) -> str:
    for _ in range(5):
        stray, stack = analyze(raw)
        if not stray and not stack:
            break
        if stray:
            s, e, tag = stray[-1]
            raw = raw[:s] + raw[e:]
            continue
        add = "".join(f"</{t}>" for t in reversed(stack))
        i = raw.rfind("</body>")
        raw = (raw[:i] + add + raw[i:]) if i > 0 else raw + add
    return raw


def main() -> int:
    ap = argparse.ArgumentParser(); ap.add_argument("--check", action="store_true"); args = ap.parse_args()
    changed = []
    for p in sorted(PUBLIC.rglob("*.html")):
        raw = p.read_text(encoding="utf-8")
        stray, stack = analyze(raw)
        if not stray and not stack:
            continue
        new = fix(raw)
        if new != raw:
            changed.append(str(p.relative_to(PUBLIC)))
            if not args.check:
                p.write_text(new, encoding="utf-8")
    print(f"s98_struct_fix: changed {len(changed)} pages")
    if args.check and changed:
        print(changed[:20])
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
