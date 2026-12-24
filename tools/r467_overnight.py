#!/usr/bin/env python3
"""r467 (overnight 2026-12-25 cycle 3): 東北大・名大FAQに合格最低点Q&A追加＋二次直前/切替ガイド→旧帝大科目リンク＋ボーダーガイド→旧帝大分析リンク。冪等。

案1: 東北大（公式未公表の明記）・名大（公式実数 文学部1,450.8/2,150・67.5%、医学科2,058/2,750・74.8%）のFAQ追加（可視＋JSON-LD一致）。
案2: nijishiken-final-stage / kyotsu-after-switch から旧帝大科目4ページへ文脈リンク節を新設。
案3: kyotsu-border-todokanai から旧帝大7校の合格最低点分析節へ文脈リンク節を新設。
"""
import json as _json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

FAQS = [
    {
        "file": "specialty/tohoku/index.html",
        "h2": '<section id="faq"><h2>東北大学対策についてよくある質問</h2>',
        "first_q": "東北大学の2027年度・前期日程は、どんな募集人員と配点ですか？",
        "q": "東北大学の合格最低点はどれくらいですか？",
        "a": ("東北大学は、一般選抜の合格最低点を公式には公表していません。そのため、このページでも合格最低点の数値は載せていません。"
              "予備校や攻略サイトに載る数値は大学の公式値ではない転載や推計が混ざるため、目標点の根拠には使わないでください。"
              "代わりに、志望学部の配点表で共通テストと個別学力試験の比率を確認し、過去問の科目別得点で目標を置くのが確実です。"
              "なお、試験成績の通知を希望した場合は、総合成績と順位（合格者のみ）などが示されます。"),
    },
    {
        "file": "specialty/nagoya/index.html",
        "h2": '<section id="faq"><h2>名古屋大学対策についてよくある質問</h2>',
        "first_q": "名古屋大学の前期日程は、どんな募集人員と配点ですか？",
        "q": "名古屋大学の合格最低点はどれくらいですか？",
        "a": ("2026年度の一般選抜・前期日程では、文学部が1,450.8点（2,150点満点・67.5%）、医学部医学科が2,058点（2,750点満点・74.8%）で、"
              "いずれも名古屋大学が公式に公表している値です。同じ大学でも学部で満点も最低点率も大きく違うため、他の学部の最低点は公式の合格者得点一覧で学部ごとに確認してください。"
              "目標は最低点そのものではなく、合格者平均点も見てその少し上に置くのが安全です。"),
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


SUBJECT_LINKS = """
<section id="r467-kyutei-subjects"><h2>旧帝大の二次直前：科目別の最終調整へ</h2>
<p>{lead}</p>
<ul>
<li><a href="/specialty/kyutei-eigo/">旧帝大英語の参考書ルート｜二次記述への接続</a>｜長文・英作文を二次形式の答案に仕上げる進め方</li>
<li><a href="/specialty/kyutei-kokugo/">旧帝大国語の方式｜学部で違う二次国語の比重</a>｜記述国語の配点が高い学部ほど、直前の優先順位が変わる</li>
<li><a href="/specialty/kyutei-sugaku/">旧帝大数学の過去問対策｜方針と部分点の取り方</a>｜完答に届かない大問で部分点を積む設計</li>
<li><a href="/specialty/kyutei-shoronbun/">旧帝大小論文の過去問対策｜後期・推薦の資料論述</a>｜後期日程や推薦で小論文が残る場合の最終調整</li>
</ul>
""" + CTA.format(lead="志望校の配点に合わせた直前の優先順位で迷っている旧帝大志望の方へ。大手より、親身に寄り添う個人塾として、代表が直接答案と計画を見ます。") + """
</section>
"""

SUBJECT_PAGES = {
    "study-guides/nijishiken-final-stage/index.html":
        "二次試験の直前期は、新しい教材に手を広げる時期ではなく、志望校の形式に合わせて科目ごとの答案を仕上げる時期です。旧帝大を目指す場合は、科目別に下の進め方で最終調整の軸を確認してください。",
    "study-guides/kyotsu-after-switch/index.html":
        "共通テストが終わったら、自己採点の結果をもとに二次試験の科目へ気持ちと時間配分を切り替えます。旧帝大を目指す場合は、科目別に下の進め方で、残り期間の配分を決めてください。",
}

ANALYSIS_SEC = """
<section id="r467-kyutei-analysis-links"><h2>旧帝大志望でボーダーに届かないとき：各校の合格最低点の見方へ</h2>
<p>共通テストの自己採点が志望校のボーダーに届かなくても、共通テストと二次の配点比率によっては、総点で届く設計が残る場合があります。判断の根拠は各校が公式に公表している合格最低点と配点です。下の各校の分析で、志望校の数字を先に確認してください。東北大学だけは合格最低点を公式に公表していないため、推計ではなく配点と過去問得点で目標を置く手順をまとめています。</p>
<ul>
<li><a href="/specialty/todai/#r465-analysis-todai">東京大学の入試分析：合格最低点の見方（2026年度）</a>｜6科類とも550点満点で、文系57.5〜60.1%・理系55.2〜62.9%</li>
<li><a href="/specialty/kyodai/#r466-analysis-kyodai">京都大学の入試分析：合格最低点の見方（2026年度）</a>｜医学科68.8%と人間健康科学科50.6%で、同じ学部でも学科で違う</li>
<li><a href="/specialty/osaka/#r461-analysis-osaka">大阪大学の入試分析：合格最低点の見方（2026年度）</a>｜外国語学部と医学部医学科の公式値から読む</li>
<li><a href="/specialty/hokudai/#r461-analysis-hokudai">北海道大学の入試分析：合格最低点の見方（2026年度）</a>｜文学部74.0%・医学科81.5%など公式公表値</li>
<li><a href="/specialty/nagoya/#r465-analysis-nagoya">名古屋大学の入試分析：合格最低点の見方（2026年度）</a>｜文学部67.5%・医学科74.8%</li>
<li><a href="/specialty/kyushu-dai/#r461-analysis-kyushu">九州大学の入試分析：合格最低点（2026年度）</a>｜前期28区分＋後期5区分の公式公表値</li>
<li><a href="/specialty/tohoku/#r465-analysis-tohoku">東北大学の入試分析：合格最低点は公式に公表されていません</a>｜推計を使わず、配点と過去問で目標を置く手順</li>
</ul>
""" + CTA.format(lead="ボーダーとの差と志望校の配点を並べたうえで、出願先の組み立てに迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接答案と計画を見ます。") + """
</section>
"""


def add_section(rel, sec_id, section):
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    if sec_id in s:
        print(f"{rel}: already present, skip")
        return 0
    anchor = '<section id="faq">'
    assert anchor in s, f"{rel}: faq anchor not found"
    s = s.replace(anchor, section.lstrip("\n") + anchor, 1)
    p.write_text(s, encoding="utf-8")
    print(f"{rel}: inserted {sec_id}")
    return 1


if __name__ == "__main__":
    total = 0
    for spec in FAQS:
        total += add_faq(spec)
    for rel, lead in SUBJECT_PAGES.items():
        total += add_section(rel, "r467-kyutei-subjects", SUBJECT_LINKS.format(lead=lead))
    total += add_section("study-guides/kyotsu-border-todokanai/index.html",
                         "r467-kyutei-analysis-links", ANALYSIS_SEC)
    print("total changes:", total)
