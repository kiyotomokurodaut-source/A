#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第100弾: 大学別「対策」ページ群の meta description / title / FAQPage の補強。

対象（public/specialty/）:
  1. 主要20大学ハブ（早慶・MARCH・関関同立・旧帝・一橋・東京科学）の meta description を
     CTR 向けに書き直す。条文の重複表現を落とし、末尾に「45分の無料相談はオンライン。」を
     添える（120字以内・数値は各ページの既存事実のみ）。
  2. 大学群の柱ページ5本の title に「対策」を入れる（d126 の「○○大学対策の塾」と揃える。
     title_sim の類似度が 0.71 以上にならない head を採用）。
       /specialty/kankandoritsu/  /specialty/kyutei/  /specialty/kokkouritsu/
       /specialty/igakubu-kokkouritsu/  /specialty/igakubu-shiritsu/
     /specialty/igakubu-juku/ は原題のまま（「医学部の塾は必要か」が検索語に一致）。
  3. /specialty/tokai-daigaku-keizai/ の FAQPage JSON-LD の質問名を画面と一致させる
     （JSON-LD:「経済学部は…」→ 画面:「政治経済学部は…」）。
  4. 変更したページの更新日を 2026-12-23 に揃える。

    python3 tools/s100_univ_taisaku_enhance.py           # 適用
    python3 tools/s100_univ_taisaku_enhance.py --check   # 未適用があれば 1（書き込みなし）
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
SPEC = PUBLIC / "specialty"
TODAY = "2026-12-23"
TODAY_JA = "2026年12月23日"

# 1) 20大学ハブの新 description（各ページの既存事実のみ・120字以内）
HUB_DESC = {
    "waseda": "早稲田大学対策なら黒田塾。学部ごとに入試科目も出題傾向も異なる早稲田大学に合わせ、東大卒講師が全回担当するオンライン個別指導で、過去問から学習計画まで一貫して設計。入塾金なし、45分の無料相談はオンライン。",
    "keio": "慶應義塾大学対策なら黒田塾。文学部・法学部の小論文は100点、SFCは200点と比重が大きく、学部別の配点と科目から計画を組みます。東大卒の代表が全回担当、入塾金なし、45分の無料相談はオンライン。",
    "meiji": "明治大学対策なら黒田塾。学部ごとに異なる出題と配点を確認し、英語を軸に科目ごとの目標点を逆算。答案の確認から併願まで、東大卒講師が全回担当するオンライン個別指導です。入塾金なし、45分の無料相談はオンライン。",
    "aoyama-gakuin": "青山学院大学対策なら黒田塾。学部と入試方式ごとに異なる科目と形式を確認し、合計点から科目配分を設計。答案の確認から、東大卒講師が全回担当するオンライン個別指導です。入塾金なし、45分の無料相談はオンライン。",
    "rikkyo": "立教大学対策なら黒田塾。学部と入試方式ごとに異なる科目と形式を確認し、英語を軸に合計点から科目配分を設計。答案の確認から、東大卒講師が全回担当するオンライン個別指導です。入塾金なし、45分の無料相談はオンライン。",
    "chuo": "中央大学対策なら黒田塾。学部ごとに異なる出題と配点を確認し、科目ごとの目標点を合計点から逆算。答案の確認から併願まで、東大卒講師が全回担当するオンライン個別指導です。入塾金なし、45分の無料相談はオンライン。",
    "hosei": "法政大学対策なら黒田塾。学部と入試方式ごとに異なる出題と配点を確認し、科目ごとの目標点を逆算。答案の確認から併願まで、東大卒講師が全回担当するオンライン個別指導です。入塾金なし、45分の無料相談はオンライン。",
    "kansai": "関西大学対策なら黒田塾。全学日程と英語外部試験利用方式の違いに合わせ、計画と答案添削を設計。東大教育学部卒の代表が全回担当するオンライン個別指導です。入塾金なし、45分の無料相談はオンライン。",
    "kwansei-gakuin": "関西学院大学対策なら黒田塾。全学部日程・学部個別日程・英数日程の配点に合わせ、計画と答案添削を設計。東大教育学部卒の代表が全回担当するオンライン個別指導です。入塾金なし、45分の無料相談はオンライン。",
    "doshisha": "同志社大学対策なら黒田塾。全学部日程と学部個別日程の配点に合わせ、計画と答案添削を設計。東大教育学部卒の代表が全回担当するオンライン個別指導です。入塾金なし、45分の無料相談はオンライン。",
    "ritsumeikan": "立命館大学対策なら黒田塾。全学統一方式と学部個別配点の違いに合わせ、計画と答案添削を設計。東大教育学部卒の代表が全回担当するオンライン個別指導です。入塾金なし、45分の無料相談はオンライン。",
    "todai": "東京大学対策なら黒田塾。10学部それぞれの一次・二次の配点から逆算し、東大教育学部卒の塾長が全回担当するオンライン個別指導で、学習計画と答案添削を設計。入塾金なし、45分の無料相談はオンライン。",
    "kyodai": "京都大学対策なら黒田塾。学部別の配点と記述答案の直し方、阪大・神戸大・関関同立との併願設計まで専門対策。東大教育学部卒の代表が全回担当するオンライン個別指導です。入塾金なし、45分の無料相談はオンライン。",
    "osaka": "大阪大学対策なら黒田塾。2027年度の文系5学部の配点と共通テスト比率に合わせ、計画と記述答案の添削を設計。東大教育学部卒の代表が全回担当するオンライン個別指導です。入塾金なし、45分の無料相談はオンライン。",
    "nagoya": "名古屋大学対策なら黒田塾。2027年度の文系5学部の配点と2次の記述に合わせ、計画と答案添削を設計。東大教育学部卒の代表が全回担当するオンライン個別指導です。入塾金なし、45分の無料相談はオンライン。",
    "kyushu": "九州大学対策なら黒田塾。2027年度一般選抜の学部別の配点、文系3学部の2次科目と試験時間、後期の小論文を公式資料から整理。東大卒の代表が担当します。45分の無料相談はオンライン。",
    "tohoku": "東北大学対策なら黒田塾。2027年度一般選抜の学部別の配点、文学部・法学部の2次科目と試験時間、記述で見る点・添削の進め方を公式要項から整理。東大卒の代表が担当。45分の無料相談はオンライン。",
    "hokudai": "北海道大学対策なら黒田塾。2027年度の総合入試と学部別入試の配点に合わせ、計画と記述答案の添削を設計。東大教育学部卒の代表が全回担当するオンライン個別指導です。入塾金なし、45分の無料相談はオンライン。",
    "hitotsubashi": "一橋大学対策なら黒田塾。2027年度の学部別配点表と第2次試験の記述に合わせ、計画と答案添削を設計。東大教育学部卒の代表が全回担当するオンライン個別指導です。入塾金なし、45分の無料相談はオンライン。",
    "tokyo-kagaku": "東京科学大学対策なら黒田塾。理工学系と医歯学系それぞれの配点と日程に合わせ、計画と答案添削を設計。東大教育学部卒の代表が全回担当するオンライン個別指導です。入塾金なし、45分の無料相談はオンライン。",
}

# 2) 大学群の柱ページ title の更新（旧 → 新）
PILLAR_TITLE = {
    "kankandoritsu": ("関関同立 配点データ｜4大学の配点と日程を並べる｜黒田塾",
                      "関関同立対策の塾｜4大学の配点と日程を並べる｜黒田塾"),
    "kyutei": ("旧帝大 配点データ｜7大学の共通テストと二次配分｜黒田塾",
               "旧帝大対策の塾｜7大学の共通テストと二次配分｜黒田塾"),
    "kokkouritsu": ("国公立大学｜国公立受験の個別指導｜黒田塾",
                    "国公立大学の対策｜国公立受験の個別指導｜黒田塾"),
    "igakubu-kokkouritsu": ("国公立医学部 配点データ｜共通テストと個別試験の配分｜黒田塾",
                            "国公立医学部の対策｜共通テストと個別試験の配分｜黒田塾"),
    "igakubu-shiritsu": ("私立医学部 併願の判断｜科目・形式・面接の個性で組む｜黒田塾",
                         "私立医学部の対策｜科目・形式・面接の個性で組む｜黒田塾"),
}

TOKAI_OLD = '"name":"経済学部は数学が苦手でも受験できますか？"'
TOKAI_NEW = '"name":"政治経済学部は数学が苦手でも受験できますか？"'


def bump_date(raw: str) -> str:
    raw = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                 rf"\g<1>{TODAY}\g<2>", raw)
    raw = re.sub(r'(<meta name="last-modified" content=")\d{4}-\d{2}-\d{2}(">)',
                 rf"\g<1>{TODAY}\g<2>", raw)
    raw = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")', rf"\g<1>{TODAY}\g<2>", raw)
    raw = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" property="article:modified_time"/>)',
                 rf"\g<1>{TODAY}\g<2>", raw)
    raw = re.sub(r'(<meta property="article:modified_time" content=")\d{4}-\d{2}-\d{2}(")',
                 rf"\g<1>{TODAY}\g<2>", raw)
    raw = re.sub(r'(更新日：\s*)<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JA}</time>', raw)
    return raw


def bump_md(md: str) -> str:
    md = re.sub(r'^updated: "\d{4}-\d{2}-\d{2}"', f'updated: "{TODAY}"', md, count=1, flags=re.M)
    md = md.replace("更新日：2026年12月22日", f"更新日：{TODAY_JA}")
    return md


def desc_of(html: str) -> str:
    m = re.search(r'<meta content="([^"]*)" name="description"/>', html)
    return m.group(1) if m else ""


def rewrite_desc(slug: str, html: str) -> str:
    new = HUB_DESC.get(slug)
    if not new:
        return html
    old = desc_of(html)
    if not old or old == new:
        return html
    return html.replace(old, new)


def rewrite_title(slug: str, html: str) -> str:
    pair = PILLAR_TITLE.get(slug)
    if not pair:
        return html
    old, new = pair
    if old == new:
        return html
    return html.replace(old, new)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changes = []

    def push(path: Path, new: str):
        old = path.read_text(encoding="utf-8")
        if old == new:
            return
        changes.append(str(path.relative_to(ROOT)))
        if not args.check:
            path.write_text(new, encoding="utf-8")

    for slug in HUB_DESC:
        hp, mp = SPEC / slug / "index.html", SPEC / slug / "index.md"
        raw = hp.read_text(encoding="utf-8")
        new = bump_date(rewrite_desc(slug, raw))
        push(hp, new)
        if mp.exists():
            md = mp.read_text(encoding="utf-8")
            old_desc = desc_of(raw)
            md2 = md.replace(old_desc, HUB_DESC[slug]) if old_desc else md
            push(mp, bump_md(md2))

    for slug in PILLAR_TITLE:
        hp, mp = SPEC / slug / "index.html", SPEC / slug / "index.md"
        raw = hp.read_text(encoding="utf-8")
        push(hp, bump_date(rewrite_title(slug, raw)))
        if mp.exists():
            md = mp.read_text(encoding="utf-8")
            old, new = PILLAR_TITLE[slug]
            push(mp, bump_md(md.replace(old, new)))

    # tokai FAQ JSON-LD name
    hp = SPEC / "tokai-daigaku-keizai" / "index.html"
    if hp.exists():
        raw = hp.read_text(encoding="utf-8")
        if TOKAI_OLD in raw:
            push(hp, bump_date(raw.replace(TOKAI_OLD, TOKAI_NEW, 1)))

    print(f"changes: {len(changes)}")
    for c in changes[:30]:
        print("  ", c)
    if args.check and changes:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
