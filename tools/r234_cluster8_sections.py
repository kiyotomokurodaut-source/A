#!/usr/bin/env python3
"""r234: クラスタ8 高校別 P2未着手4件への専用節追加（冪等）。
筑波大学附属・東京学芸大学附属の「大学受験 塾」→ /university-exam/、「個別指導」→ /online-tutoring/。
各高校の進学実績・カリキュラム等の未検証の学校固有情報、当該高校生徒の指導実績、
新規の実績・統計・体験談は含まない。一般的な計画管理の進め方に留める。"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r234-section"
UNIV = [
 '<section class="r234-section" id="r234-tsukuba-fuzoku-juku"><h2>筑波大学附属高校で大学受験の塾を探している方へ：学校の学習と受験対策を分けず、志望校の配点で優先順位を決める</h2>'
 '<p>筑波大学附属高校の生徒が大学受験の塾を探すときは、学校の授業・課題と受験対策を別々に進めるのではなく、志望校の配点と現在の得点状況を見て、塾で扱う科目と範囲の優先順位を先に決める進め方が合います。得意科目は学校の学習と自分の演習で回し、配点が高いのに安定しない科目や、記述答案など一人では確かめにくい部分を塾で補うと、負担を増やさずに対策を進められます。黒田塾はオンラインの個別指導で、代表が一人で担当し、週の計画で学校と塾の役割を一緒に分けます。優先順位の決め方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
 '<section class="r234-section" id="r234-gakugei-fuzoku-juku"><h2>東京学芸大学附属高校で大学受験の塾を探している方へ：学校の課題を軸にし、塾では苦手科目の立て直しと志望校演習に絞る</h2>'
 '<p>東京学芸大学附属高校の生徒が大学受験の塾を探すときは、学校の課題を土台にして、塾では苦手科目の立て直しと志望校の形式に合わせた演習など、不足している部分だけを補う進め方が合います。学校と塾で同じ範囲を二重に受けると、解き直しや確認に使う時間が残りにくくなります。志望校の配点と科目ごとの進み具合を見て、塾で扱う範囲を先に絞ってください。黒田塾はオンラインの個別指導で、代表が一人で担当し、学校の予定に合わせて計画を調整します。補う範囲の決め方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
]
ONLINE = [
 '<section class="r234-section" id="r234-tsukuba-fuzoku-kobetsu"><h2>筑波大学附属高校の生徒の個別指導：演習で止まる理由を科目ごとに分け、直す範囲を1つずつに絞る</h2>'
 '<p>筑波大学附属高校の生徒が個別指導を使う場面は、理解は進んでいるのに演習や模試で得点が安定しないときに、答案から止まる理由を切り分ける使い方が合います。個別指導では、知識の不足なのか、解く順番や時間配分なのか、答案の書き方なのかを分け、直す範囲を1つずつ決めて次の演習で確かめるため、対策が漠然とした総復習になりにくくなります。黒田塾のオンライン個別指導は代表が一人で担当し、英語・数学・国語・社会・小論文を扱います。止まる理由の切り分けから相談したい場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
 '<section class="r234-section" id="r234-gakugei-fuzoku-kobetsu"><h2>東京学芸大学附属高校の生徒の個別指導：定期テスト前後で計画を切り替え、受験演習の遅れを週単位で戻す</h2>'
 '<p>東京学芸大学附属高校の生徒が個別指導を使う場面は、定期テストの時期に受験勉強が止まり、そのまま遅れが残りやすいときに、テスト前後の配分を先に決める使い方が合います。個別指導では、テスト期間は学校範囲に寄せ、終わった翌週に戻す受験演習の範囲と量をあらかじめ決めるため、遅れを週単位で戻せます。黒田塾のオンライン個別指導は代表が一人で担当し、学校の予定に合わせて週の計画を調整します。配分の決め方から相談したい場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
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
