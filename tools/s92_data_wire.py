#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第92弾: 新設の公開データ3本（名古屋・九州・北海道大学）への文脈リンクを既存ページへ追加する。

    python3 tools/s92_data_wire.py            # 適用（冪等）
    python3 tools/s92_data_wire.py --check    # 未適用なら exit 1
"""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
START = "<!-- s92:data-rel:start -->"
END = "<!-- s92:data-rel:end -->"

REL = {
    "/specialty/nagoya/": ("名古屋大学 令和9年度 一般選抜データ（配点・募集人員）", "/data/nagoya-2027/"),
    "/specialty/nagoya-igaku/": ("名古屋大学 令和9年度 一般選抜データ（配点・募集人員）", "/data/nagoya-2027/"),
    "/specialty/kyushu-dai/": ("九州大学 令和9年度 一般選抜データ（配点・募集人員）", "/data/kyushu-2027/"),
    "/specialty/kyushu-igaku/": ("九州大学 令和9年度 一般選抜データ（配点・募集人員）", "/data/kyushu-2027/"),
    "/specialty/hokudai/": ("北海道大学 令和9年度 一般選抜データ（配点・募集人員）", "/data/hokudai-2027/"),
    "/specialty/hokudai-igaku/": ("北海道大学 令和9年度 一般選抜データ（配点・募集人員）", "/data/hokudai-2027/"),
}


def apply(path: str, label: str, href: str) -> tuple[str, bool]:
    p = PUBLIC / path.strip("/") / "index.html"
    raw = p.read_text(encoding="utf-8")
    if START in raw or f'href="{href}"' in raw:
        return raw, False
    block = (
        START
        + '<nav class="s92-data-rel" aria-label="関連する公開データ">'
        + '<p><strong>関連する公開データ：</strong>'
        + f'<a href="{href}">{label}</a>'
        + '</p></nav>'
        + END
    )
    i = raw.rfind("</main>")
    if i < 0:
        return raw, False
    new = raw[:i] + block + raw[i:]
    p.write_text(new, encoding="utf-8")
    return new, True


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    todo = []
    for path, (label, href) in REL.items():
        p = PUBLIC / path.strip("/") / "index.html"
        if not p.is_file():
            todo.append(f"{path} (missing)")
            continue
        raw = p.read_text(encoding="utf-8")
        if START not in raw and f'href="{href}"' not in raw:
            todo.append(path)
    if args.check:
        if todo:
            print("s92_data_wire: 未適用", len(todo), todo[:8])
            return 1
        print("s92_data_wire: PASS")
        return 0
    n = 0
    for path, (label, href) in REL.items():
        _new, changed = apply(path, label, href)
        n += int(changed)
    print(f"s92_data_wire: {n}ページへ関連データリンクを追加")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
