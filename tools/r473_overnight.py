#!/usr/bin/env python3
"""r473 (overnight cycle 8): nitto-sankin-hoshiki へのリンク集約＋同ページFAQ追加＋共通テスト社会/理科基礎系弱ガイド補完。冪等。"""
import json as _json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

# 案2: FAQ追加
FAQ = {
    "file": "specialty/nitto-sankin-hoshiki/index.html",
    "h2": '<section id="faq"><h2>よくある質問</h2>',
    "first_q": "日東駒専・産近甲龍で、数学なしで受けられる大学はありますか？",
    "q": "2教科型と3教科型では、どちらが受かりやすいですか？",
    "a": ("どちらが受かりやすいかは一概には言えず、自分の得意科目と方式ごとの条件で判断します。"
          "2教科型は科目を絞れる分、得意科目に時間を集中できますが、1科目の失敗が結果に直結しやすくなります。"
          "3教科型は負担は増えるものの、科目間のばらつきを補い合えます。"
          "倍率や合格最低点は大学・学部・方式・年度で異なるため、志望校の募集要項と前年の入試結果で確認し、"
          "併願全体の科目負担と合わせて選んでください。"),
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

SANKIN_SECTION_TMPL = """
<section id="r473-{slug}-sankin"><h2>数学なし・2教科型で受けられる方式を、大学横断で比べましたか</h2>
<p>日東駒専・産近甲龍には、数学なしで受けられる方式や2教科型の方式を持つ大学・学部があります。志望校を1校に絞る前に、科目負担の違いを方式ごとに比べたページで確認してください。</p>
<ul>
<li><a href="/specialty/nitto-sankin-hoshiki/">日東駒専・産近甲龍の受け方：数学なし・社会1科目・2教科型を方式ごとに比べる</a>｜数学なし・社会1科目・2教科型の方式比較</li>
</ul>
""" + CTA.format(lead="科目の組み合わせで志望校を迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接計画を見ます。") + """
</section>
"""

SECTIONS = []
for slug in ["nihon", "toyo", "komazawa", "senshu"]:
    SECTIONS.append({"file": f"specialty/{slug}/index.html", "sec_id": f"r473-{slug}-sankin",
                     "section": SANKIN_SECTION_TMPL.format(slug=slug)})

# 案3
SECTIONS += [
    {"file": "study-guides/kyotsu-shakai/index.html", "sec_id": "r473-shakai-bunka",
     "section": """
<section id="r473-shakai-bunka"><h2>社会の科目別に絞って対策したいときの専用ガイド</h2>
<p>共通テストの社会は、科目ごとに資料の読み方と頻出の問われ方が異なります。選択科目に絞った進め方は、各専用ガイドで確認してください。</p>
<ul>
<li><a href="/study-guides/kyotsu-nihonshi/">共通テスト日本史の対策</a>｜資料問題への取り組み方と時代の流れの押さえ方</li>
<li><a href="/study-guides/kyotsu-sekaishi/">共通テスト世界史の対策</a>｜地域と時代を結び付ける整理の仕方</li>
<li><a href="/study-guides/kyotsu-koukyo-rinri/">共通テスト公共・倫理の対策</a>｜思想と現代社会の論点の押さえ方</li>
<li><a href="/study-guides/kyotsu-koukyo-seikei/">共通テスト公共・政治経済の対策</a>｜制度と経済の仕組みの押さえ方</li>
</ul>
""" + CTA.format(lead="社会のどの科目・分野から手を付けるか迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接計画を見ます。") + """
</section>
"""},
    {"file": "study-guides/kyotsu-rika/index.html", "sec_id": "r473-rika-kiso",
     "section": """
<section id="r473-rika-kiso"><h2>理科基礎に絞って対策したいときの専用ガイド</h2>
<p>文系の受験生が共通テストで使う理科基礎は、範囲が限られる分、頻出分野を絞った対策が効きます。理科基礎専用の進め方は専用ガイドで確認してください。なお黒田塾の授業では理科そのものは扱わず、学習計画と他科目の指導で支援します。</p>
<ul>
<li><a href="/study-guides/kyotsu-rika-kiso/">共通テスト理科基礎の対策</a>｜頻出分野の絞り方と計画の立て方</li>
</ul>
""" + CTA.format(lead="理科基礎を含む全体の計画で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接計画を見ます。") + """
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
