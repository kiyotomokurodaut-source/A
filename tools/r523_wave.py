#!/usr/bin/env python3
"""r523: 保護者向けページ5件の加筆強化・第3弾（節追加＋FAQ追加＋FAQPage JSON-LD同期＋目次＋mdミラー）。
r492・r507で強化済みの12ページは対象外。FAQは全ページ7問に揃える
（5問ページは+2、4問ページは+3）。冪等：マーカー（節id／FAQ質問文）が既にあればスキップ。"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SG = ROOT / "public" / "study-guides"


def faq_jsonld_append(html: str, qa: list[tuple[str, str]]) -> str:
    idx = html.find('"@type":"FAQPage"')
    assert idx >= 0, "FAQPage node not found"
    m = re.search(r'"mainEntity":\[', html[idx:])
    assert m, "mainEntity not found"
    start = idx + m.end()
    depth = 1
    i = start
    in_str = False
    esc = False
    while i < len(html):
        c = html[i]
        if in_str:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                in_str = False
        else:
            if c == '"':
                in_str = True
            elif c == "[":
                depth += 1
            elif c == "]":
                depth -= 1
                if depth == 0:
                    break
        i += 1
    assert depth == 0, "array end not found"
    end = i
    items = ",".join(
        json.dumps(
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}},
            ensure_ascii=False, separators=(",", ":"))
        for q, a in qa)
    inner = html[start:end]
    sep = "," if inner.strip() else ""
    return html[:end] + sep + items + html[end:]


def insert_before(html: str, anchor: str, block: str, marker: str) -> str:
    if marker in html:
        return html
    assert anchor in html, f"anchor not found: {anchor[:60]}"
    return html.replace(anchor, block + anchor, 1)


def faq_html_append(html: str, items_html: str, first_q: str) -> str:
    start = html.find('<section id="faq">')
    assert start >= 0, "faq section not found"
    end = html.find("</section>", start)
    assert end >= 0
    if first_q in html[start:end]:
        return html
    return html[:end] + items_html + html[end:]


def md_insert_before(md: str, anchor: str, block: str, marker: str) -> str:
    if marker in md:
        return md
    assert anchor in md, f"md anchor not found: {anchor[:60]}"
    return md.replace(anchor, block + anchor, 1)


def md_faq_append(md: str, block: str, marker: str) -> str:
    if marker in md:
        return md
    start = md.find("## よくある質問")
    assert start >= 0, "md faq heading not found"
    nxt = md.find("\n## ", start + 5)
    assert nxt >= 0
    return md[:nxt] + "\n" + block.rstrip("\n") + "\n" + md[nxt:]


def details(q: str, a: str) -> str:
    return (f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>')


def h3(q: str, a: str) -> str:
    return f"<h3>{q}</h3><p>{a}</p>"


def section(sid: str, heading: str, paras: list[str]) -> str:
    body = "".join(f"<p>{p}</p>" for p in paras)
    return f'<section id="{sid}"><h2>{heading}</h2>{body}</section>'


def md_section(heading: str, paras: list[str]) -> str:
    return f"## {heading}\n\n" + "\n\n".join(paras) + "\n\n"


def md_faq_a(qa):
    return "\n\n".join(f"{q}\n\n{a}" for q, a in qa) + "\n"


def md_faq_b(qa):
    return "\n\n".join(f"### {q}\n\n{a}" for q, a in qa) + "\n"


PAGES = {}

# ---------------------------------------------------------------- hogosha-benkyo-shinai-ko（5問→+2=7問）
benkyo_secs = [
    ("r523-chokuzen", "受験が近づいた時期に、勉強しない状態と向き合うときの考え方", [
        "受験までの残り時間が短くなると、「今からでも何とかしなければ」という焦りから、声かけや指示が増えがちです。ただ、直前期に叱り方や管理の仕方を変えても、本人の行動が大きく変わるとは限りません。残り期間で家庭ができるのは、新しいやり方を増やすことではなく、今ある約束と生活リズムを崩さないことです。",
        "範囲の絞り込みは有効です。全科目を広く手がけるのではなく、得点に結びつきやすい科目・単元に絞って「今日やる最小単位」を置くと、始めるまでの抵抗が下がります。絞り込みの判断は、模試の失点内訳や学校の進度を材料に行ってください。感覚だけで範囲を決めると、本人の納得が得られにくくなります。",
        "それでも家庭だけでは判断がつかない場合は、第三者の目を入れる時期として相談を使ってください。黒田塾では、面談も授業も塾長の黒田が直接担当し、お子さんの現在の材料をもとに、残り期間で直す順番を一緒に整理します。",
    ]),
    ("r523-sodan-junbi", "相談先に何を伝えると、話が早く進むか", [
        "相談の場では、「勉強しない」という状態そのものより、その背景にある材料が役に立ちます。直近の成績や模試の結果、家庭で決めた約束とその実施状況、生活リズムの乱れの有無などを手元にそろえておくと、原因の切り分けが早くなります。",
        "材料がそろっていない段階でも相談はできます。その場合は、まず何を確認すればよいかから一緒に整理します。相談だけでも歓迎で、無理な勧誘はしません。公式LINEからの相談には原則24時間以内に返信します。",
        "小中高生の無料面談は、保護者の方の同席が必須です。本人が面談を負担に感じる場合は、まず保護者の方だけで状況を共有いただく形から始めることもできます。そのうえで、本人の参加が必要な場面では、負担の少ない進め方を一緒に決めます。",
    ]),
]
benkyo_faq = [
    ("受験まで残り少ない時期でも、相談する意味はありますか？",
     "あります。残り期間で変えられるのは、やる範囲の絞り込みと生活リズムの維持です。無料面談（45分）では、現在の成績や模試の材料をもとに、残りの期間で優先する順番を整理します。面談は塾長の黒田が直接担当します。小中高生の無料面談は保護者の同席が必須です。相談だけでも歓迎で、無理な勧誘はしません。"),
    ("子どもが面談や相談を嫌がります。保護者だけでも相談できますか？",
     "保護者の方だけの相談も受け付けています。公式LINEから状況を送っていただければ、原則24時間以内に返信します。本人が参加する面談については、小中高生の場合は保護者の同席が必須です。まずは保護者の方とのやり取りで状況を整理し、本人の負担にならない進め方を一緒に決めます。"),
]
PAGES["hogosha-benkyo-shinai-ko"] = dict(
    fmt="A",
    sections=benkyo_secs,
    faq=benkyo_faq,
    html_anchor='<section id="faq">',
    toc_mode="before",
    toc_anchor='<li><a href="#faq">',
    toc_items=[("r523-chokuzen", benkyo_secs[0][1]), ("r523-sodan-junbi", benkyo_secs[1][1])],
    md_anchor="## よくある質問",
)

# ---------------------------------------------------------------- hogosha-shibouko-oya-ko（5問→+2=7問）
shibouko_secs = [
    ("r523-shutsugan", "出願が近づく時期に、対立を長引かせないための区切り方", [
        "出願の締切が近づくと、志望校をめぐる意見の違いは「どちらが正しいか」の議論になりがちです。ただ、この時期に必要なのは勝ち負けではなく、出願期限までに手続きを終えることです。話し合いに期限を置き、それまでに材料で決める進め方に切り替えてください。",
        "併願の組み方で、両方の希望を残せる場合があります。第一志望には本人の希望を置き、併願校の選び方で保護者の重視する条件（費用・通学・方式など）を反映する形です。併願の条件や日程は各大学の募集要項で確認してください。一般論として、希望を一つに絞り込むより、組み方で調整する方が合意に至りやすくなります。",
        "期限までに決めきれない場合は、第三者の場で材料を整理する方法があります。黒田塾の面談では、塾長の黒田が直接、模試の推移や過去問の失点内訳といった材料をもとに、判断の順番を一緒に整理します。",
    ]),
    ("r523-kekka-ato", "共通テストの後など、結果が出た直後に意見が割れたとき", [
        "共通テストの自己採点など、数字が出た直後は気持ちが動きやすく、進学か浪人か、出願先を変えるかどうかで意見が割れやすくなります。この場面では、気持ちの整理と並行して、出願と入学手続きの期限を確認してください。判断そのものより先に期限を押さえることが、後悔の少ない進め方につながります。",
        "材料は自己採点の得点と各大学の募集要項です。例年の合格最低点などを公表している大学もありますが、あくまで過去の数字であり、当年の結果を保証するものではありません。数字は目安として扱い、断定の材料にしないでください。",
        "結論を急がず、期限内に決めるための材料をそろえることが先です。材料の読み方が分からない場合は、相談の場で一緒に確認できます。相談だけでも歓迎で、無理な勧誘はしません。公式LINEへの相談には原則24時間以内に返信します。",
    ]),
]
shibouko_faq = [
    ("出願直前になっても親子で意見が合いません。どうすればよいですか？",
     "まず出願と入学手続きの期限を確認し、話し合いの期限をそこから逆算して置いてください。決めきれない場合は、第一志望は本人の希望、併願の条件は保護者の希望を反映するなど、組み方で調整できる余地がないかを確認します。それでも割れる場合は、面談など第三者の場で材料を整理する方法があります。"),
    ("志望校の相談は、保護者だけでもできますか？",
     "できます。保護者の方だけの相談も受け付けています。本人が参加する無料面談（45分）は、小中高生の場合、保護者の同席が必須です。面談は塾長の黒田が直接担当します。相談だけでも歓迎で、無理な勧誘はしません。公式LINEからの相談には原則24時間以内に返信します。"),
]
PAGES["hogosha-shibouko-oya-ko"] = dict(
    fmt="A",
    sections=shibouko_secs,
    faq=shibouko_faq,
    html_anchor='<section id="faq">',
    toc_mode="before",
    toc_anchor='<li><a href="#faq">',
    toc_items=[("r523-shutsugan", shibouko_secs[0][1]), ("r523-kekka-ato", shibouko_secs[1][1])],
    md_anchor="## よくある質問",
)

# ---------------------------------------------------------------- parents-kou2-fuyu（4問→+3=7問）
kou2fuyu_secs = [
    ("r523-honban", "1月の共通テスト本番を、高2の家庭が先取りして知っておくこと", [
        "高2の冬は、ちょうど1年上の受験生が共通テスト本番を迎える時期です。この時期に、出願から本番、本番後の自己採点と出願判断までの流れを一度確認しておくと、翌年の同時期に慌てずに済みます。流れの確認は、大学入試センターや各大学の公式案内など、公開情報の範囲で十分です。",
        "あわせて、受験料や入学手続きの時期など、費用が動くタイミングも大枠で把握しておいてください。具体的な金額や日程は年度と大学によって異なります。翌年の募集要項が出た段階で改めて確認する前提で、この冬は「いつ頃に何があるか」の見通しを持つことが目的です。",
        "本人には、本番を迎える先輩の姿が刺激になる時期でもあります。家庭では、流れの確認を「来年の話」として共有する程度にとどめ、プレッシャーをかける材料にしないことが大切です。",
    ]),
    ("r523-taicho", "冬から3学期にかけて、体調と生活リズムを支える関わり方", [
        "冬は感染症が流行しやすく、学校行事や部活動との両立で生活リズムが崩れやすい時期です。高2のうちは、受験直前期のような細かい管理ではなく、睡眠時間の確保と食事のリズムを家庭で支える関わり方が向いています。体調の土台は、受験学年になってからの安定にもつながります。",
        "具体的に保護者が担えるのは、起床時刻の声かけや食事の用意など、生活の枠組みの部分です。勉強内容そのものへの口出しは最小限にし、本人の計画が回っているかは、週に一度程度の短い確認にとどめてください。",
        "体調不良が続く場合や、学習以前の困りごとがある場合は、無理に学習計画を進めず、学校や医療機関など適切な相談先につなぐことを優先してください。黒田塾の支援は学習支援の範囲であり、体調や健康そのものへの助言は行いません。",
    ]),
]
kou2fuyu_faq = [
    ("高2の冬に、塾へ相談だけでもできますか？",
     "できます。黒田塾の無料面談（45分）では、志望校と現在の成績の差、苦手科目の状況をもとに、冬から春にかけての進め方を整理します。面談は塾長の黒田が直接担当します。小中高生の無料面談は保護者の同席が必須です。相談だけでも歓迎で、無理な勧誘はしません。公式LINEからの相談には原則24時間以内に返信します。"),
    ("部活が忙しく、勉強時間がなかなか取れません。親はどう関わればよいですか？",
     "部活そのものを否定する関わりは避け、生活リズムの中で確保できる短い学習の枠を一緒に確認してください。まとまった時間が取れない時期は、範囲を絞った復習など、短時間で完結する内容に置き換える方法があります。引退後の切り替えを見据え、この時期は習慣を切らさないことを優先してください。"),
    ("高2の冬のうちに、親が費用面で準備しておくことはありますか？",
     "受験料や入学金など、費用が動く時期の大枠を把握しておくことが準備になります。具体的な金額は年度と大学で異なるため、翌年の募集要項で確認してください。塾を検討する場合は、料金は料金・プランのページが正本ですので、その金額で比較し、月額の総額で見通しを立ててください。"),
]
PAGES["parents-kou2-fuyu"] = dict(
    fmt="A",
    sections=kou2fuyu_secs,
    faq=kou2fuyu_faq,
    html_anchor='<section id="faq">',
    toc_mode="before",
    toc_anchor='<li><a href="#faq">',
    toc_items=[("r523-honban", kou2fuyu_secs[0][1]), ("r523-taicho", kou2fuyu_secs[1][1])],
    md_anchor="## よくある質問",
)

# ---------------------------------------------------------------- parents-kou2-haru（4問→+3=7問）
kou2haru_secs = [
    ("r523-nagare", "春のうちに、受験本番までの流れを保護者が先に押さえておく", [
        "受験学年の1年間は、出願、共通テスト、私立の一般選抜、国公立の二次試験と、期限のある手続きが続きます。春のうちに、1年間にどのような順番で何が起きるかを保護者が大枠で把握しておくと、本人が学習に集中する時期に、家庭が手続きで慌てる事態を避けられます。",
        "把握の材料は、大学入試センターや各大学の公式案内など公開情報で十分です。日程や出願条件は年度によって変わるため、この春の時点では「いつ頃に何があるか」の見通しにとどめ、詳細は募集要項が出た段階で確認してください。",
        "流れを把握したうえで、家庭で共有するのは期限の見通しまでにとどめるのが基本です。手続きの管理は保護者が担い、学習の進め方は本人と指導側に任せる、という役割分担を春のうちに決めておくと、直前期の関わり方がぶれにくくなります。",
    ]),
    ("r523-dodai", "受験学年の土台になる、体調管理と生活リズムの支え方", [
        "受験学年は、学習量の増加とともに生活リズムが崩れやすくなります。春のうちに、睡眠時間の確保、食事のリズム、起床時刻の安定といった土台を家庭で整えておくことが、直前期まで崩れにくい状態につながります。新しい習慣を増やすより、今の生活の乱れやすい部分を先に直す進め方が向いています。",
        "保護者が担えるのは生活の枠組みの部分です。勉強の内容や進度への口出しは最小限にし、計画が回っているかの確認は、面談など定期的な場に寄せてください。家庭内の確認が増えすぎると、本人の負担になる場合があります。",
        "体調不良が続く場合や学校生活での困りごとがある場合は、学習計画より先に、学校や適切な相談先への相談を優先してください。黒田塾で担えるのは学習支援の範囲であり、健康そのものへの助言は行いません。",
    ]),
]
kou2haru_faq = [
    ("高2の春、保護者だけでも塾に相談できますか？",
     "できます。保護者の方だけの相談も受け付けています。本人が参加する無料面談（45分）は、小中高生の場合、保護者の同席が必須です。面談は塾長の黒田が直接担当します。相談だけでも歓迎で、無理な勧誘はしません。公式LINEからの相談には原則24時間以内に返信します。具体的な進め方を決めたい場合は、スポット相談（60分・12,000円）もあります。"),
    ("春の時点で志望校が決まっていないのは、遅いですか？",
     "春の時点で決まっていないこと自体は珍しくありません。学部系統への興味と現在の成績の位置から候補を広げ、出願時期までに絞る進め方が一般的です。焦って決めるより、調べる材料をそろえる作業を一緒に進めてください。"),
    ("学校の三者面談と、塾への相談はどう使い分ければよいですか？",
     "学校の三者面談は、学校の成績や調査書、学校生活を含めた進路指導の場です。塾への相談は、志望校に向けた学習計画や科目別の進め方を具体化する場として使い分けてください。両方の場で得た材料を持ち寄ると、家庭での判断がしやすくなります。"),
]
PAGES["parents-kou2-haru"] = dict(
    fmt="A",
    sections=kou2haru_secs,
    faq=kou2haru_faq,
    html_anchor='<section id="faq">',
    toc_mode="before",
    toc_anchor='<li><a href="#faq">',
    toc_items=[("r523-nagare", kou2haru_secs[0][1]), ("r523-dodai", kou2haru_secs[1][1])],
    md_anchor="## よくある質問",
)

# ---------------------------------------------------------------- parents-kyotsu-6-weeks（4問→+3=7問、fmt B）
kyotsu6_secs = [
    ("r523-tojitsu", "本番2日間の当日に向けて、保護者が担う実務", [
        "本番が近づいたら、持ち物と当日の段取りの確認は前日までに終えてください。受験票や筆記用具、時計など必要なものの確認、試験会場までの経路と所要時間の確認は、保護者が一緒に担える実務です。当日の朝に新しい確認を増やすと、本人の落ち着きを妨げる場合があります。",
        "体調の急変など、本番当日に起こりうる事態への対応は、大学入試センターの公式案内で確認してください。追試験の対象や手続きは年度ごとに案内が出ます。家庭では、連絡先と確認先を手元にそろえておくことが備えになります。",
        "送迎をする場合は、会場周辺の混雑を見込んで早めに動く計画にしてください。試験の出来への声かけは、1日目の終了後も含め、結果を問う形ではなく、翌日に向けた生活の確認にとどめることが基本です。",
    ]),
    ("r523-ato", "共通テストが終わった直後の、家庭での声かけと進め方", [
        "本番が終わった直後は、結果への評価を口にする前に、まず2日間を終えたことへのねぎらいを伝えてください。自己採点の結果は本人のペースで確認するものであり、保護者が先回りして点数を聞き出す関わりは、本人の切り替えを妨げる場合があります。",
        "出願の判断は、自己採点の得点と各大学の募集要項を材料に進めます。例年の合格最低点などを公表している大学もありますが、それは過去の数字であり、当年の結果を示すものではありません。数字は目安として扱い、手続きの期限から逆算して判断の順番を決めてください。",
        "私立の一般選抜や国公立の二次試験は、本番の後に続きます。家庭では、結果への声かけを最小限にし、出願手続きの期限管理と生活リズムの維持に役割を寄せることが、この時期の支え方です。判断に迷う場合は、材料をそろえて相談の場で一緒に整理できます。",
    ]),
]
kyotsu6_faq = [
    ("本番当日に体調を崩した場合、どうなりますか？",
     "体調不良の際の扱いや追試験の手続きは、大学入試センターが年度ごとに公式案内で示しています。家庭では、当日になって慌てないよう、事前に公式案内で確認先を把握し、連絡先を手元にそろえておいてください。具体的な判断は当日の状況と公式案内に基づいて行います。"),
    ("共通テストの結果が思わしくなかったとき、最初に何と言えばよいですか？",
     "結果への評価や原因の追及ではなく、2日間を終えたことへのねぎらいを先に伝えてください。出願の判断は、自己採点の得点と募集要項という材料がそろってからで間に合います。気持ちが動いている直後に結論を急がず、期限を確認してから順番に決める進め方が基本です。"),
    ("共通テスト後の出願で、保護者が担うとよい実務はありますか？",
     "出願と入学手続きの期限の一覧管理、必要書類の確認、受験料の支払い期限の把握は、保護者が担うと本人の負担が減る実務です。条件や日程は大学ごとに異なるため、各大学の募集要項で確認してください。本人は私立の一般選抜や二次試験に向けた学習に集中できるよう、役割を分けることが大切です。"),
]
PAGES["parents-kyotsu-6-weeks"] = dict(
    fmt="B",
    sections=kyotsu6_secs,
    faq=kyotsu6_faq,
    html_anchor='<section id="faq">',
    toc_mode="after",
    toc_anchor='<li><a href="#parents-kyotsu-6-weeks-do-table">残り6週間、保護者ができることと、やってはいけないことは何ですか？</a></li>',
    toc_items=[("r523-tojitsu", kyotsu6_secs[0][1]), ("r523-ato", kyotsu6_secs[1][1])],
    md_anchor="## よくある質問",
)


def main():
    for slug, cfg in PAGES.items():
        hp = SG / slug / "index.html"
        mp = SG / slug / "index.md"
        html = hp.read_text(encoding="utf-8")
        md = mp.read_text(encoding="utf-8")

        # 1) 新規節（HTML / md）
        for sid, heading, paras in cfg["sections"]:
            html = insert_before(html, cfg["html_anchor"],
                                 section(sid, heading, paras), f'id="{sid}"')
            md = md_insert_before(md, cfg["md_anchor"],
                                  md_section(heading, paras), f"## {heading}")
        # 2) 目次（HTML）
        toc_block = "".join(
            f'<li><a href="#{sid}">{h}</a></li>' for sid, h in cfg["toc_items"])
        first_sid = cfg["toc_items"][0][0]
        if f'href="#{first_sid}"' not in html:
            assert cfg["toc_anchor"] in html, f"{slug}: toc anchor missing"
            if cfg["toc_mode"] == "before":
                html = html.replace(cfg["toc_anchor"],
                                    toc_block + cfg["toc_anchor"], 1)
            else:  # after
                html = html.replace(cfg["toc_anchor"],
                                    cfg["toc_anchor"] + toc_block, 1)
        # 3) FAQ 可視（HTML）
        if cfg["fmt"] == "A":
            items = "".join(details(q, a) for q, a in cfg["faq"])
        else:
            items = "".join(h3(q, a) for q, a in cfg["faq"])
        html = faq_html_append(html, items, cfg["faq"][0][0])
        # 4) FAQ JSON-LD
        head_qs = re.findall(r'\{"@type":"Question","name":"([^"]+)"',
                             html.split("</head>")[0])
        if cfg["faq"][0][0] not in head_qs:
            html = faq_jsonld_append(html, cfg["faq"])
        # 5) FAQ（md）
        block = md_faq_a(cfg["faq"]) if cfg["fmt"] == "A" else md_faq_b(cfg["faq"])
        md = md_faq_append(md, block, cfg["faq"][0][0])

        hp.write_text(html, encoding="utf-8")
        mp.write_text(md, encoding="utf-8")
        print(f"{slug}: done")


if __name__ == "__main__":
    main()
