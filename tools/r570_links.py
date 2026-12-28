#!/usr/bin/env python3
"""r570: 一括バッチ公開後（3,526 URL）基盤での被リンク最弱ページ6件への文脈リンク補完。冪等。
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
    "march-heigan": ("/study-guides/march-heigan-senryaku/", "MARCHの併願戦略", "MARCHの併願校の組み立て方と出願戦略を、計画づくりの段階から確認する"),
    "amagasaki": ("/area/amagasaki/", "尼崎エリアのオンライン個別指導", "尼崎から通える・自宅で受けられる大学受験の個別指導の進め方を確認する"),
    "fujisawa": ("/area/fujisawa/", "藤沢エリアのオンライン個別指導", "藤沢から通える・自宅で受けられる大学受験の個別指導の進め方を確認する"),
    "eigo-listening": ("/kyotsu/eigo-listening-kotsu/", "共通テスト英語リスニングのコツ", "共通テストの英語リスニングで点を落とさないための聞き方と直前対策を確認する"),
    "todai-start": ("/online-juku/ko1-ko2-todai-start/", "高1・高2から始める東大受験のスタート", "東大を目指す高1・高2が今から何を積み上げるべきかを、オンライン指導の進め方とあわせて確認する"),
    "kijutsu-hikaku": ("/juku/kijutsu-tensaku-hikaku/", "記述添削の塾・サービスの比較", "記述添削をどこに頼むべきか、添削の質とフィードバックの違いから比較する"),
}
BODY = "関連する対策を、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "march-heigan": [
        ("specialty/march/index.html", "MARCH対策とあわせて、併願戦略も固めておく", BODY),
        ("study-guides/march-heigan/index.html", "MARCHの併願校選びとあわせて、出願戦略まで確認しておく", BODY),
    ],
    "amagasaki": [
        ("area/nishinomiya/index.html", "近隣エリアの指導とあわせて、尼崎エリアの進め方も確認しておく", BODY),
        ("area/himeji/index.html", "兵庫県内の他エリアとあわせて、尼崎エリアの進め方も確認しておく", BODY),
    ],
    "fujisawa": [
        ("area/sagamihara/index.html", "神奈川県内の近隣エリアとあわせて、藤沢エリアの進め方も確認しておく", BODY),
        ("area/machida/index.html", "通学圏が重なるエリアとあわせて、藤沢エリアの進め方も確認しておく", BODY),
    ],
    "eigo-listening": [
        ("kyotsu/eigo/index.html", "共通テスト英語の対策とあわせて、リスニングのコツも確認しておく", BODY),
        ("study-guides/eigo-listening-taisaku/index.html", "英語リスニング対策の全体像とあわせて、共通テスト本番のコツも確認しておく", BODY),
    ],
    "todai-start": [
        ("specialty/todai/index.html", "東大対策の全体像とあわせて、高1・高2のスタートの切り方も確認しておく", BODY),
        ("specialty/kou1-kou2/index.html", "高1・高2の学習計画とあわせて、東大志望のスタートも確認しておく", BODY),
    ],
    "kijutsu-hikaku": [
        ("kijutsu/index.html", "記述対策の全体像とあわせて、添削先の比較も確認しておく", BODY),
        ("study-guides/kijutsu-kakenai/index.html", "記述が書けない原因と対策とあわせて、添削先の選び方も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r570-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
