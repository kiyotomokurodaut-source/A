#!/usr/bin/env python3
"""r232: クラスタ8 高校別 P2未着手4件への専用節追加（冪等）。
桜蔭・女子学院の「大学受験 塾」→ /university-exam/、「個別指導」→ /online-tutoring/。
各高校の進学実績・カリキュラム等の未検証の学校固有情報、当該高校生徒の指導実績、
新規の実績・統計・体験談は含まない。一般的な計画管理の進め方に留める。"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r232-section"
UNIV = [
 '<section class="r232-section" id="r232-ouin-juku"><h2>桜蔭高校で大学受験の塾を探している方へ：学校の課題を軸にし、塾では志望校形式の演習と弱点補強に絞る</h2>'
 '<p>桜蔭高校の生徒が大学受験の塾を探すときは、学校の課題と塾の課題を別々に増やすのではなく、学校の授業で進む範囲を軸にして、塾では志望校の形式に合わせた演習と、答案で繰り返し止まる弱点の補強に絞る進め方が合います。全科目を塾で受け直すと時間が分散し、解き直しの時間が残りにくくなります。志望校の配点と現在の得点状況を見て、塾で扱う科目と範囲を先に決めてください。黒田塾はオンラインの個別指導で、代表が一人で担当し、週の計画で学校と塾の役割を一緒に分けます。役割の分け方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
 '<section class="r232-section" id="r232-jogakuin-juku"><h2>女子学院高校で大学受験の塾を探している方へ：自分で進める学習を活かし、計画と添削の不足だけを塾で補う</h2>'
 '<p>女子学院高校の生徒が大学受験の塾を探すときは、自分で進められている学習まで塾の型に置き換えるのではなく、計画の見直しと記述答案の添削など、一人では確かめにくい部分だけを塾で補う選び方が合います。塾を選ぶときは、毎週の進み具合を見て計画を組み直せるか、答案への指摘が次の演習に使える形で残るかを確認してください。志望校の配点で影響の大きい科目から補うと、負担を抑えて対策を進められます。黒田塾はオンラインの個別指導で、代表が一人で担当します。補う範囲の決め方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
]
ONLINE = [
 '<section class="r232-section" id="r232-ouin-kobetsu"><h2>桜蔭高校の生徒の個別指導：定期テスト前後で計画を切り替え、受験演習の遅れを週単位で戻す</h2>'
 '<p>桜蔭高校の生徒が個別指導を使う場面は、定期テストの前後で学校対策に時間が寄り、受験演習が止まりやすいときに、計画の切り替えを一緒に決める使い方が合います。個別指導では、テスト期間は学校範囲に寄せ、終わった翌週に受験演習へ戻す範囲と量を先に決めるため、遅れが積み上がる前に戻せます。黒田塾のオンライン個別指導は代表が一人で担当し、学校の予定に合わせて週の計画を調整します。切り替え方から相談したい場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
 '<section class="r232-section" id="r232-jogakuin-kobetsu"><h2>女子学院高校の生徒の個別指導：記述答案の添削を軸に、考えを答案に移す手順を固める</h2>'
 '<p>女子学院高校の生徒が個別指導を使う場面は、内容は理解しているのに記述答案で点が伸びにくいときに、答案の添削を軸にする使い方が合います。個別指導では、根拠の置き方・答案の構成・書き直しの順番を答案ごとに分け、直した答案をもう一度書くところまでを1セットにするため、指摘が次の答案に残ります。黒田塾のオンライン個別指導は代表が一人で担当し、英語・数学・国語・社会・小論文の答案を扱います。答案の直し方から相談したい場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
]
TARGETS = [
 ("public/university-exam/index.html", UNIV, '<section id="faq">'),
 ("public/online-tutoring/index.html", ONLINE, '<section id="faq">'),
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
