#!/usr/bin/env python3
"""r623 link wiring (/juku/ high-intent 4-band, batch 3). Idempotent."""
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
    "yametai": ("/juku/yametai-juku-norikae/", "今の塾をやめたい・合わないときのスムーズな乗り換え手順", "今の塾をやめたい・合わないときの乗り換え手順を確認する"),
    "tsugaku": ("/juku/tsugaku-jikan-muda-online/", "塾の送迎・通塾が大変ならオンライン個別指導という選択", "通塾の負担をオンライン個別指導で減らす選択を確認する"),
    "todofuken": ("/juku/todofuken-betsu-erabikata-online/", "近くに個別塾がない地域のオンライン塾の選び方", "近くに個別塾がない地域でのオンライン塾の選び方を確認する"),
    "kijutsu": ("/juku/kijutsu-tensaku-hikaku/", "大学受験の記述・論述添削サービスの選び方と相場", "記述・論述添削サービスの選び方と相場を確認する"),
    "kawai": ("/juku/kawaijuku-heiyou-hikaku/", "河合塾とオンライン個別指導の比較・併用ガイド", "河合塾とオンライン個別指導の比較・併用の考え方を確認する"),
    "sundai": ("/juku/sundai-heiyou-hikaku/", "駿台とオンライン個別指導の比較・併用ガイド", "駿台とオンライン個別指導の比較・併用の考え方を確認する"),
}
BODY = "関連する案内も、塾選びの全体像をつかむ参考になります。{label}をまとめました。"
SOURCES = {
    "yametai": [
        ("juku/juku-ikitakunai-taisho/index.html", "塾に行きたくない気持ちが続く方へ。乗り換えの手順もあわせて確認しておく", BODY),
        ("juku/shin-ko3-juku-switch-2027/index.html", "新高3で塾の切り替えを考える方へ。スムーズな乗り換え手順もあわせて確認しておく", BODY),
    ],
    "tsugaku": [
        ("juku/chiho-juku-nai/index.html", "近くに塾がない地域の方へ。通塾負担を減らすオンラインの選択もあわせて確認しておく", BODY),
        ("juku/bukatsu-ryouritsu/index.html", "部活との両立で時間に余裕がない方へ。通塾時間を見直す選択もあわせて確認しておく", BODY),
    ],
    "todofuken": [
        ("juku/chiho-shingakko-online-juku-erabi/index.html", "地方の進学校から大学受験を目指す方へ。地域別のオンライン塾の選び方もあわせて確認しておく", BODY),
        ("area/tokyo-taimen/index.html", "対面とオンラインの使い分けを考える方へ。都道府県別のオンライン塾の選び方もあわせて確認しておく", BODY),
    ],
    "kijutsu": [
        ("juku/kijutsu-tensaku-dake/index.html", "記述添削だけを受けたい方へ。添削サービスの選び方と相場もあわせて確認しておく", BODY),
        ("juku/tensaku-dake-juku-tsukaikata/index.html", "添削だけの塾の使い方を考える方へ。サービス比較の観点もあわせて確認しておく", BODY),
    ],
    "kawai": [
        ("juku/yobiko-heiyou/index.html", "予備校との併用を考える方へ。河合塾との比較・併用ガイドもあわせて確認しておく", BODY),
        ("juku/shunki-koshu-toshin-kawai-sundai/index.html", "春期講習の予備校比較をする方へ。河合塾との併用の考え方もあわせて確認しておく", BODY),
    ],
    "sundai": [
        ("juku/juku-heiyou-okane-kakarusugi/index.html", "塾の併用で費用がかかりすぎる方へ。駿台との比較・併用ガイドもあわせて確認しておく", BODY),
        ("juku/shunki-koshu-toshin-kawai-sundai/index.html", "春期講習の予備校比較をする方へ。駿台との併用の考え方もあわせて確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r623-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
