#!/usr/bin/env python3
"""r561: 被リンク1件帯だった地方公立大学・女子大の科目ページ12件への
文脈リンク補完。冪等。リンク元が各校の親ページのみだった12件へ、
大学群ハブ・科目ハブ・勉強法ガイドから各+2を配線する。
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
# slug -> (表示名, 科目ラベル, 説明)
TARGETS = {
    "hyogo-kenritsu-eigo": ("兵庫県立大学", "英語", "長文読解・記述を中心とした進め方を大学別に整理"),
    "kyoto-furitsu-eigo": ("京都府立大学", "英語", "長文読解・記述を中心とした進め方を大学別に整理"),
    "nagoya-shiritsu-eigo": ("名古屋市立大学", "英語", "長文読解・記述を中心とした進め方を大学別に整理"),
    "osaka-kouritsu-eigo": ("大阪公立大学", "英語", "長文読解・記述を中心とした進め方を大学別に整理"),
    "osaka-kouritsu-kokugo": ("大阪公立大学", "国語", "現代文・古文の進め方を大学別に整理"),
    "shiga-sugaku": ("滋賀大学", "数学", "文系数学を中心とした進め方を大学別に整理"),
    "tokushima-eigo": ("徳島大学", "英語", "長文読解・記述を中心とした進め方を大学別に整理"),
    "yamagata-eigo": ("山形大学", "英語", "長文読解・記述を中心とした進め方を大学別に整理"),
    "yamaguchi-eigo": ("山口大学", "英語", "長文読解・記述を中心とした進め方を大学別に整理"),
    "yokohama-shiritsu-eigo": ("横浜市立大学", "英語", "長文読解・記述を中心とした進め方を大学別に整理"),
    "ochanomizu-kokugo": ("お茶の水女子大学", "国語", "現代文・古文の進め方を大学別に整理"),
    "ochanomizu-sugaku": ("お茶の水女子大学", "数学", "数学の進め方を大学別に整理"),
}
# slug -> [(source rel, h2 template, body template), ...]  {u}=大学名
SOURCES = {
    "hyogo-kenritsu-eigo": [
        ("specialty/kokkouritsu/index.html", "国公立大学の対策全体とあわせて、{u}の英語も大学別に確認しておく", "国公立大学の英語は大学ごとに出題の重点が異なります。{u}の対策を大学別にまとめました。"),
        ("study-guides/kyotsu-eigo/index.html", "共通テストの英語とあわせて、{u}の二次英語対策も確認しておく", "共通テストと国公立の二次試験では求められる力が異なります。{u}の英語対策をまとめました。"),
    ],
    "kyoto-furitsu-eigo": [
        ("specialty/eigo/index.html", "英語の科目別対策とあわせて、{u}の英語も確認しておく", "科目全体の進め方を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。{u}の英語対策をまとめました。"),
        ("study-guides/eigo-route-juken/index.html", "英語の学習ルートを、志望校別の対策へつなげる", "学習ルートの全体像を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。{u}の英語対策をまとめました。"),
    ],
    "nagoya-shiritsu-eigo": [
        ("specialty/kokkouritsu/index.html", "国公立大学の対策全体とあわせて、{u}の英語も大学別に確認しておく", "国公立大学の英語は大学ごとに出題の重点が異なります。{u}の対策を大学別にまとめました。"),
        ("study-guides/eigo-listening-taisaku/index.html", "リスニング対策とあわせて、{u}の英語も確認しておく", "聞く力と読む・書く力は合わせて伸ばす設計が大切です。{u}の英語対策をまとめました。"),
    ],
    "osaka-kouritsu-eigo": [
        ("study-guides/eigo-chobun-yomenai/index.html", "英語長文が読めない悩みを、{u}の対策へつなげる", "長文の読み方を立て直したら、志望校の出題傾向に合わせた演習へ進みます。{u}の英語対策をまとめました。"),
        ("study-guides/march-eigo/index.html", "私立大学の英語対策と比較しながら、{u}の英語も確認しておく", "私立と国公立では英語の出題の形が異なります。併願を考える場合は国公立側の対策も押さえておきます。{u}の英語対策をまとめました。"),
    ],
    "osaka-kouritsu-kokugo": [
        ("specialty/kokugo/index.html", "国語の科目別対策とあわせて、{u}の国語も確認しておく", "科目全体の進め方を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。{u}の国語対策をまとめました。"),
        ("study-guides/kokugo-route-juken/index.html", "国語の学習ルートを、志望校別の対策へつなげる", "学習ルートの全体像を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。{u}の国語対策をまとめました。"),
    ],
    "shiga-sugaku": [
        ("specialty/sugaku/index.html", "数学の科目別対策とあわせて、{u}の数学も確認しておく", "科目全体の進め方を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。{u}の数学対策をまとめました。"),
        ("study-guides/sugaku-route-juken/index.html", "数学の学習ルートを、志望校別の対策へつなげる", "学習ルートの全体像を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。{u}の数学対策をまとめました。"),
    ],
    "tokushima-eigo": [
        ("kyotsu/eigo/index.html", "共通テスト英語の対策とあわせて、{u}の二次英語も確認しておく", "共通テストの先にある二次試験の英語は、早めに出題形式を知っておくことが大切です。{u}の英語対策をまとめました。"),
        ("study-guides/kankandoritsu-eigo/index.html", "私立大学の英語対策と比較しながら、{u}の英語も確認しておく", "私立と国公立では英語の出題の形が異なります。併願を考える場合は国公立側の対策も押さえておきます。{u}の英語対策をまとめました。"),
    ],
    "yamagata-eigo": [
        ("study-guides/kou1-eigo/index.html", "早い学年からの英語の積み上げを、{u}の対策へつなげる", "早めに志望校の出題形式を知っておくと、学年ごとの学習の優先順位が決めやすくなります。{u}の英語対策をまとめました。"),
        ("study-guides/eigo-gaibu-kentei-nyushi/index.html", "英語外部検定の利用を考えるときに、{u}の英語も確認しておく", "検定利用の有無や扱いは大学・学部ごとに異なります。一般の英語対策とあわせて、{u}の英語対策をまとめました。"),
    ],
    "yamaguchi-eigo": [
        ("study-guides/kou2-eigo/index.html", "高2の英語の進め方を、{u}の対策へつなげる", "高2のうちに志望校の出題形式を知っておくと、高3の演習計画が立てやすくなります。{u}の英語対策をまとめました。"),
        ("study-guides/soukei-eigo/index.html", "難関大学の英語対策とあわせて、{u}の英語も確認しておく", "記述中心の二次英語は、大学ごとの出題形式に合わせた練習が必要です。{u}の英語対策をまとめました。"),
    ],
    "yokohama-shiritsu-eigo": [
        ("study-guides/eigo-jiyu-eisakubun/index.html", "自由英作文の練習とあわせて、{u}の英語も確認しておく", "英作文を含む二次英語は、大学ごとの出題形式に合わせた練習が必要です。{u}の英語対策をまとめました。"),
        ("study-guides/kokusai-gakubu-eigo-kentei/index.html", "国際系学部の英語・検定を考えるときに、{u}の英語も確認しておく", "英語の比重が高い学部を考える場合は、大学ごとの出題形式の確認が欠かせません。{u}の英語対策をまとめました。"),
    ],
    "ochanomizu-kokugo": [
        ("specialty/joshi/index.html", "女子大学の対策全体とあわせて、{u}の国語も確認しておく", "女子大学の国語は大学ごとに出題の重点が異なります。{u}の国語対策をまとめました。"),
        ("study-guides/gendaibun-yomikata/index.html", "現代文の読み方を、志望校別の対策へつなげる", "読み方の型を押さえたら、志望校ごとの出題傾向に合わせた演習へ進みます。{u}の国語対策をまとめました。"),
    ],
    "ochanomizu-sugaku": [
        ("specialty/joshi/index.html", "女子大学の対策全体とあわせて、{u}の数学も確認しておく", "女子大学の数学は大学ごとに出題の重点が異なります。{u}の数学対策をまとめました。"),
        ("study-guides/math-self-solve/index.html", "数学を自力で解く力を、志望校別の対策へつなげる", "解く力の土台ができたら、志望校ごとの出題傾向に合わせた演習へ進みます。{u}の数学対策をまとめました。"),
    ],
}
SECTIONS = []
for slug, (uname, subj, desc) in TARGETS.items():
    href = f"/specialty/{slug}/"
    label = f"{uname}の{subj}対策"
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r561-{slug}-{tag}", h2t.format(u=uname), bodyt.format(u=uname), href, label, desc, lead)))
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
