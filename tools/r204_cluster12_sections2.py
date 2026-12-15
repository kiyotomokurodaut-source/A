#!/usr/bin/env python3
"""r204: クラスタ12 P2未着手4件への専用節追加（冪等）。
- kou1-kou2: 高1の文理選択の考え方／高1の定期テスト勉強法（2節）
- spring-break-shin-kou3: 新高2の春休みの進め方
- saijuken: 再受験の勉強を始める時期
いずれも <section id="faq"> の直前に挿入。実績・統計・体験談は含まない。
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r204-section"
ANCHOR = '<section id="faq">'

BUNRI = (
 '<section class="r204-section" id="r204-kou1-bunri"><h2>高1の文理選択：科目の好き嫌いだけで決めないための確認順</h2>'
 '<p>高1の文理選択は、大学受験で使う科目の土台を決める最初の分岐です。決めるときは、まず志望する学部・学科の方向（文系・理系・文理融合）から逆算し、その学部で必要になる科目がどちら側にあるかを確認してください。次に、英語・数学・国語の現在の到達度と、授業を受けたときの理解のしやすさを見ます。「数学が苦手だから文系」のように1科目の印象だけで決めると、進学後に必要科目とずれることがあります。迷う場合は、文理どちらにも進める形で英語と数学の基礎を落とさない進め方が安全です。文理選択で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
TEIKI = (
 '<section class="r204-section" id="r204-kou1-teiki"><h2>高1の定期テスト勉強法：テスト2週間前から範囲を「解き直せる形」にする</h2>'
 '<p>高1の定期テストは、範囲が限られているぶん、勉強法の型を作るのに向いています。進め方は、テスト2週間前までに範囲のワークと教科書問題を一通り解き、間違えた問題に印を付けることから始めます。残りの期間は新しい問題を増やすのではなく、印の付いた問題を解き直し、解法を口頭で説明できるかを確認する時間に充ててください。英語は範囲の本文と単語・文法事項を、数学は計算と基本問題の再現を優先します。テスト後は間違えた単元をその週のうちに記録しておくと、受験勉強で同じ穴を繰り返さずに済みます。定期テストと受験勉強の両立で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
SPRING2 = (
 '<section class="r204-section" id="r204-shin-kou2-spring"><h2>新高2の春休みの勉強：高1の穴を埋め、文理どちらにも効く基礎を固める</h2>'
 '<p>新高2の春休みは、受験本番に向けた演習を始める時期ではなく、高1で積み残した基礎を確認する時期です。この記事の新高3向けの進め方（志望校と現在地を並べ、英語と数学の土台を固める）は新高2にもそのまま使えますが、到達目標は下げてください。新高2では、英語は文法の理解と単語の定着、数学は高1範囲の計算と基本問題を自力で解けることが目標です。文理選択を控えている・終えたばかりの時期でもあるため、文理どちらに進んでも使う英語と数学を優先し、科目を広げすぎないことが大切です。春休みの計画の立て方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
SAIJUKEN = (
 '<section class="r204-section" id="r204-saijuken-start"><h2>再受験の勉強はいつから始めるか：試験日から逆算し、生活の枠に先に入れる</h2>'
 '<p>再受験の勉強の開始時期に「遅すぎる」という決まった線はありません。目安は、志望校の試験日から逆算して、基礎の学び直しに必要な期間と、過去問演習に充てる期間を先に置き、残りが今から確保できるかで判断することです。社会人の場合は、開始日を決めること自体より、仕事と生活の中で週に確保できる時間の枠を先に固定できるかが成否を分けます。枠が決まれば、開始が多少遅れても計画は組み直せます。逆に、時間を決めないまま教材だけを買い集めると、始めたつもりのまま進まない期間が長くなります。現在の仕事・生活の状況から開始時期と進め方を整理したい場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
TARGETS = [
 ("public/specialty/kou1-kou2/index.html", [BUNRI, TEIKI]),
 ("public/study-guides/spring-break-shin-kou3/index.html", [SPRING2]),
 ("public/specialty/saijuken/index.html", [SAIJUKEN]),
]
def main():
    check = "--check" in sys.argv
    changed = 0
    for rel, sections in TARGETS:
        p = ROOT / rel
        html = p.read_text(encoding="utf-8")
        if MARK in html:
            continue
        if html.count(ANCHOR) != 1:
            raise SystemExit(f"anchor count != 1 in {rel}: {html.count(ANCHOR)}")
        if check:
            print(f"pending: {rel}"); changed += 1; continue
        p.write_text(html.replace(ANCHOR, "".join(sections) + ANCHOR, 1), encoding="utf-8")
        print(f"updated: {rel}"); changed += 1
    print(f"changes: {changed}")
if __name__ == "__main__":
    main()
