#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第82弾: 全国大学×学部別のSEO大量展開（大学×学部の独立記事 + 全国一覧ハブ）。

    python3 tools/s82b_generate.py            # 生成
    python3 tools/s82b_generate.py --check    # 生成せず点検のみ

* 1ページ = 1大学×1学部（例: 北海道大学文学部、大阪大学経済学部、広島大学工学部）。
* 既存ページ（大学単独・学部別・医学部・小論文など）とURLが重なるものは生成しない。
* 医学部（歯・薬・獣医を含む）は「対策が可能（英語・数学・国語・小論文・面接・共通テスト等）。
  ただし、二次試験の理科は除きます」を冒頭・要約・本文・FAQに明記する。
* 数値（配点・偏差値・倍率）は書かず、年度で変わるものは2027年度の募集要項で確認と明記する。
* 究進塾・東大伴走・SHIOK・ゴウカライズには言及しない。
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
    esc, strip_tags, display_width, island_ok,
)
from s81_uni_data import PREF, REGION_LABEL  # noqa: E402
from s82b_uni import FAC_MAP, build_plan  # noqa: E402
from s82b_fields import FIELD  # noqa: E402

HUB_PATH = "specialty/zenkoku-gakubu"
HUB_URL = f"{SITE}/{HUB_PATH}/"
HUB_LABEL = "全国大学の学部別対策一覧"

CTA_TEXT = (
    "45分の無料相談（オンライン）で、志望学部の方式と配点、いまの成績、次の7日を整理します。"
    "相談だけでも歓迎で、無理な勧誘はしません。公式LINEには原則24時間以内に返信します。"
)

IGAKU_NOTE = (
    "黒田塾では各大学の医学部対策が可能です（英語・数学・国語・小論文・面接・共通テスト等）。"
    "ただし、二次試験の理科は除きます。"
)

# 学部系統ごとの「短い言い方」（Answer Island 用）
SHORT = {
    "bungaku": "英語・国語・地歴", "hougaku": "英語・国語・選択科目", "keizai": "英語と数学・社会",
    "shogaku": "英語と選択科目", "shakai": "英語・国語・地歴", "kyoiku": "小論文・面接と教科",
    "kokusai": "英語と外部検定", "kyoyo": "英語と選択科目", "rigaku": "英語・数学・理科",
    "kougaku": "英語・数学・理科", "nougaku": "英語・数学・理科", "joho": "数学・理科・英語",
    "igaku": "英語・数学・面接", "shika": "英語・数学・面接", "yakugaku": "英語・数学・化学",
    "kango": "英語・国語・理科", "jui": "英語・数学・理科", "suisangaku": "英語・数学・理科",
    "geijutsu": "英語・国語・実技", "sports": "英語・国語・実技", "fukushi": "英語・国語・小論文",
    "other": "英語と選択科目",
}

# 理科を「除く」と明記する系統
RIKA_NOTE_FIELDS = {"igaku", "shika", "yakugaku", "jui", "suisangaku"}


_SHRINK = [
    ("志望学部の入試方式・科目・配点を最初に確認するのが出発点になります。", "入試方式と配点を最初に確認するのが出発点です。"),
    ("志望学部の入試方式・科目・配点を", "入試方式・科目・配点を"),
    ("募集要項で科目・配点・日程を確認するのが正本です。", "募集要項で科目・配点を確認します。"),
    ("募集要項の年度と指導科目の範囲を確認してください。", "募集要項の年度を確認してください。"),
    ("の受験情報は毎年更新されます。", "の情報は毎年更新されます。"),
    ("を第一志望にする場合も、共通テストの結果で出願先を判断できる併願計画を用意します。", "の併願は、共通テストの結果で出願先を判断できるように計画します。"),
    ("は、配点の大きい科目から時間を配分し、失点の癖を答案で確認します。", "は、配点の大きい科目から時間を配分し、失点を答案で確認します。"),
    ("の受験は、", "は、"),
]


def island_make(text: str) -> str:
    """40〜60字に収まるよう、文末の言い回しだけを調整する。"""
    n = len(strip_tags(text))
    if 40 <= n <= 60:
        return text
    if n > 60:
        cand = text
        for a, b in _SHRINK:
            cand = cand.replace(a, b)
            if 40 <= len(strip_tags(cand)) <= 60:
                return cand
        if 40 <= len(strip_tags(cand)) <= 60:
            return cand
        raise SystemExit(f"island が40〜60字になりません ({len(strip_tags(cand))}): {cand}")
    for suf in ("。", "ものです。", "確認してください。", "ことが大切です。", "のが基本です。"):
        cand = text.rstrip("。") + suf if suf != "。" else text
        if 40 <= len(strip_tags(cand)) <= 60:
            return cand
    raise SystemExit(f"island が40〜60字になりません ({n}): {text}")


def kind_para(uni: dict, full: str) -> str:
    name = uni["name"]
    if uni["kind"] == "国立":
        return (
            f"{name}は国立大学です。多くの学部で、大学入学共通テストの得点と、大学が実施する"
            "個別（二次）試験の得点を合計して判定します。前期日程と後期日程に分かれている場合は、"
            "日程ごとに募集人員と試験科目が違うため、両方を並べて確認します。"
        )
    if uni["kind"] == "公立":
        return (
            f"{name}は公立大学です。大学入学共通テストを課す方式と、大学独自の個別試験を"
            "組み合わせる方式があり、前期・中期・後期の日程ごとに募集人員と科目が公表されています。"
            "同じ公立大学でも学部ごとに配点が違うため、志望学部の欄を先に読みます。"
        )
    return (
        f"{name}は私立大学です。一般選抜は学部・方式ごとに科目と配点が異なり、同じ学部でも"
        "複数の方式を設けていることがあります。加えて、共通テスト利用方式や推薦・総合型を"
        "設ける学部もあるため、まず第一志望の方式を確定させます。"
    )


def ym_para(uni: dict, full: str) -> str:
    """志望系統の説明。"""
    return ""


def build_spec(uni: dict, fac_name: str, fac_slug: str, field_key: str,
               siblings: list[tuple[str, str]], all_fac_count: int) -> dict:
    f = FIELD[field_key]
    uname = uni["name"]
    full = f"{uname}{fac_name}"
    path = f"specialty/{uni['slug']}-{fac_slug}"
    pref_slug = uni["pref"]
    pref_name, region_slug, region_label = PREF[pref_slug]
    is_med = field_key in RIKA_NOTE_FIELDS

    head = f"{full}対策"
    title = None
    for suf in ("｜東大卒塾長が直接指導｜黒田塾", "｜東大卒塾長が指導｜黒田塾", "｜東大卒塾長｜黒田塾", "｜黒田塾"):
        cand = head + suf
        if display_width(cand) <= 66 and len(cand) <= 42:
            title = cand
            break
    if title is None:
        raise SystemExit(f"title が長い: {head} ({display_width(head)})")

    if is_med:
        desc = (
            f"{full}の受験対策。黒田塾では{full}の対策が可能です（英語・数学・国語・小論文・面接・共通テスト等）。"
            "ただし、二次試験の理科は除きます。45分の無料相談あり。"
        )
    else:
        desc = (
            f"{full}の受験対策。{f['phrase']}。2027年度の募集要項で配点と科目を確認し、"
            "東大教育学部卒の塾長が計画と答案添削を一人で担当します。45分の無料相談あり。"
        )
    if not 60 <= len(desc) <= 120:
        desc = desc[:119] + "。"
        if len(desc) < 60:
            raise SystemExit(f"desc が短い: {desc}")

    h1 = f"{full}の対策は、{f['phrase']}。"
    if len(h1) > 70:
        h1 = f"{full}の対策。{f['phrase']}。"
    if len(h1) > 70:
        raise SystemExit(f"h1 が長い: {h1}")

    intro = (
        f"{uni['trait']}このページでは、{full}を目指す人が最初に確認する科目・配点・出題傾向と、"
        "東大教育学部卒の黒田清友が一人で担当する黒田塾のオンライン個別指導の進め方をまとめます。"
        f"{f['what']}"
    )
    if is_med:
        intro += f"【対応範囲】{IGAKU_NOTE}"

    summary = [
        f"{full}は{pref_name}の{uni['kind']}大学。{fac_name}の方式・科目・配点は2027年度の募集要項で最初に確認する",
        f"{f['label']}の入試は{SHORT[field_key]}が軸。共通テストと二次（個別）の配点比率から科目ごとの目標点を置く",
        f"黒田塾は東大教育学部卒の塾長一人が、計画・授業・答案添削まで全回を直接担当する",
    ]
    if is_med:
        summary.append(f"{IGAKU_NOTE}理科は学校・予備校と分担し、演習時間を週の計画に先に置く")
    else:
        summary.append("対応は英語・数学・国語・社会・小論文・面接と学習計画。大学二次試験レベルの理科は分担する")

    # ---- sections ----
    sections = []
    # 1
    s1_paras = []
    if is_med:
        s1_paras.append(
            f"【対応範囲】{full}について、{IGAKU_NOTE}英語・数学・国語・小論文・面接・共通テストは"
            "黒田塾が担当し、理科は学校・予備校で進めていただきます。"
        )
    s1_paras += [
        uni["trait"],
        f["what"],
        f"{full}の対策でよくある失敗は、過去問を解き始める前に「自分が受ける方式はどれか」"
        "「共通テストと二次のどちらが重いか」を決めていないことです。同じ大学でも学部や方式で"
        "科目・配点が違うため、まず2027年度の募集要項（大学公式サイトで公開）を開き、"
        "志望する方式を確定します。",
    ]
    sections.append({
        "h2": f"{full}を目指すときに、先に分ける3つ",
        "island": island_make(f"{full}の受験は、志望学部の入試方式・科目・配点を最初に確認するのが出発点になります。"),
        "paras": s1_paras,
        "h3": [
            ("志望方式を最初に確定する",
             f"{uname}の{fac_name}では、方式や日程によって科目・配点が変わります。募集要項の2027年度版で、"
             "自分が受ける方式を先に決めます。"),
            ("共通テストと二次（個別）の配点比率を確認する",
             "配点比率が分かると、勉強時間の配分を決められます。共通テストと二次（個別）の配点を書き出し、"
             "模試の得点を換算して足りない分を計算します。"),
            ("出願校の併願パターンを先に決める",
             f"{full}を第一志望にしつつ、同じ{region_label}の大学や共通テスト利用で受けられる私立大学を"
             "併願先に置くと、自己採点の結果で出願先を判断できます。"),
        ],
        "after": [
            "3つが決まってから、過去問と参考書の順番を決めます。決める前に演習量だけを増やすと、"
            "配点の小さい科目に時間を使いすぎることになります。",
        ],
    })
    # 2
    subjects_para = f"{full}の科目の型を見ると、{f['subjects']}"
    sections.append({
        "h2": f"{full}の入試は、共通テストと二次（個別）をどう組み合わせる？（2027年度）",
        "island": island_make(f"{full}の入試は、2027年度の募集要項で科目・配点・日程を確認するのが正本です。"),
        "paras": [
            kind_para(uni, full),
            subjects_para,
            f"{full}の志望学部の欄を募集要項で読み、共通テストで必要な得点と二次（個別）で必要な得点を分けて書き出します。"
            "科目・配点・日程は年度によって変わるため、2027年度の募集要項が公表されたら最新年度の内容で計画を更新してください。",
        ],
        "table": {
            "caption": f"{full}の対策で確認する順番（2027年度の募集要項）",
            "head": ["確認すること", "見る場所", "決めること"],
            "rows": [
                ["志望方式・日程", "大学公式サイトの募集要項", "受ける科目と配点"],
                ["共通テストと二次の比率", "募集要項の配点欄", "共通テストと二次の勉強配分"],
                ["選択科目・外部検定", "募集要項の科目欄・利用条件", "使う科目と資格の有無"],
                ["合格者の成績開示", "大学の入試情報ページ", "目標得点の置き方"],
            ],
        },
    })
    # 3
    sections.append({
        "h2": f"{full}の出題傾向と、対策で押さえる科目",
        "island": island_make(f"{full}の対策は、{SHORT[field_key]}を配点から逆算して進めるのが基本です。"),
        "paras": [
            f["trend"],
            f"黒田塾では、{full}の過去問を解いた答案を持ち寄っていただき、設問の要求と自分の答案のずれを"
            "1問ずつ確認します。同じ失点が続く単元は、次の週の演習で優先して潰します。",
        ],
        "table": {
            "caption": f"{full}の科目別の出題傾向と対策",
            "head": ["科目", "出題の傾向", "対策の進め方"],
            "rows": [list(r) for r in f["table"]],
        },
        "bullets": list(f["points"]),
    })
    # 4
    s4_rows = [
        ["英語", "担当する", "長文・英作文・和訳を答案添削し、形式に合わせて仕上げる"],
        ["国語（現代文・古文・漢文）", "担当する", "根拠の拾い方と記述の型を添削で直す"],
        ["数学", "担当する", "出題形式に合わせて、解く順番と計算の精度を固める"],
        ["地歴・公民（社会）", "担当する", "配点に合わせて暗記と演習の回転数を決める"],
        ["理科（物理・化学・生物・地学）", "大学二次試験レベルの理科は指導対象外（分担）", "学校・予備校の演習時間を週の計画に先に置く"],
        ["小論文・面接", "担当する", "志望理由の言語化から答案・想定質問の練習まで"],
        ["学習計画・面談", "担当する", "週単位の計画と面談で、遅れを早めに見つける"],
    ]
    sections.append({
        "h2": f"{full}の配点から逆算する、科目別の優先順位",
        "island": island_make(f"{full}は、配点の大きい科目から時間を配分し、失点の癖を答案で確認します。"),
        "paras": [
            f"模試の得点を{full}の配点比率に換算すると、どの科目の何点が合否に効くかが見えます。"
            "合計点だけを見ると「得意だから伸ばす」判断になりがちですが、配点換算では"
            "伸ばす余地の大きい科目が変わることがあります。",
            "黒田塾では、最初の相談で模試の科目別得点と答案を持ち寄っていただき、"
            "配点換算した差を科目ごとに書き出します。そのうえで、毎週の計画に"
            "「伸ばす科目」と「維持する科目」を分けて置きます。",
        ],
        "table": {
            "caption": f"黒田塾の{full}対策で担当する範囲",
            "head": ["科目・項目", "黒田塾の担当", "進め方"],
            "rows": s4_rows,
        },
        "bullets": [
            f"{full}の配点で換算した目標点を、科目ごとに紙に書く",
            "伸ばす科目は毎日、維持する科目は週に決まった回数で回す",
            "答案は解いた当日か翌日に直し、同じ失点が続く単元を特定する",
            "月1回、模試の結果で計画を組み直す",
        ],
    })
    # 5
    sections.append({
        "h2": f"黒田塾の{full}対策は、塾長一人が最初から最後まで直接指導する",
        "island": island_make("黒田塾は、東大教育学部卒の黒田清友が面談・授業・答案添削まで全回を一人で担当します。"),
        "paras": [
            "黒田塾は、東京大学文科二類に現役合格し、2026年3月に東京大学教育学部を卒業した"
            "黒田清友が一人で運営するオンライン個別指導塾です。指導実績は累計50人以上、"
            "合格実績は東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・医学部・南山中学などがあります。"
            "（合格を保証するものではありません。）",
            "指導は、45分の無料相談 → 体験授業（60分3,000円）→ 継続受講の流れです。"
            "面談のみ（月額24,000円・税込）、授業のみ（週1回・月額30,000円・税込）、"
            "面談＋授業（週1〜3回・月額54,990〜104,990円・税込）の5プランがあり、入塾金はいただいていません。",
            f"学習計画・面談・答案添削を同じ担当者が見るため、「英語は伸びたが社会が遅れた」"
            f"「計画通りに進まない」といったずれを、週単位で見つけて直せます。"
            f"教科ごとに別の先生に分かれないことが、{full}対策の一貫性になります。",
        ],
        "bullets": [
            "東京大学文科二類に現役合格、2026年3月に東京大学教育学部を卒業",
            "指導実績は累計50人以上。合格実績は東大・早慶・MARCH・南山中・医学部など",
            "教育メディア「みんなの学校新聞」で学習コラムを連載",
            "教室を持たない完全オンラインで、全国47都道府県から受講できる",
            "無理な勧誘はしません。相談だけでも歓迎、公式LINEには原則24時間以内に返信",
        ],
    })
    # 6
    sib_links = [(f"/specialty/{uni['slug']}-{sl}/", f"{uname}{fn}対策") for fn, sl in siblings]
    uni_page_path = f"/specialty/{uni['uni_page']}/"
    links6 = []
    if (PUBLIC / uni["uni_page"] / "index.html").is_file():
        links6.append((uni_page_path, f"{uname}対策（学部横断）"))
    links6 += sib_links[:12]
    links6 += [
        (f"/specialty/{pref_slug}/", f"{pref_name}の大学受験対策"),
        (f"/specialty/{region_slug}/", f"{region_label}の大学受験対策"),
        (f"/{HUB_PATH}/", HUB_LABEL),
    ]
    sections.append({
        "h2": f"{full}の併願校と出願スケジュールの組み方",
        "island": island_make(f"{full}を第一志望にする場合も、共通テストの結果で出願先を判断できる併願計画を用意します。"),
        "paras": [
            f"{full}を第一志望にする場合、同じ{region_label}の大学や、{pref_name}内の大学を"
            "併願先にすると、試験日程と出題形式の準備を共通化しやすくなります。"
            "共通テスト利用方式で受けられる私立大学を1校以上入れておくと、自己採点の結果で出願先を選べます。",
            "黒田塾では、志望校を1校に絞らず、共通テストの自己採点後にどの出願を選ぶかまでを"
            "最初の計画で決めます。倍率やボーダーは大学の公表資料で毎年変わるため、"
            "特定の数値を前提にせず、募集要項と今年度の結果で判断します。",
        ],
        "links": links6,
    })
    # 7
    s7_bullets = [
        "配点・科目・日程は年度ごとに変わります。必ず大学の公式サイトで最新年度の募集要項を確認してください。",
        "黒田塾の対応科目は英語・数学・国語・社会・小論文・面接です。大学二次試験レベルの理科は"
        "指導対象外のため、理系は学校・予備校との分担を前提にご相談ください。",
        f"料金は{PRICING_LINE}です。入塾金はなく、{TRIAL_LINE}",
        "合格を保証するものではありません。学習計画の作成と答案の添削を通じて、合格までの道筋を一緒に作ります。",
    ]
    if is_med:
        s7_bullets.insert(0, f"【対応範囲】{IGAKU_NOTE}")
    sections.append({
        "h2": f"{full}の対策で、確認しておきたいこと",
        "island": island_make(f"{full}の受験情報は毎年更新されます。募集要項の年度と指導科目の範囲を確認してください。"),
        "bullets": s7_bullets,
    })

    # ---- FAQ ----
    faq = [
        (f"{full}に強い塾はどこですか？",
         f"黒田塾は、東京大学教育学部を卒業した黒田清友が全回を一人で担当するオンライン個別指導塾です。"
         f"{full}の対策では、志望方式の配点と形式を確認し、学習計画と答案添削をセットで進めます。"
         "45分の無料相談はオンラインで受け付けています。"),
        (f"{full}の対策はいつから始めればいいですか？",
         "高3の春からでも間に合いますが、共通テストと二次（個別）の配点を確認し、英語・数学・国語の基礎を"
         "固める時期を早めに置くほど計画に余裕が生まれます。高2のうちに志望方式を確認しておくと、"
         "科目選択の判断がぶれません。"),
        (f"{full}の入試科目・配点はどう確認しますか？",
         f"{uname}の公式サイトで公開される2027年度の募集要項の「{fac_name}」の欄を確認してください。"
         "科目・配点・日程は年度で変わるため、出願前に最新年度の内容で計画を更新します。"),
        (f"オンラインでも{full}の対策はできますか？",
         "できます。黒田塾は教室を持たない完全オンラインの個別指導で、全国47都道府県から受講できます。"
         "授業はビデオ通話で行い、答案は撮影して共有し、添削は文章で返します。"
         "通話が苦手な場合はテキストでの相談も可能です。"),
        (f["faq_q"], f["faq_a"]),
    ]
    if is_med:
        faq.append((
            f"{full}の理科は指導してもらえますか？",
            f"黒田塾では各大学の医学部対策が可能です（英語・数学・国語・小論文・面接・共通テスト等）。"
            "ただし、二次試験の理科は除きます。理科は学校・予備校で進めていただき、"
            "その演習時間を週の計画に組み込み、進み具合を面談で確認します。",
        ))
    else:
        faq.append((
            "理科や数学の指導は受けられますか？",
            "英語・数学・国語・社会・小論文・面接と学習計画を担当します。大学二次試験レベルの理科は"
            "指導対象外のため、理科は学校・予備校と分担し、その演習時間を週の計画に組み込みます。",
        ))
    faq.append((
        "料金はいくらですか？",
        f"継続受講は{PRICING_LINE}の5プランで、入塾金はありません。{TRIAL_LINE}"
        "まずは45分の無料相談で、いまの成績と志望校に合わせた進め方を確認できます。",
    ))

    # ---- related ----
    related = []
    if (PUBLIC / uni["uni_page"] / "index.html").is_file():
        related.append((uni_page_path, f"{uname}対策（学部横断）"))
    related += sib_links[:3]
    related += [
        (f"/{HUB_PATH}/", HUB_LABEL),
        (f"/specialty/{pref_slug}/", f"{pref_name}の大学受験対策"),
        ("/specialty/", "大学受験の専門対策"),
        ("/pricing/", "料金・プラン"),
    ]
    seen = set(); rel = []
    for href, label in related:
        if href not in seen:
            seen.add(href); rel.append((href, label))
    rel = rel[:8]

    crumbs = [("黒田塾", "/"), ("大学受験の専門対策", "/specialty/")]
    if (PUBLIC / uni["uni_page"] / "index.html").is_file():
        crumbs.append((f"{uname}の専門対策", uni_page_path))
    crumbs.append((f"{full}対策", f"/{path}/"))

    sources = []
    if uni.get("official"):
        sources.append((f"{uname} 公式サイト（募集要項・入試情報）", uni["official"]))

    return {
        "path": path, "title": title, "description": desc, "h1": h1, "intro": intro,
        "summary": summary, "sections": sections, "faq": faq,
        "cta_h2": f"{full}の対策を、現在地から組み直す。", "cta_text": CTA_TEXT,
        "related": rel, "crumbs": crumbs,
        "og_image": "/og/university-exam.png",
        "keywords": f"{full} 塾, {full} 対策, {full} オンライン塾, {full} 個別指導, {full} 配点",
        "sources": sources,
    }


def hub_spec(new_pages: list[dict], plan: dict) -> dict:
    """全国大学×学部別の一覧ハブ（/specialty/zenkoku-gakubu/）。"""
    path = HUB_PATH
    title = "全国大学の学部別対策一覧｜大学×学部から探す｜黒田塾"
    desc = (
        "全国の大学を大学×学部の単位で探せる対策ページ一覧です。旧帝大・早慶・GMARCH・"
        "関関同立から地方国公立、医学部まで、志望学部の入試科目と配点の確認手順を東大卒塾長がまとめました。"
    )
    h1 = "全国大学の学部別対策一覧。大学×学部から、志望学部の入試科目と配点を探す。"
    intro = (
        "全国の国公私立大学の対策ページを、大学×学部の単位で一覧にしました。"
        "同じ大学でも学部によって入試方式・科目・配点が違うため、まず志望学部のページを開き、"
        "2027年度の募集要項で確認する手順を確かめてください。"
        "医学部は、黒田塾で対策が可能です（英語・数学・国語・小論文・面接・共通テスト等）。"
        "ただし、二次試験の理科は除きます。"
    )
    summary = [
        "全国の大学を大学×学部の単位で探せる一覧（旧帝大・早慶・GMARCH・関関同立・地方国公立・医学部）",
        "各ページで入試方式・科目・配点・出題傾向・黒田塾の対策ポイントを確認できる",
        "医学部は対策可能（英語・数学・国語・小論文・面接・共通テスト等）。ただし二次試験の理科は除く",
        "黒田塾は東大教育学部卒の塾長一人が、計画・授業・答案添削まで全回を直接担当する",
    ]
    # グループ分け
    groups: list[tuple[str, list[dict]]] = []
    order_groups = [
        ("旧帝大・早慶", ["todai", "kyodai", "hokudai", "tohoku", "nagoya", "osaka", "kyushu"]),
        ("GMARCH", ["meiji", "aoyama-gakuin", "rikkyo", "chuo", "hosei", "gakushuin"]),
        ("成成明学獨國武", ["seikei", "seijo", "meiji-gakuin", "dokkyo", "kokugakuin", "musashi"]),
        ("日東駒専", ["nihon", "toyo", "komazawa", "senshu"]),
        ("関関同立", ["kansai", "kwansei-gakuin", "doshisha", "ritsumeikan"]),
        ("主要私大（東海・九州など）", ["nanzan", "meijo", "fukuoka-daigaku", "seinan-gakuin"]),
    ]
    by_uni: dict[str, list[dict]] = {}
    for p in new_pages:
        by_uni.setdefault(p["uni"], []).append(p)
    for gname, uslugs in order_groups:
        items = [u for u in uslugs if u in by_uni]
        if items:
            groups.append((gname, items))
    local_by_region: dict[str, list[str]] = {}
    for uslug, pages in by_uni.items():
        if uslug in {s for _, sl in order_groups for s in sl}:
            continue
        pref_slug = plan[uslug]["pref"]
        region = PREF[pref_slug][1]
        local_by_region.setdefault(region, []).append(uslug)
    region_order = ["hokkaido", "tohoku-chiho", "kanto-chiho", "chubu-chiho",
                    "kinki-chiho", "chugoku-chiho", "shikoku-chiho", "kyushu-okinawa"]
    # 書き出す: section ごとに <ul> を直接置く。s81_common の section は links で <p> を吐く。
    sections = []
    for gname, uslugs in groups:
        links = []
        for uslug in uslugs:
            uname = plan[uslug]["name"]
            for p in sorted(by_uni[uslug], key=lambda x: x["fac"]):
                links.append((f"/specialty/{uslug}-{p['slug']}/", f"{uname}{p['fac']}"))
            if (PUBLIC / plan[uslug]["uni_page"] / "index.html").is_file():
                links.append((f"/specialty/{plan[uslug]['uni_page']}/", f"{uname}（大学の対策ページ）"))
        sections.append({
            "h2": f"{gname}の大学×学部別対策",
            "island": island_make(f"{gname}に含まれる大学の学部別対策ページを、大学×学部の単位で一覧にまとめています。"),
            "paras": [f"{gname}に含まれる大学の学部別ページです。志望校・志望学部の名前を選んでください。"],
            "links": links[:0],  # 使わない（custom で出す）
            "_custom": gname,
        })
        sections[-1]["_links_all"] = links
    # 早慶の学部別ページは第81弾までに公開済み。旧帝大・早慶の節に加える。
    waseda_keio = [
        ("waseda-seikei", "早稲田大学政治経済学部"), ("waseda-hogaku", "早稲田大学法学部"),
        ("waseda-shogaku", "早稲田大学商学部"), ("waseda-kokusai-kyoyo", "早稲田大学国際教養学部"),
        ("waseda-bungaku", "早稲田大学文学部"), ("waseda-bunka-koso", "早稲田大学文化構想学部"),
        ("waseda-shakai-kagaku", "早稲田大学社会科学部"), ("waseda-kyoiku", "早稲田大学教育学部"),
        ("waseda-ningen-kagaku", "早稲田大学人間科学部"), ("waseda-sports", "早稲田大学スポーツ科学部"),
        ("waseda-rikou", "早稲田大学理工3学部"),
        ("keio-keizai", "慶應義塾大学経済学部"), ("keio-hogaku", "慶應義塾大学法学部"),
        ("keio-shogaku", "慶應義塾大学商学部"), ("keio-bungaku", "慶應義塾大学文学部"),
        ("keio-sfc", "慶應義塾大学SFC"), ("keio-rikou", "慶應義塾大学理工学部"),
        ("keio-kango", "慶應義塾大学看護医療学部"), ("keio-yakugaku", "慶應義塾大学薬学部"),
        ("keio-igaku", "慶應義塾大学医学部"),
    ]
    extra = [(f"/specialty/{sl}/", lb) for sl, lb in waseda_keio
             if (PUBLIC / "specialty" / sl / "index.html").is_file()]
    if extra:
        for sec in sections:
            if sec["h2"].startswith("旧帝大・早慶"):
                sec["_links_all"] = sec["_links_all"] + extra
                sec["paras"] = sec["paras"] + ["早稲田大学・慶應義塾大学の学部別ページも同じ節から確認できます。"]
                break
    for region in region_order:
        uslugs = local_by_region.get(region, [])
        if not uslugs:
            continue
        links = []
        for uslug in sorted(uslugs, key=lambda s: plan[s]["name"]):
            uname = plan[uslug]["name"]
            for p in sorted(by_uni[uslug], key=lambda x: x["fac"]):
                links.append((f"/specialty/{uslug}-{p['slug']}/", f"{uname}{p['fac']}"))
            if (PUBLIC / plan[uslug]["uni_page"] / "index.html").is_file():
                links.append((f"/specialty/{plan[uslug]['uni_page']}/", f"{uname}（大学の対策ページ）"))
        sections.append({
            "h2": f"{REGION_LABEL[region]}の地方国公立大学・学部別対策",
            "island": island_make(f"{REGION_LABEL[region]}の地方国公立大学を中心に、大学×学部ごとの入試対策ページを一覧にまとめています。"),
            "paras": [f"{REGION_LABEL[region]}の国公立大学を中心にした学部別ページです。"],
            "_links_all": links,
        })
    # 先行公開の学部別ページ（Muse r350〜）と、併願・共通テストの学習ガイド
    legacy = [
        ("青山学院大学経済学部", "aoyama-keizai"), ("青山学院大学国際政治経済学部", "aoyama-kokusai-seikei"),
        ("明治大学法学部", "meiji-hogaku"), ("明治大学経営学部", "meiji-keiei"), ("明治大学政治経済学部", "meiji-seikei"),
        ("立教大学文学部", "rikkyo-bungaku"), ("立教大学経営学部", "rikkyo-keiei"),
        ("中央大学法学部", "chuo-hogaku"), ("中央大学経済学部", "chuo-keizai"),
        ("法政大学法学部", "hosei-hogaku"), ("法政大学経済学部", "hosei-keizai"),
        ("同志社大学経済学部", "doshisha-keizai"), ("同志社大学商学部", "doshisha-shogaku"),
        ("立命館大学経営学部", "ritsumeikan-keiei"),
        ("上智大学外国語学部", "sophia-gaikokugo"), ("上智大学総合人間科学部", "sophia-sogo-ningen"),
    ]
    legacy = [(lb, sl) for lb, sl in legacy if (PUBLIC / "specialty" / sl / "index.html").is_file()]
    if legacy:
        sections.append({
            "h2": "先行公開の学部別対策ページ",
            "island": island_make("第82弾より前に公開した主要私大の学部別対策ページも、同じ手順で確認できます。"),
            "paras": ["主要私立大学の学部別対策ページです。志望学部のページを開いてください。"],
            "_links_all": [(f"/specialty/{sl}/", lb) for lb, sl in legacy],
        })
    guides = [
        ("igakubu-heigan", "医学部受験の併願"), ("joshi-dai-heigan", "女子大学の併願"),
        ("kokuritsu-shiritsu-heigan", "国公立と私立の併願"), ("kyotsu-tokuten-ichiran", "共通テスト得点率の目安一覧"),
        ("march-heigan", "MARCH同士の併願"), ("sokei-march-heigan", "早慶とMARCHの併願"),
        ("sophia-march-heigan", "上智大学とMARCHの併願"), ("teidai-chiho-heigan", "旧帝大と地方国公立の併願"),
    ]
    guides = [(g, lb) for g, lb in guides if (PUBLIC / "study-guides" / g / "index.html").is_file()]
    if guides:
        sections.append({
            "h2": "併願と共通テストの学習ガイド",
            "island": island_make("併願校の組み方と共通テスト得点率の目安をまとめた学習ガイドです。"),
            "paras": ["志望校の組み合わせを決める前に、併願と共通テスト得点率の読み方を確認しておくと計画が立てやすくなります。"],
            "_links_all": [(f"/study-guides/{g}/", lb) for g, lb in guides],
        })
    # 最後に「探し方」節
    sections.append({
        "h2": "大学×学部のページを、どう使う？",
        "island": island_make("志望学部のページを開き、入試方式と配点を募集要項で確認してから計画を立てます。"),
        "paras": [
            "各ページには、その大学・学部の入試方式、科目の型、出題傾向、配点から逆算する科目別の優先順位、"
            "黒田塾の担当範囲、併願の組み方をまとめています。まず志望学部のページを開き、"
            "2027年度の募集要項で科目・配点・日程を確認してください。",
            "医学部を目指す場合は、黒田塾で対策が可能です（英語・数学・国語・小論文・面接・共通テスト等）。"
            "ただし、二次試験の理科は除きます。理科は学校・予備校で進めていただき、"
            "その演習時間を週の計画に組み込む形でご相談ください。",
        ],
        "bullets": [
            "大学名→学部名の順に選び、志望学部のページを開く",
            "募集要項で2027年度の科目・配点・日程を確認する",
            "共通テストと二次（個別）の配点比率を書き出し、科目ごとの目標点を置く",
            "45分の無料相談で、現在地から次の7日の計画を整理する",
        ],
    })
    faq = [
        ("全国の大学×学部別の対策ページはどこから探せますか？",
         "このページで大学群・地域ごとに学部別の対策ページを一覧にしています。志望大学・志望学部の名前を選んでください。"
         "各ページから大学の対策ページや都道府県ページにも移動できます。"),
        ("医学部の対策は黒田塾でできますか？",
         "黒田塾では各大学の医学部対策が可能です（英語・数学・国語・小論文・面接・共通テスト等）。"
         "ただし、二次試験の理科は除きます。理科は学校・予備校で進めていただき、演習時間を週の計画に組み込みます。"),
        ("学部別のページでは何が分かりますか？",
         "その大学・学部の入試方式、科目の型、出題傾向、配点から逆算する科目別の優先順位、"
         "黒田塾の担当範囲、併願校の組み方を確認できます。数値は2027年度の募集要項で確認してください。"),
        ("料金はいくらですか？",
         f"継続受講は{PRICING_LINE}の5プランで、入塾金はありません。{TRIAL_LINE}"
         "まずは45分の無料相談で、志望校に合わせた進め方を確認できます。"),
    ]
    related = [
        ("/specialty/", "大学受験の専門対策"),
        ("/specialty/kyutei-juku/", "旧帝大の塾"),
        ("/specialty/march/", "MARCH塾はどこがいい？"),
        ("/specialty/kankandoritsu-juku/", "関関同立の塾"),
        ("/specialty/chihou-kokkouritsu-juku/", "地方国公立に強い塾"),
        ("/specialty/igakubu-juku/", "医学部に強い塾"),
        ("/pricing/", "料金・プラン"),
    ]
    return {
        "path": path, "title": title, "description": desc, "h1": h1, "intro": intro,
        "summary": summary, "sections": sections, "faq": faq,
        "cta_h2": "全国の大学×学部から、志望学部の対策を現在地から組み直す。", "cta_text": CTA_TEXT,
        "related": related,
        "crumbs": [("黒田塾", "/"), ("大学受験の専門対策", "/specialty/"), ("全国大学の学部別対策一覧", f"/{path}/")],
        "og_image": "/og/university-exam.png",
        "keywords": "大学別 塾, 学部別 対策, 全国 大学 学部 対策, 大学受験 オンライン塾, 医学部 対策",
        "sources": [("文部科学省 学校基本調査（大学・学部の基本情報）", "https://www.mext.go.jp/")],
    }


# --------------------------------------------------------------------------- #
# ハブ用: s81_common の section_html を拡張する（links を <ul> で多数並べる）
# --------------------------------------------------------------------------- #
import s81_common as C  # noqa: E402

_ORIG_SECTION_HTML = C.section_html


def hub_section_html(i: int, sec: dict) -> str:
    if not sec.get("_links_all"):
        return _ORIG_SECTION_HTML(i, sec)
    chunk = [f'<section id="sec-{i}"><h2>{esc(sec["h2"])}</h2>']
    if sec.get("island"):
        chunk.append(f'<p class="s58-island">{esc(sec["island"])}</p>')
    for p in sec.get("paras", []):
        if p:
            chunk.append(f"<p>{esc(p)}</p>")
    items = "".join(f'<li><a href="{esc(h)}">{esc(t)}</a></li>' for h, t in sec["_links_all"])
    chunk.append(f"<ul>{items}</ul>")
    chunk.append("</section>")
    return "\n".join(chunk)


def write_hub(spec: dict) -> None:
    orig = C.section_html
    try:
        C.section_html = hub_section_html
        problems: list[str] = []
        C.write_spec(spec, problems)
        if problems:
            raise SystemExit("HUB problems: " + "\n".join(problems))
    finally:
        C.section_html = orig


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    plan = build_plan()
    try:
        out = subprocess.check_output(
            ["git", "ls-tree", "-r", "--name-only", "HEAD", "--", "public/specialty"],
            cwd=ROOT, text=True)
        existing_dirs = {ln.split("/")[2] for ln in out.splitlines() if ln.count("/") >= 3}
    except Exception:
        existing_dirs = set()
    existing_dirs.discard("zenkoku-gakubu")

    specs: list[dict] = []
    new_pages: list[dict] = []
    skipped: list[str] = []
    per_uni_siblings: dict[str, list[tuple[str, str]]] = {}
    # まず各大学の学部リスト（生成対象）を作る
    uni_targets: dict[str, list[tuple[str, str, str]]] = {}
    for uslug, u in plan.items():
        facs = u.get("picked", u["faculties"])
        targets = []
        for fac in facs:
            if fac not in FAC_MAP:
                skipped.append(f"NOMAP {uslug} {fac}")
                continue
            fs, fk = FAC_MAP[fac]
            slug_full = f"{uslug}-{fs}"
            if slug_full in existing_dirs:
                continue
            # 既存の別slug（aoyama-keizai 等）と重複する学部は除外
            if uslug == "aoyama-gakuin" and fac in ("経済学部", "国際政治経済学部"):
                continue
            if uslug == "nagoya-shiritsu-daigaku" and fac == "医学部":
                continue  # 既存 /specialty/nagoya-shiritsu-igaku/ が担当
            targets.append((fac, fs, fk))
        uni_targets[uslug] = targets
        per_uni_siblings[uslug] = [(fac, fs) for fac, fs, _ in targets]

    for uslug, u in plan.items():
        targets = uni_targets[uslug]
        for fac, fs, fk in targets:
            sibs = [(f, s) for f, s in per_uni_siblings[uslug] if s != fs]
            spec = build_spec(u, fac, fs, fk, sibs, len(targets))
            specs.append(spec)
            new_pages.append({"uni": uslug, "fac": fac, "slug": fs, "field": fk})

    # 点検
    problems: list[str] = []
    seen_t, seen_d, seen_p = {}, {}, set()
    for spec in specs:
        if spec["path"] in seen_p:
            problems.append(f"path重複: {spec['path']}")
        seen_p.add(spec["path"])
        if args.check:
            _validate_spec(spec, problems)
        if spec["title"] in seen_t:
            problems.append(f"title重複: {spec['title']}")
        seen_t[spec["title"]] = spec["path"]
        if spec["description"] in seen_d:
            problems.append(f"desc重複: {spec['description']}")
        seen_d[spec["description"]] = spec["path"]

    # ハブの点検
    hspec = hub_spec(new_pages, plan)
    if hspec["title"] in seen_t:
        problems.append("ハブのtitleが重複")
    if hspec["description"] in seen_d:
        problems.append("ハブのdescが重複")
    if args.check:
        # ハブは生成時点で残っている新規ページの分だけ節が作られる（全ページ公開済みなら節は3つ）。
        # 節数は新規ページの有無で変わるため、最低1節とし、代わりに公開済みハブ本体の H2 数を別途点検する。
        _validate_spec(hspec, problems, min_sections=1)
        hub_file = PUBLIC / HUB_PATH / "index.html"
        if not hub_file.is_file():
            problems.append(f"{HUB_PATH}: ハブのページがない")
        else:
            hub_h2 = len(re.findall(r"<h2[\s>]", hub_file.read_text(encoding="utf-8")))
            if hub_h2 < 5:
                problems.append(f"{HUB_PATH}: ハブのH2が{hub_h2}個")

    if problems:
        print("\n".join(problems[:60]))
        print(f"問題 {len(problems)}件")
        return 1

    if args.check:
        print(f"点検OK: 新規 {len(specs)}ページ + ハブ1")
        return 0

    for spec in specs:
        C.write_spec(spec, problems)
    if problems:
        print("\n".join(problems[:40]))
        return 1
    write_hub(hspec)
    print(f"生成: {len(specs)}ページ + ハブ ({hspec['path']})")
    if skipped:
        print("NOMAP:", skipped)
    return 0


def _validate_spec(spec: dict, problems: list[str], min_sections: int = 5) -> None:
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
    if len(spec["sections"]) < min_sections:
        problems.append(f"{spec['path']}: H2が{len(spec['sections'])}個")
    for sec in spec["sections"]:
        if sec.get("island") and not island_ok(sec["island"]):
            problems.append(f"{spec['path']}: island {len(strip_tags(sec['island']))}字「{sec['island'][:16]}」")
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
