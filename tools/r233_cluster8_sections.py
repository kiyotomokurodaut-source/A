#!/usr/bin/env python3
"""r233: クラスタ8 高校別 P2未着手4件への専用節追加（冪等）。
雙葉・筑波大学附属駒場の「大学受験 塾」→ /university-exam/、「個別指導」→ /online-tutoring/。
各高校の進学実績・カリキュラム等の未検証の学校固有情報、当該高校生徒の指導実績、
新規の実績・統計・体験談は含まない。一般的な計画管理の進め方に留める。"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r233-section"
UNIV = [
 '<section class="r233-section" id="r233-futaba-juku"><h2>雙葉高校で大学受験の塾を探している方へ：学校の学習を土台にし、塾では志望校対策の不足分だけを補う</h2>'
 '<p>雙葉高校の生徒が大学受験の塾を探すときは、学校の授業と課題を土台にして、塾では志望校の形式に合わせた演習と、苦手科目の立て直しなど不足している部分だけを補う進め方が合います。学校と塾で同じ範囲を二重に受けると、解き直しや暗記の確認に使う時間が残りにくくなります。志望校の配点と現在の得点状況を見て、塾で扱う科目を先に絞ってください。黒田塾はオンラインの個別指導で、代表が一人で担当し、週の計画で学校と塾の役割を一緒に分けます。役割の分け方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
 '<section class="r233-section" id="r233-tsukukoma-juku"><h2>筑波大学附属駒場高校で大学受験の塾を探している方へ：進んだ学習を活かし、塾は『得点に直結する弱点』の補強に絞る</h2>'
 '<p>筑波大学附属駒場高校の生徒が大学受験の塾を探すときは、学校で進んでいる学習をそのまま塾で受け直すのではなく、模試や演習の答案で繰り返し止まる弱点を特定し、その補強に塾の時間を絞る進め方が合います。得意科目は学校と自分の演習で回し、配点が高いのに安定しない科目や、記述答案の書き方など一人では確かめにくい部分を塾で扱うと、負担を増やさずに対策を進められます。黒田塾はオンラインの個別指導で、代表が一人で担当し、科目ごとの進み具合を見ながら計画を調整します。補強する範囲の決め方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
]
ONLINE = [
 '<section class="r233-section" id="r233-futaba-kobetsu"><h2>雙葉高校の生徒の個別指導：定期テストと受験勉強の配分を、週の計画で先に決める</h2>'
 '<p>雙葉高校の生徒が個別指導を使う場面は、定期テストの時期に受験勉強が止まり、そのまま遅れが残りやすいときに、テスト前後の配分を先に決める使い方が合います。個別指導では、テスト期間は学校範囲に寄せ、終わった翌週に戻す受験演習の範囲と量をあらかじめ決めるため、遅れを週単位で戻せます。黒田塾のオンライン個別指導は代表が一人で担当し、学校の予定に合わせて週の計画を調整します。配分の決め方から相談したい場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
 '<section class="r233-section" id="r233-tsukukoma-kobetsu"><h2>筑波大学附属駒場高校の生徒の個別指導：演習で止まる箇所を答案から特定し、直す手順を1つずつ固定する</h2>'
 '<p>筑波大学附属駒場高校の生徒が個別指導を使う場面は、内容の理解は進んでいるのに演習や模試で得点が安定しないときに、答案から止まる箇所を特定する使い方が合います。個別指導では、知識の不足なのか、解く順番や時間配分なのか、答案の書き方なのかを分け、直す手順を1つずつ決めて次の演習で確かめるため、対策が漠然とした総復習になりにくくなります。黒田塾のオンライン個別指導は代表が一人で担当し、英語・数学・国語・社会・小論文を扱います。止まる理由の切り分けから相談したい場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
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
