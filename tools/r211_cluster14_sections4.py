#!/usr/bin/env python3
"""r211: クラスタ14 P2未着手4件への専用節追加（冪等）。
- 過去問 点数 親 確認 / 模試 申し込み 保護者 → /study-guides/parents-mock-exam-hantei/
- 受験校 親子 意見 違う / 安全校 決め方 保護者 → /study-guides/heiganko-kimekata/
特定大学の制度・日付・金額、実績・統計・体験談・医療的診断記述は含まない。
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r211-section"
ANCHOR = '<section id="faq">'

H1 = (
 '<section class="r211-section" id="r211-kakomon-tensu"><h2>過去問の点数を保護者が確認するとき：合計点より「科目別・単元別の落とし方」を見る</h2>'
 '<p>過去問の点数は、志望校に届くかどうかをその場で判定するためのものではなく、残り期間で何を直すかを決める材料です。保護者が確認するときは、合計点だけを見て一喜一憂せず、科目ごとに「どの単元で落としたか」「時間配分で解き切れなかった問題はないか」を本人と一緒に分けてください。点数の記録は、実施日・科目・得点・落とした理由を1枚に残す形が続けやすく、回を重ねるごとに変化が見えるようになります。点数が伸びない回があっても、その日のうちに志望校の結論を出さず、落とした理由の直し方を次の計画に反映できているかを確認する役割に徹すると、本人の負担も下がります。見方の相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
H2 = (
 '<section class="r211-section" id="r211-moshi-moshikomi"><h2>模試の申し込みは保護者が担うべきか：手続きは分担し、受験する模試の選択は本人と一緒に決める</h2>'
 '<p>模試の申し込みは、締切・支払い・受験票の管理といった手続きの部分を保護者が担うと、本人が勉強に集中しやすくなります。一方で、どの模試を受けるかは、志望校の判定が必要な時期か、苦手単元の確認が目的かによって変わるため、本人と目的を共有してから決めてください。模試を増やしすぎると復習の時間が取れなくなるため、受けた模試は解き直しまでを1セットとして計画に入れることが前提です。申し込み方法や締切は模試ごとに異なるため、主催者の公式案内で確認してください。模試の選び方や結果の使い方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
G1 = (
 '<section class="r211-section" id="r211-juken-ko-iken"><h2>受験校で親子の意見が違うとき：希望の違いを「条件の違い」に置き換えて並べる</h2>'
 '<p>受験校の選び方で親子の意見が違うとき、どちらが正しいかを決めようとすると話し合いが平行線になりやすくなります。まず分けてほしいのは、志望の強さ・通学や費用などの条件・現在の到達度という、性質の違う3点です。それぞれを書き出して並べると、意見が違うのはどの点なのかが見え、譲れる点と譲れない点の整理ができます。出願の締切が近い場合は、感情の決着を待たず、締切と条件を先に確認したうえで仮の順番を決めておくと、後から変更する場合も慌てません。家庭だけで整理が難しい場合は、第三者の視点を入れる相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
G2 = (
 '<section class="r211-section" id="r211-anzen-ko"><h2>安全校の決め方：偏差値だけで決めず、「進学してもよいと思えるか」を先に確認する</h2>'
 '<p>いわゆる安全校は、合格の可能性だけで選ぶものではなく、実際に進学することになっても本人が納得できる学校かどうかを先に確認することが大切です。そのうえで、過去問との相性・出願日程の重なり・入学手続きの締切と費用の見通しを並べて、第一志望や実力相応校との組み合わせとして無理がないかを見てください。安全校という呼び方は目安にすぎず、合格を保証するものではありません。年度によって難易度や倍率は変わるため、最新の募集要項と模試の判定をあわせて確認してください。併願の組み立て方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
TARGETS = [
 ("public/study-guides/parents-mock-exam-hantei/index.html", [H1, H2], ANCHOR),
 ("public/study-guides/heiganko-kimekata/index.html", [G1, G2], ANCHOR),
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
