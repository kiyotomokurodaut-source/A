#!/usr/bin/env python3
"""r594 link wiring. Idempotent."""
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
    "gakushu-kanri": ("/juku/gakushu-kanri-juku-hikaku/", "学習管理型塾の選び方｜面談頻度・計画粒度・料金比較", "学習管理型塾の面談頻度・計画の細かさ・料金の比べ方を確認する"),
    "kanyu": ("/juku/kanyu-shitsukokunai-juku/", "しつこい勧誘がない塾の見分け方｜安心して相談するコツ", "しつこい勧誘がない塾の見分け方と安心して相談するコツを確認する"),
    "muryou-taiken": ("/juku/muryou-taiken-juku-tsukaikata/", "塾の無料相談・体験だけ受けても大丈夫？上手な活用法と質問例", "無料相談・体験だけの利用の可否と上手な活用法を確認する"),
    "yasui": ("/juku/yasui-juku-tsukigaku/", "月2万円から始められるオンライン塾の選び方と費用チェック", "月額を抑えたオンライン塾の選び方と費用の確認項目を確認する"),
    "erabi2028": ("/study-guides/daigakujuken-2028-juku-erabi/", "2028年度大学入試の塾選び｜今から逆算する基準｜黒田塾", "2028年度入試に向けた塾選びの基準を逆算で確認する"),
    "muryosodan-junbi": ("/study-guides/online-kobetsu-juku-muryosodan-yoyaku-mae/", "無料相談の前に準備する3点｜オンライン個別塾で後悔しない｜黒田塾", "オンライン個別塾の無料相談の前に準備する点を確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "gakushu-kanri": [
        ("study-guides/university-study-plan/index.html", "大学受験の勉強計画とあわせて、学習管理型塾の選び方も確認しておく", BODY),
        ("study-guides/homework-priorities/index.html", "宿題の優先順位とあわせて、学習管理型塾の選び方も確認しておく", BODY),
    ],
    "kanyu": [
        ("for-parents/index.html", "保護者向けの案内とあわせて、しつこい勧誘がない塾の見分け方も確認しておく", BODY),
        ("contact/index.html", "相談の窓口とあわせて、しつこい勧誘がない塾の見分け方も確認しておく", BODY),
    ],
    "muryou-taiken": [
        ("shindan/index.html", "簡易AI診断とあわせて、塾の無料相談・体験の活用法も確認しておく", BODY),
        ("juku/kanyu-shitsukokunai-juku/index.html", "勧誘がない塾の見分け方とあわせて、塾の無料相談・体験の活用法も確認しておく", BODY),
    ],
    "yasui": [
        ("study-guides/kobetsu-vs-shudan/index.html", "個別指導と集団塾の違いとあわせて、月額を抑えたオンライン塾の選び方も確認しておく", BODY),
        ("juku/online-juku-keiyaku-check/index.html", "オンライン塾の契約チェックとあわせて、月額を抑えたオンライン塾の選び方も確認しておく", BODY),
    ],
    "erabi2028": [
        ("study-guides/spring-break-shin-kou3/index.html", "新高3の春休みの勉強法とあわせて、2028年度大学入試の塾選びも確認しておく", BODY),
        ("juku/toriaezu-juku/index.html", "とりあえず塾を探す方へとあわせて、2028年度大学入試の塾選びも確認しておく", BODY),
    ],
    "muryosodan-junbi": [
        ("juku/muryou-taiken-juku-tsukaikata/index.html", "無料相談・体験の活用法とあわせて、無料相談の前に準備する点も確認しておく", BODY),
        ("shindan/index.html", "簡易AI診断とあわせて、無料相談の前に準備する点も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r594-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
