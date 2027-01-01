#!/usr/bin/env python3
"""r622 link wiring (/juku/ high-intent 4-band, batch 2). Idempotent."""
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
    "nani": ("/juku/juku-nani-suru/", "塾って何するの？授業・自習・面談・添削のリアルな流れ", "塾で実際に行う授業・自習・面談・添削の流れを確認する"),
    "todai": ("/juku/juku-nashi-todai-goukaku/", "塾なし・独学で東大に合格できる人の条件と限界", "塾なし・独学で東大を目指せる条件と限界を確認する"),
    "kobetsu": ("/juku/kobetsu-1tai1-vs-1tai2/", "個別指導は1対1と1対2どっちがいい？料金と指導密度を徹底比較", "個別指導の1対1と1対2の料金と指導密度の違いを確認する"),
    "katei": ("/juku/online-kateikyoshi-souba/", "オンライン家庭教師の料金相場｜個人・プロ・仲介比較", "オンライン家庭教師の料金相場と形態別の違いを確認する"),
    "futsu": ("/juku/seiseki-futsu-juku/", "成績が平均くらいの人が塾で伸びるための始め方｜基礎固め", "成績が平均くらいの人が塾で伸びるための始め方を確認する"),
    "shukudai": ("/juku/shukudai-sukunai-juku/", "部活と両立できる無理のない塾｜宿題量とペースの決め方", "部活と両立できる塾の宿題量とペースの決め方を確認する"),
}
BODY = "関連する案内も、塾選びの全体像をつかむ参考になります。{label}をまとめました。"
SOURCES = {
    "nani": [
        ("juku/dousureba-wakaranai/index.html", "塾について何から始めるか迷う方へ。塾で何をするのかもあわせて確認しておく", BODY),
        ("juku/juken-hajimekata/index.html", "受験勉強の始め方を考える方へ。塾で何をするのかもあわせて確認しておく", BODY),
    ],
    "todai": [
        ("juku/gyakuten-todai/index.html", "東大の逆転合格を考える方へ。塾なし・独学で合格できる条件もあわせて確認しておく", BODY),
        ("juku/d-hantei-gyakuten/index.html", "判定からの逆転を考える方へ。塾なし・独学の条件と限界もあわせて確認しておく", BODY),
    ],
    "kobetsu": [
        ("juku/kobetsu-juku-shudan-chigai-erabi/index.html", "個別指導と集団塾の違いを考える方へ。1対1と1対2の比較もあわせて確認しておく", BODY),
        ("juku/kojin-juku-vs-oote-checklist/index.html", "個人塾と大手の違いを比べる方へ。個別指導の形式の比較もあわせて確認しておく", BODY),
    ],
    "katei": [
        ("juku/chugakusei-juku-hiyou/index.html", "中学生の塾費用を考える方へ。オンライン家庭教師の相場もあわせて確認しておく", BODY),
        ("juku/kokosei-juku-hiyou/index.html", "高校生の塾費用を考える方へ。オンライン家庭教師の相場もあわせて確認しておく", BODY),
    ],
    "futsu": [
        ("juku/kiso-gakuryoku/index.html", "基礎学力を固めたい方へ。成績が平均くらいの人の始め方もあわせて確認しておく", BODY),
        ("juku/seiseki-agaranai-3genin-check/index.html", "成績が上がらない原因を点検する方へ。平均層の始め方もあわせて確認しておく", BODY),
    ],
    "shukudai": [
        ("juku/bukatsu-ryouritsu/index.html", "部活との両立を考える方へ。宿題量とペースの決め方もあわせて確認しておく", BODY),
        ("juku/gakushu-kanri-juku-hikaku/index.html", "学習管理型の塾を比べる方へ。無理のない宿題量の考え方もあわせて確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r622-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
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
