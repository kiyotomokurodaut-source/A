#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r56（2026-11-30）: SEO弱点強化ウェーブの既存ページ編集。

対象（順位監査 2026-11-29 の残り改善候補から）:
  1. #39「共通テスト 数学 時間配分」受け集約の仕上げ:
     ハブ /study-guides/kyotsu-math-time/ に「記録して直す」節＋FAQ1問を
     追加し、/specialty/kyotsu-test/ のガイド表からハブへの行を追加。
     （ハブ自体と個別ページとの相互リンクは設置済みのため重複させない）
  2. #8「大学受験 塾 変える」・#16「塾 いつから 大学受験」・#15「塾 行くべきか」:
     /juku/ に「変えるべきサインと判断手順」の節と「学年別の開始時期の表」の
     節を追加し、FAQを3問追加（可視FAQとFAQPage JSON-LDを同期）。
     #15 は既存の「向いている・向いていない」表があるため本文節は追加せず
     FAQで意図を受ける。
  3. 公開直後ページへの内部リンク点検（インデックス定着）:
     /specialty/kyotsu-test/ → kyotsu-1month-left（0件だった）
     /specialty/sogogata/ → hyotei-heikin / kounai-senko / suisen-fugoukaku
     （いずれも0件だった）
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import r51_head_kw as R51  # noqa: E402

load, save, once = R51.load, R51.save, R51.once


# ------------------------------------------------------- kyotsu-math-time
def math_time() -> None:
    rel = "study-guides/kyotsu-math-time"
    p, html = load(rel)

    toc_old = ('<li><a href="#sec-6">まとめ：配分は科目ごとに決め、通しで確かめる</a></li>')
    html = once(html, toc_old,
                toc_old + '<li><a href="#sec-7">配分は、解いた直後に記録して直す</a></li>',
                "math-time toc")

    section = (
        '<section id="sec-7"><h2>配分は、解いた直後に記録して直す</h2>'
        '<p>配分は、決めただけでは身につきません。通しで解いた直後に「予定と実績の差」を'
        '記録すると、次回の配分の直し方が具体的になります。記録する項目は少なくて'
        'かまいません。大問ごとに、予定時間・実際にかかった時間・差が出た理由の3点を'
        '書きます。</p>'
        '<div class="table-scroll"><table class="guide-table">'
        '<caption>時間配分の記録（1回分）</caption>'
        '<thead><tr><th scope="col">記録する項目</th><th scope="col">書く内容</th></tr></thead>'
        '<tbody>'
        '<tr><td>大問ごとの予定と実績</td><td>予定◯分／実績◯分。差が最も大きい大問に印をつける</td></tr>'
        '<tr><td>差が出た理由</td><td>計算で止まった／方針選びで迷った／見直しに戻れなかった、など一言で</td></tr>'
        '<tr><td>次回に変える配分</td><td>崩れた大問の配分だけを直す。全体を作り直さない</td></tr>'
        '</tbody></table></div>'
        '<p>2回分たまると、計算で止まるのか、方針選びで迷うのか、自分の詰まり方の傾向が'
        '見えてきます。配分の見直しは2回に1回程度で十分です。記録をもとに直した配分で'
        'もう一度通しで解き、差が縮んだかを確認してください。</p>'
        '</section>\n'
    )
    html = once(html, '<section id="faq">', section + '<section id="faq">',
                "math-time section")

    # FAQ は h3/p 形式（このページの作法）。可視と JSON-LD を同期させる。
    q = "時間配分の記録は、どう取ればいいですか？"
    a = ("通しで解いた直後に、大問ごとの予定時間・実際にかかった時間・差が出た理由を書きます。"
         "2回分たまると、計算で止まるのか方針選びで迷うのか、自分の詰まり方の傾向が見えます。"
         "配分はその記録をもとに、大きく崩れた大問から直します。")
    start = html.index('<section id="faq">')
    end = html.index("</section>", start)
    html = html[:end] + f"<h3>{q}</h3><p>{a}</p>" + html[end:]
    m, data, node = R51.find_faqpage(html)
    assert node is not None, "math-time: FAQPage node missing"
    node["mainEntity"].append(
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": a}})
    html = R51.put_graph(html, m, data)

    save(p, html)
    # 検証: 可視FAQ（h3/p）と JSON-LD の一致
    _, html2 = load(rel)
    s2 = html2.index('<section id="faq">')
    e2 = html2.index("</section>", s2)
    sec = html2[s2:e2]
    visible = [(re.sub(r"<[^>]+>", "", x).strip(), re.sub(r"<[^>]+>", "", y).strip())
               for x, y in re.findall(r"<h3>(.*?)</h3><p>(.*?)</p>", sec, re.S)]
    _, _, node2 = R51.find_faqpage(html2)
    ld = [(e["name"], e["acceptedAnswer"]["text"]) for e in node2["mainEntity"]]
    assert visible == ld, f"math-time FAQ sync mismatch\n{visible}\nvs\n{ld}"
    print(f"  FAQ sync OK: {rel} ({len(ld)}問)")


# ------------------------------------------------------------------- juku
def juku() -> None:
    rel = "juku"
    p, html = load(rel)

    toc_old = '<li><a href="#diagnosis">無料受験戦略診断</a></li>'
    html = once(html, toc_old,
                toc_old + '<li><a href="#change-juku">塾を変えるべきかの判断</a></li>'
                          '<li><a href="#start-timing">塾はいつから通うか</a></li>',
                "juku toc")

    sections = (
        '<section id="change-juku"><h2>塾を変えるべきかは、サインと不足の特定で判断する</h2>'
        '<p>今の塾に不満があっても、変えることが正解とは限りません。不足しているものが'
        '質問対応や計画の管理なら、今の塾を続けながら補う方法もあります。まず、次の'
        'サインが複数当てはまるかを確認してください。</p>'
        '<ul>'
        '<li>授業の進度についていけず、分からない単元が積み上がっている</li>'
        '<li>質問しても、その場限りで「なぜ間違えたか」の整理が残らない</li>'
        '<li>授業のない日に何を勉強するか、計画が示されない</li>'
        '<li>模試や答案を見て、次にやることを具体的に決めてもらえない</li>'
        '<li>担当が頻繁に変わり、自分の弱点を把握している人がいない</li>'
        '</ul>'
        '<p>当てはまる場合は、(1)不足している支援を1つに絞る、(2)今の塾でその支援を'
        '受けられないか確認する、(3)受けられないなら、不足を補える形の塾に変える、'
        'の順で判断します。変える時期は、定期テストや模試の区切りが目安です。学期の'
        '途中で変える場合も、直近の答案と進度を引き継げば、無駄は小さくできます。</p>'
        '</section>'
        '<section id="start-timing"><h2>塾はいつから通うか：学年別の目安</h2>'
        '<p>「いつから塾に通うべきか」に一律の正解はありませんが、学年ごとに、始める'
        'ことで得られるものは変わります。目安は次のとおりです。</p>'
        '<div class="table-scroll"><table class="guide-table">'
        '<caption>学年別の、塾を始める目安と優先すること</caption>'
        '<thead><tr><th scope="col">学年</th><th scope="col">始める目安</th>'
        '<th scope="col">優先すること</th></tr></thead><tbody>'
        '<tr><td>高1</td><td>学校の授業につまずき始めた時点</td>'
        '<td>英語・数学の基礎と、定期テストへの対応</td></tr>'
        '<tr><td>高2</td><td>志望校を意識し始めた時点。遅くとも高2の冬まで</td>'
        '<td>受験勉強の開始と、苦手科目の解消</td></tr>'
        '<tr><td>高3の春〜夏</td><td>基礎の完成度に不安がある時点</td>'
        '<td>基礎の穴埋めと、過去問演習に入る準備</td></tr>'
        '<tr><td>高3の秋以降・浪人</td><td>模試の結果と志望校との差が開いている時点</td>'
        '<td>残り期間の戦略の組み直しと、答案の添削</td></tr>'
        '</tbody></table></div>'
        '<p>始めるのが遅れた場合でも、現在地から残り期間で配分を組み直せば、やることは'
        '絞れます。学年よりも「今、何が不足しているか」を先に特定することが大切です。</p>'
        '</section>'
    )
    html = R51.add_section_before_r27(html, sections, "juku sections")

    qa = [
        ("塾に行くべきか迷っています。判断材料は何ですか？",
         "学校の授業だけで自力で解ける状態を作れているか、志望校との差を埋める計画を一人で管理できるか、の2点です。どちらかが難しい場合は、塾を使う意味が出てきます。向いている人・向いていない人の目安は、このページの比較表でも確認できます。"),
        ("今の塾を変えるべきか、どう判断すればいいですか？",
         "まず、不足している支援を1つに絞ってください。質問対応や計画管理の不足なら、今の塾を続けながら補える場合があります。進度や授業形式そのものが合っていない場合は、変える判断が現実的です。判断のサインは、このページの「塾を変えるべきか」の節にまとめています。"),
        ("塾に通い始めるのは、いつからがいいですか？",
         "学年ごとの目安は、このページの表のとおりです。高1は学校の授業につまずき始めた時点、高2は遅くとも冬までが目安です。高3は、始める時期よりも、現在地と残り期間から配分を組み直すことの方が結果を左右します。"),
    ]
    html = R51.add_faq(html, qa, "juku faq")
    save(p, html)
    R51.verify_faq_sync(rel)


# --------------------------------------------------------- kyotsu-test hub
def kyotsu_test() -> None:
    rel = "specialty/kyotsu-test"
    p, html = load(rel)

    row_old = ('<tr><td>数学Ⅱ・B・C</td><td><a href="/study-guides/kyotsu-math-2bc/">'
               '数学Ⅱ・B・Cの時間配分</a></td>'
               '<td>4項目から3つの選び方、必答と選択の時間配分</td></tr>')
    row_new = (row_old +
               '<tr><td>数学（配分の総論）</td><td><a href="/study-guides/kyotsu-math-time/">'
               '共通テスト数学の時間配分</a></td>'
               '<td>Ⅰ・AとⅡ・B・Cを通した配分の決め方、解いた直後の記録の取り方</td></tr>')
    html = once(html, row_old, row_new, "kyotsu-test math hub row")

    anchor = '、残り6週間の使い方は'
    html = once(html, anchor,
                '、残り1ヶ月の進め方は「<a href="/study-guides/kyotsu-1month-left/">'
                '共通テストまであと1ヶ月でやること</a>」' + anchor,
                "kyotsu-test 1month link")
    save(p, html)


# -------------------------------------------------------------- sogogata
def sogogata() -> None:
    rel = "specialty/sogogata"
    p, html = load(rel)

    anchor = '大学受験の面接対策</a>で手順をまとめています。</p>'
    add = ('<p>評定平均が届かない場合の考え方は「<a href="/study-guides/hyotei-heikin/">'
           '評定平均の計算方法と足りない時の対策</a>」、学校推薦型の校内選考については'
           '「<a href="/study-guides/kounai-senko/">校内選考の基準と通らない時の対策</a>」、'
           '推薦で不合格になった場合の切り替えは「<a href="/study-guides/suisen-fugoukaku/">'
           '推薦で不合格になったら</a>」にまとめています。</p>')
    html = once(html, anchor, anchor + add, "sogogata links")
    save(p, html)


def main() -> int:
    math_time()
    juku()
    kyotsu_test()
    sogogata()
    print("r56 edits done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
