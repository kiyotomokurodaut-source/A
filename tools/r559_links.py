#!/usr/bin/env python3
"""r559: Gemini新規科目ページ（被リンク2件帯15件）への文脈リンク補完。冪等。
リンク元が親大学ページ＋大学群オンライン塾ページのみだった国語・英語・数学の
大学別ページ15件へ、大学群×科目ハブ・科目ハブ・勉強法ガイドから各+2を配線する。
数値・実績の新規主張は入れない。東京理科大は理科指導対象外の分担前提を維持。"""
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
AOYAMA_K = ("/specialty/aoyama-gakuin-kokugo/", "青山学院大学の国語対策", "現代文・古文の進め方を大学別に整理")
CHUO_K = ("/specialty/chuo-kokugo/", "中央大学の国語対策", "学部ごとの出題傾向に合わせた進め方")
HOSEI_K = ("/specialty/hosei-kokugo/", "法政大学の国語対策", "方式ごとの出題傾向に合わせた進め方")
MEIJI_K = ("/specialty/meiji-kokugo/", "明治大学の国語対策", "現代文・古文・漢文の進め方を大学別に整理")
RIKKYO_K = ("/specialty/rikkyo-kokugo/", "立教大学の国語対策", "学部ごとの出題傾向に合わせた進め方")
DOSHISHA_E = ("/specialty/doshisha-eigo/", "同志社大学の英語対策", "長文読解を中心とした進め方")
DOSHISHA_K = ("/specialty/doshisha-kokugo/", "同志社大学の国語対策", "現代文・古文の進め方を大学別に整理")
KANSAI_E = ("/specialty/kansai-eigo/", "関西大学の英語対策", "学部ごとの出題傾向に合わせた進め方")
KANSAI_K = ("/specialty/kansai-kokugo/", "関西大学の国語対策", "学部ごとの出題傾向に合わせた進め方")
KWANSEI_E = ("/specialty/kwansei-gakuin-eigo/", "関西学院大学の英語対策", "長文読解を中心とした進め方")
KWANSEI_K = ("/specialty/kwansei-gakuin-kokugo/", "関西学院大学の国語対策", "現代文・古文の進め方を大学別に整理")
RITSU_E = ("/specialty/ritsumeikan-eigo/", "立命館大学の英語対策", "方式ごとの出題傾向に合わせた進め方")
RITSU_K = ("/specialty/ritsumeikan-kokugo/", "立命館大学の国語対策", "方式ごとの出題傾向に合わせた進め方")
RIKA_E = ("/specialty/tokyo-rika-eigo/", "東京理科大学の英語対策", "英語の得点力を上げる進め方（理科は指導対象外のため分担前提）")
RIKA_M = ("/specialty/tokyo-rika-sugaku/", "東京理科大学の数学対策", "数学の演習の進め方（理科は指導対象外のため分担前提）")
SECTIONS = [
    ("specialty/march-kokugo/index.html", sec("r559-marchk-aoyama", "MARCHの国語対策とあわせて、青山学院大学の国語も大学別に確認しておく", "MARCHの国語は大学ごとに出題の重点が異なります。青山学院大学の対策を大学別にまとめました。", *AOYAMA_K, L)),
    ("study-guides/kokugo-route-juken/index.html", sec("r559-route-aoyama", "国語の学習ルートを、志望校別の対策へつなげる", "学習ルートの全体像を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。青山学院大学の国語対策をまとめました。", *AOYAMA_K, L2)),
    ("specialty/march-kokugo/index.html", sec("r559-marchk-chuo", "MARCHの国語対策とあわせて、中央大学の国語も学部別に確認しておく", "中央大学の国語は学部ごとに出題傾向が異なります。大学別の対策をまとめました。", *CHUO_K, L)),
    ("study-guides/gendaibun-yomikata/index.html", sec("r559-gendaibun-chuo", "現代文の読み方を固めたら、中央大学の国語対策へつなげる", "読み方の型が固まったら、志望校の出題傾向に合わせた演習へ進みます。中央大学の国語対策をまとめました。", *CHUO_K, L2)),
    ("specialty/march/index.html", sec("r559-march-hosei", "MARCHの対策とあわせて、法政大学の国語も方式別に確認しておく", "法政大学の国語は方式ごとに出題の形が異なります。方式別の対策をまとめました。", *HOSEI_K, L)),
    ("study-guides/kyotsu-kokugo/index.html", sec("r559-kyotsu-hosei", "共通テストの国語とあわせて、私立大学の国語対策も確認しておく", "共通テストと私立一般では求められる力が異なります。法政大学の国語対策をまとめました。", *HOSEI_K, L2)),
    ("specialty/march-kokugo/index.html", sec("r559-marchk-meiji", "MARCHの国語対策とあわせて、明治大学の国語も大学別に確認しておく", "明治大学の国語は現代文・古文・漢文のバランスを見た対策が必要です。大学別の進め方をまとめました。", *MEIJI_K, L)),
    ("study-guides/kokugo-jikan-haibun/index.html", sec("r559-jikan-meiji", "国語の時間配分を考えるときに、明治大学の国語対策も確認しておく", "時間配分の設計には、志望校の出題形式を知ることが役立ちます。明治大学の国語対策をまとめました。", *MEIJI_K, L2)),
    ("specialty/march/index.html", sec("r559-march-rikkyo", "MARCHの対策とあわせて、立教大学の国語も学部別に確認しておく", "立教大学の国語は学部ごとに出題傾向が異なります。大学別の対策をまとめました。", *RIKKYO_K, L)),
    ("study-guides/kobun-tango-bunpo/index.html", sec("r559-kobun-rikkyo", "古文の基礎を固めたら、立教大学の国語対策へつなげる", "単語と文法の基礎が固まったら、志望校の出題傾向に合わせた演習へ進みます。立教大学の国語対策をまとめました。", *RIKKYO_K, L2)),
    ("specialty/kankandoritsu-eigo/index.html", sec("r559-kankane-doshisha", "関関同立の英語対策とあわせて、同志社大学の英語も大学別に確認しておく", "関関同立の英語は大学ごとに出題の重点が異なります。同志社大学の対策を大学別にまとめました。", *DOSHISHA_E, L)),
    ("study-guides/eigo-route-juken/index.html", sec("r559-route-doshisha-e", "英語の学習ルートを、志望校別の対策へつなげる", "学習ルートの全体像を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。同志社大学の英語対策をまとめました。", *DOSHISHA_E, L2)),
    ("specialty/kankandoritsu-kokugo/index.html", sec("r559-kankank-doshisha", "関関同立の国語対策とあわせて、同志社大学の国語も大学別に確認しておく", "関関同立の国語は大学ごとに出題の重点が異なります。同志社大学の対策を大学別にまとめました。", *DOSHISHA_K, L)),
    ("study-guides/kyotsu-gendaibun/index.html", sec("r559-gendaibun-doshisha", "共通テストの現代文とあわせて、私立大学の国語対策も確認しておく", "共通テストと私立一般では求められる力が異なります。同志社大学の国語対策をまとめました。", *DOSHISHA_K, L2)),
    ("specialty/kankandoritsu-eigo/index.html", sec("r559-kankane-kansai", "関関同立の英語対策とあわせて、関西大学の英語も学部別に確認しておく", "関西大学の英語は学部ごとに出題傾向が異なります。大学別の対策をまとめました。", *KANSAI_E, L)),
    ("study-guides/kyotsu-eigo/index.html", sec("r559-kyotsu-kansai-e", "共通テストの英語とあわせて、私立大学の英語対策も確認しておく", "共通テストと私立一般では求められる力が異なります。関西大学の英語対策をまとめました。", *KANSAI_E, L2)),
    ("specialty/kankandoritsu-kokugo/index.html", sec("r559-kankank-kansai", "関関同立の国語対策とあわせて、関西大学の国語も学部別に確認しておく", "関西大学の国語は学部ごとに出題傾向が異なります。大学別の対策をまとめました。", *KANSAI_K, L)),
    ("study-guides/kanbun-yomikata-taisaku/index.html", sec("r559-kanbun-kansai", "漢文の読み方を固めたら、関西大学の国語対策へつなげる", "読み方の型が固まったら、志望校の出題傾向に合わせた演習へ進みます。関西大学の国語対策をまとめました。", *KANSAI_K, L2)),
    ("specialty/kankandoritsu/index.html", sec("r559-kankan-kwansei-e", "関関同立の対策とあわせて、関西学院大学の英語も大学別に確認しておく", "関西学院大学の英語は長文読解を中心とした対策が必要です。大学別の進め方をまとめました。", *KWANSEI_E, L)),
    ("study-guides/eigo-chobun-yomenai/index.html", sec("r559-chobun-kwansei", "英語長文が読めない悩みを、関西学院大学の対策へつなげる", "長文の読み方を立て直したら、志望校の出題傾向に合わせた演習へ進みます。関西学院大学の英語対策をまとめました。", *KWANSEI_E, L2)),
    ("specialty/kankandoritsu/index.html", sec("r559-kankan-kwansei-k", "関関同立の対策とあわせて、関西学院大学の国語も大学別に確認しておく", "関西学院大学の国語は現代文・古文の進め方を大学別に整理することが大切です。大学別の対策をまとめました。", *KWANSEI_K, L)),
    ("specialty/kokugo/index.html", sec("r559-kokugo-kwansei", "国語の科目別対策とあわせて、関西学院大学の国語も確認しておく", "科目全体の進め方を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。関西学院大学の国語対策をまとめました。", *KWANSEI_K, L2)),
    ("study-guides/kankandoritsu-eigo/index.html", sec("r559-guide-ritsu-e", "関関同立の英語の進め方とあわせて、立命館大学の英語も方式別に確認しておく", "立命館大学の英語は方式ごとに出題の形が異なります。方式別の対策をまとめました。", *RITSU_E, L)),
    ("specialty/eigo/index.html", sec("r559-eigo-ritsu", "英語の科目別対策とあわせて、立命館大学の英語も確認しておく", "科目全体の進め方を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。立命館大学の英語対策をまとめました。", *RITSU_E, L2)),
    ("specialty/kankandoritsu-kokugo/index.html", sec("r559-kankank-ritsu", "関関同立の国語対策とあわせて、立命館大学の国語も方式別に確認しておく", "立命館大学の国語は方式ごとに出題の形が異なります。方式別の対策をまとめました。", *RITSU_K, L)),
    ("study-guides/kobun-shugo-hakaku/index.html", sec("r559-kobun-ritsu", "古文の基礎を固めたら、立命館大学の国語対策へつなげる", "主語の把握など古文の型が固まったら、志望校の出題傾向に合わせた演習へ進みます。立命館大学の国語対策をまとめました。", *RITSU_K, L2)),
    ("study-guides/soukei-eigo/index.html", sec("r559-soukei-rika-e", "難関私立の英語対策とあわせて、東京理科大学の英語も確認しておく", "東京理科大学の入試では英語の得点力が土台になります。理科は指導対象外のため学校・予備校との分担を前提に、英語の対策をまとめました。", *RIKA_E, L)),
    ("specialty/eigo/index.html", sec("r559-eigo-rika", "英語の科目別対策とあわせて、東京理科大学の英語も確認しておく", "科目全体の進め方を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。東京理科大学の英語対策をまとめました。", *RIKA_E, L2)),
    ("specialty/sugaku/index.html", sec("r559-sugaku-rika", "数学の科目別対策とあわせて、東京理科大学の数学も確認しておく", "科目全体の進め方を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。東京理科大学の数学対策をまとめました。", *RIKA_M, L)),
    ("study-guides/sugaku-route-juken/index.html", sec("r559-route-rika-m", "数学の学習ルートを、志望校別の対策へつなげる", "学習ルートの全体像を押さえたら、志望校ごとの出題傾向に合わせた対策へ進みます。東京理科大学の数学対策をまとめました。", *RIKA_M, L2)),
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
