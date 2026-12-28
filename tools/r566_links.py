#!/usr/bin/env python3
"""r566: 最新本番（Step53-57）＋r565基盤での被リンク3〜4件帯6件への文脈リンク補完。冪等。
地域ハブ・科目ハブ・勉強法ガイド等の関連の強いページから各+2を配線する。数値・実績の新規主張は入れない。
挿入アンカーは <section id="faq">、Gemini形式「よくある質問」節、地域ページの wave-f-related 節の3対応。"""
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
    "gifu": ("/area/gifu/", "岐阜県のオンライン個別指導・黒田塾", "岐阜県からオンラインで受ける大学受験対策の進め方を確認する"),
    "mie": ("/area/mie/", "三重県のオンライン個別指導・黒田塾", "三重県からオンラインで受ける大学受験対策の進め方を確認する"),
    "suugaku-2bc": ("/kyotsu/suugaku-2bc/", "共通テスト数学II・B・Cの対策", "数学II・B・Cの時間配分と単元別の攻略を共通テスト全体の計画とあわせて確認する"),
    "kumamoto-eigo": ("/specialty/kumamoto-eigo/", "熊本大学の英語対策", "熊本大学の英語対策を共通テスト英語の計画とあわせて確認する"),
    "okayama-eigo": ("/specialty/okayama-eigo/", "岡山大学の英語対策", "岡山大学の英語対策を長文・リスニングの勉強法とあわせて確認する"),
    "kyotsu-kokugo": ("/kyotsu/kokugo/", "共通テスト国語の対策", "国語の時間配分と大問別の進め方を共通テスト全体の計画とあわせて確認する"),
}
BODY = "関連する対策を、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
BODY_AREA = "近隣エリアの対策も含めて、オンラインで進める計画を立てておくことが大切です。{label}をまとめました。"
SOURCES = {
    "gifu": [
        ("area/nagoya/index.html", "名古屋・愛知の対策とあわせて、岐阜県のオンライン対策も確認しておく", BODY_AREA),
        ("area/nagano/index.html", "長野県の対策とあわせて、岐阜県のオンライン対策も確認しておく", BODY_AREA),
    ],
    "mie": [
        ("area/kyoto/index.html", "京都の対策とあわせて、三重県のオンライン対策も確認しておく", BODY_AREA),
        ("area/shiga/index.html", "滋賀県の対策とあわせて、三重県のオンライン対策も確認しておく", BODY_AREA),
    ],
    "suugaku-2bc": [
        ("specialty/kyotsu-test/index.html", "共通テスト対策全体とあわせて、数学II・B・Cの対策も確認しておく", BODY),
        ("study-guides/kyotsu-math-1a/index.html", "共通テスト数学IAの勉強法とあわせて、数学II・B・Cの対策も確認しておく", BODY),
    ],
    "kumamoto-eigo": [
        ("specialty/kokkouritsu/index.html", "国公立大学対策全体とあわせて、熊本大学の英語も確認しておく", BODY),
        ("study-guides/kyotsu-eigo/index.html", "共通テスト英語の勉強法とあわせて、熊本大学の英語対策も確認しておく", BODY),
    ],
    "okayama-eigo": [
        ("study-guides/eigo-listening-taisaku/index.html", "英語リスニングの対策とあわせて、岡山大学の英語も確認しておく", BODY),
        ("study-guides/eigo-chobun-yomenai/index.html", "英語長文の読み方とあわせて、岡山大学の英語対策も確認しておく", BODY),
    ],
    "kyotsu-kokugo": [
        ("specialty/kyotsu-test/index.html", "共通テスト対策全体とあわせて、国語の対策も確認しておく", BODY),
        ("study-guides/kyotsu-kokugo/index.html", "共通テスト国語の勉強法とあわせて、大問別の時間配分も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r566-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
