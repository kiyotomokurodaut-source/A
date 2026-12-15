#!/usr/bin/env python3
"""r206: クラスタ14 P2未着手3件への専用節追加（冪等）。全て /for-parents/ 担当。
- 子ども 勉強しない 親 対応
- 保護者 学習計画 見守り方
- 保護者 塾 面談 質問（r197三者面談節とは別に、保護者が面談で聞く質問の観点）
実績・統計・体験談・医療的診断記述は含まない。
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r206-section"
ANCHOR = '<section id="faq">'

S1 = (
 '<section class="r206-section" id="r206-benkyo-shinai"><h2>子どもが勉強しないとき、保護者はどう対応するか：叱る前に「始められない理由」を分ける</h2>'
 '<p>お子さまが勉強を始めないとき、やる気の問題と決めつける前に、何で止まっているかを確認してください。よくあるのは、課題が大きすぎて最初の一手が分からない、解けない問題が続いて手が止まる、睡眠不足や生活リズムの乱れで集中が続かない、といった学習側の理由です。対応は理由ごとに変わります。課題が大きい場合は「今日はこの問題だけ」と始める単位を小さくし、解けない場合は一段下の基礎問題に戻る形に計画を組み直します。家庭では、勉強時間の長さを毎日問い詰めるより、計画どおりに始められたかを週単位で一緒に確認するほうが続きやすくなります。状況の整理で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S2 = (
 '<section class="r206-section" id="r206-mimamori"><h2>学習計画の見守り方：毎日管理せず、週1回「計画と実行の差」だけを確認する</h2>'
 '<p>保護者の見守りは、毎日の学習を細かく管理する形にすると、家庭内の摩擦が増えやすくなります。おすすめは週1回、決まったタイミングで「今週の計画は何だったか」「実際にできたのはどこまでか」「来週は何を変えるか」の3点だけを短く確認する形です。できなかった理由を責めるのではなく、計画の量が多すぎたのか、つまずいた単元があったのかを分けて聞くと、次の計画の修正につながります。黒田塾では授業の進み具合を週次・月次で保護者の方へ共有しているため、家庭での確認はその共有と重ならない範囲で十分です。見守り方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S3 = (
 '<section class="r206-section" id="r206-mendan-shitsumon"><h2>塾の面談で保護者が聞いておきたい質問：料金の前に「担当・計画・共有」を確認する</h2>'
 '<p>塾の面談や無料相談では、料金の前に次の3点を質問しておくと、入塾後のミスマッチを減らせます。1点目は担当です。「誰が毎回担当し、担当は変わらないか」。2点目は計画です。「志望校から逆算した計画をどう作り、遅れたときにどう組み直すか」。3点目は共有です。「学習の進み具合を保護者へどの頻度で、どんな形で共有するか」。加えて、料金については月額だけでなく、教材費や単発メニューを含めた総額の見通しを確認してください。黒田塾の45分の無料相談でも、この3点から順に確認できます。相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
TARGETS = [
 ("public/for-parents/index.html", [S1, S2, S3], ANCHOR),
]
def main():
    check = "--check" in sys.argv
    changed = 0
    for rel, sections, anchor in TARGETS:
        p = ROOT / rel
        html = p.read_text(encoding="utf-8")
        if MARK in html:
            continue
        if html.count(anchor) != 1:
            raise SystemExit(f"anchor count != 1 in {rel}: {html.count(anchor)}")
        if check:
            print(f"pending: {rel}"); changed += 1; continue
        p.write_text(html.replace(anchor, "".join(sections) + anchor, 1), encoding="utf-8")
        print(f"updated: {rel}"); changed += 1
    print(f"changes: {changed}")
if __name__ == "__main__":
    main()
