#!/usr/bin/env python3
"""d132（2026-12-29）: 大学別「二次試験の残り1か月」ガイド17本と大学ページをつなぐ。

1. 各ガイドの「よくある質問（FAQ）」の前に、4週間の進め方の節を足す。
   科目と配点はその大学の入試対策ページ（/specialty/<大学>/）で確かめるよう案内する
   （ガイド側に配点の数字は書かない）。
2. 大学ページからガイドへのリンクがない場合は、大学ページの「よくある質問」の前に
   1行の案内を足す。

使い方:
    python3 tools/d132_niji_hub.py           # 適用
    python3 tools/d132_niji_hub.py --check   # 未適用があれば 1
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
TODAY = "2026-12-29"
TODAY_JA = "2026年12月29日"

PAIRS: dict[str, tuple[str, str]] = {
    "chiba-daigaku": ("chiba", "千葉大学"),
    "handai": ("osaka", "大阪大学"),
    "hiroshima-daigaku": ("hiroshima-daigaku", "広島大学"),
    "hitotsubashi": ("hitotsubashi", "一橋大学"),
    "hokudai": ("hokudai", "北海道大学"),
    "kanazawa-daigaku": ("kanazawa-daigaku", "金沢大学"),
    "kobedai": ("kobe", "神戸大学"),
    "kumamoto-daigaku": ("kumamoto-daigaku", "熊本大学"),
    "kyodai": ("kyodai", "京都大学"),
    "kyudai": ("kyushu", "九州大学"),
    "meidai": ("nagoya", "名古屋大学"),
    "niigata-daigaku": ("niigata-daigaku", "新潟大学"),
    "okayama-daigaku": ("okayama-daigaku", "岡山大学"),
    "todai": ("todai", "東京大学"),
    "tohoku": ("tohoku", "東北大学"),
    "tsukuba": ("tsukuba", "筑波大学"),
    "yokokoku": ("yokohama-kokuritsu", "横浜国立大学"),
}
G_MARK, G_END = "<!-- d132:plan -->", "<!-- /d132:plan -->"
H_MARK, H_END = "<!-- d132:niji -->", "<!-- /d132:niji -->"
FAQ_G = re.compile(r'<section[^>]*>\s*<h2[^>]*>よくある質問（FAQ）</h2>')
FAQ_H = '<section id="faq">'


def bump(raw: str) -> str:
    raw = re.sub(r'<meta name="last-modified" content="\d{4}-\d{2}-\d{2}">',
                 f'<meta name="last-modified" content="{TODAY}">', raw)
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                 f'<meta content="{TODAY}" name="last-modified"/>', raw)
    raw = re.sub(r'"dateModified":(\s*)"\d{4}-\d{2}-\d{2}"', rf'"dateModified":\g<1>"{TODAY}"', raw)
    raw = re.sub(r'(更新日：\s*)<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JA}</time>', raw)
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" property="article:modified_time"/>',
                 f'<meta content="{TODAY}" property="article:modified_time"/>', raw)
    return raw


def plan(hub: str, u: str) -> str:
    return (
        f'{G_MARK}<section id="d132-plan"><h2>{u}の二次試験まで、4週間の進め方</h2>'
        f'<p>残り1か月を4週に分け、各週で終える内容を決めておくと、直前に慌てずに済みます。'
        f'受ける学部の科目と配点は、<a href="/specialty/{hub}/">{u}の入試対策ページ</a>で先に確かめてください。'
        "配点の大きい科目から時間を割り当てます。</p><ol>"
        f"<li><strong>1週目（失点の洗い出し）</strong>：{u}の過去問を本番と同じ時間で解き、大問ごとの得点と、"
        "知識不足・読み違い・時間切れ・記述の減点のどれで失点したかを記録します。</li>"
        "<li><strong>2週目（配点の大きい科目の補強）</strong>：1週目の記録のうち、配点の大きい科目の失点から直します。"
        "新しい参考書は増やさず、今の教材の該当箇所に戻ります。</li>"
        "<li><strong>3週目（答案の書き直し）</strong>：記述の答案を解答例や添削と比べて書き直し、"
        "同じ減点を繰り返さない書き方に揃えます。</li>"
        "<li><strong>4週目（本番の再現と体調）</strong>：試験当日と同じ時間割と科目順で1回解いたら、"
        "新しいことは増やさず、間違えた問題の見直しと睡眠のリズムを整えることに時間を使います。</li></ol>"
        "<p>共通テストの結果が出てから二次試験までの日数は、年度や日程によって違います。"
        "実際の残り日数に合わせて、各週の内容を前後させてください。</p></section>"
        f"{G_END}\n"
    )


def hub_line(slug: str, u: str) -> str:
    return (f'{H_MARK}<p class="d132-niji">二次試験の直前期は、'
            f'<a href="/study-guides/{slug}-niji-1kagetsu/">{u}二次試験の残り1か月の進め方</a>'
            f"も確かめてください。</p>{H_END}\n")


def put(f: Path, block: str, mark: str, end: str, anchor, check: bool, do_bump: bool) -> bool:
    raw = f.read_text(encoding="utf-8")
    if mark in raw:
        cur = re.search(re.escape(mark) + r".*?" + re.escape(end) + r"\n?", raw, re.S)
        if cur.group(0) == block:
            return False
        new = raw[:cur.start()] + block + raw[cur.end():]
    else:
        m = anchor.search(raw) if hasattr(anchor, "search") else None
        if m is None and isinstance(anchor, str) and raw.count(anchor) == 1:
            i = raw.find(anchor)
            new = raw[:i] + block + raw[i:]
        elif m is not None:
            new = raw[:m.start()] + block + raw[m.start():]
        else:
            print(f"  （差し込み位置なし）{f}")
            return False
    if do_bump:
        new = bump(new)
    if not check:
        f.write_text(new, encoding="utf-8")
    return True


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    n = 0
    for slug, (hub, u) in PAIRS.items():
        g = PUBLIC / "study-guides" / f"{slug}-niji-1kagetsu" / "index.html"
        h = PUBLIC / "specialty" / hub / "index.html"
        if not g.exists() or not h.exists():
            print(f"  （ページなし）{slug}")
            continue
        n += put(g, plan(hub, u), G_MARK, G_END, FAQ_G, a.check, True)
        hraw = h.read_text(encoding="utf-8")
        if H_MARK in hraw or f'/study-guides/{slug}-niji-1kagetsu/' not in hraw:
            n += put(h, hub_line(slug, u), H_MARK, H_END, FAQ_H, a.check, False)
    print(f"d132 niji_hub: {'未適用' if a.check else '更新'} {n}件")
    return 1 if a.check and n else 0


if __name__ == "__main__":
    raise SystemExit(main())
