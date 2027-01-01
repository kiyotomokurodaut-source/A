#!/usr/bin/env python3
"""r620 link wiring (MEO /area/ remaining + /juku/ 4-band). Idempotent."""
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
    "nerima": ("/area/nerima/", "練馬区の個別指導・大学/高校/中学受験塾｜黒田塾", "練馬区周辺で個別指導を検討する際の進め方を確認する"),
    "zenkoku-online": ("/area/zenkoku-online-taio-ichiran/", "全国47都道府県オンライン個別指導 対応エリア一覧｜黒田塾", "全国どこからでもオンラインで受講できる対応エリアを確認する"),
    "doko-ga-ii": ("/juku/doko-ga-ii-mayou/", "塾はどこがいい？集団・個別・オンライン・映像の選び方｜黒田塾", "集団・個別・オンライン・映像の違いから自分に合う塾の選び方を確認する"),
    "dousureba": ("/juku/dousureba-wakaranai/", "塾どうすればいい？何から始めるか迷う人への手順｜黒田塾", "塾について何から始めるか迷ったときの手順を確認する"),
    "gakushu-kanri": ("/juku/gakushu-kanri-gata-juku/", "学習管理型塾（コーチング塾）とは？向いている子・失敗例と選び方｜黒田塾", "学習管理型塾が向いているかどうかと選び方を確認する"),
    "google-map": ("/juku/google-map-kuchikomi-miru-point/", "塾選びでGoogleマップの口コミを見る5つの確認軸｜黒田塾", "塾選びで口コミを見るときの確認軸を確認する"),
}
BODY = "関連する案内も、塾選びの全体像をつかむ参考になります。{label}をまとめました。"
SOURCES = {
    "nerima": [
        ("area/tokyo-tama/index.html", "多摩地域の方へ。東京都内では練馬区の案内もあわせて確認しておく", BODY),
        ("area/bunkyo/index.html", "文京区内の方へ。東京都内では練馬区の案内もあわせて確認しておく", BODY),
    ],
    "zenkoku-online": [
        ("juku/todofuken-betsu-erabikata-online/index.html", "都道府県ごとに塾の選び方を考える方へ。全国のオンライン対応エリアもあわせて確認しておく", BODY),
        ("juku/chiho-juku-nai/index.html", "地方で塾が近くにない方へ。全国のオンライン対応エリアもあわせて確認しておく", BODY),
    ],
    "doko-ga-ii": [
        ("juku/toriaezu-juku/index.html", "とりあえず塾を探し始めた方へ。塾のタイプごとの違いもあわせて確認しておく", BODY),
        ("juku/hitsuyou-ka-mayou-juku/index.html", "塾が必要か迷う方へ。塾のタイプごとの違いもあわせて確認しておく", BODY),
    ],
    "dousureba": [
        ("juku/keikaku-tatenai/index.html", "計画が立てられない方へ。塾について何から始めるかもあわせて確認しておく", BODY),
        ("study-guides/juku-toriaezu/index.html", "塾をとりあえず検討し始めた方へ。何から始めるかの手順もあわせて確認しておく", BODY),
    ],
    "gakushu-kanri": [
        ("juku/gakushu-kanri-juku-hikaku/index.html", "学習管理型の塾を比較する方へ。向いているかどうかもあわせて確認しておく", BODY),
        ("juku/shukudai-sukunai-juku/index.html", "宿題の量で塾を選ぶ方へ。学習管理型塾の仕組みもあわせて確認しておく", BODY),
    ],
    "google-map": [
        ("juku/juku-jisseki-mikata/index.html", "塾の実績の見方を確認する方へ。口コミの見方もあわせて確認しておく", BODY),
        ("juku/juku-erabi-free-sheet/index.html", "塾選びのシートを使う方へ。口コミの見方もあわせて確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r620-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
ANCHORS = ['<section id="faq">', '<section id="contact-faq">', '<section style="margin:2rem 0;"><h2>よくある質問</h2>', '<section><h2>よくある質問（FAQ）</h2>', '<section><h2>よくある質問</h2>', '<section class="wave-f-related">', '<!-- r400:wave-f --><section class="wave-f-related">', '<section id="questions">']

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
