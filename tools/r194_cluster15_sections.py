#!/usr/bin/env python3
"""r194: クラスタ15 P1未着手3件への専用節追加（冪等）。
- taicho-suimin-mental: 不安で勉強が手につかない／不安が強い場合の節
- seiseki-agaranai: スランプの抜け出し方の節
いずれも <section id="faq"> の直前に挿入。医療・診断的記述、実績・統計・体験談は含まない。
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r194-section"
ANCHOR = '<section id="faq">'

TAICHO = (
 '<section class="r194-section" id="r194-fuan"><h2>不安で勉強が手につかないとき：不安と勉強を分けて小さく始める</h2>'
 '<p>結果が気になって不安が強くなると、机に向かっても手が止まり、止まったこと自体がさらに不安を大きくする、という循環に入りやすくなります。この循環を断つには、不安そのものを消そうとするより、勉強の側を「今日やる一つの作業」にまで小さく分けることが先です。たとえば「英語をやる」ではなく「長文の解き直しを1題だけ」「単語を20語だけ確認する」と作業単位で決め、終わったら記録を付ける。小さく終えた事実が積み重なると、手が止まる時間は短くなっていきます。</p>'
 '<p>不安が強い日は、量を落としても構いません。大切なのは、ゼロの日を作らず、翌日に再開できる形で終えることです。睡眠が大きく乱れている場合は、この記事の前半にある生活リズムの整え方を先に確認してください。それでも不安が長く続き、日常生活に支障が出ている場合は、無理をせず保護者や学校、医療機関へ相談してください。学習計画の立て方や優先順位の整理で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
SEISEKI = (
 '<section class="r194-section" id="r194-slump"><h2>スランプだと感じるとき：成績の停滞を「スランプ」と決めつける前に切り分ける</h2>'
 '<p>勉強しているのに点数が動かない期間が続くと、スランプだと感じやすくなります。ただし、実際に答案を見ると、停滞の原因は体調や気持ちの問題ではなく、インプット過多で演習が不足している、復習の間隔が空いている、教材のレベルが合っていない、といった学習方法の側にあることが少なくありません。まずこの記事の前半の切り分けで、自分の停滞がどの原因に当たるかを確認してください。原因が方法の側にあれば、スランプは「抜け出す」のではなく、直す項目を一つ決めて2週間単位で変えていくものになります。</p>'
 '<p>切り分けても原因が一つに絞れない場合や、計画自体が回っていない場合は、答案と一週間の勉強の記録を持ち寄って第三者に見てもらうと整理が早くなります。黒田塾の無料相談（45分・オンライン）でも、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
TARGETS = [
 ("public/study-guides/taicho-suimin-mental/index.html", TAICHO),
 ("public/study-guides/seiseki-agaranai/index.html", SEISEKI),
]
def main():
    check = "--check" in sys.argv
    changed = 0
    for rel, section in TARGETS:
        p = ROOT / rel
        html = p.read_text(encoding="utf-8")
        if MARK in html:
            continue
        if html.count(ANCHOR) != 1:
            raise SystemExit(f"anchor count != 1 in {rel}: {html.count(ANCHOR)}")
        if check:
            print(f"pending: {rel}"); changed += 1; continue
        p.write_text(html.replace(ANCHOR, section + ANCHOR, 1), encoding="utf-8")
        print(f"updated: {rel}"); changed += 1
    print(f"changes: {changed}")
if __name__ == "__main__":
    main()
