#!/usr/bin/env python3
"""r470 (overnight 2026-12-25 cycle 5): 旧帝大科目FAQ追加＋旧帝大7校→科目リンク＋共通テスト弱ガイドへのリンク。冪等。

案1: kyutei-kokugo / kyutei-shoronbun のFAQにQ&A各1件（可視＋JSON-LD一致）。未検証の数値は書かない。
案2: 旧帝大7校ページに科目別対策へのリンク節を新設（実測で各校→科目リンクはほぼ0件だった）。
案3: kyotsu-shippai(6) / kyotsu-riyo-ochita(6) / kyotsu-tsuishiken(9) へ強い関連ガイド3本からリンク節を新設。
"""
import json as _json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

FAQS = [
    {
        "file": "specialty/kyutei-kokugo/index.html",
        "h2": '<section id="faq"><h2>よくある質問</h2>',
        "first_q": "旧帝大 国語 塾に強い塾はどこですか？",
        "q": "旧帝大の二次試験の国語は、大学や学部でどう違いますか？",
        "a": ("現代文のみが出るのか古文・漢文まで含むのか、記述問題の量や配点の比重は、大学・学部・入試方式で異なります。"
              "そのため国語対策は、志望校の募集要項で出題範囲と配点を確認したうえで、過去問の答案を書いて添削を受ける進め方が基本です。"
              "範囲を確認せずに参考書を広く回すより、志望校の形式に合わせて書く練習を積む方が、限られた時間を有効に使えます。"),
    },
    {
        "file": "specialty/kyutei-shoronbun/index.html",
        "h2": '<section id="faq"><h2>よくある質問</h2>',
        "first_q": "旧帝大 小論文 塾に強い塾はどこですか？",
        "q": "旧帝大の小論文は、どのような形式で出題されますか？",
        "a": ("課題文や資料を読ませて、要約や自分の意見の論述を求める形式が中心ですが、資料の種類（文章・図表など）、字数、試験時間は大学・学部・入試方式で異なります。"
              "具体的な形式は志望校の募集要項と過去問で確認してください。"
              "形式が違っても、資料を正確に読み取り、根拠を示して意見を組み立てる力は共通するため、添削を受けながら書く練習を早めに始めるのが安全です。"),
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


UNIS = [
    ("todai", "東京大学"),
    ("kyodai", "京都大学"),
    ("osaka", "大阪大学"),
    ("hokudai", "北海道大学"),
    ("tohoku", "東北大学"),
    ("nagoya", "名古屋大学"),
    ("kyushu-dai", "九州大学"),
]

SUBJECT_SEC = """
<section id="r470-subject-links"><h2>{name}志望のための旧帝大 科目別対策</h2>
<p>{name}の二次試験対策は、大学全体の計画と科目ごとの書き方・解き方を分けて考えると整理しやすくなります。旧帝大の科目別ページで、各科目の対策の進め方を確認してください。</p>
<ul>
<li><a href="/specialty/kyutei-eigo/">旧帝大の英語対策</a>｜共通テストの読解から二次試験の記述・英作文への接続</li>
<li><a href="/specialty/kyutei-kokugo/">旧帝大の国語対策</a>｜大学・学部で違う二次国語の比重と記述の書き方</li>
<li><a href="/specialty/kyutei-sugaku/">旧帝大の数学対策</a>｜方針の立て方と部分点の取り方、過去問の使い方</li>
<li><a href="/specialty/kyutei-shoronbun/">旧帝大の小論文対策</a>｜後期日程・推薦などで課される資料論述への備え</li>
</ul>
""" + CTA.format(lead="{name}志望で、科目ごとの進め方に迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接答案と計画を見ます。") + """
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


GUIDE_SECS = [
    {
        "file": "study-guides/kyotsu-self-scoring/index.html",
        "sec_id": "r470-after-scoring-links",
        "section": """
<section id="r470-after-scoring-links"><h2>自己採点の結果が悪かったときの受け止め方と、次の手続き</h2>
<p>自己採点が想定より低かったときは、出願を変える判断の前に、結果の受け止め方と手続きの選択肢を整理してください。</p>
<ul>
<li><a href="/study-guides/kyotsu-shippai/">共通テストで失敗したと感じたときの立て直し方</a>｜自己採点の受け止め方と、出願・二次への切り替え手順</li>
<li><a href="/study-guides/kyotsu-tsuishiken/">共通テストの追試験を受けられる条件と手続き</a>｜病気や事故など、やむを得ない事情があった場合の確認先</li>
<li><a href="/study-guides/kyotsu-riyo-ochita/">共通テスト利用入試で落ちたときの次の一手</a>｜一般選抜への切り替えと出願の組み直し方</li>
</ul>
""" + CTA.format(lead="自己採点の結果を見て出願先の組み直しに迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接状況を聞いて一緒に整理します。") + """
</section>
""",
    },
    {
        "file": "study-guides/kyotsu-border-todokanai/index.html",
        "sec_id": "r470-border-next-links",
        "section": """
<section id="r470-border-next-links"><h2>ボーダーに届かないと感じたときの、関連する判断材料</h2>
<p>ボーダーとの差を見たあとは、結果の受け止め方と、共通テスト利用の結果が出たあとの動き方もあわせて確認してください。</p>
<ul>
<li><a href="/study-guides/kyotsu-shippai/">共通テストで失敗したと感じたときの立て直し方</a>｜結果の受け止め方と、出願・二次への切り替え手順</li>
<li><a href="/study-guides/kyotsu-riyo-ochita/">共通テスト利用入試で落ちたときの次の一手</a>｜一般選抜への切り替えと出願の組み直し方</li>
</ul>
""" + CTA.format(lead="ボーダーとの差を見て、出願先を変えるべきか迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接状況を聞いて一緒に整理します。") + """
</section>
""",
    },
    {
        "file": "study-guides/kyotsu-test-last-week/index.html",
        "sec_id": "r470-lastweek-trouble-links",
        "section": """
<section id="r470-lastweek-trouble-links"><h2>直前期に体調や当日のトラブルが心配なとき</h2>
<p>直前の1週間は、勉強の仕上げとあわせて、万が一のときの手続きと、当日うまくいかなかった場合の立て直し方も先に知っておくと落ち着いて動けます。</p>
<ul>
<li><a href="/study-guides/kyotsu-tsuishiken/">共通テストの追試験を受けられる条件と手続き</a>｜病気や事故など、やむを得ない事情があった場合の確認先</li>
<li><a href="/study-guides/kyotsu-shippai/">共通テストで失敗したと感じたときの立て直し方</a>｜結果の受け止め方と、出願・二次への切り替え手順</li>
</ul>
""" + CTA.format(lead="直前期の過ごし方や、万が一のときの動き方に不安がある方へ。大手より、親身に寄り添う個人塾として、代表が直接状況を聞いて一緒に整理します。") + """
</section>
""",
    },
]


if __name__ == "__main__":
    total = 0
    for spec in FAQS:
        total += add_faq(spec)
    for slug, name in UNIS:
        total += add_section(f"specialty/{slug}/index.html", "r470-subject-links",
                             SUBJECT_SEC.format(name=name))
    for g in GUIDE_SECS:
        total += add_section(g["file"], g["sec_id"], g["section"])
    print("total changes:", total)
