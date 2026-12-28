#!/usr/bin/env python3
"""r560: Step1-27公開後に被リンク1件帯だった地方国公立大学の英語ページ12件への
文脈リンク補完。冪等。リンク元が各校の親ページのみだった12件へ、大学群ハブ・
英語科目ハブ・英語系勉強法ガイドから各+2を配線する。
数値・実績の新規主張は入れない。"""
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
# (slug, 大学名)
TARGETS = [
    ("ehime", "愛媛大学"), ("gifu", "岐阜大学"), ("gunma", "群馬大学"),
    ("ibaraki", "茨城大学"), ("kagoshima", "鹿児島大学"), ("mie", "三重大学"),
    ("nagasaki", "長崎大学"), ("niigata", "新潟大学"), ("ryukyu", "琉球大学"),
    ("saitama", "埼玉大学"), ("shinshu", "信州大学"), ("shizuoka", "静岡大学"),
]
A_SRC = {
    "ehime": ("specialty/kokkouritsu/index.html", "国公立大学の対策全体とあわせて、{u}の英語も大学別に確認しておく", "国公立大学の英語は大学ごとに出題の重点が異なります。{u}の対策を大学別にまとめました。"),
    "gifu": ("specialty/kokkouritsu/index.html", "国公立大学の対策全体とあわせて、{u}の英語も大学別に確認しておく", "国公立大学の英語は大学ごとに出題の重点が異なります。{u}の対策を大学別にまとめました。"),
    "gunma": ("specialty/eigo/index.html", "英語の科目別対策とあわせて、{u}の英語も確認しておく", "科目全体の進め方を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。{u}の英語対策をまとめました。"),
    "ibaraki": ("specialty/eigo/index.html", "英語の科目別対策とあわせて、{u}の英語も確認しておく", "科目全体の進め方を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。{u}の英語対策をまとめました。"),
    "kagoshima": ("study-guides/kyotsu-eigo/index.html", "共通テストの英語とあわせて、{u}の二次英語対策も確認しておく", "共通テストと国公立の二次試験では求められる力が異なります。{u}の英語対策をまとめました。"),
    "mie": ("study-guides/kyotsu-eigo/index.html", "共通テストの英語とあわせて、{u}の二次英語対策も確認しておく", "共通テストと国公立の二次試験では求められる力が異なります。{u}の英語対策をまとめました。"),
    "nagasaki": ("study-guides/eigo-route-juken/index.html", "英語の学習ルートを、志望校別の対策へつなげる", "学習ルートの全体像を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。{u}の英語対策をまとめました。"),
    "niigata": ("study-guides/eigo-route-juken/index.html", "英語の学習ルートを、志望校別の対策へつなげる", "学習ルートの全体像を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。{u}の英語対策をまとめました。"),
    "ryukyu": ("study-guides/eigo-chobun-yomenai/index.html", "英語長文が読めない悩みを、{u}の対策へつなげる", "長文の読み方を立て直したら、志望校の出題傾向に合わせた演習へ進みます。{u}の英語対策をまとめました。"),
    "saitama": ("study-guides/eigo-chobun-yomenai/index.html", "英語長文が読めない悩みを、{u}の対策へつなげる", "長文の読み方を立て直したら、志望校の出題傾向に合わせた演習へ進みます。{u}の英語対策をまとめました。"),
    "shinshu": ("study-guides/eigo-jiyu-eisakubun/index.html", "自由英作文の練習とあわせて、{u}の英語も確認しておく", "英作文を含む二次英語は、大学ごとの出題形式に合わせた練習が必要です。{u}の英語対策をまとめました。"),
    "shizuoka": ("study-guides/eigo-jiyu-eisakubun/index.html", "自由英作文の練習とあわせて、{u}の英語も確認しておく", "英作文を含む二次英語は、大学ごとの出題形式に合わせた練習が必要です。{u}の英語対策をまとめました。"),
}
B_SRC = {
    "ehime": ("study-guides/eigo-bunpo-yarinaoshi/index.html", "英文法のやり直しを終えたら、{u}の英語対策へつなげる", "基礎が固まったら、志望校の出題傾向に合わせた演習へ進みます。{u}の英語対策をまとめました。"),
    "gifu": ("study-guides/eigo-listening-taisaku/index.html", "リスニング対策とあわせて、{u}の英語も確認しておく", "聞く力と読む・書く力は合わせて伸ばす設計が大切です。{u}の英語対策をまとめました。"),
    "gunma": ("study-guides/kou1-eigo/index.html", "早い学年からの英語の積み上げを、{u}の対策へつなげる", "早めに志望校の出題形式を知っておくと、学年ごとの学習の優先順位が決めやすくなります。{u}の英語対策をまとめました。"),
    "ibaraki": ("study-guides/kou2-eigo/index.html", "高2の英語の進め方を、{u}の対策へつなげる", "高2のうちに志望校の出題形式を知っておくと、高3の演習計画が立てやすくなります。{u}の英語対策をまとめました。"),
    "kagoshima": ("study-guides/soukei-eigo/index.html", "難関大学の英語対策とあわせて、{u}の英語も確認しておく", "記述中心の二次英語は、大学ごとの出題形式に合わせた対策が必要です。{u}の英語対策をまとめました。"),
    "mie": ("study-guides/march-eigo/index.html", "私立大学の英語対策と比較しながら、{u}の英語も確認しておく", "私立と国公立では英語の出題の形が異なります。併願を考える場合は国公立側の対策も押さえておきます。{u}の英語対策をまとめました。"),
    "nagasaki": ("study-guides/kankandoritsu-eigo/index.html", "私立大学の英語対策と比較しながら、{u}の英語も確認しておく", "私立と国公立では英語の出題の形が異なります。併願を考える場合は国公立側の対策も押さえておきます。{u}の英語対策をまとめました。"),
    "niigata": ("study-guides/eigo-gaibu-kentei-nyushi/index.html", "英語外部検定の利用を考えるときに、{u}の英語も確認しておく", "検定利用の有無や扱いは大学・学部ごとに異なります。一般の英語対策とあわせて、{u}の英語対策をまとめました。"),
    "ryukyu": ("study-guides/hogaku-eigo-taisaku/index.html", "法学系の英語対策とあわせて、{u}の英語も確認しておく", "記述式の英語は学部を問わず対策の型が役立ちます。{u}の英語対策をまとめました。"),
    "saitama": ("kyotsu/eigo/index.html", "共通テスト英語の対策とあわせて、{u}の二次英語も確認しておく", "共通テストの先にある二次試験の英語は、早めに出題形式を知っておくことが大切です。{u}の英語対策をまとめました。"),
    "shinshu": ("study-guides/eigo-gaibu-kansan-mikata/index.html", "英語外部検定の換算の見方とあわせて、{u}の英語も確認しておく", "検定の扱いは大学・学部ごとに異なります。一般の英語対策とあわせて、{u}の英語対策をまとめました。"),
    "shizuoka": ("study-guides/kokusai-gakubu-eigo-kentei/index.html", "国際系学部の英語・検定を考えるときに、{u}の英語も確認しておく", "英語の比重が高い学部を考える場合は、大学ごとの出題形式の確認が欠かせません。{u}の英語対策をまとめました。"),
}
SECTIONS = []
for slug, uname in TARGETS:
    href = f"/specialty/{slug}-eigo/"
    label = f"{uname}の英語対策"
    desc = "長文読解・記述を中心とした進め方を大学別に整理"
    for tag, table, lead in (("a", A_SRC, L), ("b", B_SRC, L2)):
        src, h2t, bodyt = table[slug]
        SECTIONS.append((src, sec(f"r560-{slug}-{tag}", h2t.format(u=uname), bodyt.format(u=uname), href, label, desc, lead)))
def add_section(rel, section):
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    sec_id = section.split('<section id="')[1].split('"')[0]
    if sec_id in s:
        print(f"{rel}: already present, skip"); return 0
    href = section.split('<li><a href="')[1].split('"')[0]
    assert f'href="{href}"' not in s, f"{rel}: already links to {href}"
    anchor = '<section id="faq">'
    assert s.count(anchor) == 1, f"{rel}: faq anchor count = {s.count(anchor)}"
    s = s.replace(anchor, section.lstrip("\n") + anchor, 1)
    p.write_text(s, encoding="utf-8")
    print(f"{rel}: inserted {sec_id}"); return 1
if __name__ == "__main__":
    total = 0
    for rel, section in SECTIONS:
        total += add_section(rel, section)
    print("total changes:", total)
