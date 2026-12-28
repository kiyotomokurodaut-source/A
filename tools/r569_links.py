#!/usr/bin/env python3
"""r569: 被リンク4件帯・青山学院の学部×科目ページ6件への文脈リンク補完。冪等。
関連の強いページから各+2を配線する。数値・実績の新規主張は入れない。
挿入アンカーは <section id="faq">、Gemini形式「よくある質問」節、wave-f-related 節の3対応。"""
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
    "bungaku-eigo": ("/specialty/aoyama-bungaku-eigo/", "青山学院大学文学部の英語対策", "青山学院大学文学部の英語の進め方を、学部別の対策とあわせて確認する"),
    "bungaku-kokugo": ("/specialty/aoyama-bungaku-kokugo/", "青山学院大学文学部の国語対策", "青山学院大学文学部の国語の進め方を、学部別の対策とあわせて確認する"),
    "nihonshi": ("/specialty/aoyama-gakuin-nihonshi/", "青山学院大学の日本史対策", "青山学院大学の日本史の進め方を、大学別の対策とあわせて確認する"),
    "seikei": ("/specialty/aoyama-gakuin-seikei/", "青山学院大学の政治・経済対策", "青山学院大学の政治・経済の進め方を、大学別の対策とあわせて確認する"),
    "sekaishi": ("/specialty/aoyama-gakuin-sekaishi/", "青山学院大学の世界史対策", "青山学院大学の世界史の進め方を、大学別の対策とあわせて確認する"),
    "sugaku": ("/specialty/aoyama-gakuin-sugaku/", "青山学院大学の数学対策", "青山学院大学の数学の進め方を、大学別の対策とあわせて確認する"),
}
BODY = "関連する対策を、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "bungaku-eigo": [
        ("specialty/march-eigo/index.html", "MARCHの英語対策とあわせて、青山学院大学文学部の英語も確認しておく", BODY),
        ("specialty/eigo/index.html", "英語科目全体の対策とあわせて、青山学院大学文学部の英語も確認しておく", BODY),
    ],
    "bungaku-kokugo": [
        ("specialty/march-kokugo/index.html", "MARCHの国語対策とあわせて、青山学院大学文学部の国語も確認しておく", BODY),
        ("specialty/kokugo/index.html", "国語科目全体の対策とあわせて、青山学院大学文学部の国語も確認しておく", BODY),
    ],
    "nihonshi": [
        ("specialty/march-nihonshi/index.html", "MARCHの日本史対策とあわせて、青山学院大学の日本史も確認しておく", BODY),
        ("study-guides/nihonshi-route-juken/index.html", "日本史の勉強の進め方とあわせて、青山学院大学の日本史対策も確認しておく", BODY),
    ],
    "seikei": [
        ("specialty/march-seikei/index.html", "MARCHの政治・経済対策とあわせて、青山学院大学の政治・経済も確認しておく", BODY),
        ("kyotsu/seikei/index.html", "共通テストの政治・経済対策とあわせて、青山学院大学の政治・経済も確認しておく", BODY),
    ],
    "sekaishi": [
        ("specialty/march-sekaishi/index.html", "MARCHの世界史対策とあわせて、青山学院大学の世界史も確認しておく", BODY),
        ("study-guides/sekaishi-route-juken/index.html", "世界史の勉強の進め方とあわせて、青山学院大学の世界史対策も確認しておく", BODY),
    ],
    "sugaku": [
        ("specialty/march-sugaku/index.html", "MARCHの数学対策とあわせて、青山学院大学の数学も確認しておく", BODY),
        ("study-guides/sugaku-route-juken/index.html", "数学の勉強の進め方とあわせて、青山学院大学の数学対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r569-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
ANCHORS = ['<section id="faq">', '<section style="margin:2rem 0;"><h2>よくある質問</h2>', '<section class="wave-f-related">']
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
    raise AssertionError(f"{rel}: no unique anchor found")
if __name__ == "__main__":
    total = 0
    for rel, section in SECTIONS:
        total += add_section(rel, section)
    print("total changes:", total)
