#!/usr/bin/env python3
"""r577: 被リンク2件帯6件（二次試験残り1か月ガイド）への文脈リンク補完。冪等。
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
    "chiba": ("/study-guides/chiba-daigaku-niji-1kagetsu/", "千葉大学二次試験の残り1か月戦略（過去問・答案添削・時間配分）", "二次試験まで残り1か月で優先すべき過去問の使い方と添削の進め方を確認する"),
    "handai": ("/study-guides/handai-niji-1kagetsu/", "大阪大学二次試験の残り1か月戦略（過去問・答案添削・時間配分）", "二次試験まで残り1か月で優先すべき過去問の使い方と添削の進め方を確認する"),
    "hiroshima": ("/study-guides/hiroshima-daigaku-niji-1kagetsu/", "広島大学二次試験の残り1か月戦略（過去問・答案添削・時間配分）", "二次試験まで残り1か月で優先すべき過去問の使い方と添削の進め方を確認する"),
    "hitotsubashi": ("/study-guides/hitotsubashi-niji-1kagetsu/", "一橋大学二次試験の残り1か月戦略（過去問・答案添削・時間配分）", "二次試験まで残り1か月で優先すべき過去問の使い方と添削の進め方を確認する"),
    "hokudai": ("/study-guides/hokudai-niji-1kagetsu/", "北海道大学二次試験の残り1か月戦略（過去問・答案添削・時間配分）", "二次試験まで残り1か月で優先すべき過去問の使い方と添削の進め方を確認する"),
    "kanazawa": ("/study-guides/kanazawa-daigaku-niji-1kagetsu/", "金沢大学二次試験の残り1か月戦略（過去問・答案添削・時間配分）", "二次試験まで残り1か月で優先すべき過去問の使い方と添削の進め方を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "chiba": [
        ("specialty/chiba/index.html", "千葉大学対策とあわせて、二次試験の残り1か月の進め方も確認しておく", BODY),
        ("nijishiken/chiba/index.html", "千葉大学の二次試験対策とあわせて、残り1か月の戦略も確認しておく", BODY),
    ],
    "handai": [
        ("specialty/osaka/index.html", "大阪大学対策とあわせて、二次試験の残り1か月の進め方も確認しておく", BODY),
        ("nijishiken/osaka/index.html", "大阪大学の二次試験対策とあわせて、残り1か月の戦略も確認しておく", BODY),
    ],
    "hiroshima": [
        ("specialty/hiroshima/index.html", "広島大学対策とあわせて、二次試験の残り1か月の進め方も確認しておく", BODY),
        ("nijishiken/hiroshima/index.html", "広島大学の二次試験対策とあわせて、残り1か月の戦略も確認しておく", BODY),
    ],
    "hitotsubashi": [
        ("specialty/hitotsubashi/index.html", "一橋大学対策とあわせて、二次試験の残り1か月の進め方も確認しておく", BODY),
        ("nijishiken/hitotsubashi/index.html", "一橋大学の二次試験対策とあわせて、残り1か月の戦略も確認しておく", BODY),
    ],
    "hokudai": [
        ("specialty/hokkaido/index.html", "北海道大学対策とあわせて、二次試験の残り1か月の進め方も確認しておく", BODY),
        ("nijishiken/hokudai/index.html", "北海道大学の二次試験対策とあわせて、残り1か月の戦略も確認しておく", BODY),
    ],
    "kanazawa": [
        ("specialty/kanazawa-daigaku/index.html", "金沢大学対策とあわせて、二次試験の残り1か月の進め方も確認しておく", BODY),
        ("nijishiken/kanazawa/index.html", "金沢大学の二次試験対策とあわせて、残り1か月の戦略も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r577-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
