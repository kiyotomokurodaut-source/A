#!/usr/bin/env python3
"""r477: 判断系（志望学部変更・滑り止め校数・模試A判定・やめとけ系）の弱リンク補完。冪等。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

SECTIONS = [
    {"file": "study-guides/kyotsu-border-todokanai/index.html", "sec_id": "r477-border-judgement",
     "section": """
<section id="r477-border-judgement"><h2>ボーダーに届かないとき、学部変更・滑り止め・判定の見方も合わせて決めましたか</h2>
<p>出願を変える判断は、1校だけを見て決めると偏ります。志望学部を変えるかどうか、滑り止めを何校置くか、模試のA判定をどこまで信じるかを、同じ物差しで並べて確認してください。</p>
<ul>
<li><a href="/study-guides/shibou-gakubu-kaeru/">志望学部を変えるか</a>｜配点と得意科目で判断する</li>
<li><a href="/study-guides/suberidome-nankou/">滑り止めは何校受けるか</a>｜数と日程と費用で決める</li>
<li><a href="/study-guides/moshi-a-hantei/">模試A判定でも落ちるか</a>｜直前期の判断と落とし穴</li>
</ul>
""" + CTA.format(lead="出願の組み直しで迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/heigan-koukai/index.html", "sec_id": "r477-koukai-judgement",
     "section": """
<section id="r477-koukai-judgement"><h2>後悔を防ぐには、校数と学部の選び直しまで点検しましたか</h2>
<p>併願で後悔しやすいのは、校数だけを先に決めて学部の選び直しを後回しにしたときです。滑り止めの数と、志望学部を変える判断をセットで確認してください。</p>
<ul>
<li><a href="/study-guides/suberidome-nankou/">滑り止めは何校受けるか</a>｜数と日程と費用で決める</li>
<li><a href="/study-guides/shibou-gakubu-kaeru/">志望学部を変えるか</a>｜配点と得意科目で判断する</li>
</ul>
""" + CTA.format(lead="併願の組み方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/suberidome-nashi/index.html", "sec_id": "r477-nashi-kousu",
     "section": """
<section id="r477-nashi-kousu"><h2>滑り止めなしが危ないと分かったら、何校置くかまで決めましたか</h2>
<p>滑り止めを置く場合は、感覚で校数を増やすのではなく、日程と費用と安全圏の置き方から逆算して決める必要があります。</p>
<ul>
<li><a href="/study-guides/suberidome-nankou/">滑り止めは何校受けるか</a>｜数と日程と費用で決める</li>
</ul>
""" + CTA.format(lead="滑り止めの置き方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/kyotsu-self-scoring/index.html", "sec_id": "r477-scoring-judgement",
     "section": """
<section id="r477-scoring-judgement"><h2>自己採点の後は、判定の読み方と学部の選び直しも確認しましたか</h2>
<p>自己採点の結果は、出願先を決める材料の1つにすぎません。模試の判定をどこまで信じるかと、志望学部を変えるかどうかを、点数だけで決めずに順番に確認してください。</p>
<ul>
<li><a href="/study-guides/moshi-a-hantei/">模試A判定でも落ちるか</a>｜直前期の判断と落とし穴</li>
<li><a href="/study-guides/shibou-gakubu-kaeru/">志望学部を変えるか</a>｜配点と得意科目で判断する</li>
</ul>
""" + CTA.format(lead="自己採点後の出願判断で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/shiboukou-sageru/index.html", "sec_id": "r477-sageru-yametoke",
     "section": """
<section id="r477-sageru-yametoke"><h2>志望校を下げる前に、判定と「やめとけ」の根拠も確かめましたか</h2>
<p>周囲から「やめとけ」と言われた場合も、模試の判定だけでは判断できません。総合型選抜への見方も含め、数字で確かめる順番を確認してください。</p>
<ul>
<li><a href="/study-guides/moshi-a-hantei/">模試A判定でも落ちるか</a>｜直前期の判断と落とし穴</li>
<li><a href="/study-guides/sogogata-yametoke/">総合型選抜はやめとけと言われる理由</a>｜向く人・向かない人</li>
</ul>
""" + CTA.format(lead="志望校を下げるか迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "specialty/suisen/index.html", "sec_id": "r477-suisen-yametoke",
     "section": """
<section id="r477-suisen-yametoke"><h2>推薦を「やめとけ」と言われたときの確かめ方も知っておきましたか</h2>
<p>推薦入試は、向く人と向かない人の差が大きい方式です。総合型への意見と、志望校そのものへの意見を分けて、数字と条件で確かめてください。</p>
<ul>
<li><a href="/study-guides/sogogata-yametoke/">総合型選抜はやめとけと言われる理由</a>｜向く人・向かない人</li>
<li><a href="/study-guides/shiboko-yametoke/">志望校をやめとけと言われたら</a>｜確かめる数字</li>
</ul>
""" + CTA.format(lead="推薦入試の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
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
    total = 0
    for g in SECTIONS:
        total += add_section(g["file"], g["sec_id"], g["section"])
    print("total changes:", total)
