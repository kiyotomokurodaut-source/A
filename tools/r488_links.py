#!/usr/bin/env python3
"""r488: 被リンク最弱6件（日東駒専・産近甲龍の少科目方式／推薦合格後の一般継続／滑り止め校数／中学受験偏差値／中学受験漢字・語彙／予備校いつから）の弱リンク補完。冪等。
最弱の /book/（4件）は r481 で補完済み、/business/ai-training/（6件）はAI講習販売停止（2026-12-18）のため対象外とし、その次の最弱6件へ強い関連ページから文脈リンクを配線する。数値・実績の新規主張は入れない。"""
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
SECTIONS = [
    ("specialty/nitto-komasen/index.html", "r488-nitto-hoshiki",
     sec("r488-nitto-hoshiki", "日東駒専を目指す方へ：数学なし・2教科で受けられる方式も先に洗い出す",
         "志望校を固める前に、教科負担の軽い方式があるかどうかを洗い出しておくと、併願の組み立てと科目配分の判断がしやすくなります。",
         "/specialty/nitto-sankin-hoshiki/", "日東駒専・産近甲龍で数学なし・2教科で受けられる方式", "少科目で受けられる方式の探し方と比較の観点", L)),
    ("specialty/sankinkoryu/index.html", "r488-sankin-hoshiki",
     sec("r488-sankin-hoshiki", "産近甲龍を目指す方へ：2教科型など少科目の方式を併願設計に組み込む",
         "産近甲龍の中にも科目負担の軽い方式があります。得意科目を活かせる方式を先に把握してから、併願の日程と科目配分を決めてください。",
         "/specialty/nitto-sankin-hoshiki/", "日東駒専・産近甲龍で数学なし・2教科で受けられる方式", "少科目で受けられる方式の探し方と比較の観点", L)),
    ("specialty/suisen/index.html", "r488-suisen-gokakugo",
     sec("r488-suisen-gokakugo", "推薦で合格した後のことも先に決めておく：一般の勉強を続けるかの判断軸",
         "推薦の結果が出た後に一般受験の勉強を続けるかどうかは、合格先への納得度と残り期間で判断が変わります。出願前に判断の順番を知っておくと、結果発表後に迷いません。",
         "/study-guides/suisen-gokaku-go/", "推薦で合格した後に一般の勉強を続けるか", "判断の順番と続ける場合の配分", L)),
    ("study-guides/gokaku-go-nyugaku-mae/index.html", "r488-nyugakumae-suisen",
     sec("r488-nyugakumae-suisen", "推薦合格後の入学前準備を考える方へ：まず一般継続の判断を終えてから",
         "入学前の準備に入る前に、一般受験の勉強を続けるのかどうかの判断を家庭で終えておくと、残りの期間の使い方が定まります。",
         "/study-guides/suisen-gokaku-go/", "推薦で合格した後に一般の勉強を続けるか", "判断の順番と続ける場合の配分", L)),
    ("study-guides/suberidome-nashi/index.html", "r488-nashi-nankou",
     sec("r488-nashi-nankou", "滑り止めの置き方で迷う方へ：受ける校数を数と日程と費用で決める",
         "滑り止めを置く場合でも、何校受けるかは感覚ではなく、日程の重なりと費用と本人の負担で決めるのが安全です。決め方の順番を確認してください。",
         "/study-guides/suberidome-nankou/", "滑り止めは何校受けるか", "数と日程と費用で決める順番", L)),
    ("study-guides/heiganko-kimekata/index.html", "r488-kimekata-nankou",
     sec("r488-kimekata-nankou", "併願校の決め方とあわせて：滑り止めの校数の目安も先に決める",
         "併願校の組み立てでは、滑り止めを何校置くかを先に決めると、日程と費用の見積もりがぶれません。校数の決め方もあわせて確認してください。",
         "/study-guides/suberidome-nankou/", "滑り止めは何校受けるか", "数と日程と費用で決める順番", L)),
    ("chugaku-juken/index.html", "r488-chugaku-hensachi",
     sec("r488-chugaku-hensachi", "中学受験の偏差値の読み方で迷う方へ：上げ方の理由と順番から整える",
         "偏差値は結果の数字だけでなく、どの単元・どの失点で下がっているかを読むことが先です。上げ方の理由と取り組む順番を確認してください。",
         "/chugaku-juken/hensachi/", "中学受験の偏差値の上げ方", "下がる理由と上げる順番", L)),
    ("chugaku-juken/moshi-fukushu/index.html", "r488-moshi-hensachi",
     sec("r488-moshi-hensachi", "模試の復習とあわせて：偏差値を上げる順番を決めてから直しに入る",
         "模試の判定と偏差値は、直しの優先順位を決める材料です。偏差値が下がる理由と上げる順番を押さえてから復習計画を立ててください。",
         "/chugaku-juken/hensachi/", "中学受験の偏差値の上げ方", "下がる理由と上げる順番", L)),
    ("chugaku-juken/kokugo-kijutsu/index.html", "r488-kijutsu-kanji",
     sec("r488-kijutsu-kanji", "国語の記述とあわせて：漢字・語彙の土台を回し方から整える",
         "記述の得点は、漢字と語彙の土台が安定して初めて伸びます。覚え方と回し方を先に整えてから記述練習の量を増やしてください。",
         "/chugaku-juken/kokugo-kanji-goi/", "中学受験国語の漢字・語彙", "覚え方と回し方", L)),
    ("chugaku-juken/kakomon/index.html", "r488-kakomon-kanji",
     sec("r488-kakomon-kanji", "過去問演習に入る前に：漢字・語彙の抜けを先に埋めておく",
         "過去問で国語の失点が目立つ場合、本文の難しさより漢字・語彙の抜けが原因のことがあります。演習と並行する覚え方と回し方を確認してください。",
         "/chugaku-juken/kokugo-kanji-goi/", "中学受験国語の漢字・語彙", "覚え方と回し方", L)),
    ("daigaku-juken/index.html", "r488-daigaku-itsukara",
     sec("r488-daigaku-itsukara", "大学受験の塾選びの前に：予備校・塾をいつから始めるかの目安",
         "塾の形態を比べる前に、学年ごとに始める時期の目安を知っておくと、焦って決めずに済みます。高1・高2・高3・浪人別の時期を確認してください。",
         "/daigaku-juken/itsukara/", "予備校はいつから始めるか", "高1・高2・高3・浪人別の時期の目安", L)),
    ("study-guides/spring-break-shin-kou3/index.html", "r488-shinkou3-itsukara",
     sec("r488-shinkou3-itsukara", "新高3の春を迎える方へ：塾を始める時期の判断もこのタイミングで",
         "春休みの計画とあわせて、塾や予備校を始めるならいつからがよいかを学年別に確認しておくと、スタートの遅れを防げます。",
         "/daigaku-juken/itsukara/", "予備校はいつから始めるか", "高1・高2・高3・浪人別の時期の目安", L)),
]

def add_section(rel, sec_id, section):
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    if sec_id in s:
        print(f"{rel}: already present, skip")
        return 0
    anchor = '<section id="faq">'
    assert s.count(anchor) == 1, f"{rel}: faq anchor count = {s.count(anchor)}"
    s = s.replace(anchor, section.lstrip("\n") + anchor, 1)
    p.write_text(s, encoding="utf-8")
    print(f"{rel}: inserted {sec_id}")
    return 1

if __name__ == "__main__":
    total = 0
    for rel, sec_id, section in SECTIONS:
        total += add_section(rel, sec_id, section)
    print("total changes:", total)
