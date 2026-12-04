#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r110（2026-12-04）検索起点の運用法 第1弾:
「実際に調べられている言葉」から、受けページのなかった3テーマの学習ガイドを生成する。

    python3 tools/r110_search_first.py            # 生成（既存ファイルは上書き）
    python3 tools/r110_search_first.py --check    # 生成せず、題名・説明文だけ点検

追加する記事（いずれも query-universe 未収録または受けページなしを確認済み）:

* /study-guides/juku-itsukara-daigaku/  「大学受験 塾 いつから」（テーマ1 大学受験）
* /study-guides/kounin-daigaku-juken/    「高認 大学受験 塾」（テーマ4 不登校・通信制。CSVに高認系クエリ自体が0件だった）
* /study-guides/kyotsu-juku-hitsuyo/     「共通テスト 塾 必要」（テーマ3 共通テスト。CSVに共通テスト×塾のクエリが0件だった）

制作の型（method-search-first-2026-12-04.md 手順3）:
タイトル・H1に検索語を原形で入れる／H2直下に結論文（Answer Island）／冒頭で検索者の状況を言語化／
代表が一人で担当する旨／料金の具体額は本文に1回だけ（/pricing/ 正本）／
末尾は悩み→対策→専門ページか簡易AI診断への3段リンク／LINE CTA必須。
数値は検証できるものだけを使う（開始時期は「目安」と明記し、統計の断定はしない）。

生成後は tools/related_links_r31.py・tools/guides_itemlist_r31.py・tools/ga4_r28.py・
tools/line_cro_r28.py・tools/seo_deep_fix_r32.py・tools/faq_schema_r28.py・
tools/md_export_r26.py・build.py --check を通すこと。
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import site_entity_r24 as E  # noqa: E402

SITE = E.SITE
TEMPLATE = PUBLIC / "study-guides/kyotsu-6weeks-student/index.html"
TODAY = date(2026, 12, 4).isoformat()
OA_BASE = "https://line.me/R/oaMessage/%40670gzfpd/?"


def entity_nodes() -> dict[str, dict]:
    raw = (PUBLIC / "index.html").read_text(encoding="utf-8")
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S):
        data = json.loads(block)
        found = {}
        for node in data.get("@graph", []):
            if node.get("@type") in ("WebSite", "EducationalOrganization", "Person"):
                found[node["@type"]] = node
        if len(found) == 3:
            return found
    raise SystemExit("トップページから共通ノードを読めませんでした")


NODES = entity_nodes()
DNC = ("https://www.dnc.ac.jp/kyotsu/", "大学入試センター 大学入学共通テスト")

ARTICLES = [
    # =================================================================== #
    {
        "slug": "juku-itsukara-daigaku",
        "short": "大学受験の塾はいつから",
        "title": "大学受験の塾はいつから？学年別の目安と遅れた場合の進め方｜黒田塾",
        "h1": "大学受験の塾はいつから通うべきか",
        "description": (
            "大学受験の塾にいつから通うべきか、志望校と学年ごとの目安を整理します。高2の夏〜秋が基準になる理由、"
            "高3から始める場合の進め方、部活引退後や推薦を使う場合の前倒しの考え方までまとめました。"
        ),
        "keywords": "大学受験 塾 いつから,塾 いつから 大学受験,高3 塾 今から,高2 塾 始める時期",
        "intro": (
            "「周りはもう塾に通っているのに、自分はまだ何もしていない」——この焦りを感じて検索している人は、"
            "決して出遅れているわけではありません。大学受験の塾を始める時期は、志望校と今の学力の差で決まります。"
            "この記事では、学年ごとの目安と、遅いと感じた場合に何から始めるかを順に整理します。"
        ),
        "summary": [
            "基準は「高2の夏〜秋」。志望校が難関なほど、現状と目標の差が大きいほど前倒しする",
            "高3からでも間に合う進め方はある。ただし科目を絞り、基礎固めを最初の数か月に集中させる",
            "推薦を使う場合は評定が高校入学直後から始まるため、高1からが前提になる",
        ],
        "cta_msg": "塾を始める時期について相談したいです。学年・志望校・いまの成績を送るので、始める時期と最初の進め方を相談したいです。",
        "cta_h2": "始める時期は、今の位置から一緒に決めます",
        "cta_p": (
            "黒田塾は、代表の黒田清友が一人で担当するオンラインの個別指導です。無料の受験戦略診断（30分・オンライン）では、"
            "学年・志望校・現在の成績から、塾を始める時期と最初に取り組む科目を整理します。"
            "相談だけでも歓迎です。無理な勧誘はいたしません。"
        ),
        "sections": [
            {
                "h2": "結論：基準は高2の夏〜秋、条件で前後させる",
                "paras": [
                    "大学受験の塾を始める時期の基準は「高2の夏〜秋」で、志望校の難しさと現在の学力との差が大きいほど前倒しするのが結論です。",
                    "高2の夏〜秋は、受験本番まで1年半ほど残る時期です。英語・数学の基礎固めから過去問演習までを無理なく並べられるため、多くの受験生がこの時期を起点に計画を立てます。逆に、難関国公立や医学部のように科目数が多く記述の比重が高い志望校では、高1〜高2の春に始めても早すぎません。",
                    "ただし、これは「この時期に始めなければ失敗する」という話ではありません。開始時期の目安は、あくまで残り期間で何ができるかを逆算するための物差しです。今の時期がどこであっても、残り期間に合わせた進め方に組み替えれば対応できます。",
                ],
                "table": {
                    "caption": "志望校タイプ別の開始時期の目安（一般的な目安であり、個人の状況で前後します）",
                    "head": ["志望校タイプ", "開始時期の目安", "理由"],
                    "rows": [
                        ["難関国公立・医学部", "高1〜高2の春", "科目数が多く、記述対策と演習量の確保に時間がかかるため"],
                        ["難関私大（早慶など）", "高2の春〜夏", "3科目を高い完成度に仕上げる期間を確保するため"],
                        ["中堅国公立・中堅私大", "高2の夏〜秋", "基礎固めから過去問演習までを無理なく並べられるため"],
                        ["共通テスト利用・一般私大", "高2の秋〜高3の春", "主要科目に絞って効率的に進められるため"],
                        ["総合型・学校推薦型選抜", "高1（評定は入学直後から）", "評定平均と活動実績は早く始めるほど積み上がるため"],
                    ],
                },
            },
            {
                "h2": "高3から始める場合は、科目を絞って基礎を先に固める",
                "paras": [
                    "高3から塾を始める場合は、科目を絞り、最初の数か月で基礎を一気に固めてから演習へ移る進め方が結論です。",
                    "高3の春は現役生の入塾が集中する時期でもあり、決して珍しいスタートではありません。リスクは時期そのものではなく、基礎が不足したまま応用演習に入ってしまうことです。主要科目（英語・数学など配点と積み上げの比重が高い科目）を先に固め、理科・社会のような暗記中心の科目は後半に比重を移すと、残り期間を使い切れます。",
                    "夏以降に始める場合は、志望校の出題形式に直結する対策へ早く接続することが大切です。具体的な進め方は「今からでも間に合う大学受験の進め方」と「高3の秋からでも間に合う進め方」で学年・時期別に整理しています。",
                ],
                "cta": "高3から始める進め方を、志望校と現在の成績から一緒に組み立てます。",
            },
            {
                "h2": "部活引退後から始める場合は、引退前から英語・数学だけでも触れておく",
                "paras": [
                    "部活の引退後に始める場合は、引退前から英語・数学の基礎だけでも少しずつ触れておくと、引退後の立ち上がりが大きく変わります。",
                    "多くの運動部は高3の春〜夏に引退します。引退後にゼロから始めると、基礎固めと演習の両方を短期間に詰め込むことになります。部活が忙しい時期でも、オンラインで週に数回、短時間でも英語・数学に触れる形なら両立しやすく、引退直後は基礎の総点検から短期集中で演習へ移れます。",
                ],
            },
            {
                "h2": "推薦を使う場合は、高1からが前提になる",
                "paras": [
                    "総合型選抜・学校推薦型選抜を使う場合は、評定平均が高校1年の成績から積み上がるため、対策の開始は高1からが前提になります。",
                    "評定平均は後の学年だけで取り返すのが難しい指標です。また、志望理由書・小論文・面接の準備は出願の数か月前から逆算して進める必要があります。一般選抜と推薦を併用する場合も、推薦の準備が一般の勉強を圧迫しないよう、早めに全体像を並べておくことが大切です。",
                ],
            },
            {
                "h2": "塾を使わず独学で進める場合の条件",
                "paras": [
                    "独学で進められるのは、自分で計画を立てて守れること、弱点を自分で見つけて直せることの2点がそろっている場合に限ります。",
                    "どちらかが欠けていると、勉強時間のわりに得点が伸びない状態が続きやすくなります。その場合は、塾に全科目を任せるのではなく、計画の設計と進み具合の確認だけを外部に置く形でも十分に意味があります。独学の進め方そのものは「独学の進め方」のガイドで整理しています。",
                ],
            },
            {
                "h2": "黒田塾で始める場合の形",
                "paras": [
                    "黒田塾はオンライン専業の個別指導で、代表の黒田清友が一人で全員の指導と面談を担当します。",
                    "始める時期が遅い場合ほど、科目と単元を絞った設計が必要です。黒田塾では最初の診断で現在の到達度と志望校の形式を並べ、残り期間で優先する順番を決めてから進めます。継続受講の料金は面談＋授業（週1回・月4セット）で月額54,990円（税込）など、プランの詳細は料金ページが正本です。入塾金はいただいていません。",
                    "「始めるのが遅いかもしれない」という相談こそ、早めに状況を送ってもらえると、残り期間の選択肢を多く残せます。",
                ],
            },
        ],
        "faq": [
            ("大学受験の塾は高3からでは遅いですか？",
             "一概に遅いとは言えません。準備期間が短いぶん、科目を絞って基礎を先に固め、早めに演習へ移る計画が前提になります。難関大を目指す場合や基礎に不安が大きい場合は、早い開始ほど有利です。"),
            ("一番多い入塾の時期はいつですか？",
             "一般的には高2の夏〜秋と、高3の春に集中すると言われます。ただし最適な時期は志望校と現在の学力の差で変わるため、学年だけで判断しないことが大切です。"),
            ("部活を引退してからでも間に合いますか？",
             "間に合う進め方はあります。引退前から英語・数学の基礎に少しでも触れておくと、引退後の集中期間を演習に使えます。引退直後は基礎の総点検から始めるのが安全です。"),
            ("高1から塾に通う必要はありますか？",
             "一般選抜だけを考えるなら必須ではありません。ただし推薦を使う場合は評定が入学直後から始まるため、高1の定期テスト対策がそのまま推薦対策になります。"),
        ],
        "related": [
            ("/study-guides/ima-kara-maniau/", "今からでも間に合う大学受験の進め方"),
            ("/study-guides/kou3-aki-maniau/", "高3の秋からでも間に合う進め方"),
            ("/specialty/kou1-kou2/", "高1・高2の専門対策"),
            ("/specialty/suisen/", "学校推薦型選抜の専門対策"),
            ("/study-guides/dokugaku-susumekata/", "独学の進め方"),
            ("/specialty/bukatsu-intai/", "部活引退後の専門対策"),
        ],
    },
    # =================================================================== #
    {
        "slug": "kounin-daigaku-juken",
        "short": "高卒認定から大学受験",
        "title": "高卒認定（高認）から大学受験を目指す方法と進め方｜黒田塾",
        "h1": "高卒認定（高認）から大学受験を目指すには",
        "description": (
            "高卒認定（高認）から大学受験を目指す進め方を整理します。試験の仕組みと受験資格、通信制高校との違い、"
            "合格後に受験勉強をどう組み立てるか、学び直しを塾で進める形までまとめました。"
        ),
        "keywords": "高認 大学受験,高卒認定 大学受験 塾,高認 塾,不登校 大学受験",
        "intro": (
            "高校を離れたあと、「大学受験はもう無理かもしれない」と感じて検索している人へ。高卒認定試験（高認）に合格すれば、"
            "高校を卒業していなくても大学の入学試験を受ける資格が得られます。この記事では、高認の仕組みと、"
            "合格後に受験勉強をどう組み立てるかを順に整理します。"
        ),
        "summary": [
            "高認は文部科学省の試験で、合格すると大学の受験資格が得られる。年2回実施、満16歳以上が対象",
            "通信制高校で卒業資格を取る道と、高認で受験資格を取る道は別物。状況に合う方を選ぶ",
            "受験勉強は「戻る単元を絞る」ことから始める。高認の勉強と受験勉強は重なる部分が大きい",
        ],
        "cta_msg": "高卒認定から大学受験について相談したいです。現在の状況と目指したい大学を送るので、進め方を相談したいです。",
        "cta_h2": "高認からの進め方は、現在の状況から一緒に決めます",
        "cta_p": (
            "黒田塾は、代表の黒田清友が一人で担当するオンラインの個別指導です。無料の受験戦略診断（30分・オンライン）では、"
            "高認の取得状況と現在の学力から、受験までの進め方を整理します。"
            "相談だけでも歓迎です。無理な勧誘はいたしません。"
        ),
        "sections": [
            {
                "h2": "結論：高認に合格すれば、大学受験のスタートラインに立てる",
                "paras": [
                    "高卒認定試験（高認）に合格すれば、高校を卒業していなくても大学・短大・専門学校の受験資格が得られることが結論です。",
                    "高認は文部科学省が実施する国家試験です。合格者は高等学校を卒業した者と同等以上の学力があると認定され、大学入試への出願が可能になります。不登校や高校中退を経験していても、この制度を使えば大学進学の道は閉ざされません。",
                    "制度の詳細と最新の日程は、文部科学省の案内と当サイトの用語解説「高卒認定とは」で確認してください。年度によって日程や科目の扱いが変わるため、公式情報が正本です。",
                ],
                "sources_internal": [("/terms/kosotsu-nintei/", "受験用語辞典「高卒認定とは」")],
            },
            {
                "h2": "高認の仕組み：年2回・満16歳以上・科目の免除もある",
                "paras": [
                    "高認は年2回（例年、第1回が8月、第2回が11月）実施され、満16歳以上であれば受験できます。",
                    "試験は国語・数学・英語などの必須科目と、地理歴史・公民・理科の選択科目で構成され、合格に必要な科目数は選択の組み合わせで変わります。高校で修得した単位がある場合は、その分の科目が免除される制度もあります。高校に在籍しながら受験することも可能で、在籍校の単位と組み合わせて合格を目指す人もいます。",
                    "1回で全科目に合格する必要はなく、合格した科目は次回以降に持ち越せます。仕事や体調と両立しながら、回を分けて積み上げる進め方ができます。",
                ],
            },
            {
                "h2": "通信制高校と高認、どちらを選ぶか",
                "paras": [
                    "通信制高校で卒業資格を取る道と、高認で受験資格を取る道は目的が違うため、「どちらが上」ではなく状況で選ぶのが結論です。",
                    "通信制高校は、レポート・スクーリング・単位認定試験を積み上げて「高校卒業」の資格を得る道です。卒業までには在籍期間が必要ですが、評定が付くため学校推薦型選抜など評定を使う選抜にも対応しやすくなります。一方、高認は試験合格で受験資格を得る道で、比較的短期間で一般選抜のスタートラインに立てますが、評定は付かないため、評定を前提とする選抜とは相性が分かれます。",
                    "通信制高校の進め方は「通信制高校からの大学受験」、不登校からの全体像は「不登校・通信制からの大学受験対策」で整理しています。",
                ],
            },
            {
                "h2": "合格後の受験勉強は、戻る単元を絞ることから始める",
                "paras": [
                    "高認の取得後に受験勉強を始める場合は、志望校の科目と現在の到達度を並べ、戻る単元を絞ってから順に埋める進め方が結論です。",
                    "高認の試験範囲は高校の基礎範囲と重なるため、高認の勉強はそのまま受験の基礎固めになります。合格後は、志望校の出題形式に合わせた演習へ段階的に移ります。中学・高1の内容に抜けがある場合は、受験用の問題集からではなく、その単元まで戻って短期間で埋める方が結果的に速くなります。",
                    "生活リズムや調子の波がある場合は、調子のよい時間帯に核となる勉強を置くなど、続けられる量の設計が先に必要です。この点は不登校・通信制の対策ページで扱っている考え方と同じです。",
                ],
                "cta": "高認の取得状況と現在の学力を送ってもらえれば、戻る単元と順番を一緒に決めます。",
            },
            {
                "h2": "塾を使う場合の形：1対1で、現在地から設計する",
                "paras": [
                    "高認からの受験で塾を使う場合は、集団の進度に合わせる形ではなく、現在の到達度から1対1で設計する形が合います。",
                    "高認を目指す人の学習位置は一人ひとり大きく異なります。集団授業は「高1の内容が前提」のように進度が固定されるため、前提が欠けていると置いていかれやすくなります。個別指導であれば、高認の科目対策と受験勉強を一つの計画にまとめ、戻る単元と進む単元を分けて進められます。",
                ],
            },
            {
                "h2": "黒田塾で進める場合の形",
                "paras": [
                    "黒田塾はオンライン専業の個別指導で、代表の黒田清友が一人で全員の指導と面談を担当します。",
                    "高認の科目対策から志望校の演習まで、現在の到達度に合わせて計画を組みます。継続受講の料金は面談＋授業（週1回・月4セット）で月額54,990円（税込）など、プランの詳細は料金ページが正本です。入塾金はいただいていません。累計50人以上の指導の中で、不登校・通信制からの受験を含め、学び直しから始める生徒の計画設計を行ってきました。",
                    "高校を離れた期間の長さは、相談の場では問題になりません。今の状況をそのまま送ってください。",
                ],
            },
        ],
        "faq": [
            ("高認に合格すれば、どの大学でも受験できますか？",
             "大学の受験資格としては広く認められますが、出願資格の細部は大学・年度ごとに募集要項で確認が必要です。年齢要件や他の条件が付く場合もあるため、志望校の要項を早めに確認してください。"),
            ("高校に在籍しながら高認を受けることはできますか？",
             "できます。在籍校で修得した単位による科目免除と組み合わせることも可能です。ただし扱いは学校によって異なるため、在籍校への確認もあわせて行ってください。"),
            ("高認と通信制高校はどちらがよいですか？",
             "目的で変わります。評定を使う選抜も視野に入れるなら通信制高校、一般選抜に向けて短期間で受験資格を得たいなら高認が合います。両方を組み合わせる人もいます。"),
            ("勉強から長く離れていても大丈夫ですか？",
             "現在の到達度を確認し、戻る単元を絞って小さく始める設計にすれば進められます。期間の長さよりも、今の位置を正確に知ることが先です。"),
        ],
        "related": [
            ("/specialty/futoukou-tsushin/", "不登校・通信制からの大学受験対策"),
            ("/specialty/tsushin-kou/", "通信制高校からの大学受験"),
            ("/terms/kosotsu-nintei/", "高卒認定とは（受験用語辞典）"),
            ("/study-guides/ima-kara-maniau/", "今からでも間に合う大学受験の進め方"),
            ("/study-guides/juku-itsukara-daigaku/", "大学受験の塾はいつから通うべきか"),
        ],
    },
    # =================================================================== #
    {
        "slug": "kyotsu-juku-hitsuyo",
        "short": "共通テスト対策に塾は必要か",
        "title": "共通テスト対策に塾は必要か｜独学の条件と判断基準｜黒田塾",
        "h1": "共通テスト対策に塾は必要か",
        "description": (
            "共通テスト対策に塾が必要かどうかを、独学で進められる3つの条件から判断します。条件を満たす場合の進め方、"
            "塾を使うと変わる点、科目を絞る使い方、始める時期の目安まで整理しました。"
        ),
        "keywords": "共通テスト 塾 必要,共通テスト 独学 塾,共通テストだけ 塾,共通テスト 塾 いつから",
        "intro": (
            "「共通テスト対策は独学で足りるのか、塾を使った方がいいのか」——高1・高2のうちにこの判断を間違えると、"
            "高3で計画の立て直しが必要になります。この記事では、塾が必要かどうかを感覚ではなく、"
            "独学で進められる条件がそろっているかで判断する基準を整理します。"
        ),
        "summary": [
            "判断基準は3つ：計画を立てて守れる／弱点を自分で見つけて直せる／情報と演習量を自分で確保できる",
            "3つがそろえば独学で進められる。1つでも欠けるなら、塾は「授業」より「計画と確認」のために使う",
            "全科目を任せる必要はない。苦手科目や情報Ⅰなど、絞って使う形が費用対効果が高い",
        ],
        "cta_msg": "共通テスト対策に塾が必要か相談したいです。学年・志望校・いまの得点を送るので、独学で進めるかどうかの判断を相談したいです。",
        "cta_h2": "必要かどうかは、今の得点と進め方から一緒に判断します",
        "cta_p": (
            "黒田塾は、代表の黒田清友が一人で担当するオンラインの個別指導です。無料の受験戦略診断（30分・オンライン）では、"
            "現在の得点と学習の進め方から、独学で進める部分と支援を置く部分を切り分けます。"
            "相談だけでも歓迎です。無理な勧誘はいたしません。"
        ),
        "sections": [
            {
                "h2": "結論：独学で進められる条件は3つ、欠けるなら塾を使う",
                "paras": [
                    "共通テスト対策に塾が必要かどうかは、①計画を立てて守れる、②弱点を自分で見つけて直せる、③出題傾向の情報と演習量を自分で確保できる、の3条件がそろうかで判断するのが結論です。",
                    "共通テストは知識の暗記だけでは届かず、長い問題文を時間内に処理する演習量と、科目間の配分設計が得点を左右します。3条件がそろっている人は、市販の過去問と参考書で十分に進められます。逆に、どれか1つでも欠けていると、勉強時間に対して得点が伸びにくくなります。",
                    "塾を使う場合も、全科目の授業を受ける形だけが正解ではありません。欠けている条件を補うためだけに使う形が、費用と時間の両面で合理的です。",
                ],
            },
            {
                "h2": "条件1・2：計画と弱点の修正を、自分で回せるか",
                "paras": [
                    "計画を立てて守る力と、模試の結果から弱点を見つけて直す力は、独学の土台になる2条件です。",
                    "共通テストは科目数が多く、1科目の遅れが全体の配分を崩します。週単位で「どの科目をどこまで進めるか」を決めて実行できるか、模試の失点を「知識不足・時間不足・読み違い」に分けて次の学習に反映できるかが分かれ目です。どちらも、最初はできなくても仕組みで補えます。週間計画の型と模試の見直し方を先に決めておくと、独学でも回しやすくなります。",
                ],
            },
            {
                "h2": "条件3：情報と演習量を、自分で確保できるか",
                "paras": [
                    "出題傾向の変化への対応と、本番形式の演習量の確保は、独学では差がつきやすい3つ目の条件です。",
                    "共通テストは新課程への移行で形式の変更が続いており、情報Ⅰのように過去問の蓄積が少ない科目もあります。公式の過去問は大学入試センターのサイトで入手できますが、解いた答案を「どこで点を落としたか」まで分析する作業は一人では甘くなりがちです。過去問の使い方は「共通テスト過去問の使い方」で、年数と解く順を整理しています。",
                ],
                "sources": [DNC],
            },
            {
                "h2": "塾を使うと変わるのは、授業より「計画・演習・確認」の3点",
                "paras": [
                    "共通テスト対策で塾を使う効果が大きいのは、授業そのものより、計画の設計、本番形式の演習、答案の確認という3点です。",
                    "計画は、志望校の配点に合わせて科目ごとの目標点と時期を決める作業です。演習は、時間を計った本番形式を定期的に回し、時間配分の癖を早めに見つけるためにあります。確認は、答案の失点を分類し、次の学習に反映する作業です。この3点が回れば、授業は苦手科目だけに絞っても成果は出ます。",
                ],
                "cta": "計画と確認だけを外部に置く形でも相談できます。現在の進め方を送ってください。",
            },
            {
                "h2": "始める時期の目安は、高2の冬〜高3の春",
                "paras": [
                    "共通テスト対策を目的に塾を使い始める時期の目安は、高2の冬〜高3の春です。",
                    "この時期に始めると、基礎固めから本番形式の演習までを余裕を持って並べられます。英語・数学のように積み上げに時間がかかる科目は早めに、理科・社会のような暗記中心の科目は後半に比重を移すのが基本です。高3の夏以降に始める場合は、科目と範囲を絞った設計に切り替えます。大学受験全体の開始時期は「大学受験の塾はいつから通うべきか」でも整理しています。",
                ],
            },
            {
                "h2": "黒田塾で使う場合の形",
                "paras": [
                    "黒田塾はオンライン専業の個別指導で、代表の黒田清友が一人で全員の指導と面談を担当します。",
                    "共通テスト対策では、本番と同じ配点・大問構成で作成した予想問題（黒田塾模試）を使い、答案の失点分類と時間配分の診断から優先順位を決めます。継続受講の料金は面談＋授業（週1回・月4セット）で月額54,990円（税込）など、プランの詳細は料金ページが正本です。入塾金はいただいていません。",
                    "全科目を預ける必要はありません。独学で進める科目と、支援を置く科目を分けた相談から始められます。",
                ],
            },
        ],
        "faq": [
            ("共通テストだけの対策で塾に通うのはもったいないですか？",
             "もったいなくはありません。共通テストの結果が合否や出願先を左右する以上、計画・演習・確認に支援を置く意味はあります。ただし全科目の授業を受ける形にこだわらず、必要な部分に絞る方が費用対効果は高くなります。"),
            ("独学で進めていて、途中で塾に切り替えても大丈夫ですか？",
             "大丈夫です。その場合は、これまでの学習範囲と模試の結果を持ち寄り、残り期間で優先する科目と単元を決め直すことから始めます。切り替えの遅れより、弱点が分からないまま進める方が損失が大きくなります。"),
            ("情報Ⅰのように過去問が少ない科目はどう対策しますか？",
             "公式の試作問題や発表資料で形式を確認し、予想問題で演習量を補います。出題の前提知識は教科書範囲で固められるため、まずは範囲の理解を優先してください。"),
            ("高3の夏からでも共通テスト対策は間に合いますか？",
             "科目と範囲を絞れば間に合う進め方はあります。配点の高い科目と、短期間で伸びる単元を優先し、本番形式の演習に早めに入る設計に切り替えます。"),
        ],
        "related": [
            ("/study-guides/kyotsu-kakomon/", "共通テスト過去問の使い方"),
            ("/study-guides/joho-1-taisaku/", "情報Ⅰの対策"),
            ("/study-guides/dokugaku-susumekata/", "独学の進め方"),
            ("/specialty/kyotsu-test/", "共通テスト専門対策"),
            ("/study-guides/juku-itsukara-daigaku/", "大学受験の塾はいつから通うべきか"),
            ("/study-guides/kyotsu-1month-left/", "共通テストまであと1か月の優先順位"),
        ],
    },
]


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def display_width(text: str) -> int:
    return sum(2 if ord(c) > 0x2E7F else 1 for c in text)


def table_html(spec: dict) -> str:
    head = "".join(f'<th scope="col">{esc(h)}</th>' for h in spec["head"])
    body = "".join(
        "<tr>" + "".join(f"<td>{esc(c)}</td>" for c in row) + "</tr>"
        for row in spec["rows"]
    )
    return (
        '<div class="table-scroll"><table class="guide-table">'
        f"<caption>{esc(spec['caption'])}</caption>"
        f"<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>"
    )


def sources_html(items: list[tuple[str, str]]) -> str:
    links = "".join(
        f'<li><a href="{href}" rel="noopener" target="_blank">{esc(label)}</a></li>'
        for href, label in items
    )
    return (
        '<h3>参考（公的な一次情報）</h3><p>数値と日程は、次の公表資料で確認できます。'
        f'本文と設問の転載は行わず、参照先を示します。</p><ul>{links}</ul>'
    )


def internal_links_html(items: list[tuple[str, str]]) -> str:
    links = "".join(
        f'<li><a href="{href}">{esc(label)}</a></li>' for href, label in items
    )
    return f'<h3>あわせて確認する</h3><ul>{links}</ul>'


def mid_cta_html(art: dict, lead: str) -> str:
    href = OA_BASE + quote(art["cta_msg"], safe="")
    return (
        f'<p class="r28-table-cta">{esc(lead)} '
        f'<a href="{href}" target="_blank" rel="noopener" '
        f'data-line-cta="mid-{art["slug"]}">LINEで相談する</a> '
        '<span class="r28-note">（無料・勧誘なし・返信は原則24時間以内）</span></p>'
    )


def article_body(art: dict) -> str:
    summary = "".join(f"<li>{esc(s)}</li>" for s in art["summary"])
    toc = []
    parts = []
    for i, sec in enumerate(art["sections"], start=1):
        sid = f"sec-{i}"
        toc.append(f'<li><a href="#{sid}">{esc(sec["h2"])}</a></li>')
        chunk = [f'<section id="{sid}"><h2>{esc(sec["h2"])}</h2>']
        for p in sec.get("paras", []):
            if p:
                chunk.append(f"<p>{esc(p)}</p>")
        for h3, p in sec.get("h3", []):
            chunk.append(f"<h3>{esc(h3)}</h3><p>{esc(p)}</p>")
        if sec.get("table"):
            chunk.append(table_html(sec["table"]))
        for p in sec.get("after", []):
            if p:
                chunk.append(f"<p>{esc(p)}</p>")
        if sec.get("bullets"):
            chunk.append(
                "<ul>" + "".join(f"<li>{esc(b)}</li>" for b in sec["bullets"]) + "</ul>"
            )
        if sec.get("sources"):
            chunk.append(sources_html(sec["sources"]))
        if sec.get("sources_internal"):
            chunk.append(internal_links_html(sec["sources_internal"]))
        if sec.get("cta"):
            chunk.append(mid_cta_html(art, sec["cta"]))
        chunk.append("</section>")
        parts.append("\n".join(chunk))

    faq_html = "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in art["faq"])
    related = "".join(
        f'<a href="{href}">{esc(label)}</a>' for href, label in art["related"]
    )
    return f"""<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li><a href="/study-guides/">学習ガイド</a></li><li aria-current="page">{esc(art['short'])}</li></ol></nav>
<h1>{esc(art['h1'])}</h1>
<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="{TODAY}">{TODAY[:4]}年{int(TODAY[5:7])}月{int(TODAY[8:10])}日</time> ｜ 更新日：<time datetime="{TODAY}">{TODAY[:4]}年{int(TODAY[5:7])}月{int(TODAY[8:10])}日</time></p>
<p class="intro">{esc(art['intro'])}</p><div class="summary-box"><strong>この記事の要点</strong><ul>{summary}</ul></div>
<nav aria-label="この記事の目次" class="toc"><strong>この記事で分かること</strong><ol>{''.join(toc)}</ol></nav>
{chr(10).join(parts)}
<section id="faq"><h2>よくある質問</h2>{faq_html}</section>
<section id="related-specialty"><h2>関連する学習ガイド</h2><p>この記事の内容とあわせて、次のガイドも参考にしてください。</p><nav class="jump-links">{related}</nav></section>
<section id="author-profile"><h2>この記事の著者</h2><p>黒田清友（東京大学教育学部卒、黒田塾代表）。東京大学文科二類に現役合格し、プロ講師として累計50人以上の生徒を指導してきました。合格実績は東京大学・慶應義塾大学・医学部・難関中学・外国語大学など多数です。教育メディア「<a href="https://np-schools.com/news/29554/" rel="noopener" target="_blank">みんなの学校新聞</a>」で学習コラムを連載しています。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>
<div class="cta-box"><h2>{esc(art['cta_h2'])}</h2><p>{esc(art['cta_p'])}</p><a class="btn btn-line" data-line-cta="study-guides/{art['slug']}-line-2" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a><p><a href="/contact/?topic=study-guides-{art['slug']}&amp;source=seo-guides#consultation-flow">無料受験戦略診断の申し込み方法を見る</a></p></div>
<nav aria-label="関連ページ" class="jump-links"><a href="/study-guides/">学習ガイド一覧</a>{related}<a href="/pricing/">料金・プラン</a><a href="/shindan/">簡易AI診断で現在地を確認する</a></nav>
<p class="editor-note"><a href="/about/#editorial-policy">教材の編集方針・誤りの連絡窓口</a></p></main>"""


def ld_json(art: dict) -> str:
    url = f"{SITE}/study-guides/{art['slug']}/"
    faq = [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in art["faq"]
    ]
    graph = [
        {
            "@type": "WebPage",
            "@id": f"{url}#webpage",
            "url": url,
            "name": art["title"],
            "description": art["description"],
            "inLanguage": "ja",
            "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".summary-box"]},
            "isPartOf": {"@id": f"{SITE}/#website"},
            "breadcrumb": {"@id": f"{url}#breadcrumb"},
            "mainEntity": {"@id": f"{url}#article"},
            "dateModified": TODAY,
        },
        {
            "@type": "Article",
            "image": f"{SITE}/og/study-guides.png",
            "@id": f"{url}#article",
            "headline": art["title"],
            "description": art["description"],
            "inLanguage": "ja",
            "mainEntityOfPage": {"@id": f"{url}#webpage"},
            "author": {"@id": f"{SITE}/#teacher"},
            "publisher": {"@id": f"{SITE}/#organization"},
            "isAccessibleForFree": True,
            "datePublished": TODAY,
            "dateModified": TODAY,
            "keywords": art["keywords"],
        },
        {
            "@type": "BreadcrumbList",
            "@id": f"{url}#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "黒田塾", "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": "学習ガイド", "item": f"{SITE}/study-guides/"},
                {"@type": "ListItem", "position": 3, "name": art["short"], "item": url},
            ],
        },
        {"@type": "FAQPage", "@id": f"{url}#faq", "mainEntity": faq},
        NODES["WebSite"],
        NODES["EducationalOrganization"],
        NODES["Person"],
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False, separators=(",", ":"))


def build_page(art: dict, template: str) -> str:
    old_title = re.search(r"<title>(.*?)</title>", template).group(1)
    old_desc = re.search(r'<meta content="([^"]*)" name="description"/>', template).group(1)
    old_url = SITE + "/study-guides/kyotsu-6weeks-student/"
    new_url = f"{SITE}/study-guides/{art['slug']}/"

    head = template[: template.find("<main")]
    head = head.replace(old_title, art["title"]).replace(old_desc, art["description"])
    head = head.replace(old_url, new_url)
    head = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                  f'<meta content="{TODAY}" name="last-modified"/>', head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  lambda m: f'<script type="application/ld+json">{ld_json(art)}</script>',
                  head, count=1, flags=re.S)

    footer = template[template.find("<footer>"):]
    cut = footer.find('<a class="r27-sticky"')
    if cut > 0:
        footer = footer[:cut]
    footer = footer.replace("</body></html>", "").rstrip()
    return head + article_body(art) + footer + "</body></html>\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    template = TEMPLATE.read_text(encoding="utf-8")
    problems = []
    for art in ARTICLES:
        t, d = len(art["title"]), len(art["description"])
        w = display_width(art["title"])
        if not 12 <= t <= 40:
            problems.append(f"{art['slug']}: title {t}字（12-40）")
        if w > 66:
            problems.append(f"{art['slug']}: title 表示幅 {w}（66超）")
        if not 60 <= d <= 130:
            problems.append(f"{art['slug']}: description {d}字（60-130）")
        h2s = [s["h2"] for s in art["sections"]]
        if len(h2s) != len(set(h2s)):
            problems.append(f"{art['slug']}: H2が重複")
        if len(h2s) < 5:
            problems.append(f"{art['slug']}: H2が{len(h2s)}個")
    if problems:
        print("\n".join(problems), file=sys.stderr)
        if args.check:
            return 1
    if args.check:
        print(f"{len(ARTICLES)}本の題名・説明文・見出しを点検（生成なし）")
        return 0

    for art in ARTICLES:
        out = PUBLIC / "study-guides" / art["slug"]
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(build_page(art, template), encoding="utf-8")
        print("wrote", out / "index.html")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
