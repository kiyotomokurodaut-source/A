#!/usr/bin/env python3
"""r501: 私立医学部の専用ページ新規作成（東邦・兵庫医科・大阪医科薬科）。

帝京大学医学部ページ（/specialty/teikyo-igaku/）を雛形に、大学固有の差分
（分析節・FAQ・所在地・地域リンク・出典）を差し替えて3ページを生成する。
数値は入試マップ・データセット（anaba-dataset.csv）の検証済み値のみ。
冪等：既存ディレクトリがあるページ、既存リンクがあるハブはスキップする。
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
        "slug": "toho-igaku",
        "name": "東邦大学",
        "full": "東邦大学医学部",
        "pref": "東京都",
        "region_word": "首都圏",
        "pref_page": "/specialty/tokyo/",
        "pref_label": "東京都の大学受験対策",
        "region_page": "/specialty/kanto-chiho/",
        "region_label": "関東地方の大学受験対策",
        "official": "https://www.toho-u.ac.jp/",
        "source_label": "東邦大学公式「医学部入試結果」",
        "source_url": "https://www.toho-u.ac.jp/info_exam/test_result/med_result.html",
        "campus_answer": "東邦大学医学部は東京都に置かれています。学年ごとの学ぶ場所（キャンパス）は最新の大学案内と公式サイトで確認してください。",
        "heigan_q": "東邦大学医学部と首都圏の他の私立医学部を併願できますか？",
        "analysis_intro": (
            "東邦大学は、医学部の入試結果を公式に公表しています。このページでは医学部医学科の一般入試の値を扱います。"
            "合格最低点401.5点は、一次試験450点に基礎学力50点と面接50点を加えた550点満点の最終判定の値で、一次試験だけの通過ラインではない点に注意してください。"
            "一次試験日に受験する科目は数学・英語・理科2科目・基礎学力の5つで、一次の合否判定は基礎学力を除く450点で行われます。"
        ),
        "analysis_caption": "東邦大学 医学部医学科 一般入試の合格最低点（2026年度・公式公表値、最終判定の値）",
        "analysis_row": ("医学部 医学科（一般入試）", "550", "401.5", "73.0%"),
        "analysis_reading_h": "読み方：401.5点（73.0%）は面接まで含めた最終判定のライン。一次の物差しと分けて読む",
        "analysis_reading": (
            "一般入試の合格最低点は401.5点（満点550点）で、率は73.0%です。ただしこの550点には面接50点と基礎学力50点が含まれます。"
            "一次試験の合否は基礎学力を除く450点で判定されるため、学科の得点計画は450点の物差しで立て、最終判定の最低点は「面接まで含めてこの水準」という目安として読んでください。"
            "志願者2,912人に対して合格者は102人で、実質倍率は28.55倍（志願者÷合格者の計算値）です。目標は最低点ちょうどではなく、少し上に置いてください。"
        ),
        "analysis_priorities": [
            "最終判定の最低点401.5点（550点満点）を把握し、目標はその少し上に置く",
            "一次の合否判定は450点（数学・英語・理科2科目）で行われるため、学科の得点計画は450点満点で科目ごとに立てる",
            "基礎学力と面接も最終判定に含まれるため、学力試験の演習と並行して早めに準備する",
        ],
        "analysis_faqs": [
            (
                "東邦大学医学部の合格最低点はどのくらいですか？",
                "公式公表値では、2026年度一般入試の合格最低点は401.5点（満点550点、73.0%）です。この値は一次試験450点・基礎学力50点・面接50点を合わせた最終判定の最低点で、一次試験だけの通過ラインではありません。",
            ),
            (
                "東邦大学医学部の一次試験の科目構成はどうなっていますか？",
                "一次試験日に受験する科目は数学・英語・理科2科目・基礎学力の5つです。一次の合否判定は基礎学力を除く450点で行われ、最終判定は一次450点＋基礎学力50点＋面接50点の550点満点です（東邦大学公式「医学部入試結果」による）。",
            ),
            (
                "東邦大学医学部の倍率はどのくらいですか？",
                "公式公表値では、2026年度一般入試の志願者は2,912人、合格者は102人で、実質倍率は28.55倍（志願者÷合格者の計算値）です。年度で変わるため、出願年度の公式発表で確認してください。",
            ),
        ],
    },
    {
        "slug": "hyogo-ika",
        "name": "兵庫医科大学",
        "full": "兵庫医科大学医学部",
        "pref": "兵庫県",
        "region_word": "関西",
        "pref_page": "/specialty/hyogo/",
        "pref_label": "兵庫県の大学受験対策",
        "region_page": "/specialty/kinki-chiho/",
        "region_label": "近畿地方の大学受験対策",
        "official": "https://www.hyo-med.ac.jp/",
        "source_label": "兵庫医科大学公式「2026年度入試（医学部）」統計",
        "source_url": "https://www.hyo-med.ac.jp/admission/outline/statistics/nishinomiya_2026/",
        "campus_answer": "兵庫医科大学医学部は兵庫県に置かれています。学年ごとの学ぶ場所（キャンパス）は最新の大学案内と公式サイトで確認してください。",
        "heigan_q": "兵庫医科大学医学部と関西の他の私立医学部を併願できますか？",
        "analysis_intro": (
            "兵庫医科大学は、入試統計を公式に公表しています。このページでは医学部医学科の一般選抜A（4科目型）の値を扱います。"
            "合格最低点417.5点は正規合格者の最低点で、満点630点には学科試験に加えて小論文50点と調査書・個人面接80点が含まれる総合点です。"
            "一次の学科試験だけの点ではない点に注意してください。"
        ),
        "analysis_caption": "兵庫医科大学 医学部医学科 一般選抜A（4科目型）の正規合格者最低点（2026年度・公式公表値）",
        "analysis_row": ("医学部 医学科（一般選抜A・4科目型）", "630", "417.5", "66.3%"),
        "analysis_reading_h": "読み方：417.5点（66.3%）は小論文・面接まで含む総合点のライン",
        "analysis_reading": (
            "一般選抜A（4科目型）の正規合格者最低点は417.5点（満点630点）で、率は66.3%です。"
            "満点の内訳は外国語150点・理科200点・数学150点・小論文50点・調査書個人面接80点で、学科以外の要素が130点分を占めます。"
            "率だけを見ると低く見えますが、学科中心の大学とは物差しが違うため単純に比べることはできません。"
            "志願者2,290人に対して正規合格者は155人（繰上を含む合格者数は192人）で、実質倍率は14.77倍（志願者÷正規合格者の計算値）です。目標は最低点ちょうどではなく、少し上に置いてください。"
        ),
        "analysis_priorities": [
            "正規合格者最低点417.5点（630点満点）を把握し、目標はその少し上に置く",
            "学科500点（外国語・数学・理科2科目）の得点計画と、小論文・面接の準備を分けて立てる",
            "調査書・個人面接も配点に含まれるため、出願書類と面接の準備を直前に残さない",
        ],
        "analysis_faqs": [
            (
                "兵庫医科大学医学部の合格最低点はどのくらいですか？",
                "公式公表値では、2026年度一般選抜A（4科目型）の正規合格者最低点は417.5点（満点630点、66.3%）です。満点には小論文50点と調査書・個人面接80点が含まれる総合点のため、学科試験だけの点数ではありません。",
            ),
            (
                "兵庫医科大学医学部の630点満点の内訳はどうなっていますか？",
                "公式統計によると、外国語150点・理科200点・数学150点・小論文50点・調査書個人面接80点の合計630点です。学科以外の要素も含まれるため、最低点率は学科中心の大学と単純に比べられません。",
            ),
            (
                "兵庫医科大学医学部の合格者数には繰上合格が含まれますか？",
                "このページで扱う最低点は正規合格者155人の値です。繰上を含む合格者数は192人と公表されています（兵庫医科大学公式「2026年度入試（医学部）」統計による）。",
            ),
        ],
    },
    {
        "slug": "osaka-ika-yakka",
        "name": "大阪医科薬科大学",
        "full": "大阪医科薬科大学医学部",
        "pref": "大阪府",
        "region_word": "関西",
        "pref_page": "/specialty/osaka/",
        "pref_label": "大阪府の大学受験対策",
        "region_page": "/specialty/kinki-chiho/",
        "region_label": "近畿地方の大学受験対策",
        "official": "https://www.ompu.ac.jp/",
        "source_label": "大阪医科薬科大学公式「令和8（2026）年度 医学部入学試験結果」",
        "source_url": "https://www.ompu.ac.jp/admission/undergraduate/medical/afif3u000000fswh-att/afif3u000000fsyl.pdf",
        "campus_answer": "大阪医科薬科大学医学部は大阪府に置かれています。学年ごとの学ぶ場所（キャンパス）は最新の大学案内と公式サイトで確認してください。",
        "heigan_q": "大阪医科薬科大学医学部と関西の他の私立医学部を併願できますか？",
        "analysis_intro": (
            "大阪医科薬科大学は、医学部入学試験結果を公式に公表しています。このページでは医学部医学科の一般選抜（前期）の値を扱います。"
            "合格最低点287点は正規合格者の最低点で、1次試験合格者最低点も同点と公表されています。"
            "一次は英語100点・数学100点・理科200点の計400点満点です。"
        ),
        "analysis_caption": "大阪医科薬科大学 医学部医学科 一般選抜（前期）の正規合格者最低点（2026年度・公式公表値）",
        "analysis_row": ("医学部 医学科（一般選抜・前期）", "400", "287", "71.8%"),
        "analysis_reading_h": "読み方：287点（71.8%）は理科200点の比重が大きい400点満点のライン",
        "analysis_reading": (
            "一般選抜（前期）の正規合格者最低点は287点（満点400点）で、率は71.8%です。"
            "一次の配点は英語100点・数学100点・理科200点で、理科2科目が満点の半分を占めます。"
            "志願者1,888人に対して正規合格者は155人（繰上合格者44人を除く）で、実質倍率は12.18倍（志願者÷正規合格者の計算値）です。目標は最低点ちょうどではなく、少し上に置いてください。"
        ),
        "analysis_priorities": [
            "正規合格者最低点287点（400点満点）を把握し、目標はその少し上に置く",
            "理科2科目で200点と比重が大きいため、理科の演習時間を週の計画に先に置く",
            "英語・数学も各100点あるため、理科に寄せすぎて合計点が伸びない進め方になっていないか面談で確認する",
        ],
        "analysis_faqs": [
            (
                "大阪医科薬科大学医学部の合格最低点はどのくらいですか？",
                "公式公表値では、2026年度一般選抜（前期）の正規合格者最低点は287点（満点400点、71.8%）です。1次試験合格者最低点も同点と公表されています。",
            ),
            (
                "大阪医科薬科大学医学部の一次試験の配点はどうなっていますか？",
                "公式発表によると、一次は英語100点・数学100点・理科200点の計400点です。理科は2科目で200点と、満点の半分を占める比重の大きい構成です。",
            ),
            (
                "大阪医科薬科大学医学部の合格者数には繰上合格が含まれますか？",
                "このページで扱う最低点は正規合格者155人の値で、繰上合格者44人は含まれていません（大阪医科薬科大学公式「令和8（2026）年度 医学部入学試験結果」による）。",
            ),
        ],
    },
]

ALL_NEW = [(c["slug"], c["full"] + "対策") for c in CONFIGS]


def must_replace(text: str, old: str, new: str, label: str) -> str:
    if old not in text:
        raise SystemExit(f"[r501] replacement target not found: {label}: {old[:60]}")
    return text.replace(old, new)


def base_faqs() -> list[tuple[str, str]]:
    """帝京ページのJSON-LDからFAQを取り出す。"""
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', TEMPLATE, re.S)
    graph = json.loads(m.group(1))["@graph"]
    for node in graph:
        if node.get("@type") == "FAQPage":
            return [(q["name"], q["acceptedAnswer"]["text"]) for q in node["mainEntity"]]
    raise SystemExit("[r501] FAQPage node not found in template")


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
    return f"""<section id="r501-analysis-{cfg['slug']}"><h2>{cfg['full']}の入試分析：合格最低点の見方（2026年度）</h2>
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
<p><small>出典：{cfg['source_label']}（<a href="{cfg['source_url']}">公式ページ</a>）。最低点率は最低点÷満点の計算値です。配点・科目・日程は年度で変わるため、出願年度の募集要項で必ず確認してください。</small></p>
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

    # 大学固有の本文差し替え（雛形の帝京固有テキストを対象にするものは全体置換より先）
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
    assert n == 1, "r371a faculty bullet"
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
    # 6. タイトル（「○○大学医学部対策なら黒田塾」の型）
    html = must_replace(
        html,
        "帝京大学医学部対策（ていきょうだい・面接）｜東大卒の塾長｜黒田塾",
        f"{cfg['full']}対策なら黒田塾",
        "title",
    )

    # 7. 全体置換（URL・公式サイト・大学名・日付）
    html = html.replace("teikyo-igaku", cfg["slug"])
    html = html.replace("https://www.teikyo-u.ac.jp/", cfg["official"])
    html = html.replace("帝京大学医学部", cfg["full"])
    html = html.replace("帝京大学", cfg["name"])
    html = html.replace("2026-12-20", TODAY).replace("2026-12-23", TODAY)
    html = html.replace("2026年12月20日", TODAY_JP).replace("2026年12月23日", TODAY_JP)

    # 出典節への追加（公式URL・大学名の置換が済んだ状態で）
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

    # 節ごとの差し替え（全体置換の後に行い、挿入コンテンツが置換で壊れないようにする）
    # 分析節（帝京の r497 節。全体置換で id のスラッグ部分は自校のものに変わっている）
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
        raise SystemExit(f"[r501] hub anchor not found in {path}: {anchor[:60]}")
    text = text.replace(anchor, anchor + add, 1)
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
    changed = []
    if wire_hub(
        PUB / "specialty" / "igakubu-shiritsu" / "index.html",
        '<li><a href="/specialty/showa-igaku/">昭和医科大学医学部 対策</a></li>',
        hub_items,
    ):
        changed.append("igakubu-shiritsu")
    if wire_hub(
        PUB / "specialty" / "igakubu-juku" / "index.html",
        '<li><a href="/specialty/kitasato-igaku/">北里大学医学部 対策</a></li>',
        hub_items,
    ):
        changed.append("igakubu-juku")
    print("hubs updated:", changed)
    print("created pages:", created)
    return 0


if __name__ == "__main__":
    sys.exit(main())
