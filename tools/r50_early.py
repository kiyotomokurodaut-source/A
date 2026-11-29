#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r50（2026-11-29）第28弾: 早稲田大学・慶應義塾大学の専門対策ページに、
2027年度の公式要項ベースの募集人員・日程・配点を足す。

    python3 tools/r50_early.py           # 適用
    python3 tools/r50_early.py --check   # 変更の有無だけ確認

一次情報:

* 早稲田大学「2027年度 一般選抜・大学入学共通テスト利用入試 入学試験要項」
  （https://admission.waseda.jp/youkou/waseda-2027.pdf・2026年公表）
* 慶應義塾大学「2027年度 一般選抜要項」
  （https://www.keio.ac.jp/fixed-files/2027_ippan_youkou.pdf・2026年11月6日公開）

足すもの:

* <section id="exam2027">: 募集人員・試験日・配点の表と、併願のルール。
* 目次（r7-toc）に1項目。
* FAQを2問ずつ追加し、FAQPage JSON-LD も同じ内容にそろえる。
* last-modified・dateModified を TODAY に更新する。

数値は要項の表から転記したものだけを書き、合格最低点・得点率は書かない。
何度実行しても同じ結果になる（id="exam2027" があれば本文は足さない）。
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-11-29"

WASEDA = "specialty/waseda/index.html"
KEIO = "specialty/keio/index.html"


def tbl(head: list[str], widths: list[int], rows: list[list[str]],
        caption: str | None = None) -> str:
    assert sum(widths) == 100, sum(widths)
    cols = "".join(f'<col style="width:{w}%"/>' for w in widths)
    cap = f"<caption>{caption}</caption>" if caption else ""
    th = "".join(f"<th>{h}</th>" for h in head)
    body = "".join("<tr>" + "".join(c for c in cells) + "</tr>" for cells in rows)
    return (f'<div class="table-scroll"><table class="guide-table">{cap}'
            f"<colgroup>{cols}</colgroup><thead><tr>{th}</tr></thead>"
            f"<tbody>{body}</tbody></table></div>")


def td(text: str, nowrap: bool = False) -> str:
    style = ' style="white-space:nowrap"' if nowrap else ""
    return f"<td{style}>{text}</td>"


# --------------------------------------------------------------------------- #
# 早稲田大学（2027年度 入学試験要項）
# --------------------------------------------------------------------------- #
W_ROWS = [
    ("政治経済学部", "300人", "2月20日", "総合問題（120分／100点）＋共通テスト（100点）＝200点"),
    ("法学部", "350人", "2月15日", "外国語90分60点・国語90分50点・地歴もしくは公民または数学60分40点＝150点"),
    ("教育学部", "650人（A方式・B方式520／C方式120／D方式10）", "2月19日",
     "A方式は3教科各50点＝150点（学科・専修で1.5倍の調整あり）"),
    ("商学部", "540人（地歴・公民型390／数学型150）", "2月21日",
     "地歴・公民型は外国語80点・国語60点・地歴公民60点＝200点、数学型は180点"),
    ("社会科学部", "370人（総合問題型270／数学型100）", "2月22日",
     "総合問題型は外国語60点・国語60点・総合問題60点＝180点"),
    ("国際教養学部", "170人", "2月13日", "外国語（Reading・Writing）と小論文など。配点は要項の表で確認"),
    ("文化構想学部", "475人（一般330／英語4技能テスト利用110／共通テスト利用35）", "2月12日",
     "外国語90分75点・国語90分75点・地歴60分50点＝200点"),
    ("文学部", "370人（一般260／英語4技能テスト利用85／共通テスト利用25）", "2月17日",
     "外国語90分75点・国語90分75点・地歴60分50点＝200点"),
    ("基幹理工学部", "320人", "2月16日", "数学120分120点・理科120分120点（1科目60点）・外国語90分120点＝360点"),
    ("創造理工学部", "315人", "2月16日", "3教科360点。建築学科は空間表現120分40点を加えて400点"),
    ("先進理工学部", "300人", "2月16日", "数学120分120点・理科120分120点・外国語90分120点＝360点"),
    ("人間科学部", "385人（国英型220／数英型120／数学選抜方式45）", "国英型・数英型は2月18日、数学選抜は2月8日",
     "数学選抜方式は数学360点＋共通テスト140点。国英型・数英型は国語・外国語・選択科目"),
    ("スポーツ科学部", "150人", "2月23日", "総合問題（100点）＋共通テスト（200点）＝300点"),
]
W_T1 = tbl(["学部", "一般選抜の募集人員", "大学での試験日", "配点（大学での試験）"],
           [17, 25, 20, 38], [[td(a, True), td(b), td(c, True), td(d)] for a, b, c, d in W_ROWS],
           "2027年度 一般選抜の募集人員・試験日・配点（早稲田大学 入学試験要項）")

W_RULES = [
    ("学部間", "学部間の併願はできる。ただし、2月16日に試験を行う基幹理工学部・創造理工学部・先進理工学部の3学部は併願できない。"),
    ("2月17日", "創造理工学部（建築学科の空間表現）と文学部の併願はできない。"),
    ("同一学部内", "教育学部のA〜D方式、商学部の地歴・公民型と数学型、社会科学部の総合問題型と数学型、人間科学部の国英型と数英型は併願できない。"),
]
W_T2 = tbl(["場面", "ルール（2027年度）"], [16, 84],
           [[td(a, True), td(b)] for a, b in W_RULES])

W_FAQ = [
    ("2027年度の早稲田大学は、いつ試験がありますか？",
     "出願期間は2027年1月6日（水）から1月19日（火）まで（消印有効）です。大学での試験日は学部ごとに分かれ、"
     "2月8日（月）の人間科学部（数学選抜方式）から2月23日（火）のスポーツ科学部まで、"
     "2月12日が文化構想学部、2月13日が国際教養学部、2月15日が法学部、2月16日が理工3学部、"
     "2月17日が文学部、2月18日が人間科学部（国英型・数英型）、2月19日が教育学部、"
     "2月20日が政治経済学部、2月21日が商学部、2月22日が社会科学部です。合格発表は2月10日から3月3日までに学部ごとに出ます。"),
    ("政治経済学部の一般選抜は、どんな配点ですか？",
     "2027年度の政治経済学部の一般選抜は、大学入学共通テストの得点（配点100点）と、本学で課す総合問題"
     "（120分・配点100点）を合算した200点で合否を判定します。国語・数学・外国語はそれぞれ配点200点を"
     "25点に、地歴・公民・数学・理科・情報はそれぞれ配点100点を25点に換算し、そこから100点分を使います。"
     "3教科型の学部とは配点の組み方が違うため、共通テストの科目選びから変える必要があります。"),
    ("早稲田大学の文学部・文化構想学部は、どんな配点ですか？",
     "2027年度の文学部と文化構想学部は、外国語90分75点・国語90分75点・地理歴史60分50点の"
     "200点で判定します（地理歴史は世界史か日本史から1科目）。両学部とも一般選抜・英語4技能テスト"
     "利用方式・共通テスト利用方式の3方式があり、3方式とも同じ試験問題で実施されるため、"
     "複数の方式を併願しても大学での試験は1回です。英語4技能テスト利用方式は外国語の試験がなく、"
     "国語と地理歴史の2教科で判定します。"),
]

W_SECTION = """<section id="exam2027"><h2>2027年度の募集人員・日程・配点（公式要項）</h2><p>ここからは、早稲田大学が公表した「2027年度 一般選抜・大学入学共通テスト利用入試 入学試験要項」の記載だけを使います。一般選抜は全13学部で実施され、大学入学共通テスト利用入試は政治経済学部・法学部・社会科学部・国際教養学部・人間科学部・スポーツ科学部の6学部で行われます。出願期間は2027年1月6日（水）から1月19日（火）まで（消印有効）です。</p>__WT1__
<h3>併願のルール</h3><p>早稲田大学は学部間の併願ができますが、同じ日に試験を行う学部の組み合わせには制限があります。日程を先に決めないと、受けられる学部の数が変わるため、志望学部が複数ある場合は最初にこの表を確認してください。</p>__WT2__
<h3>共通テストの換算</h3><p>大学入学共通テスト利用入試では、英語はリーディング100点とリスニング100点の合計200点を、国語は古典（古文・漢文）を含む200点を、それぞれ学部の配点に換算します。地歴・公民・理科・情報は、指定した範囲内で得点の高い科目が自動的に使われます。学部ごとに指定科目が違うため、志望学部の表で確かめてください。</p></section>"""


def w_section() -> str:
    return (W_SECTION.replace("__WT1__", W_T1).replace("__WT2__", W_T2))


# --------------------------------------------------------------------------- #
# 慶應義塾大学（2027年度 一般選抜要項）
# --------------------------------------------------------------------------- #
K_ROWS = [
    ("文学部 人文社会学科", "580人", "2月15日", "2月24日",
     "外国語150点（120分）・地理歴史100点（60分）・小論文100点（90分）＝350点"),
    ("経済学部 経済学科（A方式／B方式）", "400人／200人", "2月13日", "2月25日",
     "外国語200点（100分）・数学200点または地理歴史200点（100分）＝400点"),
    ("法学部 法律学科／政治学科", "230人／230人", "2月16日", "2月25日",
     "外国語200点（80分）・地理歴史150点（90分）・小論文100点（60分）＝450点"),
    ("商学部 商学科（A方式／B方式）", "480人／120人", "2月14日", "2月24日",
     "外国語200点（90分）・地理歴史100点（60分）・数学または論文テスト100点（70分）＝400点"),
    ("医学部 医学科", "66人（うち栃木県地域枠1人）", "1次2月9日／2次3月1日", "1次2月19日／最終3月5日",
     "1次 理科200点・数学150点・外国語150点＝500点／2次 小論文（60分）と面接"),
    ("理工学部（学門A〜E）", "130人／110人／140人／140人／130人", "2月12日", "2月24日",
     "理科200点（物理100・化学100）・数学150点（120分）・外国語150点（90分）＝500点"),
    ("総合政策学部 総合政策学科", "225人", "2月17日", "2月25日",
     "第1時限200点（外国語・数学・外国語と数学・情報と数学から選択）・小論文200点（120分）＝400点"),
    ("環境情報学部 環境情報学科", "225人", "2月18日", "2月25日",
     "第1時限200点（総合政策学部と同じ4通りから選択）・小論文200点（120分）＝400点"),
    ("看護医療学部 看護学科", "70人", "1次2月11日／2次2月20日", "1次2月17日／最終2月25日",
     "1次 外国語300点（90分）・数学または化学または生物200点（80分）・小論文（70分）＝500点／2次 面接"),
    ("薬学部 薬学科／薬科学科", "100人／50人", "2月10日", "2月21日",
     "理科（化学）150点（100分）・外国語100点（80分）・数学100点（100分）＝350点"),
]
K_T1 = tbl(["学部・学科・方式", "募集人員", "試験日", "合格発表", "配点（点）"],
           [21, 17, 14, 14, 34],
           [[td(a, True), td(b, True), td(c, True), td(d, True), td(e)] for a, b, c, d, e in K_ROWS],
           "2027年度 一般選抜の募集人員・日程・配点（慶應義塾大学 一般選抜要項）")

K_FAQ = [
    ("慶應義塾大学の2027年度の試験日程を教えてください。",
     "2027年度の一般選抜は、医学部が2月9日（火）、薬学部が2月10日（水）、看護医療学部が2月11日（木・祝）、"
     "理工学部が2月12日（金）、経済学部が2月13日（土）、商学部が2月14日（日）、文学部が2月15日（月）、"
     "法学部が2月16日（火）、総合政策学部が2月17日（水）、環境情報学部が2月18日（木）です。"
     "医学部は3月1日（月）に第2次試験、看護医療学部は2月20日（土）に第2次試験を行います。"
     "出願登録は2026年12月24日（木）10:00から2027年1月18日（月）17:00までです。"),
    ("慶應の一般選抜は、大学入学共通テストを使いますか？",
     "2027年度の一般選抜要項には、大学入学共通テストの成績を利用する記載がありません。"
     "全学部とも本学の試験（学部によっては小論文・面接）で合否を判定します。"
     "そのため、共通テストの対策と慶應の対策は別々に計画する必要があり、"
     "12月以降の時間の配分は、併願する他大学が共通テストを使うかどうかで変わります。"),
    ("慶應の小論文は、どの学部で、何点ですか？",
     "文学部は小論文100点（90分）、法学部は小論文100点（60分）です。総合政策学部と環境情報学部は"
     "小論文200点（120分）で、第1時限の200点と合わせた400点で判定します。医学部は第2次試験で"
     "小論文（60分）と面接を課し、看護医療学部は第1次試験で小論文（70分）を課します（選考では第2次に使用）。"),
]

K_SECTION = """<section id="exam2027"><h2>2027年度の募集人員・日程・配点（公式要項）</h2><p>ここからは、慶應義塾大学が公表した「2027年度 一般選抜要項」（2026年11月6日公開）の記載だけを使います。一般選抜は全10学部で実施され、学部ごとに試験日が分かれているため、日程が重ならなければ複数学部を受験できます（医学部と看護医療学部は第2次試験があります）。出願登録は2026年12月24日（木）10:00から2027年1月18日（月）17:00まで、出願書類の郵送は1月4日（月）からです。</p>__KT1__
<h3>共通テストを使わない入試だという前提</h3><p>2027年度の一般選抜要項には、大学入学共通テストの成績を利用する記載がありません。合否は本学の試験（学部によっては小論文・面接）で決まります。早稲田大学のように共通テストの得点を配点に換算する学部はないため、共通テスト対策と慶應対策は別の計画として置く必要があります。併願する大学が共通テストを使う場合、12月の時間配分は「共通テストの比重」で決めてください。</p>
<h3>小論文の配点が、学部で3倍違う</h3><p>小論文は文学部100点（90分）、法学部100点（60分）に対し、総合政策学部・環境情報学部は200点（120分）です。総合政策学部と環境情報学部は第1時限の200点と合わせて400点で判定するため、小論文が総点の半分を占めます。文学部は外国語150点・地理歴史100点・小論文100点の350点で、小論文は約29％です。同じ「慶應の小論文対策」でも、必要な練習量と時間は学部で変わります。</p></section>"""


def k_section() -> str:
    return K_SECTION.replace("__KT1__", K_T1)


def faq_details(qa: tuple[str, str]) -> str:
    q, a = qa
    return f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'


def add_section(raw: str, section: str, anchor: str = '<section id="method">') -> str:
    if 'id="exam2027"' in raw:
        raise SystemExit("already has exam2027")
    if anchor not in raw:
        raise SystemExit(f"anchor not found: {anchor}")
    return raw.replace(anchor, section + anchor, 1)


def add_toc(raw: str, label: str = "2027年度の募集人員・配点") -> str:
    m = re.search(r'<nav aria-label="目次"[^>]*>.*?</nav>', raw, re.S)
    if not m:
        raise SystemExit("toc not found")
    if label in m.group(0):
        return raw
    block = m.group(0)
    li = f'<li><a href="#exam2027">{label}</a></li>'
    if '<li><a href="#method">' in block:
        new = block.replace('<li><a href="#method">', li + '<li><a href="#method">', 1)
    else:
        new = block.replace("</ul>", li + "</ul>", 1)
    return raw.replace(block, new, 1)


def add_faq(raw: str, qas: list[tuple[str, str]]) -> str:
    """FAQのdetailsを足し、FAQPage JSON-LD の mainEntity も同じ内容にそろえる。"""
    m = re.search(r'(<section id="faq">.*?)(</section>)', raw, re.S)
    if not m:
        raise SystemExit("faq section not found")
    body = m.group(1)
    for q, _a in qas:
        if f"<summary>{q}</summary>" in body:
            continue
        body = body + faq_details((q, _a))
    raw = raw[:m.start(1)] + body + raw[m.end(1):]

    sm = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
    if not sm:
        raise SystemExit("jsonld not found")
    data = json.loads(sm.group(1))
    touched = False
    for node in data.get("@graph", []):
        if node.get("@type") == "FAQPage":
            ents = node.get("mainEntity") or []
            have = {e.get("name") for e in ents}
            for q, a in qas:
                if q in have:
                    continue
                ents.append({"@type": "Question", "name": q,
                             "acceptedAnswer": {"@type": "Answer", "text": a}})
                touched = True
            node["mainEntity"] = ents
    if not touched:
        return raw
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return raw[:sm.start(1)] + payload + raw[sm.end(1):]


def bump_dates(raw: str) -> str:
    m = re.search(r'<meta content="(\d{4}-\d{2}-\d{2})" name="last-modified"/>', raw)
    if not m:
        raise SystemExit("last-modified not found")
    prev = m.group(1)
    raw = raw.replace(m.group(0), f'<meta content="{TODAY}" name="last-modified"/>', 1)
    for d in set(re.findall(r'"dateModified": ?"(\d{4}-\d{2}-\d{2})"', raw)):
        raw = raw.replace(f'"dateModified":"{d}"', f'"dateModified":"{TODAY}"')
        raw = raw.replace(f'"dateModified": "{d}"', f'"dateModified": "{TODAY}"')
    if prev != TODAY:
        y, mo, d = (int(x) for x in TODAY.split("-"))
        raw = re.sub(r'更新日：<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                     f'更新日：<time datetime="{TODAY}">{y}年{mo}月{d}日</time>', raw)
    return raw


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changed = 0
    for rel, sec, qas in ((WASEDA, w_section(), W_FAQ), (KEIO, k_section(), K_FAQ)):
        p = PUBLIC / rel
        raw = p.read_text(encoding="utf-8")
        new = raw
        if 'id="exam2027"' not in new:
            new = add_section(new, sec)
            new = add_toc(new)
        new = add_faq(new, qas)
        if new == raw:
            print(f"unchanged: {rel}")
            continue
        new = bump_dates(new)
        if args.check:
            print(f"would update: {rel}")
        else:
            p.write_text(new, encoding="utf-8")
            print(f"update: {rel}")
        changed += 1
    print(f"changed: {changed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
