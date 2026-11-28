#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r36（2026-11-29）第14弾: 主要大学別ページに「併願・他塾併用・料金」の節を足す。

    python3 tools/r36_sections.py           # 適用
    python3 tools/r36_sections.py --check   # 変更の有無だけ確認

対象: /specialty/march/ /specialty/waseda/ /specialty/keio/ /specialty/todai-bunkei/
* MARCHには5大学の傾向を並べた比較表を足す（一般的な傾向の整理であることを明記）。
* 4ページ共通で、予備校・他塾と分担するときの型（面談のみ24,000円から）を表にする。
* 料金・追加費用の正本は /pricing/ と /study-guides/online-tutoring-fees/ へリンクする。
何度実行しても同じ結果になる。
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-11-29"

COMBINE = """<section id="combine-outside"><h2>{heading}</h2><p>{lead}</p><div class="table-scroll"><table class="guide-table"><thead><tr><th>併用の型</th><th>向いている状況</th><th>黒田塾で見る範囲（税込）</th></tr></thead><tbody><tr><td>予備校・学校の授業を軸に、添削と計画だけを任せる</td><td>集団授業で科目全体は進んでいる</td><td>答案添削・週計画・優先順位（面談のみ 月額24,000円から）</td></tr><tr><td>苦手な1科目だけ授業を足す</td><td>英語か数学のどちらかで大きく遅れている</td><td>授業のみ（週1回）月額30,000円と、計画の確認</td></tr><tr><td>独学で進め、答案の確認だけを任せる</td><td>自分で計画を立てられるが、評価がほしい</td><td>単発添削 1答案3,000円、スポット相談 60分12,000円</td></tr></tbody></table></div><p>{note}</p><p>学習管理だけを切り出した使い方は「<a href="/study-coaching/">学習管理・受験コーチング</a>」、月額の内訳と追加費用の見抜き方は「<a href="/study-guides/online-tutoring-fees/">オンライン個別指導の料金の見方</a>」にまとめました。</p></section>
"""

MARCH_TABLE = """<section id="march-compare"><h2>明治・青山学院・立教・中央・法政は、どこで差がつくのか</h2><p>同じMARCHでも、対策の起点は大学によって変わります。次の表は、各大学のページで整理している傾向を1行ずつ並べたものです。出題内容を保証するものではないため、最終的には募集要項と過去問で確認してください。</p><div class="table-scroll"><table class="guide-table"><thead><tr><th>大学</th><th>出題の傾向（一般的な整理）</th><th>併願で重なりやすい点</th><th>対策の起点</th></tr></thead><tbody><tr><td style="white-space:nowrap">明治大学</td><td>学部ごとに出題の個性が強い</td><td>早慶や他のMARCHと併願しやすい</td><td>学部・方式の確定</td></tr><tr><td style="white-space:nowrap">青山学院大学</td><td>英語の比重が高く、学部で形式が違う</td><td>英語が安定しているかで併願先が変わる</td><td>英語の土台</td></tr><tr><td style="white-space:nowrap">立教大学</td><td>学部・方式で科目と配点が変わる</td><td>方式の選択で必要な科目数が変わる</td><td>方式の確定</td></tr><tr><td style="white-space:nowrap">中央大学</td><td>記述の型と科目配分が問われる</td><td>記述の練習量が合否を分ける</td><td>記述の型</td></tr><tr><td style="white-space:nowrap">法政大学</td><td>方式の選び方で科目配分が変わる</td><td>方式ごとに過去問の形式が違う</td><td>方式の選択</td></tr></tbody></table></div><p>5大学の配点・方式・日程は年度で変わります。志望校の欄は、必ず最新の募集要項で確認してください。大学別のページは<a href="/specialty/march/">MARCH専門対策</a>からたどれます。</p></section>
"""

PAGES = {
    "/specialty/march/": {
        "heading": "MARCHを、予備校・他塾と分担して対策する",
        "lead": "MARCHの対策は、集団塾や学校の授業を軸にしながら、答案の確認と計画の管理だけを外に出す形でも進められます。5大学の併願が多く、直前期に過去問が重なるため、誰が何を見るかを先に決めておくことが計画の崩れを防ぎます。",
        "note": "予備校の進度や使っている教材は、面談で確認したうえで重複を減らします。特定の塾を指定したり、やめるよう勧めたりすることはありません。",
        "extra": MARCH_TABLE,
    },
    "/specialty/waseda/": {
        "heading": "早稲田を、予備校・他塾と分担して対策する",
        "lead": "早稲田の学部別対策は、予備校の授業で科目全体を進めながら、学部ごとの答案の確認と計画の管理だけを外に出す形でも進められます。学部が複数にまたがる併願では、どの答案を誰が見るかを決めておくと、直前期に演習が偏りません。",
        "note": "予備校の進度や使っている教材は、面談で確認したうえで重複を減らします。特定の塾を指定したり、やめるよう勧めたりすることはありません。",
        "extra": "",
    },
    "/specialty/keio/": {
        "heading": "慶應を、予備校・他塾と分担して対策する",
        "lead": "慶應の対策は、小論文と英語の添削を継続できるかで差がつきます。予備校の授業で英語の土台を作りながら、小論文の添削と週単位の計画の確認だけを黒田塾で担当する、という分担ができます。",
        "note": "予備校の進度や使っている教材は、面談で確認したうえで重複を減らします。特定の塾を指定したり、やめるよう勧めたりすることはありません。",
        "extra": "",
    },
    "/specialty/todai-bunkei/": {
        "heading": "東大受験を、予備校と学習管理で分担する（面談のみ24,000円）",
        "lead": "東大文系の対策は、予備校の授業で科目全体を進めながら、答案の確認と週単位の計画の管理だけを切り出す形が向いています。授業は足りているが自習の組み立てで止まる場合は、面談のみのプラン（月額24,000円）で、教材の優先順位・課題量・復習の方法・計画の立て直しを扱えます。",
        "note": "予備校の進度や使っている教材は、面談で確認したうえで重複を減らします。東大専門予備校に通っている場合も、答案の確認だけを追加する使い方ができます。特定の塾を指定したり、やめるよう勧めたりすることはありません。",
        "extra": "",
    },
}


def touch_dates(raw: str) -> str:
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                 f'<meta content="{TODAY}" name="last-modified"/>', raw, count=1)
    raw = re.sub(r'"dateModified":"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{TODAY}"', raw)
    raw = re.sub(r"公開版 \d{4}-\d{2}-\d{2}", f"公開版 {TODAY}", raw, count=1)
    return raw


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    for path, cfg in PAGES.items():
        p = PUBLIC / path.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        if 'id="combine-outside"' in raw:
            print(f"unchanged: {path}")
            continue
        block = COMBINE.format(heading=cfg["heading"], lead=cfg["lead"], note=cfg["note"])
        anchor = '<section id="pricing-note">'
        i = raw.find(anchor)
        if i == -1:
            raise SystemExit(f"{path}: pricing anchor not found")
        new = raw[:i] + cfg["extra"] + block + raw[i:]
        new = touch_dates(new)
        if args.check:
            print(f"would update: {path}")
        else:
            p.write_text(new, encoding="utf-8")
            print(f"updated: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
