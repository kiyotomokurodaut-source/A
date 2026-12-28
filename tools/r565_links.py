#!/usr/bin/env python3
"""r565: 最新本番（Step53-57）基盤での被リンク2件帯6件への文脈リンク補完。冪等。
大学別・科目ハブ・勉強法ガイド等の関連の強いページから各+2を配線する。数値・実績の新規主張は入れない。
医学部ページでは二次試験の理科は指導対象外の分担前提を維持する。
挿入アンカーは旧形式 <section id="faq"> と Gemini形式「よくある質問」節の両対応。"""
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
    "keio-igaku-eigo": ("/specialty/keio-igaku-eigo/", "慶應義塾大学医学部の英語対策", "医学部の英語対策を英語全体の計画の中に位置づけて確認する"),
    "kwansei-nihonshi": ("/specialty/kwansei-nihonshi/", "関西学院大学の日本史対策", "関西学院の日本史対策を時代別の流れとあわせて確認する"),
    "kwansei-seikei": ("/specialty/kwansei-seikei/", "関西学院大学の政治・経済対策", "関西学院の政治・経済対策を科目全体の計画とあわせて確認する"),
    "kwansei-sekaishi": ("/specialty/kwansei-sekaishi/", "関西学院大学の世界史対策", "関西学院の世界史対策をタテヨコの整理とあわせて確認する"),
    "kwansei-sugaku": ("/specialty/kwansei-sugaku/", "関西学院大学の数学対策", "関西学院の数学対策を単元別の進め方とあわせて確認する"),
    "suugaku-1a": ("/kyotsu/suugaku-1a/", "共通テスト数学IAの対策", "数学IAの時間配分と単元別の攻略を共通テスト全体の計画とあわせて確認する"),
}
BODY = "科目ごとの対策を、志望校全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
BODY_MED = "英語の対策を、医学部受験全体の計画の中に位置づけておくことが大切です。{label}をまとめました。なお、二次試験の理科は指導対象外のため、学校や予備校との分担を前提に計画を立てます。"
SOURCES = {
    "keio-igaku-eigo": [
        ("specialty/keio/index.html", "慶應義塾大学全体の対策とあわせて、医学部の英語も確認しておく", BODY_MED),
        ("specialty/eigo/index.html", "英語対策全体とあわせて、慶應義塾大学医学部の英語も確認しておく", BODY_MED),
    ],
    "kwansei-nihonshi": [
        ("specialty/kankandoritsu-nihonshi/index.html", "関関同立の日本史対策とあわせて、関西学院大学の日本史も確認しておく", BODY),
        ("study-guides/nihonshi-route-juken/index.html", "日本史の学習ルートとあわせて、関西学院大学の日本史対策も確認しておく", BODY),
    ],
    "kwansei-seikei": [
        ("kyotsu/seikei/index.html", "共通テストの政治・経済対策とあわせて、関西学院大学の政治・経済も確認しておく", BODY),
        ("specialty/kankandoritsu-seikei/index.html", "関関同立の政治・経済対策とあわせて、関西学院大学の政治・経済も確認しておく", BODY),
    ],
    "kwansei-sekaishi": [
        ("specialty/kankandoritsu-sekaishi/index.html", "関関同立の世界史対策とあわせて、関西学院大学の世界史も確認しておく", BODY),
        ("study-guides/sekaishi-route-juken/index.html", "世界史の学習ルートとあわせて、関西学院大学の世界史対策も確認しておく", BODY),
    ],
    "kwansei-sugaku": [
        ("specialty/sugaku/index.html", "数学対策全体とあわせて、関西学院大学の数学も確認しておく", BODY),
        ("study-guides/sugaku-route-juken/index.html", "数学の学習ルートとあわせて、関西学院大学の数学対策も確認しておく", BODY),
    ],
    "suugaku-1a": [
        ("specialty/kyotsu-test/index.html", "共通テスト対策全体とあわせて、数学IAの対策も確認しておく", BODY),
        ("study-guides/kyotsu-math-1a/index.html", "共通テスト数学IAの勉強法とあわせて、時間配分の攻略も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r565-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
