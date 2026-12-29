#!/usr/bin/env python3
"""r582: 被リンク2件帯6件（/study-guides/系6件）への文脈リンク補完。冪等。
関連の強いページから各+2を配線する。数値・実績の新規主張は入れない。"""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')
def sec(sec_id, h2, body, href, label, desc, lead):
    return f"""
<section id="{sec_id}"><h2>{h2}</h2>
<p>{body}</p>
<ul>
<li><a href="{href}">{label}</a>｜{desc}</li>
</ul>
""" + CTA.format(lead=lead) + """
</section>
"""
L = "受験の進め方に迷う方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。"
L2 = "一人で抱え込まず、まずは状況を聞かせてください。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。"
TARGETS = {
    "chiri": ("/study-guides/chiri-toukei-yomikata/", "地理の統計・グラフ問題の解き方｜丸暗記に頼らず得点する技術", "統計資料やグラフの読み取りで暗記に頼らず得点する技術を確認する"),
    "gakubu": ("/study-guides/daigaku-gakubu-erabikata/", "大学の学部・学科の選び方｜後悔しない調べ方と入試科目の逆算", "学部・学科の調べ方と、入試科目からの逆算の進め方を確認する"),
    "jochi": ("/study-guides/jochi-march-hikaku/", "上智大学とMARCHの比較｜英語外部試験・方式・併願の組み方", "上智とMARCHの難易度・入試方式・併願の組み方を比較する"),
    "kobun": ("/study-guides/kobun-tango-tagigo/", "古文単語の覚え方｜多義語・古今異義語を最短で定着させるコツ", "多義語と古今異義語を効率よく定着させる覚え方を確認する"),
    "sankin": ("/study-guides/sankinkoryu-goukaku-strategy/", "産近甲龍の合格戦略｜3科目の優先順位と関関同立併願のコツ", "産近甲龍の3科目の優先順位と関関同立との併願の組み方を確認する"),
    "sekaishi": ("/study-guides/sekaishi-tateyoko-benkyoho/", "世界史のタテとヨコを整理する勉強法｜暗記を流れに変える手順", "世界史をタテ（時代）とヨコ（地域）で整理し、暗記を流れに変える手順を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "chiri": [
        ("study-guides/kyotsu-chiri-tokei/index.html", "共通テスト地理の統計対策とあわせて、統計・グラフ問題の解き方も確認しておく", BODY),
        ("kyotsu/chiri/index.html", "共通テスト地理の対策とあわせて、統計・グラフ問題で得点する技術も確認しておく", BODY),
    ],
    "gakubu": [
        ("study-guides/kou2-shibouko-kimekata/index.html", "志望校の決め方とあわせて、学部・学科の選び方と入試科目の逆算も確認しておく", BODY),
        ("study-guides/shibou-gakubu-kaeru/index.html", "志望学部を変えるか迷うときは、学部・学科の選び方そのものも見直しておく", BODY),
    ],
    "jochi": [
        ("specialty/sophia/index.html", "上智大学の対策とあわせて、MARCHとの比較と併願の組み方も確認しておく", BODY),
        ("specialty/march/index.html", "MARCHの対策とあわせて、上智大学との比較と併願戦略も確認しておく", BODY),
    ],
    "kobun": [
        ("study-guides/kobun-tango-bunpo/index.html", "古文単語と文法の土台づくりとあわせて、多義語・古今異義語の覚え方も確認しておく", BODY),
        ("kyotsu/kobun/index.html", "共通テスト古文の対策とあわせて、古文単語の多義語を定着させるコツも確認しておく", BODY),
    ],
    "sankin": [
        ("specialty/sankinkoryu/index.html", "産近甲龍の専門対策とあわせて、3科目の優先順位と関関同立併願の戦略も確認しておく", BODY),
        ("study-guides/kankandoritsu-sankinkoryu-heigan/index.html", "関関同立と産近甲龍の併願を考えるときは、産近甲龍側の合格戦略も確認しておく", BODY),
    ],
    "sekaishi": [
        ("study-guides/kyotsu-sekaishi/index.html", "共通テスト世界史の対策とあわせて、タテとヨコを整理する勉強法も確認しておく", BODY),
        ("study-guides/sekaishi-yoko/index.html", "世界史のヨコのつながりとあわせて、タテとヨコを組み合わせる整理法も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r582-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
ANCHORS = ['<section id="faq">', '<section id="contact-faq">', '<section style="margin:2rem 0;"><h2>よくある質問</h2>', '<section><h2>よくある質問（FAQ）</h2>', '<section><h2>よくある質問</h2>', '<section class="wave-f-related">', '<!-- r400:wave-f --><section class="wave-f-related">']
def add_section(rel, section):
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    sec_id = section.split('<section id="')[1].split('"')[0]
    if sec_id in s:
        print(f"{rel}: already present, skip"); return 0
    href = section.split('<li><a href="')[1].split('"')[0]
    assert f'href="{href}"' not in s, f"{rel}: already links to {href}"
    for anchor in ANCHORS:
        if s.count(anchor) == 1:
            s = s.replace(anchor, section.lstrip("\n") + anchor, 1)
            p.write_text(s, encoding="utf-8")
            print(f"{rel}: inserted {sec_id}"); return 1
    raise AssertionError(f"{rel}: no unique anchor found counts={[s.count(a) for a in ANCHORS]}")
if __name__ == "__main__":
    total = 0
    for rel, section in SECTIONS:
        total += add_section(rel, section)
    print("total changes:", total)
