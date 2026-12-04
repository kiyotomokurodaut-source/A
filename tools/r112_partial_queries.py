"""r112: r110キーワード収集の残候補（部分対応クエリ）への受け節追加。冪等。
対象クエリ: 通信制高校 塾 併用 / 指定校推薦 塾 / 推薦 塾 いつから /
総合型選抜 塾 対策 / 浪人 塾 いつから / 大学受験 塾なし 独学
各節は H2直下結論文の Answer Island 形式。料金・実績・未検証数値の新規主張なし。
必要評定・足切り等の断定は書かず、募集要項・校内基準の確認を促す形に統一。
"""
import pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "public"
TAIL = '進め方に不安がある場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
def sec(title, lead, body):
    return (f'<section class="r112-section"><h2>{title}</h2>'
            f'<p>{lead}</p><p>{body} {TAIL}')
SECTIONS = {
    "specialty/futoukou-tsushin": sec(
        "通信制高校と塾の併用は、役割を分ければ両立できます",
        "通信制高校に通いながら塾を併用する場合は、学校側のレポート・スクーリングと、塾側の受験学習の役割を先に分けることが結論です。役割が重なるとどちらも中途半端になりやすいためです。",
        '通信制の課程そのものの進め方は「<a href="/specialty/tsushin-kou/">通信制高校からの大学受験</a>」、高卒認定から進む場合は「<a href="/study-guides/kounin-daigaku-juken/">高認からの大学受験</a>」で確認してください。併用の可否や単位の扱いは学校ごとに異なるため、在籍校の決まりを先に確認することが前提です。'),
    "specialty/suisen": sec(
        "指定校推薦で塾を使うなら、校内選考の前から準備を始める",
        "指定校推薦を狙う場合、塾の使いどころは校内選考より前の評定の積み上げと、選考後の書類・面接の仕上げの2か所です。推薦の準備を始める時期は、評定が固まる定期テストの前が目安になります。",
        '校内選考の仕組みは「<a href="/study-guides/kounai-senko/">校内選考の進め方</a>」、評定の見方は「<a href="/study-guides/hyotei-heikin/">評定平均の考え方</a>」、書類の仕上げは「<a href="/study-guides/shibou-riyusho/">志望理由書の書き方</a>」で確認してください。指定校の枠や基準は学校・年度で異なるため、進路指導の案内で確認することが前提です。'),
    "specialty/sogogata": sec(
        "総合型選抜の塾は、書類と面接の対策が必要になった段階で選ぶ",
        "総合型選抜で塾を使うかどうかは、出願書類と面接・小論文のうち、自分だけでは仕上げにくい部分があるかどうかで決めるのが結論です。一般選抜と併願する場合は、学力対策との両立の設計も合わせて必要になります。",
        '学校推薦型との違いは「<a href="/specialty/suisen/">学校推薦型選抜の専門対策</a>」、書類の中心は「<a href="/study-guides/shibou-riyusho/">志望理由書の書き方</a>」、添削の受け方は「<a href="/study-guides/shibou-riyusho-tensaku/">志望理由書の添削</a>」で確認してください。出願条件は大学・学部ごとに異なるため、募集要項での確認が前提です。'),
    "study-guides/gap-year-study-plan": sec(
        "浪人で塾に入る時期は、春の開始か、計画の見直しが必要になった時",
        "浪人生活で塾を使い始める時期は、4月の本格始動に合わせるか、独学の計画が回らなくなったと感じた時点のどちらかです。時期そのものより、残り期間から逆算した計画に乗り換えられるかが重要になります。",
        '浪人かどうかの判断は「<a href="/study-guides/parents-ronin-handan/">浪人するかどうかの判断</a>」、1日の勉強時間の組み方は「<a href="/study-guides/ronin-benkyo-jikan/">浪人生の勉強時間</a>」、浪人生向けの専門対策は「<a href="/specialty/ronin/">浪人生の専門対策</a>」で確認してください。'),
    "study-guides/dokugaku-susumekata": sec(
        "塾なしの独学が合うかどうかは、計画と添削の2点で判断する",
        "大学受験を塾なしの独学で進められるかは、週間計画を自分で回し続けられるかと、記述・小論文など第三者の添削が必要な部分をどう補うかの2点で判断できます。どちらか一方が崩れたら、その部分だけ外部の助けを使う形が現実的です。",
        '計画の立て方は「<a href="/study-guides/weekly-study-plan/">週間計画の立て方</a>」、塾を使う場合との違いは「<a href="/study-guides/kobetsu-vs-shudan/">個別指導と集団塾の違い</a>」、共通テストに限る場合は「<a href="/study-guides/kyotsu-juku-hitsuyo/">共通テスト対策に塾は必要か</a>」で確認してください。'),
}
for rel, html in SECTIONS.items():
    f = P / rel / "index.html"
    if not f.exists():
        print("missing", rel); continue
    s = f.read_text()
    if "r112-section" in s:
        print("skip (already)", rel); continue
    i = s.find('<section id="faq"')
    if i < 0:
        i = s.find('<section class="faq"')
    if i < 0:
        print("no anchor", rel); continue
    f.write_text(s[:i] + html + s[i:])
    print("added r112 section", rel)
