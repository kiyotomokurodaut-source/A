#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第97弾: /specialty/ の大学・学部別67ページに流用された東洋大学テンプレ文と
経済学部テンプレ（全ページが数学選択の有無を見極め…になっていた）を修正する。

    python3 tools/s97_uni_desc_fix.py            # 適用（冪等）
    python3 tools/s97_uni_desc_fix.py --check    # 未適用なら exit 1

対象: /specialty/ で東洋大学の説明文（「埼玉県川越市などにキャンパスを持つ」）が
流用されていた79ページのうち、東洋大学の12ページを除く67ページ。
  * 大学別ページ13（asia-daigaku, atomi, jissen-joshi, kitami-kogyo, kokushikan,
    kyoritsu-joshi, kyoto-kogei, kyoto-kyoiku, nagaoka-gijutsu, obihiro-chikusan,
    otsuma-joshi, showa-joshi, tokai-daigaku）
  * 学部別ページ53（下記 UNIS の faculties に列挙）
  * 早慶ハブ /specialty/sokei/（大学テンプレが上書きされていたため、早慶の学部別一覧として修復）

各大学の本部所在地・キャンパス・学部構成は公式サイトで確認した内容のみを「説明文（trait）」に使う。
生成は第82弾の s82b_generate.build_spec を正本とし、学部別ページは正しい学部系統（FIELD）で作り直す。
「特徴と、対策の置き方」節・同じレベル帯リンク・r361g-links は既存HTMLから引き継ぐ。
タイトル（s90_title_dedupe 等で個別に差別化済みのものを含む）も現行を維持する。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import s81_common as C  # noqa: E402
import s82b_generate as G  # noqa: E402
from s81_uni_data import PREF  # noqa: E402

PUBLIC = ROOT / "public"
TODAY = "2026-12-21"
TODAY_JP = "2026年12月21日"
TOYO_TRAP = "埼玉県川越市などにキャンパスを持つ"

# --------------------------------------------------------------------------- #
# 大学データ（所在地・キャンパス・学部構成は大学公式サイトで確認した範囲のみ）
#   faculties: (学部名, slug接尾辞, FIELD の系統キー)  = 既存ページがある学部だけ
# --------------------------------------------------------------------------- #
UNIS: dict[str, dict] = {
    "asia-daigaku": dict(
        name="亜細亜大学", pref="tokyo", kind="私立",
        official="https://www.asia-u.ac.jp/", uni_page="asia-daigaku",
        trait="亜細亜大学は東京都武蔵野市境の武蔵野キャンパスを本部とし、東京都西多摩郡日の出町に日の出キャンパスを持つ私立大学です。"
              "経営学部・経済学部・法学部・国際関係学部・社会学部・健康スポーツ科学部を展開します。",
        faculties=[("法学部", "hogaku", "hougaku"), ("経営学部", "keiei", "shogaku"),
                   ("経済学部", "keizai", "keizai"), ("国際関係学部", "kokusai-kankei", "kokusai")],
    ),
    "atomi": dict(
        name="跡見学園女子大学", pref="tokyo", kind="私立",
        official="https://www.atomi.ac.jp/", uni_page="atomi",
        trait="跡見学園女子大学は東京都文京区大塚の文京キャンパスと埼玉県新座市中野の新座キャンパスを持つ私立女子大学です。"
              "文学部・マネジメント学部・観光コミュニティ学部・心理学部の4学部を展開します。",
        faculties=[("文学部", "bungaku", "bungaku")],
    ),
    "chukyo": dict(
        name="中京大学", pref="aichi", kind="私立",
        official="https://www.chukyo-u.ac.jp/", uni_page="chukyo",
        trait="中京大学は愛知県名古屋市昭和区の名古屋キャンパスと愛知県豊田市の豊田キャンパスを持つ私立総合大学です。"
              "文学部・国際学部・心理学部・法学部・経済学部・経営学部・総合政策学部・現代社会学部・工学部・スポーツ科学部の10学部を展開します。",
        faculties=[("文学部", "bungaku", "bungaku"), ("法学部", "hogaku", "hougaku"),
                   ("経営学部", "keiei", "shogaku"), ("経済学部", "keizai", "keizai")],
    ),
    "daito-bunka": dict(
        name="大東文化大学", pref="tokyo", kind="私立",
        official="https://www.daito.ac.jp/", uni_page="daito-bunka",
        trait="大東文化大学は東京都板橋区高島平の東京板橋キャンパスと埼玉県東松山市岩殿の埼玉東松山キャンパスを持つ私立大学です。"
              "文学部・経済学部・外国語学部・法学部・国際関係学部・経営学部・スポーツ・健康科学部・社会学部の8学部を展開します。",
        faculties=[("文学部", "bungaku", "bungaku"), ("法学部", "hogaku", "hougaku"),
                   ("経済学部", "keizai", "keizai")],
    ),
    "jissen-joshi": dict(
        name="実践女子大学", pref="tokyo", kind="私立",
        official="https://www.jissen.ac.jp/", uni_page="jissen-joshi",
        trait="実践女子大学は東京都渋谷区東の渋谷キャンパスと東京都日野市大坂上の日野キャンパスを持つ私立女子大学です。"
              "文学部・人間社会学部・国際学部・食科学部・環境デザイン学部・生活科学部の6学部を展開します。",
        faculties=[("文学部", "bungaku", "bungaku")],
    ),
    "kindai": dict(
        name="近畿大学", pref="osaka-fu", kind="私立",
        official="https://www.kindai.ac.jp/", uni_page="kindai",
        trait="近畿大学は大阪府東大阪市小若江の東大阪キャンパスを中心に、奈良・大阪狭山・和歌山・広島・福岡などにキャンパスを持つ私立総合大学です。"
              "法学部・経済学部・経営学部・理工学部・建築学部・薬学部・文芸学部・総合社会学部・国際学部・情報学部・農学部・医学部など16学部を展開します。",
        faculties=[("文芸学部", "bungei", "bungaku"), ("法学部", "hogaku", "hougaku"),
                   ("経営学部", "keiei", "shogaku"), ("経済学部", "keizai", "keizai")],
    ),
    "kitami-kogyo": dict(
        name="北見工業大学", pref="hokkaido", kind="国立",
        official="https://www.kitami-it.ac.jp/", uni_page="kitami-kogyo",
        trait="北見工業大学は北海道北見市公園町にキャンパスを置く国立大学で、工学部の1学部で構成されます。"
              "機械・電気電子・情報・社会基盤・物質・環境などの工学分野を学びます。",
        faculties=[("工学部", "ko", "kougaku")],
    ),
    "kokushikan": dict(
        name="国士舘大学", pref="tokyo", kind="私立",
        official="https://www.kokushikan.ac.jp/", uni_page="kokushikan",
        trait="国士舘大学は東京都世田谷区世田谷の世田谷キャンパスを本部とし、東京都町田市と多摩市にもキャンパスを持つ私立大学です。"
              "法学部・政経学部・体育学部・理工学部・文学部・経営学部・21世紀アジア学部の7学部を展開します。",
        faculties=[("文学部", "bungaku", "bungaku"), ("法学部", "hogaku", "hougaku"),
                   ("経営学部", "keiei", "shogaku"), ("政経学部", "seikei", "keizai")],
    ),
    "konan": dict(
        name="甲南大学", pref="hyogo", kind="私立",
        official="https://www.konan-u.ac.jp/", uni_page="konan",
        trait="甲南大学は兵庫県神戸市東灘区岡本の岡本キャンパスを本部とし、兵庫県西宮市の西宮キャンパスと神戸市中央区のポートアイランドキャンパスを持つ私立大学です。"
              "文学部・法学部・経済学部・経営学部・理工学部・知能情報学部・マネジメント創造学部・フロンティアサイエンス学部とグローバル教養学環を展開します。",
        faculties=[("文学部", "bungaku", "bungaku"), ("法学部", "hogaku", "hougaku"),
                   ("経営学部", "keiei", "shogaku"), ("経済学部", "keizai", "keizai")],
    ),
    "kyoritsu-joshi": dict(
        name="共立女子大学", pref="tokyo", kind="私立",
        official="https://www.kyoritsu-wu.ac.jp/", uni_page="kyoritsu-joshi",
        trait="共立女子大学は東京都千代田区一ツ橋の神田一ツ橋キャンパスを本部とする私立女子大学です。"
              "家政学部・児童学部・文芸学部・国際学部・看護学部・ビジネス学部・建築・デザイン学部の7学部を展開します。",
        faculties=[("文芸学部", "bungei", "bungaku")],
    ),
    "kyoto-kogei": dict(
        name="京都工芸繊維大学", pref="kyoto", kind="国立",
        official="https://www.kit.ac.jp/", uni_page="kyoto-kogei",
        trait="京都工芸繊維大学は京都府京都市左京区松ヶ崎橋上町の松ヶ崎キャンパスに工芸科学部を置く国立大学です。"
              "工芸科学部の1学部で、応用生物・物質材料・設計工学・情報・建築など工芸科学の幅広い分野を学びます。",
        faculties=[("工芸科学部", "kogei-kagaku", "kougaku")],
    ),
    "kyoto-kyoiku": dict(
        name="京都教育大学", pref="kyoto", kind="国立",
        official="https://www.kyokyo-u.ac.jp/", uni_page="kyoto-kyoiku",
        trait="京都教育大学は京都府京都市伏見区深草藤森町の藤森キャンパスに教育学部を置く国立大学です。"
              "教育学部の1学部で、学校教育・幼児教育などを学び、教員養成を軸にしています。",
        faculties=[("教育学部", "kyoiku", "kyoiku")],
    ),
    "kyoto-sangyo": dict(
        name="京都産業大学", pref="kyoto", kind="私立",
        official="https://www.kyoto-su.ac.jp/", uni_page="kyoto-sangyo",
        trait="京都産業大学は京都府京都市北区上賀茂本山の神山キャンパスに全学部が集まる私立総合大学です。"
              "経済学部・経営学部・法学部・現代社会学部・国際関係学部・外国語学部・文化学部・理学部・情報理工学部・生命科学部などの学部を展開します。",
        faculties=[("法学部", "hogaku", "hougaku"), ("経営学部", "keiei", "shogaku"),
                   ("経済学部", "keizai", "keizai"), ("国際関係学部", "kokusai-kankei", "kokusai")],
    ),
    "nagaoka-gijutsu": dict(
        name="長岡技術科学大学", pref="niigata", kind="国立",
        official="https://www.nagaokaut.ac.jp/", uni_page="nagaoka-gijutsu",
        trait="長岡技術科学大学は新潟県長岡市上富岡町のキャンパスに工学部を置く国立大学です。"
              "工学部の1学部で、機械・電気電子情報・物質材料・環境社会基盤などの工学分野を学びます。",
        faculties=[("工学部", "ko", "kougaku")],
    ),
    "nihon-joshi": dict(
        name="日本女子大学", pref="tokyo", kind="私立",
        official="https://www.jwu.ac.jp/", uni_page="nihon-joshi",
        trait="日本女子大学は東京都文京区目白台の目白キャンパスを本部とする私立女子大学です。"
              "家政学部・文学部・人間社会学部・理学部・国際文化学部・建築デザイン学部・食科学部の7学部を展開します。",
        faculties=[("文学部", "bungaku", "bungaku"), ("人間社会学部", "ningen-shakai", "shakai")],
    ),
    "obihiro-chikusan": dict(
        name="帯広畜産大学", pref="hokkaido", kind="国立",
        official="https://www.obihiro.ac.jp/", uni_page="obihiro-chikusan",
        trait="帯広畜産大学は北海道帯広市稲田町のキャンパスに畜産学部を置く国立大学です。"
              "畜産学部の1学部で、動物・植物・環境・食料を横断して学びます。",
        faculties=[("畜産学部", "chikusan", "nougaku")],
    ),
    "otsuma-joshi": dict(
        name="大妻女子大学", pref="tokyo", kind="私立",
        official="https://www.otsuma.ac.jp/", uni_page="otsuma-joshi",
        trait="大妻女子大学は東京都千代田区三番町の千代田キャンパスを本部とし、東京都多摩市唐木田にも多摩キャンパスを持つ私立女子大学です。"
              "家政学部・文学部・社会情報学部・比較文化学部・データサイエンス学部・人間共生学部の6学部を展開します。",
        faculties=[("文学部", "bungaku", "bungaku")],
    ),
    "ryukoku": dict(
        name="龍谷大学", pref="kyoto", kind="私立",
        official="https://www.ryukoku.ac.jp/", uni_page="ryukoku",
        trait="龍谷大学は京都市伏見区深草塚本町の深草キャンパスを本部とし、京都市下京区の大宮キャンパス、滋賀県大津市の瀬田キャンパスを持つ私立総合大学です。"
              "文学部・経済学部・経営学部・法学部・政策学部・国際学部・社会学部・先端理工学部・農学部・心理学部の10学部を展開します。",
        faculties=[("文学部", "bungaku", "bungaku"), ("法学部", "hogaku", "hougaku"),
                   ("経営学部", "keiei", "shogaku"), ("経済学部", "keizai", "keizai")],
    ),
    "showa-joshi": dict(
        name="昭和女子大学", pref="tokyo", kind="私立",
        official="https://www.swu.ac.jp/", uni_page="showa-joshi",
        trait="昭和女子大学は東京都世田谷区太子堂のキャンパスに全学部が集まる私立女子大学です。"
              "人間文化学部・国際学部・グローバルビジネス学部・人間社会学部・環境デザイン学部・食健康科学部・総合情報学部の7学部を展開します。",
        faculties=[("グローバルビジネス学部", "global-business", "shogaku"),
                   ("人間文化学部", "ningen-bunka", "bungaku")],
    ),
    "teikyo": dict(
        name="帝京大学", pref="tokyo", kind="私立",
        official="https://www.teikyo-u.ac.jp/", uni_page="teikyo",
        trait="帝京大学は東京都板橋区加賀の板橋キャンパスを本部とし、八王子・宇都宮・福岡などにキャンパスを持つ私立総合大学です。"
              "医学部・薬学部・経済学部・法学部・文学部・外国語学部・教育学部・理工学部・医療技術学部・福岡医療技術学部の10学部を展開します。",
        faculties=[("文学部", "bungaku", "bungaku"), ("法学部", "hogaku", "hougaku"),
                   ("経済学部", "keizai", "keizai")],
    ),
    "tokai-daigaku": dict(
        name="東海大学", pref="kanagawa", kind="私立",
        official="https://www.u-tokai.ac.jp/", uni_page="tokai-daigaku",
        trait="東海大学は神奈川県平塚市北金目の湘南キャンパスを本部とし、品川・伊勢原・静岡・札幌など全国にキャンパスを持つ私立総合大学です。"
              "文学部・文化社会学部・法学部・政治経済学部・経営学部・国際学部・観光学部・情報通信学部・理学部・情報理工学部・工学部・建築都市学部・海洋学部・医学部・体育学部・健康学部など23学部を展開します。",
        faculties=[("文学部", "bungaku", "bungaku"), ("法学部", "hogaku", "hougaku"),
                   ("政治経済学部", "keizai", "keizai"), ("工学部", "ko", "kougaku")],
    ),
    "tokyo-joshi": dict(
        name="東京女子大学", pref="tokyo", kind="私立",
        official="https://www.twcu.ac.jp/", uni_page="tokyo-joshi",
        trait="東京女子大学は東京都杉並区善福寺のキャンパスに現代教養学部を置く私立女子大学です。"
              "1学部6学科（人文学科・国際社会学科・経済経営学科・心理学科・社会コミュニケーション学科・情報数理科学科）で、キリスト教精神に基づくリベラルアーツ教育を行っています。",
        faculties=[("現代教養学部", "gendai-kyoyo", "kyoyo")],
    ),
    "tsuda": dict(
        name="津田塾大学", pref="tokyo", kind="私立",
        official="https://www.tsuda.ac.jp/", uni_page="tsuda",
        trait="津田塾大学は東京都小平市津田町の小平キャンパスと東京都渋谷区千駄ヶ谷の千駄ヶ谷キャンパスを持つ私立女子大学です。"
              "小平キャンパスの学芸学部（英語英文学科・国際関係学科・多文化・国際協力学科・数学科・情報科学科）と、千駄ヶ谷キャンパスの総合政策学部を展開します。",
        faculties=[("学芸学部", "gakugei", "bungaku")],
    ),
}

# 大学全体ページ（大学名そのままのslug）は UNIS のキーと一致する13ページ。
WHOLE_UNI = {
    "asia-daigaku", "atomi", "jissen-joshi", "kitami-kogyo", "kokushikan",
    "kyoritsu-joshi", "kyoto-kogei", "kyoto-kyoiku", "nagaoka-gijutsu",
    "obihiro-chikusan", "otsuma-joshi", "showa-joshi", "tokai-daigaku",
}

# 既存「特徴と、対策の置き方」のうち、開設・改組で表現が古くなっていた4ページの冒頭文を更新する。
FEATURE_FIX = {
    "/specialty/asia-daigaku/":
        ("亜細亜大学は、経営・経済・法・国際関係・都市創造を学ぶ私立大学で、方式ごとの科目と配点を確認する。",
         "亜細亜大学は、経営・経済・法・国際関係・社会・健康スポーツ科学を学ぶ私立大学で、方式ごとの科目と配点を確認する。"),
    "/specialty/jissen-joshi/":
        ("実践女子大学は、文・人間社会・生活科学を学ぶ女子大学で、学部ごとの科目と配点を確認する。",
         "実践女子大学は、文・人間社会・国際・食科学・環境デザイン・生活科学を学ぶ女子大学で、学部ごとの科目と配点を確認する。"),
    "/specialty/otsuma-joshi/":
        ("大妻女子大学は、家政・文・社会情報・人間関係・比較文化を学ぶ女子大学で、学部ごとの科目を確認する。",
         "大妻女子大学は、家政・文・社会情報・比較文化・データサイエンス・人間共生を学ぶ女子大学で、学部ごとの科目を確認する。"),
    "/specialty/tokyo-joshi-gendai-kyoyo/":
        ("東京女子大学現代教養学部は、人文・国際社会・心理コミュニケーション・数理科学などを学ぶ学部で、英語と国語の得点計画を立てる。",
         "東京女子大学現代教養学部は、人文・国際社会・経済経営・心理・社会コミュニケーション・情報数理科学を学ぶ学部で、英語と国語の得点計画を立てる。"),
}


def bump(raw: str) -> str:
    """変更ページの更新日を TODAY(2026-12-21) にそろえる（公開日は維持）。"""
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                 f'<meta content="{TODAY}" name="last-modified"/>', raw)
    raw = raw.replace('"dateModified":"2026-12-20"', f'"dateModified":"{TODAY}"')
    raw = raw.replace('"dateModified": "2026-12-20"', f'"dateModified": "{TODAY}"')
    raw = re.sub(r'(更新日：)<time datetime="\d{4}-\d{2}-\d{2}">\d{4}年\d{1,2}月\d{1,2}日</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JP}</time>', raw)
    return raw


def whole_uni_spec(uni: dict) -> dict:
    """大学全体（学部横断）ページの spec。テンプレは学部別と同じ型を使い、学部固有名を外す。"""
    name = uni["name"]
    pref_slug = uni["pref"]
    pref_name, region_slug, region_label = PREF[pref_slug]
    kind = uni["kind"]
    fac_names = "・".join(f for f, _, _ in uni["faculties"])
    path = f"specialty/{uni['uni_page']}"

    desc = (
        f"{name}の受験対策。{pref_name}の{kind}大学で、学部ごとに科目・配点が異なります。"
        "2027年度の募集要項で確認し、東大教育学部卒の塾長が計画と答案添削を一人で担当します。45分の無料相談あり。"
    )
    if not 60 <= len(desc) <= 120:
        raise SystemExit(f"desc長 {len(desc)}: {path}")

    h1 = f"{name}の対策は、学部ごとの入試方式・科目・配点を先に分ける。"
    if len(h1) > 70:
        raise SystemExit(f"h1長 {len(h1)}: {path}")

    intro = (
        f"{uni['trait']}このページでは、{name}を目指す人が最初に確認する学部・方式・科目と、"
        "東大教育学部卒の黒田清友が一人で担当する黒田塾のオンライン個別指導の進め方をまとめます。"
        f"{name}は学部によって入試方式も科目も配点も異なるため、まず志望学部の募集要項を開くところから始めます。"
    )

    summary = [
        f"{name}は{pref_name}の{kind}大学。学部ごとの方式・科目・配点は2027年度の募集要項で最初に確認する",
        f"{name}の入試は学部・方式で科目が変わる。共通テストと二次（個別）の配点比率から科目ごとの目標点を置く",
        "黒田塾は東大教育学部卒の塾長一人が、計画・授業・答案添削まで全回を直接担当する",
        "対応は英語・数学・国語・社会・小論文・面接と学習計画。大学二次試験レベルの理科は分担する",
    ]

    sections = []
    # 1
    sections.append({
        "h2": f"{name}を目指すときに、先に分ける3つ",
        "island": G.island_make(f"{name}の受験は、志望学部の入試方式・科目・配点を最初に確認するのが出発点になります。"),
        "paras": [
            uni["trait"],
            f"{name}は学部によって入試方式・科目・配点が異なります。同じ大学名でも学部が変われば対策の順番が変わるため、"
            "まず志望学部の募集要項を開き、自分が受ける方式を確定します。",
            f"{name}の対策でよくある失敗は、過去問を解き始める前に「自分が受ける方式はどれか」"
            "「共通テストと二次のどちらが重いか」を決めていないことです。同じ大学でも学部や方式で科目・配点が違うため、"
            "まず2027年度の募集要項（大学公式サイトで公開）を開き、志望する方式を確定します。",
        ],
        "h3": [
            ("志望学部と方式を最初に確定する",
             f"{name}では、学部や方式によって科目・配点が変わります。募集要項の2027年度版で、"
             "志望学部と自分が受ける方式を先に決めます。"),
            ("共通テストと二次（個別）の配点比率を確認する",
             "配点比率が分かると、勉強時間の配分を決められます。共通テストと二次（個別）の配点を書き出し、"
             "模試の得点を換算して足りない分を計算します。"),
            ("出願校の併願パターンを先に決める",
             f"{name}を第一志望にしつつ、同じ{region_label}の大学や共通テスト利用で受けられる私立大学を"
             "併願先に置くと、自己採点の結果で出願先を判断できます。"),
        ],
        "after": [
            "3つが決まってから、過去問と参考書の順番を決めます。決める前に演習量だけを増やすと、"
            "配点の小さい科目に時間を使いすぎることになります。",
        ],
    })
    # 2
    sections.append({
        "h2": f"{name}の入試は、共通テストと二次（個別）をどう組み合わせる？（2027年度）",
        "island": G.island_make(f"{name}の入試は、2027年度の募集要項で科目・配点・日程を確認するのが正本です。"),
        "paras": [
            G.kind_para(uni, name),
            f"{name}の科目の型は学部ごとに異なります。文系学部は英語・国語・地歴（公民）または数学、"
            "理系学部は英語・数学・理科が中心で、共通テスト利用では学部・学科ごとに指定科目が変わります。",
            f"{name}の志望学部の欄を募集要項で読み、共通テストで必要な得点と二次（個別）で必要な得点を分けて書き出します。"
            "科目・配点・日程は年度によって変わるため、2027年度の募集要項が公表されたら最新年度の内容で計画を更新してください。",
        ],
        "table": {
            "caption": f"{name}の対策で確認する順番（2027年度の募集要項）",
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
        "h2": f"{name}の出題傾向と、対策で押さえる科目",
        "island": G.island_make(f"{name}の対策は、志望学部の科目を配点から逆算して進めるのが基本です。"),
        "paras": [
            f"{name}の出題傾向は学部・学科で大きく異なります。文系は英語の長文と国語・地歴の記述、"
            "理系は数学・理科の計算と論述が中心になるため、まず志望学部の過去問で形式を確かめます。",
            f"黒田塾では、{name}の過去問を解いた答案を持ち寄っていただき、設問の要求と自分の答案のずれを"
            "1問ずつ確認します。同じ失点が続く単元は、次の週の演習で優先して潰します。",
        ],
        "table": {
            "caption": f"{name}の科目別の出題傾向と対策",
            "head": ["科目", "出題の傾向", "対策の進め方"],
            "rows": [
                ["英語", "長文読解・内容一致・英作文。学部で形式が異なる", "志望学部の過去問で形式を確かめ、時間配分を固定する"],
                ["国語（現代文・古文・漢文）", "現代文の記述・要約と古文・漢文の知識", "設問要求を分解し、根拠を答案に残す練習を重ねる"],
                ["数学", "文系数学の標準問題、理系は記述式の論証", "典型問題の解法を再現できるまで繰り返す"],
                ["理科・地歴・公民", "学部の選択科目に応じた知識・資料・論述", "志望学部の指定科目に絞って、通史と演習を回す"],
            ],
        },
        "bullets": [
            "英語・国語・数学は毎週同じ形式の過去問を解き、失点を答案で分類する",
            "志望学部の選択科目を早めに確定し、共通テストの科目選択と合わせる",
            "理系は数学・理科の記述答案を添削し、途中式と言葉で説明する練習を積む",
        ],
    })
    # 4
    sections.append({
        "h2": f"{name}の配点から逆算する、科目別の優先順位",
        "island": G.island_make(f"{name}は、配点の大きい科目から時間を配分し、失点の癖を答案で確認します。"),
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
    })
    # 5
    sections.append({
        "h2": f"黒田塾の{name}対策は、塾長一人が最初から最後まで直接指導する",
        "island": G.island_make("黒田塾は、東大教育学部卒の黒田清友が面談・授業・答案添削まで全回を一人で担当します。"),
        "paras": [
            "黒田塾は、東京大学文科二類に現役合格し、2026年3月に東京大学教育学部を卒業した"
            "黒田清友が一人で運営するオンライン個別指導塾です。指導実績は累計50人以上、"
            "合格実績は東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・医学部・南山中学などがあります。"
            "（合格を保証するものではありません。）",
            "指導は、45分の無料相談 → 体験授業（60分3,000円）→ 継続受講の流れです。"
            "面談のみ（月額24,000円・税込）、授業のみ（週1回・月額30,000円・税込）、"
            "面談＋授業（週1〜3回・月額54,990〜104,990円・税込）の5プランがあり、入塾金はいただいていません。",
            f"学習計画・面談・答案添削を同じ担当者が見るため、「英語は伸びたが社会が遅れた」"
            "「計画通りに進まない」といったずれを、週単位で見つけて直せます。"
            f"教科ごとに別の先生に分かれないことが、{name}対策の一貫性になります。",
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
    uslug = uni["uni_page"]
    fac_links = [(f"/specialty/{uslug}-{fs}/", f"{name}{fn}対策") for fn, fs, _ in uni["faculties"]]
    links6 = fac_links + [
        (f"/specialty/{pref_slug}/", f"{pref_name}の大学受験対策"),
        (f"/specialty/{region_slug}/", f"{region_label}の大学受験対策"),
        (f"/{G.HUB_PATH}/", G.HUB_LABEL),
    ]
    sections.append({
        "h2": f"{name}の併願校と出願スケジュールの組み方",
        "island": G.island_make(f"{name}を第一志望にする場合も、共通テストの結果で出願先を判断できる併願計画を用意します。"),
        "paras": [
            f"{name}を第一志望にする場合、同じ{region_label}の大学や、{pref_name}内の大学を"
            "併願先にすると、試験日程と出題形式の準備を共通化しやすくなります。"
            "共通テスト利用方式で受けられる私立大学を1校以上入れておくと、自己採点の結果で出願先を選べます。",
            "黒田塾では、志望校を1校に絞らず、共通テストの自己採点後にどの出願を選ぶかまでを"
            "最初の計画で決めます。倍率やボーダーは大学の公表資料で毎年変わるため、"
            "特定の数値を前提にせず、募集要項と今年度の結果で判断します。",
        ],
        "links": links6,
    })
    # 7
    sections.append({
        "h2": f"{name}の対策で、確認しておきたいこと",
        "island": G.island_make(f"{name}の受験情報は毎年更新されます。募集要項の年度と指導科目の範囲を確認してください。"),
        "bullets": [
            "配点・科目・日程は年度ごとに変わります。必ず大学の公式サイトで最新年度の募集要項を確認してください。",
            "黒田塾の対応科目は英語・数学・国語・社会・小論文・面接です。大学二次試験レベルの理科は"
            "指導対象外のため、理系は学校・予備校との分担を前提にご相談ください。",
            f"料金は{G.PRICING_LINE}です。入塾金はなく、{G.TRIAL_LINE}",
            "合格を保証するものではありません。学習計画の作成と答案の添削を通じて、合格までの道筋を一緒に作ります。",
        ],
    })

    faq = [
        (f"{name}に強い塾はどこですか？",
         "黒田塾は、東京大学教育学部を卒業した黒田清友が全回を一人で担当するオンライン個別指導塾です。"
         f"{name}の対策では、志望学部の方式と配点を確認し、学習計画と答案添削をセットで進めます。"
         "45分の無料相談はオンラインで受け付けています。"),
        (f"{name}の対策はいつから始めればいいですか？",
         "高3の春からでも間に合いますが、共通テストと二次（個別）の配点を確認し、英語・数学・国語の基礎を"
         "固める時期を早めに置くほど計画に余裕が生まれます。高2のうちに志望学部と方式を確認しておくと、"
         "科目選択の判断がぶれません。"),
        (f"{name}の入試科目・配点はどう確認しますか？",
         f"{name}の公式サイトで公開される2027年度の募集要項で、志望学部・学科の欄を確認してください。"
         "科目・配点・日程は年度で変わるため、出願前に最新年度の内容で計画を更新します。"),
        (f"オンラインでも{name}の対策はできますか？",
         "できます。黒田塾は教室を持たない完全オンラインの個別指導で、全国47都道府県から受講できます。"
         "授業はビデオ通話で行い、答案は撮影して共有し、添削は文章で返します。"
         "通話が苦手な場合はテキストでの相談も可能です。"),
        (f"{name}には何学部ありますか？",
         f"{name}は{pref_name}の{kind}大学で、{fac_names}を展開します。"
         "学部ごとに方式・科目・配点が異なるため、志望学部の募集要項で確認します。"),
        ("理科や数学の指導は受けられますか？",
         "英語・数学・国語・社会・小論文・面接と学習計画を担当します。大学二次試験レベルの理科は"
         "指導対象外のため、理科は学校・予備校と分担し、その演習時間を週の計画に組み込みます。"),
        ("料金はいくらですか？",
         f"継続受講は{G.PRICING_LINE}の5プランで、入塾金はありません。{G.TRIAL_LINE}"
         "まずは45分の無料相談で、いまの成績と志望校に合わせた進め方を確認できます。"),
    ]

    related = fac_links + [
        (f"/{G.HUB_PATH}/", G.HUB_LABEL),
        (f"/specialty/{pref_slug}/", f"{pref_name}の大学受験対策"),
        ("/specialty/", "大学受験の専門対策"),
        ("/pricing/", "料金・プラン"),
    ]
    seen: set[str] = set()
    rel = []
    for href, label in related:
        if href not in seen:
            seen.add(href)
            rel.append((href, label))
    rel = rel[:8]

    return {
        "path": path, "title": f"{name}対策｜東大卒塾長が直接指導｜黒田塾",
        "description": desc, "h1": h1, "intro": intro, "summary": summary,
        "sections": sections, "faq": faq,
        "cta_h2": f"{name}の対策を、現在地から組み直す。", "cta_text": G.CTA_TEXT,
        "related": rel,
        "crumbs": [("黒田塾", "/"), ("大学受験の専門対策", "/specialty/"),
                   (f"{name}対策", f"/{path}/")],
        "og_image": "/og/university-exam.png",
        "keywords": f"{name} 塾, {name} 対策, {name} オンライン塾, {name} 個別指導, {name} 配点",
        "sources": [(f"{name} 公式サイト（募集要項・入試情報）", uni["official"])],
    }


def _relabel(spec: dict, fac: str, field: str) -> dict:
    """FIELD の系統ラベル（「文学部」「工学部・理工学部」等）が実学部名と違うページで、
    要点と FAQ の学部名を実学部名に直す（例: 学芸学部ページの「文学部の入試は」「文学部志望で」）。"""
    label = G.FIELD[field]["label"]
    if label == fac:
        return spec
    s1 = spec["summary"][1]
    if s1.startswith(label):
        spec["summary"][1] = fac + s1[len(label):]
    q, a = spec["faq"][4]
    if label in q:
        q = q.replace(label, fac)
    elif "・" in label:
        head = label.split("・")[0]
        if field != "shogaku" and head in q:
            q = q.replace(head, fac, 1)
    spec["faq"][4] = (q, a)
    return spec


def spec_for(slug: str) -> dict:
    """slug（specialty/ の下のディレクトリ名）から正しい spec を返す。"""
    for uslug, uni in UNIS.items():
        if slug == uslug and slug in WHOLE_UNI:
            return whole_uni_spec(uni)
        for fac, fs, field in uni["faculties"]:
            if slug == f"{uslug}-{fs}":
                siblings = [(f2, s2) for f2, s2, _ in uni["faculties"] if s2 != fs]
                ud = dict(
                    slug=uslug, name=uni["name"], pref=uni["pref"], kind=uni["kind"],
                    official=uni["official"], uni_page=uni["uni_page"],
                    trait=uni["trait"], faculties=[f for f, _, _ in uni["faculties"]],
                )
                return _relabel(G.build_spec(ud, fac, fs, field, siblings, len(uni["faculties"])), fac, field)
    raise KeyError(f"spec 未定義: {slug}")


# --------------------------------------------------------------------------- #
# 既存HTMLから付加ブロック（特徴・同じレベル帯・r361g-links）を引き継ぐ
# --------------------------------------------------------------------------- #
def extract_extras(html: str):
    feat = re.search(r"<section><h2>[^<]*の特徴と、対策の置き方</h2>.*?</section>\n?", html, re.S)
    same = re.search(r'<section class="same-level-links">.*?</section>\n?', html, re.S)
    r361 = re.search(r'<section id="r361g-links">.*?</section>\n?', html, re.S)
    r361f = re.search(r'<!-- r361f:start -->.*?<!-- r361f:end -->\n?', html, re.S)
    deep = re.search(r'<section class="deep-links">.*?</section>\n?', html, re.S)
    s85x = re.search(r'<nav class="s85-xlink"[^>]*>.*?</nav>\n?', html, re.S)
    role = re.search(r'<!-- s97:role:start -->.*?<!-- s97:role:end -->\n?', html, re.S)
    return (feat.group(0) if feat else None,
            same.group(0) if same else None,
            r361.group(0) if r361 else None,
            r361f.group(0) if r361f else None,
            deep.group(0) if deep else None,
            s85x.group(0) if s85x else None,
            role.group(0) if role else None)


def build_fixed(slug: str, current_html: str) -> str:
    """46ページ（大学13・学部53以外の66ページ）の修復HTMLを作る。"""
    spec = spec_for(slug)

    # 現行タイトル（s90等で差別化済みのものを含む）を維持する
    m = re.search(r"<title>(.*?)</title>", current_html, re.S)
    if m:
        spec["title"] = m.group(1)

    feat, same, r361, r361f, deep, s85x, role = extract_extras(current_html)

    page = C.build_page(spec)

    if role:
        m = re.search(r'<p class="byline">.*?</p>', page, re.S)
        if m:
            page = page[:m.end()] + role.rstrip("\n") + page[m.end():]
    if feat:
        page = page.replace('<section id="sec-2">', feat + '<section id="sec-2">', 1)
    if r361:
        page = page.replace('<section id="faq">', r361 + '<section id="faq">', 1)
    if same:
        page = page.replace('<div class="cta-box">', same + '<div class="cta-box">', 1)
    if deep:
        page = page.replace('<div class="cta-box">', deep + '<div class="cta-box">', 1)
    tail = (r361f or '') + (s85x or '')
    if tail:
        page = page.replace('</main>', tail + '</main>', 1)

    page = feature_replace(slug, page)
    page = bump(page)
    return page


def feature_replace(slug: str, page: str) -> str:
    item = FEATURE_FIX.get(f"/specialty/{slug}/")
    if item and item[0] in page:
        page = page.replace(item[0], item[1], 1)
    return page


# --------------------------------------------------------------------------- #
# 早慶ハブ /specialty/sokei/ の修復（大学説明文・経済学部テンプレ・公式URL）
# --------------------------------------------------------------------------- #
SOKEI_EXTRA_FAQ = (
    "早慶 塾はどこがいいですか？",
    "早慶 塾は、早慶専門塾かどうかより、志望学部の配点と方式に合わせて計画と答案添削を組めるかで選びます。"
    "黒田塾は東大教育学部卒の代表が全回を担当し、2027年度の募集要項で学部ごとの配点を確認しながら、"
    "週の計画と答案添削を進めます。45分の無料相談はオンラインで受け付けています。",
)


def sokei_spec(current_html: str) -> dict:
    name = "早稲田大学・慶應義塾大学"
    trait = (
        "早稲田大学は東京都新宿区西早稲田、慶應義塾大学は東京都港区三田に本部を置く私立大学です。"
        "早稲田大学は13学部、慶應義塾大学は10学部を展開し、学部ごとに科目・配点・方式が大きく異なります。"
    )
    desc = (
        "早稲田大学・慶應義塾大学の学部別対策一覧。早稲田13学部・慶應10学部の方式と科目・配点の確認手順と、"
        "科目別ページへの入口をまとめました。東大教育学部卒の塾長が一人で担当します。45分の無料相談あり。"
    )
    if not 60 <= len(desc) <= 120:
        raise SystemExit(f"sokei desc 長 {len(desc)}")
    h1 = "早稲田大学・慶應義塾大学の学部別対策一覧。学部ごとの配点と方式を先に分ける。"
    intro = (
        f"{trait}このページは早稲田・慶應の学部別対策への入口です。"
        "塾そのものの選び方と費用は早慶 塾のページで、学部ごとの形式と配点はこのページから各学部のページで確認してください。"
        "早慶 塾を選ぶときも、まず志望学部の配点と方式の確認から始めてください。"
    )
    summary = [
        "早稲田大学は13学部、慶應義塾大学は10学部。方式・科目・配点は学部ごとに2027年度の募集要項で確認する",
        "早稲田は英語・国語・地歴の記述と総合問題、慶應は英語・小論文・地歴の記述が軸になる",
        "黒田塾は東大教育学部卒の塾長一人が、計画・授業・答案添削まで全回を直接担当する",
        "対応は英語・数学・国語・社会・小論文・面接と学習計画。大学二次試験レベルの理科は分担する",
    ]
    sections = []
    sections.append({
        "h2": f"{name}を目指すときに、先に分ける3つ",
        "island": G.island_make(f"{name}の受験は、志望学部の入試方式・科目・配点を最初に確認するのが出発点になります。"),
        "paras": [
            trait,
            "早稲田大学と慶應義塾大学は、同じ私立でも学部ごとに科目・配点・方式が大きく異なります。"
            "まず志望学部の募集要項を開き、自分が受ける方式と科目を確定します。",
            f"{name}の対策でよくある失敗は、過去問を解き始める前に「自分が受ける方式はどれか」"
            "「共通テストと二次のどちらが重いか」を決めていないことです。同じ大学でも学部や方式で科目・配点が違うため、"
            "まず2027年度の募集要項（大学公式サイトで公開）を開き、志望する方式を確定します。",
        ],
        "h3": [
            ("志望学部と方式を最初に確定する",
             "早稲田大学・慶應義塾大学では、学部や方式によって科目・配点が変わります。"
             "募集要項の2027年度版で、志望学部と自分が受ける方式を先に決めます。"),
            ("共通テストと二次（個別）の配点比率を確認する",
             "配点比率が分かると、勉強時間の配分を決められます。共通テストと二次（個別）の配点を書き出し、"
             "模試の得点を換算して足りない分を計算します。"),
            ("出願校の併願パターンを先に決める",
             "早稲田大学・慶應義塾大学を第一志望にしつつ、同じ関東地方の大学や共通テスト利用で受けられる私立大学を"
             "併願先に置くと、自己採点の結果で出願先を判断できます。"),
        ],
        "after": [
            "3つが決まってから、過去問と参考書の順番を決めます。決める前に演習量だけを増やすと、"
            "配点の小さい科目に時間を使いすぎることになります。",
        ],
    })
    sections.append({
        "h2": f"{name}の入試は、共通テストと二次（個別）をどう組み合わせる？（2027年度）",
        "island": G.island_make(f"{name}の入試は、2027年度の募集要項で科目・配点・日程を確認するのが正本です。"),
        "paras": [
            "早稲田大学は13学部、慶應義塾大学は10学部を展開します。一般選抜は学部・方式ごとに科目と配点が異なり、"
            "同じ学部でも複数の方式を設けていることがあります。加えて、共通テスト利用方式や推薦・総合型を"
            "設ける学部もあるため、まず第一志望の方式を確定させます。",
            "早稲田大学は学部別の一般選抜に加えて共通テスト利用方式を設ける学部があり、"
            "慶應義塾大学は学部ごとの一般選抜が中心です。学部・学科ごとに指定科目が変わるため、"
            "募集要項の科目欄を確認します。",
            "志望学部の欄を募集要項で読み、共通テストで必要な得点と二次（個別）で必要な得点を分けて書き出します。"
            "科目・配点・日程は年度によって変わるため、2027年度の募集要項が公表されたら最新年度の内容で計画を更新してください。",
        ],
        "table": {
            "caption": f"{name}の対策で確認する順番（2027年度の募集要項）",
            "head": ["確認すること", "見る場所", "決めること"],
            "rows": [
                ["志望方式・日程", "大学公式サイトの募集要項", "受ける科目と配点"],
                ["共通テストと二次の比率", "募集要項の配点欄", "共通テストと二次の勉強配分"],
                ["選択科目・外部検定", "募集要項の科目欄・利用条件", "使う科目と資格の有無"],
                ["合格者の成績開示", "大学の入試情報ページ", "目標得点の置き方"],
            ],
        },
    })
    sections.append({
        "h2": f"{name}の出題傾向と、対策で押さえる科目",
        "island": G.island_make(f"{name}の対策は、志望学部の科目を配点から逆算して進めるのが基本です。"),
        "paras": [
            "早稲田大学・慶應義塾大学の出題傾向は学部・学科で大きく異なります。"
            "早稲田大学は英語・国語・地歴の記述に加えて、学部独自の総合問題や小論文を課す学部があります。"
            "慶應義塾大学は英語の長文読解に加えて、小論文・論文テストや地歴の記述が軸になります。",
            "黒田塾では、早稲田大学・慶應義塾大学の過去問を解いた答案を持ち寄っていただき、設問の要求と自分の答案のずれを"
            "1問ずつ確認します。同じ失点が続く単元は、次の週の演習で優先して潰します。",
        ],
        "table": {
            "caption": f"{name}の科目別の出題傾向と対策",
            "head": ["科目", "出題の傾向", "対策の進め方"],
            "rows": [
                ["英語", "長文読解・内容一致・英作文。学部で形式が異なる", "志望学部の過去問で形式を確かめ、時間配分を固定する"],
                ["国語（現代文・古文・漢文）", "現代文の記述・要約と古文・漢文の知識", "設問要求を分解し、根拠を答案に残す練習を重ねる"],
                ["小論文・総合問題", "学部独自の形式。資料や課題文を読み、記述で答える", "構成と根拠を添削し、同じテーマの過去問を繰り返す"],
                ["地歴・公民", "日本史・世界史・政治経済の知識と論述", "通史と論述の練習を配点に合わせて回す"],
            ],
        },
        "bullets": [
            "英語・国語・地歴は毎週同じ形式の過去問を解き、失点を答案で分類する",
            "早稲田の総合問題、慶應の小論文など学部独自の形式を過去問で確かめる",
            "選択科目を早めに確定し、共通テストの科目選択と合わせる",
        ],
    })
    sections.append({
        "h2": f"{name}の配点から逆算する、科目別の優先順位",
        "island": G.island_make(f"{name}は、配点の大きい科目から時間を配分し、失点の癖を答案で確認します。"),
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
    })
    sections.append({
        "h2": f"黒田塾の{name}対策は、塾長一人が最初から最後まで直接指導する",
        "island": G.island_make("黒田塾は、東大教育学部卒の黒田清友が面談・授業・答案添削まで全回を一人で担当します。"),
        "paras": [
            "黒田塾は、東京大学文科二類に現役合格し、2026年3月に東京大学教育学部を卒業した"
            "黒田清友が一人で運営するオンライン個別指導塾です。指導実績は累計50人以上、"
            "合格実績は東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・医学部・南山中学などがあります。"
            "（合格を保証するものではありません。）",
            "指導は、45分の無料相談 → 体験授業（60分3,000円）→ 継続受講の流れです。"
            "面談のみ（月額24,000円・税込）、授業のみ（週1回・月額30,000円・税込）、"
            "面談＋授業（週1〜3回・月額54,990〜104,990円・税込）の5プランがあり、入塾金はいただいていません。",
            f"学習計画・面談・答案添削を同じ担当者が見るため、「英語は伸びたが社会が遅れた」"
            "「計画通りに進まない」といったずれを、週単位で見つけて直せます。"
            f"教科ごとに別の先生に分かれないことが、{name}対策の一貫性になります。",
        ],
        "bullets": [
            "東京大学文科二類に現役合格、2026年3月に東京大学教育学部を卒業",
            "指導実績は累計50人以上。合格実績は東大・早慶・MARCH・南山中・医学部など",
            "教育メディア「みんなの学校新聞」で学習コラムを連載",
            "教室を持たない完全オンラインで、全国47都道府県から受講できる",
            "無理な勧誘はしません。相談だけでも歓迎、公式LINEには原則24時間以内に返信",
        ],
    })
    sections.append({
        "h2": f"{name}の併願校と出願スケジュールの組み方",
        "island": G.island_make(f"{name}を第一志望にする場合も、共通テストの結果で出願先を判断できる併願計画を用意します。"),
        "paras": [
            f"{name}を第一志望にする場合、同じ関東地方の大学や、東京都内の大学を"
            "併願先にすると、試験日程と出題形式の準備を共通化しやすくなります。"
            "共通テスト利用方式で受けられる私立大学を1校以上入れておくと、自己採点の結果で出願先を選べます。",
            "黒田塾では、志望校を1校に絞らず、共通テストの自己採点後にどの出願を選ぶかまでを"
            "最初の計画で決めます。倍率やボーダーは大学の公表資料で毎年変わるため、"
            "特定の数値を前提にせず、募集要項と今年度の結果で判断します。",
        ],
        "links": [
            ("/specialty/waseda/", "早稲田大学の専門対策"),
            ("/specialty/keio/", "慶應義塾大学の専門対策"),
            ("/specialty/sokei-eigo/", "早慶英語の塾"),
            ("/online-juku/sokei/", "オンライン塾 早慶"),
            ("/specialty/zenkoku-gakubu/", "全国大学の学部別対策一覧"),
        ],
    })
    sections.append({
        "h2": f"{name}の対策で、確認しておきたいこと",
        "island": G.island_make(f"{name}の受験情報は毎年更新されます。募集要項の年度と指導科目の範囲を確認してください。"),
        "bullets": [
            "配点・科目・日程は年度ごとに変わります。必ず大学の公式サイトで最新年度の募集要項を確認してください。",
            "黒田塾の対応科目は英語・数学・国語・社会・小論文・面接です。大学二次試験レベルの理科は"
            "指導対象外のため、理系は学校・予備校との分担を前提にご相談ください。",
            f"料金は{G.PRICING_LINE}です。入塾金はなく、{G.TRIAL_LINE}",
            "合格を保証するものではありません。学習計画の作成と答案の添削を通じて、合格までの道筋を一緒に作ります。",
        ],
    })

    faq = [
        (f"{name}に強い塾はどこですか？",
         "黒田塾は、東京大学教育学部を卒業した黒田清友が全回を一人で担当するオンライン個別指導塾です。"
         f"{name}の対策では、志望方式の配点と形式を確認し、学習計画と答案添削をセットで進めます。"
         "45分の無料相談はオンラインで受け付けています。"),
        (f"{name}の対策はいつから始めればいいですか？",
         "高3の春からでも間に合いますが、共通テストと二次（個別）の配点を確認し、英語・数学・国語の基礎を"
         "固める時期を早めに置くほど計画に余裕が生まれます。高2のうちに志望方式を確認しておくと、"
         "科目選択の判断がぶれません。"),
        (f"{name}の入試科目・配点はどう確認しますか？",
         "早稲田大学・慶應義塾大学それぞれの公式サイトで公開される2027年度の募集要項で、志望学部・学科の欄を確認してください。"
         "科目・配点・日程は年度で変わるため、出願前に最新年度の内容で計画を更新します。"),
        (f"オンラインでも{name}の対策はできますか？",
         "できます。黒田塾は教室を持たない完全オンラインの個別指導で、全国47都道府県から受講できます。"
         "授業はビデオ通話で行い、答案は撮影して共有し、添削は文章で返します。"
         "通話が苦手な場合はテキストでの相談も可能です。"),
        ("早慶は何学部ありますか？",
         "早稲田大学は13学部、慶應義塾大学は10学部です。学部ごとにキャンパスも科目も異なるため、"
         "志望学部の募集要項で方式・科目・配点を確認します。"),
        ("理科や数学の指導は受けられますか？",
         "英語・数学・国語・社会・小論文・面接と学習計画を担当します。大学二次試験レベルの理科は"
         "指導対象外のため、理科は学校・予備校と分担し、その演習時間を週の計画に組み込みます。"),
        ("料金はいくらですか？",
         f"継続受講は{G.PRICING_LINE}の5プランで、入塾金はありません。{G.TRIAL_LINE}"
         "まずは45分の無料相談で、いまの成績と志望校に合わせた進め方を確認できます。"),
        SOKEI_EXTRA_FAQ,
    ]

    title = re.search(r"<title>(.*?)</title>", current_html, re.S).group(1)
    return {
        "path": "specialty/sokei", "title": title, "description": desc, "h1": h1,
        "intro": intro, "summary": summary, "sections": sections, "faq": faq,
        "cta_h2": f"{name}の対策を、現在地から組み直す。", "cta_text": G.CTA_TEXT,
        "related": [
            ("/specialty/waseda/", "早稲田大学の専門対策"),
            ("/specialty/keio/", "慶應義塾大学の専門対策"),
            ("/specialty/sokei-eigo/", "早慶英語の塾"),
            ("/online-juku/sokei/", "オンライン塾 早慶"),
            ("/specialty/", "大学受験の専門対策"),
            ("/pricing/", "料金・プラン"),
        ],
        "crumbs": [("黒田塾", "/"), ("大学受験の専門対策", "/specialty/"),
                   ("早稲田大学・慶應義塾大学対策", "/specialty/sokei/")],
        "og_image": "/og/university-exam.png",
        "keywords": "早慶 塾, 早稲田大学 対策, 慶應義塾大学 対策, 早慶 学部別, 早慶 配点",
        "sources": [
            ("早稲田大学 公式サイト（募集要項・入試情報）", "https://www.waseda.jp/"),
            ("慶應義塾大学 公式サイト（募集要項・入試情報）", "https://www.keio.ac.jp/"),
        ],
    }


def build_sokei_fixed(current_html: str) -> str:
    spec = sokei_spec(current_html)
    page = current_html

    # head: description（meta/og/twitter/JSON-LD の旧説明文をまとめて差し替え）
    old_desc = re.search(r'<meta content="([^"]*)" name="description"/>', page).group(1)
    page = page.replace(old_desc, spec["description"])
    # JSON-LD
    page = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  lambda _m: f'<script type="application/ld+json">{C.ld_json(spec)}</script>',
                  page, count=1, flags=re.S)
    # H1
    page = re.sub(r"<h1>.*?</h1>", f"<h1>{C.esc(spec['h1'])}</h1>", page, count=1, flags=re.S)
    # intro（直後の s94/s95 note は残す）
    page = re.sub(r'<p class="intro">.*?</p>',
                  lambda _m: f'<p class="intro">{C.esc(spec["intro"])}</p>', page, count=1, flags=re.S)
    # summary-box
    sbox = "".join(f"<li>{C.esc(s)}</li>" for s in spec["summary"])
    page = re.sub(r'<div class="summary-box">.*?</div>',
                  f'<div class="summary-box"><strong>この記事の要点</strong><ul>{sbox}</ul></div>',
                  page, count=1, flags=re.S)
    # toc
    toc = "".join(f'<li><a href="#sec-{i}">{C.esc(sec["h2"])}</a></li>'
                  for i, sec in enumerate(spec["sections"], start=1))
    page = re.sub(r'<nav aria-label="この記事の目次" class="toc">.*?</nav>',
                  f'<nav aria-label="この記事の目次" class="toc"><strong>この記事で分かること</strong><ol>{toc}</ol></nav>',
                  page, count=1, flags=re.S)
    # sec-1..7
    for i, sec in enumerate(spec["sections"], start=1):
        html = C.section_html(i, sec)
        pat = re.compile(rf'<section id="sec-{i}">.*?</section>', re.S)
        if not pat.search(page):
            raise SystemExit(f"sokei: sec-{i} が見つかりません")
        page = pat.sub(lambda _m, h=html: h, page, count=1)
    # sources
    src = "".join(f'<li><a href="{C.esc(u)}" target="_blank" rel="noopener">{C.esc(l)}</a></li>'
                  for l, u in spec["sources"])
    page = re.sub(r'<section id="sources">.*?</section>',
                  '<section id="sources"><h2>参考にした一次情報</h2>'
                  "<p>科目・配点・制度は年度ごとに変わるため、次の公式情報で最新の内容を確認してください。</p>"
                  f"<ul>{src}</ul></section>", page, count=1, flags=re.S)
    # r27 mid CTA
    page = re.sub(r'<!-- r27:cro-mid:start -->.*?<!-- r27:cro-mid:end -->',
                  lambda _m: C.mid_cta(spec["title"], "specialty-sokei"), page, count=1, flags=re.S)
    # FAQ (visible)
    faq_html = "".join(
        f'<details class="answer-box"><summary>{C.esc(q)}</summary><p>{C.esc(a)}</p></details>'
        for q, a in spec["faq"]
    )
    page = re.sub(r'<section id="faq">.*?</section>',
                  f'<section id="faq"><h2>よくある質問</h2>{faq_html}</section>',
                  page, count=1, flags=re.S)
    # jump-links
    jl = "".join(f'<a href="{C.esc(h)}">{C.esc(l)}</a>' for h, l in spec["related"])
    page = re.sub(r'<nav aria-label="関連ページ" class="jump-links">.*?</nav>',
                  f'<nav aria-label="関連ページ" class="jump-links">{jl}</nav>', page, count=1, flags=re.S)
    return bump(page)


# --------------------------------------------------------------------------- #
def targets() -> list[str]:
    """修復対象67ページ（大学別13・学部別53・早慶ハブ1）。"""
    out = sorted(WHOLE_UNI) + ["sokei"]
    for uslug, uni in UNIS.items():
        for _, fs, _ in uni["faculties"]:
            out.append(f"{uslug}-{fs}")
    return sorted(set(out))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    slugs = targets()
    todo = []
    unknown = []
    for slug in slugs:
        path = PUBLIC / "specialty" / slug / "index.html"
        cur = path.read_text(encoding="utf-8")
        new = build_sokei_fixed(cur) if slug == "sokei" else build_fixed(slug, cur)
        if new != cur:
            todo.append(slug)
    # 東洋大学以外にテンプレ文が残っていないか（slug 集合が67件であること）
    if len(slugs) != 67:
        print(f"s97_uni_desc_fix: 対象が67ページではありません（{len(slugs)}件）")
        return 1
    for slug in slugs:
        if slug != "sokei":
            try:
                spec_for(slug)
            except KeyError:
                unknown.append(slug)
    if unknown:
        print(f"s97_uni_desc_fix: spec 未定義 {unknown}")
        return 1
    if args.check:
        # 東洋大学テンプレ文が東洋大学のページ以外に残っていないことを検証
        residual = []
        for p in sorted((PUBLIC / "specialty").glob("*/index.html")):
            if TOYO_TRAP in p.read_text(encoding="utf-8") and not p.parent.name.startswith("toyo-"):
                residual.append(p.parent.name)
        if residual:
            print(f"s97_uni_desc_fix: 東洋大学以外にテンプレ文が残存 {len(residual)}件 {residual[:10]}")
            return 1
    if args.check:
        if todo:
            print(f"s97_uni_desc_fix: 未適用 {len(todo)}件 {todo[:10]}")
            return 1
        print("s97_uni_desc_fix: PASS（67ページ＝大学13・学部53・sokei、東洋大学以外の流用0件）")
        return 0
    for slug in slugs:
        path = PUBLIC / "specialty" / slug / "index.html"
        cur = path.read_text(encoding="utf-8")
        new = build_sokei_fixed(cur) if slug == "sokei" else build_fixed(slug, cur)
        if new != cur:
            path.write_text(new, encoding="utf-8")
    print(f"s97_uni_desc_fix: 適用 {len(todo)}ページ / 対象{len(slugs)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
