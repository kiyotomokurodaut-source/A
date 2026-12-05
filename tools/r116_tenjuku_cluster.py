"""r116: 転塾・辞めるクラスタ8ページの相互リンク完成。冪等。
各ページに H2直下結論文（Answer Island）の結論節を新設し、他7ページへの本文リンクを補う。
料金・実績・未検証数値の新規主張なし。退塾手続きの断定は書かず、各塾の規約確認を前提化。
"""
import pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "public"
TAIL = '進め方に迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'

PAGES = {
    "specialty/tenjuku": ("転塾", "/specialty/tenjuku/"),
    "study-guides/juku-yametai": ("塾をやめたいとき", "/study-guides/juku-yametai/"),
    "study-guides/juku-yameru-timing": ("塾をやめる時期", "/study-guides/juku-yameru-timing/"),
    "study-guides/juku-yametai-tsutaekata": ("やめたい気持ちの伝え方", "/study-guides/juku-yametai-tsutaekata/"),
    "study-guides/juku-heiyou-norikae": ("塾の併用と乗り換え", "/study-guides/juku-heiyou-norikae/"),
    "study-guides/juku-awanai-sign": ("塾が合わないサイン", "/study-guides/juku-awanai-sign/"),
    "study-guides/juku-awanai-ko": ("塾が合わない子への対応", "/study-guides/juku-awanai-ko/"),
    "study-guides/choosing-a-juku": ("塾の選び方", "/study-guides/choosing-a-juku/"),
}

LEADS = {
    "specialty/tenjuku": "転塾は、やめる理由・やめる時期・伝え方・次の塾の選び方を分けて決めると失敗が減ります。",
    "study-guides/juku-yametai": "塾をやめたい気持ちは、合わないサインの確認、やめる時期、伝え方、次の選択肢を分けて整理すると判断できます。",
    "study-guides/juku-yameru-timing": "やめる時期は、理由の切り分けと次の受け皿を決めてから逆算すると、空白期間を作らずに済みます。",
    "study-guides/juku-yametai-tsutaekata": "伝え方は、理由と時期が決まってから用意すると短く済みます。先に合わない点と次の計画を整理してください。",
    "study-guides/juku-heiyou-norikae": "併用と乗り換えは、今の塾が合わない理由を特定してから決めると、二重負担や空白を避けられます。",
    "study-guides/juku-awanai-sign": "塾が合わないサインが見えたら、やめる判断の前に、時期・伝え方・次の塾の選び方まで一続きで確認してください。",
    "study-guides/juku-awanai-ko": "子どもに塾が合わない場合は、保護者側で理由を整理し、やめる時期と次の選択肢を先に用意すると話し合いが進みます。",
    "study-guides/choosing-a-juku": "塾選びは、転塾を考えている場合も同じで、合わない理由を基準に変えて比べると選び直しが具体的になります。",
}

for rel, lead in LEADS.items():
    f = P / rel / "index.html"
    if not f.exists():
        print("missing", rel); continue
    s = f.read_text()
    if "r116-section" in s:
        print("skip (already)", rel); continue
    others = [(label, url) for key, (label, url) in PAGES.items() if key != rel]
    links = "、".join(f'<a href="{url}">{label}</a>' for label, url in others)
    sec = (f'<section class="r116-section"><h2>転塾と塾をやめる判断は、理由・時期・次の選択肢を分けて決める</h2>'
           f'<p>{lead} 退塾の手続きや期限は塾ごとに異なるため、契約書と規約での確認が前提です。</p>'
           f'<p>関連する論点は {links} にそれぞれ整理しています。 {TAIL}')
    anchor = '<section id="faq">'
    i = s.find(anchor)
    if i < 0:
        print("no anchor", rel); continue
    f.write_text(s[:i] + sec + s[i:])
    print("added r116 section", rel)
