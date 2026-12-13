#!/usr/bin/env python3
"""r174: 無料相談・無料面談・無料受験戦略診断の「30分」表記を「45分」へ統一する。

背景：r134 で全体を45分に統一したが、その後の各ウェーブ（r151〜r172・d68/d69/d122）
で追加・再生成されたページに30分表記が再混入していた。2026-12-09 に本人が
「45分に統一」と再決定したため、サイト全体を洗い出して残存を全て45分へ寄せる。

変更しない正当な30分表記：
- 月額プランの構成要素である面談30分（面談のみ／面談＋授業、JSON-LD・料金表）
- 紹介特典の「スポット相談30分無料」（通常60分のスポット相談の半分枠の進呈）
- 入試情報（面接・リスニング・エッセイの所要時間）、学習法の時間配分など無関係なもの
- /ai-training/ の法人向け事前相談（別サービスで30分が正本のためディレクトリごと除外）

冪等：置換後文字列は置換前パターンを含まないため、再実行しても追加変更は起きない。
対象は public/ 配下のテキストファイル（ai-training を除く）と build.py の定数。
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
SKIP_DIRS = {PUBLIC / "ai-training"}

PATTERNS: list[tuple[str, str]] = [
    ("無料相談（公式LINE・30分）", "無料相談（公式LINE・45分）"),
    ("無料相談（30分）", "無料相談（45分）"),
    ("無料受験戦略診断（30分）", "無料受験戦略診断（45分）"),
    ("30分の無料", "45分の無料"),
    ("30分無料受験戦略診断", "45分無料受験戦略診断"),
    ("30分無料・オンライン相談", "45分無料・オンライン相談"),
    ("相談は30分無料で", "相談は45分無料で"),
    ("無料相談はオンラインで30分", "無料相談はオンラインで45分"),
    ("無料相談は30分", "無料相談は45分"),
    ("無料相談30分", "無料相談45分"),
    ("オンラインで30分程度", "オンラインで45分程度"),
    ("（オンライン・30分程度）", "（オンライン・45分程度）"),
    ("無料・30分", "無料・45分"),
    ("約30分・オンライン", "約45分・オンライン"),
    ("30分で整理", "45分で整理"),
    ("30分で、次の7日を決める", "45分で、次の7日を決める"),
    ("30分で現在地・学部の配点・次の7日を整理します", "45分で現在地・学部の配点・次の7日を整理します"),
    ("30分で、志望学部の配点と答案から、次にやることを決めます", "45分で、志望学部の配点と答案から、次にやることを決めます"),
    ("30分程度です。オンラインで、ビデオ通話", "45分程度です。オンラインで、ビデオ通話"),
    ("すべての問題を30分で解説する相談ではありません", "すべての問題を45分で解説する相談ではありません"),
    # 第2弾（残存スキャンで見つかった別表記）
    ("30分・無料受験戦略診断", "45分・無料受験戦略診断"),
    ("無料の30分診断", "無料の45分診断"),
    ("30分・無料。", "45分・無料。"),
    ("無料相談はオンライン30分", "無料相談はオンライン45分"),
    ("（30分・オンライン）", "（45分・オンライン）"),
    ("無料相談（オンライン・30分）", "無料相談（オンライン・45分）"),
    ("30分の流れと、対応時間帯", "45分の流れと、対応時間帯"),
    ("申し込み→日時調整→30分の面談→希望者に90日キット", "申し込み→日時調整→45分の面談→希望者に90日キット"),
    ("無料相談: 30分・オンライン", "無料相談: 45分・オンライン"),
]


def iter_targets() -> list[Path]:
    targets: list[Path] = []
    for path in sorted(PUBLIC.rglob("*")):
        if not path.is_file():
            continue
        if any(skip in path.parents for skip in SKIP_DIRS):
            continue
        targets.append(path)
    targets.append(ROOT / "build.py")
    return targets


def main() -> int:
    dry_run = "--dry-run" in sys.argv
    total_by_pattern: dict[str, int] = {old: 0 for old, _ in PATTERNS}
    changed_files: dict[str, int] = {}
    for path in iter_targets():
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, ValueError):
            continue
        new = text
        per_file = 0
        for old, repl in PATTERNS:
            n = new.count(old)
            if n:
                total_by_pattern[old] += n
                per_file += n
                new = new.replace(old, repl)
        if new != text:
            changed_files[str(path.relative_to(ROOT))] = per_file
            if not dry_run:
                path.write_text(new, encoding="utf-8")
    mode = "DRY-RUN" if dry_run else "APPLIED"
    print(f"[{mode}] patterns:")
    for old, _ in PATTERNS:
        print(f"  {total_by_pattern[old]:5d}  {old}")
    print(f"[{mode}] total replacements: {sum(total_by_pattern.values())}")
    print(f"[{mode}] changed files: {len(changed_files)}")
    for f, n in sorted(changed_files.items()):
        print(f"  {n:4d}  {f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
