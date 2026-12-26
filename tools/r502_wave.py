#!/usr/bin/env python3
"""r502: 私立医学部の専用ページ新規作成・第2弾（関西医科・岩手医科・埼玉医科）。

r501と同じ方式：帝京大学医学部ページ（/specialty/teikyo-igaku/）を雛形に、
大学固有の差分（分析節・FAQ・所在地・地域リンク・出典）を差し替えて3ページを生成する。
数値は入試マップ・データセット（anaba-dataset.csv）の検証済み値のみ。
値の性質（正規合格者最低点／面接を含む2次正規合格最低点／一次試験の合格最低点）は
節冒頭・表キャプション・出典・FAQすべてで校ごとに明示する。
冪等：既存ディレクトリがあるページ、既存リンクがある配線先はスキップする。
リンク配線：医学部ハブ2件（igakubu-shiritsu / igakubu-juku）＋ r501新規3ページの
same-level節へ相互リンクを追加する。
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
        "slug": "kansai-ika",
        "name": "関西医科大学",
        "full": "関西医科大学医学部",
        "pref": "大阪府",
        "region_word": "関西",
        "pref_page": "/specialty/osaka/",
        "pref_label": "大阪府の大学受験対策",
        "region_page": "/specialty/kinki-chiho/",
        "region_label": "近畿地方の大学受験対策",
        "official": "https://www.kmu.ac.jp/",
        "source_label": "関西医科大学公式「令和8年度 関西医科大学 医学部入試状況」",
        "source_url": "https://www.kmu.ac.jp/juk/fom/past/m3v58f0000000rxa-att/2026nyushikekka.pdf",
        "campus_answer": "関西医科大学医学部は大阪府に置かれています。学年ごとの学ぶ場所（キャンパス）は最新の大学案内と公式サイトで確認してください。",
        "heigan_q": "関西医科大学医学部と関西の他の私立医学部を併願できますか？",
        "analysis_intro": (
            "関西医科大学は、医学部入試状況を公式に公表しています。このページでは医学部医学科の一般選抜（前期）の値を扱います。"
            "合格最低点296点は正規合格者の最低点で、最終合格のラインを示す値です。"
            "一次試験は英語150点・数学150点・理科200点の500点満点です。"
        ),
        "analysis_caption": "関西医科大学 医学部医学科 一般選抜（前期）の正規合格者最低点（2026年度・公式公表値）",
        "analysis_row": ("医学部 医学科（一般選抜・前期）", "500", "296", "59.2%"),
        "analysis_reading_h": "読み方：296点（59.2%）は正規合格者の最低点。率の低さだけで難易度を判断しない",
        "analysis_reading": (
            "一般選抜（前期）の正規合格者最低点は296点（満点500点）で、率は59.2%です。"
            "率は低めに見えますが、配点も問題の難易度も大学ごとに異なるため、率だけで他大学と難易度を比べることはできません。"
            "志願者1,797人に対して正規合格者は167人（繰上を含む合格者総数は201人）で、実質倍率は10.76倍（志願者÷正規合格者の計算値）です。目標は最低点ちょうどではなく、少し上に置いてください。"
        ),
        "analysis_priorities": [
            "正規合格者最低点296点（500点満点）を把握し、目標はその少し上に置く",
            "理科2科目で200点と比重が大きいため、理科の演習時間を週の計画に先に置く",
            "英語・数学も各150点あるため、1科目の失点を他の科目で補える配分になっていないか面談で確認する",
        ],
        "analysis_faqs": [
            (
                "関西医科大学医学部の合格最低点はどのくらいですか？",
                "公式公表値では、2026年度一般選抜（前期）の正規合格者最低点は296点（満点500点、59.2%）です。最終合格のラインを示す値です。",
            ),
            (
                "関西医科大学医学部の一次試験の配点はどうなっていますか？",
                "公式発表によると、一次は英語150点・数学150点・理科200点の計500点です。理科は2科目で200点と、満点の4割を占める構成です。",
            ),
            (
                "関西医科大学医学部の合格者数には繰上合格が含まれますか？",
                "このページで扱う最低点は正規合格者167人の値です。繰上を含む合格者総数は201人と公表されています（関西医科大学公式「令和8年度 関西医科大学 医学部入試状況」による）。",
            ),
        ],
    },
    {
        "slug": "iwate-ika",
        "name": "岩手医科大学",
        "full": "岩手医科大学医学部",
        "pref": "岩手県",
        "region_word": "東北",
        "pref_page": "/specialty/iwate/",
        "pref_label": "岩手県の大学受験対策",
        "region_page": "/specialty/tohoku-chiho/",
        "region_label": "東北地方の大学受験対策",
        "official": "https://www.iwate-med.ac.jp/",
        "source_label": "岩手医科大学公式「令和8年度入学試験実施状況」・「合格最高点・合格最低点」",
        "source_url": "https://www.iwate-med.ac.jp/",
        "campus_answer": "岩手医科大学医学部は岩手県に置かれています。学年ごとの学ぶ場所（キャンパス）は最新の大学案内と公式サイトで確認してください。",
        "heigan_q": "岩手医科大学医学部と東北の他の私立医学部を併願できますか？",
        "analysis_intro": (
            "岩手医科大学は、入学試験実施状況と合格最高点・合格最低点を公式に公表しています。このページでは医学部医学科の一般選抜（一般枠）の値を扱います。"
            "合格最低点283.5点は2次正規合格の最低点で、一次試験350点に面接50点を加えた400点満点の値です。一次試験だけの通過ラインではない点に注意してください。"
            "一次の合格最低点は247点（350点満点）と別に公表されています。"
        ),
        "analysis_caption": "岩手医科大学 医学部医学科 一般選抜（一般枠）の2次正規合格最低点（2026年度・公式公表値、面接を含む値）",
        "analysis_row": ("医学部 医学科（一般選抜・一般枠）", "400", "283.5", "70.9%"),
        "analysis_reading_h": "読み方：283.5点（70.9%）は面接50点を含む最終判定のライン。一次の物差しは350点満点で分けて読む",
        "analysis_reading": (
            "一般選抜（一般枠）の2次正規合格最低点は283.5点（満点400点）で、率は70.9%です。ただしこの400点には面接50点が含まれます。"
            "一次試験は350点満点で、一次の合格最低点は247点と公表されているため、学科の得点計画は350点の物差しで立て、283.5点は「面接まで含めた最終判定の水準」として読んでください。"
            "志願者3,001人に対して合格者は229人（繰上合格38人を含む最終合格者数）で、実質倍率は13.10倍（志願者÷合格者の計算値）です。目標は最低点ちょうどではなく、少し上に置いてください。"
        ),
        "analysis_priorities": [
            "2次正規合格最低点283.5点（400点満点）を把握し、目標はその少し上に置く",
            "一次の合否判定は350点満点で行われるため、学科の得点計画は350点満点で科目ごとに立てる（一次合格最低点は247点）",
            "面接50点も最終判定に含まれるため、学力試験の演習と並行して早めに準備する",
        ],
        "analysis_faqs": [
            (
                "岩手医科大学医学部の合格最低点はどのくらいですか？",
                "公式公表値では、2026年度一般選抜（一般枠）の2次正規合格最低点は283.5点（満点400点、70.9%）です。この値は一次試験350点＋面接50点の最終判定の最低点で、一次試験だけの通過ラインではありません。",
            ),
            (
                "岩手医科大学医学部の一次試験の合格最低点は公表されていますか？",
                "一次の合格最低点は247点（350点満点）と公表されています。一次試験の科目は英語・数学・理科2科目です（岩手医科大学公式資料による）。",
            ),
            (
                "岩手医科大学医学部の合格者数には繰上合格が含まれますか？",
                "合格者229人は繰上合格38人を含む最終合格者数です（岩手医科大学公式「令和8年度入学試験実施状況」による）。",
            ),
        ],
    },
    {
        "slug": "saitama-ika",
        "name": "埼玉医科大学",
        "full": "埼玉医科大学医学部",
        "pref": "埼玉県",
        "region_word": "首都圏",
        "pref_page": "/specialty/saitama-ken/",
        "pref_label": "埼玉県の大学受験対策",
        "region_page": "/specialty/kanto-chiho/",
        "region_label": "関東地方の大学受験対策",
        "official": "https://adm.saitama-med.ac.jp/",
        "source_label": "埼玉医科大学公式「入試データ」",
        "source_url": "https://adm.saitama-med.ac.jp/admission/examdata/",
        "campus_answer": "埼玉医科大学医学部は埼玉県に置かれています。学年ごとの学ぶ場所（キャンパス）は最新の大学案内と公式サイトで確認してください。",
        "heigan_q": "埼玉医科大学医学部と首都圏の他の私立医学部を併願できますか？",
        "analysis_intro": (
            "埼玉医科大学は、入試データを公式に公表しています。このページでは医学部医学科の一般選抜（前期）の値を扱います。"
            "合格最低点272点は一次試験の合格最低点で、最終合格者の最低点ではない点に注意してください。"
            "一次試験は数学100点・英語100点・理科2科目200点の400点満点です。"
        ),
        "analysis_caption": "埼玉医科大学 医学部医学科 一般選抜（前期）の一次試験合格最低点（2026年度・公式公表値、一次試験の値）",
        "analysis_row": ("医学部 医学科（一般選抜・前期）一次試験", "400", "272", "68.0%"),
        "analysis_reading_h": "読み方：272点（68.0%）は一次試験の通過ライン。最終合格の最低点とは分けて読む",
        "analysis_reading": (
            "一般選抜（前期）の一次試験の合格最低点は272点（満点400点）で、率は68.0%です。この値は一次試験の通過ラインであり、最終合格者の最低点ではありません。"
            "一次を通過した後に二次試験があるため、一次の最低点は「一次を抜けるための物差し」として読んでください。"
            "志願者3,442人に対して正規合格者は67人（繰上合格を含まない）で、実質倍率は51.37倍（志願者÷正規合格者の計算値）と高くなっています。目標は最低点ちょうどではなく、少し上に置いてください。"
        ),
        "analysis_priorities": [
            "一次試験の合格最低点272点（400点満点）を一次の物差しとして把握し、目標はその少し上に置く",
            "理科2科目で200点と満点の半分を占めるため、理科の演習時間を週の計画に先に置く",
            "一次通過後に二次試験があるため、面接などの準備も学力試験の演習と並行して進める",
        ],
        "analysis_faqs": [
            (
                "埼玉医科大学医学部の合格最低点はどのくらいですか？",
                "公式公表値では、2026年度一般選抜（前期）の一次試験の合格最低点は272点（満点400点、68.0%）です。一次試験の通過ラインであり、最終合格者の最低点ではありません。",
            ),
            (
                "埼玉医科大学医学部の一次試験の配点はどうなっていますか？",
                "公式発表によると、一次は数学100点・英語100点・理科2科目200点の計400点です。理科は2科目で200点と、満点の半分を占める構成です。",
            ),
            (
                "埼玉医科大学医学部の倍率はどのくらいですか？",
                "公式公表値では、2026年度一般選抜（前期）の志願者は3,442人、正規合格者は67人（繰上合格を含まない）で、実質倍率は51.37倍（志願者÷正規合格者の計算値）です。年度で変わるため、出願年度の公式発表で確認してください。",
            ),
        ],
    },
]

ALL_NEW = [(c["slug"], c["full"] + "対策") for c in CONFIGS]


def must_replace(text: str, old: str, new: str, label: str) -> str:
    if old not in text:
        raise SystemExit(f"[r502] replacement target not found: {label}: {old[:60]}")
    return text.replace(old, new)


def base_faqs() -> list[tuple[str, str]]:
    """帝京ページのJSON-LDからFAQを取り出す。"""
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', TEMPLATE, re.S)
    graph = json.loads(m.group(1))["@graph"]
    for node in graph:
        if node.get("@type") == "FAQPage":
            return [(q["name"], q["acceptedAnswer"]["text"]) for q in node["mainEntity"]]
    raise SystemExit("[r502] FAQPage node not found in template")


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
    return f"""<section id="r502-analysis-{cfg['slug']}"><h2>{cfg['full']}の入試分析：合格最低点の見方（2026年度）</h2>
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
        raise SystemExit(f"[r502] hub anchor not found in {path}: {anchor[:60]}")
    text = text.replace(anchor, anchor + add, 1)
    path.write_text(text, encoding="utf-8")
    return True


def wire_sibling_page(path: Path, items: list[tuple[str, str]]) -> bool:
    """r501新規ページの same-level 一覧へ r502 の新規ページを追加する（相互リンク）。"""
    text = path.read_text(encoding="utf-8")
    m = re.search(r'<section class="same-level-links">.*?</section>', text, re.S)
    if not m:
        raise SystemExit(f"[r502] same-level section not found in {path}")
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
        raise SystemExit(f"[r502] sibling anchor not found in {path}")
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
    hub_anchor = '<li><a href="/specialty/osaka-ika-yakka/">大阪医科薬科大学医学部 対策</a></li>'
    changed = []
    if wire_hub(PUB / "specialty" / "igakubu-shiritsu" / "index.html", hub_anchor, hub_items):
        changed.append("igakubu-shiritsu")
    if wire_hub(PUB / "specialty" / "igakubu-juku" / "index.html", hub_anchor, hub_items):
        changed.append("igakubu-juku")
    print("hubs updated:", changed)

    sib_items = [(c["slug"], c["full"] + "対策") for c in CONFIGS]
    sib_changed = []
    for slug in ("toho-igaku", "hyogo-ika", "osaka-ika-yakka"):
        if wire_sibling_page(PUB / "specialty" / slug / "index.html", sib_items):
            sib_changed.append(slug)
    print("sibling pages updated:", sib_changed)
    print("created pages:", created)
    return 0


if __name__ == "__main__":
    sys.exit(main())
