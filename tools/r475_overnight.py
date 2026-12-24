#!/usr/bin/env python3
"""r475 (overnight cycle 9): 判断系弱ガイドへのリンク集約＋滑り止めFAQ追加＋保護者向け反対ページへのリンク。冪等。"""
import json as _json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

FAQ = {
    "file": "study-guides/suberidome-nankou/index.html",
    "h2": '<section id="faq"><h2>よくある質問</h2>',
    "first_q": "滑り止めは平均何校くらい受けるものですか？",
    "q": "滑り止めは偏差値がどのくらい下の大学を選べばよいですか？",
    "a": ("偏差値の差だけで決めるのではなく、過去問での実際の得点で判断してください。"
          "模試の偏差値と入試本番の得点力は一致しないことがあり、方式や科目構成が違えば難しさの感じ方も変わります。"
          "候補校の過去問を時間を計って解き、合格最低点の公表値と比べて安定して届くかを確認し、"
          "日程の重なりと受験費用の総額も合わせて選んでください。合格最低点は大学・学部・方式・年度で異なるため、募集要項と前年の入試結果で確認してください。"),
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
        assert first in s, "JSON-LD first_q not found"
        entry = ('{"@type":"Question","name":' + _json.dumps(spec["q"], ensure_ascii=False) +
                 ',"acceptedAnswer":{"@type":"Answer","text":' + _json.dumps(spec["a"], ensure_ascii=False) + '}},')
        s = s.replace('{"@type":"Question",' + first, entry + '{"@type":"Question",' + first, 1)
        changed += 1
        print(f'{spec["file"]}: inserted JSON-LD FAQ')
    if changed:
        p.write_text(s, encoding="utf-8")
    return changed

SECTIONS = [
    {"file": "study-guides/heiganko-kimekata/index.html", "sec_id": "r475-heiganko-handan",
     "section": """
<section id="r475-heiganko-handan"><h2>併願を決めた後に迷いやすい判断を、先に整理しましたか</h2>
<p>併願校の校数を決めた後も、滑り止めの水準や志望学部の見直しで迷うことがあります。判断の軸を先に持っておくと、出願直前の迷いを減らせます。</p>
<ul>
<li><a href="/study-guides/suberidome-nankou/">滑り止めは何校受けるか</a>｜数より先に決める3点</li>
<li><a href="/study-guides/shibou-gakubu-kaeru/">志望学部を変えるか</a>｜大学を変える前に確かめること</li>
</ul>
""" + CTA.format(lead="併願と滑り止めの判断で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接計画を見ます。") + """
</section>
"""},
    {"file": "study-guides/mock-e-hantei-recovery/index.html", "sec_id": "r475-mock-a",
     "section": """
<section id="r475-mock-a"><h2>判定が良いときにも、油断の落とし穴があります</h2>
<p>E判定からの巻き返しとは逆に、A判定が出た後に勉強量が落ちて落ちるケースもあります。判定の読み方を両面から確認してください。</p>
<ul>
<li><a href="/study-guides/moshi-a-hantei/">模試A判定でも落ちるか</a>｜判定が示すものと示さないもの</li>
</ul>
""" + CTA.format(lead="判定の受け止め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接計画を見ます。") + """
</section>
"""},
    {"file": "study-guides/parents-mock-exam-hantei/index.html", "sec_id": "r475-parents-a",
     "section": """
<section id="r475-parents-a"><h2>保護者の方が判定を見るときに、合わせて読みたいページ</h2>
<p>判定への声かけは、本人の受け止め方とセットで考える必要があります。A判定のときの注意点も合わせて確認してください。</p>
<ul>
<li><a href="/study-guides/moshi-a-hantei/">模試A判定でも落ちるか</a>｜判定が示すものと示さないもの</li>
</ul>
""" + CTA.format(lead="お子さんの判定への関わり方で迷っている保護者の方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "specialty/keio/index.html", "sec_id": "r475-keio-hantai",
     "section": """
<section id="r475-keio-hantai"><h2>ご家庭で慶應進学に反対の声があるときは</h2>
<p>学費・距離・進路イメージなど、反対の理由は家庭ごとに異なります。理由を分けて整理するページを用意しています。</p>
<ul>
<li><a href="/specialty/keio-hantai/">慶應義塾大学への反対は、理由を4つに分けてから整理する</a></li>
</ul>
""" + CTA.format(lead="ご家庭での進学相談で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "specialty/waseda/index.html", "sec_id": "r475-waseda-hantai",
     "section": """
<section id="r475-waseda-hantai"><h2>ご家庭で早稲田進学に反対の声があるときは</h2>
<p>学費・距離・進路イメージなど、反対の理由は家庭ごとに異なります。理由を分けて整理するページを用意しています。</p>
<ul>
<li><a href="/specialty/waseda-hantai/">早稲田大学への反対は、理由を4つに分けてから整理する</a></li>
</ul>
""" + CTA.format(lead="ご家庭での進学相談で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "specialty/todai/index.html", "sec_id": "r475-todai-hantai",
     "section": """
<section id="r475-todai-hantai"><h2>ご家庭で東大進学に反対の声があるときは</h2>
<p>学費・距離・進路イメージなど、反対の理由は家庭ごとに異なります。理由を分けて整理するページを用意しています。</p>
<ul>
<li><a href="/specialty/todai-hantai/">東京大学への反対は、理由を4つに分けてから整理する</a></li>
</ul>
""" + CTA.format(lead="ご家庭での進学相談で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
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
