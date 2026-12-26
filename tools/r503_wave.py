#!/usr/bin/env python3
"""r503: 私立医学部の専用ページ新規作成・第3弾（金沢医科・川崎医科・愛知医科・藤田医科）。

r501/r502と同じ方式：帝京大学医学部ページ（/specialty/teikyo-igaku/）を雛形に、
大学固有の差分（分析節・FAQ・所在地・地域リンク・出典）を差し替えて4ページを生成する。
数値は入試マップ・データセット（anaba-dataset.csv）の検証済み値のみ。
値の性質は校ごとに明示する：
- 金沢医科・川崎医科＝一次試験の合格最低点（最終合格の最低点ではない）。川崎医科の
  最終合格者数は公式未公表のため書かない。
- 愛知医科・藤田医科＝二次情報源（河合塾Kei-Net、大学公表値に基づく）の値で、
  公式公表値ではないことを節冒頭・表キャプション・出典・FAQすべてで明示する。
冪等：既存ディレクトリがあるページ、既存リンクがある配線先はスキップする。
リンク配線：医学部ハブ2件（igakubu-shiritsu / igakubu-juku）＋ r501/r502新規
6ページの same-level節へ相互リンクを追加する。
"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
TEMPLATE = (PUB / "specialty" / "teikyo-igaku" / "index.html").read_text(encoding="utf-8")
TODAY = "2026-12-26"
TODAY_JP = "2026年12月26日"

MED_SIBLINGS = [
    ("kansai-ika", "関西医科大学医学部対策"),
    ("iwate-ika", "岩手医科大学医学部対策"),
    ("saitama-ika", "埼玉医科大学医学部対策"),
    ("toho-igaku", "東邦大学医学部対策"),
    ("hyogo-ika", "兵庫医科大学医学部対策"),
    ("osaka-ika-yakka", "大阪医科薬科大学医学部対策"),
    ("kitasato-igaku", "北里大学医学部対策"),
    ("teikyo-igaku", "帝京大学医学部対策"),
    ("tokyo-ika", "東京医科大学医学部対策"),
    ("juntendo-igaku", "順天堂大学医学部対策"),
    ("jikei-igaku", "東京慈恵会医科大学医学部対策"),
    ("showa-igaku", "昭和医科大学医学部対策"),
    ("nihon-ika-igaku", "日本医科大学医学部対策"),
    ("fukuoka-daigaku-igaku", "福岡大学医学部対策"),
]

CONFIGS = [
    {
        "slug": "kanazawa-ika",
        "name": "金沢医科大学",
        "full": "金沢医科大学医学部",
        "pref": "石川県",
        "region_word": "中部",
        "pref_page": "/specialty/ishikawa/",
        "pref_label": "石川県の大学受験対策",
        "region_page": "/specialty/chubu-chiho/",
        "region_label": "中部地方の大学受験対策",
        "official": "https://www.kanazawa-med.ac.jp/",
        "source_label": "金沢医科大学公式「令和8年度入学者選抜結果」",
        "source_url": "https://www.kanazawa-med.ac.jp/medicine_exam/data/result.html",
        "source_link_text": "公式ページ",
        "campus_answer": "金沢医科大学医学部は石川県に置かれています。学年ごとの学ぶ場所（キャンパス）は最新の大学案内と公式サイトで確認してください。",
        "heigan_q": "金沢医科大学医学部と中部の他の私立医学部を併願できますか？",
        "analysis_intro": (
            "金沢医科大学は、入学者選抜結果を公式に公表しています。このページでは医学部医学科の一般選抜（前期）の値を扱います。"
            "合格最低点219点は一次試験の合格最低点で、最終合格者の最低点ではない点に注意してください。"
            "一次試験は外国語（英語）・数学・理科2科目の350点満点です。"
        ),
        "analysis_caption": "金沢医科大学 医学部医学科 一般選抜（前期）の一次試験合格最低点（2026年度・公式公表値、一次試験の値）",
        "analysis_row": ("医学部 医学科（一般選抜・前期）一次試験", "350", "219", "62.6%"),
        "analysis_reading_h": "読み方：219点（62.6%）は一次試験の通過ライン。最終合格の最低点とは分けて読む",
        "analysis_reading": (
            "一般選抜（前期）の一次試験の合格最低点は219点（満点350点）で、率は62.6%です。この値は一次試験の通過ラインであり、最終合格者の最低点ではありません。"
            "一次を通過した後に二次試験があるため、一次の最低点は「一次を抜けるための物差し」として読んでください。"
            "志願者4,130人に対して第2次合格者（正規合格者）は75人（繰上合格者98人を含まない）で、実質倍率は55.07倍（志願者÷正規合格者の計算値）と高くなっています。目標は最低点ちょうどではなく、少し上に置いてください。"
        ),
        "analysis_priorities": [
            "一次試験の合格最低点219点（350点満点）を一次の物差しとして把握し、目標はその少し上に置く",
            "一次は英語・数学・理科2科目の4科目で判定されるため、1科目の失点を他の科目で補える配分になっていないか面談で確認する",
            "一次通過後に二次試験があるため、面接などの準備も学力試験の演習と並行して進める",
        ],
        "analysis_faqs": [
            (
                "金沢医科大学医学部の合格最低点はどのくらいですか？",
                "公式公表値では、2026年度一般選抜（前期）の一次試験の合格最低点は219点（満点350点、62.6%）です。一次試験の通過ラインであり、最終合格者の最低点ではありません。",
            ),
            (
                "金沢医科大学医学部の一次試験の科目はどうなっていますか？",
                "公式発表によると、一次試験は外国語（英語）・数学・理科2科目の4科目で、350点満点です。",
            ),
            (
                "金沢医科大学医学部の合格者数には繰上合格が含まれますか？",
                "第2次合格者（正規合格者）は75人で、繰上合格者98人は含まれていません（金沢医科大学公式「令和8年度入学者選抜結果」による）。",
            ),
        ],
    },
    {
        "slug": "kawasaki-ika",
        "name": "川崎医科大学",
        "full": "川崎医科大学医学部",
        "pref": "岡山県",
        "region_word": "中国地方",
        "pref_page": "/specialty/okayama/",
        "pref_label": "岡山県の大学受験対策",
        "region_page": "/specialty/chugoku-chiho/",
        "region_label": "中国地方の大学受験対策",
        "official": "https://www.kawasaki-m.ac.jp/",
        "source_label": "川崎医科大学公式「入試データ」",
        "source_url": "https://m.kawasaki-m.ac.jp/examination/data.php",
        "source_link_text": "公式ページ",
        "campus_answer": "川崎医科大学医学部は岡山県に置かれています。学年ごとの学ぶ場所（キャンパス）は最新の大学案内と公式サイトで確認してください。",
        "heigan_q": "川崎医科大学医学部と中国地方の他の私立医学部を併願できますか？",
        "analysis_intro": (
            "川崎医科大学は、入試データを公式に公表しています。このページでは医学部医学科の一般選抜の値を扱います。"
            "合格最低点188.3点は一次試験の合格最低点で、最終合格者の最低点ではない点に注意してください。"
            "一次試験は英語・数学・理科2科目の350点満点です。なお、最終合格者数は公式に公表されていないため、このページでは扱いません。"
        ),
        "analysis_caption": "川崎医科大学 医学部医学科 一般選抜の一次試験合格最低点（2026年度・公式公表値、一次試験の値）",
        "analysis_row": ("医学部 医学科（一般選抜）一次試験", "350", "188.3", "53.8%"),
        "analysis_reading_h": "読み方：188.3点（53.8%）は一次試験の通過ライン。最終合格の最低点とは分けて読む",
        "analysis_reading": (
            "一般選抜の一次試験の合格最低点は188.3点（満点350点）で、率は53.8%です。この値は一次試験の通過ラインであり、最終合格者の最低点ではありません。"
            "率は低めに見えますが、配点も問題の難易度も大学ごとに異なるため、率だけで他大学と難易度を比べることはできません。"
            "志願者913人に対して一次合格者は418人と公表されています。最終合格者数は公式に公表されていないため、倍率はこのページでは扱いません。目標は最低点ちょうどではなく、少し上に置いてください。"
        ),
        "analysis_priorities": [
            "一次試験の合格最低点188.3点（350点満点）を一次の物差しとして把握し、目標はその少し上に置く",
            "一次は英語・数学・理科2科目の4科目で判定されるため、苦手科目の失点を他の科目で補える配分になっていないか面談で確認する",
            "一次通過後に二次試験があるため、面接などの準備も学力試験の演習と並行して進める",
        ],
        "analysis_faqs": [
            (
                "川崎医科大学医学部の合格最低点はどのくらいですか？",
                "公式公表値では、2026年度一般選抜の一次試験の合格最低点は188.3点（満点350点、53.8%）です。一次試験の通過ラインであり、最終合格者の最低点ではありません。",
            ),
            (
                "川崎医科大学医学部の一次試験の科目はどうなっていますか？",
                "公式発表によると、一次試験は英語・数学・理科2科目の4科目で、350点満点です。一次合格者は418人と公表されています。",
            ),
            (
                "川崎医科大学医学部の最終合格者数は公表されていますか？",
                "最終合格者数は公式に公表されていません。このページでは、公式に確認できる一次試験の値（志願者913人・一次合格者418人・一次試験の合格最低点188.3点）のみを扱います（川崎医科大学公式「入試データ」による）。",
            ),
        ],
    },
    {
        "slug": "aichi-ika",
        "name": "愛知医科大学",
        "full": "愛知医科大学医学部",
        "pref": "愛知県",
        "region_word": "中部",
        "pref_page": "/specialty/aichi/",
        "pref_label": "愛知県の大学受験対策",
        "region_page": "/specialty/chubu-chiho/",
        "region_label": "中部地方の大学受験対策",
        "official": "https://www.aichi-med-u.ac.jp/",
        "source_label": "河合塾Kei-Net「愛知医科大学 入試結果」（大学公表値に基づく二次情報源）",
        "source_url": "https://search.keinet.ne.jp/2438/general/exam_result",
        "source_link_text": "河合塾Kei-Netの入試結果ページ",
        "campus_answer": "愛知医科大学医学部は愛知県に置かれています。学年ごとの学ぶ場所（キャンパス）は最新の大学案内と公式サイトで確認してください。",
        "heigan_q": "愛知医科大学医学部と中部の他の私立医学部を併願できますか？",
        "analysis_intro": (
            "このページで扱う愛知医科大学の合格最低点は、河合塾Kei-Netが大学公表値に基づいて掲載した二次情報源の値です。"
            "大学公式サイトで直接公表された値（公式公表値）ではない点に注意してください。"
            "このページでは医学部医学科の一般選抜の値を扱います。合格最低点291点は最終合格者の最低点（学科試験）で、満点は500点、学科試験の科目は英語・数学・理科2科目です。"
        ),
        "analysis_caption": "愛知医科大学 医学部医学科 一般選抜の合格最低点（2026年度・二次情報源＝河合塾Kei-Netが大学公表値に基づき掲載した値、公式公表値ではない、最終合格者の最低点）",
        "analysis_row": ("医学部 医学科（一般選抜）", "500", "291", "58.2%"),
        "analysis_reading_h": "読み方：291点（58.2%）は最終合格者の最低点。ただし出典は二次情報源のため、出願前に大学公式の発表で確認する",
        "analysis_reading": (
            "一般選抜の合格最低点は291点（満点500点）で、率は58.2%です。最終合格者の最低点（学科試験）を示す値ですが、出典は河合塾Kei-Net（大学公表値に基づく二次情報源）で、大学公式サイトの原典を直接確認できた値ではありません。"
            "数値は目安として使い、出願年度は大学公式の入学者選抜結果で必ず確認してください。"
            "志願者2,254人に対して合格者は264人（繰上合格83人を含む）で、実質倍率は8.54倍（志願者÷合格者の計算値）です。目標は最低点ちょうどではなく、少し上に置いてください。"
        ),
        "analysis_priorities": [
            "合格最低点291点（500点満点、二次情報源の値）を目安として把握し、目標はその少し上に置く",
            "学科試験は英語・数学・理科2科目のため、1科目の失点を他の科目で補える配分になっていないか面談で確認する",
            "数値の原典は出願年度の大学公式発表で確認し、面接などの二次試験の準備も並行して進める",
        ],
        "analysis_faqs": [
            (
                "愛知医科大学医学部の合格最低点はどのくらいですか？",
                "河合塾Kei-Net（大学公表値に基づく二次情報源）では、2026年度一般選抜の合格最低点は291点（満点500点、58.2%）で、最終合格者の最低点（学科試験）です。大学公式サイトで直接公表された値ではないため、出願年度は大学公式の発表で確認してください。",
            ),
            (
                "愛知医科大学医学部の合格最低点の出典は公式ですか？",
                "このページの値は、河合塾Kei-Netが大学公表「令和8年度入学者選抜結果」に基づいて掲載した二次情報源の値です。公式原典の直接確認ができなかったため、二次情報源として明示しています。",
            ),
            (
                "愛知医科大学医学部の合格者数には繰上合格が含まれますか？",
                "合格者264人は繰上合格83人を含む数です（河合塾Kei-Netの入試結果による、二次情報源）。",
            ),
        ],
    },
    {
        "slug": "fujita-ika",
        "name": "藤田医科大学",
        "full": "藤田医科大学医学部",
        "pref": "愛知県",
        "region_word": "中部",
        "pref_page": "/specialty/aichi/",
        "pref_label": "愛知県の大学受験対策",
        "region_page": "/specialty/chubu-chiho/",
        "region_label": "中部地方の大学受験対策",
        "official": "https://www.fujita-hu.ac.jp/",
        "source_label": "河合塾Kei-Net「藤田医科大学 入試結果」（大学公表値に基づく二次情報源）",
        "source_url": "https://search.keinet.ne.jp/2459/general/exam_result",
        "source_link_text": "河合塾Kei-Netの入試結果ページ",
        "campus_answer": "藤田医科大学医学部は愛知県に置かれています。学年ごとの学ぶ場所（キャンパス）は最新の大学案内と公式サイトで確認してください。",
        "heigan_q": "藤田医科大学医学部と中部の他の私立医学部を併願できますか？",
        "analysis_intro": (
            "このページで扱う藤田医科大学の合格最低点は、河合塾Kei-Netが大学公表値に基づいて掲載した二次情報源の値です。"
            "大学公式サイトで直接公表された値（公式公表値）ではない点に注意してください。"
            "このページでは医学部医学科の一般選抜の値を扱います。合格最低点351点は学科4科目（英語・数学・理科2科目）の最終合格者最低点で、面接40点は含みません。学科の満点は600点です。"
        ),
        "analysis_caption": "藤田医科大学 医学部医学科 一般選抜の合格最低点（2026年度・二次情報源＝河合塾Kei-Netが大学公表値に基づき掲載した値、公式公表値ではない、学科4科目・面接を除く最終合格者の最低点）",
        "analysis_row": ("医学部 医学科（一般選抜）学科試験", "600", "351", "58.5%"),
        "analysis_reading_h": "読み方：351点（58.5%）は学科4科目の最終合格者最低点。面接40点は含まない値で、出典は二次情報源",
        "analysis_reading": (
            "一般選抜の合格最低点は351点（満点600点）で、率は58.5%です。学科4科目（英語・数学・理科2科目）の最終合格者最低点で、面接40点は含まれていません。"
            "最終判定には面接も関わるため、351点は「学科で必要な水準」として読んでください。"
            "出典は河合塾Kei-Net（大学公表値に基づく二次情報源）で、大学公式サイトの原典を直接確認できた値ではありません。出願年度は大学公式の発表で必ず確認してください。"
            "志願者1,938人に対して合格者は289人（追加合格108人を含み、愛知県地域枠を含む）で、実質倍率は6.71倍（志願者÷合格者の計算値）です。目標は最低点ちょうどではなく、少し上に置いてください。"
        ),
        "analysis_priorities": [
            "学科の合格最低点351点（600点満点、二次情報源の値）を目安として把握し、目標はその少し上に置く",
            "学科は英語・数学・理科2科目の4科目で判定されるため、1科目の失点を他の科目で補える配分になっていないか面談で確認する",
            "最終判定には面接40点も関わるため、面接の準備も学科の演習と並行して進める",
        ],
        "analysis_faqs": [
            (
                "藤田医科大学医学部の合格最低点はどのくらいですか？",
                "河合塾Kei-Net（大学公表値に基づく二次情報源）では、2026年度一般選抜の合格最低点は351点（満点600点、58.5%）で、学科4科目の最終合格者最低点です。面接40点は含まれていません。大学公式サイトで直接公表された値ではないため、出願年度は大学公式の発表で確認してください。",
            ),
            (
                "藤田医科大学医学部の合格最低点に面接の点数は含まれますか？",
                "含まれていません。351点は学科4科目（英語・数学・理科2科目）の値で、面接40点は別です（河合塾Kei-Netの入試結果による、二次情報源）。",
            ),
            (
                "藤田医科大学医学部の合格者数には追加合格が含まれますか？",
                "合格者289人は追加合格108人を含む数で、愛知県地域枠も含まれます（河合塾Kei-Netの入試結果による、二次情報源）。",
            ),
        ],
    },
]

ALL_NEW = [(c["slug"], c["full"] + "対策") for c in CONFIGS]


def must_replace(text: str, old: str, new: str, label: str) -> str:
    if old not in text:
        raise SystemExit(f"[r503] replacement target not found: {label}: {old[:60]}")
    return text.replace(old, new)


def base_faqs() -> list[tuple[str, str]]:
    """帝京ページのJSON-LDからFAQを取り出す。"""
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', TEMPLATE, re.S)
    graph = json.loads(m.group(1))["@graph"]
    for node in graph:
        if node.get("@type") == "FAQPage":
            return [(q["name"], q["acceptedAnswer"]["text"]) for q in node["mainEntity"]]
    raise SystemExit("[r503] FAQPage node not found in template")


BASE_FAQS = base_faqs()
assert len(BASE_FAQS) == 15, len(BASE_FAQS)


def build_faqs(cfg) -> list[tuple[str, str]]:
    faqs = []
    for i, (q, a) in enumerate(BASE_FAQS[:12]):
        q = q.replace("帝京大学医学部", cfg["full"]).replace("帝京大学", cfg["name"])
        a = a.replace("帝京大学医学部", cfg["full"]).replace("帝京大学", cfg["name"])
        if i == 9:  # どこで学びますか
            a = cfg["campus_answer"]
        if i == 11:  # 他の私立医学部と併願
            q = cfg["heigan_q"]
        faqs.append((q, a))
    faqs.extend(cfg["analysis_faqs"])
    return faqs


def analysis_section(cfg) -> str:
    row = cfg["analysis_row"]
    prios = "\n".join(
        f"<tr><td>{i}</td><td>{p}</td></tr>" for i, p in enumerate(cfg["analysis_priorities"], 1)
    )
    return f"""<section id="r503-analysis-{cfg['slug']}"><h2>{cfg['full']}の入試分析：合格最低点の見方（2026年度）</h2>
<p>{cfg['analysis_intro']}</p>
<div class="table-scroll"><table class="guide-table"><caption>{cfg['analysis_caption']}</caption><thead><tr><th>学部・学科（方式）</th><th>満点</th><th>合格最低点</th><th>最低点率</th></tr></thead><tbody>
<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td><td>{row[3]}</td></tr>
</tbody></table></div>
<h3>{cfg['analysis_reading_h']}</h3>
<p>{cfg['analysis_reading']}</p>
<h3>対策の優先順位</h3>
<div class="table-scroll"><table class="guide-table"><thead><tr><th>順番</th><th>決めること</th></tr></thead><tbody>
{prios}
</tbody></table></div>
<p>{cfg['full']}の方式選びや、最低点を踏まえた目標点の設定で迷っている{cfg['full']}志望の方へ。大手より、親身に寄り添う個人塾として、代表が直接答案と計画を見ます。まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>
<p><small>出典：{cfg['source_label']}（<a href="{cfg['source_url']}">{cfg['source_link_text']}</a>）。最低点率は最低点÷満点の計算値です。配点・科目・日程は年度で変わるため、出願年度の募集要項で必ず確認してください。</small></p>
</section>"""


def faq_section_html(faqs) -> str:
    items = "".join(
        f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs
    )
    return f'<section id="faq"><h2>よくある質問</h2>{items}</section>'


def faq_jsonld(cfg, faqs) -> str:
    node = {
        "@type": "FAQPage",
        "@id": f"https://kurodaschool.jp/specialty/{cfg['slug']}/#faq",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faqs
        ],
    }
    return json.dumps(node, ensure_ascii=False, separators=(",", ":"))


def same_level_section(cfg) -> str:
    items = [x for x in ALL_NEW if x[0] != cfg["slug"]] + MED_SIBLINGS
    lis = "".join(f'<li><a href="/specialty/{s}/">{label}</a></li>' for s, label in items)
    return (
        '<section class="same-level-links"><h2>ほかの私立医学部の対策ページも見る</h2>'
        "<p>併願や比較の候補として、私立医学部の他大学の対策ページも確認できます。科目・配点・日程の重なりを見比べると、併願の組み立てがしやすくなります。</p>"
        f"<ul>{lis}</ul>"
        '<p><a href="/specialty/igakubu-shiritsu/">私立医学部の対策をまとめて見る</a></p>'
        "<p>比較で迷ったら黒田塾に問い合わせてください。公式LINEで志望校名を送っていただければ、東大卒の塾長が配点と現在の成績から併願の組み方を整理します。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>"
        f'<p><a class="btn btn-line" data-line-cta="specialty-{cfg["slug"]}-samelevel" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a></p></section>'
    )


def build_page(cfg) -> str:
    html = TEMPLATE
    faqs = build_faqs(cfg)

    # 大学固有の本文差し替え（全体置換より先）
    html = must_replace(
        html,
        "帝京大学医学部は東京都板橋区の板橋キャンパスに置かれた私立大学の医学部です。医療系の学部が集まるキャンパスで学ぶ環境を大学案内で確認し、",
        f"{cfg['full']}は{cfg['pref']}に置かれた私立大学の医学部です。学ぶ環境を大学案内で確認し、",
        "haiten-plan campus",
    )
    html, n = re.subn(
        r'<li><strong>学部構成の中での位置：</strong>.*?</li>',
        (
            "<li><strong>学部構成の中での位置：</strong>"
            f"{cfg['full']}は、医師を目指す6年一貫の医学教育を扱う学部です。"
            "他の理系学部とは異なり、面接や適性確認を含む選抜構造になることが多い点が特徴です。</li>"
        ).replace("\\", "\\\\"),
        html,
        flags=re.S,
    )
    assert n == 1, "faculty bullet"
    html = must_replace(
        html,
        "帝京大学は東京都の私立大学です",
        f"{cfg['name']}は{cfg['pref']}の私立大学です",
        "prefecture phrase",
    )
    if cfg["region_word"] != "首都圏":
        html = must_replace(html, "首都圏の私立医学部の複数日程", f"{cfg['region_word']}の私立医学部の複数日程", "intro region")
    # 地域リンク（sec-6・jump-links）
    html = html.replace(
        '<a href="/specialty/tokyo/">東京都の大学受験対策</a>',
        f'<a href="{cfg["pref_page"]}">{cfg["pref_label"]}</a>',
    )
    html = html.replace(
        '<a href="/specialty/kanto-chiho/">関東地方の大学受験対策</a>',
        f'<a href="{cfg["region_page"]}">{cfg["region_label"]}</a>',
    )
    assert f'href="{cfg["pref_page"]}"' in html, f"pref link missing: {cfg['slug']}"
    assert f'href="{cfg["region_page"]}"' in html, f"region link missing: {cfg['slug']}"
    # jump-links 末尾（帝京文学部）と r367a 節（帝京一般・文学部）
    html = must_replace(
        html,
        '<a href="/specialty/teikyo-bungaku/">帝京大学文学部対策｜東大卒塾長が直接指導</a>',
        '<a href="/specialty/igakubu-shiritsu/">私立医学部の対策</a>',
        "jump-links tail",
    )
    html = must_replace(
        html,
        '<li><a href="/specialty/teikyo/">帝京大学に強い塾</a></li>',
        '<li><a href="/specialty/igakubu-shiritsu/">私立医学部の対策</a></li>',
        "r367a parent",
    )
    sib_lis = "".join(
        f'<li><a href="/specialty/{s}/">{label}</a></li>' for s, label in ALL_NEW if s != cfg["slug"]
    )
    html = must_replace(
        html,
        "<h3>同じ大学の学部・科目ページを見比べる</h3><ul>"
        '<li><a href="/specialty/teikyo-bungaku/">帝京大学文学部対策</a></li></ul>',
        f"<h3>ほかの私立医学部のページを見比べる</h3><ul>{sib_lis}</ul>",
        "r367a siblings",
    )
    # タイトル（「○○大学医学部対策なら黒田塾」の型）
    html = must_replace(
        html,
        "帝京大学医学部対策（ていきょうだい・面接）｜東大卒の塾長｜黒田塾",
        f"{cfg['full']}対策なら黒田塾",
        "title",
    )

    # 全体置換（URL・公式サイト・大学名・日付）
    html = html.replace("teikyo-igaku", cfg["slug"])
    html = html.replace("https://www.teikyo-u.ac.jp/", cfg["official"])
    html = html.replace("帝京大学医学部", cfg["full"])
    html = html.replace("帝京大学", cfg["name"])
    html = html.replace("2026-12-20", TODAY).replace("2026-12-23", TODAY)
    html = html.replace("2026年12月20日", TODAY_JP).replace("2026年12月23日", TODAY_JP)
    assert "帝京" not in html, f"leftover 帝京 in {cfg['slug']}"

    # 出典節への追加
    src_anchor = (
        f'<li><a href="{cfg["official"]}" target="_blank" rel="noopener">'
        f'{cfg["full"]} 公式サイト（募集要項・入試情報）</a></li>'
    )
    html = must_replace(
        html,
        src_anchor,
        src_anchor
        + f'<li><a href="{cfg["source_url"]}" target="_blank" rel="noopener">{cfg["source_label"]}</a></li>',
        "sources add",
    )

    # 分析節（帝京の r497 節を差し替え）
    html, n = re.subn(
        r'<section id="r497-analysis-[a-z0-9-]+">.*?</section>',
        analysis_section(cfg).replace("\\", "\\\\"),
        html,
        flags=re.S,
    )
    assert n == 1, "analysis section"

    # FAQ（可視節とJSON-LDを同じリストから再生成）
    html, n = re.subn(
        r'<section id="faq">.*?</section>',
        faq_section_html(faqs).replace("\\", "\\\\"),
        html,
        flags=re.S,
    )
    assert n == 1, "faq section"
    html, n = re.subn(
        r'\{"@type":"FAQPage".*?\]\}',
        faq_jsonld(cfg, faqs).replace("\\", "\\\\"),
        html,
        flags=re.S,
    )
    assert n == 1, "faq jsonld"

    # same-level-links 節の差し替え
    html, n = re.subn(
        r'<section class="same-level-links">.*?</section>',
        same_level_section(cfg).replace("\\", "\\\\"),
        html,
        flags=re.S,
    )
    assert n == 1, "same-level section"

    # r27 中盤CTAのLINEメッセージURLを再生成
    msg = (
        f"「{cfg['full']} 対策｜東大卒塾長が直接指導｜黒田塾」のページを読みました。"
        "学年・志望校・いまの成績を送るので、何から手をつけるか相談したいです。"
        f"［サイト:/specialty/{cfg['slug']}/］"
    )
    line_url = "https://line.me/R/oaMessage/%40670gzfpd/?" + quote(msg, safe="")
    html, n = re.subn(r'https://line\.me/R/oaMessage/[^"]*', line_url, html)
    assert n == 1, "line message url"
    return html


def wire_hub(path: Path, anchor: str, items: list[tuple[str, str]]) -> bool:
    text = path.read_text(encoding="utf-8")
    add = "".join(
        f'<li><a href="/specialty/{s}/">{label}</a></li>'
        for s, label in items
        if f'href="/specialty/{s}/"' not in text
    )
    if not add:
        return False
    if anchor not in text:
        raise SystemExit(f"[r503] hub anchor not found in {path}: {anchor[:60]}")
    text = text.replace(anchor, anchor + add, 1)
    path.write_text(text, encoding="utf-8")
    return True


def wire_sibling_page(path: Path, items: list[tuple[str, str]]) -> bool:
    """r501/r502新規ページの same-level 一覧へ r503 の新規ページを追加する（相互リンク）。"""
    text = path.read_text(encoding="utf-8")
    m = re.search(r'<section class="same-level-links">.*?</section>', text, re.S)
    if not m:
        raise SystemExit(f"[r503] same-level section not found in {path}")
    section = m.group(0)
    add = "".join(
        f'<li><a href="/specialty/{s}/">{label}</a></li>'
        for s, label in items
        if f'href="/specialty/{s}/"' not in section
    )
    if not add:
        return False
    anchor = '<li><a href="/specialty/fukuoka-daigaku-igaku/">福岡大学医学部対策</a></li>'
    if anchor not in section:
        raise SystemExit(f"[r503] sibling anchor not found in {path}")
    new_section = section.replace(anchor, anchor + add, 1)
    text = text.replace(section, new_section, 1)
    path.write_text(text, encoding="utf-8")
    return True


def main() -> int:
    created = []
    for cfg in CONFIGS:
        d = PUB / "specialty" / cfg["slug"]
        if d.exists():
            print(f"skip (exists): {cfg['slug']}")
            continue
        html = build_page(cfg)
        d.mkdir(parents=True)
        (d / "index.html").write_text(html, encoding="utf-8")
        created.append(cfg["slug"])
        print(f"created: /specialty/{cfg['slug']}/")

    hub_items = [(c["slug"], c["full"] + " 対策") for c in CONFIGS]
    hub_anchor = '<li><a href="/specialty/saitama-ika/">埼玉医科大学医学部 対策</a></li>'
    changed = []
    if wire_hub(PUB / "specialty" / "igakubu-shiritsu" / "index.html", hub_anchor, hub_items):
        changed.append("igakubu-shiritsu")
    if wire_hub(PUB / "specialty" / "igakubu-juku" / "index.html", hub_anchor, hub_items):
        changed.append("igakubu-juku")
    print("hubs updated:", changed)

    sib_items = [(c["slug"], c["full"] + "対策") for c in CONFIGS]
    sib_changed = []
    for slug in ("toho-igaku", "hyogo-ika", "osaka-ika-yakka", "kansai-ika", "iwate-ika", "saitama-ika"):
        if wire_sibling_page(PUB / "specialty" / slug / "index.html", sib_items):
            sib_changed.append(slug)
    print("sibling pages updated:", sib_changed)
    print("created pages:", created)
    return 0


if __name__ == "__main__":
    sys.exit(main())
