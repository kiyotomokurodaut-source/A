#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第82弾: 大学×学部データ（大学名・学部一覧・学部の分類・公式URL）。

学部の分類は「入試科目の型」と「学びの内容」が近いものを束ねるためのキー。
数値（配点・偏差値・倍率）は書かない。所在地・学部構成は大学が公表する基本情報の範囲。
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import s81_uni_data as U  # noqa: E402

# 学部名 → (slug, 系統キー)
FAC_MAP: dict[str, tuple[str, str]] = {
    "文学部": ("bungaku", "bungaku"),
    "人文学部": ("jinbun", "bungaku"),
    "日本文化学部": ("nihon-bunka", "bungaku"),
    "文理学部": ("bunri", "bungaku"),
    "法文学部": ("houbun", "bungaku"),
    "人文社会学群": ("jinbun-shakai-gun", "bungaku"),
    "人文社会学部": ("jinbun-shakai", "bungaku"),
    "人文社会科学部": ("jinbun-shakai-kagaku", "bungaku"),
    "多文化社会学部": ("tabunka-shakai", "kokusai"),
    "法学部": ("hogaku", "hougaku"),
    "教育人間科学部": ("kyoiku-ningen", "kyoiku"),
    "法政経学部": ("housei-kei", "hougaku"),
    "園芸学部": ("engei", "nougaku"),
    "都市科学部": ("toshi-kagaku", "kougaku"),
    "人文・文化学群": ("jinbun-bunka-gun", "bungaku"),
    "社会・国際学群": ("shakai-kokusai-gun", "kokusai"),
    "人間学群": ("ningen-gakugun", "fukushi"),
    "生命環境学群": ("seimei-kankyo-gakugun", "nougaku"),
    "情報学群": ("joho-gakugun", "joho"),
    "芸術専門学群": ("geijutsu-senmon", "geijutsu"),
    "体育専門学群": ("taiiku-senmon", "sports"),
    "経済経営学部": ("keizai-keiei", "keizai"),
    "都市環境学部": ("toshi-kankyo", "kougaku"),
    "システムデザイン学部": ("system-design", "kougaku"),
    "健康福祉学部": ("kenko-fukushi", "fukushi"),
    "国際社会学部": ("kokusai-shakai-gakubu", "kokusai"),
    "文教育学部": ("bunkyoiku", "bungaku"),
    "生活科学部": ("seikatsu-kagaku", "fukushi"),
    "共創工学部": ("kyoso-ko", "kougaku"),
    "理学院": ("rigakuin", "rigaku"),
    "工学院": ("kogakuin", "kougaku"),
    "物質理工学院": ("busshitsu-riko", "kougaku"),
    "情報理工学院": ("joho-riko-gakuin", "joho"),
    "生命理工学院": ("seimei-riko", "rigaku"),
    "環境・社会理工学院": ("kankyo-shakai-riko", "kougaku"),
    "人間社会学域": ("ningen-shakai", "shakai"),
    "理工学域": ("riko-gakuiki", "kougaku"),
    "融合学域": ("yugo", "other"),
    "生物生産学部": ("seibutsu-seisan", "nougaku"),
    "国際人間科学部": ("kokusai-ningen-kagaku", "kokusai"),
    "海洋政策科学部": ("kaiyo-seisaku", "rigaku"),
    "学校教育学部": ("gakko-kyoiku", "kyoiku"),
    "政治経済学部": ("seikei", "keizai"),
    "国際政治経済学部": ("kokusai-seikei", "kokusai"),
    "国際日本学部": ("kokusai-nihon", "kokusai"),
    "総合数理学部": ("sogo-surigaku", "rigaku"),
    "情報コミュニケーション学部": ("joho-comm", "joho"),
    "総合文化政策学部": ("sogo-bunka-seisaku", "shakai"),
    "地球社会共生学部": ("chikyu-shakai", "kokusai"),
    "国際経営学部": ("kokusai-keiei", "shogaku"),
    "人間環境学部": ("ningen-kankyo", "fukushi"),
    "国際コミュニケーション学部": ("kokusai-comm", "kokusai"),
    "獣医学部": ("jui", "jui"),
    "水産学部": ("suisan", "suisangaku"),
    "経法学部": ("keihou", "hougaku"),
    "経済学部": ("keizai", "keizai"),
    "経済科学部": ("keizai-kagaku", "keizai"),
    "国際商経学部": ("kokusai-shokei", "keizai"),
    "経済・マネジメント学群": ("keizai-management", "keizai"),
    "商学部": ("shogaku", "shogaku"),
    "国際商学部": ("kokusai-sho", "shogaku"),
    "経営学部": ("keiei", "shogaku"),
    "経営情報学部": ("keiei-joho", "shogaku"),
    "企業情報学部": ("kigyo-joho", "joho"),
    "社会学部": ("shakai", "shakai"),
    "社会科学部": ("shakai-kagaku", "shakai"),
    "政策学部": ("seisaku", "shakai"),
    "政策科学部": ("seisaku-kagaku", "shakai"),
    "総合政策学部": ("sogo-seisaku", "shakai"),
    "政策創造学部": ("seisaku-sozo", "shakai"),
    "社会安全学部": ("shakai-anzen", "shakai"),
    "地域政策学部": ("chiiki-seisaku", "shakai"),
    "地域学部": ("chiiki", "shakai"),
    "地域デザイン科学部": ("chiiki-design", "shakai"),
    "地域創生学群": ("chiiki-sosei", "shakai"),
    "地域科学部": ("chiiki-kagaku", "shakai"),
    "地域資源創成学部": ("chiiki-shigen", "nougaku"),
    "公共政策学部": ("kokyo-seisaku", "shakai"),
    "観光学部": ("kanko", "shakai"),
    "観光まちづくり学部": ("kanko-machizukuri", "shakai"),
    "産業社会学部": ("sangyo-shakai", "shakai"),
    "社会イノベーション学部": ("social-innovation", "shakai"),
    "危機管理学部": ("kiki-kanri", "shakai"),
    "国際学部": ("kokusai", "kokusai"),
    "国際教養学部": ("kokusai-kyoyo", "kokusai"),
    "国際文化学部": ("kokusai-bunka", "kokusai"),
    "国際関係学部": ("kokusai-kankei", "kokusai"),
    "国際地域学部": ("kokusai-chiiki", "kokusai"),
    "国際地域創造学部": ("kokusai-chiiki-sozo", "kokusai"),
    "国際総合科学部": ("kokusai-sogo-kagaku", "kokusai"),
    "国際社会科学部": ("kokusai-shakai-kagaku", "kokusai"),
    "国際文理学部": ("kokusai-bunri", "kokusai"),
    "外国語学部": ("gaikokugo", "kokusai"),
    "異文化コミュニケーション学部": ("ibunka-comm", "kokusai"),
    "グローバル・コミュニケーション学部": ("global-comm", "kokusai"),
    "グローバル地域文化学部": ("global-chiiki-bunka", "kokusai"),
    "グローバル教養学部": ("global-kyoyo", "kokusai"),
    "グローバル共創科学部": ("global-kyoso", "kokusai"),
    "グローバル・メディア・スタディーズ学部": ("global-media", "kokusai"),
    "教育学部": ("kyoiku", "kyoiku"),
    "教育文化学部": ("kyoiku-bunka", "kyoiku"),
    "教育福祉学部": ("kyoiku-fukushi", "kyoiku"),
    "地域教育文化学部": ("chiiki-kyoiku-bunka", "kyoiku"),
    "共同教育学部": ("kyodo-kyoiku", "kyoiku"),
    "教養学部": ("kyoyo", "kyoyo"),
    "総合科学部": ("sogo-kagaku", "kyoyo"),
    "総合人間学部": ("sogo-ningen", "kyoyo"),
    "共創学部": ("kyoso", "kyoyo"),
    "創生学部": ("sosei", "kyoyo"),
    "理学部": ("rigaku", "rigaku"),
    "総合生命理学部": ("sogo-seimei-ri", "rigaku"),
    "環境科学部": ("kankyo-kagaku", "rigaku"),
    "生命科学部": ("seimei-kagaku", "rigaku"),
    "生命医科学部": ("seimei-i", "rigaku"),
    "工学部": ("ko", "kougaku"),
    "理工学部": ("riko", "kougaku"),
    "理工学群": ("riko-gun", "kougaku"),
    "基礎工学部": ("kiso-ko", "kougaku"),
    "創造工学部": ("sozo-ko", "kougaku"),
    "システム工学部": ("system-ko", "kougaku"),
    "システム理工学部": ("system-riko", "kougaku"),
    "環境都市工学部": ("kankyo-toshi-ko", "kougaku"),
    "化学生命工学部": ("kagaku-seimei-ko", "kougaku"),
    "総合理工学部": ("sogo-riko", "kougaku"),
    "情報工学部": ("joho-ko", "kougaku"),
    "海洋工学部": ("kaiyo-ko", "kougaku"),
    "国際環境工学部": ("kokusai-kankyo-ko", "kougaku"),
    "建築学部": ("kenchiku", "kougaku"),
    "デザイン工学部": ("design-ko", "kougaku"),
    "都市デザイン学部": ("toshi-design", "kougaku"),
    "生産工学部": ("seisan-ko", "kougaku"),
    "繊維学部": ("seni", "kougaku"),
    "コンピュータ理工学部": ("computer-riko", "joho"),
    "情報学部": ("joho", "joho"),
    "情報理工学部": ("joho-riko", "joho"),
    "情報理工学域": ("joho-riko", "joho"),
    "情報科学部": ("joho-kagaku", "joho"),
    "情報データ科学部": ("joho-data", "joho"),
    "社会情報科学部": ("shakai-joho", "joho"),
    "社会情報学部": ("shakai-joho", "joho"),
    "データサイエンス学部": ("data-science", "joho"),
    "総合情報学部": ("sogo-joho", "joho"),
    "情報連携学部": ("joho-renkei", "joho"),
    "ネットワーク情報学部": ("network-joho", "joho"),
    "国際情報学部": ("kokusai-joho", "joho"),
    "都市情報学部": ("toshi-joho", "joho"),
    "文化情報学部": ("bunka-joho", "joho"),
    "農学部": ("nogaku", "nougaku"),
    "農学群": ("noga-gun", "nougaku"),
    "農学生命科学部": ("nogaku-seimei", "nougaku"),
    "生物資源学部": ("seibutsu-shigen", "nougaku"),
    "生物資源科学部": ("seibutsu-shigen-kagaku", "nougaku"),
    "生物資源産業学部": ("seibutsu-shigen-sangyo", "nougaku"),
    "応用生物科学部": ("oyo-seibutsu", "nougaku"),
    "生命環境学部": ("seimei-kankyo", "nougaku"),
    "農林海洋科学部": ("norin-kaiyo", "nougaku"),
    "海洋生命科学部": ("kaiyo-seimei", "nougaku"),
    "海洋資源環境学部": ("kaiyo-shigen", "nougaku"),
    "食品栄養科学部": ("shokuhin-eiyo", "nougaku"),
    "食環境科学部": ("shoku-kankyo", "nougaku"),
    "食マネジメント学部": ("shoku-management", "nougaku"),
    "医学部": ("igaku", "igaku"),
    "歯学部": ("shika", "shika"),
    "薬学部": ("yakugaku", "yakugaku"),
    "看護学部": ("kango", "kango"),
    "保健医療学部": ("hoken-iryo", "kango"),
    "医療健康科学部": ("iryo-kenko", "kango"),
    "福祉健康科学部": ("fukushi-kenko", "fukushi"),
    "環境人間学部": ("kankyo-ningen", "fukushi"),
    "人間科学部": ("ningen-kagaku", "fukushi"),
    "人間学部": ("ningen", "fukushi"),
    "人間開発学部": ("ningen-kaihatsu", "fukushi"),
    "人間福祉学部": ("ningen-fukushi", "fukushi"),
    "コミュニティ福祉学部": ("community-fukushi", "fukushi"),
    "コミュニティ人間科学部": ("community-ningen", "fukushi"),
    "現代福祉学部": ("gendai-fukushi", "fukushi"),
    "社会福祉学部": ("shakai-fukushi", "fukushi"),
    "心理学部": ("shinri", "fukushi"),
    "現代心理学部": ("genzai-shinri", "fukushi"),
    "総合心理学部": ("sogo-shinri", "fukushi"),
    "キャリアデザイン学部": ("career-design", "fukushi"),
    "環境ツーリズム学部": ("kankyo-tourism", "fukushi"),
    "生活環境学部": ("seikatsu-kankyo", "fukushi"),
    "人間健康学部": ("ningen-kenko", "sports"),
    "スポーツ科学部": ("sports", "sports"),
    "スポーツ健康科学部": ("sports-kenko-kagaku", "sports"),
    "スポーツ健康学部": ("sports-kenko", "sports"),
    "健康スポーツ科学部": ("kenko-sports", "sports"),
    "スポーツウエルネス学部": ("sports-wellness", "sports"),
    "芸術学部": ("geijutsu", "geijutsu"),
    "芸術工学部": ("geijutsu-ko", "geijutsu"),
    "芸術文化学部": ("geijutsu-bunka", "geijutsu"),
    "芸術地域デザイン学部": ("geijutsu-chiiki", "geijutsu"),
    "映像学部": ("eizo", "geijutsu"),
    "文芸学部": ("bungei", "bungaku"),
    "神学部": ("shingaku", "other"),
    "神道文化学部": ("shinto-bunka", "other"),
    "仏教学部": ("bukkyo", "other"),
    "国際人間学部": ("kokusai-ningen", "kokusai"),
}

# --------------------------------------------------------------------------- #
# 旧帝大・早慶・GMARCH・成成明学獨國武・日東駒専・関関同立の学部一覧
#   (slug, name, pref_slug, kind, official, uni_page, trait, [faculties])
# --------------------------------------------------------------------------- #
MAJOR: list[tuple] = [
    ("todai", "東京大学", "tokyo", "国立", "https://www.u-tokyo.ac.jp/", "todai",
     "東京大学は東京都文京区の本郷キャンパスを中心に10学部を構える国立大学です。"
     "前期課程（教養学部）で2年間幅広く学んでから専門へ進み、二次試験は国語・数学・英語・地史・理科の記述式を組み合わせます。",
     ["法学部", "経済学部", "文学部", "教育学部", "教養学部", "理学部", "工学部", "農学部", "医学部", "薬学部"]),
    ("kyodai", "京都大学", "kyoto", "国立", "https://www.kyoto-u.ac.jp/", "kyodai",
     "京都大学は京都府京都市左京区の吉田キャンパスを中心に10学部を構える国立大学です。"
     "「自由の学風」を掲げ、二次試験は記述式の比重が大きく、学科ごとに配点が定められています。",
     ["法学部", "経済学部", "文学部", "教育学部", "総合人間学部", "理学部", "工学部", "農学部", "薬学部", "医学部"]),
    ("hokudai", "北海道大学", "hokkaido", "国立", "https://www.hokudai.ac.jp/", "hokudai",
     "北海道大学は北海道札幌市北区の札幌キャンパスに12学部を構える国立大学です。"
     "広大な敷地に文系・理系・農学・水産・獣医の学部が集まり、共通テストと二次の配点が学部ごとに分かれます。",
     ["文学部", "教育学部", "法学部", "経済学部", "理学部", "医学部", "歯学部", "薬学部", "工学部", "農学部", "獣医学部", "水産学部"]),
    ("tohoku", "東北大学", "miyagi", "国立", "https://www.tohoku.ac.jp/", "tohoku",
     "東北大学は宮城県仙台市青葉区の川内・片平キャンパスに10学部を構える国立大学です。"
     "「研究第一」を掲げ、二次試験は記述式が中心で、学部ごとに科目と配点が定められています。",
     ["文学部", "教育学部", "法学部", "経済学部", "理学部", "医学部", "歯学部", "薬学部", "工学部", "農学部"]),
    ("nagoya", "名古屋大学", "aichi", "国立", "https://www.nagoya-u.ac.jp/", "nagoya",
     "名古屋大学は愛知県名古屋市千種区の東山キャンパスを中心に9学部を構える国立大学です。"
     "「自由闊達」の学風のもと、共通テストと二次試験の合算で判定し、理科は2科目を課す学部が多くあります。",
     ["文学部", "教育学部", "法学部", "経済学部", "理学部", "医学部", "工学部", "農学部", "情報学部"]),
    ("osaka", "大阪大学", "osaka-fu", "国立", "https://www.osaka-u.ac.jp/", "osaka",
     "大阪大学は大阪府吹田市・豊中市・箕面市にキャンパスを構える国立大学で、11学部を展開します。"
     "「地域に開かれた大学」として知られ、二次試験の記述式と英語の配点が合否を分けます。",
     ["文学部", "人間科学部", "外国語学部", "法学部", "経済学部", "理学部", "医学部", "歯学部", "薬学部", "工学部", "基礎工学部"]),
    ("kyushu", "九州大学", "fukuoka", "国立", "https://www.kyushu-u.ac.jp/", "kyushu",
     "九州大学は福岡県福岡市西区の伊都キャンパスを中心に12学部を構える国立大学です。"
     "「研究第一主義」を掲げ、二次試験の記述式と後期日程の小論文・面接が特徴です。",
     ["文学部", "教育学部", "法学部", "経済学部", "共創学部", "理学部", "医学部", "歯学部", "薬学部", "工学部", "農学部", "芸術工学部"]),
    ("meiji", "明治大学", "tokyo", "私立", "https://www.meiji.ac.jp/", "meiji",
     "明治大学は東京都千代田区・中野区・杉並区にキャンパスを構える私立大学です。"
     "10学部を展開し、学部別・全学部統一・共通テスト利用の方式が並びます。",
     ["法学部", "商学部", "政治経済学部", "文学部", "理工学部", "農学部", "経営学部", "国際日本学部", "総合数理学部", "情報コミュニケーション学部"]),
    ("aoyama-gakuin", "青山学院大学", "tokyo", "私立", "https://www.aoyama.ac.jp/", "aoyama-gakuin",
     "青山学院大学は東京都渋谷区・相模原市にキャンパスを構える私立大学です。"
     "11学部を展開し、個別A・B・C方式と全学部日程・共通テスト利用が並びます。",
     ["文学部", "教育人間科学部", "経済学部", "法学部", "経営学部", "国際政治経済学部", "総合文化政策学部", "社会情報学部", "地球社会共生学部", "コミュニティ人間科学部", "理工学部"]),
    ("rikkyo", "立教大学", "tokyo", "私立", "https://www.rikkyo.ac.jp/", "rikkyo",
     "立教大学は東京都豊島区・埼玉県新座市にキャンパスを構える私立大学です。"
     "11学部を展開し、英語資格の換算や独自の入試方式を設けています。",
     ["文学部", "法学部", "経済学部", "経営学部", "社会学部", "理学部", "観光学部", "コミュニティ福祉学部", "異文化コミュニケーション学部", "現代心理学部", "スポーツウエルネス学部"]),
    ("chuo", "中央大学", "tokyo", "私立", "https://www.chuo-u.ac.jp/", "chuo",
     "中央大学は東京都文京区・八王子市にキャンパスを構える私立大学です。"
     "8学部を展開し、法学部は4教科型・3教科型・共通テスト併用型を設けています。",
     ["法学部", "経済学部", "商学部", "文学部", "総合政策学部", "国際経営学部", "国際情報学部", "理工学部"]),
    ("hosei", "法政大学", "tokyo", "私立", "https://www.hosei.ac.jp/", "hosei",
     "法政大学は東京都千代田区・町田市・小金井市にキャンパスを構える私立大学です。"
     "法学部・文学部・経済学部・経営学部など多数の学部を展開し、T日程・A方式・共通テスト利用など多彩な方式があります。",
     ["法学部", "経営学部", "経済学部", "文学部", "社会学部", "国際文化学部", "人間環境学部", "キャリアデザイン学部", "情報科学部", "デザイン工学部", "理工学部", "生命科学部", "現代福祉学部", "スポーツ健康学部"]),
    ("gakushuin", "学習院大学", "tokyo", "私立", "https://www.gakushuin.ac.jp/", "gakushuin",
     "学習院大学は東京都豊島区の目白キャンパスに学部を構える私立大学です。"
     "文学部・教育学部・法学部・経済学部・理学部・国際社会科学部の6学部を展開します。",
     ["文学部", "教育学部", "法学部", "経済学部", "理学部", "国際社会科学部"]),
    ("seikei", "成蹊大学", "tokyo", "私立", "https://www.seikei.ac.jp/", "seikei",
     "成蹊大学は東京都武蔵野市の吉祥寺キャンパスに学部を構える私立大学です。"
     "法学部・経済学部・経営学部・文学部・理工学部の5学部を展開します。",
     ["法学部", "経済学部", "経営学部", "文学部", "理工学部"]),
    ("seijo", "成城大学", "tokyo", "私立", "https://www.seijo.ac.jp/", "seijo",
     "成城大学は東京都世田谷区の成城キャンパスに学部を構える私立大学です。"
     "経済学部・文芸学部・法学部・社会イノベーション学部・国際文理学部の5学部を展開します。",
     ["経済学部", "文芸学部", "法学部", "社会イノベーション学部", "国際文理学部"]),
    ("meiji-gakuin", "明治学院大学", "tokyo", "私立", "https://www.meijigakuin.ac.jp/", "meiji-gakuin",
     "明治学院大学は東京都港区・横浜市のキャンパスに学部を構える私立大学です。"
     "文学部・経済学部・社会学部・法学部・国際学部・心理学部の6学部を展開します。",
     ["文学部", "経済学部", "社会学部", "法学部", "国際学部", "心理学部"]),
    ("dokkyo", "獨協大学", "saitama-ken", "私立", "https://www.dokkyo.ac.jp/", "dokkyo",
     "獨協大学は埼玉県草加市のキャンパスに学部を構える私立大学です。"
     "外国語学部・国際教養学部・経済学部・法学部の4学部を展開します。",
     ["外国語学部", "国際教養学部", "経済学部", "法学部"]),
    ("musashi", "武蔵大学", "tokyo", "私立", "https://www.musashi.ac.jp/", "musashi",
     "武蔵大学は東京都練馬区の江古田キャンパスに学部を構える私立大学です。"
     "経済学部・人文学部・社会学部・国際教養学部の4学部を展開します。",
     ["経済学部", "人文学部", "社会学部", "国際教養学部"]),
    ("nihon", "日本大学", "tokyo", "私立", "https://www.nihon-u.ac.jp/", "nihon",
     "日本大学は東京都千代田区に本部を置き、全国にキャンパスを持つ総合大学です。"
     "法学部・文理学部・経済学部・商学部・芸術学部・理工学部・医学部・歯学部など多くの学部を展開します。",
     ["法学部", "文理学部", "経済学部", "商学部", "芸術学部", "国際関係学部", "理工学部", "生産工学部", "工学部", "生物資源科学部", "薬学部", "スポーツ科学部", "危機管理学部", "保健医療学部", "医学部"]),
    ("toyo", "東洋大学", "tokyo", "私立", "https://www.toyo.ac.jp/", "toyo",
     "東洋大学は東京都文京区に本部を置き、埼玉県川越市などにキャンパスを持つ私立大学です。"
     "文学部・経済学部・経営学部・法学部・社会学部・理工学部など幅広い学部を展開します。",
     ["文学部", "経済学部", "経営学部", "法学部", "社会学部", "理工学部", "国際学部", "情報連携学部", "健康スポーツ科学部", "食環境科学部", "総合情報学部", "生命科学部"]),
    ("komazawa", "駒澤大学", "tokyo", "私立", "https://www.komazawa-u.ac.jp/", "komazawa",
     "駒澤大学は東京都世田谷区の駒沢キャンパスに学部を構える私立大学です。"
     "仏教学部・文学部・経済学部・法学部・経営学部・医療健康科学部・グローバル・メディア・スタディーズ学部の7学部を展開します。",
     ["仏教学部", "文学部", "経済学部", "法学部", "経営学部", "医療健康科学部", "グローバル・メディア・スタディーズ学部"]),
    ("senshu", "専修大学", "kanagawa", "私立", "https://www.senshu-u.ac.jp/", "senshu",
     "専修大学は東京都千代田区と神奈川県川崎市にキャンパスを構える私立大学です。"
     "経済学部・法学部・経営学部・商学部・文学部・人間科学部・国際コミュニケーション学部・ネットワーク情報学部の8学部を展開します。",
     ["経済学部", "法学部", "経営学部", "商学部", "文学部", "人間科学部", "国際コミュニケーション学部", "ネットワーク情報学部"]),
    ("kansai", "関西大学", "osaka-fu", "私立", "https://www.kansai-u.ac.jp/", "kansai",
     "関西大学は大阪府吹田市の千里山キャンパスを中心に13学部を構える私立大学です。"
     "全学日程1・全学日程2・学部独自日程と、英語の配点が異なる方式が並びます。",
     ["法学部", "文学部", "経済学部", "商学部", "社会学部", "政策創造学部", "外国語学部", "人間健康学部", "システム理工学部", "環境都市工学部", "化学生命工学部", "総合情報学部", "社会安全学部"]),
    ("kwansei-gakuin", "関西学院大学", "hyogo", "私立", "https://www.kwansei.ac.jp/", "kwansei-gakuin",
     "関西学院大学は兵庫県西宮市に本部を置き、神戸市や大阪市にもキャンパスを持つ私立大学です。"
     "14学部を展開し、全学部日程・学部個別日程・共通テスト利用が並びます。",
     ["神学部", "文学部", "人間福祉学部", "国際学部", "教育学部", "法学部", "経済学部", "商学部", "社会学部", "理学部", "工学部", "生命環境学部", "建築学部", "総合政策学部"]),
    ("doshisha", "同志社大学", "kyoto", "私立", "https://www.doshisha.ac.jp/", "doshisha",
     "同志社大学は京都府京都市上京区・京田辺市にキャンパスを構える私立大学です。"
     "14学部を展開し、全学部日程・学部個別日程・共通テスト利用が並びます。",
     ["神学部", "文学部", "社会学部", "法学部", "経済学部", "商学部", "政策学部", "文化情報学部", "理工学部", "生命医科学部", "スポーツ健康科学部", "心理学部", "グローバル・コミュニケーション学部", "グローバル地域文化学部"]),
    ("ritsumeikan", "立命館大学", "kyoto", "私立", "https://www.ritsumei.ac.jp/", "ritsumeikan",
     "立命館大学は京都府京都市中京区の衣笠キャンパスを中心に15学部を構える私立大学です。"
     "全学統一方式・学部個別日程・共通テスト利用が並び、学部ごとに科目が異なります。",
     ["法学部", "文学部", "経済学部", "経営学部", "産業社会学部", "国際関係学部", "政策科学部", "総合心理学部", "映像学部", "理工学部", "情報理工学部", "薬学部", "生命科学部", "食マネジメント学部", "グローバル教養学部"]),
]

# 追加の主要国公立大学（第82弾・第2ウェーブ）: 既存の大学単独ページがあるが、
# 学部別ページが無かった大学。主要学部に絞る。
MAJOR_EXTRA: list[tuple] = [
    ("chiba", "千葉大学", "chiba-ken", "国立", "https://www.chiba-u.ac.jp/", "chiba",
     "千葉大学は千葉県千葉市稲毛区の西千葉キャンパスを中心に10学部を構える国立大学です。"
     "共通テストと二次の配点が学部ごとに分かれ、医学部・薬学部・看護学部まで備えた総合大学です。",
     ["文学部", "法政経学部", "教育学部", "理学部", "工学部", "園芸学部", "看護学部"]),
    ("yokohama-kokuritsu", "横浜国立大学", "kanagawa", "国立", "https://www.ynu.ac.jp/", "yokohama-kokuritsu",
     "横浜国立大学は神奈川県横浜市保土ケ谷区の常盤台キャンパスに5学部を構える国立大学です。"
     "教育・経済・経営・理工・都市科学の5学部で、二次試験の記述と英語の配点が合否を分けます。",
     ["教育学部", "経済学部", "経営学部", "理工学部", "都市科学部"]),
    ("tsukuba", "筑波大学", "ibaraki", "国立", "https://www.tsukuba.ac.jp/", "tsukuba",
     "筑波大学は茨城県つくば市の筑波キャンパスに学群・学類制を採る国立大学です。"
     "学群ごとに共通テストと個別試験の配点が定められ、志望する学類の募集要項を確認する必要があります。",
     ["人文・文化学群", "社会・国際学群", "人間学群", "生命環境学群", "理工学群", "情報学群", "芸術専門学群"]),
    ("tokyo-toritsu", "東京都立大学", "tokyo", "公立", "https://www.tmu.ac.jp/", "tokyo-toritsu",
     "東京都立大学は東京都八王子市の南大沢キャンパスを中心に7学部を構える公立大学です。"
     "共通テストと二次試験の組み合わせに加え、学部によっては小論文や外部英語検定を利用します。",
     ["人文社会学部", "法学部", "経済経営学部", "理学部", "都市環境学部", "システムデザイン学部", "健康福祉学部"]),
    ("saitama", "埼玉大学", "saitama-ken", "国立", "https://www.saitama-u.ac.jp/", "saitama",
     "埼玉大学は埼玉県さいたま市桜区のキャンパスに5学部を構える国立大学です。"
     "教養・経済・教育・理・工の5学部で、共通テストと二次の配点比率は学部ごとに異なります。",
     ["教養学部", "経済学部", "教育学部", "理学部", "工学部"]),
    ("hitotsubashi", "一橋大学", "tokyo", "国立", "https://www.hit-u.ac.jp/", "hitotsubashi",
     "一橋大学は東京都国立市に本部を置く国立大学で、商・経済・法・社会の4学部を構えます。"
     "二次試験は記述式中心で、英語・数学・国語・地歴の配点が大きくなります。",
     ["商学部", "経済学部", "法学部", "社会学部"]),
    ("tokyo-gaigo", "東京外国語大学", "tokyo", "国立", "https://www.tufs.ac.jp/", "tokyo-gaigo",
     "東京外国語大学は東京都府中市の府中キャンパスに3学部を構える国立大学です。"
     "外国語の運用能力と地域研究を学び、二次試験の外国語と小論文・面接が特徴です。",
     ["外国語学部", "国際社会学部", "国際日本学部"]),
    ("tokyo-gakugei", "東京学芸大学", "tokyo", "国立", "https://www.u-gakugei.ac.jp/", "tokyo-gakugei",
     "東京学芸大学は東京都小金井市のキャンパスに教育学部を構える国立大学です。"
     "教員養成を軸に、共通テストと二次の小論文・面接・実技を組み合わせて選抜します。",
     ["教育学部"]),
    ("ochanomizu", "お茶の水女子大学", "tokyo", "国立", "https://www.ocha.ac.jp/", "ochanomizu",
     "お茶の水女子大学は東京都文京区の大塚キャンパスに3学部を構える国立女子大学です。"
     "文教育・理・生活科学の3学部で、共通テストと二次の記述式試験を組み合わせます。",
     ["文教育学部", "理学部", "生活科学部", "共創工学部"]),
    ("tokyo-kagaku", "東京科学大学", "tokyo", "国立", "https://www.isct.ac.jp/", "tokyo-kagaku",
     "東京科学大学は東京工業大学と東京医科歯科大学が統合して2024年に発足した国立大学です。"
     "理・工・生命・環境社会の学院と医歯学系があり、2027年度の募集要項で方式を確認します。",
     ["理学院", "工学院", "物質理工学院", "情報理工学院", "生命理工学院", "環境・社会理工学院"]),
    ("osaka-kouritsu", "大阪公立大学", "osaka-fu", "公立", "https://www.omu.ac.jp/", "osaka-kouritsu",
     "大阪公立大学は大阪府大阪市にキャンパスを構える公立大学で、文学部・法学部・経済学部・商学部など12学部を展開します。"
     "共通テストと二次の配点が学部ごとに分かれています。",
     ["文学部", "法学部", "経済学部", "商学部", "理学部", "工学部", "農学部", "看護学部", "現代システム科学域"]),
    ("kanazawa-daigaku", "金沢大学", "ishikawa", "国立", "https://www.kanazawa-u.ac.jp/", "kanazawa-daigaku",
     "金沢大学は石川県金沢市の角間キャンパスに学域を構える国立大学です。"
     "人間社会学域・理工学域・医薬保健学域・融合学域の学域制で、共通テストと二次の配点が学域ごとに異なります。",
     ["人間社会学域", "理工学域", "融合学域"]),
    ("hiroshima-daigaku", "広島大学", "hiroshima", "国立", "https://www.hiroshima-u.ac.jp/", "hiroshima-daigaku",
     "広島大学は広島県東広島市の東広島キャンパスを中心に12学部を構える国立大学です。"
     "総合科学部から医学部・歯学部・薬学部まで備え、共通テストと二次の記述式で選抜します。",
     ["総合科学部", "文学部", "教育学部", "法学部", "経済学部", "工学部", "情報科学部", "生物生産学部", "医学部"]),
    ("okayama-daigaku", "岡山大学", "okayama", "国立", "https://www.okayama-u.ac.jp/", "okayama-daigaku",
     "岡山大学は岡山県岡山市北区の津島キャンパスを中心に10学部を構える国立大学です。"
     "文学部から医学部・歯学部・薬学部・農学部まで備え、二次試験は記述式が中心です。",
     ["文学部", "教育学部", "法学部", "経済学部", "理学部", "医学部", "歯学部", "薬学部", "工学部", "農学部"]),
    ("kobe", "神戸大学", "hyogo", "国立", "https://www.kobe-u.ac.jp/", "kobe",
     "神戸大学は兵庫県神戸市灘区の六甲台キャンパスを中心に10学部を構える国立大学です。"
     "文学部・法学部・経済学部・経営学部・理学部・工学部・農学部などのほか、海洋政策科学部を備えます。",
     ["文学部", "国際人間科学部", "法学部", "経済学部", "経営学部", "理学部", "工学部", "農学部", "海洋政策科学部"]),
    ("nagoya-kogyo", "名古屋工業大学", "aichi", "国立", "https://www.nitech.ac.jp/", "nagoya-kogyo",
     "名古屋工業大学は愛知県名古屋市昭和区のキャンパスに工学部を構える国立大学です。"
     "共通テストと二次の数学・理科の配点が大きく、工学分野を幅広く学びます。",
     ["工学部"]),
    ("toyohashi-gijutsu", "豊橋技術科学大学", "aichi", "国立", "https://www.tut.ac.jp/", "toyohashi-gijutsu",
     "豊橋技術科学大学は愛知県豊橋市のキャンパスに工学部を構える国立大学です。"
     "高等専門学校からの編入枠が知られ、共通テストと二次の数学・理科で選抜します。",
     ["工学部"]),
    ("aichi-kyoiku", "愛知教育大学", "aichi", "国立", "https://www.aichi-edu.ac.jp/", "aichi-kyoiku",
     "愛知教育大学は愛知県刈谷市のキャンパスに教育学部を構える国立大学です。"
     "共通テストと二次の小論文・面接・実技を組み合わせ、教員養成を軸に選抜します。",
     ["教育学部"]),
    ("osaka-kyoiku", "大阪教育大学", "osaka-fu", "国立", "https://osaka-kyoiku.ac.jp/", "osaka-kyoiku",
     "大阪教育大学は大阪府柏原市の柏原キャンパスに教育学部を構える国立大学です。"
     "共通テストと二次の小論文・面接・実技を組み合わせ、教育系の科目を学びます。",
     ["教育学部"]),
    ("hyogo-kyoiku", "兵庫教育大学", "hyogo", "国立", "https://www.hyogo-u.ac.jp/", "hyogo-kyoiku",
     "兵庫教育大学は兵庫県加東市のキャンパスに学校教育学部を構える国立大学です。"
     "教員養成を軸に、共通テストと二次の小論文・面接・実技で選抜します。",
     ["学校教育学部"]),
    ("miyagi-kyoiku", "宮城教育大学", "miyagi", "国立", "https://www.miyakyo-u.ac.jp/", "miyagi-kyoiku",
     "宮城教育大学は宮城県仙台市青葉区のキャンパスに教育学部を構える国立大学です。"
     "教員養成を軸に、共通テストと二次の小論文・面接・実技で選抜します。",
     ["教育学部"]),
    ("hokkaido-kyoiku", "北海道教育大学", "hokkaido", "国立", "https://www.hokkyodai.ac.jp/", "hokkaido-kyoiku",
     "北海道教育大学は北海道の各校（札幌・函館・旭川・釧路・岩見沢）にキャンパスを置く国立大学です。"
     "教育学部の中でも地域・専攻ごとに科目が分かれ、共通テストと二次で選抜します。",
     ["教育学部"]),
    ("fukuoka-kyoiku", "福岡教育大学", "fukuoka", "国立", "https://www.fukuoka-edu.ac.jp/", "fukuoka-kyoiku",
     "福岡教育大学は福岡県宗像市のキャンパスに教育学部を構える国立大学です。"
     "教員養成を軸に、共通テストと二次の小論文・面接・実技で選抜します。",
     ["教育学部"]),
    ("shimonoseki-shiritsu", "下関市立大学", "yamaguchi", "公立", "https://www.shimonoseki-cu.ac.jp/", "shimonoseki-shiritsu",
     "下関市立大学は山口県下関市のキャンパスに経済学部などを構える公立大学です。"
     "経済・国際商の分野を学び、共通テストと個別試験を組み合わせて選抜します。",
     ["経済学部", "国際商学部"]),
]

# UNIS のうち主要私大（成成明学獨國武・主要私大）も学部展開の対象に含める
UNIS_PRIVATE_EXTRA = {"kokugakuin", "nanzan", "meijo", "fukuoka-daigaku", "seinan-gakuin"}

# 地方国公立で「主要学部」として優先して拾う系統（この順）
LOCAL_PRIORITY = ["igaku", "kougaku", "keizai", "shogaku", "kyoiku", "bungaku", "nougaku",
                  "rigaku", "kango", "joho", "shakai", "kokusai", "fukushi", "sports",
                  "geijutsu", "shika", "yakugaku", "jui", "suisangaku", "kyoyo", "other"]
LOCAL_MAX = 5

DUP_MAP = {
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


def build_plan():
    """Returns dict slug->entry with faculty list."""
    unis: dict[str, dict] = {}
    for slug, name, pref, kind, official, uni_page, trait, facs in MAJOR + MAJOR_EXTRA:
        unis[slug] = dict(slug=slug, name=name, pref=pref, kind=kind, official=official,
                          uni_page=uni_page, trait=trait, faculties=list(facs), local=False)
    # 國學院大（UNIS）は 成成明学獨國武 グループの一員
    for u in U.UNIS:
        slug, name, pref, kind, facs, trait, official = u
        if slug in unis:
            continue
        uni_page = DUP_MAP.get(slug, slug)
        if slug in UNIS_PRIVATE_EXTRA:
            unis[slug] = dict(slug=slug, name=name, pref=pref, kind=kind, official=official,
                              uni_page=uni_page, trait=trait, faculties=list(facs), local=False)
        else:
            unis[slug] = dict(slug=slug, name=name, pref=pref, kind=kind, official=official,
                              uni_page=uni_page, trait=trait, faculties=list(facs), local=True)
    # 地方国公立: 主要学部を LOCAL_MAX 件まで
    for slug, u in unis.items():
        if not u["local"]:
            continue
        picked = []
        seen_fields: set[str] = set()
        # 医学部を最優先で1件
        for fac in u["faculties"]:
            info = FAC_MAP.get(fac)
            if not info:
                continue
            if info[1] == "igaku" and "igaku" not in seen_fields:
                picked.append(fac)
                seen_fields.add("igaku")
        for pri in LOCAL_PRIORITY:
            if pri == "igaku" or len(picked) >= LOCAL_MAX:
                continue
            for fac in u["faculties"]:
                info = FAC_MAP.get(fac)
                if not info:
                    continue
                if info[1] == pri and fac not in picked:
                    picked.append(fac)
                    break
        # 残りを学部順で埋める（上限まで）
        for fac in u["faculties"]:
            if len(picked) >= LOCAL_MAX:
                break
            if fac not in picked and fac in FAC_MAP:
                picked.append(fac)
        u["picked"] = picked
    return unis


if __name__ == "__main__":
    unis = build_plan()
    total = 0
    from pathlib import Path
    pub = ROOT / "public" / "specialty"
    existing = {d.name for d in pub.iterdir() if d.is_dir()}
    for slug, u in unis.items():
        facs = u.get("picked", u["faculties"])
        new = []
        for fac in facs:
            info = FAC_MAP.get(fac)
            if not info:
                print("NOMAP", slug, fac)
                continue
            fs = f"{slug}-{info[0]}"
            if fs in existing:
                continue
            new.append((fac, fs, info[1]))
        total += len(new)
        print(slug, u["name"], u["kind"], len(new), [n[0] for n in new])
    print("TOTAL", total)
