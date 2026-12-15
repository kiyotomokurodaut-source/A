#!/usr/bin/env python3
"""r195: クラスタ12 P1未着手2件への専用節追加（冪等）。
- summer-break-study-plan: 高1の夏休み専用節
- gap-year-study-plan: 浪人生の冬休み・直前期専用節
いずれも <section id="faq"> の直前に挿入。実績・統計・体験談は含まない。
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r195-section"
ANCHOR = '<section id="faq">'

SUMMER = (
 '<section class="r195-section" id="r195-kou1-summer"><h2>高1の夏休みの勉強法：先取りより、1学期の穴を埋める夏にする</h2>'
 '<p>高1の夏休みは、受験までまだ時間があるからこそ、2年生・3年生になってから取り返しにくくなる土台を固める時期です。新しい範囲へ先取りで進むより、まず1学期に習った英語と数学で「分かったつもり」で止まっている単元がないかを確認してください。英語は文法の理解と英単語の定着、数学は計算の正確さと基本問題を自力で解き切れるかが土台になります。この土台に穴があると、2学期以降の授業が積み上がるほど取り返しが難しくなります。</p>'
 '<p>進め方は、この記事の前半にある「仕上げるものを先に決める」に沿って、高1の場合は仕上げるものを1〜2科目に絞るのが現実的です。部活動がある場合は、練習のない時間帯に固定枠を置き、量ではなく「毎日触れる科目」と「週に数回まとめて解く科目」を分けてください。夏の終わりに、1学期の範囲のテスト範囲をもう一度解き直し、解けるようになった単元と残った単元を分けて記録しておくと、2学期の計画が立てやすくなります。何から手をつけるか迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
GAPYEAR = (
 '<section class="r195-section" id="r195-ronin-winter"><h2>浪人生の冬休みの勉強：新しいことより、解けるはずの問題を取り切る時期</h2>'
 '<p>浪人生にとって冬休みは、共通テストと二次試験を前にした最後のまとまった調整期間です。この時期に新しい参考書や新しい解法に手を広げると、既に積み上げてきた解き方が曖昧なまま本番を迎えることになりかねません。優先順位は、過去問と模試の解き直しで「解けるはずなのに落とした問題」を洗い出し、その原因が知識の不足か、時間配分か、ケアレスミスかを分けて潰していくことです。やることを増やすのではなく、落とす理由を減らす時期と捉えてください。</p>'
 '<p>日々の組み立ては、この記事の前半にある週の設計を土台に、午前は本番の時間帯に合わせた演習、午後は解き直しと弱点の確認、夜は翌日の演習範囲の準備という形に寄せると、本番のリズムに近づきます。生活リズムは直前期ほど崩れやすいため、起床時刻を先に固定し、睡眠を削って演習量を増やさないでください。直前期の計画の立て直しや優先順位の整理で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
TARGETS = [
 ("public/study-guides/summer-break-study-plan/index.html", SUMMER),
 ("public/study-guides/gap-year-study-plan/index.html", GAPYEAR),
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
