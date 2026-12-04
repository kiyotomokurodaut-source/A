#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r91（2026-12-03）: 大学群の「〇〇 塾」入口のうち、まだページがなかった2つと、
非指名検索で表示回数が最も多い「東大英語 時間配分」ページの改善。

  /specialty/sankinkoryu/   産近甲龍対策の塾（京都産業・近畿・甲南・龍谷）
  /specialty/kinoka-senko/  金岡千広対策の塾（金沢・岡山・千葉・広島）

東大英語の時間配分ページは、配分表の作業名に大問番号（近年の形式の目安）を添え、
表記ゆれを並べた見出しを、内容を表す見出しに直す。
フッター・関関同立/地方国公立・地方/県ページから2ページへつなぐ。
数値・合格者数・口コミは書かない。冪等。

    python3 tools/r91_pages.py               # ページ生成＋改善＋リンク
    python3 tools/r91_pages.py --links-only  # 後処理の後に改善とリンクだけ再適用
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import r48_specialty as S  # noqa: E402

TODAY = "2026-12-03"
TODAY_JP = "2026年12月3日"
S.TODAY = TODAY
S.TODAY_JP = TODAY_JP
S.TM.TODAY = TODAY
PUBLIC = ROOT / "public"

TRIAL = "体験授業は1時間3,000円、30分の無料相談もあります"
SCOPE = ("黒田塾の担当科目は英語・数学（文系）・国語・社会・小論文・面接です。理科と、"
         "数学Ⅲを含む理系の二次試験レベルの数学は指導対象外のため、理系で受ける場合は"
         "英語・共通テストの国語と社会・学習計画を担当し、理科と数学は学校や予備校と分担します。")

FAQ_ONLINE = (
    "地元以外に住んでいても受講できますか？",
    "できます。黒田塾は教室を持たないオンライン専業の塾で、全国どこからでも同じ授業と"
    "添削を受けられます。答案は撮影して共有し、面談はビデオ通話かテキストで行います。",
)
FAQ_PRICE = (
    "料金はいくらですか？",
    "継続受講は月額・税込・月4セットで、" + S.PLANS + "の5プランです。入塾金はなく、"
    "体験授業は1時間3,000円です。",
)
CAUTION_SCOPE = "理科と、数学Ⅲを含む理系の二次試験レベルの数学は指導対象外です。理系で受ける場合の分担は無料相談で整理します。"
CAUTION_YOUKOU = "試験科目・配点・日程は年度ごとに変わります。このページは確認の手順を示すもので、大学の募集要項が正本です。"
CAUTION_JISSEKI = "合格実績の人数はこのページには載せていません。合格実績の大学名は講師紹介をご覧ください。"

SANKIN = {
    "slug": "sankinkoryu",
    "name": "産近甲龍",
    "crumb": "産近甲龍対策の塾",
    "title": "産近甲龍対策の塾｜京産・近大・甲南・龍谷の個別指導｜黒田塾",
    "desc": (
        "産近甲龍（京都産業・近畿・甲南・龍谷）を目指す受験生向けのオンライン個別指導です。"
        "大学ごとの方式選び、標準問題の精度、関関同立との併願設計までを、東大教育学部卒の代表が担当します。"
    ),
    "h1": "産近甲龍の対策は、方式の選び方と標準問題の精度で決まる",
    "intro": (
        "産近甲龍は、京都産業大学・近畿大学・甲南大学・龍谷大学の4校をまとめた呼び方で、"
        "関西の私立大学では関関同立に続く層として併願されることの多い大学群です。"
        "4校とも一般選抜の方式が複数あり、どの方式で何回受けるかで準備の重心が変わります。"
        "黒田塾は教室を持たないオンライン専業の個別指導で、東京大学教育学部卒の代表・黒田清友が"
        "授業・学習計画・答案添削を全回担当します。関西以外に住んでいても同じ条件で受講できます。"
    ),
    "summary": [
        "4校とも一般選抜の方式が複数ある。志望学部で使える方式を先に並べる",
        "奇問より標準問題の取りこぼしで差がつく。失点の原因を答案から分ける",
        "関関同立を上に、摂神追桃などを下に置く併願を一つの計画にまとめる",
        "継続受講は月額24,000円（税込）から、入塾金なし。" + TRIAL,
    ],
    "needs": [
        (
            "方式を決めないまま、全方式の過去問に手を広げてしまう",
            "産近甲龍の4校は、一般選抜の中でも試験日や科目の組み合わせが違う方式を設けており、"
            "共通テストを利用する方式もあります。方式ごとに必要な科目と配点が変わるため、"
            "志望学部で使える方式を最新年度の募集要項で並べ、どれを軸にするかを先に決めます。",
        ),
        (
            "標準問題の取りこぼしが、そのまま合否の差になる",
            "産近甲龍の入試は、難問の出来よりも、解けるはずの問題を落とさないことで差がつきます。"
            "英語の語彙・文法、国語の基本的な読解、社会の用語の正確さなど、失点の原因を答案から"
            "分けて、潰す順番を決めることが近道です。",
        ),
        (
            "関関同立との併願で、演習が分散する",
            "産近甲龍を受ける人の多くは、関関同立を上に置いて併願します。大学ごとに形式が違うため、"
            "第一志望を軸に、併願校の過去問に触れる時期と量を先に決めておかないと、冬にどちらの形式にも"
            "慣れきれないまま本番を迎えます。",
        ),
    ],
    "exam_title": "産近甲龍の4大学：所在地と、確かめる順番",
    "exam_paras": [
        "4校はいずれも関西に本拠を置く私立大学です。学部の構成も入試の形式も大学ごとに違うため、"
        "過去問と募集要項は大学ごとに確かめてください。",
        "確かめる順番は、①志望学部で使える一般選抜の方式（試験日・科目・共通テスト利用の有無）、"
        "②科目と配点、③過去問での出題形式と時間配分、の順です。公募制推薦など一般選抜以外の"
        "入試を使う場合は、出願時期と一般選抜の準備を一つの計画に入れます。",
    ],
    "exam_table": {
        "caption": "産近甲龍の4大学の本拠地",
        "head": ["大学", "本拠地", "確かめること"],
        "rows": [
            ["京都産業大学", "京都府京都市", "志望学部の方式と科目、過去問の形式"],
            ["近畿大学", "大阪府東大阪市", "志望学部の方式と科目、過去問の形式"],
            ["甲南大学", "兵庫県神戸市", "志望学部の方式と科目、過去問の形式"],
            ["龍谷大学", "京都府京都市", "志望学部の方式と科目、過去問の形式"],
        ],
    },
    "method_lead": (
        "黒田塾の産近甲龍対策は、志望大学・学部で使える方式を並べ、現在の模試や過去問の答案と"
        "照らし合わせるところから始めます。標準問題で落としている場所を特定して潰す順番を決め、"
        "併願校の過去問に触れる時期まで含めて週単位の計画に落とします。答案は撮影して共有してもらい、"
        "指摘は文章で残します。" + SCOPE
    ),
    "flow": [
        ("診断", "方式と配点を並べ、答案から失点の原因を分ける", "優先する科目と方式が決まる"),
        ("設計", "第一志望と併願校の日程・形式を一つの計画にする", "過去問に触れる時期が決まる"),
        ("演習と添削", "頻出形式の演習と、記述・論述の答案添削を回す", "標準問題の取りこぼしが減る"),
        ("仕上げ", "過去問での時間配分と、出願方式の最終判断", "本番の再現性が上がる"),
    ],
    "cautions": [CAUTION_SCOPE, CAUTION_YOUKOU, CAUTION_JISSEKI],
    "faqs": [
        (
            "関関同立と産近甲龍、どちらを軸に計画すればよいですか？",
            "今の成績と志望の強さで決めます。関関同立を第一志望にする場合は、産近甲龍は形式の近い方式を"
            "選んで差分だけを足します。産近甲龍を第一志望にする場合は、その大学の方式と形式を軸にします。"
            "無料相談で答案と模試を見ながら一緒に決めます。",
        ),
        (
            "関西以外に住んでいても、産近甲龍の対策を頼めますか？",
            "頼めます。オンライン専業のため、住んでいる場所に関係なく同じ授業と添削を受けられます。"
            "受験のための移動日程も、計画の中で一緒に組みます。",
        ),
        FAQ_ONLINE,
        FAQ_PRICE,
    ],
    "related": [
        ("/specialty/kankandoritsu/", "関関同立対策の塾"),
        ("/study-guides/kankandoritsu-heigan/", "関関同立の併願の組み方"),
        ("/specialty/kinki-chiho/", "近畿地方の塾（オンライン）"),
        ("/specialty/kansai/", "関西大学対策の塾"),
        ("/specialty/nitto-komasen/", "日東駒専対策の塾"),
        ("/pricing/", "料金プラン"),
    ],
    "author": "default",
}

KINOKA = {
    "slug": "kinoka-senko",
    "name": "金岡千広",
    "crumb": "金岡千広対策の塾",
    "title": "金岡千広対策の塾｜金沢・岡山・千葉・広島大の個別指導｜黒田塾",
    "desc": (
        "金岡千広（金沢・岡山・千葉・広島大学）を目指す受験生向けのオンライン個別指導です。"
        "共通テストと二次の配分、文系科目の記述添削、併願設計までを東大教育学部卒の代表が担当します。"
    ),
    "h1": "金岡千広の対策は、共通テストと二次の配分から設計する",
    "intro": (
        "金岡千広は、金沢大学・岡山大学・千葉大学・広島大学の4校をまとめた呼び方で、"
        "旧帝大に続く規模の地方国立大学として並べて語られることの多い大学群です。"
        "4校とも共通テストと個別試験の合計で合否が決まるため、志望学部の配点を確かめて"
        "科目ごとの目標点を決めるところから計画を組みます。黒田塾は教室を持たないオンライン専業の"
        "個別指導で、東京大学教育学部卒の代表・黒田清友が授業・学習計画・答案添削を全回担当します。"
    ),
    "summary": [
        "最初に志望学部の募集要項で、共通テストと個別試験の配点の比を確かめる",
        "金沢大学は学部ではなく学域・学類の単位で募集している",
        "文系科目の記述答案は、第三者の添削で設問とのずれを直す",
        "継続受講は月額24,000円（税込）から、入塾金なし。" + TRIAL,
    ],
    "needs": [
        (
            "共通テストと個別試験の配分を決めないまま勉強を進めてしまう",
            "金岡千広の4校は、同じ大学でも学部によって共通テストと個別試験の比重が違います。"
            "配点を確かめないまま全科目を同じように進めると、秋以降に配分の組み替えが必要になります。"
            "最新年度の募集要項で志望学部の配点を確認し、科目ごとの目標点を先に決めます。",
        ),
        (
            "募集の単位や入試区分が大学ごとに違う",
            "金沢大学は学部ではなく学域・学類という単位で学生を募集しています。ほかの3校も、前期・後期の"
            "日程や、総合型選抜・学校推薦型選抜の有無が学部ごとに違います。志望先の募集単位と区分を"
            "最初に確かめてから、受ける日程と科目を決めます。",
        ),
        (
            "地元に二次対策の塾が少なく、記述の添削を受けにくい",
            "国立大学の個別試験は記述式が中心で、自習だけでは答案が採点者にどう読まれるかを確かめられません。"
            "近くに二次対策の塾がない場合でも、オンラインなら住んでいる場所に関係なく、同じ条件で添削を"
            "受けられます。",
        ),
    ],
    "exam_title": "金岡千広の4大学：所在地と、確かめる順番",
    "exam_paras": [
        "確認は各大学の公式サイトで公表される募集要項が正本です。順番は、①志望学部（金沢大学は学域・学類）"
        "と入試区分（前期・後期、総合型・学校推薦型）、②共通テストで課される教科・科目と配点、"
        "③個別試験の科目と配点、④面接や小論文など学力試験以外の評価の有無、の順です。",
        "旧帝大や神戸大学などを第一志望にして、金岡千広を出願先の候補に入れる人もいます。その場合も、"
        "共通テストの得点が出た後に出願先を決められるよう、候補の配点を先に比べておきます。",
    ],
    "exam_table": {
        "caption": "金岡千広の4大学の所在地",
        "head": ["大学", "主なキャンパス", "確かめること"],
        "rows": [
            ["金沢大学", "石川県金沢市", "学域・学類ごとの配点と入試区分"],
            ["岡山大学", "岡山県岡山市", "学部ごとの配点と入試区分"],
            ["千葉大学", "千葉県千葉市", "学部ごとの配点と入試区分"],
            ["広島大学", "広島県東広島市", "学部ごとの配点と入試区分"],
        ],
    },
    "method_lead": (
        "黒田塾の金岡千広対策は、志望学部の配点表と現在の模試・答案を並べるところから始めます。"
        "共通テストで確保したい点と、個別試験で取りたい点を科目ごとに分け、週単位の計画に落とします。"
        "記述の答案は撮影して共有してもらい、指摘は文章で残します。" + SCOPE
    ),
    "flow": [
        ("診断", "配点表と模試・答案から、科目ごとの目標点を決める", "優先する科目が決まる"),
        ("設計", "共通テストと個別試験、併願校の日程を一つの計画にする", "過去問に触れる時期が決まる"),
        ("演習と添削", "記述の答案添削と共通テストの演習を回す", "答案の型が安定する"),
        ("仕上げ", "共通テスト後の出願判断と、過去問での時間配分", "本番の再現性が上がる"),
    ],
    "cautions": [CAUTION_SCOPE, CAUTION_YOUKOU, CAUTION_JISSEKI],
    "faqs": [
        (
            "共通テストの後に、金岡千広のどこに出願するか相談できますか？",
            "できます。自己採点の結果と、候補の学部の配点・個別試験の科目を並べて、出願先を一緒に整理します。"
            "判断に必要な配点の比較は、共通テストの前に済ませておくのがおすすめです。",
        ),
        (
            "金岡千広の理系学部を受ける場合も頼めますか？",
            "頼めます。ただし理科と理系の二次試験レベルの数学は指導対象外のため、英語・"
            "共通テストの国語と社会・学習計画を担当し、理科と数学は学校や予備校と分担します。",
        ),
        FAQ_ONLINE,
        FAQ_PRICE,
    ],
    "related": [
        ("/specialty/chihou-kokkouritsu-juku/", "地方国公立対策の塾"),
        ("/specialty/chiba/", "千葉大学対策の塾"),
        ("/specialty/kyutei-juku/", "旧帝大対策の塾"),
        ("/specialty/kyotsu-test/", "共通テスト対策"),
        ("/specialty/nijishiken/", "国公立二次試験の対策"),
        ("/pricing/", "料金プラン"),
    ],
    "author": "default",
}

NEW_PAGES = [SANKIN, KINOKA]
NEW_LINKS = [("/specialty/sankinkoryu/", "産近甲龍対策の塾"),
             ("/specialty/kinoka-senko/", "金岡千広対策の塾")]


def bump(s: str) -> str:
    s = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
               f'<meta content="{TODAY}" name="last-modified"/>', s)
    return re.sub(r'"dateModified": ?"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{TODAY}"', s)


# --------------------------------------------------------------------------- #
# 東大英語の時間配分
# --------------------------------------------------------------------------- #
TIME = PUBLIC / "study-guides" / "todai-english-time-allocation" / "index.html"
TIME_LABELS = [
    ("<td>英作文</td>", "<td>英作文（第2問）</td>"),
    ("<td>日本語要約</td>", "<td>日本語要約（第1問A）</td>"),
    ("<td>和訳</td>", "<td>和訳（第4問B）</td>"),
    ("<td>リスニング</td>", "<td>リスニング（第3問）</td>"),
    ("<td>長文読解</td>", "<td>長文読解（第5問）</td>"),
    ("<td>文・語句補充など</td>", "<td>文・語句補充など（第1問B）</td>"),
    ("<td>文法・語法など</td>", "<td>文法・語法など（第4問A）</td>"),
]
TIME_NOTE = ('<p class="r91-daimon">表の（　）内の大問番号は、近年の出題形式にもとづく目安です。'
             "大問の構成は年度によって変わることがあるため、受験年度の問題冊子と東京大学の公表資料で確かめてください。</p>")
OLD_H2 = "「東大英語 時間配分」「東大 英語 時間配分」「東大英語時間配分」で探す人へ：確認する順番は同じです"
NEW_H2 = "配分表を自分用に直す順番：超過した大問を1つ選び、5分単位で調整する"
OLD_P = "表記がどうであれ、東大英語の時間配分で確認する順番は同じです。まず"
NEW_P = "東大英語の時間配分を自分用に直すときは、まず"


def time_page() -> None:
    s = TIME.read_text(encoding="utf-8")
    if "r91-daimon" in s:
        return
    i = s.find('<section id="time-example">')
    j = s.find("</table>", i)
    assert i > 0 and j > 0
    seg = s[i:j]
    for a, b in TIME_LABELS:
        assert seg.count(a) == 1, a
        seg = seg.replace(a, b)
    s = s[:i] + seg + s[j:]
    k = s.find("</table></div>", i) + len("</table></div>")
    s = s[:k] + TIME_NOTE + s[k:]
    s = s.replace(OLD_H2, NEW_H2).replace(OLD_P, NEW_P)
    TIME.write_text(bump(s), encoding="utf-8")
    print("time page improved")


def time_date() -> None:
    s = TIME.read_text(encoding="utf-8")
    new = f'更新日：<time datetime="{TODAY}">{TODAY_JP}</time>'
    if new in s:
        return
    s2 = re.sub(r'更新日：<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>', new, s, count=1)
    if s2 != s:
        TIME.write_text(s2, encoding="utf-8")
        print("time page date")


# --------------------------------------------------------------------------- #
# リンク
# --------------------------------------------------------------------------- #
def para(cls: str, lead: str, items) -> str:
    return (f'<p class="{cls}">{lead}'
            + "・".join(f'<a href="{h}">{t}</a>' for h, t in items) + "にまとめています。</p>")


def links() -> None:
    anchor = '北海道大学対策の塾</a><a href="/study-guides/juku-heiyou-norikae/">'
    add = "".join(f'<a href="{h}">{t}</a>' for h, t in NEW_LINKS)
    n = 0
    for f in PUBLIC.rglob("index.html"):
        s = f.read_text(encoding="utf-8")
        if anchor not in s or 'href="/specialty/kinoka-senko/">金岡千広対策の塾</a><a href="/study-guides/juku' in s:
            continue
        f.write_text(s.replace(anchor, anchor.replace('<a href="/study-guides', add + '<a href="/study-guides'), 1),
                     encoding="utf-8")
        n += 1
    print("footer:", n)

    sankin = [NEW_LINKS[0]]
    kinoka = [NEW_LINKS[1]]
    targets = [
        ("specialty/kankandoritsu", sankin, "関関同立と併願されることの多い京都産業・近畿・甲南・龍谷の対策は、"),
        ("study-guides/kankandoritsu-heigan", sankin, "産近甲龍を併願に入れる場合の進め方は、"),
        ("specialty/kinki-chiho", sankin, "関西の私大のうち京都産業・近畿・甲南・龍谷を目指す場合は、"),
        ("specialty/kyoto", sankin, "京都産業大学・龍谷大学などを目指す場合は、"),
        ("specialty/osaka-fu", sankin, "近畿大学などを目指す場合は、"),
        ("specialty/hyogo", sankin, "甲南大学などを目指す場合は、"),
        ("specialty/kansai", sankin, "産近甲龍との併願を考える場合は、"),
        ("specialty/chihou-kokkouritsu-juku", kinoka, "金沢・岡山・千葉・広島の4大学を目指す場合は、"),
        ("specialty/kokkouritsu", kinoka, "金沢・岡山・千葉・広島の4大学を目指す場合は、"),
        ("specialty/chiba", kinoka, "千葉大学と並べて語られる金沢・岡山・広島大学を含めた進め方は、"),
        ("specialty/ishikawa", kinoka, "金沢大学を目指す場合の進め方は、"),
        ("specialty/okayama", kinoka, "岡山大学を目指す場合の進め方は、"),
        ("specialty/hiroshima", kinoka, "広島大学を目指す場合の進め方は、"),
        ("specialty/chiba-ken", kinoka, "千葉大学を目指す場合の進め方は、"),
        ("specialty/kyutei-juku", kinoka, "旧帝大に続く地方国立大学の対策は、"),
    ]
    for rel, items, lead in targets:
        f = PUBLIC / rel / "index.html"
        if not f.exists():
            print("missing", rel)
            continue
        s = f.read_text(encoding="utf-8")
        if "r91-group" in s:
            continue
        i = s.find('<section id="pricing-note">')
        if i < 0:
            i = s.find('<div class="case-cta">')
        if i < 0:
            i = s.find("</main>")
        s = s[:i] + para("r91-group", lead, items) + s[i:]
        f.write_text(s, encoding="utf-8")
        print("group link", rel)

    # 専門対策トップ
    f = PUBLIC / "specialty" / "index.html"
    s = f.read_text(encoding="utf-8")
    marker = "<h2>志望校別の専門対策ページ</h2>"
    if "r91-group" not in s and marker in s:
        i = s.find(marker) + len(marker)
        s = s[:i] + para("r91-group", "関西の私大群と地方国立大学群の対策は、", NEW_LINKS) + s[i:]
        f.write_text(s, encoding="utf-8")
        print("group link specialty")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--links-only", action="store_true")
    args = ap.parse_args()
    for p in NEW_PAGES:
        w = sum(2 if ord(c) > 0x2E80 else 1 for c in p["title"])
        assert len(p["title"]) <= 40 and 60 <= len(p["desc"]) <= 130, (p["slug"], len(p["title"]), len(p["desc"]), w)
    if not args.links_only:
        for p in NEW_PAGES:
            path = PUBLIC / "specialty" / p["slug"] / "index.html"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(S.build_page(p), encoding="utf-8")
            print("wrote", path.relative_to(ROOT))
    time_page()
    time_date()
    links()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
