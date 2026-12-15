#!/usr/bin/env python3
"""d125（2026-12-09）: 題名の競合解消・トップの更新日・規約ページのOGP。

1. 題名の競合（カニバリ）を解く
   同じ「〇〇に強い黒田塾」「塾の選び方」「大学受験の塾はいつから」で始まる
   ページが2本ずつあり、検索結果でどちらを出すか Google が迷う状態だった。
   - 学習ガイド側（study-guides/*）は「〇〇の対策」「〇〇の勉強法」など
     調べ物の言い方に寄せ、塾の指導ページ（specialty/* など）と役割を分ける。
   - specialty/eigo・sugaku・junior-high-exam は、同じ科目・学年の
     相談ページ（english-support・math-support・chugaku-juken）と
     言葉が重ならないよう、扱う範囲を題名に出す。
   生成元（r152_title_reform2 など）の古い題名も同じ文字列で置き換え、
   r 系のツールを回しても戻らないようにする（d121 と同じやり方）。

2. トップ（/）の meta last-modified を JSON-LD の dateModified に揃える。
3. 規約3ページ（/legal/・/materials/terms/・/privacy/）に
   og:site_name と og:locale を足す（他の全ページと同じ値）。

使い方:
    python3 tools/d125_meta_aio.py           # 適用
    python3 tools/d125_meta_aio.py --check   # 未適用があれば 1（書き込みなし）
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import d114_fix as D  # noqa: E402

TITLES: dict[str, str] = {
    "study-guides/koubo-suisen-taisaku": "公募推薦の対策ガイド｜出願条件から書類・面接・小論文までの順番｜黒田塾",
    "study-guides/waseda-seikei": "早稲田政経の入試対策｜数学必須と総合問題の備え方｜黒田塾",
    "study-guides/keio-sho-a": "慶應商学部A方式の対策｜数学と地歴の配分の決め方｜黒田塾",
    "study-guides/waseda-sho-math": "早稲田商学部の数学｜選ぶかどうかの判断基準と勉強の順番｜黒田塾",
    "study-guides/keio-law": "慶應法学部の入試対策｜英語・地歴・論述力の勉強法｜黒田塾",
    "study-guides/choosing-a-juku": "塾の種類を比較｜集団・個別・家庭教師・学習管理の違いと判断基準",
    "study-guides/juku-itsukara": "塾は高1・高2・高3のいつから？始めるサインと学年別の準備｜黒田塾",
    "specialty/eigo": "大学受験英語の専門対策｜長文・文法・英作文を分けて指導｜黒田塾",
    "specialty/sugaku": "文系数学の専門対策｜計算・方針・答案を分けて個別指導｜黒田塾",
    "junior-high-exam": "中学受験のオンライン家庭教師｜通塾と併用する個別指導｜黒田塾",
}

LEGAL = ("legal", "materials/terms", "privacy")
OG_SITE = '<meta property="og:site_name" content="黒田塾（大学受験・オンライン）">'
OG_LOCALE = '<meta property="og:locale" content="ja_JP">'
OG_TYPE = '<meta property="og:type" content="website">'

GENERATORS = sorted((ROOT / "tools").glob("*.py"))

TODAY = "2026-12-09"
TODAY_JA = "2026年12月9日"


def bump(raw: str) -> str:
    """D.bump と同じ置き換えを、この回の日付で行う（D.TODAY は 12/4 のまま）。"""
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                 f'<meta content="{TODAY}" name="last-modified"/>', raw)
    raw = re.sub(r'"dateModified":\s*"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{TODAY}"', raw)
    raw = re.sub(r'(更新日：\s*)<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JA}</time>', raw)
    return raw


def title_head(t: str) -> str:
    return t.split("｜")[0]


def fix_titles(w: D.W) -> None:
    heads: dict[str, str] = {}
    for f in sorted(D.PUBLIC.rglob("index.html")):
        rel = str(f.parent.relative_to(D.PUBLIC))
        if rel not in TITLES:
            t = D.title_of(f.read_text(encoding="utf-8")) or ""
            heads.setdefault(title_head(t), rel)
    changed: dict[str, str] = {}
    for rel, new_t in TITLES.items():
        assert 12 <= len(new_t) <= 40, (rel, len(new_t))
        assert title_head(new_t) not in heads, (rel, heads.get(title_head(new_t)))
        f = D.page(rel)
        raw = w.read(f)
        old = D.title_of(raw)
        if old != new_t:
            changed[old] = new_t
            w.put(f, bump(D.replace_title(raw, old, new_t)), "題名")
    if not changed:
        return
    for f in GENERATORS:
        if f.name.startswith("d125_"):
            continue
        raw = w.read(f)
        new = raw
        for old, nt in changed.items():
            new = new.replace(f'"{old}"', f'"{nt}"').replace(f"'{old}'", f"'{nt}'")
        if new != raw:
            w.put(f, new, "題名（生成元）")
    # 一覧ページなどのリンク文字列に古い題名がそのまま残っていれば揃える。
    for f in sorted(D.PUBLIC.rglob("index.html")):
        raw = w.read(f)
        new = raw
        for old, nt in changed.items():
            new = new.replace(f">{old}<", f">{nt}<")
        if new != raw:
            w.put(f, new, "一覧の題名")


def fix_home_date(w: D.W) -> None:
    f = D.PUBLIC / "index.html"
    raw = w.read(f)
    i = raw.find('"@id":"https://kurodaschool.jp/#webpage"')
    m = re.compile(r'"dateModified":"(\d{4}-\d{2}-\d{2})"').search(raw, i) if i >= 0 else None
    if not m:
        print("  （トップの dateModified なし）")
        return
    new = re.sub(r'<meta name="last-modified" content="\d{4}-\d{2}-\d{2}">',
                 f'<meta name="last-modified" content="{m.group(1)}">', raw, count=1)
    if new != raw:
        w.put(f, new, "更新日")


def fix_legal_og(w: D.W) -> None:
    for rel in LEGAL:
        f = D.page(rel)
        raw = w.read(f)
        if "og:site_name" in raw and "og:locale" in raw:
            continue
        if raw.count(OG_TYPE) != 1:
            print(f"  （og:type の位置なし）{rel}")
            continue
        add = ""
        if "og:site_name" not in raw:
            add += "\n" + OG_SITE
        if "og:locale" not in raw:
            add += "\n" + OG_LOCALE
        w.put(f, raw.replace(OG_TYPE, OG_TYPE + add, 1), "OGP")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    w = D.W(a.check)
    for step in (fix_titles, fix_home_date, fix_legal_og):
        step(w)
        if not a.check:
            for p, s in w.changed.items():
                p.write_text(s, encoding="utf-8")
            w.changed.clear()
    print(f"d125 meta_aio: {'未適用 ' + str(len(w.changed)) + '件' if a.check else '完了'}")
    return 1 if a.check and w.changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
