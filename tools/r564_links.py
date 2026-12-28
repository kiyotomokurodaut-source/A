#!/usr/bin/env python3
"""r564: Step28-39新規の二次試験ページ（被リンク1件帯）残り6件への文脈リンク補完。冪等。
各大学の英語・数学・国語科目ページ等の関連の強いページから各+2を配線する。数値・実績の新規主張は入れない。
挿入アンカーは旧形式 <section id="faq"> と Gemini形式 <section style="margin:2rem 0;"><h2>よくある質問</h2> の両対応。"""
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
    "kobe": ("神戸大学の二次試験", "神戸大学"),
    "ochanomizu": ("お茶の水女子大学の二次試験", "お茶の水女子大学"),
    "osaka-koritsu": ("大阪公立大学の二次試験", "大阪公立大学"),
    "shinshu": ("信州大学の二次試験", "信州大学"),
    "tokyo-toritsu": ("東京都立大学の二次試験", "東京都立大学"),
    "tsukuba": ("筑波大学の二次試験", "筑波大学"),
}
BODY = "科目ごとの対策を、二次試験全体の計画の中に位置づけておくことが大切です。{u}の二次試験対策をまとめました。"
SOURCES = {
    "kobe": [
        ("specialty/kobe-eigo/index.html", "神戸大学の英語対策とあわせて、二次試験全体の進め方も確認しておく", BODY),
        ("specialty/kobe-sugaku/index.html", "神戸大学の数学対策とあわせて、二次試験全体の進め方も確認しておく", BODY),
    ],
    "ochanomizu": [
        ("specialty/ochanomizu-kokugo/index.html", "お茶の水女子大学の国語対策とあわせて、二次試験全体の進め方も確認しておく", BODY),
        ("specialty/ochanomizu-sugaku/index.html", "お茶の水女子大学の数学対策とあわせて、二次試験全体の進め方も確認しておく", BODY),
    ],
    "osaka-koritsu": [
        ("specialty/osaka-kouritsu-eigo/index.html", "大阪公立大学の英語対策とあわせて、二次試験全体の進め方も確認しておく", BODY),
        ("specialty/osaka-kouritsu-kokugo/index.html", "大阪公立大学の国語対策とあわせて、二次試験全体の進め方も確認しておく", BODY),
    ],
    "shinshu": [
        ("specialty/shinshu-eigo/index.html", "信州大学の英語対策とあわせて、二次試験全体の進め方も確認しておく", BODY),
        ("specialty/shinshu/index.html", "信州大学の対策全体とあわせて、二次試験の進め方も確認しておく", "大学全体の対策を押さえたら、共通テストとの比率を見ながら二次試験の計画へ進みます。{u}の二次試験対策をまとめました。"),
    ],
    "tokyo-toritsu": [
        ("specialty/tokyo-toritsu-eigo/index.html", "東京都立大学の英語対策とあわせて、二次試験全体の進め方も確認しておく", BODY),
        ("specialty/tokyo-toritsu-sugaku/index.html", "東京都立大学の数学対策とあわせて、二次試験全体の進め方も確認しておく", BODY),
    ],
    "tsukuba": [
        ("specialty/tsukuba-eigo/index.html", "筑波大学の英語対策とあわせて、二次試験全体の進め方も確認しておく", BODY),
        ("specialty/tsukuba-sugaku/index.html", "筑波大学の数学対策とあわせて、二次試験全体の進め方も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (label, uname) in TARGETS.items():
    href = f"/nijishiken/{slug}/"
    desc = "二次試験全体の進め方を大学別に整理"
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r564-{slug}-{tag}", h2t.format(u=uname), bodyt.format(u=uname), href, label, desc, lead)))
ANCHORS = ['<section id="faq">', '<section style="margin:2rem 0;"><h2>よくある質問</h2>']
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
    raise AssertionError(f"{rel}: no unique faq anchor found")
if __name__ == "__main__":
    total = 0
    for rel, section in SECTIONS:
        total += add_section(rel, section)
    print("total changes:", total)
