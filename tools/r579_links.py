#!/usr/bin/env python3
"""r579: 被リンク2件帯6件（二次直前ガイド残り4件＋理科基礎・数学過去問復習）への文脈リンク補完。冪等。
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
    "tohoku": ("/study-guides/tohoku-niji-1kagetsu/", "東北大学二次試験の残り1か月戦略（過去問・答案添削・時間配分）", "二次試験まで残り1か月で優先すべき過去問の使い方と添削の進め方を確認する"),
    "tsukuba": ("/study-guides/tsukuba-niji-1kagetsu/", "筑波大学二次試験の残り1か月戦略（過去問・答案添削・時間配分）", "二次試験まで残り1か月で優先すべき過去問の使い方と添削の進め方を確認する"),
    "yokokoku": ("/study-guides/yokokoku-niji-1kagetsu/", "横浜国立大学二次試験の残り1か月戦略（過去問・答案添削・時間配分）", "二次試験まで残り1か月で優先すべき過去問の使い方と添削の進め方を確認する"),
    "kyudai": ("/study-guides/kyudai-niji-1kagetsu/", "九州大学二次試験の残り1か月戦略（過去問・答案添削・時間配分）", "二次試験まで残り1か月で優先すべき過去問の使い方と添削の進め方を確認する"),
    "rikakiso": ("/kyotsu/rikakiso-1kagetsu-kansei/", "共通テスト理科基礎を残り1か月で仕上げる進め方", "理科基礎の学習計画と進め方を確認する（理科の指導は学校・予備校との分担が前提）"),
    "kakomonfukushu": ("/study-guides/suugaku-kakomon-fukushu/", "数学の過去問の復習の進め方（解き直し・弱点の潰し方）", "解いた過去問を力に変える復習の順序と進め方を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "tohoku": [
        ("specialty/tohoku/index.html", "東北大学対策とあわせて、二次試験の残り1か月の進め方も確認しておく", BODY),
        ("nijishiken/tohoku/index.html", "東北大学の二次試験対策とあわせて、残り1か月の戦略も確認しておく", BODY),
    ],
    "tsukuba": [
        ("specialty/tsukuba/index.html", "筑波大学対策とあわせて、二次試験の残り1か月の進め方も確認しておく", BODY),
        ("nijishiken/tsukuba/index.html", "筑波大学の二次試験対策とあわせて、残り1か月の戦略も確認しておく", BODY),
    ],
    "yokokoku": [
        ("specialty/yokohama-kokuritsu/index.html", "横浜国立大学対策とあわせて、二次試験の残り1か月の進め方も確認しておく", BODY),
        ("nijishiken/yokohama-kokuritsu/index.html", "横浜国立大学の二次試験対策とあわせて、残り1か月の戦略も確認しておく", BODY),
    ],
    "kyudai": [
        ("specialty/kyushu/index.html", "九州大学対策とあわせて、二次試験の残り1か月の進め方も確認しておく", BODY),
        ("nijishiken/kyushu/index.html", "九州大学の二次試験対策とあわせて、残り1か月の戦略も確認しておく", BODY),
    ],
    "rikakiso": [
        ("kyotsu/butsuri-kiso/index.html", "理科基礎の科目別対策とあわせて、残り1か月で仕上げる進め方も確認しておく", BODY),
        ("specialty/kyotsu-test/index.html", "共通テスト対策ハブとあわせて、理科基礎の仕上げ方も確認しておく", BODY),
    ],
    "kakomonfukushu": [
        ("specialty/sugaku/index.html", "数学対策とあわせて、過去問の復習の進め方も確認しておく", BODY),
        ("study-guides/kakomon-score-stuck/index.html", "過去問の点が伸びない対策とあわせて、数学の復習の進め方も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r579-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
ANCHORS = ['<section id="faq">', '<section style="margin:2rem 0;"><h2>よくある質問</h2>', '<section><h2>よくある質問（FAQ）</h2>', '<section><h2>よくある質問</h2>', '<section class="wave-f-related">', '<!-- r400:wave-f --><section class="wave-f-related">']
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
