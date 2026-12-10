#!/usr/bin/env python3
"""r197: クラスタ18 三者面談1件＋クラスタ9 2件への専用節追加（冪等）。
いずれも <section id="faq"> の直前に挿入。
- for-parents: 三者面談での進路相談の進め方（一般論。黒田塾が三者面談を実施するとは書かない）
- university-exam: 偏差値40台からの大学受験の進め方（合格保証なし）
- coaching-juku-erabikata: コーチング塾の評判の調べ方（競合の未検証情報は書かない）
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r197-section"
ANCHOR = '<section id="faq">'

SANMEN = (
 '<section class="r197-section" id="r197-sansha"><h2>塾の三者面談で進路相談をするとき：生徒・保護者・塾で確認すること</h2>'
 '<p>三者面談は、生徒本人・保護者・塾の三者で、現在の成績と学習の進み具合、志望校と出願の見通しを同じ情報で確認する場です。実りある面談にするには、事前に「いま一番困っていること」と「面談で決めたいこと」を家庭で1つずつ決めておくことが大切です。当日は、模試の結果だけでなく、直近数週間の学習量とつまずいている単元、志望校との距離を科目別にどう埋めるか、次回面談までの具体的な行動まで確認してください。進路の希望が本人と保護者でずれている場合は、その場で結論を急がず、ずれの理由を言葉にして持ち帰ることも面談の役割です。</p>'
 '<p>黒田塾では、授業の進み具合を週次・月次で保護者の方へ共有し、進路や学習計画の相談は45分の無料相談でも受け付けています。三者面談の形式にこだわらず、確認したい論点を先に整理しておくと、どの塾の面談でも短い時間を有効に使えます。相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
HENSACHI = (
 '<section class="r197-section" id="r197-hensachi40"><h2>偏差値40台から大学受験を目指すとき：塾選びと勉強の順番</h2>'
 '<p>模試の偏差値が40台の段階では、志望校の過去問を解くことよりも先に、基礎の穴を科目ごとに特定することが先決です。英語なら単語と基本文法、数学なら計算と基本問題の型、国語なら本文と設問の対応の読み方というように、「どこで止まっているか」を答案と演習記録から切り分けます。偏差値は模試の種類や受験者層で変わる目安であり、40台という数字自体が進路を決めるわけではありません。大切なのは、残り期間で伸ばせる科目と単元に優先順位を付け、週単位で解き直しまで含めた計画に落とすことです。</p>'
 '<p>塾を選ぶときは、偏差値40台の生徒への指導を掲げているかよりも、基礎に戻る進め方を具体的に説明できるか、担当が変わらず進み具合を毎週確認できるか、料金の総額が先に分かるかを確認してください。黒田塾は代表が全回担当し、面談のみ月額24,000円から始められます。現在の位置の切り分けだけでも相談できます。相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
HYOBAN = (
 '<section class="r197-section" id="r197-hyoban"><h2>コーチング塾の評判を調べるときの見方：口コミより先に確認する3点</h2>'
 '<p>特定のコーチング塾の評判を調べるとき、検索結果の口コミだけでは、その塾が自分に合うかは判断できません。口コミは投稿者の学年・志望校・受講期間が自分と違うことが多く、良い評判も悪い評判も条件がそろっていないためです。まず確認したいのは、①計画が「何を・いつまでに・どの教材で」まで具体化されるか、②面談の頻度と担当が固定されるか、③料金の内訳と総額、解約や振替の条件が契約前に書面で分かるか、の3点です。この観点で複数の塾を並べると、評判の印象に流されずに比較できます。</p>'
 '<p>黒田塾については、このページの観点に沿って、面談のみのプランがあること、担当が代表に固定されること、料金は月額のみで入塾金がないことを公式サイトで公開しています。評判の確認とあわせて、無料相談で実際の進め方を確かめる方法もあります。相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
TARGETS = [
 ("public/for-parents/index.html", SANMEN),
 ("public/university-exam/index.html", HENSACHI),
 ("public/study-guides/coaching-juku-erabikata/index.html", HYOBAN),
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
