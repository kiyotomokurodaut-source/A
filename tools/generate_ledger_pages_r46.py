#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第46弾: 検索ワード台帳の「即ページ化30件」のうち前半15ページを一括生成する。

    python3 tools/generate_ledger_pages_r46.py            # 生成して導線も入れる
    python3 tools/generate_ledger_pages_r46.py --check    # 生成せずに前提だけ確認

作るページ（`coordination/seo-keyword-ledger-data.json` の #1〜#15）:

    /specialty/chihou-kokkouritsu-juku/     地方国公立 塾
    /specialty/kyutei-juku/            旧帝大 塾
    /specialty/march-juku/           MARCH 受験 塾
    /specialty/sokei-juku/          早慶 塾
    /specialty/igakubu-juku/         医学部 塾
    /study-guides/juku-itsukara/     大学受験 塾 いつから
    /study-guides/chugaku-juku-itsukara/  中学受験 塾 いつから
    /study-guides/juku-hiyo-souba/   塾 費用 相場
    /study-guides/chugaku-juku-hiyo/ 中学受験 塾 費用 相場
    /study-guides/koukou-juku-hiyo/  高校受験 塾 費用
    /study-guides/12gatsu-kara/      大学受験 12月 から
    /study-guides/kou3-aki-maniau/   大学受験 高3 秋 間に合う
    /study-guides/chugaku-shou6-aki-nobinai/ 中学受験 小6 秋 伸びない
    /study-guides/koukou-naishin/    高校受験 内申 足りない
    /study-guides/koukou-chu3-aki/   高校受験 中3 秋 伸びない

導線（既にあるものは触らない）:

* /specialty/ のカードと ItemList、/study-guides/ のカード、/site-map/ の一覧
* 47都道府県ページ → /specialty/chihou-kokkouritsu-juku/
* 旧帝大の大学別ページ → /specialty/kyutei-juku/
* MARCH・早慶・医学部の関連ページ → 各塾ページ
* 学習ガイド同士の文脈リンク

ローカル完結（push・IndexNowはしない）。本文中のCTA（r27）・表のCTAと不安3つ（r28）・
関連ガイド（r31）・ItemList（r31）は、生成後に既存ツールを当てる。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import ledger_r46_common as C  # noqa: E402
import ledger_r46_pages_a as A  # noqa: E402
import ledger_r46_pages_b as B  # noqa: E402
import ledger_r46_pages_c as D  # noqa: E402

TODAY = C.TODAY
SITE = C.SITE

PAGES = A.SPECIALTY_PAGES + B.GUIDE_PAGES_B + D.GUIDE_PAGES_C

PREFECTURES = (
    "hokkaido aomori iwate miyagi akita yamagata fukushima ibaraki tochigi gunma "
    "saitama-ken chiba-ken tokyo kanagawa niigata toyama ishikawa fukui yamanashi "
    "nagano gifu shizuoka aichi mie shiga kyoto osaka-fu hyogo nara wakayama tottori "
    "shimane okayama hiroshima yamaguchi tokushima kagawa ehime kochi fukuoka saga "
    "nagasaki kumamoto oita miyazaki kagoshima okinawa"
).split()

KYUTEI_UNIVERSITIES = [
    ("hokudai", "北海道大学"), ("tohoku", "東北大学"), ("kyodai", "京都大学"),
    ("osaka", "大阪大学"), ("nagoya", "名古屋大学"), ("kyushu", "九州大学"),
]

# /specialty/ のカード（既存の r9-card に合わせる）
SPECIALTY_CARDS = {
    "/specialty/chihou-kokkouritsu-juku/": (
        "地方国公立大学専門対策",
        "共通テストと二次の配分の型、何割必要かの考え方、記述の直し方、前期・後期と私立の併願、"
        "推薦、浪人、就職までを整理します。47都道府県から同じ料金で受講できます。"),
    "/specialty/kyutei-juku/": (
        "旧帝大専門対策",
        "東大・京大・阪大・名大・北大・東北大・九大の二次の性格を並べ、共通テストの足切り、"
        "記述の直し方、旧帝大の中での併願、浪人の判断を整理します。"),
    "/specialty/march-juku/": (
        "MARCH受験の塾",
        "明治・青山学院・立教・中央・法政の方式差から、塾で頼む範囲を1つに絞る考え方、"
        "集団・個別・オンラインの違い、始める時期、費用、併願設計をまとめます。"),
    "/specialty/sokei-juku/": (
        "早慶の塾",
        "早稲田13学部・慶應11学部の形式差、英語の比重、慶應の小論文、塾で頼む範囲、"
        "MARCH・上智との併願までを整理します。学部別ページへの導線つき。"),
    "/specialty/igakubu-juku/": (
        "医学部の塾",
        "医学部で頼める範囲と対象外の範囲、理科の分担の組み方、面接・小論文、浪人を前提にした"
        "費用、国公立・私立・地域枠の併願を整理します。"),
}

# /site-map/ の行（分野ごとの並びに合わせて置く）
SITEMAP_ANCHORS = [
    ("/specialty/kokkouritsu/", [
        ("/specialty/chihou-kokkouritsu-juku/", "地方国公立大学専門対策"),
        ("/specialty/kyutei-juku/", "旧帝大専門対策"),
    ]),
    ("/specialty/march/", [
        ("/specialty/march-juku/", "MARCH受験の塾"),
    ]),
    ("/specialty/waseda/", [
        ("/specialty/sokei-juku/", "早慶の塾"),
    ]),
    ("/specialty/igakubu-buntan/", [
        ("/specialty/igakubu-juku/", "医学部の塾"),
    ]),
    ("/study-guides/choosing-a-juku/", [
        ("/study-guides/juku-itsukara/", "大学受験の塾はいつから始めるか"),
        ("/study-guides/chugaku-juku-itsukara/", "中学受験の塾はいつから始めるか"),
        ("/study-guides/juku-hiyo-souba/", "塾の費用相場の読み方"),
        ("/study-guides/chugaku-juku-hiyo/", "中学受験の塾の費用"),
        ("/study-guides/koukou-juku-hiyo/", "高校受験の塾の費用"),
    ]),
    ("/study-guides/ima-kara-maniau/", [
        ("/study-guides/12gatsu-kara/", "大学受験を12月から始める"),
        ("/study-guides/kou3-aki-maniau/", "高3の秋から間に合うか"),
    ]),
    ("/study-guides/chugaku-juku-follow/", [
        ("/study-guides/chugaku-shou6-aki-nobinai/", "小6の秋に伸びないとき"),
    ]),
    ("/study-guides/koukou-juken-online-juku/", [
        ("/study-guides/koukou-naishin/", "高校受験の内申が足りないとき"),
        ("/study-guides/koukou-chu3-aki/", "中3の秋に伸びないとき"),
    ]),
]

# 文脈リンク（相手ページ, 差し込む位置の目印, 段落）。目印の直前に <p> を1つ置く。
REGION_INSERT = (
    "<p>地方の国公立大学を第一志望にする場合は、"
    '<a href="/specialty/chihou-kokkouritsu-juku/">地方国公立大学の専門対策</a>'
    "で、共通テストと二次の配分の型、前期・後期と私立の併願、推薦、就職までを見てください。"
    "旧帝大を視野に入れる場合は"
    '<a href="/specialty/kyutei-juku/">旧帝大の専門対策</a>'
    "で、7大学の二次の違いと足切りの確認を整理しています。</p>"
)

INSERTS = [
    # --- 旧帝大 ---------------------------------------------------------
    *(("specialty/%s/index.html" % slug, '<section id="faq">',
       "<p>同じ旧帝大の中での併願や、共通テストの足切りの考え方は"
       '<a href="/specialty/kyutei-juku/">旧帝大の専門対策</a>'
       "で7大学を並べて整理しています。あわせて、"
       '<a href="/specialty/chihou-kokkouritsu-juku/">地方国公立大学の専門対策</a>'
       "もご覧ください。</p>")
      for slug, _ in KYUTEI_UNIVERSITIES),
    ("specialty/todai-bunkei/index.html", '<section id="faq">',
     "<p>東大を含む旧帝大7大学の二次の違いと、共通テストの足切り、併願の組み方は"
     '<a href="/specialty/kyutei-juku/">旧帝大の専門対策</a>にまとめています。</p>'),
    # --- MARCH・早慶・医学部 ---------------------------------------------
    ("specialty/march/index.html", '<section id="faq">',
     "<p>MARCH志望で塾を探している場合は、"
     '<a href="/specialty/march-juku/">MARCH受験の塾</a>'
     "に、頼む範囲の絞り方、集団・個別・オンラインの違い、費用と始める時期を整理しています。</p>"),
    ("specialty/waseda/index.html", '<section id="faq">',
     "<p>早慶で塾を探している場合は、"
     '<a href="/specialty/sokei-juku/">早慶の塾</a>'
     "に、学部ごとの形式差、英語の比重、慶應の小論文、MARCHとの併願を整理しています。</p>"),
    ("specialty/keio/index.html", '<section id="faq">',
     "<p>慶應の小論文と英語を、塾でどう見てもらうかは"
     '<a href="/specialty/sokei-juku/">早慶の塾</a>'
     "にまとめています。学部ごとの形式差と、併願の組み方もあわせてご覧ください。</p>"),
    ("specialty/igakubu-buntan/index.html", '<section id="faq">',
     "<p>医学部で塾を探す場合の、頼める範囲と対象外の範囲、理科の分担、浪人を前提にした費用は"
     '<a href="/specialty/igakubu-juku/">医学部の塾</a>に整理しています。</p>'),
    ("specialty/keio-igaku/index.html", '<section id="faq">',
     "<p>医学部の理科を外部に任せ、英語・数学・小論文を塾で見る分担の組み方は"
     '<a href="/specialty/igakubu-juku/">医学部の塾</a>にまとめています。</p>'),
    # --- 国公立の受け皿 ---------------------------------------------------
    ("specialty/kokkouritsu/index.html", '<section id="faq">',
     "<p>地方の国公立大学を第一志望にする場合の配分と併願は"
     '<a href="/specialty/chihou-kokkouritsu-juku/">地方国公立大学の専門対策</a>に、'
     "旧帝大7大学の二次の違いは"
     '<a href="/specialty/kyutei-juku/">旧帝大の専門対策</a>にまとめています。</p>'),
    # --- 塾選びのガイドから、塾ページへ -----------------------------------
    ("study-guides/choosing-a-juku/index.html", '<section id="faq">',
     "<p>大学受験で塾を探す場合の、頼む範囲と費用は"
     '<a href="/specialty/march-juku/">MARCH受験の塾</a>・'
     '<a href="/specialty/sokei-juku/">早慶の塾</a>・'
     '<a href="/specialty/igakubu-juku/">医学部の塾</a>'
     "に、志望校別の考え方として整理しています。国公立は"
     '<a href="/specialty/chihou-kokkouritsu-juku/">地方国公立大学の専門対策</a>・'
     '<a href="/specialty/kyutei-juku/">旧帝大の専門対策</a>をご覧ください。</p>'),
    # --- 学習ガイド（大学受験） -------------------------------------------
    ("specialty/kou1-kou2/index.html", '<section id="faq">',
     "<p>塾を始める時期を学年で決めず、失点の種類で決める考え方は"
     '<a href="/study-guides/juku-itsukara/">大学受験の塾はいつから始めるか</a>に'
     "まとめています。</p>"),
    ("study-guides/choosing-a-juku/index.html", '<section id="faq">',
     "<p>始める時期は"
     '<a href="/study-guides/juku-itsukara/">大学受験の塾はいつから始めるか</a>・'
     '<a href="/study-guides/chugaku-juku-itsukara/">中学受験の塾はいつから始めるか</a>、'
     "費用は"
     '<a href="/study-guides/juku-hiyo-souba/">塾の費用相場の読み方</a>・'
     '<a href="/study-guides/chugaku-juku-hiyo/">中学受験の塾の費用</a>・'
     '<a href="/study-guides/koukou-juku-hiyo/">高校受験の塾の費用</a>'
     "で整理しています。</p>"),
    ("study-guides/private-tutoring-fees/index.html", '<section id="faq">',
     "<p>塾全体の費用相場と、支出した家庭の平均の読み方は"
     '<a href="/study-guides/juku-hiyo-souba/">塾の費用相場の読み方</a>に'
     "まとめています。</p>"),
    ("specialty/kou3-schedule/index.html", '<section id="faq">',
     "<p>12月からの6週間の組み方は"
     '<a href="/study-guides/12gatsu-kara/">大学受験を12月から始める</a>、'
     "秋からの判断は"
     '<a href="/study-guides/kou3-aki-maniau/">高3の秋から間に合うか</a>に'
     "まとめています。</p>"),
    ("study-guides/ima-kara-maniau/index.html", '<section id="faq">',
     "<p>12月から始める場合の6週間の組み方は"
     '<a href="/study-guides/12gatsu-kara/">大学受験を12月から始める</a>、'
     "高3の秋の判断は"
     '<a href="/study-guides/kou3-aki-maniau/">高3の秋から間に合うか</a>に'
     "まとめています。</p>"),
    ("study-guides/kyotsu-test-last-week/index.html", '<section id="faq">',
     "<p>12月から共通テストまでの6週間の組み方は"
     '<a href="/study-guides/12gatsu-kara/">大学受験を12月から始める</a>に'
     "まとめています。</p>"),
    ("study-guides/kakomon-start-timing/index.html", '<section id="faq">',
     "<p>秋からの過去問の使い方は"
     '<a href="/study-guides/kou3-aki-maniau/">高3の秋から間に合うか</a>、'
     "中3の秋の進め方は"
     '<a href="/study-guides/koukou-chu3-aki/">中3の秋に伸びないとき</a>に'
     "まとめています。</p>"),
    # --- 学習ガイド（中学受験・高校受験） ---------------------------------
    ("junior-high-exam/index.html", '<section id="juku-follow">',
     "<p>塾を始める時期は"
     '<a href="/study-guides/chugaku-juku-itsukara/">中学受験の塾はいつから始めるか</a>、'
     "費用は"
     '<a href="/study-guides/chugaku-juku-hiyo/">中学受験の塾の費用</a>、'
     "小6の秋の立て直しは"
     '<a href="/study-guides/chugaku-shou6-aki-nobinai/">小6の秋に伸びないとき</a>に'
     "まとめています。</p>"),
    ("study-guides/chugaku-juku-follow/index.html", '<section id="sec-9">',
     "<p>小6の秋に伸びないときの原因の分け方は"
     '<a href="/study-guides/chugaku-shou6-aki-nobinai/">小6の秋に伸びないとき</a>、'
     "塾を始める時期は"
     '<a href="/study-guides/chugaku-juku-itsukara/">中学受験の塾はいつから始めるか</a>に'
     "まとめています。</p>"),
    ("study-guides/juku-yametai/index.html", '<section id="faq">',
     "<p>小6の秋に伸びないときの原因と直す順番は"
     '<a href="/study-guides/chugaku-shou6-aki-nobinai/">小6の秋に伸びないとき</a>に'
     "まとめています。</p>"),
    ("study-guides/parents-koekake/index.html", '<section id="faq">',
     "<p>小6の秋に伸びないときの家庭の役割分担は"
     '<a href="/study-guides/chugaku-shou6-aki-nobinai/">小6の秋に伸びないとき</a>に'
     "まとめています。</p>"),
    ("study-guides/koukou-juken-online-juku/index.html", '<section id="faq">',
     "<p>高校受験の費用は"
     '<a href="/study-guides/koukou-juku-hiyo/">高校受験の塾の費用</a>、'
     "内申の計算と上げ方は"
     '<a href="/study-guides/koukou-naishin/">高校受験の内申が足りないとき</a>、'
     "中3の秋の立て直しは"
     '<a href="/study-guides/koukou-chu3-aki/">中3の秋に伸びないとき</a>に'
     "まとめています。</p>"),
    ("study-guides/junior-high-online-tutoring/index.html", '<section id="faq">',
     "<p>高校受験の中学生の学習管理は"
     '<a href="/study-guides/koukou-juku-hiyo/">高校受験の塾の費用</a>・'
     '<a href="/study-guides/koukou-naishin/">高校受験の内申が足りないとき</a>・'
     '<a href="/study-guides/koukou-chu3-aki/">中3の秋に伸びないとき</a>に'
     "まとめています。</p>"),
    ("study-guides/koukou-naishin/index.html", '<section id="faq">',
     "<p>中3の秋の進め方は"
     '<a href="/study-guides/koukou-chu3-aki/">中3の秋に伸びないとき</a>、'
     "費用は"
     '<a href="/study-guides/koukou-juku-hiyo/">高校受験の塾の費用</a>に'
     "まとめています。</p>"),
    ("specialty/kou3-schedule/index.html", '<section id="faq">',
     "<p>塾を始める時期の判断は"
     '<a href="/study-guides/juku-itsukara/">大学受験の塾はいつから始めるか</a>に'
     "まとめています。</p>"),
]


# --------------------------------------------------------------------------- #
def bump_dates(raw: str) -> str:
    m = re.search(r'<meta content="(\d{4}-\d{2}-\d{2})" name="last-modified"/>', raw)
    prev = m.group(1) if m else None
    raw = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                 lambda mm: mm.group(1) + TODAY + mm.group(2), raw)
    for d in set(re.findall(r'"dateModified": ?"(\d{4}-\d{2}-\d{2})"', raw)):
        raw = raw.replace(f'"dateModified":"{d}"', f'"dateModified":"{TODAY}"')
        raw = raw.replace(f'"dateModified": "{d}"', f'"dateModified": "{TODAY}"')
    if prev and prev != TODAY:
        y, mo, d = (int(x) for x in TODAY.split("-"))
        raw = re.sub(r'更新日：<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                     f'更新日：<time datetime="{TODAY}">{y}年{mo}月{d}日</time>', raw)
    return raw


def insert_before(raw: str, anchor: str, block: str) -> str:
    i = raw.find(anchor)
    if i < 0:
        raise SystemExit(f"anchor not found: {anchor[:60]}")
    return raw[:i] + block + raw[i:]


def add_specialty_card(raw: str, url: str, title: str, desc: str) -> str:
    card = (f'<article class="r9-card"><h3><a href="{url}">{title}</a></h3>'
            f"<p>{desc}</p></article>")
    if f'<a href="{url}">' in raw:
        return raw
    anchor = '<section id="pages">'
    i = raw.find(anchor)
    if i < 0:
        raise SystemExit("specialty #pages not found")
    grid = raw.find('<div class="r9-card-grid">', i)
    if grid < 0:
        raise SystemExit("specialty card grid not found")
    # カードグリッドの直後に足す（先頭に並ぶ）
    return raw[:grid + len('<div class="r9-card-grid">')] + card + \
        raw[grid + len('<div class="r9-card-grid">'):]


def add_specialty_itemlist(raw: str) -> str:
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
    if not m:
        raise SystemExit("specialty JSON-LD not found")
    data = json.loads(m.group(1))
    for node in data.get("@graph", []):
        if node.get("@type") == "ItemList" and str(node.get("@id", "")).endswith("#itemlist"):
            items = node["itemListElement"]
            have = {it.get("url") for it in items}
            for url, (title, _) in SPECIALTY_CARDS.items():
                if SITE + url in have:
                    continue
                items.append({"@type": "ListItem", "position": len(items) + 1,
                              "url": SITE + url, "name": title})
            for i, it in enumerate(items, 1):
                it["position"] = i
            node["numberOfItems"] = len(items)
            payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
            return raw[:m.start(1)] + payload + raw[m.end(1):]
    raise SystemExit("specialty ItemList node not found")


def add_hub_cards(raw: str) -> str:
    cards = []
    plan = {
        "/study-guides/juku-itsukara/": ("choice", "塾選び", "大学受験の塾はいつから｜学年別の判断基準",
                                         "始める時期を、失点の種類と学年から整理します。"),
        "/study-guides/chugaku-juku-itsukara/": ("choice", "塾選び", "中学受験の塾はいつから｜小4・小5・小6の判断",
                                                 "新小4・小5・小6の始め方と範囲の絞り方。"),
        "/study-guides/juku-hiyo-souba/": ("choice", "塾選び", "塾の費用相場｜文部科学省の調査から読み方",
                                           "平均の読み方と、月謝の比べ方。"),
        "/study-guides/chugaku-juku-hiyo/": ("choice", "塾選び", "中学受験の塾の費用｜内訳と総額の出し方",
                                             "月謝・講習・教材・受験料の総額の出し方。"),
        "/study-guides/koukou-juku-hiyo/": ("choice", "塾選び", "高校受験の塾の費用｜平均と払えないときの選択",
                                            "中3で増える費用と、助成・見直しの順番。"),
        "/study-guides/12gatsu-kara/": ("planning", "計画・復習", "大学受験を12月から始める｜6週間の組み方",
                                        "共通テストまでの6週間で、点になる順に絞る。"),
        "/study-guides/kou3-aki-maniau/": ("planning", "計画・復習", "高3の秋から間に合うか｜9〜11月の判断基準",
                                           "判定ではなく、失点の種類で決める手順。"),
        "/study-guides/chugaku-shou6-aki-nobinai/": ("planning", "計画・復習", "小6の秋に伸びない｜原因と手順",
                                                     "原因を5つに分け、直す順番を決める。"),
        "/study-guides/koukou-naishin/": ("strategy", "受験戦略", "高校受験の内申が足りない｜計算と上げ方",
                                          "45点満点の計算と、上げやすい順。"),
        "/study-guides/koukou-chu3-aki/": ("planning", "計画・復習", "中3の秋に伸びない｜間に合わないと感じたら",
                                           "定期テストと模試を分け、11月までに決める。"),
    }
    import re as _re
    for spec in B.GUIDE_PAGES_B + D.GUIDE_PAGES_C:
        url = spec["path"]
        cat, label, heading, short = plan[url]
        card = (
            f'<article class="r17-guide-card" data-r17-card data-category="{cat}">'
            f'<span class="r17-category">{label}</span>'
            f'<h3><a href="{url}">{heading}｜黒田塾</a></h3>'
            f"<p>{short}</p></article>")
        pat = _re.compile(r'<article class="r17-guide-card" data-r17-card data-category="[^"]*">'
                          r'<span class="r17-category">[^<]*</span><h3><a href="'
                          + _re.escape(url) + r'">.*?</article>', _re.S)
        m = pat.search(raw)
        if m:
            if m.group(0) != card:
                raw = raw[:m.start()] + card + raw[m.end():]
            continue
        cards.append(card)
    if not cards:
        n = raw.count('<article class="r17-guide-card"')
        return re.sub(r'>\d+件のガイドを掲載しています。', f'>{n}件のガイドを掲載しています。', raw)
    i = raw.find('<div class="r17-guides">')
    if i < 0:
        raise SystemExit("study-guides grid not found")
    start = i + len('<div class="r17-guides">')
    raw = raw[:start] + "".join(cards) + raw[start:]
    n = raw.count('<article class="r17-guide-card"')
    raw = re.sub(r'>\d+件のガイドを掲載しています。', f'>{n}件のガイドを掲載しています。', raw)
    return raw


def add_sitemap_rows(raw: str) -> str:
    for anchor_url, rows in SITEMAP_ANCHORS:
        anchor = f'<li><a href="{anchor_url}">'
        if anchor not in raw:
            raise SystemExit(f"site-map anchor not found: {anchor_url}")
        i = raw.find(anchor)
        end = raw.find("</li>", i) + len("</li>")
        block = "".join(
            f'<li><a href="{u}">{t}</a></li>'
            for u, t in rows if f'<a href="{u}">' not in raw)
        raw = raw[:end] + block + raw[end:]
    return raw


# --------------------------------------------------------------------------- #
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    titles = set()
    paths = set()
    for spec in PAGES:
        C.check_spec(spec)
        assert spec["title"] not in titles, spec["title"]
        assert spec["path"] not in paths, spec["path"]
        titles.add(spec["title"])
        paths.add(spec["path"])
        width = sum(2 if ord(ch) > 0x2E7F else 1 for ch in spec["title"])
        assert width <= 66, (width, spec["title"])

    # 1) ページ本体
    # ※ 第47弾で /specialty/sokei-juku/・/kyutei-juku/・/chihou-kokkouritsu-juku/ の
    #   正規ページへ統合済み。統合済みマーカーがあるページは上書きしない。
    for spec in PAGES:
        html = C.render(spec)
        target = PUBLIC / spec["path"].strip("/") / "index.html"
        if target.exists() and "r47:merged" in target.read_text(encoding="utf-8"):
            print(f"skip（第47弾で統合済み）: {spec['path']}")
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        if args.check:
            print(f"{spec['path']}: {len(html)} chars (not written)")
        else:
            target.write_text(html, encoding="utf-8")
            print(f"wrote {spec['path']} ({len(html)} chars)")

    if args.check:
        return 0

    # 1.5) 新設した15ページにだけCRO部品を当てる（r27 → r28）
    import line_cro_r27 as r27  # noqa: E402
    import line_cro_r28 as r28  # noqa: E402
    for spec in PAGES:
        p = PUBLIC / spec["path"].strip("/") / "index.html"
        url = spec["path"]
        raw = p.read_text(encoding="utf-8")
        new = r28.apply_page(p, r27.apply_page(p, raw, url), url)
        if new != raw:
            p.write_text(new, encoding="utf-8")
            print(f"cro: {url}")

    # 2) /specialty/ のカードと ItemList
    p = PUBLIC / "specialty" / "index.html"
    raw = p.read_text(encoding="utf-8")
    new = raw
    for url, (title, desc) in SPECIALTY_CARDS.items():
        new = add_specialty_card(new, url, title, desc)
    new = add_specialty_itemlist(new)
    if new != raw:
        p.write_text(bump_dates(new), encoding="utf-8")
        print("update: specialty/index.html (cards + ItemList)")

    # 3) /study-guides/ のカード
    p = PUBLIC / "study-guides" / "index.html"
    raw = p.read_text(encoding="utf-8")
    new = add_hub_cards(raw)
    if new != raw:
        p.write_text(bump_dates(new), encoding="utf-8")
        print("update: study-guides/index.html (cards)")

    # 4) /site-map/
    p = PUBLIC / "site-map" / "index.html"
    raw = p.read_text(encoding="utf-8")
    new = add_sitemap_rows(raw)
    if new != raw:
        p.write_text(bump_dates(new), encoding="utf-8")
        print("update: site-map/index.html")

    # 5) 47都道府県ページ → 地方国公立・旧帝大
    n = 0
    for pref in PREFECTURES:
        p = PUBLIC / "specialty" / pref / "index.html"
        raw = p.read_text(encoding="utf-8")
        if "/specialty/chihou-kokkouritsu-juku/" in raw:
            continue
        anchor = "</section><!-- r27:uni-links:end -->"
        if anchor not in raw:
            raise SystemExit(f"region anchor not found: {pref}")
        new = bump_dates(raw.replace(anchor, REGION_INSERT + anchor, 1))
        p.write_text(new, encoding="utf-8")
        n += 1
    print(f"update: {n} prefecture pages -> chihou-kokuritsu")

    # 6) 文脈リンク
    n = 0
    for rel, anchor, block in INSERTS:
        p = PUBLIC / rel
        raw = p.read_text(encoding="utf-8")
        # 同じ段落が既にある場合はスキップ（hrefの重複で判定）
        href = re.search(r'href="(/[^"]+)"', block)
        if href and block.split("<p>")[1][:40] in raw:
            continue
        new = bump_dates(insert_before(raw, anchor, block))
        p.write_text(new, encoding="utf-8")
        n += 1
    print(f"update: {n} contextual link insertions")

    total = 0
    for spec in PAGES:
        raw = (PUBLIC / spec["path"].strip("/") / "index.html").read_text(encoding="utf-8")
        m = re.search(r"<main.*?</main>", raw, re.S)
        text = re.sub(r"<[^>]+>", "", m.group(0)) if m else ""
        total += len(re.sub(r"\s+", "", text))
    print(f"15 pages: {total:,} chars of body text")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
