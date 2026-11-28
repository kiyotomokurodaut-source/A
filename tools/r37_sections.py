#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r37（2026-11-29）第15弾: 既存ページに「集団塾フォロー」「仮面浪人」「英検利用」の実測を足す。

    python3 tools/r37_sections.py           # 適用
    python3 tools/r37_sections.py --check   # 変更の有無だけ確認

対象と足すもの:

* /junior-high-exam/   集団塾のフォローを週1〜2回で組む型の表と、新ガイドへの導線
* /specialty/takuro/   予備校か宅浪＋面談か（判断軸の表）、週次ルーティン表、仮面浪人への導線、FAQ 2問
* /study-guides/eigo-gaibu-kentei-nyushi/
      2027年度の方式（早稲田・明治・法政の公式要項で確認できるもの）、制度変更の実例、
      いつまでに取るか、FAQ 2問、「2026年度入試向け」→「2027年度入試向け」
* /specialty/ronin/    仮面浪人ページへの導線
* /study-guides/       新ガイドのカード
* /site-map/           新2ページの一覧項目

事実は公式の一次情報（早稲田大学・明治大学の2027年度入学試験要項/募集要項、法政大学の
入試情報）と、公開済みの料金表だけを使う。確認していない年度変更・スコア基準は書かない。
何度実行しても同じ結果になる。
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"
TODAY = "2026-11-29"

JU_GUIDE = "/study-guides/chugaku-juku-follow/"
KAMEN = "/specialty/kamen-ronin/"


def read(path: str) -> str:
    return (PUBLIC / path.lstrip("/") / "index.html").read_text(encoding="utf-8")


def write(path: str, text: str, check: bool) -> None:
    p = PUBLIC / path.lstrip("/") / "index.html"
    old = p.read_text(encoding="utf-8")
    if old == text:
        print(f"unchanged: {path}")
        return
    if check:
        print(f"would update: {path}")
        return
    p.write_text(text, encoding="utf-8")
    print(f"updated: {path}")


def touch_dates(raw: str) -> str:
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                 f'<meta content="{TODAY}" name="last-modified"/>', raw, count=1)
    raw = re.sub(r'"dateModified":"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{TODAY}"', raw)
    raw = re.sub(r"公開版 \d{4}-\d{2}-\d{2}", f"公開版 {TODAY}", raw, count=1)
    return raw


def insert_before(raw: str, anchor: str, chunk: str, path: str) -> str:
    i = raw.find(anchor)
    if i == -1:
        raise SystemExit(f"{path}: anchor not found: {anchor[:50]}")
    return raw[:i] + chunk + raw[i:]


def add_faq(raw: str, path: str, qas: list[tuple[str, str]]) -> str:
    """画面の <details> と FAQPage の mainEntity を同時に足す。"""
    i = raw.find('<section id="faq">')
    if i == -1:
        raise SystemExit(f"{path}: no #faq section")
    j = raw.find("</section>", i)
    if j == -1:
        raise SystemExit(f"{path}: #faq section not closed")
    block = "".join(
        f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
        for q, a in qas
    )
    raw = raw[:j] + block + raw[j:]

    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
    if not m:
        raise SystemExit(f"{path}: no JSON-LD")
    data = json.loads(m.group(1))
    found = False
    for node in data.get("@graph", []):
        if node.get("@type") == "FAQPage":
            have = {q.get("name") for q in node["mainEntity"]}
            for q, a in qas:
                if q not in have:
                    node["mainEntity"].append({
                        "@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    })
            found = True
    if not found:
        raise SystemExit(f"{path}: no FAQPage node")
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return raw[:m.start(1)] + payload + raw[m.end(1):]


# --------------------------------------------------------------------------- #
# 1. /junior-high-exam/
# --------------------------------------------------------------------------- #
JU_SECTION = """<section id="juku-follow"><h2>集団塾のフォローを、週1〜2回で組み立てる</h2><p>集団塾に通っている場合、黒田塾の役割は塾の代わりになることではなく、家庭での復習の順序を決めることです。塾のテキスト・宿題・テストをそのまま使い、解き直しの順番と量を調整します。塾をやめる前提の話はせず、併用のまま整える形を基本にしています。</p><div class="table-scroll"><table class="guide-table"><colgroup><col style="width:24%"/><col style="width:30%"/><col style="width:24%"/><col style="width:22%"/></colgroup><thead><tr><th>フォローの形</th><th>向いている状況</th><th>何を見るか</th><th>月額（税込）</th></tr></thead><tbody><tr><td>面談のみ（30分×月4回）</td><td>塾の授業は足りているが、家庭の順序が決まらない</td><td>週の計画、解き直しの指示、テストの見直し</td><td style="white-space:nowrap">24,000円</td></tr><tr><td>授業のみ（90分×月4回）</td><td>特定の科目（多くは算数）で、単元の説明から必要</td><td>つまずいた単元の説明と、その場での解き直し</td><td style="white-space:nowrap">30,000円</td></tr><tr><td>面談＋授業（週1回）</td><td>説明と計画の両方が必要だが、回数は週1回で足りる</td><td>30分面談＋90分授業</td><td style="white-space:nowrap">54,990円</td></tr></tbody></table></div><p>学年別の週間ルーティン例、塾のタイプ別に見る点、費用の考え方は「<a href="/study-guides/chugaku-juku-follow/">中学受験の集団塾フォロー（塾のテキストで復習を回す）</a>」にまとめました。</p></section>"""


# --------------------------------------------------------------------------- #
# 2. /specialty/takuro/
# --------------------------------------------------------------------------- #
TAKURO_SECTION = """<section id="pension-choice"><h2>予備校に行くか、宅浪で面談だけを置くか</h2><p>宅浪を選ぶかどうかは、勉強量ではなく「何を外部に任せるか」で決まります。講義を受け直す必要があるなら予備校が効きますが、教材と進め方は決まっていて判断で止まるなら、面談だけを置く形で足ります。次の表は、判断する項目ごとに、どちらが向くかの目安です。</p><div class="table-scroll"><table class="guide-table"><colgroup><col style="width:22%"/><col style="width:39%"/><col style="width:39%"/></colgroup><thead><tr><th>判断する項目</th><th>予備校が向くサイン</th><th>宅浪＋面談のみが向くサイン</th></tr></thead><tbody><tr><td>知識の状態</td><td>未習の範囲や、抜けている単元が広い</td><td>範囲は一通り終わっており、失点が偏っている</td></tr><tr><td>止まる場所</td><td>説明を聞いても、解法が頭に入らない</td><td>解けるが、何を先にやるか決められない</td></tr><tr><td>答案の評価</td><td>記述の書き方を一から学ぶ必要がある</td><td>書けるが、第三者の確認がない</td></tr><tr><td>生活リズム</td><td>自分では起床・通学の枠を作れない</td><td>枠は作れるが、週の調整ができない</td></tr><tr><td>費用の考え方</td><td>講義料を払ってでも範囲を網羅したい</td><td>月額24,000円で判断だけを外に出したい</td></tr></tbody></table></div><p>宅浪の場合の週次ルーティンは、次の形から始めます。時間を先に決めるのではなく、1週間の実測から入れます。</p><div class="table-scroll"><table class="guide-table"><colgroup><col style="width:18%"/><col style="width:34%"/><col style="width:48%"/></colgroup><thead><tr><th>時間帯</th><th>やることの例</th><th>面談で確認すること</th></tr></thead><tbody><tr><td>朝（起床後30分）</td><td>前日の解き直し1問、単語の確認</td><td>起床時刻がずれた日と、その理由</td></tr><tr><td>午前（90分×2）</td><td>演習（科目を固定する）</td><td>時間内に解けたか、止まった問題の種類</td></tr><tr><td>午後（90分×2）</td><td>演習と解き直し</td><td>解き直しに回せた量</td></tr><tr><td>夜（30分）</td><td>翌日の優先順位を1つ決める</td><td>翌週に削る課題を1つ決める</td></tr></tbody></table></div><p>大学に在籍しながら再受験する場合は、時間の使い方が変わります。「<a href="/specialty/kamen-ronin/">仮面浪人・在学中の再受験</a>」で、履修と両立する組み方を整理しています。</p></section>"""

TAKURO_QA = [
    ("予備校に行くべきか、宅浪で面談だけを頼むべきか、どう決めますか？",
     "講義を受け直す必要があるなら予備校、教材と進め方は決まっていて判断で止まるなら宅浪＋面談です。"
     "面談のみは月額24,000円（税込・月4セット）で、計画の作成と週次更新、進捗確認を扱います。"
     "迷う場合は、昨年の答案で落とした問題の種類を分けるところから始めます。"),
    ("大学に在籍しながら再受験する仮面浪人でも相談できますか？",
     "できます。在籍のままか、休学か、退学かを出願の前に決めておく必要があるため、"
     "まず時間割と単位の状況を確認します。詳細は「仮面浪人・在学中の再受験」のページにまとめました。"),
]


# --------------------------------------------------------------------------- #
# 3. /study-guides/eigo-gaibu-kentei-nyushi/
# --------------------------------------------------------------------------- #
EIGO_NOTE_OLD = ("2026年度入試向け（最終更新：2026年11月27日）。"
                 "利用できる検定の種類・級・スコア・有効期間は大学・学部・年度によって異なるため、"
                 "出願前に必ず各大学の募集要項で確認してください。")
EIGO_NOTE_NEW = ("2027年度入試向け（最終更新：2026年11月29日）。"
                 "利用できる検定の種類・級・スコア・有効期間は大学・学部・年度によって異なるため、"
                 "出願前に必ず各大学の募集要項で確認してください。")

EIGO_SECTION = """<section id="eigo-2027-rei"><h2>2027年度の実例：早慶・MARCHで、外部検定はどう使われているか</h2><p>制度の型が分かったら、次は自分の志望校がどの型かを確認します。ここでは、2027年度の入学試験要項・募集要項で確認できる範囲の例を並べます。数値と条件は要項の記載で、年度によって変わります。この表に載っていない大学・学部・方式は、それぞれの募集要項で確認してください。</p><div class="table-scroll"><table class="guide-table"><caption>2027年度の外部検定利用の例（各大学の入学試験要項・募集要項の記載による）</caption><colgroup><col style="width:27%"/><col style="width:35%"/><col style="width:38%"/></colgroup><thead><tr><th>大学・方式</th><th>英語の扱い</th><th>外部検定の扱い（要項の記載）</th></tr></thead><tbody><tr><td>早稲田大学 文学部・文化構想学部「一般選抜（英語4技能テスト利用方式）」</td><td>英語の試験なし。国語と地歴の合計で判定</td><td>英検はCSEスコア総点2,200以上かつ各技能500以上。級の合否は問わない</td></tr><tr><td>早稲田大学 国際教養学部 一般選抜</td><td>英語4技能テストが20点分（加点）</td><td>英検1級合格20点、準1級合格14点、2級合格7点（未提出でも出願可）</td></tr><tr><td>早稲田大学 国際教養学部「共通テスト＋英語4技能テスト利用方式」</td><td>共通テストの得点のみで判定</td><td>CEFR C1以上が出願要件（英検1級合格など）。2027年度に新設</td></tr><tr><td>明治大学 全学部統一「英語4技能3科目・4科目方式」</td><td>1時限目の外国語を免除</td><td>英検2級合格かつCSE1,980で80点、2,088で90点、準1級合格で100点（学部の配点に換算）</td></tr><tr><td>明治大学 学部別「英語4技能試験利用方式」</td><td>方式により扱いが異なる</td><td>スコアを出願資格として利用（法学部・商学部など）</td></tr><tr><td>法政大学「英語外部試験利用入試」</td><td>英語が免除され、英語以外の1科目で判定</td><td>学部ごとに出願基準の級が異なる（要項で確認）</td></tr></tbody></table></div><p>早稲田大学の文学部・文化構想学部では、級の合否ではなくCSEスコアの総点と各技能で判定するため、2級の合格だけでは足りない場合があります。国際教養学部のように加点で使う学部と、出願資格として使う学部が同じ大学の中にあるため、「早稲田は英検利用」と一括りにせず、学部・方式ごとに確認してください。</p><p>慶應義塾大学とMARCHの各大学は、科目構成と方式の組み方が学部ごとに異なります。小論文・英語の比重が高い学部は「<a href="/specialty/keio/">慶應義塾大学専門対策</a>」、MARCHの学部別の傾向は「<a href="/specialty/march/">MARCH専門対策</a>」で整理しています。立教大学・中央大学を含め、外部検定を利用する方式があるかどうかは、各大学の募集要項で確認してください。</p></section>
<section id="eigo-henka"><h2>制度は毎年変わる：2027年度に起きた変更の例</h2><p>外部検定の利用は、大学の方針変更で毎年のように変わります。前年度の情報をそのまま使うと、出願資格を満たしていないことに出願直前に気づくことになります。2027年度にも、次のような変更が公表されています。</p><ul><li><strong>法政大学 グローバル教養学部（GIS）</strong>：2027年度入試から「英語外部試験利用入試」を廃止し、A方式の換算スコアを変更、共通テスト利用入試Cを新設。</li><li><strong>早稲田大学</strong>：2027年度入試からTEAP CBTが利用できなくなり、2028年度入試から利用できる英語4技能テストが変更される予定。</li><li><strong>早稲田大学 国際教養学部</strong>：2027年度に「共通テスト＋英語4技能テスト利用方式」を新設（CEFR C1以上が出願要件）。</li></ul><p>いずれも各大学の公式発表によるもので、対象学部・年度は今後さらに変わる可能性があります。志望校が決まったら、出願の3か月前と1か月前に、募集要項の該当ページを開いて条件を確認する習慣をつけてください。</p><p>外部リンク：<a href="https://admission.waseda.jp/youkou/waseda-2027.pdf" rel="noopener" target="_blank">早稲田大学 2027年度 入学試験要項（一般選抜・大学入学共通テスト利用入試）</a>／<a href="https://www.meiji.ac.jp/exam/information/guidelines/2027-meiji_guidelines.pdf" rel="noopener" target="_blank">明治大学 2027年度 一般選抜要項</a>／<a href="https://nyushi.hosei.ac.jp/nyushi/guide/" rel="noopener" target="_blank">法政大学 入試要項・入試ガイド</a></p></section>
<section id="eigo-itsumade"><h2>英検は、いつまでに取ればよいか</h2><p>条件は「出願締切日までに、証明書を提出できること」です。加えて、大学ごとに「いつ以降に受験した結果を有効とするか」が定められています。2027年度の早稲田大学は、2025年2月1日以降に受験した結果を有効とし、英検は2024年度第3回以降の受験が対象です。明治大学は2025年1月1日以降の受験（英検は2024年度第3回以降）を対象としています。</p><div class="table-scroll"><table class="guide-table"><colgroup><col style="width:26%"/><col style="width:37%"/><col style="width:37%"/></colgroup><thead><tr><th>学年</th><th>やること</th><th>間に合わないときの代替</th></tr></thead><tbody><tr><td>高1</td><td>英検の受験機会を年1回は確保する（従来型・S-CBT）</td><td>学校の英語と共通テスト対策を優先する</td></tr><tr><td>高2</td><td>志望校の基準を確認し、届く級を1つ上に設定する</td><td>外部検定を使わない方式で出願する</td></tr><tr><td>高3（4〜9月）</td><td>基準に届いていなければ、この期間で最後の受験</td><td>共通テストの英語で出願する方式に切り替える</td></tr></tbody></table></div><p>高2のうちに基準を満たしておくと、高3では入試問題の形式に合わせた演習に時間を使えます。逆に、高3の秋から検定対策を始めると、入試対策の時間を削ることになります。検定対策と入試対策は重なる部分が大きいため、対策そのものは共通化できます（「<a href="/specialty/eigo/">英語専門対策</a>」）。</p></section>
"""

EIGO_QA = [
    ("英検は、いつまでに取れば間に合いますか？",
     "出願締切日までに証明書を提出できることが条件です。加えて、大学ごとに「いつ以降に受験した結果を"
     "有効とするか」が定められています。2027年度の早稲田大学は2025年2月1日以降の受験（英検は2024年度"
     "第3回以降）、明治大学は2025年1月1日以降の受験（英検は2024年度第3回以降）を対象としています。"
     "高2のうちに基準を満たしておくと、高3で入試対策に時間を使えます。"),
    ("英検2級でも、早慶・MARCHに出願できますか？",
     "大学・方式によります。早稲田大学の文学部・文化構想学部の「一般選抜（英語4技能テスト利用方式）」は、"
     "英検CSEスコア総点2,200以上かつ各技能500以上が基準で、級の合否は問いません。2級の合格だけでは"
     "届かない場合があるため、基準の数値を募集要項で確認してください。外部検定を使わない方式で出願する"
     "選択肢もあるため、どちらの方式で受けるかを先に決めます。"),
]


# --------------------------------------------------------------------------- #
# 4. /specialty/ronin/ への短い導線
# --------------------------------------------------------------------------- #
RONIN_PARA = ('<p>大学に在籍しながら再受験する場合は、履修と受験勉強の両立という別の設計が必要です。'
              '<a href="/specialty/kamen-ronin/">仮面浪人・在学中の再受験</a>で、'
              '退学・休学・在籍のままの3択と、週次ルーティンを整理しています。</p>')


# --------------------------------------------------------------------------- #
# 5. /study-guides/ のカードと /site-map/ の項目
# --------------------------------------------------------------------------- #
JU_CARD = ('<article class="r17-guide-card" data-r17-card data-category="support">'
           '<span class="r17-category">保護者・学習支援</span>'
           '<h3><a href="/study-guides/chugaku-juku-follow/">中学受験の集団塾フォロー｜塾のテキストで復習を回す</a></h3>'
           '<p>集団塾に通いながら、塾のテキストをそのまま使って復習を回す組み方。週1回の面談と週2回の授業の'
           '使い分け、学年別の週間例、家庭の役割分担を整理します。</p></article>')


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    chk = args.check

    # --- /junior-high-exam/
    raw = read("/junior-high-exam/")
    if 'id="juku-follow"' not in raw:
        raw = touch_dates(insert_before(raw, '<section id="section-5"', JU_SECTION, "/junior-high-exam/"))
    write("/junior-high-exam/", raw, chk)

    # --- /specialty/takuro/
    raw = read("/specialty/takuro/")
    if 'id="pension-choice"' not in raw:
        raw = insert_before(raw, '<section id="pricing-note">', TAKURO_SECTION, "/specialty/takuro/")
        raw = add_faq(raw, "/specialty/takuro/", TAKURO_QA)
        raw = touch_dates(raw)
    write("/specialty/takuro/", raw, chk)

    # --- /study-guides/eigo-gaibu-kentei-nyushi/
    raw = read("/study-guides/eigo-gaibu-kentei-nyushi/")
    if 'id="eigo-2027-rei"' not in raw:
        if EIGO_NOTE_OLD not in raw:
            raise SystemExit("eigo: 年度の注記が見つからない")
        raw = raw.replace(EIGO_NOTE_OLD, EIGO_NOTE_NEW, 1)
        raw = insert_before(raw, '<section id="faq">', EIGO_SECTION, "/study-guides/eigo-gaibu-kentei-nyushi/")
        raw = add_faq(raw, "/study-guides/eigo-gaibu-kentei-nyushi/", EIGO_QA)
        raw = touch_dates(raw)
        # 目次に節を足す
        toc_anchor = '<li><a href="#faq">よくある質問</a></li>'
        if toc_anchor in raw:
            raw = raw.replace(
                toc_anchor,
                '<li><a href="#eigo-2027-rei">2027年度の実例（早慶・MARCH）</a></li>'
                '<li><a href="#eigo-henka">制度は毎年変わる</a></li>'
                '<li><a href="#eigo-itsumade">英検はいつまでに取るか</a></li>' + toc_anchor,
                1,
            )
    write("/study-guides/eigo-gaibu-kentei-nyushi/", raw, chk)

    # --- /specialty/ronin/
    raw = read("/specialty/ronin/")
    if f'href="{KAMEN}"' not in raw:
        i = raw.find('<section id="takuro-link">')
        if i == -1:
            raise SystemExit("ronin: #takuro-link not found")
        j = raw.find("</section>", i)
        raw = raw[:j] + RONIN_PARA + raw[j:]
        raw = touch_dates(raw)
    write("/specialty/ronin/", raw, chk)

    # --- /study-guides/
    raw = read("/study-guides/")
    if f'href="{JU_GUIDE}"' not in raw:
        anchor = '<article class="r17-guide-card" data-r17-card data-category="planning">'
        raw = insert_before(raw, anchor, JU_CARD, "/study-guides/")
        raw = touch_dates(raw)
    write("/study-guides/", raw, chk)

    # --- /site-map/
    raw = read("/site-map/")
    if f'href="{JU_GUIDE}"' not in raw:
        anchor = '<li><a href="/study-guides/homework-priorities/">中学受験の宿題が終わらないとき</a></li>'
        raw = insert_before(
            raw, anchor,
            '<li><a href="/study-guides/chugaku-juku-follow/">中学受験の集団塾フォロー（塾のテキストで復習を回す）</a></li>',
            "/site-map/")
    if f'href="{KAMEN}"' not in raw:
        anchor = '<li><a href="/specialty/saijuken/">再受験・社会人の受験専門対策</a></li>'
        raw = insert_before(raw, anchor,
                            '<li><a href="/specialty/kamen-ronin/">仮面浪人・在学中の再受験</a></li>',
                            "/site-map/")
    write("/site-map/", raw, chk)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
