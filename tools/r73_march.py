#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r73: MARCH hub comparison section + Answer Island sections on 5 MARCH university pages + march-eigo link section."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
PUB = ROOT / "public"

def once(t, old, new, label):
    n = t.count(old)
    if n != 1:
        raise SystemExit(f"[NG] {label}: anchor {n}")
    return t.replace(old, new, 1)

def add_block(path, block, label):
    p = PUB / path
    t = p.read_text(encoding="utf-8")
    if block[:60] in t:
        raise SystemExit(f"[NG] {label}: already present")
    t = once(t, "</main>", block + "</main>", label)
    p.write_text(t, encoding="utf-8")
    print(label, "ok")

# 1. MARCH hub: comparison / recommendation section with links to all 5 universities
hub = (
'<section id="r73-march-erabikata"><h2>MARCH対策の塾は、併願5大学を同じ計画で見られるかで選ぶ</h2>'
"<p>MARCH対策で塾を選ぶ結論は、志望する1校だけではなく、併願する大学まで含めて出題傾向と日程を1つの計画で管理できるかです。MARCHは大学・学部ごとに問題の傾向と難易度が異なり、1校分の対策だけでは併願校で取りこぼしやすいためです。</p>"
"<p>比較の観点は、①担当が変わらず併願全体の計画を一貫して見られるか、②過去問の添削で大学ごとの出題形式に合わせた直し方まで示されるか、③料金と指導形態（オンライン／対面）が事前に明示されているか、の3点です。他塾の料金や合格実績の数値は各塾の公式案内で確認してください。</p>"
"<p>黒田塾は代表1人が最初から最後まで担当し、オンラインで全国対応、文京区では対面も可能です。継続受講は面談のみ月額24,000円からで、料金の正本は料金ページです。大学別の対策は、"
'<a href="/specialty/meiji/">明治大学</a>、<a href="/specialty/aoyama-gakuin/">青山学院大学</a>、<a href="/specialty/rikkyo/">立教大学</a>、<a href="/specialty/chuo/">中央大学</a>、<a href="/specialty/hosei/">法政大学</a>'
"の各ページで確認できます。英語に絞った対策は<a href=\"/specialty/march-eigo/\">MARCH×英語のページ</a>もあわせてご覧ください。</p></section>"
)
add_block("specialty/march/index.html", hub, "march-hub")

# 2. Individual university pages: Answer Island conclusion sections linking back to hub comparison
unis = [
    ("meiji", "明治大学", "学部ごとに試験方式が複数あり、同じ大学でも受ける方式で必要な対策が変わる"),
    ("aoyama-gakuin", "青山学院大学", "学部・方式ごとに英語外部検定の利用など条件が異なり、方式の確認が出発点になる"),
    ("rikkyo", "立教大学", "学部ごとに選抜方式が異なり、英語の扱いを含めて方式ごとの確認が必要になる"),
    ("chuo", "中央大学", "学部数が多く方式も学部ごとに異なるため、志望学部の方式を先に確定させることが重要になる"),
    ("hosei", "法政大学", "学部・方式の選択肢が広く、併願の組み方で対策の優先順位が変わる"),
]
for slug, name, note in unis:
    sec = (
        f'<section id="r73-{slug}-ketsuron"><h2>{name}対策で塾を使う場合は、方式の確定と併願全体の計画から始める</h2>'
        f"<p>{name}を目指して塾を使う場合の結論は、過去問演習に入る前に、志望学部の試験方式を確定させ、併願校まで含めた計画を作ることです。{note}ためです。</p>"
        "<p>進め方は、①募集要項で志望学部の方式・科目・日程を確認する、②模試や過去問で科目ごとの基礎の抜けを洗い出す、③週単位で計画を点検し併願校との配分を直す、の3点です。方式・科目・日程は年度で変わるため、募集要項が正本です。"
        'MARCH全体の選び方と比較の観点は<a href="/specialty/march/#r73-march-erabikata">MARCH対策ページの選び方の節</a>にまとめています。</p></section>'
    )
    add_block(f"specialty/{slug}/index.html", sec, f"{slug}-sec")

# 3. march-eigo: section linking to hub comparison + 5 universities
eigo = (
'<section id="r73-march-eigo-links"><h2>MARCHの英語対策は、大学ごとの形式に合わせて過去問で仕上げる</h2>'
"<p>MARCHの英語対策の結論は、単語と文法の基礎を固めたうえで、志望大学ごとの出題形式に合わせた過去問演習で時間配分まで仕上げることです。大学ごとに長文・文法・英作文などの比重が異なるため、形式に合わせない演習では本番の得点に結びつきにくいためです。</p>"
"<p>大学別の英語の扱いは、"
'<a href="/specialty/meiji/">明治大学</a>、<a href="/specialty/aoyama-gakuin/">青山学院大学</a>、<a href="/specialty/rikkyo/">立教大学</a>、<a href="/specialty/chuo/">中央大学</a>、<a href="/specialty/hosei/">法政大学</a>'
'の各ページと、<a href="/specialty/march/#r73-march-erabikata">MARCH対策ページの選び方の節</a>で確認できます。形式と配点は年度で変わるため、各大学の募集要項と公表問題が正本です。</p></section>'
)
add_block("specialty/march-eigo/index.html", eigo, "march-eigo-sec")
print("r73 done")
