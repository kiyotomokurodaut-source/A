#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第81弾: 大学別・医学部・共通テスト科目別・模試・中学受験・定期テスト・小論文の
大量ページ生成と内部リンク配線。

    python3 tools/s81_generate.py            # 生成＋配線
    python3 tools/s81_generate.py --check    # 生成せず、題名・説明文・Island等の点検だけ
    python3 tools/s81_generate.py --write-only  # 生成だけ（配線なし）

守る決まり:
* 数値は大学・試験主催者の公表資料の範囲で、年度で変わるものは「2027年度の募集要項で
  確認」と明記する。配点の具体値は募集要項の正本に任せ、断定しない。
* 究進塾・東大伴走・SHIOK・ゴウカライズには言及しない。
* 架空の合格実績・口コミ・Review・住所・体験談は入れない。
* 確認済み事実（黒田清友、2026年3月東京大学教育学部卒業、指導実績50名以上、
  合格実績＝東大・早慶・MARCH・南山中・医学部等、みんなの学校新聞連載、
  ロギカ書房出版予定）だけを使う。
* 各節の直後に Answer Island（40〜60字）、FAQ 4問以上（40字以上の回答）、CTA、関連リンク。
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from s81_common import (  # noqa: E402
    PUBLIC, SITE, TODAY, TODAY_JP, PRICING_LINE, TRIAL_LINE,
    esc, strip_tags, display_width, table_html, write_spec, island_ok,
)
from s81_uni_data import PREF, REGION_LABEL, EXISTING_BY_PREF, UNIS, IGAKU  # noqa: E402

CTA_TEXT = (
    "45分の無料相談（オンライン）で、志望校の方式と配点、いまの成績、次の7日を整理します。"
    "相談だけでも歓迎で、無理な勧誘はしません。公式LINEには原則24時間以内に返信します。"
)

# 新規大学ページ（一般・医学部）の slug → 表示ラベル。相互リンクに使う。
NEW_UNI_LABEL: dict[str, str] = {}
NEW_UNI_PREF: dict[str, str] = {}
for _u in UNIS:
    NEW_UNI_LABEL[_u[0]] = f"{_u[1]}に強い塾"
    NEW_UNI_PREF[_u[0]] = _u[2]
for _u in IGAKU:
    NEW_UNI_LABEL[_u[0]] = f"{_u[1]} 対策"
    NEW_UNI_PREF[_u[0]] = _u[2]



# origin/main（r347〜r349 の Muse 先行分）に同じURLのページがある場合は origin を優先し、
# 生成で上書きしない。別slugで同じ大学のページがある場合は重複を避けて取り込まない。
DUP_SLUG = {
    "muroran-kogyo-daigaku": "muroran-kogyo",
    "hirosaki-daigaku": "hirosaki",
    "utsunomiya-daigaku": "utsunomiya",
    "denki-tsushin-daigaku": "denki-tsushin",
    "tokyo-noko-daigaku": "tokyo-noko",
    "shinshu-daigaku": "shinshu",
    "nagoya-shiritsu-daigaku": "nagoya-shiritsu",
    "shizuoka-kenritsu-daigaku": "shizuoka-kenritsu",
    "kyoto-furitsu-daigaku": "kyoto-furitsu",
    "nara-joshi-daigaku": "nara-joshi",
    "ryukyu-daigaku": "ryukyu",
    "kyushu-kogyo-daigaku": "kyushu-kogyo",
    "kitakyushu-shiritsu-daigaku": "kitakyushu-shiritsu",
}


def origin_pages() -> set[str]:
    try:
        out = subprocess.check_output(
            ["git", "ls-tree", "-r", "--name-only", "origin/main", "--", "public"],
            text=True, cwd=ROOT,
        )
    except Exception:
        return set()
    return {
        line[len("public/"):-len("/index.html")]
        for line in out.splitlines()
        if line.endswith("/index.html")
    }


def is_origin_page(path: str) -> bool:
    slug = path.split("/")[-1]
    return path in ORIGIN_PAGES or (path.startswith("specialty/") and slug in DUP_SLUG)


ORIGIN_PAGES = origin_pages()

def existing_label(slug: str) -> str:
    """既存ページの題名（｜の前）からリンク文言を作る。"""
    p = PUBLIC / "specialty" / slug / "index.html"
    if p.is_file():
        m = re.search(r"<title>(.*?)</title>", p.read_text(encoding="utf-8"), re.S)
        if m:
            return m.group(1).split("｜")[0].strip()
    return f"{slug} 対策"


def pref_link(pref_slug: str, label: str | None = None) -> tuple[str, str]:
    name = PREF[pref_slug][0]
    return (f"/specialty/{pref_slug}/", label or f"{name}の大学受験対策")


def region_link(region_slug: str) -> tuple[str, str]:
    return (f"/specialty/{region_slug}/", f"{REGION_LABEL[region_slug]}の大学受験対策")


def same_pref_links(pref_slug: str, exclude: str, limit: int = 4) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    seen = set()
    for slug in EXISTING_BY_PREF.get(pref_slug, []):
        if slug != exclude and slug not in seen and (PUBLIC / "specialty" / slug / "index.html").is_file():
            out.append((f"/specialty/{slug}/", existing_label(slug)))
            seen.add(slug)
    for slug, pref in NEW_UNI_PREF.items():
        target = DUP_SLUG.get(slug, slug)
        if pref == pref_slug and slug != exclude and target not in seen \
                and (PUBLIC / "specialty" / target / "index.html").is_file():
            out.append((f"/specialty/{target}/", NEW_UNI_LABEL[slug]))
            seen.add(target)
    return out[:limit]


# --------------------------------------------------------------------------- #
# 大学別（一般）の本文
# --------------------------------------------------------------------------- #
def uni_spec(u: tuple) -> dict:
    slug, name, pref_slug, kind, faculties, trait, official = u
    pref_name, region_slug, region_label = PREF[pref_slug]
    path = f"specialty/{slug}"
    title = f"{name}に強い塾・黒田塾｜東大卒塾長が直接指導"
    desc = (
        f"{name}（{pref_name}）を目指す受験生向けに、{faculties[0]}など志望学部の試験対策を"
        "東大教育学部卒の塾長が直接担当。共通テストと二次の配点から逆算した学習計画と"
        "答案添削で、合格までの道筋を作ります。"
    )
    h1 = f"{name}に強いオンライン塾。東大教育学部卒の塾長が、{name}の配点から計画と答案を見る。"
    intro = (
        f"{trait}このページでは、{name}を目指す人が最初に確認する配点・科目・併願の考え方と、"
        "東大教育学部卒の黒田清友が一人で担当する黒田塾のオンライン個別指導の進め方をまとめます。"
    )
    summary = [
        f"{name}は{pref_name}にある{kind}大学。志望学部の方式・科目・配点は2027年度の募集要項で最初に確認する",
        "共通テストと二次の配点比率から模試の得点を換算し、科目ごとの目標点を置く",
        "黒田塾は東大教育学部卒の塾長一人が、計画・授業・答案添削まで全回を直接担当する",
        "対応は英語・数学・国語・社会・小論文・面接と学習計画。大学二次試験レベルの理科は分担する",
    ]
    if kind == "国立":
        exam_para = (
            f"{name}は国立大学です。多くの学部で、大学入学共通テストの得点と、大学が実施する"
            "個別（二次）試験の得点を合計して判定します。前期日程と後期日程に分かれている場合は、"
            "日程ごとに募集人員と試験科目が違うため、両方を並べて確認します。"
        )
    elif kind == "公立":
        exam_para = (
            f"{name}は公立大学です。大学入学共通テストを課す方式と、大学独自の個別試験を"
            "組み合わせる方式があり、前期・中期・後期の日程ごとに募集人員と科目が公表されています。"
            "同じ公立大学でも学部ごとに配点が違うため、志望学部の欄を先に読みます。"
        )
    else:
        exam_para = (
            f"{name}は私立大学です。一般選抜は学部・方式ごとに科目と配点が異なり、同じ学部でも"
            "複数の方式を設けていることがあります。加えて、共通テスト利用方式や推薦・総合型を"
            "設ける学部もあるため、まず第一志望の方式を確定させます。"
        )
    sections = [
        {
            "h2": f"{name}を目指すときに、先に分ける3つ",
            "island": f"{name}の受験は、志望学部の方式と配点を最初に確定させることが出発点になります。",
            "paras": [
                trait,
                f"{name}の対策でよくある失敗は、過去問を解き始める前に「自分が受ける方式はどれか」"
                "「共通テストと二次のどちらが重いか」を決めていないことです。同じ大学でも学部や方式で"
                "科目・配点が違うため、まず2027年度の募集要項（大学公式サイトで公開）を開き、"
                "志望先の方式を確定します。",
            ],
            "h3": [
                ("志望学部・方式を最初に確定する",
                 f"{name}では学部や日程によって科目・配点が変わります。募集要項の2027年度版で、"
                 "自分が受ける学部と方式（前期・後期、一般・共通テスト利用など）を先に決めます。"),
                ("共通テストと二次の配点比率を確認する",
                 "配点比率が分かると、勉強時間の配分を決められます。共通テストと二次の配点を"
                 "書き出し、模試の得点を換算して足りない分を計算します。"),
                ("出願校の併願パターンを先に決める",
                 f"{name}を第一志望にしつつ、同じ{region_label}の大学や共通テスト利用で受けられる"
                 "私立大学を併願先に置くと、自己採点の結果で出願先を判断できます。"),
            ],
            "after": [
                "3つが決まってから、過去問と参考書の順番を決めます。決める前に演習量だけを増やすと、"
                "配点の小さい科目に時間を使いすぎることになります。",
            ],
        },
        {
            "h2": f"{name}の一般選抜は、共通テストと二次をどう組み合わせる？（2027年度）",
            "island": f"{name}の入試は、大学が公表する2027年度の募集要項で科目・配点・日程を確認するのが正本です。",
            "paras": [
                exam_para,
                f"主な学部・学群は、{'・'.join(faculties)}です。学部ごとに配点が違うため、"
                "志望学部の欄を募集要項で読み、共通テストで必要な得点と二次で必要な得点を分けて書き出します。",
                "科目・配点・日程は年度によって変わります。2027年度の募集要項が公表されたら、"
                "必ず最新年度の内容で計画を更新してください。",
            ],
            "table": {
                "caption": f"{name}の対策で確認する順番（2027年度の募集要項）",
                "head": ["確認すること", "見る場所", "決めること"],
                "rows": [
                    ["志望学部・方式", "大学公式サイトの募集要項", "受ける科目と配点"],
                    ["共通テストと二次の比率", "募集要項の配点欄", "共通テストと二次の勉強配分"],
                    ["日程・併願", "入試日程（前期・後期など）", "出願校の数と組み合わせ"],
                    ["合格者の成績開示", "大学の入試情報ページ", "目標得点の置き方"],
                ],
            },
        },
        {
            "h2": f"{name}の配点から逆算する、科目別の優先順位",
            "island": f"{name}の対策は、配点の大きい科目から時間を配分し、失点の癖を答案で確認します。",
            "paras": [
                f"模試の得点を{name}の配点比率に換算すると、どの科目の何点が合否に効くかが見えます。"
                "合計点だけを見ると「得意だから伸ばす」判断になりがちですが、配点換算では"
                "伸ばす余地の大きい科目が変わることがあります。",
                "黒田塾では、最初の相談で模試の科目別得点と答案を持ち寄っていただき、"
                "配点換算した差を科目ごとに書き出します。そのうえで、毎週の計画に"
                "「伸ばす科目」と「維持する科目」を分けて置きます。",
            ],
            "table": {
                "caption": f"黒田塾の{name}対策で担当する範囲",
                "head": ["科目・項目", "黒田塾の担当", "進め方"],
                "rows": [
                    ["英語", "担当する", "長文・英作文・和訳を答案添削し、形式に合わせて仕上げる"],
                    ["国語（現代文・古文・漢文）", "担当する", "根拠の拾い方と記述の型を添削で直す"],
                    ["数学", "担当する", "出題形式に合わせて、解く順番と計算の精度を固める"],
                    ["地歴・公民（社会）", "担当する", "配点に合わせて暗記と演習の回転数を決める"],
                    ["理科（物理・化学・生物・地学）", "大学二次試験レベルの理科は指導対象外（分担）", "学校・予備校の演習時間を週の計画に先に置く"],
                    ["小論文・面接", "担当する", "志望理由の言語化から答案・想定質問の練習まで"],
                    ["学習計画・面談", "担当する", "週単位の計画と面談で、遅れを早めに見つける"],
                ],
            },
            "bullets": [
                f"{name}の配点で換算した目標点を、科目ごとに紙に書く",
                "伸ばす科目は毎日、維持する科目は週に決まった回数で回す",
                "答案は解いた当日か翌日に直し、同じ失点が続く単元を特定する",
                "月1回、模試の結果で計画を組み直す",
            ],
        },
        {
            "h2": f"{name}に強いオンライン塾は、どこを見て選ぶ？",
            "island": f"{name}に強い塾を選ぶときは、担当が途中で変わらないか、答案添削があるかを見ます。",
            "paras": [
                f"{name}の対策を塾に頼む場合、見るべき点は「どこに通うか」よりも「誰が・何を・"
                "どう見るか」です。集団授業で形式の全体像をつかみ、個別指導で答案の添削と"
                "計画の調整を行う併用も、成立しやすい形のひとつです。",
                "確認したいのは、①志望学部の配点と形式を最初に確認してくれるか、②答案の添削があるか、"
                "③担当が途中で変わらないか、④共通テスト直前の計画の切り替えを相談できるか、の4点です。",
            ],
            "bullets": [
                "担当する講師が最初から最後まで同じか（交代制ならその頻度）",
                "英作文・記述・小論文の答案添削が含まれるか",
                "模試の結果から週の計画を組み直してくれるか",
                "無料相談で、売り込みより先に現在地の確認をしてくれるか",
            ],
        },
        {
            "h2": f"黒田塾の{name}対策は、塾長一人が最初から最後まで直接指導する",
            "island": "黒田塾は、東大教育学部卒の黒田清友が面談・授業・答案添削まで全回を一人で担当します。",
            "paras": [
                "黒田塾は、東京大学文科二類に現役合格し、2026年3月に東京大学教育学部を卒業した"
                "黒田清友が一人で運営するオンライン個別指導塾です。指導実績は累計50人以上、"
                "合格実績は東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・医学部・南山中学などがあります。",
                "指導は、45分の無料相談 → 体験授業（60分3,000円）→ 継続受講の流れです。"
                "面談のみ（月額24,000円・税込）、授業のみ（週1回・月額30,000円・税込）、"
                "面談＋授業（週1〜3回・月額54,990〜104,990円・税込）の5プランがあり、入塾金はいただいていません。",
                f"学習計画・面談・答案添削を同じ担当者が見るため、「英語は伸びたが社会が遅れた」"
                f"「計画通りに進まない」といったずれを、週単位で見つけて直せます。"
                f"教科ごとに別の先生に分かれないことが、{name}対策の一貫性になります。",
            ],
            "bullets": [
                "東京大学文科二類に現役合格、2026年3月に東京大学教育学部を卒業",
                "指導実績は累計50人以上。合格実績は東大・早慶・MARCH・南山中・医学部など",
                "教育メディア「みんなの学校新聞」で学習コラムを連載、ロギカ書房から書籍を出版予定",
                "教室を持たない完全オンラインで、全国47都道府県から受講できる",
                "無理な勧誘はしません。相談だけでも歓迎、公式LINEには原則24時間以内に返信",
            ],
        },
        {
            "h2": f"{name}の併願校と出願スケジュールの組み方",
            "island": f"{name}を第一志望にする場合も、共通テストの結果で出願先を判断できる併願計画を用意します。",
            "paras": [
                f"{name}を第一志望にする場合、同じ{region_label}の大学や、{pref_name}内の大学を"
                "併願先にすると、試験日程と出題形式の準備を共通化しやすくなります。"
                "共通テスト利用方式で受けられる私立大学を1校以上入れておくと、自己採点の結果で出願先を選べます。",
                "黒田塾では、志望校を1校に絞らず、共通テストの自己採点後にどの出願を選ぶかまでを"
                "最初の計画で決めます。倍率やボーダーは大学の公表資料で毎年変わるため、"
                "特定の数値を前提にせず、募集要項と今年度の結果で判断します。",
            ],
            "links": [pref_link(pref_slug), region_link(region_slug)]
            + same_pref_links(pref_slug, slug, 4),
        },
        {
            "h2": f"{name}の対策で、確認しておきたいこと",
            "island": f"{name}の受験情報は毎年更新されます。募集要項の年度と、塾で担当できる科目の範囲を確認してください。"
            if island_ok(f"{name}の受験情報は毎年更新されます。募集要項の年度と、塾で担当できる科目の範囲を確認してください。")
            else f"{name}の受験情報は毎年更新されます。募集要項の年度と、塾が担当できる科目の範囲を確認してください。",
            "bullets": [
                "配点・科目・日程は年度ごとに変わります。必ず大学の公式サイトで最新年度の募集要項を確認してください。",
                "黒田塾の対応科目は英語・数学・国語・社会・小論文・面接です。大学二次試験レベルの理科は"
                "指導対象外のため、理系は学校・予備校との分担を前提にご相談ください。",
                f"料金は{PRICING_LINE}です。入塾金はなく、{TRIAL_LINE}",
                "合格を保証するものではありません。学習計画の作成と答案の添削を通じて、合格までの道筋を一緒に作ります。",
            ],
        },
    ]
    faq = [
        (f"{name}に強い塾はどこですか？",
         f"黒田塾は、東京大学教育学部を卒業した黒田清友が全回を一人で担当するオンライン個別指導塾です。"
         f"{name}の対策では、志望学部の配点と形式を確認し、学習計画と答案添削をセットで進めます。"
         "45分の無料相談はオンラインで受け付けています。"),
        (f"{name}の対策はいつから始めればいいですか？",
         f"高3の春からでも間に合いますが、共通テストと二次の配点を確認し、英語・数学・国語の基礎を"
         "固める時期を早めに置くほど計画に余裕が生まれます。高2のうちに志望学部の方式を確認しておくと、"
         "科目選択の判断がぶれません。"),
        ("共通テストと二次試験、どちらを優先すればいいですか？",
         f"{name}は学部や方式で配点比率が異なるため、一律には決められません。まず募集要項の配点で"
         "共通テストと二次の比率を確認し、模試の得点を換算して、必要な得点の差が大きい方から手をつけます。"),
        (f"オンラインでも{name}の対策はできますか？",
         "できます。黒田塾は教室を持たない完全オンラインの個別指導で、全国47都道府県から受講できます。"
         "授業はビデオ通話で行い、答案は撮影して共有し、添削は文章で返します。"
         "通話が苦手な場合はテキストでの相談も可能です。"),
        ("理科や数学の指導は受けられますか？",
         "英語・数学・国語・社会・小論文・面接と学習計画を担当します。大学二次試験レベルの理科は"
         "指導対象外のため、理科は学校・予備校と分担し、その演習時間を週の計画に組み込みます。"),
        ("料金はいくらですか？",
         f"継続受講は{PRICING_LINE}の5プランで、入塾金はありません。{TRIAL_LINE}"
         "まずは45分の無料相談で、いまの成績と志望校に合わせた進め方を確認できます。"),
    ]
    related = same_pref_links(pref_slug, slug, 3) + [
        pref_link(pref_slug), region_link(region_slug),
        ("/specialty/kokkouritsu/", "国公立大学に強い塾"),
        ("/kyotsu/", "共通テスト科目別の対策"),
        ("/specialty/igakubu-juku/", "医学部に強い塾"),
        ("/pricing/", "料金・プラン"),
    ]
    # 重複を除く
    seen = set(); rel = []
    for href, label in related:
        if href not in seen:
            seen.add(href); rel.append((href, label))
    sources = []
    if official:
        sources.append((f"{name} 公式サイト（募集要項・入試情報）", official))
    return {
        "path": path, "title": title, "description": desc, "h1": h1, "intro": intro,
        "summary": summary, "sections": sections, "faq": faq,
        "cta_h2": f"{name}の対策を、現在地から組み直す。", "cta_text": CTA_TEXT,
        "related": rel[:8], "crumbs": [("黒田塾", "/"), ("大学受験の専門対策", "/specialty/"), (f"{name}対策の塾", f"/{path}/")],
        "og_image": "/og/university-exam.png",
        "keywords": f"{name} 塾, {name} 対策, {name} オンライン塾, {name} 個別指導, {name} 受験",
        "sources": sources,
    }


# --------------------------------------------------------------------------- #
# 医学部ページ
# --------------------------------------------------------------------------- #
def igaku_spec(u: tuple) -> dict:
    slug, name, pref_slug, kind, trait, official = u
    is_private = kind == "私立医学部"
    is_total = pref_slug is None
    path = f"specialty/{slug}"
    if is_total:
        pref_name = "全国"
        region_slug = None
        region_label = None
    else:
        pref_name, region_slug, region_label = PREF[pref_slug]
    title = f"{name} 対策｜東大卒塾長が直接指導｜黒田塾"
    desc = (
        f"{name}を目指す受験生向けに、共通テストと二次（個別）試験の配点から逆算した対策を"
        "東大教育学部卒の塾長が直接担当します。英語・数学・国語・面接と学習計画を一貫して見ます。"
    )
    h1 = f"{name}の対策は、配点と面接までを一人の担当で組み立てる。"
    intro = (
        f"{trait}このページでは、{name}を目指す人が最初に確認する科目・配点・併願の考え方と、"
        "東大教育学部卒の黒田清友が一人で担当する黒田塾のオンライン個別指導の進め方をまとめます。"
    )
    summary = [
        f"{name}は、共通テストと二次（個別）試験の組み合わせで合否を決める。科目・配点は2027年度の募集要項で確認する",
        "理科2科目の配点が大きい。理科は学校・予備校と分担し、その演習時間を週の計画に先に置く",
        "英語・数学・国語・小論文・面接と学習計画は、東大教育学部卒の塾長一人が直接担当する",
        "医学部は併願の組み方で受験回数が変わる。国公立・私立・地域枠を分けて計画に置く",
    ]
    exam_para = (
        "私立大学の医学部は、1次試験（学力試験）と2次試験（小論文・面接など）を組み合わせ、"
        "複数の日程で試験を実施する大学があります。科目・配点・日程・受験料は大学ごとに違うため、"
        "必ず2027年度の募集要項で確認します。"
        if is_private else
        "国公立大学の医学部は、大学入学共通テストと前期日程の二次試験（一部は後期日程も）を"
        "組み合わせ、面接や小論文を課す大学があります。共通テストの得点比率と二次の理科2科目が"
        "合否を大きく分けるため、両方の目標点を分けて置きます。"
    )
    if is_total:
        exam_para = (
            (trait.split("。")[0] + "。") +
            ("私立大学の医学部は1次試験と2次試験を組み合わせ、複数の日程で実施する大学があります。"
             "科目・配点・日程・学費は大学ごとに違うため、志望校の2027年度募集要項で確認します。"
             if is_private else
             "国公立大学の医学部は、共通テストと前期日程の二次試験（一部は後期日程も）を組み合わせ、"
             "面接や小論文を課す大学があります。共通テストの得点比率と二次の理科2科目が合否を大きく分けます。")
        )
    sections = [
        {
            "h2": f"{name}を目指すときに、先に分ける3つ",
            "island": f"{name}の受験は、共通テストと二次の配点、そして理科2科目の選択を最初に確認します。",
            "paras": [
                trait,
                "医学部の対策でよくある失敗は、理科2科目の演習に時間を取られて、英語や共通テストの"
                "他の科目が後回しになることです。医学部は合計点の勝負なので、科目ごとの配点を"
                "最初に確認し、配分を決めてから演習量を増やします。",
            ],
            "h3": [
                ("志望校の選抜方式を確定する",
                 f"{name}が共通テストと二次のどちらを重視するか、面接・小論文があるかを"
                 "2027年度の募集要項で確認します。"),
                ("理科2科目の選択を決める",
                 "物理・化学・生物から受ける2科目を早めに決め、学校・予備校の演習時間を"
                 "週の計画に先に置きます。"),
                ("併願校と受験日程を組む",
                 "国公立医学部は前期・後期、私立医学部は複数の日程があるため、"
                 "同じ時期に重ならないように出願校を並べます。"),
            ],
        },
        {
            "h2": f"{name}の入試は、共通テストと二次をどう組み合わせる？（2027年度）",
            "island": f"{name}の入試は、2027年度の募集要項で科目・配点・面接の有無を確認するのが正本です。",
            "paras": [
                exam_para,
                "医学科（医学部医学科）の募集人員は少なく、同じ大学の他学部とは配点も科目も"
                "分かれています。募集要項の「医学科」の欄を読み、共通テストで必要な得点率と"
                "二次で必要な得点を分けて書き出します。",
                "健康診断書・面接・小論文など、学力試験以外の書類がある場合も募集要項で確認します。"
                "提出期限の過ぎた書類は試験自体を受けられなくなることがあるため、出願カレンダーに"
                "入れて管理してください。",
            ],
            "table": {
                "caption": f"{name}の対策で確認する順番（2027年度の募集要項）",
                "head": ["確認すること", "見る場所", "決めること"],
                "rows": [
                    ["共通テストと二次の比率", "募集要項の配点欄", "共通テストと二次の勉強配分"],
                    ["二次の理科2科目", "募集要項の科目欄", "受ける理科の科目と演習量"],
                    ["面接・小論文の有無", "募集要項の選抜方法", "面接・小論文の準備時期"],
                    ["学費・出願資格", "募集要項と学生募集案内", "併願校との費用の比較"],
                ],
            },
        },
        {
            "h2": f"{name}の配点から逆算する、科目別の優先順位",
            "island": f"{name}の対策は、理科2科目の配点を確認し、英語と数学の時間を先に確保します。",
            "paras": [
                "医学部の受験では、理科2科目の演習に多くの時間が必要です。ただ、その時間を"
                "確保するために英語や共通テストの国語・社会を後回しにすると、合計点が伸びません。"
                "先に理科の演習時間を週の計画に置き、残りを英語・数学・国語・社会に配ります。",
                "黒田塾では、模試の科目別得点を志望大学の配点で換算し、伸ばす科目と維持する科目を"
                "分けます。理科は学校・予備校と分担するため、演習の進み具合を毎週の面談で確認し、"
                "計画に遅れが出ていないかを見ます。",
            ],
            "table": {
                "caption": f"黒田塾の{name}対策で担当する範囲",
                "head": ["科目・項目", "黒田塾の担当", "進め方"],
                "rows": [
                    ["英語", "担当する", "長文・英作文・和訳を答案添削し、形式に合わせて仕上げる"],
                    ["数学", "担当する", "出題形式に合わせて、解く順番と計算の精度を固める"],
                    ["国語（共通テスト）", "担当する", "共通テストの国語を配点に合わせて計画に入れる"],
                    ["理科（物理・化学・生物）", "大学二次試験レベルの理科は指導対象外（分担）", "学校・予備校の演習時間を週の計画に先に置く"],
                    ["小論文・面接", "担当する", "志望理由の言語化から答案・想定質問の練習まで"],
                    ["学習計画・面談", "担当する", "週単位の計画と面談で、遅れを早めに見つける"],
                ],
            },
            "bullets": [
                f"{name}の配点で換算した目標点を、科目ごとに紙に書く",
                "理科は学校・予備校の宿題と復習の時間を、週の計画に先に確保する",
                "英語と数学は毎週決まった回数を回し、答案で失点を確認する",
                "月1回、模試の結果で計画を組み直す",
            ],
        },
        {
            "h2": f"{name}に強いオンライン塾は、どこを見て選ぶ？",
            "island": f"{name}に強い塾を選ぶときは、理科の分担と、計画・面接を誰が一貫して見るかを見ます。",
            "paras": [
                "医学部の対策を塾に頼む場合、理科まで全部を1つの塾で見ようとすると費用が大きくなります。"
                "学校・予備校で進める理科はそのままに、英語・数学・小論文・面接と全科目の学習計画を"
                "塾に任せる分担の形が、費用と効果の両面で成立しやすい選び方です。",
                "確認したいのは、①理科とそれ以外の担当範囲を最初に文書で決めてくれるか、"
                "②面接・小論文の練習に付き合ってくれるか、③面談で進捗を見直してくれるか、"
                "④無料相談で費用と期間を示してくれるか、の4点です。",
            ],
            "bullets": [
                "理科の指導をどこまで塾に任せるか（担当範囲）を最初に決められるか",
                "面接・小論文の添削や練習が含まれるか",
                "模試の結果から週の計画を組み直してくれるか",
                "料金が月額で明確か（入塾金・追加費用の有無）",
            ],
        },
        {
            "h2": f"黒田塾の{name}対策は、塾長一人が最初から最後まで直接指導する",
            "island": "黒田塾は、東大教育学部卒の黒田清友が面談・授業・答案添削まで全回を一人で担当します。",
            "paras": [
                "黒田塾は、東京大学文科二類に現役合格し、2026年3月に東京大学教育学部を卒業した"
                "黒田清友が一人で運営するオンライン個別指導塾です。指導実績は累計50人以上、"
                "合格実績は東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・医学部・南山中学などがあります。",
                "指導は、45分の無料相談 → 体験授業（60分3,000円）→ 継続受講の流れです。"
                "面談のみ（月額24,000円・税込）、授業のみ（週1回・月額30,000円・税込）、"
                "面談＋授業（週1〜3回・月額54,990〜104,990円・税込）の5プランがあり、入塾金はいただいていません。",
                f"医学部受験では、英語・数学・面接と全科目の学習計画を同じ担当者が見ることで、"
                f"「理科に時間を取られて英語が止まった」「面接の準備が直前だけになった」"
                f"といったずれを早めに直せます。",
            ],
            "bullets": [
                "東京大学文科二類に現役合格、2026年3月に東京大学教育学部を卒業",
                "指導実績は累計50人以上。合格実績は東大・早慶・MARCH・南山中・医学部など",
                "教育メディア「みんなの学校新聞」で学習コラムを連載、ロギカ書房から書籍を出版予定",
                "教室を持たない完全オンラインで、全国47都道府県から受講できる",
                "無理な勧誘はしません。相談だけでも歓迎、公式LINEには原則24時間以内に返信",
            ],
        },
        {
            "h2": f"{name}の併願は、国公立・私立・地域枠でどう組む？",
            "island": f"{name}の併願は、国公立・私立医学部・地域枠を分け、試験日程が重ならないように組みます。",
            "paras": [
                "医学部の受験は、国公立の前期・後期と、私立医学部の複数日程を組み合わせるため、"
                "出願校の数と日程が計画を大きく左右します。学費も含めて、家庭で話し合ったうえで"
                "併願先を絞ります。",
                "地域枠や推薦枠は、出身地・学校・条件が決まっていることがあります。募集要項で"
                "出願資格を確認し、使える場合は共通テストの目標点を別に立てます。",
            ],
            "links": ([pref_link(pref_slug), region_link(region_slug)] if pref_slug else [])
            + ([("/specialty/igakubu-kokkouritsu/", "国公立医学部の対策")] if is_private else [("/specialty/igakubu-shiritsu/", "私立医学部の対策")])
            + [("/specialty/igakubu-juku/", "医学部に強い塾"), ("/specialty/igakubu-buntan/", "医学部受験の分担型対策")],
        },
        {
            "h2": f"{name}の対策で、確認しておきたいこと",
            "island": f"{name}の受験情報は毎年更新されます。募集要項の年度と、塾が担当できる科目の範囲を確認してください。",
            "bullets": [
                "配点・科目・日程・学費は年度ごとに変わります。必ず大学の公式サイトで最新年度の募集要項を確認してください。",
                "黒田塾の対応科目は英語・数学・国語・社会・小論文・面接です。大学二次試験レベルの理科は"
                "指導対象外のため、理科は学校・予備校との分担を前提にご相談ください。",
                f"料金は{PRICING_LINE}です。入塾金はなく、{TRIAL_LINE}",
                "合格を保証するものではありません。学習計画の作成と答案の添削を通じて、合格までの道筋を一緒に作ります。",
            ],
        },
    ]
    faq = [
        (f"{name}に強い塾はどこですか？",
         f"黒田塾は、東京大学教育学部を卒業した黒田清友が全回を一人で担当するオンライン個別指導塾です。"
         f"{name}の対策では、共通テストと二次の配点を確認し、英語・数学・面接と学習計画を"
         "一貫して担当します。45分の無料相談はオンラインで受け付けています。"),
        (f"{name}の理科は誰が教えますか？",
         "大学二次試験レベルの理科は黒田塾の指導対象外です。理科は学校・予備校で進めていただき、"
         "黒田塾は英語・数学・国語・小論文・面接と全科目の学習計画を担当します。"
         "理科の演習時間を週の計画に組み込み、進み具合を面談で確認します。"),
        (f"{name}の対策はいつから始めればいいですか？",
         "医学部は理科2科目の演習量が必要なため、高2のうちに志望校の科目・配点と理科の選択を"
         "確認し、高3の春から共通テストと二次の計画を回すのが安全です。面接・小論文は"
         "志望理由を言葉にする作業から早めに始めます。"),
        (f"オンラインでも{name}の対策はできますか？",
         "できます。黒田塾は教室を持たない完全オンラインの個別指導で、全国47都道府県から受講できます。"
         "授業はビデオ通話で行い、答案は撮影して共有し、添削は文章で返します。"
         "通話が苦手な場合はテキストでの相談も可能です。"),
        (f"{name}の併願はどう組めばいいですか？",
         "国公立医学部の前期・後期と、私立医学部の複数日程を並べ、試験日が重ならないように組みます。"
         "地域枠・推薦枠は出願資格が決まっているため、募集要項で確認してから使うか決めます。"),
        ("料金はいくらですか？",
         f"継続受講は{PRICING_LINE}の5プランで、入塾金はありません。{TRIAL_LINE}"
         "まずは45分の無料相談で、いまの成績と志望校に合わせた進め方を確認できます。"),
    ]
    related = []
    if pref_slug:
        related += same_pref_links(pref_slug, slug, 2) + [pref_link(pref_slug), region_link(region_slug)]
    related += [
        ("/specialty/igakubu-kokkouritsu/", "国公立医学部の対策"),
        ("/specialty/igakubu-shiritsu/", "私立医学部の対策"),
        ("/specialty/igakubu-juku/", "医学部に強い塾"),
        ("/kyotsu/", "共通テスト科目別の対策"),
        ("/pricing/", "料金・プラン"),
    ]
    seen = set(); rel = []
    for href, label in related:
        if href not in seen:
            seen.add(href); rel.append((href, label))
    sources = []
    if official:
        sources.append((f"{name} 公式サイト（募集要項・入試情報）", official))
    return {
        "path": path, "title": title, "description": desc, "h1": h1, "intro": intro,
        "summary": summary, "sections": sections, "faq": faq,
        "cta_h2": f"{name}の対策を、現在地から組み直す。", "cta_text": CTA_TEXT,
        "related": rel[:8],
        "crumbs": [("黒田塾", "/"), ("大学受験の専門対策", "/specialty/"), (f"{name} 対策", f"/{path}/")],
        "og_image": "/og/university-exam.png",
        "keywords": f"{name} 対策, {name} 塾, 医学部 対策, 医学部 オンライン塾, {name} 配点",
        "sources": sources,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--write-only", action="store_true")
    args = ap.parse_args()

    specs: list[dict] = []
    for u in UNIS:
        specs.append(uni_spec(u))
    for u in IGAKU:
        specs.append(igaku_spec(u))

    try:
        from s81_other_data import other_specs
        specs += other_specs()
    except ImportError:
        print("s81_other_data はまだありません（大学ページのみ）")

    specs = [sp for sp in specs if not is_origin_page(sp["path"])]
    problems: list[str] = []
    for spec in specs:
        if args.check:
            # 書き込まずに点検
            tmp = []
            _validate_only(spec, tmp)
            problems += tmp
        else:
            write_spec(spec, problems)

    # グローバル重複（題名・説明文）
    seen_t, seen_d = {}, {}
    for spec in specs:
        t, d = spec["title"], spec["description"]
        if t in seen_t:
            problems.append(f"title重複: {spec['path']} と {seen_t[t]}")
        seen_t[t] = spec["path"]
        if d in seen_d:
            problems.append(f"desc重複: {spec['path']} と {seen_d[d]}")
        seen_d[d] = spec["path"]

    if problems:
        print("\n".join(problems))
        print(f"問題 {len(problems)}件")
        return 1
    print(f"{len(specs)}ページを書き込みました（問題0）")

    if not args.write_only and not args.check:
        try:
            from s81_wire import wire_all
            wire_all()
        except ImportError:
            print("s81_wire はまだありません")
    return 0


def _validate_only(spec: dict, problems: list[str]) -> None:
    """write_spec の点検部分だけを行う（書き込みなし）。"""
    from s81_common import build_page  # noqa: F401

    title, desc, h1 = spec["title"], spec["description"], spec["h1"]
    if not 12 <= len(title) <= 42:
        problems.append(f"{spec['path']}: title {len(title)}字")
    if display_width(title) > 66:
        problems.append(f"{spec['path']}: title幅 {display_width(title)}")
    if not 60 <= len(desc) <= 120:
        problems.append(f"{spec['path']}: desc {len(desc)}字")
    if len(h1) > 70:
        problems.append(f"{spec['path']}: h1 {len(h1)}字")
    head = title.split("｜")[0]
    grams = {head[i:i + 3] for i in range(max(0, len(head) - 2))}
    if grams and not any(g in h1 for g in grams):
        problems.append(f"{spec['path']}: H1にtitleの主題語なし ({head} / {h1[:20]})")
    h2s = [s["h2"] for s in spec["sections"]] + ["よくある質問"]
    if len(h2s) != len(set(h2s)):
        problems.append(f"{spec['path']}: H2重複")
    if len(spec["sections"]) < 5:
        problems.append(f"{spec['path']}: H2が{len(spec['sections'])}個")
    for sec in spec["sections"]:
        if sec.get("island") and not island_ok(sec["island"]):
            problems.append(
                f"{spec['path']}: island {len(strip_tags(sec['island']))}字「{sec['island'][:16]}」"
            )
        for p in sec.get("paras", []) + sec.get("after", []):
            if len(p) > 400:
                problems.append(f"{spec['path']}: 400字超の段落（{len(p)}字）")
    if len(spec["faq"]) < 4:
        problems.append(f"{spec['path']}: FAQ {len(spec['faq'])}問")
    for q, a in spec["faq"]:
        if len(a) < 40:
            problems.append(f"{spec['path']}: FAQ回答40字未満「{q[:16]}」")
    if len(spec["related"]) < 3:
        problems.append(f"{spec['path']}: 関連{len(spec['related'])}本")


if __name__ == "__main__":
    raise SystemExit(main())
