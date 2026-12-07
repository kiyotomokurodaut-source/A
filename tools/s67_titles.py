#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第67弾: Google検索結果の見出し（title）を「東大卒の塾長が直接指導・合格実績」へ磨き、
主要集客ページの description・内部リンク・信頼の事実を補強する。

    python3 tools/s67_titles.py            # 実行（冪等）
    python3 tools/s67_titles.py --check    # 書かずに適用状況だけ確認（未適用があれば exit 1）

黒田さんの指示（2026-12-07）:
「黒田塾SEOの強化、Googleで検索したときの見出しももっと惹きつけられるものに変える
（合格実績多数、MARCHに強い、早慶に強い、東大卒の塾長が教える、など）も続けて」

事実の線引き:
- 使う事実はサイト既存のものだけ。東大教育学部卒（文科二類に現役合格）・代表が全回担当・
  累計50人以上を指導・合格実績は東大／早稲田／慶應／明治／法政／医学部／難関中学／外国語大学など。
- 京大・青学・立教・中央など、サイトが個別の合格実績を謳っていない大学には「合格実績」を付けない。
- 人数・合格率・年度別内訳は足さない。合格保証の文言も足さない。
- オンライン専業（住所・電話・校舎を出さない）は維持する。

変えるのは head の title / description と、対になる og・twitter・JSON-LD
（WebPage の name/description、Article・Service の headline/description/name）だけ。
H1・本文・料金・実績の数値は変えない（本文の追記は BODY の3か所のみ、下記）。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"

TITLE_MIN, TITLE_MAX = 18, 40
TITLE_WIDTH_MAX = 66
DESC_MIN, DESC_MAX = 80, 118

# rel -> dict(t=新title, d=新description)
HEAD: dict[str, dict[str, str]] = {
    # ---- トップ・主要ハブ -------------------------------------------------
    "": dict(
        t="大学受験のオンライン塾｜東大卒の塾長が直接指導・合格実績｜黒田塾",
        d="東京大学教育学部卒の塾長・黒田清友が、授業も学習管理も答案添削も全回一人で担当するオンライン個別指導塾。合格実績は東大・早慶・MARCH（明治・法政）・医学部など。入塾金なし・月額24,000円から、全国対応・無料相談はLINEで。",
    ),
    "specialty": dict(
        t="大学受験の専門対策｜東大・早慶・MARCHに強い塾長｜黒田塾",
        d="東大・早稲田・慶應・MARCH・関関同立・旧帝大・医学部の専門対策。東大教育学部卒の塾長が、志望校の出題傾向から逆算した計画と答案添削を一人で担当します。合格実績は東大・早慶・明治・法政・医学部など。30分の無料相談あり。",
    ),
    "daigaku-juken": dict(
        t="大学受験の塾｜志望校から逆算・東大卒の塾長が直接指導｜黒田塾",
        d="大学受験の塾を選ぶ前に、志望校・方式・科目・時間の4層で計画を決めます。東大卒の塾長が志望校から逆算した学習計画と答案添削を一人で担当。学年別カレンダー、塾4形態の使い分け、料金まで整理します。30分の無料相談あり。",
    ),
    "chugaku-juken": dict(
        # 「中学受験のオンライン塾」は /chugaku-juken/online/ が持つので、ハブは「中学受験の塾」
        t="中学受験の塾｜東大卒の塾長が直接指導｜黒田塾",
        d="中学受験の塾なら黒田塾。オンライン専業で、授業・宿題・直しの3層と週の時間設計から、東大卒の塾長が一人で計画と答案を担当します。学年別の目安、塾4形態の比較、志望校別の進め方、料金まで。入塾金なし・月額24,000円から。",
    ),
    "koko-juken": dict(
        t="高校受験のオンライン塾｜東大卒の塾長が直接指導｜黒田塾",
        d="高校受験は内申・当日点・制度の3層で決まります。東大卒の塾長が、学年別カレンダーから定期テスト・提出物・過去問まで一人で計画し、答案を添削します。塾4形態の使い分けと料金も整理。30分の無料相談あり。",
    ),
    "daigaku-juken/online": dict(
        # トップが「大学受験のオンライン塾」を持つため、こちらは「選び方」を主題にする（共食い防止）
        t="大学受験のオンライン塾の選び方｜自宅で完結させる週の設計｜黒田塾",
        d="大学受験をオンラインで完結させるには、自宅の環境と週の型が必要です。ライブ個別・映像・自習の3形態、映像授業が続かない理由、つまずきの検知、費用を東大教育学部卒が整理します。",
    ),
    "juku": dict(
        t="大学受験の個別指導塾の選び方｜東大卒の塾長が全回担当｜黒田塾",
        d="大学受験の個別指導塾は、料金の決まり方・担当が変わらないか・計画と添削の体制で選びます。黒田塾は東大卒の塾長が全回担当し、面談のみ月額24,000円から。他塾との比較表、確認項目、30分の無料相談の流れをまとめました。",
    ),
    "online-tutoring": dict(
        t="大学受験のオンライン個別指導｜月額30,000円〜・東大卒塾長｜黒田塾",
        d="オンラインで受ける90分の個別授業。通塾型の個別指導塾・学生家庭教師との違いを比較表で整理し、授業のみ月額30,000円（税込・週1回）から面談付きまで選べます。東大卒の塾長が全回担当。30分の無料相談はオンラインで。",
    ),
    "about": dict(
        t="講師紹介｜東大教育学部卒・黒田清友｜合格実績と指導50人以上｜黒田塾",
        d="黒田塾の塾長・黒田清友は東京大学文科二類に現役合格、教育学部卒。集団塾・個別指導塾・家庭教師との比較表、累計50人以上の指導、東大・早慶・明治・法政・医学部・難関中学・外国語大学などの合格実績を掲載しています。",
    ),
    "pricing": dict(
        t="料金｜単発添削3,000円・入塾金なし・月額24,000円〜｜黒田塾",
        d="単発添削は1答案3,000円、体験授業は1時間3,000円、スポット相談は60分12,000円、継続受講は月額24,000円から104,990円の5プラン（税込・月4セット）。入塾金なし。授業も学習管理も東大卒の塾長が全回担当します。",
    ),
    "contact": dict(
        t="無料相談30分｜通話なし・テキストだけでもOK｜黒田塾",
        d="黒田塾の30分無料相談。志望校・模試・教材・学習時間から、最優先課題と次の7日を整理します。LINEでも相談文でも申し込め、通話が苦手ならテキストだけで完結。入塾は必須ではなく、相談だけで終えてもかまいません。",
    ),
    "shindan": dict(
        t="2分の簡易AI診断｜無料・登録不要で教材と次の一手｜黒田塾",
        d="学年・志望校・困っている教科と理解度、学習時間に答えるだけで、今のタイプと優先課題、おすすめ教材をその場で案内します。登録不要・無料で、回答はブラウザの中だけで処理。結果に応じてLINE相談も選べます。",
    ),
    "futoko": dict(
        t="不登校の子のオンライン個別指導｜東大卒の塾長・通話なしOK｜黒田塾",
        d="不登校の小学生・中学生・高校生の勉強を、東大卒の塾長がオンライン1対1で担当します。通話が難しい時期はテキストだけで進められます。再開の順番、出席扱いの確認先、進学までの道筋、料金を整理します。",
    ),
    "hattatsu": dict(
        t="発達障害・グレーゾーンの学習支援｜東大卒の塾長が1対1で担当｜黒田塾",
        d="発達障害やグレーゾーンと言われた子の勉強を、東大卒の塾長がオンライン1対1で担当します。1問を小さく分ける、指示を文章で残すなど、その子の学び方に合わせた進め方と、相談で決めること、料金を整理します。",
    ),
    "chiho-juku": dict(
        t="近くに塾がない・田舎のオンライン塾｜東大卒が全回担当｜黒田塾",
        d="近くに塾がない地域でも、東大教育学部卒の黒田清友にオンラインで1対1の受験指導を受けられます。全国47都道府県から受講でき、東大・早慶・MARCH・中学受験に対応。体験授業は1時間3,000円です。",
    ),
    # ---- 大学群の「◯◯塾」ページ（主戦場） -------------------------------
    "specialty/march-juku": dict(
        t="MARCH塾｜MARCHに強い東大卒の塾長が直接指導｜黒田塾",
        d="MARCH（明治・青学・立教・中央・法政）の塾なら黒田塾。5大学の形式差と配点から頼む範囲を決め、東大卒の塾長が答案添削と週の計画を直接担当します。合格実績に明治・法政・東京大学・早慶・医学部など。入塾金なし・月額24,000円から。",
    ),
    "specialty/sokei-juku": dict(
        t="早慶塾｜早慶に強い東大卒の塾長が直接指導｜黒田塾",
        d="早慶（早稲田・慶應）の塾なら黒田塾。学部と方式ごとに違う出題を、東大卒の塾長が答案添削と学習計画で直接担当します。早稲田・慶應の両方に合格実績があり、入塾金なし・月額24,000円から全国どこからでもオンラインで受講できます。",
    ),
    "todai-juku": dict(
        t="東大塾｜東大合格実績・東大卒の塾長が直接指導｜黒田塾",
        d="東大受験の塾なら黒田塾。東大文科二類に現役合格した塾長が、英語・数学・国語・社会の答案と90日計画を直接見ます。合格実績に東京大学・早慶・医学部など。入塾金なし・月額24,000円から、30分の無料相談は全国オンラインで。",
    ),
    "specialty/kyodai-juku": dict(
        t="京大塾｜京大二次の記述を東大卒の塾長が直接添削｜黒田塾",
        d="京大受験の塾なら黒田塾。前期日程の学部別配点から逆算し、京大二次の記述答案を東大卒の塾長が毎回添削します。共通テストと二次の時期配分、併願設計まで一人で担当。入塾金なし・月額24,000円から、30分の無料相談あり。",
    ),
    "specialty/kyutei-juku": dict(
        t="旧帝大の塾｜7大学の配点別に東大卒の塾長が直接指導｜黒田塾",
        d="旧帝大7大学の塾なら黒田塾。北海道・東北・名古屋・大阪・九州など、大学ごとに違う二次の配点と記述の性格から学習計画を組み、東大卒の塾長が答案を直接添削します。入塾金なし・月額24,000円から、地方からもオンラインで。",
    ),
    "specialty/kankandoritsu-juku": dict(
        t="関関同立塾｜4大学の配点別に東大卒の塾長が直接指導｜黒田塾",
        d="関関同立（関大・関学・同志社・立命館）の塾なら黒田塾。4大学で違う配点・日程・英語の形式から志望校を逆算し、東大卒の塾長が答案添削と計画を直接担当します。入塾金なし・月額24,000円から、大阪・京都からもオンラインで。",
    ),
    "specialty/nitto-komasen": dict(
        t="日東駒専の塾｜基礎固めから東大卒の塾長が直接指導｜黒田塾",
        d="日東駒専（日本・東洋・駒澤・専修）の塾なら黒田塾。基礎から標準を落とさない精度を最優先に、大学ごとの形式差に合わせて東大卒の塾長が計画と答案添削を直接担当します。入塾金なし・月額24,000円から、30分の無料相談あり。",
    ),
    "specialty/igakubu-juku": dict(
        t="医学部の塾｜数学・英語を東大卒の塾長が直接指導｜黒田塾",
        d="医学部受験の塾なら黒田塾。数学と英語を中心に、志望校の配点から逆算した計画と答案添削を東大卒の塾長が直接担当します。理科は大学二次レベルが対象外であることを明記。浪人費用や国公立・私立の併願の組み方も整理します。",
    ),
    # ---- 主要大学（合格実績が確認できている大学だけ「合格実績あり」） -----
    "specialty/waseda": dict(
        t="早稲田大学対策の塾｜合格実績あり・東大卒の塾長が指導｜黒田塾",
        d="早稲田大学は学部ごとに入試科目も出題傾向も大きく異なります。英語の比重が高い学部、国語の記述が鍵になる学部など、志望学部に絞った対策を東大卒講師が個別指導。過去問の使い方から学習計画まで一貫して設計します。",
    ),
    "specialty/keio": dict(
        t="慶應義塾大学対策の塾｜合格実績あり・東大卒の塾長が指導｜黒田塾",
        d="慶應義塾大学の専門対策。小論文と英語を軸に、学部ごとに違う出題形式と配点へ合わせて、東大卒の塾長が答案添削と学習計画を直接担当します。慶應への合格実績あり。過去問の使い方から直前の仕上げまで設計します。",
    ),
    "specialty/meiji": dict(
        t="明治大学対策の塾｜合格実績あり・東大卒の塾長が指導｜黒田塾",
        d="明治大学の専門対策。学部ごとに違う配点と方式を分け、合計点から逆算した学習計画と答案添削を東大卒の塾長が直接担当します。明治大学への合格実績あり。過去問の使い方、併願設計、直前の仕上げまで一貫して設計します。",
    ),
    "specialty/hosei": dict(
        t="法政大学対策の塾｜合格実績あり・東大卒の塾長が指導｜黒田塾",
        d="法政大学の専門対策。方式ごとに違う科目と配点を整理し、合計点から逆算した学習計画と答案添削を東大卒の塾長が直接担当します。法政大学への合格実績あり。過去問の使い方、併願設計、直前の仕上げまで一貫して設計します。",
    ),
    # ---- 文字幅オーバー（deep #121）の解消 -------------------------------
    "specialty/kikokusei": dict(
        t="帰国子女・帰国生の大学受験｜海外から東大卒の塾長が指導｜黒田塾",
        d="帰国生・海外在住の大学受験は、日本のカリキュラムとの差の把握と、帰国生入試・一般入試の方式選びが要です。オンラインで時差に対応し、東大卒講師が一人で担当する個別指導で、国語・社会などの不足分を計画的に埋めます。",
    ),
}

# 本文への追記・内部リンクの付け替え。(rel, 置換前, 置換後) の完全一致置換。
# ホーム上部の事実バーに合格実績を1つ足し、大学群セクションの「対策の塾」リンクを
# 実際の「◯◯塾」ページ（第67弾で見出しを磨いた主戦場）へ向け直す。
BODY: list[tuple[str, str, str]] = [
    (
        "",
        '<span>累計指導人数<b>50</b>人以上</span><span>無理な勧誘なし・相談だけでも歓迎</span>',
        '<span>累計指導人数<b>50</b>人以上</span><span>合格指導は東大・早慶・MARCH・医学部など</span><span>無理な勧誘なし・相談だけでも歓迎</span>',
    ),
    (
        "",
        '<a href="/specialty/kyodai/"><span>京大</span>京大対策の塾（オンライン個別指導）',
        '<a href="/specialty/kyodai-juku/"><span>京大</span>京大塾（オンライン個別指導）',
    ),
    (
        "",
        '<a href="/specialty/march/"><span>MARCH</span>MARCH対策の塾（オンライン個別指導）',
        '<a href="/specialty/march-juku/"><span>MARCH</span>MARCH塾（オンライン個別指導）',
    ),
    (
        "",
        '<a href="/specialty/kankandoritsu/"><span>関関同立</span>関関同立対策の塾（オンライン個別指導）',
        '<a href="/specialty/kankandoritsu-juku/"><span>関関同立</span>関関同立塾（オンライン個別指導）',
    ),
    # トップの twitter:title / twitter:description は第68弾（tools/s68_publish_20261207.py）が
    # origin の題名に合わせて補完済み。第67弾の文面（30分・独自title）は採らない。
    # 慶應ページは title を「慶應義塾大学」で始めるため、H1 も大学名で揃える（#123 の整合）
    (
        "specialty/keio",
        "<h1>慶應専門対策。<br/>小論文と英語を、学部別に仕上げる。</h1>",
        "<h1>慶應義塾大学専門対策。<br/>小論文と英語を、学部別に仕上げる。</h1>",
    ),
]


# 2026-12-07 の公開マージ（第68弾）: 下記の題名は origin/main の r148（14:10）・
# r151〜r153（20:00）が同日、本人の同じ指示でより新しく差し替えて公開済みのため採らない
# （brief「競合は origin 優先」。r148 は公開後2週間の再測期間中）。本文（BODY）の改善は
# 従来どおり適用する。ここを空にすれば題名も従来どおり適用する。
SUPERSEDED: frozenset[str] = frozenset({
    '',
    'about',
    'chiho-juku',
    'chugaku-juken',
    'contact',
    'daigaku-juken',
    'daigaku-juken/online',
    'futoko',
    'hattatsu',
    'juku',
    'koko-juken',
    'online-tutoring',
    'pricing',
    'specialty',
    'specialty/hosei',
    'specialty/igakubu-juku',
    'specialty/kankandoritsu-juku',
    'specialty/keio',
    'specialty/kikokusei',
    'specialty/kyodai-juku',
    'specialty/kyutei-juku',
    'specialty/march-juku',
    'specialty/meiji',
    'specialty/nitto-komasen',
    'specialty/sokei-juku',
    'specialty/waseda',
    'todai-juku',
})


def width(s: str) -> int:
    return sum(2 if ord(c) > 0x2E7F else 1 for c in s)


def h1_of(html: str) -> str:
    m = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S)
    return re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else ""


def validate() -> None:
    problems: list[str] = []
    seen_t: dict[str, str] = {}
    seen_d: dict[str, str] = {}
    for rel, d in HEAD.items():
        t, x = d["t"], d["d"]
        if not TITLE_MIN <= len(t) <= TITLE_MAX:
            problems.append(f"{rel or '/'}: title {len(t)}字（{TITLE_MIN}-{TITLE_MAX}）")
        if width(t) > TITLE_WIDTH_MAX:
            problems.append(f"{rel or '/'}: title 表示幅 {width(t)}（>{TITLE_WIDTH_MAX}）")
        if not DESC_MIN <= len(x) <= DESC_MAX:
            problems.append(f"{rel or '/'}: description {len(x)}字（{DESC_MIN}-{DESC_MAX}）")
        if t in seen_t:
            problems.append(f"{rel or '/'}: title が {seen_t[t]} と重複")
        if x in seen_d:
            problems.append(f"{rel or '/'}: description が {seen_d[x]} と重複")
        seen_t[t] = rel or "/"
        seen_d[x] = rel or "/"
        f = PUBLIC / rel / "index.html"
        if not f.is_file():
            problems.append(f"{rel or '/'}: ページがない")
            continue
        # deep #123: H1 が title の主題語（3文字n-gram）を含む
        head = t.split("｜")[0]
        grams = {head[i:i + 3] for i in range(max(0, len(head) - 2))}
        # BODY の置換（H1の訂正など）を反映した後の H1 で判定する
        future = f.read_text(encoding="utf-8")
        for brel, bold, bnew in BODY:
            if brel == rel and bold in future:
                future = future.replace(bold, bnew, 1)
        h1 = h1_of(future)
        if grams and not any(g in h1 for g in grams):
            problems.append(f"{rel or '/'}: H1 に title の主題語がない（{head} / {h1[:20]}）")
    for rel, old, new in BODY:
        if sum(1 for _ in re.finditer(re.escape(old), (PUBLIC / rel / "index.html").read_text(encoding="utf-8"))) > 1:
            problems.append(f"{rel or '/'}: BODY の置換前文字列が複数箇所にある")
    if problems:
        raise SystemExit("定義に誤り:\n  " + "\n  ".join(problems))


def set_meta(html: str, attr: str, key: str, value: str) -> str:
    """meta の値を差し替える。

    このサイトは content が先の形（テンプレート）と、属性が先の形（トップページ）が
    混在しているので、両方を見て、あった形のまま値だけを変える。
    """
    esc = escape(value, quote=True)
    pat_a = re.compile(r'<meta content="[^"]*" ' + attr + r'="' + re.escape(key) + r'"/>')
    if pat_a.search(html):
        return pat_a.sub(
            lambda _m: f'<meta content="{esc}" {attr}="{key}"/>', html, count=1
        )
    pat_b = re.compile(r'<meta ' + attr + r'="' + re.escape(key) + r'" content="[^"]*">')
    if pat_b.search(html):
        return pat_b.sub(
            lambda _m: f'<meta {attr}="{key}" content="{esc}">', html, count=1
        )
    return html


def set_json_title_desc(
    html: str, url: str, title: str, desc: str, old_title: str, old_desc: str
) -> str:
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    if not m:
        return html
    data = json.loads(m.group(1))
    changed = False
    for node in data.get("@graph", []):
        nid = node.get("@id", "")
        typ = node.get("@type", "")
        if not nid.startswith(url + "#"):
            continue
        if typ in {"WebPage", "ProfilePage", "ContactPage"}:
            if node.get("name") != title:
                node["name"] = title
                changed = True
            if node.get("description") != desc:
                node["description"] = desc
                changed = True
            continue
        if typ in {"Article", "BlogPosting", "NewsArticle"}:
            if "headline" in node and node["headline"] != title:
                node["headline"] = title
                changed = True
            if "description" in node and node["description"] != desc:
                node["description"] = desc
                changed = True
            continue
        if node.get("headline") == old_title and node["headline"] != title:
            node["headline"] = title
            changed = True
        if node.get("name") == old_title and node["name"] != title:
            node["name"] = title
            changed = True
        if node.get("description") == old_desc and node["description"] != desc:
            node["description"] = desc
            changed = True
    if not changed:
        return html
    out_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return html[: m.start(1)] + out_json + html[m.end(1):]


def apply_head(rel: str, d: dict[str, str], check: bool) -> str:
    path = PUBLIC / rel / "index.html"
    html = path.read_text(encoding="utf-8")
    orig = html
    url = f"{SITE}/{'' if rel == '' else rel + '/'}"
    m = re.search(r"<title>(.*?)</title>", html, re.S)
    if not m:
        raise SystemExit(f"titleがない: {rel}")
    old_title = m.group(1)
    md = re.search(r'<meta content="([^"]*)" name="description"/>', html)
    old_desc = md.group(1) if md else ""
    html = html[: m.start(1)] + escape(d["t"]) + html[m.end(1):]
    html = set_meta(html, "name", "description", d["d"])
    html = set_meta(html, "property", "og:description", d["d"])
    html = set_meta(html, "name", "twitter:description", d["d"])
    html = set_meta(html, "property", "og:title", d["t"])
    html = set_meta(html, "name", "twitter:title", d["t"])
    html = set_meta(html, "property", "og:image:alt", d["t"])
    html = set_meta(html, "name", "twitter:image:alt", d["t"])
    html = set_json_title_desc(html, url, d["t"], d["d"], old_title, old_desc)
    if html == orig:
        return f"skip (already): {rel or '/'}"
    if check:
        return f"would apply: {rel or '/'} | {old_title} -> {d['t']}"
    path.write_text(html, encoding="utf-8")
    return f"applied: {rel or '/'} | {old_title} -> {d['t']}"


def apply_body(check: bool) -> list[str]:
    out: list[str] = []
    for rel, old, new in BODY:
        path = PUBLIC / rel / "index.html"
        html = path.read_text(encoding="utf-8")
        if new in html and old not in html:
            out.append(f"skip (already): body {rel or '/'}")
            continue
        if old not in html:
            raise SystemExit(f"BODY の置換前が見つからない: {rel or '/'} {old[:40]}")
        if check:
            out.append(f"would apply: body {rel or '/'} {old[:30]}…")
            continue
        path.write_text(html.replace(old, new, 1), encoding="utf-8")
        out.append(f"applied: body {rel or '/'} {old[:30]}…")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="書かずに未適用だけ表示")
    args = ap.parse_args()
    validate()

    head = [apply_head(rel, d, args.check) for rel, d in HEAD.items()
            if rel not in SUPERSEDED]
    for rel in SUPERSEDED:
        if rel in HEAD:
            head.append(f"skip (origin r148/r152): {rel or '/'}")
    body = apply_body(args.check)
    changed = [r for r in head + body if r.startswith(("applied:", "would apply:"))]
    for r in head + body:
        if not r.startswith("skip"):
            print(" ", r)
    print(f"head 対象 {len(HEAD) - len(SUPERSEDED & set(HEAD))}ページ（origin採用のため対象外 "
          f"{len(SUPERSEDED & set(HEAD))}） / body 置換 {len(BODY)}件 / 変更 {len(changed)}"
          f" / 既適用 {len(head) + len(body) - len(changed) - 0}")
    if args.check and changed:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
