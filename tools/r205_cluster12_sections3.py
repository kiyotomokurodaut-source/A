#!/usr/bin/env python3
"""r205: クラスタ12 P2未着手5件への専用節追加（冪等）。
- koko-juken: 中3の冬休み（高校受験直前）
- junior-high-exam: 小6の冬・中学受験直前期（FAQ節の直前へ挿入）
- online-tutoring: オンラインの夏期講習・冬期講習の考え方（2節。別建て講習商品があるかのような記述はしない）
- university-exam: ゴールデンウィークの受験勉強
実績・統計・体験談は含まない。
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r205-section"
ANCHOR = '<section id="faq">'
ANCHOR_JH = '<section id="r80-jhe-faq">'

CHU3 = (
 '<section class="r205-section" id="r205-chu3-winter"><h2>中3の冬休み：高校受験直前は、新しい問題より「落とした問題の理由」を潰す</h2>'
 '<p>中3の冬休みは、高校受験までの残り期間が短い時期です。新しい問題集に手を広げるより、過去問と模試で落とした問題を理由別（知識不足／解き方の選択ミス／時間配分／ケアレスミス）に分け、同じ理由の間違いを繰り返さない形に直すことが優先です。1日の組み立ては本番の試験時間帯に寄せ、睡眠を削って量を増やす進め方は避けてください。志望校の過去問は、解くこと自体より、解いた後の解き直しと理由の記録までを1セットにすると直前期の伸びにつながります。冬休みの進め方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
SHO6 = (
 '<section class="r205-section" id="r205-sho6-winter"><h2>小6の冬・中学受験直前期：新しい単元より、取れる問題を取り切る確認を</h2>'
 '<p>小6の冬は、中学受験の直前期にあたります。この時期は新しい単元や難しい問題に挑戦するより、これまでに解いた問題の中で「解き方は分かるのに落とした問題」を拾い直し、本番で取り切れる形に整えることが大切です。過去問は時間を計って解き、間違えた理由を知識・読み取り・計算・時間配分に分けて記録してください。生活面では睡眠と食事のリズムを本番の時間帯に合わせ、体調を崩さないことを最優先にします。直前期の進め方や不安の整理で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
SUMMER = (
 '<section class="r205-section" id="r205-online-summer"><h2>オンラインの夏期講習を探す前に：夏休みの学習は「講習の有無」より計画の置き方で決まる</h2>'
 '<p>大学受験の夏期講習をオンラインで探す場合、講習という形そのものより、夏休みの数週間で何をどこまで進めるかの計画が先に必要です。講習を受けても、受けた範囲の解き直しと定着の時間が確保できなければ、夏の終わりに残るものは少なくなります。オンラインで進める場合は、移動時間がないぶん、授業や課題の後の解き直し時間を先にカレンダーへ入れておくことが大切です。黒田塾では季節講習だけの別建てメニューは設けておらず、通常の指導の中で夏休みの計画を組み立てます。夏の進め方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
WINTERL = (
 '<section class="r205-section" id="r205-online-winter"><h2>オンラインの冬期講習を探す前に：直前期は「増やす」より「取り切る」計画を</h2>'
 '<p>大学受験の冬期講習をオンラインで探す場合、直前期であることを踏まえると、新しい範囲や教材を増やす講習より、過去問と模試で落とした問題を取り切るための時間の確保が優先です。オンラインで進める場合は、本番の試験時間帯に生活リズムを寄せ、解き直しと理由の記録までを1セットにする計画が立てやすくなります。黒田塾では季節講習だけの別建てメニューは設けておらず、通常の指導の中で冬休み・直前期の計画を組み立てます。冬の進め方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
GW = (
 '<section class="r205-section" id="r205-gw"><h2>ゴールデンウィークの受験勉強：連休を「基礎の穴埋め」と「計画の見直し」に使う</h2>'
 '<p>ゴールデンウィークは、学校の授業が止まる数少ないまとまった期間です。受験生にとっては、新しい範囲を一気に進める時期というより、1学期前半で積み残した基礎の穴を埋め、夏までの計画を見直す時期として使うのが向いています。具体的には、英語は文法と単語の抜け、数学は計算と基本問題の再現を確認し、連休の終わりに「何が解けるようになったか」を記録して残してください。部活や学校行事と重なる場合は、毎日長時間を目指すより、短時間でも毎日触れる形のほうが続きます。連休の計画の立て方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
TARGETS = [
 ("public/koko-juken/index.html", [CHU3], ANCHOR),
 ("public/junior-high-exam/index.html", [SHO6], ANCHOR_JH),
 ("public/online-tutoring/index.html", [SUMMER, WINTERL], ANCHOR),
 ("public/university-exam/index.html", [GW], ANCHOR),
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
