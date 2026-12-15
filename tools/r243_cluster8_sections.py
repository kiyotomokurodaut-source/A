#!/usr/bin/env python3
"""r243: クラスタ8 高校別 P2未着手 残り8件への専用節追加（冪等）。
湘南・岡崎・旭丘・金沢泉丘の「大学受験 塾」→ /university-exam/、「個別指導」→ /online-tutoring/。
各高校の進学実績・カリキュラム等の未検証の学校固有情報、当該高校生徒の指導実績、
新規の実績・統計・体験談は含まない。一般的な計画管理の進め方に留める。"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r243-section"

def univ_a(name):
    return (f'<section class="r243-section" id="r243-{{slug}}-juku"><h2>{name}で大学受験の塾を探している方へ：学校の学習を土台にし、塾では志望校対策の不足分だけを補う</h2>'
    f'<p>{name}の生徒が大学受験の塾を探すときは、学校の学習で進んでいる範囲を土台にし、志望校の出題形式に合わせた演習や、配点が高いのに得点が安定しない科目など、不足している分だけを塾で補う進め方が合います。学校と塾で同じ範囲を二重に進めると負担だけが増え、解き直しや弱点確認の時間が残りにくくなります。まず科目ごとに「学校中心で進める範囲」と「塾で確認する範囲」を分け、週の計画で役割をそろえてください。黒田塾はオンラインの個別指導で、代表が一人で担当し、学校の予定に合わせて計画を調整します。範囲の分け方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>')

def univ_b(name):
    return (f'<section class="r243-section" id="r243-{{slug}}-juku"><h2>{name}で大学受験の塾を探している方へ：得意科目は学校中心にし、塾は「落とせない科目」の補強に絞る</h2>'
    f'<p>{name}の生徒が大学受験の塾を探すときは、得意科目は学校の学習と自分の演習で伸ばし、塾は志望校の配点が高く落とせない科目の補強に絞る進め方が合います。補強する科目を広げすぎると、どの科目も中途半端になり、演習で止まる理由を確かめる時間が取れなくなります。模試や演習の結果から「配点」と「得点の安定度」の2つで補強科目を決め、止まる理由を科目ごとに分けて直す範囲を1つずつに絞ってください。黒田塾はオンラインの個別指導で、代表が一人で担当し、週の計画で学校と塾の役割を一緒に分けます。補強科目の絞り方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>')

def online_c(name):
    return (f'<section class="r243-section" id="r243-{{slug}}-kobetsu"><h2>{name}の生徒の個別指導：定期テスト前後で計画を切り替え、受験演習の遅れを週単位で戻す</h2>'
    f'<p>{name}の生徒が個別指導を使う場面は、定期テストの時期に受験演習が止まりやすいときに、テスト前後で計画を切り替える使い方が合います。個別指導では、テスト前は学校の範囲を優先し、テスト後は遅れた受験演習を翌週以降の計画へ戻す範囲を決めるため、遅れが積み上がりにくくなります。黒田塾のオンライン個別指導は代表が一人で担当し、英語・数学・国語・社会・小論文を扱います。計画の切り替え方から相談したい場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>')

def online_d(name):
    return (f'<section class="r243-section" id="r243-{{slug}}-kobetsu"><h2>{name}の生徒の個別指導：演習で止まる理由を答案から分け、直す範囲を1つずつに絞る</h2>'
    f'<p>{name}の生徒が個別指導を使う場面は、自分で演習を進められる一方で、止まる理由がはっきりしない科目があるときに、答案から理由を分ける使い方が合います。個別指導では、知識の不足なのか、時間配分なのか、答案の書き方なのかを分けて確認し、次に直す範囲を1つに絞るため、総復習を繰り返すより得点が安定しやすくなります。黒田塾のオンライン個別指導は代表が一人で担当し、英語・数学・国語・社会・小論文を扱います。止まる理由の分け方から相談したい場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>')

SCHOOLS = [
    ("湘南高校", "shonan", univ_a, online_d),
    ("岡崎高校", "okazaki", univ_b, online_c),
    ("旭丘高校", "asahigaoka", univ_b, online_d),
    ("金沢泉丘高校", "kanazawa-izumigaoka", univ_a, online_c),
]
UNIV = [fn(name).replace("{slug}", slug) for name, slug, fn, _ in SCHOOLS]
ONLINE = [fn(name).replace("{slug}", slug) for name, slug, _, fn in SCHOOLS]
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
