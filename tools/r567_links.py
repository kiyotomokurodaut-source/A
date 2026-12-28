#!/usr/bin/env python3
"""r567: 最新本番（Step53-57）＋r565・r566基盤での被リンク4件帯6件への文脈リンク補完。冪等。
近隣エリアページ・大学別科目ページ・科目ハブ等の関連の強いページから各+2を配線する。数値・実績の新規主張は入れない。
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
    "gunma": ("/area/gunma/", "群馬県のオンライン個別指導・黒田塾", "群馬県からオンラインで受ける大学受験対策の進め方を確認する"),
    "ibaraki": ("/area/ibaraki/", "茨城県のオンライン個別指導・黒田塾", "茨城県からオンラインで受ける大学受験対策の進め方を確認する"),
    "tuat": ("/nijishiken/tuat/", "東京農工大学の二次試験対策", "東京農工大学の二次試験の進め方を、理工系の科目対策とあわせて確認する"),
    "tufs": ("/nijishiken/tufs/", "東京外国語大学の二次試験対策", "東京外国語大学の二次試験の進め方を、英語・世界史の対策とあわせて確認する"),
    "uec": ("/nijishiken/uec/", "電気通信大学の二次試験対策", "電気通信大学の二次試験の進め方を、理工系の科目対策とあわせて確認する"),
    "yokohama-kokuritsu": ("/nijishiken/yokohama-kokuritsu/", "横浜国立大学の二次試験対策", "横浜国立大学の二次試験の進め方を、英語・数学の対策とあわせて確認する"),
}
BODY = "関連する対策を、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
BODY_AREA = "近隣エリアの対策も含めて、オンラインで進める計画を立てておくことが大切です。{label}をまとめました。"
SOURCES = {
    "gunma": [
        ("area/nagano/index.html", "長野県の対策とあわせて、群馬県のオンライン対策も確認しておく", BODY_AREA),
        ("area/niigata/index.html", "新潟県の対策とあわせて、群馬県のオンライン対策も確認しておく", BODY_AREA),
    ],
    "ibaraki": [
        ("area/fukushima/index.html", "福島県の対策とあわせて、茨城県のオンライン対策も確認しておく", BODY_AREA),
        ("area/utsunomiya/index.html", "宇都宮・栃木の対策とあわせて、茨城県のオンライン対策も確認しておく", BODY_AREA),
    ],
    "tuat": [
        ("specialty/kokkouritsu/index.html", "国公立大学対策全体とあわせて、東京農工大学の二次試験も確認しておく", BODY),
        ("specialty/tokyo-toshi-taisaku/index.html", "東京都市大学の対策とあわせて、理工系の東京農工大学の二次試験も確認しておく", BODY),
    ],
    "tufs": [
        ("specialty/tokyo-gaigo-eigo/index.html", "東京外国語大学の英語対策とあわせて、二次試験全体の進め方も確認しておく", BODY),
        ("specialty/tokyo-gaigo-sekaishi/index.html", "東京外国語大学の世界史対策とあわせて、二次試験全体の進め方も確認しておく", BODY),
    ],
    "uec": [
        ("specialty/tokyo-denki-taisaku/index.html", "東京電機大学の対策とあわせて、電気通信大学の二次試験も確認しておく", BODY),
        ("specialty/shibaura-kogyo-taisaku/index.html", "芝浦工業大学の対策とあわせて、理工系の電気通信大学の二次試験も確認しておく", BODY),
    ],
    "yokohama-kokuritsu": [
        ("specialty/yokohama-kokuritsu-eigo/index.html", "横浜国立大学の英語対策とあわせて、二次試験全体の進め方も確認しておく", BODY),
        ("specialty/yokohama-kokuritsu-sugaku/index.html", "横浜国立大学の数学対策とあわせて、二次試験全体の進め方も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r567-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
