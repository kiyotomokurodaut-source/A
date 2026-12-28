#!/usr/bin/env python3
"""r558: Gemini新規科目ページ（被リンク1件帯10件）への文脈リンク補完。冪等。
親大学ページが唯一のリンク元だった日本史・世界史の大学別ページ10件へ、
大学群ハブ・大学群×科目ハブ・勉強法ガイドから各+2を配線する。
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
AOYAMA = ("/specialty/aoyama-gakuin-nihonshi/", "青山学院大学の日本史対策", "学部ごとの出題傾向に合わせた進め方")
CHUO = ("/specialty/chuo-nihonshi/", "中央大学の日本史対策", "学部ごとの出題傾向に合わせた進め方")
HOSEI = ("/specialty/hosei-nihonshi/", "法政大学の日本史対策", "方式ごとの出題傾向に合わせた進め方")
MEIJI_N = ("/specialty/meiji-nihonshi/", "明治大学の日本史対策", "史料・文化史を含む進め方")
RIKKYO = ("/specialty/rikkyo-nihonshi/", "立教大学の日本史対策", "学部ごとの出題傾向に合わせた進め方")
DOSHISHA_N = ("/specialty/doshisha-nihonshi/", "同志社大学の日本史対策", "学部ごとの出題傾向に合わせた進め方")
KANSAI = ("/specialty/kansai-nihonshi/", "関西大学の日本史対策", "学部ごとの出題傾向に合わせた進め方")
RITSU = ("/specialty/ritsumeikan-nihonshi/", "立命館大学の日本史対策", "方式ごとの出題傾向に合わせた進め方")
DOSHISHA_S = ("/specialty/doshisha-sekaishi/", "同志社大学の世界史対策", "用語記述を含む進め方")
MEIJI_S = ("/specialty/meiji-sekaishi/", "明治大学の世界史対策", "通史とテーマ史の進め方")
SECTIONS = [
    ("specialty/march-nihonshi/index.html", sec("r558-marchn-aoyama", "MARCHの日本史対策とあわせて、青山学院大学の日本史も大学別に確認しておく", "MARCHの日本史は大学ごとに出題の重点が異なります。青山学院大学の対策を大学別にまとめました。", *AOYAMA, L)),
    ("study-guides/nihonshi-route-juken/index.html", sec("r558-route-aoyama", "日本史の学習ルートを、志望校別の対策へつなげる", "学習ルートの全体像を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。青山学院大学の日本史対策をまとめました。", *AOYAMA, L2)),
    ("specialty/march/index.html", sec("r558-march-chuo", "MARCHの対策とあわせて、中央大学の日本史も大学別に確認しておく", "MARCHの中でも中央大学の日本史は学部ごとに出題傾向が異なります。大学別の対策をまとめました。", *CHUO, L)),
    ("study-guides/nihonshi-nagare/index.html", sec("r558-nagare-chuo", "日本史の流れの学習を、志望校別の対策へつなげる", "通史の流れを固めたら、志望校の出題傾向に合わせた演習へ進みます。中央大学の日本史対策をまとめました。", *CHUO, L2)),
    ("specialty/march-nihonshi/index.html", sec("r558-marchn-hosei", "MARCHの日本史対策とあわせて、法政大学の日本史も方式別に確認しておく", "法政大学の日本史は方式ごとに出題の形が異なります。方式別の対策をまとめました。", *HOSEI, L)),
    ("study-guides/kyotsu-nihonshi/index.html", sec("r558-kyotsu-hosei", "共通テストの日本史とあわせて、私立大学の日本史対策も確認しておく", "共通テストと私立一般では求められる力が異なります。法政大学の日本史対策をまとめました。", *HOSEI, L2)),
    ("specialty/march/index.html", sec("r558-march-meiji", "MARCHの対策とあわせて、明治大学の日本史も大学別に確認しておく", "明治大学の日本史は史料問題や文化史を含む対策が必要です。大学別の進め方をまとめました。", *MEIJI_N, L)),
    ("study-guides/nihonshi-ronjutsu-taisaku/index.html", sec("r558-ronjutsu-meiji", "日本史の論述対策とあわせて、明治大学の日本史も確認しておく", "記述・論述の型を持つことは、私立大学の日本史でも得点の土台になります。明治大学の日本史対策をまとめました。", *MEIJI_N, L2)),
    ("specialty/march-nihonshi/index.html", sec("r558-marchn-rikkyo", "MARCHの日本史対策とあわせて、立教大学の日本史も大学別に確認しておく", "立教大学の日本史は学部ごとに出題傾向が異なります。大学別の対策をまとめました。", *RIKKYO, L)),
    ("study-guides/nihonshi-sekaishi-erabikata/index.html", sec("r558-erabikata-rikkyo", "日本史・世界史の選択を考えるときに、立教大学の日本史対策も確認しておく", "科目選択の判断には、志望校の出題傾向を知ることが役立ちます。立教大学の日本史対策をまとめました。", *RIKKYO, L2)),
    ("specialty/kankandoritsu-nihonshi/index.html", sec("r558-kankan-doshisha", "関関同立の日本史対策とあわせて、同志社大学の日本史も大学別に確認しておく", "関関同立の日本史は大学ごとに出題の重点が異なります。同志社大学の対策を大学別にまとめました。", *DOSHISHA_N, L)),
    ("study-guides/nihonshi-route-juken/index.html", sec("r558-route-doshisha", "日本史の学習ルートから、同志社大学の対策へつなげる", "学習ルートの全体像を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。同志社大学の日本史対策をまとめました。", *DOSHISHA_N, L2)),
    ("specialty/kankandoritsu-nihonshi/index.html", sec("r558-kankan-kansai", "関関同立の日本史対策とあわせて、関西大学の日本史も大学別に確認しておく", "関西大学の日本史は学部ごとに出題傾向が異なります。大学別の対策をまとめました。", *KANSAI, L)),
    ("study-guides/nihonshi-nagare/index.html", sec("r558-nagare-kansai", "日本史の流れの学習を、関西大学の対策へつなげる", "通史の流れを固めたら、志望校の出題傾向に合わせた演習へ進みます。関西大学の日本史対策をまとめました。", *KANSAI, L2)),
    ("specialty/kankandoritsu/index.html", sec("r558-kankan-ritsu", "関関同立の対策とあわせて、立命館大学の日本史も方式別に確認しておく", "立命館大学の日本史は方式ごとに出題の形が異なります。方式別の対策をまとめました。", *RITSU, L)),
    ("study-guides/kyotsu-nihonshi/index.html", sec("r558-kyotsu-ritsu", "共通テストの日本史とあわせて、立命館大学の日本史対策も確認しておく", "共通テストと私立一般では求められる力が異なります。立命館大学の日本史対策をまとめました。", *RITSU, L2)),
    ("specialty/kankandoritsu-sekaishi/index.html", sec("r558-kankans-doshisha", "関関同立の世界史対策とあわせて、同志社大学の世界史も大学別に確認しておく", "同志社大学の世界史は用語記述を含む対策が必要です。大学別の進め方をまとめました。", *DOSHISHA_S, L)),
    ("study-guides/sekaishi-yoko/index.html", sec("r558-yoko-doshisha", "世界史の横のつながりの学習を、同志社大学の対策へつなげる", "地域を横断する見方が固まると、志望校の出題への対応力が上がります。同志社大学の世界史対策をまとめました。", *DOSHISHA_S, L2)),
    ("specialty/march-sekaishi/index.html", sec("r558-marchs-meiji", "MARCHの世界史対策とあわせて、明治大学の世界史も大学別に確認しておく", "明治大学の世界史は通史とテーマ史の両面から対策が必要です。大学別の進め方をまとめました。", *MEIJI_S, L)),
    ("study-guides/sekaishi-route-juken/index.html", sec("r558-route-meiji-s", "世界史の学習ルートを、明治大学の対策へつなげる", "学習ルートの全体像を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。明治大学の世界史対策をまとめました。", *MEIJI_S, L2)),
]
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
