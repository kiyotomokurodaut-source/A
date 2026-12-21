#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""d118（2026-12-06）: 記事を読んだ人が「この塾なら頼めそう」と判断できる材料を足す。

    python3 tools/d118_trust.py           # 適用（何度実行しても同じ結果）
    python3 tools/d118_trust.py --check   # 未適用の数を数える（書き込みなし）

本人の指示（2026-12-06）: 記事に中身を持たせ、黒田塾の実績と「こう進めます」が分かる、
信頼できるページに作り直す。クリックはされても入会につながっていない。

すること:
1. /nagare/（黒田塾の進め方）を新設。無料相談→体験授業→プラン→毎週の授業と面談→見直し、
   担当者と実績を1ページにまとめる。
2. 学習ガイド全215本の冒頭（最初の見出しの前）に「この記事を書いた黒田塾について」の枠。
3. 学習ガイドのFAQの前に「黒田塾で相談した場合の進め方」。記事の分野（大学受験・中学受験・
   高校受験・塾選び・不登校・大人の学び直し）ごとに、最初の3段階を具体的に書く。
4. トップ・講師紹介・料金・問い合わせ・FAQ・指導事例・サイトマップから /nagare/ へ導線。

書き方の決まり（捏造しない）:
- 数字・実績はサイトですでに公開している事実だけ（累計50人以上、合格実績は大学名のみ、
  公開料金、90分授業・30分面談の構成、返信は原則24時間以内、入塾金なし）。
- 生徒・保護者の声、合格者数、点数の伸びは書かない。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import s48_common as C  # noqa: E402
from s48_common import tbl, td, checklist  # noqa: E402

TODAY = "2026-12-06"
TODAY_JA = "2026年12月6日"
C.TODAY = TODAY

RESULTS = "東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・医学部・難関中学・外国語大学など"

NAGARE = {
    "path": "/nagare/",
    "cluster": "guide",
    "crumbs": [],
    "crumb": "黒田塾の進め方",
    "title": "黒田塾の進め方｜無料相談・体験授業から毎週の授業まで｜黒田塾",
    "desc": ("黒田塾に相談してから授業が始まり、毎週計画を見直すまでの流れを6段階で説明します。"
             "無料相談45分、体験授業60分3,000円、月額プラン、90分授業と30分面談の中身、担当者と実績をまとめました。"),
    "h1": "黒田塾の進め方。相談から毎週の見直しまで、全部を一人が担当する",
    "conclusion": (
        "黒田塾は、LINEかフォームでの申し込み、45分の無料相談、60分3,000円の体験授業を経て、"
        "必要な分だけの月額プランで始めます。始めてからは、週1回30分の面談で一週間の課題を決め、"
        "90分の授業で答案を直し、進み具合に合わせて計画を毎週組み直します。"
        "最初の相談から授業・添削まで、東京大学教育学部卒の黒田清友が全回を担当します。"),
    "intro": [
        "塾を比べるとき、料金や合格実績は見えても、入ってから毎週何が起きるかは見えにくいものです。"
        "このページでは、黒田塾に相談してから授業が続いていくまでを、段階ごとに具体的に書きます。",
        "どの段階でやめても構いません。無料相談だけで終える方もいます。入塾金はなく、無理な勧誘はしません。",
    ],
    "points": [
        "申し込みはLINEか通話なしのフォーム。返信は原則24時間以内",
        "無料相談（45分）で、現在地・一番大きいつまずき・次の7日と90日の方向を決める",
        "体験授業（60分3,000円）で、教え方と画面越しの授業が合うかを契約前に確かめられる",
        "プランは面談のみ月額24,000円から。入塾金なし、必要な分だけを選ぶ",
        "始めてからは、週1回30分の面談と90分の授業で、計画を毎週組み直す",
    ],
    "toc": [
        ("sec-1", "申し込み：LINEかフォームで、学年と困りごとだけ送る"),
        ("sec-2", "無料相談（45分）で決めること"),
        ("sec-3", "体験授業（60分3,000円）で確かめること"),
        ("sec-4", "プランを選ぶ：必要な分だけ"),
        ("sec-5", "毎週の授業と面談でしていること"),
        ("sec-6", "計画の見直しと、授業の外の支え"),
        ("sec-7", "担当者と指導実績"),
    ],
    "sections": (
        '<section id="sec-1"><h2>申し込み：LINEかフォームで、学年と困りごとだけ送る</h2>'
        "<p>申し込みは公式LINEか、通話のない相談フォームで受け付けています。最初に送っていただくのは、"
        "学年・志望校（決まっていれば）・いま困っていることの3つだけで足ります。成績表や答案は、"
        "返信のあとに必要な部分だけ送っていただければ十分です。</p>"
        "<p>返信は原則24時間以内に、黒田本人がします。ボタンを押しただけで予約や契約が確定することはありません。"
        '相談の申し込み方は<a href="/contact/">無料相談・お問い合わせ</a>にまとめています。</p></section>'

        '<section id="sec-2"><h2>無料相談（45分）で決めること</h2>'
        "<p>無料相談はオンラインで45分です。ビデオ通話でも、テキストだけでも実施できます。"
        "保護者様のみの相談もできます（お子さまの面談は保護者様同席が必須です）。相談では、次の4つを順に進めます。</p>"
        + tbl("無料相談の進め方",
              ["順番", "すること"],
              [26, 74],
              [[td("1. 現在地を確かめる", True), "志望校・受験科目・直近の模試や答案・使っている教材・一週間に使える時間を聞く"],
               [td("2. つまずきを1つに絞る", True), "知識・読み取り・方針・答案の書き方・計画の実行のどこで止まっているかを分ける"],
               [td("3. 次の7日と90日", True), "相談の直後から取りかかる課題と、90日で届かせる所を決める"],
               [td("4. 必要な支援", True), "面談のみ・授業のみ・面談＋授業のどれが要るか、要らないかを説明する"]])
        + "<p>相談のあと、希望する方には、90日の目標・週間計画・誤答の記録を書き込める8ページの"
        "「90日学習ロードマップ設計キット」をLINEでお送りします。入塾は条件にしていません。</p></section>"

        '<section id="sec-3"><h2>体験授業（60分3,000円）で確かめること</h2>'
        "<p>続けるかどうかを決める前に、60分3,000円の体験授業を1回だけ受けられます。"
        "確かめていただきたいのは、説明の仕方が本人に合うかと、画面越しの授業で集中できるかの2つです。"
        "画面共有で手元の答案を見ながら進めます。</p>"
        + tbl("継続の前に試せるもの（税込）",
              ["メニュー", "料金", "向いている場面"],
              [28, 22, 50],
              [[td("体験授業", True), td("60分 3,000円", True), "授業の進め方と相性を確かめたい"],
               [td("単発添削", True), td("1答案 3,000円", True), "答案1通で、返ってくる指摘の質を確かめたい"],
               [td("スポット相談", True), td("60分 12,000円", True), "模試や答案を持ち込み、直近1か月の計画まで決めたい"]])
        + "<p>どれも継続の契約は発生しません。</p></section>"

        '<section id="sec-4"><h2>プランを選ぶ：必要な分だけ</h2>'
        "<p>月額プランは5つです。学年や志望校で一律に決めず、授業が要るのか、計画と確認だけでよいのかで選びます。"
        "入塾金はかかりません。</p>"
        + tbl("月額プラン（税込・月4セット）",
              ["プラン", "月額", "1週間の中身"],
              [34, 20, 46],
              [[td("面談のみ", True), td("24,000円", True), "面談30分×週1回"],
               [td("授業のみ（週1回）", True), td("30,000円", True), "授業90分×週1回（定期面談なし）"],
               [td("面談＋授業（週1回）", True), td("54,990円", True), "面談30分＋授業90分×週1回"],
               [td("面談＋授業（週2回）", True), td("79,990円", True), "面談30分＋授業90分×週2回"],
               [td("面談＋授業（週3回）", True), td("104,990円", True), "面談30分＋授業90分×週3回"]])
        + '<p>含まれるもの（添削の通数・LINE質問・保護者面談など）は<a href="/pricing/">料金ページ</a>で'
        "プランごとに確認できます。12か月前払いの年間一括では2か月分が無料になります。</p></section>"

        '<section id="sec-5"><h2>毎週の授業と面談でしていること</h2>'
        "<p>授業は1回90分、面談は1回30分です。時間の使い方の一例を示します。実際の配分は、その日の理解と課題で変えます。</p>"
        + tbl("90分授業の一例",
              ["時間", "すること"],
              [22, 78],
              [[td("最初の10分", True), "前回の内容を、説明なしで解き直してもらい、止まった所を見る"],
               [td("次の20分", True), "つまずいた理由を一つに絞り、必要な考え方を確かめる"],
               [td("次の35分", True), "本人が考えた理由を書きながら答案を作る"],
               [td("次の15分", True), "条件を変えた問題で、同じ理由で解けるかを確かめる"],
               [td("最後の10分", True), "次回までの復習と、何ができれば終わりかを決める"]])
        + tbl("30分面談の一例",
              ["時間", "すること"],
              [22, 78],
              [[td("5分", True), "予定と実際を比べ、終わらなかった範囲を整理する"],
               [td("10分", True), "前週の課題を代表する答案から、理解の状態を見る"],
               [td("10分", True), "次の一週間の量・順番・復習の方法・終わりの条件を決める"],
               [td("5分", True), "本人が次にすることを自分の言葉で言う"]])
        + '<p>詳しくは<a href="/online-tutoring/">オンライン個別指導の内容</a>と'
        '<a href="/study-coaching/">学習管理・受験コーチング</a>で説明しています。</p></section>'

        '<section id="sec-6"><h2>計画の見直しと、授業の外の支え</h2>'
        "<p>計画は一度作って終わりにしません。面談を含むプランでは、毎週の面談で進み具合を見て、"
        "翌週の課題を組み直します。学校や塾の予定が増えた週は、それを織り込みます。</p>"
        + checklist([
            "面談を含むプランは、LINEでの質問対応と、生徒ごとの演習プリントの作成費を含む",
            "面談＋授業（週1回）は答案添削が月4通まで、週2回・週3回は回数無制限",
            "面談＋授業（週2回・週3回）は、保護者面談が月1回含まれる",
            "模試や定期テストの結果が出たら、その答案をもとに優先順位を見直す",
        ], "授業の外で続くこと")
        + "<p>授業のみのプランは定期面談を含まないため、付帯の内容は契約前に確認します。</p></section>"

        '<section id="sec-7"><h2>担当者と指導実績</h2>'
        "<p>担当は、東京大学文科二類に現役で合格し、東京大学教育学部を卒業した黒田清友です。"
        "最初の相談から授業・面談・答案の添削まで、全回を本人が担当します。担当が途中で替わることはありません。</p>"
        f"<p>中学受験から大学受験まで、これまでに累計50人以上を指導してきました。合格実績は{RESULTS}です。"
        "個人が特定されない範囲で書ける事例は、"
        '<a href="/cases/">指導事例</a>（東大文科一類の生徒への日本史・数学の指導、医学部受験の数学・英語の指導、'
        "不登校から関西の外国語大学への合格）に載せています。経歴の詳細は"
        '<a href="/about/">講師紹介</a>をご覧ください。</p>'
        "<p>不登校や、発達障害・グレーゾーンの子の学習支援も行っています（"
        '<a href="/futoko/">不登校の子のオンライン個別指導</a>）。</p></section>'
    ),
    "faq_heading": "黒田塾の進め方についてよくある質問",
    "qa": [
        ("無料相談のあと、入塾しなければいけませんか？",
         "いいえ。無料相談だけで終えても構いません。入塾を条件にした特典や、無理な勧誘はありません。"),
        ("体験授業はいくらで、何回受けられますか？",
         "体験授業は60分3,000円（税込）で、1回受けられます。継続の契約は発生しません。"),
        ("入塾金や教材費はかかりますか？",
         "入塾金はかかりません。費用は月額のみです。市販の教材を使う場合の購入費は実費で、必要な教材は学習状況を見て相談します。"),
        ("授業は誰が担当しますか？",
         "東京大学教育学部卒の黒田清友が、相談・授業・面談・添削の全回を担当します。担当が途中で替わることはありません。"),
        ("通話が苦手でも受けられますか？",
         "受けられます。無料相談はテキストだけでも実施でき、面談や授業も答案の写真と文章のやり取りで進める形を相談できます。"),
        ("計画が崩れたときは、どうなりますか？",
         "面談を含むプランでは、毎週の面談で予定と実際を比べ、翌週の量と順番を組み直します。崩れた週の分を詰め込み直すことはしません。"),
    ],
    "related": [
        ("/pricing/", "料金とプランの比較"),
        ("/cases/", "指導事例"),
        ("/about/", "講師紹介"),
        ("/contact/", "無料相談・お問い合わせ"),
        ("/faq/", "よくある質問"),
    ],
    "summary": (
        "<p>黒田塾は、申し込み、45分の無料相談、60分3,000円の体験授業を経て、必要な分だけの月額プランで始めます。"
        "入塾金はなく、無料相談だけで終えても構いません。</p>"
        "<p>始めてからは、週1回の面談で一週間の課題を決め、90分の授業で答案を直し、計画を毎週組み直します。"
        "最初から最後まで、東京大学教育学部卒の黒田清友が担当します。</p>"),
    "cta_heading": "まずは45分の無料相談で、次の7日を決める",
    "mid_heading": "進め方の疑問だけでも、LINEで聞けます",
    "prefill_ask": "黒田塾の進め方について相談したいです。学年と志望校を送ります。",
}

# ---------------------------------------------------------------------------
# 学習ガイドに足す2つの枠
# ---------------------------------------------------------------------------
TRUST_MARK = "<!-- d118:trust -->"
TRUST = (
    f'<div class="summary-box d118-trust">{TRUST_MARK}<strong>この記事を書いた黒田塾について</strong><ul>'
    "<li>担当は東京大学教育学部卒の黒田清友です。相談・授業・学習計画・答案の添削まで、全回を本人が担当します。</li>"
    f"<li>中学受験から大学受験まで累計50人以上を指導してきました。合格実績は{RESULTS}です。</li>"
    "<li>進め方は、無料相談（45分）→ 体験授業（60分3,000円）→ 必要な分だけのプラン → 毎週の授業と面談 → 計画の見直し、の順です。"
    '<a href="/nagare/">進め方を詳しく見る</a>・<a href="/cases/">指導事例を見る</a></li>'
    "</ul></div>"
)

WAY_MARK = "<!-- d118:way -->"
WAYS = {
    "daigaku": [
        "無料相談（45分）で、志望校の配点と直近の模試・答案を見て、いちばん点を落としている所を1つに絞ります。",
        "体験授業（60分3,000円）で、その所を実際に解き直し、説明の仕方が合うかを確かめます。",
        "続ける場合は、週1回30分の面談で一週間の課題と終わりの条件を決め、90分の授業で答案を直します。進み具合に合わせて、計画を毎週組み直します。",
    ],
    "chugaku": [
        "無料相談（45分）で、通っている塾のテスト・宿題・カリキュラムを見て、取りこぼしている単元と、宿題の量が回っているかを確かめます。",
        "体験授業（60分3,000円）で、間違えた問題を一緒に解き直し、説明が本人に合うかを確かめます。",
        "続ける場合は、いまの塾と併用しながら、宿題の優先順位と復習の範囲を週ごとに決め、塾の進度に合わせて計画を組み直します。",
    ],
    "koko": [
        "無料相談（45分）で、定期テストの答案と内申、志望校の入試の形を確かめ、点を伸ばしやすい教科と単元を決めます。",
        "体験授業（60分3,000円）で、苦手な単元を解き直し、説明の仕方が合うかを確かめます。",
        "続ける場合は、定期テストの範囲と入試の準備を一つの週間計画にまとめ、授業と面談で毎週確かめます。苦手な1教科だけの受講もできます。",
    ],
    "juku": [
        "無料相談（45分）で、いまの勉強のどこで止まっているか（理解・演習・復習・計画）を、答案と一週間の勉強から整理します。ほかの塾と比べている段階でも構いません。",
        "体験授業（60分3,000円）や単発添削（1答案3,000円）で、続ける前に指導の中身を確かめられます。",
        "続ける場合も、面談のみ・授業のみなど必要な分だけを選べます。入塾金はかからず、無理な勧誘はしません。",
    ],
    "futoko": [
        "無料相談（45分）は、保護者様のみでも、通話のない文章だけでも受け付けます。お子さまの面談では保護者様の同席が必須です。いまの状況と、家で使える時間を聞きます。",
        "学校のワークやテストの間違いから止まっている単元を探し、自力で解けるところまで戻る計画を立てます。",
        "授業はビデオ通話でも、答案の写真と文章だけでも進められます。調子の波に合わせて、量を週ごとに見直します。",
    ],
    "otona": [
        "無料相談（45分）で、学び直したい目的と、平日に使える時間を確かめます。",
        "体験授業（60分3,000円）で、どこから学び直すかの見当をつけます。",
        "続ける場合は、仕事の予定に合わせて週ごとの量を決め、授業か面談のどちらか必要な方だけを選べます。",
    ],
}
CASES = [  # (記事の語, 事例の一文)
    (r"不登校|通信制|保健室", "不登校の状態から、関西の外国語大学に合格した指導事例があります。"),
    (r"医学部|医学科", "医学部受験を目指す生徒に、数学と英語を指導した事例があります。"),
    (r"東大|東京大学", "東大文科一類の生徒に、日本史と数学を指導した事例があります。"),
]


def cluster(title: str) -> str:
    if re.search(r"不登校|保健室|通信制", title):
        return "futoko"
    if re.search(r"大人|社会人|学び直し", title):
        return "otona"
    if re.search(r"中学受験|小[1-6１-６]|小学|算数|SAPIX|サピックス|日能研|四谷大塚|早稲アカ|中高一貫|公立一貫|適性検査", title):
        return "chugaku"
    if re.search(r"高校受験|内申|定期テスト|中学生|中[1-3１-３]|都立|公立高校", title):
        return "koko"
    if re.search(r"塾|予備校|家庭教師|コーチング|個別指導|映像授業", title):
        return "juku"
    return "daigaku"


def way_block(title: str, text: str) -> str:
    topic = title.split("｜")[0].strip()
    steps = "".join(f"<li>{s}</li>" for s in WAYS[cluster(title)])
    case = next((c for pat, c in CASES if re.search(pat, title)), "")
    case_html = f'{case}<a href="/cases/">指導事例</a>で、書ける範囲の内容を紹介しています。' if case else ""
    return (
        f'<section id="kuroda-way">{WAY_MARK}<h2>黒田塾で相談した場合の進め方</h2>'
        f"<p>「{topic}」で迷っている場合、黒田塾では次の3段階で進めます。どの段階でやめても構いません。</p>"
        f"<ol>{steps}</ol>"
        "<p>費用は入塾金なしの月額制で、面談のみ月額24,000円からです（税込）。"
        '流れの全体と各段階でしていることは<a href="/nagare/">黒田塾の進め方</a>にまとめています。'
        f"{case_html}</p></section>"
    )


WAY_ANCHORS = ('<section id="faq">', "<h2>よくある質問</h2>", '<section id="summary">', "</main>")


def guides(check: bool) -> tuple[int, int]:
    nt = nw = 0
    for f in sorted((PUBLIC / "study-guides").glob("*/index.html")):
        raw = f.read_text(encoding="utf-8")
        new = raw
        m = re.search(r"<title>(.*?)</title>", raw, re.S)
        title = m.group(1) if m else ""
        mi = new.find("<main")
        if TRUST_MARK not in new and mi >= 0:
            h = new.find("<h2", mi)
            if h >= 0:
                new = new[:h] + TRUST + new[h:]
                nt += 1
        if WAY_MARK not in new and "教材カタログ" not in title:
            a = next((x for x in WAY_ANCHORS if x in new), None)
            if a:
                new = new.replace(a, way_block(title, "") + a, 1)
                nw += 1
        if new != raw and not check:
            f.write_text(new, encoding="utf-8")
    return nt, nw


# ---------------------------------------------------------------------------
# /nagare/ への導線
# ---------------------------------------------------------------------------
NAV_MARK = "<!-- d118:nagare -->"
NAV_P = ('<p class="d116-note">' + NAV_MARK + "相談してから授業が始まり、毎週計画を見直すまでの流れは"
         '<a href="/nagare/">黒田塾の進め方</a>にまとめています。</p>')
NAV_WIRE = ["pricing", "contact", "faq", "cases", "online-tutoring", "for-parents", "juku"]
NAV_ANCHORS = ('<section id="faq">', '<section id="contact-faq">', "<h2>よくある質問</h2>",
               '<section id="summary">', '<nav aria-label="関連ページ"', "</main>")


def wire(check: bool) -> list[str]:
    notes = []
    for rel in NAV_WIRE:
        p = PUBLIC / rel / "index.html"
        raw = p.read_text(encoding="utf-8")
        if NAV_MARK in raw:
            continue
        a = next((x for x in NAV_ANCHORS if x in raw), None)
        if a is None:
            notes.append(f"位置なし: {rel}")
            continue
        notes.append(f"導線: {rel}")
        if not check:
            p.write_text(raw.replace(a, NAV_P + a, 1), encoding="utf-8")
    # 講師紹介の「受講までの流れ」はトップの薄い節を指していたので、進め方のページへ
    p = PUBLIC / "about" / "index.html"
    raw = p.read_text(encoding="utf-8")
    old = 'href="/#flow">受講までの流れを確認する'
    if old in raw:
        notes.append("導線: about（受講までの流れ）")
        if not check:
            p.write_text(raw.replace(old, 'href="/nagare/">受講までの流れを確認する'), encoding="utf-8")
    # トップの START HERE 節
    p = PUBLIC / "index.html"
    raw = p.read_text(encoding="utf-8")
    anchor = '<a href="/nagare/">'
    m = re.search(r'id="flow".*?</section>', raw, re.S)
    if m and anchor not in m.group(0) and NAV_MARK not in raw:
        sec = m.group(0)
        sec2 = sec.replace("</section>", NAV_P + "</section>", 1)
        notes.append("導線: トップ（START HERE）")
        if not check:
            p.write_text(raw.replace(sec, sec2, 1), encoding="utf-8")
    # サイトマップ
    p = PUBLIC / "site-map" / "index.html"
    raw = p.read_text(encoding="utf-8")
    sm_anchor = "<!-- d116:site-map --><section><h2>不登校・発達障害の子の学習支援</h2><ul>"
    if NAV_MARK not in raw and sm_anchor in raw:
        notes.append("導線: サイトマップ")
        if not check:
            p.write_text(raw.replace(sm_anchor, NAV_MARK + '<section><h2>黒田塾の進め方</h2><ul>'
                                     '<li><a href="/nagare/">黒田塾の進め方（相談から毎週の見直しまで）</a></li>'
                                     "</ul></section>" + sm_anchor, 1), encoding="utf-8")
    return notes


# ---------------------------------------------------------------------------
# 小さな補修（82観点の #72・#39）
# ---------------------------------------------------------------------------
MAIL_MARK = "<!-- d118:mail -->"
PHONE_P = ("授業中で出られないときは、公式LINEまたはこのページの相談文からお送りください。"
           "LINEには原則24時間以内に返信します。</p>")


def small_fixes(check: bool) -> list[str]:
    notes = []
    # 問い合わせページに、サイト内で公開済みのメールアドレスを足す（電話・メール・LINEの3経路）
    p = PUBLIC / "contact" / "index.html"
    raw = p.read_text(encoding="utf-8")
    if MAIL_MARK not in raw and PHONE_P in raw:
        notes.append("補修: contact にメール")
        if not check:
            p.write_text(raw.replace(PHONE_P, PHONE_P[:-4] + MAIL_MARK +
                                     'メールは<a href="mailto:kiyotomokurodaut@gmail.com">kiyotomokurodaut@gmail.com</a>'
                                     "でも受け付けています。</p>", 1), encoding="utf-8")
    # /junior-high-exam/ のFAQは h3 で5問すべて表示済み。点検が数えられるよう class を付ける
    p = PUBLIC / "junior-high-exam" / "index.html"
    raw = p.read_text(encoding="utf-8")
    m = re.search(r'<section id="r80-jhe-faq">.*?</section>', raw, re.S)
    if m and "<h3>" in m.group(0):
        notes.append("補修: junior-high-exam のFAQ見出し")
        if not check:
            p.write_text(raw.replace(m.group(0), m.group(0).replace("<h3>", '<h3 class="faq-q">')), encoding="utf-8")
    return notes


def render(spec: dict) -> str:
    out = C.render(spec)
    for a, b in (("2026年12月1日", TODAY_JA), ('"2026-12-01"', f'"{TODAY}"'),
                 ('datetime="2026-12-01"', f'datetime="{TODAY}"'),
                 ('content="2026-12-01" name="last-modified"', f'content="{TODAY}" name="last-modified"')):
        out = out.replace(a, b)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    C.check_spec(NAGARE)
    html = render(NAGARE)
    problems = C.audit(NAGARE, html)
    print(f"/nagare/ 本文{len(C.body_text(html))}字 リンク{len(C.internal_links(html))}本 {'OK' if not problems else problems}")
    p = PUBLIC / "nagare" / "index.html"
    pending = 0
    if not p.exists() or re.sub(r"\s+", "", p.read_text(encoding="utf-8")) != re.sub(r"\s+", "", html):
        pending += 1
        if not a.check:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(html, encoding="utf-8")
    nt, nw = guides(a.check)
    notes = wire(a.check) + small_fixes(a.check)
    for n in notes:
        print(" ", n)
    pending += nt + nw + len([n for n in notes if n.startswith(("導線", "補修"))])
    print(f"d118 trust: 信頼の枠 {nt}本・進め方の節 {nw}本 / {'未適用 ' + str(pending) if a.check else '完了'}")
    return 1 if (problems or (a.check and pending)) else 0


if __name__ == "__main__":
    raise SystemExit(main())
