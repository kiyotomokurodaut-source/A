#!/usr/bin/env python3
"""r590 link wiring. Idempotent."""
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
    "research-check": ("/kyotsu/research-kakunin-check/", "共通テストリサーチ提出後の比較チェックリスト", "自己採点結果とリサーチ判定を照らし合わせる確認項目を確認する"),
    "shiboukou-henkou": ("/kyotsu/shiboukou-henkou-handan/", "共通テスト後の志望校変更の判断基準｜後悔しない決め方", "志望校を変更するかどうかの判断軸を確認する"),
    "shiritsu-koki": ("/kyotsu/shiritsu-koki-riyo/", "私立大学・共通テスト利用後期の出願戦略とボーダー目安【2027】", "後期日程の出願戦略とボーダーの見方を確認する"),
    "suugaku2bc": ("/kyotsu/suugaku2bc-sentaku-senryaku/", "共通テスト数学2BCの時間配分と選択問題の選び方", "数学II・B・Cの時間配分と選択問題の決め方を確認する"),
    "doshisha-kokugo": ("/specialty/doshisha-kokugo/", "同志社大学の国語対策｜現代文・古文75分と30〜40字記述の攻略法｜黒田塾", "同志社大学の国語の傾向と時間配分を確認する"),
    "kansai-kokugo": ("/specialty/kansai-kokugo/", "関西大学の国語対策｜傍線部なし現代文と古文の75分攻略法｜黒田塾", "関西大学の国語の傾向と時間配分を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "research-check": [
        ("study-guides/kyotsu-self-scoring/index.html", "自己採点の確認とあわせて、リサーチ提出後のチェックも確認しておく", BODY),
        ("juku/kyotsu-after/index.html", "共通テスト後の動き方とあわせて、リサーチ提出後のチェックも確認しておく", BODY),
    ],
    "shiboukou-henkou": [
        ("juku/shibouko-kimenai/index.html", "志望校の決め方とあわせて、共通テスト後の志望校変更の判断も確認しておく", BODY),
        ("daigaku-juken/kyotsu-test/index.html", "共通テスト対策の全体像とあわせて、受験後の志望校変更の判断も確認しておく", BODY),
    ],
    "shiritsu-koki": [
        ("kyotsu-riyou/index.html", "共通テスト利用入試の仕組みとあわせて、私立の後期利用も確認しておく", BODY),
        ("terms/kyotsu-riyo/index.html", "共通テスト利用の用語確認とあわせて、私立の後期利用の戦略も確認しておく", BODY),
    ],
    "suugaku2bc": [
        ("specialty/sugaku/index.html", "数学の対策とあわせて、共通テスト数学2BCの選択問題の選び方も確認しておく", BODY),
        ("daigaku-juken/kou3-natsu-sugaku/index.html", "高3夏の数学の進め方とあわせて、共通テスト数学2BCの戦略も確認しておく", BODY),
    ],
    "doshisha-kokugo": [
        ("specialty/kokugo/index.html", "国語の対策とあわせて、同志社大学の国語も確認しておく", BODY),
        ("data/doshisha-2027/index.html", "同志社大学の入試データとあわせて、国語の対策も確認しておく", BODY),
    ],
    "kansai-kokugo": [
        ("specialty/kokugo/index.html", "国語の対策とあわせて、関西大学の国語も確認しておく", BODY),
        ("data/kansai-2027/index.html", "関西大学の入試データとあわせて、国語の対策も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r590-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
ANCHORS = ['<section id="faq">', '<section id="contact-faq">', '<section style="margin:2rem 0;"><h2>よくある質問</h2>', '<section><h2>よくある質問（FAQ）</h2>', '<section><h2>よくある質問</h2>', '<section class="wave-f-related">', '<!-- r400:wave-f --><section class="wave-f-related">']

def add_section(rel, section):
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    sec_id = section.split('<section id="')[1].split('"')[0]
    if sec_id in s:
        print(f"{rel}: already present, skip")
        return 0
    href = section.split('<li><a href="')[1].split('"')[0]
    assert f'href="{href}"' not in s, f"{rel}: already links to {href}"
    for anchor in ANCHORS:
        if s.count(anchor) == 1:
            s = s.replace(anchor, section.lstrip("\n") + anchor, 1)
            p.write_text(s, encoding="utf-8")
            print(f"{rel}: inserted {sec_id}")
            return 1
    raise AssertionError(f"{rel}: no unique anchor found")

if __name__ == "__main__":
    total = 0
    for rel, section in SECTIONS:
        total += add_section(rel, section)
    print("total changes:", total)
