#!/usr/bin/env python3
"""r562: 被リンク最弱ページ6件への文脈リンク補完。冪等。
1件帯の残り（r558非対象）3件と、3〜4件帯の国公立大学科目ページ3件へ、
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
    "nijishiken/kobe": ("神戸大学の二次試験", "神戸大学", "二次試験", "二次試験全体の進め方を大学別に整理"),
    "tokyo-gaigo-eigo": ("東京外国語大学の英語", "東京外国語大学", "英語", "長文読解・記述を中心とした進め方を大学別に整理"),
    "tokyo-gaigo-sekaishi": ("東京外国語大学の世界史", "東京外国語大学", "世界史", "論述を中心とした進め方を大学別に整理"),
    "kumamoto-eigo": ("熊本大学の英語", "熊本大学", "英語", "長文読解・記述を中心とした進め方を大学別に整理"),
    "okayama-eigo": ("岡山大学の英語", "岡山大学", "英語", "長文読解・記述を中心とした進め方を大学別に整理"),
    "kanazawa-sugaku": ("金沢大学の数学", "金沢大学", "数学", "数学の進め方を大学別に整理"),
}
HREFS = {
    "nijishiken/kobe": "/nijishiken/kobe/",
    "tokyo-gaigo-eigo": "/specialty/tokyo-gaigo-eigo/",
    "tokyo-gaigo-sekaishi": "/specialty/tokyo-gaigo-sekaishi/",
    "kumamoto-eigo": "/specialty/kumamoto-eigo/",
    "okayama-eigo": "/specialty/okayama-eigo/",
    "kanazawa-sugaku": "/specialty/kanazawa-sugaku/",
}
SOURCES = {
    "nijishiken/kobe": [
        ("specialty/kobe-eigo/index.html", "神戸大学の英語対策とあわせて、二次試験全体の進め方も確認しておく", "科目ごとの対策を、二次試験全体の計画の中に位置づけておくことが大切です。神戸大学の二次試験対策をまとめました。"),
        ("specialty/kobe-sugaku/index.html", "神戸大学の数学対策とあわせて、二次試験全体の進め方も確認しておく", "科目ごとの対策を、二次試験全体の計画の中に位置づけておくことが大切です。神戸大学の二次試験対策をまとめました。"),
    ],
    "tokyo-gaigo-eigo": [
        ("specialty/eigo/index.html", "英語の科目別対策とあわせて、{u}の英語も確認しておく", "科目全体の進め方を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。{u}の英語対策をまとめました。"),
        ("study-guides/kokusai-gakubu-eigo-kentei/index.html", "国際系学部の英語・検定を考えるときに、{u}の英語も確認しておく", "英語の比重が高い学部を考える場合は、大学ごとの出題形式の確認が欠かせません。{u}の英語対策をまとめました。"),
    ],
    "tokyo-gaigo-sekaishi": [
        ("study-guides/sekaishi-route-juken/index.html", "世界史の学習ルートを、志望校別の対策へつなげる", "学習ルートの全体像を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。{u}の世界史対策をまとめました。"),
        ("study-guides/kyotsu-sekaishi/index.html", "共通テストの世界史とあわせて、{u}の二次世界史も確認しておく", "共通テストと二次試験では求められる力が異なります。論述を含む二次の対策として、{u}の世界史対策をまとめました。"),
    ],
    "kumamoto-eigo": [
        ("specialty/kokkouritsu/index.html", "国公立大学の対策全体とあわせて、{u}の英語も大学別に確認しておく", "国公立大学の英語は大学ごとに出題の重点が異なります。{u}の対策を大学別にまとめました。"),
        ("study-guides/kyotsu-eigo/index.html", "共通テストの英語とあわせて、{u}の二次英語対策も確認しておく", "共通テストと国公立の二次試験では求められる力が異なります。{u}の英語対策をまとめました。"),
    ],
    "okayama-eigo": [
        ("study-guides/eigo-listening-taisaku/index.html", "リスニング対策とあわせて、{u}の英語も確認しておく", "聞く力と読む・書く力は合わせて伸ばす設計が大切です。{u}の英語対策をまとめました。"),
        ("study-guides/eigo-chobun-yomenai/index.html", "英語長文が読めない悩みを、{u}の対策へつなげる", "長文の読み方を立て直したら、志望校の出題傾向に合わせた演習へ進みます。{u}の英語対策をまとめました。"),
    ],
    "kanazawa-sugaku": [
        ("specialty/sugaku/index.html", "数学の科目別対策とあわせて、{u}の数学も確認しておく", "科目全体の進め方を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。{u}の数学対策をまとめました。"),
        ("study-guides/sugaku-route-juken/index.html", "数学の学習ルートを、志望校別の対策へつなげる", "学習ルートの全体像を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。{u}の数学対策をまとめました。"),
    ],
}
SECTIONS = []
for slug, (label, uname, subj, desc) in TARGETS.items():
    href = HREFS[slug]
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        short = slug.replace("/", "-")
        SECTIONS.append((src, sec(f"r562-{short}-{tag}", h2t.format(u=uname), bodyt.format(u=uname), href, label, desc, lead)))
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
