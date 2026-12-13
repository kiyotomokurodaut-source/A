#!/usr/bin/env python3
"""r230: クラスタ8 高校別 P2未着手4件への専用節追加（冪等）。
日比谷・開成の「大学受験 塾」→ /university-exam/、「個別指導」→ /online-tutoring/。
各高校の進学実績・カリキュラム等の未検証の学校固有情報、当該高校生徒の指導実績、
新規の実績・統計・体験談は含まない。一般的な両立・計画管理の進め方に留める。"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r230-section"
UNIV = [
 '<section class="r230-section" id="r230-hibiya-juku"><h2>日比谷高校で大学受験の塾を探している方へ：学校の授業と受験対策を分けず、週の計画で1つにまとめる</h2>'
 '<p>日比谷高校の生徒が大学受験の塾を探すときは、新しい教材を増やす前に、学校の授業・定期テスト対策と受験対策が重なっていないかを週の計画で見える形にすることが先です。学校の進度に沿って進む科目は学校中心にし、遅れが出ている科目や志望校の形式に合わせた演習が必要な科目だけを塾で補うと、負担を増やさずに受験対策へ時間を回せます。黒田塾はオンラインの個別指導で、代表が一人で担当し、科目ごとの進み具合を見ながら計画を組み直します。どの科目を塾で扱うか迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
 '<section class="r230-section" id="r230-kaisei-juku"><h2>開成高校で大学受験の塾を探している方へ：得意科目は学校中心にし、塾は『落とせない科目』の補強に絞る</h2>'
 '<p>開成高校の生徒が大学受験の塾を探すときは、全科目を塾で受け直すのではなく、志望校の配点と自分の得点の安定度を見て、落とせないのに安定しない科目に絞って補強する進め方が合います。得意科目は学校の授業と演習で回し、塾では苦手科目の土台の立て直しと、志望校形式の演習・添削に時間を使うと、学校の課題との両立がしやすくなります。黒田塾はオンラインの個別指導で、代表が一人で担当し、学校の予定に合わせて週の計画を調整します。補強する科目の絞り方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
]
ONLINE = [
 '<section class="r230-section" id="r230-hibiya-kobetsu"><h2>日比谷高校の生徒の個別指導：学校の課題と受験勉強の優先順位を、週ごとに一緒に決める</h2>'
 '<p>日比谷高校の生徒が個別指導を使う場面は、学校の課題・定期テストと受験勉強の優先順位が週ごとに変わり、自分だけでは決め切れないときに絞ると効果が出ます。個別指導では、その週にやる科目と範囲を先に決め、終わらなかった分は翌週の計画へ回す形にすると、抱え込み過ぎを防げます。黒田塾のオンライン個別指導は代表が一人で担当し、文京区での対面も相談できます。学校の予定を持ち込んで計画から相談したい場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
 '<section class="r230-section" id="r230-kaisei-kobetsu"><h2>開成高校の生徒の個別指導：演習で止まる理由を科目ごとに分け、直す範囲を1つずつに絞る</h2>'
 '<p>開成高校の生徒が個別指導を使う場面は、演習量は足りているのに特定の科目・分野で止まってしまうときに、その理由を一緒に分ける使い方が合います。知識が抜けているのか、解き方の手順が固まっていないのか、時間配分で届いていないのかで、直し方は変わります。個別指導では理由ごとに直す範囲を1つずつに絞り、次の演習で直ったかを確認します。黒田塾のオンライン個別指導は代表が一人で担当します。止まる理由の分け方から相談したい場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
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
