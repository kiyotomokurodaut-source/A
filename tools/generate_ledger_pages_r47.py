#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第47弾: 検索ワード台帳の「即ページ化30件」のうち後半15ページ（#16〜#30）を一括生成する。

    python3 tools/generate_ledger_pages_r47.py            # 生成して導線も入れる
    python3 tools/generate_ledger_pages_r47.py --check    # 生成せずに前提だけ確認

作るページ:

    /study-guides/juku-yametai-tsutaekata/   塾 辞めたい 伝え方
    /study-guides/juku-yameru-timing/        塾 辞める タイミング
    /study-guides/tenjuku-demerit/           塾 転塾 デメリット
    /study-guides/online-vs-taimen/          塾 オンライン 対面 比較
    /study-guides/juku-tsuiteikenai/         塾 ついていけない
    /study-guides/shiteikou-hyotei-tarinai/  指定校推薦 評定 足りない
    /study-guides/koubo-suisen-taisaku/      公募推薦 対策
    /study-guides/shibou-riyusho-reibun/     志望理由書 例文
    /study-guides/koukou-mensetsu/           高校受験 面接 対策
    /study-guides/gakuhi/                    大学受験 学費
    /specialty/ashikiri/                     旧帝大 共通テスト 足切り
    /specialty/march-gokakusaiteiten/        MARCH 合格最低点
    /specialty/soukei-gokakusaiteiten/       早慶 合格最低点
    /study-guides/juku-awanai-sign/          塾 合わない サイン
    /study-guides/juku-iminashi/             塾 意味ない 言われる

導線:
* /study-guides/ のカード（分類は既存の選択肢に合わせる）
* /specialty/ のカードと ItemList
* /site-map/ の一覧
* 既存ページからの文脈リンク（INSERTS）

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

import ledger_r47_common as C  # noqa: E402
import ledger_r47_pages_a as A  # noqa: E402
import ledger_r47_pages_b as B  # noqa: E402
import ledger_r47_pages_c as D  # noqa: E402

PAGES = A.PAGES + B.PAGES + D.PAGES
SITE = C.SITE
TODAY = C.TODAY

SPECIALTY_CARDS = {
    "/specialty/ashikiri/": (
        "共通テストの足切り対策",
        "第1段階選抜の仕組み、要項での確認先、基準の公表状況、医学部の足切り、"
        "目標点の決め方と自己採点後の動きを整理します。"),
    "/specialty/march-gokakusaiteiten/": (
        "MARCHの合格最低点",
        "明治・青山学院・立教・中央・法政の合格最低点を、どこで確認し、どう目標点に変えるか。"
        "方式ごとの違いと得点調整の読み方もまとめます。"),
    "/specialty/soukei-gokakusaiteiten/": (
        "早慶の合格最低点",
        "早稲田・慶應の合格最低点を学部・方式別に読む方法。小論文がある学部の配点、"
        "得点調整と補欠、目標点への変換を整理します。"),
}

GUIDE_CARDS = {
    "/study-guides/juku-yametai-tsutaekata/": ("choice", "塾選び",
                                               "塾を辞めたいときの伝え方",
                                               "親・先生への例文と手続き。"),
    "/study-guides/juku-yameru-timing/": ("choice", "塾選び",
                                          "塾を辞めるタイミング",
                                          "3つの軸と学年別の区切り。"),
    "/study-guides/tenjuku-demerit/": ("choice", "塾選び",
                                       "転塾のデメリット",
                                       "費用・進度・人間関係の3つ。"),
    "/study-guides/online-vs-taimen/": ("choice", "塾選び",
                                        "オンラインと対面の比較",
                                        "6軸の比較と向き不向き。"),
    "/study-guides/juku-tsuiteikenai/": ("choice", "塾選び",
                                         "塾についていけないとき",
                                         "原因4つと立て直しの順番。"),
    "/study-guides/shiteikou-hyotei-tarinai/": ("choice", "推薦・総合型",
                                                "指定校推薦の評定が足りないとき",
                                                "計算の確かめと選択肢。"),
    "/study-guides/koubo-suisen-taisaku/": ("choice", "推薦・総合型",
                                            "公募推薦の対策",
                                            "条件・選考・書類の順番。"),
    "/study-guides/shibou-riyusho-reibun/": ("choice", "推薦・総合型",
                                             "志望理由書の例文",
                                             "型と字数配分、NG例。"),
    "/study-guides/koukou-mensetsu/": ("choice", "推薦・総合型",
                                       "高校受験の面接対策",
                                       "質問例と作文の型。"),
    "/study-guides/gakuhi/": ("support", "保護者・学習支援",
                              "大学受験の学費",
                              "総額の出し方と奨学金。"),
    "/study-guides/juku-awanai-sign/": ("choice", "塾選び",
                                        "塾が合わないサイン",
                                        "4つのサインと見極め。"),
    "/study-guides/juku-iminashi/": ("choice", "塾選び",
                                     "塾は意味ないと言われる理由",
                                     "通う意味と費用対効果。"),
}

SITEMAP_AFTER = {
    "/specialty/kyutei-juku/": [
        ("/specialty/ashikiri/", "共通テストの足切り対策"),
    ],
    "/specialty/march-juku/": [
        ("/specialty/march-gokakusaiteiten/", "MARCHの合格最低点"),
    ],
    "/specialty/sokei-juku/": [
        ("/specialty/soukei-gokakusaiteiten/", "早慶の合格最低点"),
    ],
    "/study-guides/juku-yametai/": [
        ("/study-guides/juku-yametai-tsutaekata/", "塾を辞めたいときの伝え方"),
        ("/study-guides/juku-yameru-timing/", "塾を辞めるタイミング"),
        ("/study-guides/tenjuku-demerit/", "転塾のデメリット"),
        ("/study-guides/juku-awanai-sign/", "塾が合わないサイン"),
        ("/study-guides/juku-iminashi/", "塾は意味ないと言われる理由"),
        ("/study-guides/juku-tsuiteikenai/", "塾についていけないとき"),
        ("/study-guides/online-vs-taimen/", "オンラインと対面の比較"),
    ],
    "/study-guides/shibou-riyusho/": [
        ("/study-guides/shibou-riyusho-reibun/", "志望理由書の例文"),
        ("/study-guides/koubo-suisen-taisaku/", "公募推薦の対策"),
        ("/study-guides/shiteikou-hyotei-tarinai/", "指定校推薦の評定が足りないとき"),
    ],
    "/study-guides/juku-hiyo-souba/": [
        ("/study-guides/gakuhi/", "大学受験の学費"),
    ],
    "/study-guides/mensetsu-taisaku/": [
        ("/study-guides/koukou-mensetsu/", "高校受験の面接対策"),
    ],
}

# 既存ページへ足す文脈リンク（対象, 差し込む段落）
INSERTS = [
    ("study-guides/choosing-a-juku/index.html",
     "<p>学費まで含めて比べる場合は"
     '<a href="/study-guides/gakuhi/">大学受験の学費</a>で、'
     "国公立と私立の総額、奨学金と減免を整理しています。あわせて"
     '<a href="/study-guides/juku-iminashi/">塾は意味ないと言われる理由</a>で、'
     "通う意味の確かめ方もご覧ください。</p>"),
    ("study-guides/tenjuku-demerit/index.html",
     "<p>移った先でも同じ理由で伸びない場合は"
     '<a href="/study-guides/juku-iminashi/">塾は意味ないと言われる理由</a>と'
     '<a href="/study-guides/juku-awanai-sign/">塾が合わないサイン</a>で、'
     "目的・復習・相性の3つから確かめてください。</p>"),
    ("study-coaching/index.html",
     "<p>塾に通う意味を確かめたい場合は"
     '<a href="/study-guides/juku-iminashi/">塾は意味ないと言われる理由</a>で、'
     "目的・復習・答案・費用の4つから棚卸しできます。</p>"),
    ("study-guides/juku-yametai/index.html",
     "<p>辞める意思が固まってきたら、伝え方と手順は"
     '<a href="/study-guides/juku-yametai-tsutaekata/">塾を辞めたいときの伝え方</a>、'
     "時期の判断は"
     '<a href="/study-guides/juku-yameru-timing/">塾を辞めるタイミング</a>、'
     "移る前の注意は"
     '<a href="/study-guides/tenjuku-demerit/">転塾のデメリット</a>に'
     "まとめています。</p>"),
    ("study-guides/seiseki-agaranai/index.html",
     "<p>塾に通っているのに変化が出ない場合は、"
     '<a href="/study-guides/juku-iminashi/">塾は意味ないと言われる理由</a>と'
     '<a href="/study-guides/juku-tsuiteikenai/">塾についていけないとき</a>で、'
     "目的・復習・答案の3つから確かめてください。</p>"),
    ("study-guides/choosing-a-juku/index.html",
     "<p>通う形式で迷う場合は"
     '<a href="/study-guides/online-vs-taimen/">オンラインと対面の比較</a>、'
     "合うかどうかの見極めは"
     '<a href="/study-guides/juku-awanai-sign/">塾が合わないサイン</a>を'
     "あわせてご覧ください。</p>"),
    ("study-guides/suisen-hyotei-heikin/index.html",
     "<p>評定が足りない場合の立て直しは"
     '<a href="/study-guides/shiteikou-hyotei-tarinai/">指定校推薦の評定が足りないとき</a>、'
     "公募推薦の準備は"
     '<a href="/study-guides/koubo-suisen-taisaku/">公募推薦の対策</a>に'
     "まとめています。</p>"),
    ("study-guides/shibou-riyusho/index.html",
     "<p>構成の例と字数配分は"
     '<a href="/study-guides/shibou-riyusho-reibun/">志望理由書の例文</a>に'
     "まとめています。学部別の材料の作り方もあわせてご覧ください。</p>"),
    ("study-guides/mensetsu-taisaku/index.html",
     "<p>高校受験の面接と作文は"
     '<a href="/study-guides/koukou-mensetsu/">高校受験の面接対策</a>に'
     "まとめています。公立高校の実施形式と配点の確認から始めてください。</p>"),
    ("study-guides/koukou-juken-online-juku/index.html",
     "<p>面接と作文の準備は"
     '<a href="/study-guides/koukou-mensetsu/">高校受験の面接対策</a>、'
     "授業についていけないときは"
     '<a href="/study-guides/juku-tsuiteikenai/">塾についていけないとき</a>を'
     "あわせてご覧ください。</p>"),
    ("study-guides/private-tutoring-fees/index.html",
     "<p>家庭教師や個別指導の費用と、大学の学費を同じ表で見る場合は"
     '<a href="/study-guides/gakuhi/">大学受験の学費</a>をご覧ください。</p>'),
    ("study-guides/online-tutoring-fees/index.html",
     "<p>費用を比べる順番は"
     '<a href="/study-guides/gakuhi/">大学受験の学費</a>で、'
     "卒業までの総額に直してから検討すると分かりやすくなります。</p>"),
    ("junior-high-exam/index.html",
     "<p>中学生のお子さんの面接・作文は"
     '<a href="/study-guides/koukou-mensetsu/">高校受験の面接対策</a>に'
     "まとめています。</p>"),
    ("study-guides/koukou-chu3-aki/index.html",
     "<p>推薦を視野に入れる場合は"
     '<a href="/study-guides/koukou-mensetsu/">高校受験の面接対策</a>で、'
     "志望理由と作文の準備をあわせて進めてください。</p>"),
    ("study-guides/koukou-juku-hiyo/index.html",
     "<p>高校卒業後の学費は"
     '<a href="/study-guides/gakuhi/">大学受験の学費</a>で、'
     "国公立と私立の総額、奨学金と減免をまとめています。</p>"),
    ("study-guides/private-tutoring-fees/index.html",
     "<p>通塾とオンラインの費用差は"
     '<a href="/study-guides/online-vs-taimen/">オンラインと対面の比較</a>で、'
     "交通費と時間を含めた比べ方を整理しています。</p>"),
    ("specialty/march/index.html",
     "<p>志望学部の合格最低点は"
     '<a href="/specialty/march-gokakusaiteiten/">MARCHの合格最低点</a>で、'
     "公表資料の読み方と目標点への変換をまとめています。</p>"),
    ("specialty/waseda/index.html",
     "<p>学部・方式ごとの合格最低点は"
     '<a href="/specialty/soukei-gokakusaiteiten/">早慶の合格最低点</a>に'
     "整理しています。</p>"),
    ("specialty/keio/index.html",
     "<p>小論文を含めた合格最低点の読み方は"
     '<a href="/specialty/soukei-gokakusaiteiten/">早慶の合格最低点</a>に'
     "まとめています。</p>"),
    ("specialty/igakubu-juku/index.html",
     "<p>医学部の共通テスト足切りの考え方は"
     '<a href="/specialty/ashikiri/">共通テストの足切り対策</a>に'
     "まとめています。</p>"),
    ("specialty/march-juku/index.html",
     "<p>合格最低点の読み方と目標点への変換は"
     '<a href="/specialty/march-gokakusaiteiten/">MARCHの合格最低点</a>に'
     "まとめています。</p>"),
]


def bump_dates(raw: str) -> str:
    m = re.search(r'<meta content="(\d{4}-\d{2}-\d{2})" name="last-modified"/>', raw)
    prev = m.group(1) if m else None
    raw = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                 lambda mm: mm.group(1) + TODAY + mm.group(2), raw)
    for d in set(re.findall(r'"dateModified": ?"(\d{4}-\d{2}-\d{2})"', raw)):
        raw = raw.replace(f'"dateModified":"{d}"', f'"dateModified":"{TODAY}"')
        raw = raw.replace(f'"dateModified": "{d}"', f'"dateModified": "{TODAY}"')
    if prev and prev != TODAY:
        raw = re.sub(r'更新日：<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                     f'更新日：<time datetime="{TODAY}">2026年12月1日</time>', raw)
    return raw


def add_specialty_card(raw: str, url: str, title: str, desc: str) -> str:
    if f'<a href="{url}">' in raw:
        return raw
    card = (f'<article class="r9-card"><h3><a href="{url}">{title}</a></h3>'
            f"<p>{desc}</p></article>")
    i = raw.find('<section id="pages">')
    if i < 0:
        raise SystemExit("specialty #pages not found")
    grid = raw.find('<div class="r9-card-grid">', i)
    if grid < 0:
        raise SystemExit("specialty card grid not found")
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
    for url, (cat, label, heading, short) in GUIDE_CARDS.items():
        card = (f'<article class="r17-guide-card" data-r17-card data-category="{cat}">'
                f'<span class="r17-category">{label}</span>'
                f'<h3><a href="{url}">{heading}｜黒田塾</a></h3>'
                f"<p>{short}</p></article>")
        pat = re.compile(r'<article class="r17-guide-card" data-r17-card data-category="[^"]*">'
                         r'<span class="r17-category">[^<]*</span><h3><a href="'
                         + re.escape(url) + r'">.*?</article>', re.S)
        if pat.search(raw):
            continue
        cards.append(card)
    if cards:
        i = raw.find('<div class="r17-guides">')
        if i < 0:
            raise SystemExit("study-guides grid not found")
        start = i + len('<div class="r17-guides">')
        raw = raw[:start] + "".join(cards) + raw[start:]
    n = raw.count('<article class="r17-guide-card"')
    return re.sub(r'>\d+件のガイドを掲載しています。', f'>{n}件のガイドを掲載しています。', raw)


def add_sitemap_rows(raw: str) -> str:
    for anchor_url, rows in SITEMAP_AFTER.items():
        anchor = f'<li><a href="{anchor_url}">'
        if anchor not in raw:
            print(f"  skip site-map anchor: {anchor_url}")
            continue
        i = raw.find(anchor)
        end = raw.find("</li>", i) + len("</li>")
        block = "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in rows
                        if f'<a href="{u}">' not in raw)
        raw = raw[:end] + block + raw[end:]
    return raw


def insert_before(raw: str, anchor: str, block: str) -> str:
    i = raw.find(anchor)
    if i < 0:
        raise SystemExit(f"anchor not found: {anchor[:60]}")
    return raw[:i] + block + raw[i:]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    titles, paths = set(), set()
    for spec in PAGES:
        C.check_spec(spec)
        assert spec["conclusion"], spec["path"]
        assert spec["title"] not in titles, spec["title"]
        assert spec["path"] not in paths, spec["path"]
        titles.add(spec["title"])
        paths.add(spec["path"])
        width = sum(2 if ord(ch) > 0x2E7F else 1 for ch in spec["title"])
        assert width <= 66, (width, spec["title"])

    # 1) ページ本体
    rendered: list[tuple[dict, str, Path]] = []
    total = 0
    problems = []
    for spec in PAGES:
        html = C.render(spec)
        target = PUBLIC / spec["path"].strip("/") / "index.html"
        total += len(C.body_text(html))
        problems += [f"{spec['path']}: {p}" for p in C.audit(spec, html)]
        rendered.append((spec, html, target))
        if args.check:
            print(f"{spec['path']}: {len(C.body_text(html))}字 (not written)")
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(html, encoding="utf-8")
            print(f"wrote {spec['path']} ({len(C.body_text(html))}字)")

    print(f"15 pages: {total:,}字")
    if problems:
        print("品質基準の不足:")
        for p in problems:
            print("  -", p)
        if args.check:
            return 1

    if args.check:
        return 0

    # 2) 新設15ページにだけCRO部品を当てる（r27 → r28）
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

    # 3) /specialty/ のカードと ItemList
    p = PUBLIC / "specialty" / "index.html"
    raw = p.read_text(encoding="utf-8")
    new = raw
    for url, (title, desc) in SPECIALTY_CARDS.items():
        new = add_specialty_card(new, url, title, desc)
    new = add_specialty_itemlist(new)
    if new != raw:
        p.write_text(bump_dates(new), encoding="utf-8")
        print("update: specialty/index.html (cards + ItemList)")

    # 4) /study-guides/ のカード
    p = PUBLIC / "study-guides" / "index.html"
    raw = p.read_text(encoding="utf-8")
    new = add_hub_cards(raw)
    if new != raw:
        p.write_text(bump_dates(new), encoding="utf-8")
        print("update: study-guides/index.html (cards)")

    # 5) /site-map/
    p = PUBLIC / "site-map" / "index.html"
    raw = p.read_text(encoding="utf-8")
    new = add_sitemap_rows(raw)
    if new != raw:
        p.write_text(bump_dates(new), encoding="utf-8")
        print("update: site-map/index.html")

    # 6) 既存ページからの文脈リンク
    n = 0
    for rel, block in INSERTS:
        p = PUBLIC / rel
        if not p.exists():
            print(f"  skip insert (missing): {rel}")
            continue
        raw = p.read_text(encoding="utf-8")
        if '<section id="faq">' not in raw:
            print(f"  skip insert (no faq anchor): {rel}")
            continue
        href = re.search(r'href="(/[^"]+)"', block).group(1)
        if f'<a href="{href}">' in raw:
            continue
        p.write_text(bump_dates(insert_before(raw, '<section id="faq">', block)),
                     encoding="utf-8")
        n += 1
    print(f"update: {n} contextual link insertions")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
