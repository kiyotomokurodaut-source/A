#!/usr/bin/env python3
"""d149: 1ページ内で同じ文言のH2が重なっている9ページの見出しを、中身に合わせて言い分ける。冪等。"""
from __future__ import annotations
import argparse, re
from pathlib import Path

PUB = Path(__file__).resolve().parent.parent / "public"
# (ページ, 見出し, 何番目（0始まり）, 新しい見出し)
FIX = [
    ("study-guides/heiganko-kimekata", "出願と判断であわせて確認したいこと", 1, "倍率・滑り止め・後期日程もあわせて確認する"),
    ("study-guides/kyotsu-test-last-week", "本番直前にあわせて確認したいこと", 1, "2日目への切り替えとマークの確認"),
    ("study-guides/shiboukou-sageru", "あわせて読む（判断系ガイド）", 1, "あわせて読む（志望学部を変える判断）"),
    ("study-guides/kyotsu-self-scoring", "あわせて読む（判断系ガイド）", 1, "あわせて読む（ボーダーと共通テスト利用の判断）"),
    ("study-guides/kyotsu-self-scoring", "出願と判断であわせて確認したいこと", 1, "倍率と後期日程もあわせて確認する"),
    ("study-guides/kyotsu-after-switch", "出願と判断であわせて確認したいこと", 1, "後期日程の判断もあわせて確認する"),
    ("specialty/todai-bun3-kokugo", "関連ページ", 1, "同じ科目の過去問の型を確かめる"),
]
ROUTE = {"study-guides/sugaku-route-juken": "数学", "study-guides/eigo-route-juken": "英語", "study-guides/kokugo-route-juken": "国語"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    changed = 0
    pages = {p for p, *_ in FIX} | set(ROUTE)
    for rel in sorted(pages):
        path = PUB / rel / "index.html"
        raw = path.read_text(encoding="utf-8")
        new = raw
        for p, h, idx, rep in FIX:
            if p != rel:
                continue
            ms = list(re.finditer(r"(<h2[^>]*>)" + re.escape(h) + "</h2>", new))
            if len(ms) > idx:
                m = ms[idx]
                new = new[:m.start()] + m.group(1) + rep + "</h2>" + new[m.end():]
        if rel in ROUTE:
            subj = ROUTE[rel]
            h = f"{subj}の学習ルートを、志望校別の対策へつなげる"
            out, pos = [], 0
            for m in re.finditer(r"(<h2[^>]*>)" + re.escape(h) + "</h2>", new):
                tail = new[m.end():m.end() + 400]
                u = re.search(r"。([^。<>]{2,20}?)の" + subj + "対策をまとめました", re.sub(r"<[^>]+>", "", tail))
                out.append(new[pos:m.start()])
                out.append(m.group(1) + (f"{subj}の学習ルートを、{u.group(1)}の対策へつなげる" if u else h) + "</h2>")
                pos = m.end()
            out.append(new[pos:])
            new = "".join(out)
        if new != raw:
            changed += 1
            if not a.check:
                path.write_text(new, encoding="utf-8")
    print(f"d149 dup_h2: 更新 {changed}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
