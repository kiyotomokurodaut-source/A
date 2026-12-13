#!/usr/bin/env python3
"""r231: クラスタ8 高校別 P2未着手4件への専用節追加（冪等）。
麻布・武蔵の「大学受験 塾」→ /university-exam/、「個別指導」→ /online-tutoring/。
各高校の進学実績・カリキュラム等の未検証の学校固有情報、当該高校生徒の指導実績、
新規の実績・統計・体験談は含まない。一般的な計画管理の進め方に留める。"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r231-section"
UNIV = [
 '<section class="r231-section" id="r231-azabu-juku"><h2>麻布高校で大学受験の塾を探している方へ：やりたい範囲が広いほど、志望校の配点で順番を決める</h2>'
 '<p>麻布高校の生徒が大学受験の塾を探すときは、興味のある範囲ややりたい勉強が広がりやすい分、志望校の配点と現在の得点状況から「今学期にやる順番」を先に決めることが大切です。順番が決まらないまま教材や講座を増やすと、どれも中途半端になりやすくなります。塾では、配点の高い科目と伸びしろの大きい科目から優先順位を付け、学校の勉強と重なる部分は学校中心に回す形にすると、負担を抑えて受験対策を進められます。黒田塾はオンラインの個別指導で、代表が一人で担当し、週の計画で順番を一緒に組み直します。順番の付け方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
 '<section class="r231-section" id="r231-musashi-juku"><h2>武蔵高校で大学受験の塾を探している方へ：得意を伸ばす勉強と、苦手を放置しない仕組みを分けて考える</h2>'
 '<p>武蔵高校の生徒が大学受験の塾を探すときは、得意科目を深める勉強は自分で進めやすい一方で、苦手科目は後回しになりやすい点に注意が必要です。塾を選ぶときは、得意科目まで一律に受け直させる形ではなく、苦手科目の進み具合を毎週確認し、止まったら範囲を絞って立て直す仕組みがあるかを見てください。志望校の配点で見て影響の大きい苦手科目から扱うと、全体の得点が安定しやすくなります。黒田塾はオンラインの個別指導で、代表が一人で担当し、科目ごとの進み具合を見ながら計画を調整します。苦手の立て直し方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
]
ONLINE = [
 '<section class="r231-section" id="r231-azabu-kobetsu"><h2>麻布高校の生徒の個別指導：自分で進める学習の「詰まり」だけを持ち込む使い方</h2>'
 '<p>麻布高校の生徒が個別指導を使う場面は、自分で進めている学習の中で、解き方が固まらない問題や、計画どおりに回らない科目が出てきたときに、その詰まりだけを持ち込む使い方が合います。個別指導では、詰まった理由を答案と進み具合から分け、次に解く範囲と解き直しの期限までをその場で決めるため、自習の流れを止めずに立て直せます。黒田塾のオンライン個別指導は代表が一人で担当します。詰まりの分け方から相談したい場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
 '<section class="r231-section" id="r231-musashi-kobetsu"><h2>武蔵高校の生徒の個別指導：深く学ぶ時間と受験演習の時間を、週の計画で両立させる</h2>'
 '<p>武蔵高校の生徒が個別指導を使う場面は、興味のある分野を深く学ぶ時間と、志望校の形式に合わせた受験演習の時間の配分で迷うときに絞ると、計画が立てやすくなります。個別指導では、深める学習はそのまま活かしつつ、受験で必要になる演習量と解き直しの時間を週の計画へ先に入れる形にすると、直前期に演習不足へ偏ることを防げます。黒田塾のオンライン個別指導は代表が一人で担当し、学校の予定に合わせて配分を調整します。時間の配分から相談したい場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>',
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
