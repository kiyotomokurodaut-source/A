"""r108: 早慶・MARCHクラスタ相互リンク完成。冪等。
目標KW #25 早稲田 塾 対策 / #26 慶應 塾 対策 / #27 MARCH 対策 塾
9ページ相互リンクを全接続にする。各節は H2直下結論文の Answer Island 形式。
料金・実績・未検証数値の新規主張なし。
"""
import pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "public"
L = {
    "WS": '<a href="/specialty/waseda/">早稲田大学の専門対策</a>',
    "KO": '<a href="/specialty/keio/">慶應義塾大学の専門対策</a>',
    "SK": '<a href="/specialty/sokei-juku/">早慶対策の塾選び</a>',
    "MA": '<a href="/specialty/march/">MARCHの専門対策</a>',
    "MJ": '<a href="/specialty/meiji/">明治大学の専門対策</a>',
    "RK": '<a href="/specialty/rikkyo/">立教大学の専門対策</a>',
    "AG": '<a href="/specialty/aoyama-gakuin/">青山学院大学の専門対策</a>',
    "CU": '<a href="/specialty/chuo/">中央大学の専門対策</a>',
    "HS": '<a href="/specialty/hosei/">法政大学の専門対策</a>',
}
TAIL = '進め方に不安がある場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
def sec(title, lead, links_sentence):
    return (f'<section class="r108-section"><h2>{title}</h2>'
            f'<p>{lead}</p><p>{links_sentence} {TAIL}')
SECTIONS = {
    "specialty/waseda": sec(
        "早稲田の対策は、慶應・MARCHの併願先と並べて決める",
        "早稲田を第一志望にする場合でも、慶應やMARCHの出題傾向と並べて計画を立てると、併願の優先順位と過去問の進め方を間違えません。",
        f'慶應は「{L["KO"]}」、早慶全体の選び方は「{L["SK"]}」、MARCH全体は「{L["MA"]}」、個別では「{L["MJ"]}」「{L["RK"]}」「{L["AG"]}」「{L["CU"]}」「{L["HS"]}」で確認してください。'),
    "specialty/keio": sec(
        "慶應の対策は、早稲田・MARCHの併願先と並べて決める",
        "慶應は学部ごとに小論文や英語の比重が異なるため、早稲田やMARCHの併願先と並べて、どの科目に時間を割くかを先に決めることが大切です。",
        f'早稲田は「{L["WS"]}」、早慶全体の選び方は「{L["SK"]}」、MARCH全体は「{L["MA"]}」、個別では「{L["MJ"]}」「{L["RK"]}」「{L["AG"]}」「{L["CU"]}」「{L["HS"]}」で確認してください。'),
    "specialty/sokei-juku": sec(
        "早慶対策は、MARCHの併願先まで含めて計画する",
        "早慶だけを見て計画を立てると、MARCHの併願日程や過去問の量で直前に崩れやすくなります。早慶とMARCHを一つの計画で管理すると、優先順位がぶれません。",
        f'早稲田は「{L["WS"]}」、慶應は「{L["KO"]}」、MARCH全体は「{L["MA"]}」、個別では「{L["MJ"]}」「{L["RK"]}」「{L["AG"]}」「{L["CU"]}」「{L["HS"]}」で確認してください。'),
    "specialty/march": sec(
        "MARCHの対策は、早慶の併願先とも並べて決める",
        "MARCHの対策は大学ごとの傾向差が大きいため、早慶を併願する場合も含めて、科目ごとの優先順位を早めに固めることが大切です。",
        f'早稲田は「{L["WS"]}」、慶應は「{L["KO"]}」、早慶全体は「{L["SK"]}」で確認してください。'),
    "specialty/meiji": sec(
        "明治の対策は、早慶の併願先と並べて決める",
        "明治を軸にしながら早慶も狙う場合は、英語と社会・国語の仕上げ時期が重なるため、早慶の傾向を早めに知っておくと過去問の順番を決めやすくなります。",
        f'早稲田は「{L["WS"]}」、慶應は「{L["KO"]}」、早慶全体は「{L["SK"]}」、MARCH全体は「{L["MA"]}」で確認してください。'),
    "specialty/rikkyo": sec(
        "立教の対策は、早慶の併願先と並べて決める",
        "立教は英語外部検定の扱いなど独自の要素があるため、早慶の併願先と並べて出願と学習の順番を決めると、直前の判断がぶれません。",
        f'早稲田は「{L["WS"]}」、慶應は「{L["KO"]}」、早慶全体は「{L["SK"]}」、MARCH全体は「{L["MA"]}」で確認してください。'),
    "specialty/aoyama-gakuin": sec(
        "青山学院の対策は、早慶の併願先と並べて決める",
        "青山学院は学部・方式で試験の形が異なるため、早慶の併願先と並べて方式ごとの対策を整理すると、学習の優先順位を決めやすくなります。",
        f'早稲田は「{L["WS"]}」、慶應は「{L["KO"]}」、早慶全体は「{L["SK"]}」、MARCH全体は「{L["MA"]}」で確認してください。'),
    "specialty/chuo": sec(
        "中央の対策は、早慶の併願先と並べて決める",
        "中央は学部で出題の個性が強いため、早慶の併願先と並べて科目ごとの完成時期を決めると、過去問演習の配分を間違えません。",
        f'早稲田は「{L["WS"]}」、慶應は「{L["KO"]}」、早慶全体は「{L["SK"]}」、MARCH全体は「{L["MA"]}」で確認してください。'),
    "specialty/hosei": sec(
        "法政の対策は、早慶の併願先と並べて決める",
        "法政は方式が多く併願しやすい反面、方式ごとに必要な対策が異なるため、早慶の併願先と並べて方式を絞ることが大切です。",
        f'早稲田は「{L["WS"]}」、慶應は「{L["KO"]}」、早慶全体は「{L["SK"]}」、MARCH全体は「{L["MA"]}」で確認してください。'),
}
for rel, html in SECTIONS.items():
    f = P / rel / "index.html"
    if not f.exists():
        print("missing", rel); continue
    s = f.read_text()
    if "r108-section" in s:
        print("skip (already)", rel); continue
    i = s.find('<section id="faq"')
    if i < 0:
        i = s.find('<section class="faq"')
    if i < 0:
        print("no anchor", rel); continue
    f.write_text(s[:i] + html + s[i:])
    print("added r108 section", rel)
