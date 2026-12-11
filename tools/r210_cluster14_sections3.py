#!/usr/bin/env python3
"""r210: クラスタ14 P2未着手4件への専用節追加（冪等）。
- 親子 受験 すれ違い / 子ども やる気 出ない 親 → /study-guides/parents-koekake/
- 成績 下がった 親 対応 / 偏差値 上がらない 親 → /study-guides/parents-mock-exam-bad-result/
実績・統計・体験談・医療的診断記述は含まない。
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r210-section"
ANCHOR = '<section id="faq">'

K1 = (
 '<section class="r210-section" id="r210-oyako-surechigai"><h2>受験をめぐる親子のすれ違い：意見の違いの多くは「見ている情報の差」から生まれる</h2>'
 '<p>保護者は締切や全体の残り期間を見て焦り、本人は目の前の課題の重さを見て余裕がない、という形ですれ違いが起きやすくなります。どちらが正しいかではなく、見ている情報が違うことが原因です。対策は、模試の結果・出願までの日程・今週の計画を1か所にまとめ、話し合う日時を先に決めておくことです。その場以外で勉強内容に口を出しすぎないと、本人の負担も下がります。進路や志望校の意見が割れたときは、感情ではなく「締切・条件・現在の到達度」の3点を並べてから判断してください。家庭だけでの整理が難しい場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
K2 = (
 '<section class="r210-section" id="r210-yaruki-denai"><h2>子どものやる気が出ないとき：やる気を待たず、「始められる形」に変える</h2>'
 '<p>やる気は行動の前に必ず出るものではなく、始めてから乗ってくることも多いものです。保護者ができるのは、本人の性格や気持ちを決めつけることではなく、始められない理由を取り除く手伝いです。課題が大きすぎる場合は30分で終わる単位に分け、机に向かう開始時刻だけを先に固定し、終わったかどうかは週1回だけ一緒に確認します。「やる気を出して」という声かけより、「今日はこの1問から」という具体的な入口の提示のほうが動き出しやすくなります。数週間たっても生活リズムごと崩れている場合は、無理に勉強量を増やさず、計画自体の組み直しを塾や学校と相談してください。相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
M1 = (
 '<section class="r210-section" id="r210-seiseki-sagatta"><h2>成績が下がったとき、保護者はどう対応するか：その日のうちに結論を出さない</h2>'
 '<p>模試やテストの成績が下がると、志望校の変更や勉強量の増加をその日のうちに決めたくなりますが、まず確認したいのは「どの科目の、どの単元で落としたか」です。合計点だけでは、ケアレスミスなのか、基礎の抜けなのか、時間配分なのかが分かりません。本人と一緒に科目別の内訳を見て、落とした理由を分けてから、直す順番を決めてください。保護者の役割は、結果への落胆を伝えることではなく、次の確認日（次の模試や週の振り返り）まで計画を一緒に見守ることです。判断に迷う場合は、成績表を持って相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
M2 = (
 '<section class="r210-section" id="r210-hensachi-agaranai"><h2>偏差値が上がらない期間が続くとき：偏差値は「相対的な位置」だと捉え直す</h2>'
 '<p>偏差値は受験者全体の中での相対的な位置を示す指標で、自分の得点が上がっていても、周りも伸びていれば偏差値は横ばいに見えます。そのため、偏差値だけで努力の成果を判断しないことが大切です。あわせて見たいのは、科目ごとの正答率が以前と比べてどう変わったか、以前は解けなかった問題が解けるようになったか、といった中身の変化です。数か月にわたって中身も変わらない場合は、勉強量ではなく、解き直しのやり方や計画の組み方を見直す段階です。保護者は「偏差値が上がらない」という一言で急かさず、中身の変化を本人と一緒に確認してください。見直しの相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
TARGETS = [
 ("public/study-guides/parents-koekake/index.html", [K1, K2], ANCHOR),
 ("public/study-guides/parents-mock-exam-bad-result/index.html", [M1, M2], ANCHOR),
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
