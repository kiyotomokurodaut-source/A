#!/usr/bin/env python3
"""r472 (overnight cycle 7): kyutei-bunkei-anaba へのリンク集約＋同ページFAQ追加＋共通テスト弱ガイド補完。冪等。"""
import json as _json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

# 案2: FAQ追加
FAQ = {
    "file": "specialty/kyutei-bunkei-anaba/index.html",
    "h2": '<section id="faq"><h2>よくある質問</h2>',
    "first_q": "旧帝大の文系で、二次試験に数学がない学部はありますか？",
    "q": "二次試験で数学がない学部でも、共通テストでは数学が必要ですか？",
    "a": ("二次試験で数学を課さない学部でも、共通テストでは数学を含む教科が課される場合が多く、共通テストの数学を完全に避けられるとは限りません。"
          "課される科目と配点は大学・学部・方式で異なるため、志望校の募集要項で共通テストと二次試験の両方の科目を確認してください。"
          "共通テストの数学で大きく崩れない最低限の対策と、二次試験の地歴など代替科目で確実に取る対策を分けて計画することが大切です。"),
}

def add_faq(spec):
    p = PUB / spec["file"]
    s = p.read_text(encoding="utf-8")
    changed = 0
    if f'<summary>{spec["q"]}</summary>' not in s:
        assert spec["h2"] in s
        details = f'<details class="answer-box"><summary>{spec["q"]}</summary><p>{spec["a"]}</p></details>'
        s = s.replace(spec["h2"], spec["h2"] + details, 1)
        changed += 1
        print(f'{spec["file"]}: inserted visible FAQ')
    if f'"name":"{spec["q"]}"' not in s:
        first = f'"name":"{spec["first_q"]}"'
        assert first in s
        entry = ('{"@type":"Question","name":' + _json.dumps(spec["q"], ensure_ascii=False) +
                 ',"acceptedAnswer":{"@type":"Answer","text":' + _json.dumps(spec["a"], ensure_ascii=False) + '}},')
        s = s.replace('{"@type":"Question",' + first, entry + '{"@type":"Question",' + first, 1)
        changed += 1
        print(f'{spec["file"]}: inserted JSON-LD FAQ')
    if changed:
        p.write_text(s, encoding="utf-8")
    return changed

ANABA_SECTION_TMPL = """
<section id="r472-{slug}-anaba"><h2>文系で数学を外せる学部があるか、確認しましたか</h2>
<p>旧帝大の文系には、二次試験で数学を外し地歴などで代替できる学部と、数学が必須の学部が混在します。志望校を決める前に、科目負担の違いを公式要項ベースで比較したページを確認してください。</p>
<ul>
<li><a href="/specialty/kyutei-bunkei-anaba/">旧帝大の文系で数学・社会を外せる学部（公式要項で比較）</a>｜数学なし・社会なしの学部と、水準の違う学科の見分け方</li>
</ul>
""" + CTA.format(lead="科目の組み合わせで志望校を迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接計画を見ます。") + """
</section>
"""

UNIVS = ["todai", "kyodai", "osaka", "hokudai", "tohoku-dai", "nagoya", "kyushu-dai"]

SECTIONS = []
for u in UNIVS:
    SECTIONS.append({"file": f"specialty/{u}/index.html", "sec_id": f"r472-{u}-anaba",
                     "section": ANABA_SECTION_TMPL.format(slug=u)})
SECTIONS.append({"file": "specialty/kyutei/index.html", "sec_id": "r472-kyutei-anaba",
                 "section": ANABA_SECTION_TMPL.format(slug="kyutei")})

# 案3
SECTIONS += [
    {"file": "study-guides/kyotsu-kokugo/index.html", "sec_id": "r472-kokugo-gendaibun",
     "section": """
<section id="r472-kokugo-gendaibun"><h2>現代文だけを伸ばしたいときの専用ガイド</h2>
<p>共通テスト国語の中でも現代文は、解き方の型を決めることで得点が安定しやすい分野です。現代文に絞った進め方は専用ガイドで確認してください。</p>
<ul>
<li><a href="/study-guides/kyotsu-gendaibun/">共通テスト現代文の対策</a>｜選択肢の切り方と時間配分の決め方</li>
<li><a href="/study-guides/kyotsu-kanbun-chokuzen/">共通テスト漢文の直前対策</a>｜直前期に確認したい句形と読み方</li>
</ul>
""" + CTA.format(lead="国語のどの分野から手を付けるか迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接計画を見ます。") + """
</section>
"""},
    {"file": "study-guides/kyotsu-test-last-week/index.html", "sec_id": "r472-lastweek-kanbun",
     "section": """
<section id="r472-lastweek-kanbun"><h2>直前1週間で確認したい、漢文の最終チェック</h2>
<p>直前期は新しい教材に手を広げず、分野ごとの最終確認に絞る方が得点につながります。漢文は専用ガイドで句形と頻出の読み方を確認してください。</p>
<ul>
<li><a href="/study-guides/kyotsu-kanbun-chokuzen/">共通テスト漢文の直前対策</a>｜直前期に確認したい句形と読み方</li>
</ul>
""" + CTA.format(lead="直前期の優先順位に迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接計画を見ます。") + """
</section>
"""},
    {"file": "study-guides/kyotsu-riyo-nyushi/index.html", "sec_id": "r472-riyo-vs-ippan",
     "section": """
<section id="r472-riyo-vs-ippan"><h2>共通テスト利用と一般選抜、どちらで受けるべきか</h2>
<p>共通テスト利用入試を使うかどうかは、一般選抜との難しさの違いと、失敗したときの挽回策まで含めて判断する必要があります。比較の考え方は専用ガイドで整理してください。</p>
<ul>
<li><a href="/study-guides/kyotsu-riyo-vs-ippan/">共通テスト利用と一般選抜の違い・どちらが受かりやすいか</a>｜出願判断の軸と比較の仕方</li>
</ul>
""" + CTA.format(lead="出願方式の選び方に迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接状況を聞いて一緒に整理します。") + """
</section>
"""},
]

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
    total = add_faq(FAQ)
    for g in SECTIONS:
        total += add_section(g["file"], g["sec_id"], g["section"])
    print("total changes:", total)
