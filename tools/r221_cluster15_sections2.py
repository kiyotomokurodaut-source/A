#!/usr/bin/env python3
"""r221: クラスタ15 P2未着手 4件への専用節追加（冪等）。
- 受験 プレッシャー 親 → /study-guides/parents-koekake/
- 受験 落ちる 怖い → /study-guides/taicho-suimin-mental/
- 周りと比べて 焦る 受験 → /study-guides/yaruki-tatenaoshi/
- 偏差値 下がった ショック → /study-guides/moshi-kekka-warui/
医療・診断的な記述、新規の実績・統計・体験談は含まない。
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r221-section"
S1 = (
 '<section class="r221-section" id="r221-oyako-pressure"><h2>受験のプレッシャーを子どもにかけたくない保護者へ：期待の言葉より「決まっていること」を伝える</h2>'
 '<p>子どもにプレッシャーをかけたくないと思いながら、つい結果への期待が言葉に出てしまうと感じる保護者は少なくありません。意識してほしいのは、励ましの回数を増やすことではなく、家庭で口にする話題を「結果」から「決まっていること」へ寄せることです。具体的には、次に確認する日程、今週取り組む範囲、模試の結果が出たら一緒に見る手順など、すでに決まっている事実だけを短く共有します。逆に、合格ラインまでの距離や周囲の進み具合を毎日の話題にすると、本人がコントロールできない部分ばかりが大きくなります。心配が強いときほど、保護者自身が情報を整理する場を別に持つことが、結果として子どもへの声かけを穏やかにします。声かけの工夫だけで状況が変わらない場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S2 = (
 '<section class="r221-section" id="r221-ochiru-kowai"><h2>「受験で落ちるのが怖い」と感じるとき：怖さを消そうとせず、不合格だった場合の動きを先に決めておく</h2>'
 '<p>受験で落ちるのが怖いという気持ちは、真剣に取り組んでいる人ほど強くなりやすいものです。対処は「怖くない」と言い聞かせることではなく、怖さの中身を分けることです。多くの場合、怖いのは結果そのものより「落ちたらどうなるか分からない」という不透明さです。そのため、併願校の組み方や、結果が出た後に取る行動の順番を、体調のよい時期に一度だけ紙に書いて決めておくと、直前期に同じ不安を繰り返し考える回数が減ります。睡眠や食欲の乱れが長く続く場合は、受験対策より先に医療機関や学校の相談窓口へ相談することを優先してください。このページは医療的な判断を行うものではありません。不安で計画が止まっている場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S3 = (
 '<section class="r221-section" id="r221-mawari-aseru"><h2>周りと比べて焦るとき：比べる相手ではなく「自分の前回」と比べる記録に切り替える</h2>'
 '<p>友人の進み具合や模試の結果を聞いて焦るのは自然なことですが、周りとの比較は、自分が次に何をすべきかを教えてくれません。切り替える方法は、比べる対象を人から記録へ変えることです。週に1回、前回の自分と比べて「解けるようになった問題」「減ったミスの種類」「終えた範囲」の3点だけを書き出します。周りの情報は、出願や日程など事実の確認に必要な範囲だけ受け取り、勉強法の良し悪しは自分の記録で判断します。焦りが強い時期ほど新しい教材や方法に手を出したくなりますが、変えるのは比較の対象だけで、計画そのものは維持する方が結果的に安定します。焦りで計画が乱れている場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S4 = (
 '<section class="r221-section" id="r221-hensachi-shock"><h2>偏差値が下がってショックなとき：数字の落差より「どの科目の、どの単元で落としたか」を先に見る</h2>'
 '<p>模試の偏差値が下がると、まず数字の落差に目が行きますが、その日のうちに志望校や計画全体を結論づける必要はありません。偏差値は受験者全体の中での相対的な位置であり、母集団や出題分野によっても動きます。先に確認するのは、落としたのが特定の科目・単元に集中しているか、それとも全体に広がっているかです。集中している場合はその単元の解き直しが次の対策になり、広がっている場合は演習量や時間配分など進め方全体の見直しが先になります。どちらの場合も、次の模試までに直す項目は1〜2個に絞り、それ以外は維持してください。数字の受け止め方と直し方の切り分けが難しい場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
TARGETS = [
 ("public/study-guides/parents-koekake/index.html", [S1], '<section id="faq">'),
 ("public/study-guides/taicho-suimin-mental/index.html", [S2], '<section id="faq">'),
 ("public/study-guides/yaruki-tatenaoshi/index.html", [S3], '<section id="faq">'),
 ("public/study-guides/moshi-kekka-warui/index.html", [S4], '<section id="faq">'),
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
