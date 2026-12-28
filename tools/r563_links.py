#!/usr/bin/env python3
"""r563: Step28-39新規の二次試験ページ（被リンク1件帯）6件への文脈リンク補完。冪等。
各大学の英語・数学科目ページ等の関連の強いページから各+2を配線する。数値・実績の新規主張は入れない。"""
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
    "chiba": ("千葉大学の二次試験", "千葉大学"),
    "hiroshima": ("広島大学の二次試験", "広島大学"),
    "kanazawa": ("金沢大学の二次試験", "金沢大学"),
    "kumamoto": ("熊本大学の二次試験", "熊本大学"),
    "niigata": ("新潟大学の二次試験", "新潟大学"),
    "okayama": ("岡山大学の二次試験", "岡山大学"),
}
SOURCES = {
    "chiba": [
        ("specialty/chiba-eigo/index.html", "千葉大学の英語対策とあわせて、二次試験全体の進め方も確認しておく", "科目ごとの対策を、二次試験全体の計画の中に位置づけておくことが大切です。{u}の二次試験対策をまとめました。"),
        ("specialty/chiba-sugaku/index.html", "千葉大学の数学対策とあわせて、二次試験全体の進め方も確認しておく", "科目ごとの対策を、二次試験全体の計画の中に位置づけておくことが大切です。{u}の二次試験対策をまとめました。"),
    ],
    "hiroshima": [
        ("specialty/hiroshima-eigo/index.html", "広島大学の英語対策とあわせて、二次試験全体の進め方も確認しておく", "科目ごとの対策を、二次試験全体の計画の中に位置づけておくことが大切です。{u}の二次試験対策をまとめました。"),
        ("specialty/hiroshima-sugaku/index.html", "広島大学の数学対策とあわせて、二次試験全体の進め方も確認しておく", "科目ごとの対策を、二次試験全体の計画の中に位置づけておくことが大切です。{u}の二次試験対策をまとめました。"),
    ],
    "kanazawa": [
        ("specialty/kanazawa-eigo/index.html", "金沢大学の英語対策とあわせて、二次試験全体の進め方も確認しておく", "科目ごとの対策を、二次試験全体の計画の中に位置づけておくことが大切です。{u}の二次試験対策をまとめました。"),
        ("specialty/kanazawa-sugaku/index.html", "金沢大学の数学対策とあわせて、二次試験全体の進め方も確認しておく", "科目ごとの対策を、二次試験全体の計画の中に位置づけておくことが大切です。{u}の二次試験対策をまとめました。"),
    ],
    "kumamoto": [
        ("specialty/kumamoto-eigo/index.html", "熊本大学の英語対策とあわせて、二次試験全体の進め方も確認しておく", "科目ごとの対策を、二次試験全体の計画の中に位置づけておくことが大切です。{u}の二次試験対策をまとめました。"),
        ("specialty/kumamoto-sugaku/index.html", "熊本大学の数学対策とあわせて、二次試験全体の進め方も確認しておく", "科目ごとの対策を、二次試験全体の計画の中に位置づけておくことが大切です。{u}の二次試験対策をまとめました。"),
    ],
    "niigata": [
        ("specialty/niigata/index.html", "新潟大学の対策全体とあわせて、二次試験の進め方も確認しておく", "大学全体の対策を押さえたら、共通テストとの比率を見ながら二次試験の計画へ進みます。{u}の二次試験対策をまとめました。"),
        ("specialty/kokkouritsu/index.html", "国公立大学の対策全体とあわせて、{u}の二次試験も確認しておく", "国公立大学の二次試験は大学ごとに出題の重点が異なります。{u}の対策を大学別にまとめました。"),
    ],
    "okayama": [
        ("specialty/okayama-eigo/index.html", "岡山大学の英語対策とあわせて、二次試験全体の進め方も確認しておく", "科目ごとの対策を、二次試験全体の計画の中に位置づけておくことが大切です。{u}の二次試験対策をまとめました。"),
        ("specialty/okayama-sugaku/index.html", "岡山大学の数学対策とあわせて、二次試験全体の進め方も確認しておく", "科目ごとの対策を、二次試験全体の計画の中に位置づけておくことが大切です。{u}の二次試験対策をまとめました。"),
    ],
}
SECTIONS = []
for slug, (label, uname) in TARGETS.items():
    href = f"/nijishiken/{slug}/"
    desc = "二次試験全体の進め方を大学別に整理"
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r563-{slug}-{tag}", h2t.format(u=uname), bodyt.format(u=uname), href, label, desc, lead)))
def add_section(rel, section):
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    sec_id = section.split('<section id="')[1].split('"')[0]
    if sec_id in s:
        print(f"{rel}: already present, skip"); return 0
    href = section.split('<li><a href="')[1].split('"')[0]
    assert f'href="{href}"' not in s, f"{rel}: already links to {href}"
    anchor = '<section id="faq">'
    assert s.count(anchor) == 1, f"{rel}: faq anchor count = {s.count(anchor)}"
    s = s.replace(anchor, section.lstrip("\n") + anchor, 1)
    p.write_text(s, encoding="utf-8")
    print(f"{rel}: inserted {sec_id}"); return 1
if __name__ == "__main__":
    total = 0
    for rel, section in SECTIONS:
        total += add_section(rel, section)
    print("total changes:", total)
