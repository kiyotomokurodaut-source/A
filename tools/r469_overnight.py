#!/usr/bin/env python3
"""r469 (overnight 2026-12-25 cycle 4): 東大・阪大・九大FAQに合格最低点Q&A追加＋旧帝大ハブへ分析リンク節新設。冪等。

案1: 分析節があるのにFAQに最低点の受けが無い残り3校（東大・阪大・九大）のFAQ追加（可視＋JSON-LD一致）。
     数値は各ページの分析節に既掲載の公式公表値のみ。
     東大: 550点満点、文系57.5〜60.1%・理系55.2〜62.9%（東京大学公式「令和9年度入学者募集要項」別紙）
     阪大: 外国語学部364.62/735・49.6%、医学科1,532/2,000・76.6%（大阪大学公式「令和8年度一般選抜入試成績（合格者）結果一覧表」）
     九大: 前期44.6〜72.7%、文学部509.75/775・65.8%、後期文学部74.0%（九州大学公式「令和8年度入試状況表（一般選抜）」）
案2: 旧帝大ハブ /specialty/kyutei/ に7校の合格最低点分析へのリンク節を新設（ハブの分析リンクは実測0件だった）。
案3: facts Q&A は tools/r469_facts_qa.json ＋ build.py の _r469_qa() で facts.json / llms-full.txt へ反映（本スクリプトの対象外）。
"""
import json as _json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

FAQS = [
    {
        "file": "specialty/todai/index.html",
        "h2": "<h2>よくある質問</h2>",
        "first_q": "東京大学に強い塾はどこですか？",
        "q": "東京大学の合格最低点はどれくらいですか？",
        "a": ("2026年度の一般選抜・前期日程では、550点満点（共通テスト換算110点＋二次試験440点）で、文科一類325.01点（59.1%）、文科二類330.47点（60.1%）、"
              "文科三類316.32点（57.5%）、理科一類303.39点（55.2%）、理科二類305点（55.5%）、理科三類346.09点（62.9%）でした。"
              "いずれも東京大学が公式に公表している値です。文系3科類は57.5〜60.1%に収まるため、科類選びを最低点の低さで決めるほどの差はありません。"
              "目標は最低点そのものではなく、その少し上に置くのが安全です。"),
    },
    {
        "file": "specialty/osaka/index.html",
        "h2": '<section id="faq"><h2>大阪大学対策についてよくある質問</h2>',
        "first_q": "大阪大学に後期日程はありますか？",
        "q": "大阪大学の合格最低点はどれくらいですか？",
        "a": ("2026年度の一般選抜では、外国語学部（25専攻計）が364.62点（735点満点・49.6%）、医学部医学科が1,532点（2,000点満点・76.6%）でした。"
              "いずれも大阪大学公式「令和8年度一般選抜入試成績（合格者）結果一覧表」の公表値です。"
              "同じ大学の中でも27ポイントの開きがあるため、志望学部・専攻の数値を出願前に確認してください。"
              "外国語学部は専攻ごとに最低点が動くため、志望する専攻言語の行で見るのが正確です。"),
    },
    {
        "file": "specialty/kyushu-dai/index.html",
        "h2": '<section id="faq"><h2>九州大学の対策についてよくある質問</h2>',
        "first_q": "九州大学の文系学部の二次試験だけを頼めますか？",
        "q": "九州大学の合格最低点はどれくらいですか？",
        "a": ("2026年度の一般選抜・前期日程では、最低点率は44.6%（医学部保健学科・検査技術科学専攻）から72.7%（医学部医学科・853.75点／1,175点満点）まで開いており、"
              "文学部は509.75点（775点満点・65.8%）でした。後期日程は文学部が74.0%と前期を上回ります。"
              "いずれも九州大学公式「令和8年度入試状況表（一般選抜）」の公表値です。"
              "「九大は一律に高い」という物差しは使えないため、目標点は志望学部の行で決めてください。"),
    },
]


def add_faq(spec):
    p = PUB / spec["file"]
    s = p.read_text(encoding="utf-8")
    changed = 0
    if f'<summary>{spec["q"]}</summary>' not in s:
        assert spec["h2"] in s, f'{spec["file"]}: faq h2 anchor not found'
        details = f'<details class="answer-box"><summary>{spec["q"]}</summary><p>{spec["a"]}</p></details>'
        s = s.replace(spec["h2"], spec["h2"] + details, 1)
        changed += 1
        print(f'{spec["file"]}: inserted visible FAQ')
    if f'"name":"{spec["q"]}"' not in s:
        first = f'"name":"{spec["first_q"]}"'
        assert first in s, f'{spec["file"]}: JSON-LD first question not found'
        entry = ('{"@type":"Question","name":' + _json.dumps(spec["q"], ensure_ascii=False) +
                 ',"acceptedAnswer":{"@type":"Answer","text":' + _json.dumps(spec["a"], ensure_ascii=False) + '}},')
        s = s.replace('{"@type":"Question",' + first, entry + '{"@type":"Question",' + first, 1)
        changed += 1
        print(f'{spec["file"]}: inserted JSON-LD FAQ')
    if changed:
        p.write_text(s, encoding="utf-8")
    return changed


HUB_SEC = """
<section id="r469-kyutei-analysis-links"><h2>旧帝大7校の合格最低点の見方（公式公表値）</h2>
<p>旧帝大の目標点は、各大学が公式に公表している合格最低点と配点から置くのが先です。同じ大学でも学部・学科で最低点率は大きく違い、東北大学だけは合格最低点を公式に公表していません。下の各校の分析で、志望校の数字を確認してください。</p>
<ul>
<li><a href="/specialty/todai/#r465-analysis-todai">東京大学の入試分析：合格最低点の見方（2026年度）</a>｜6科類とも550点満点で、文系57.5〜60.1%・理系55.2〜62.9%</li>
<li><a href="/specialty/kyodai/#r466-analysis-kyodai">京都大学の入試分析：合格最低点の見方（2026年度）</a>｜医学科68.8%と人間健康科学科50.6%で、同じ学部でも学科で違う</li>
<li><a href="/specialty/osaka/#r461-analysis-osaka">大阪大学の入試分析：合格最低点の見方（2026年度）</a>｜外国語学部と医学部医学科の公式値から読む</li>
<li><a href="/specialty/hokudai/#r461-analysis-hokudai">北海道大学の入試分析：合格最低点の見方（2026年度）</a>｜文学部74.0%・医学科81.5%など公式公表値</li>
<li><a href="/specialty/nagoya/#r465-analysis-nagoya">名古屋大学の入試分析：合格最低点の見方（2026年度）</a>｜文学部67.5%・医学科74.8%</li>
<li><a href="/specialty/kyushu-dai/#r461-analysis-kyushu">九州大学の入試分析：合格最低点（2026年度）</a>｜前期28区分＋後期5区分の公式公表値</li>
<li><a href="/specialty/tohoku/#r465-analysis-tohoku">東北大学の入試分析：合格最低点は公式に公表されていません</a>｜推計を使わず、配点と過去問で目標を置く手順</li>
</ul>
""" + CTA.format(lead="志望校の最低点と配点を並べたうえで、目標点の置き方に迷っている旧帝大志望の方へ。大手より、親身に寄り添う個人塾として、代表が直接答案と計画を見ます。") + """
</section>
"""


def add_section(rel, sec_id, section):
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    if sec_id in s:
        print(f"{rel}: already present, skip")
        return 0
    anchor = '<section id="faq">'
    assert s.count(anchor) == 1, f"{rel}: faq anchor count = {s.count(anchor)}"
    s = s.replace(anchor, section.lstrip("\n") + anchor, 1)
    p.write_text(s, encoding="utf-8")
    print(f"{rel}: inserted {sec_id}")
    return 1


if __name__ == "__main__":
    total = 0
    for spec in FAQS:
        total += add_faq(spec)
    total += add_section("specialty/kyutei/index.html", "r469-kyutei-analysis-links", HUB_SEC)
    print("total changes:", total)
