#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第73弾（2026-12-15）: 受講形態に「オンライン集団授業」「東京都内での対面授業・出講（応相談）」を追記する。

    python3 tools/s73_formats.py           # 適用（冪等）
    python3 tools/s73_formats.py --check   # 書かずに適用状況だけ確認（未適用があれば exit 1）

本人の指示（2026-12-15 19:32「集団授業(オンライン)にも対応、都内なら対面も」）と、
同日20:31の「ok（サイトにも追記してよい）」に基づく。

方針:
* 料金の正本（PRICING の5プラン）はオンライン個別指導の月額のまま動かさない。
  集団授業・対面授業は人数・回数・場所で条件が変わるため「応相談・個別見積り」とし、
  新しい金額を作らない。
* 常設の教室・校舎はない（hasClassroom=False のまま）。対面は「出講」の形と書き、
  個人の住所（番地）・電話番号は出さない。
* サイト全体で「オンライン専業」は維持し、対面は東京都内の応相談として例外を明示する。
* 料金ページの本文・要点・目次・説明文・構造化データ（Service）を同じ内容で揃える。
* 事実として「対面授業は行っていません」と書いていたページだけを直し、日付
  （last-modified / dateModified / 更新日）を更新する。

適用順: Muse の生成ツールが後から書き戻すことがあるため、生成元
（tools/aio_facts_r25.py・tools/r80_pages.py・tools/r59_faq.py）も同じ文面に直す。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-12-15"
TODAY_JP = "2026年12月15日"

# ---------------------------------------------------------------- 1. 料金ページ
PRICING_BULLET_OLD = "<li>いずれも税込。地域や志望校によって料金は変わらない</li></ul>"
PRICING_BULLET_NEW = (
    "<li>いずれも税込。地域や志望校によって料金は変わらない</li>"
    "<li>標準はオンライン個別指導。オンライン集団授業と、東京都内での対面授業・出講も応相談で対応する</li></ul>"
)

PRICING_INTRO_OLD = "年間一括も用意しています。</p>"
PRICING_INTRO_NEW = (
    "年間一括も用意しています。標準はオンライン個別指導で、"
    "オンライン集団授業と、東京都内での対面授業・出講も応相談で対応します。</p>"
)

PRICING_TOC_OLD = '<li><a href="#scope">科目・受講方法も先に確認できます</a></li>'
PRICING_TOC_NEW = (
    '<li><a href="#formats">受講形態（集団・対面は応相談）</a></li>'
    '<li><a href="#scope">科目・受講方法も先に確認できます</a></li>'
)

PRICING_FORMATS_SECTION = (
    '<section id="formats">'
    "<h2>受講形態｜オンライン個別・オンライン集団・都内の対面（応相談）</h2>"
    '<p class="s58-island">標準はオンラインの個別指導です。オンラインの集団授業と、'
    "東京都内での対面授業・出講にも、応相談で対応します。</p>"
    "<p>上の5プランは、ビデオ通話のオンライン個別指導（1対1）の月額です。"
    "集団授業と対面授業は、人数・回数・場所・期間で条件が変わるため、"
    "内容を確認したうえで個別にお見積りします。担当は、どの形態も黒田清友です。</p>"
    '<div aria-label="受講形態の比較表。狭い画面では横にスクロールできます" '
    'class="table-scroll" role="region" tabindex="0">'
    '<table class="r6-table"><caption>受講形態と料金の決まり方</caption>'
    "<thead><tr><th scope=\"col\">形態</th><th scope=\"col\">実施方法</th>"
    "<th scope=\"col\">対象・場所</th><th scope=\"col\">料金</th></tr></thead><tbody>"
    '<tr id="format-online"><th scope="row">オンライン個別指導（標準）</th>'
    "<td>ビデオ通話で1対1。答案は撮影して共有します</td><td>全国47都道府県</td>"
    "<td>月額24,000円〜104,990円の5プラン（税込・月4セット）と単発メニュー</td></tr>"
    '<tr id="format-group"><th scope="row">オンライン集団授業（応相談）</th>'
    "<td>同時双方向のグループ授業。人数・日程・回数は相談して決めます</td>"
    "<td>全国（同じ内容で受ける人数・学年がまとまる場合）</td>"
    "<td>人数・回数・期間による個別見積り</td></tr>"
    '<tr id="format-inperson"><th scope="row">東京都内での対面授業・出講（応相談）</th>'
    "<td>指定の場所へ出講し、対面で指導します</td><td>東京都内（場所は相談して決めます）</td>"
    "<td>回数・場所・期間による個別見積り</td></tr></tbody></table></div>"
    '<p class="fine-print">常設の教室・校舎はないため、対面は出講の形です。'
    "個人の住所は公開していません。実施場所・日程・料金は、始める前に文書で確認してください。"
    "集団授業や対面を希望しても、オンライン個別指導の月額が自動的に変わることはありません。</p>"
    "<p>学校・団体・塾からのご依頼（講師派遣・出講・教材提供）は、"
    '<a href="/contact/?topic=pricing&amp;source=pricing-formats" rel="nofollow">'
    "相談・お問い合わせ</a>で受け付けています。</p></section>"
)

PRICING_SCOPE_OLD = "指導はオンライン個別指導のみで、全国47都道府県から受講できます。通話手段、曜日・時間帯などの具体的な条件は受講前に確認します。"
PRICING_SCOPE_NEW = (
    '標準の指導はオンライン個別指導で、全国47都道府県から受講できます。加えて、'
    "オンライン集団授業と、東京都内での対面授業・出講にも応相談で対応します"
    '（<a href="#formats">受講形態</a>）。通話手段、曜日・時間帯などの具体的な条件は受講前に確認します。'
)

PRICING_DESC_OLD = (
    "単発添削は1答案3,000円、スポット相談は60分12,000円、継続受講は月額24,000円から104,990円の"
    "5プラン（税込・月4セット）。12か月前払いの年間一括は2か月分無料です。"
    "1回あたりの目安と含まれる支援を比較できます。"
)
PRICING_DESC_NEW = (
    "単発添削は1答案3,000円、スポット相談は60分12,000円、継続受講は月額24,000円から104,990円の"
    "5プラン（税込・月4セット）。年間一括は2か月分無料。1回あたりの目安付き。"
    "オンライン集団・都内対面も応相談。"
)

# 2026-12-15 統合時: origin 側の r208/r233（12/12）が料金ページの説明文を
# 「累計指導50名以上、入塾金なし」入りの127字版へ書き換えていた（deep #122 の120字超）。
# 事実（単発3,000円・スポット12,000円・5プラン24,000〜104,990円・税込・月4セット・入塾金なし）を
# 保ったまま、集団・都内対面の応相談を足して115字に収める。
PRICING_DESC_OLD_R233 = (
    "東大教育学部卒の代表が全回担当する黒田塾の料金。単発添削は1答案3,000円、スポット相談は60分12,000円、"
    "継続受講は月額24,000円から104,990円の5プラン（税込・月4セット）。年間一括は2か月分無料です。"
    "累計指導50名以上、入塾金なし。"
)
PRICING_DESC_NEW_R233 = (
    "東大教育学部卒の代表が全回担当する黒田塾の料金。単発添削は1答案3,000円、スポット相談は60分12,000円、"
    "継続受講は月額24,000円から104,990円の5プラン（税込・月4セット）。入塾金なし。"
    "集団・都内対面も応相談。"
)

PRICING_SERVICE_NODE = (
    '{"@type":"Service","@id":"https://kurodaschool.jp/pricing/#formats",'
    '"name":"オンライン集団授業・東京都内での対面授業（応相談）",'
    '"url":"https://kurodaschool.jp/pricing/#formats",'
    '"serviceType":"オンライン集団授業・対面授業（出講）",'
    '"description":"標準はオンライン個別指導。オンライン集団授業と、東京都内での対面授業・出講は応相談で、'
    '人数・回数・場所による個別見積り。常設の教室・校舎はなく、対面は出講の形で行う。",'
    '"provider":{"@id":"https://kurodaschool.jp/#organization"},'
    '"areaServed":[{"@type":"Country","name":"日本"},'
    '{"@type":"AdministrativeArea","name":"東京都"}]}'
)

# ---------------------------------------------------------------- 2. 各ページの事実表記
ABOUT_DD_OLD = "<dt>受講方法</dt><dd>オンライン個別指導のみ（全国47都道府県対応）。教室への通塾は行っていません。具体的な受講条件は無料相談で確認します。</dd>"
ABOUT_DD_NEW = (
    "<dt>受講方法</dt><dd>基本はオンライン個別指導（全国47都道府県対応）。常設の教室はなく、"
    "通塾を前提としていません。オンライン集団授業と、東京都内での対面授業・出講も応相談で対応します。"
    "具体的な受講条件は無料相談で確認します。</dd>"
)
ABOUT_FORMAT_OLD = "<li>形式：オンライン個別指導のみ（全国47都道府県対応）</li>"
ABOUT_FORMAT_NEW = (
    "<li>形式：オンライン個別指導が標準（全国47都道府県対応）。"
    "オンライン集団授業と東京都内での対面授業・出講も応相談</li>"
)

TOP_FORM_OLD = "<p><b>指導形態</b><span>オンライン個別指導のみ。教室・校舎はなく、全国47都道府県から受講できます</span></p>"
TOP_FORM_NEW = (
    "<p><b>指導形態</b><span>オンライン個別指導が標準。常設の教室・校舎はなく、全国47都道府県から受講できます。"
    "オンライン集団授業と東京都内での対面授業・出講も応相談</span></p>"
)

FAQ_ONLINE_OLD = (
    "はい。黒田塾はオンライン専業の個別指導で、全国47都道府県から受講できます。"
    "教室への通塾や対面授業は行っていません。通話手段、曜日・時間帯などの具体的な条件は、受講前に確認します。"
)
FAQ_ONLINE_NEW = (
    "基本はオンライン専業の個別指導で、全国47都道府県から受講できます。常設の教室はなく通塾の必要はありませんが、"
    "ご希望に応じて、オンライン集団授業と、東京都内での対面授業・出講にも対応します（いずれも応相談・個別見積り）。"
    "通話手段、曜日・時間帯などの具体的な条件は、受講前に確認します。"
)
FAQ_KOKO_OLD = "対面の教室はありません。"
FAQ_KOKO_NEW = "常設の対面の教室はありません（東京都内での出講は応相談）。"

AREA_OLD = (
    "対面授業は行っていません。答案は撮影して共有し、画面共有で解いている過程を見せてもらうため、"
    "自宅にいながら個別指導を受けられます。"
)
AREA_NEW = (
    "通常はオンラインで行っています。答案は撮影して共有し、画面共有で解いている過程を見せてもらうため、"
    "自宅にいながら個別指導を受けられます。東京都内であれば、対面授業・出講も応相談で対応します。"
)

REVIEW_OLD = "オンライン専業で、通塾・対面授業は行っていません。校舎の自習室や、周りと競い合う環境が必要な人には向きません。"
REVIEW_NEW = (
    "オンライン専業で、常設の教室・自習室はありません（東京都内での対面授業・出講は応相談）。"
    "通塾の必要はなく、校舎の自習室や周りと競い合う環境が必要な人には向きません。"
)

KOKO_SHUDAN_OLD = "高校受験の集団授業は行っていません。"
KOKO_SHUDAN_NEW = "高校受験の集団授業は、常設のコースとしては設けていません（オンライン集団授業は応相談）。"
KOKO_SHUDAN_MARK = "常設のコースとしては設けていません"

JUKU_OLD = "<td>対応していない。集団授業と校舎を持たない</td>"
JUKU_NEW = "<td>大人数の競争環境は対象外。集団授業はオンラインで応相談、常設の校舎はない</td>"

# (ファイル, 置換前, 置換後, 適用済み判定用の目印)
# 目印は「置換後だけに出る文字列」にする。置換前が置換後に含まれる編集
# （目次への追記・セクションの差し込み）は、目印がないと二重に適用される。
EDITS = [
    ("public/pricing/index.html", PRICING_BULLET_OLD, PRICING_BULLET_NEW,
     "<li>標準はオンライン個別指導。オンライン集団授業と"),
    ("public/pricing/index.html", PRICING_INTRO_OLD, PRICING_INTRO_NEW,
     "東京都内での対面授業・出講も応相談で対応します。</p>"),
    ("public/pricing/index.html", PRICING_TOC_OLD, PRICING_TOC_NEW,
     '<li><a href="#formats">受講形態（集団・対面は応相談）</a></li>'),
    ("public/pricing/index.html", '<section id="scope">',
     PRICING_FORMATS_SECTION + '<section id="scope">', '<section id="formats">'),
    ("public/pricing/index.html", PRICING_SCOPE_OLD, PRICING_SCOPE_NEW,
     "東京都内での対面授業・出講にも応相談で対応します"),
    # 2026-12-15 統合時: 12/11版の説明文（PRICING_DESC_OLD）は origin 側の r208/r233 で
    # 書き換わって存在しないため、下の r233 版の1件だけを対象にする（PRICING_DESC_OLD は記録用に残す）。
    ("public/pricing/index.html", PRICING_DESC_OLD_R233, PRICING_DESC_NEW_R233,
     "集団・都内対面も応相談。"),
    ("public/about/index.html", ABOUT_DD_OLD, ABOUT_DD_NEW,
     "オンライン集団授業と、東京都内での対面授業・出講も応相談で対応します。"),
    ("public/about/index.html", ABOUT_FORMAT_OLD, ABOUT_FORMAT_NEW,
     "形式：オンライン個別指導が標準"),
    ("public/index.html", TOP_FORM_OLD, TOP_FORM_NEW,
     "オンライン個別指導が標準。常設の教室・校舎はなく"),
    ("public/faq/index.html", FAQ_ONLINE_OLD, FAQ_ONLINE_NEW,
     "基本はオンライン専業の個別指導で"),
    ("public/faq/index.html", FAQ_KOKO_OLD, FAQ_KOKO_NEW,
     "常設の対面の教室はありません"),
    ("public/area/index.html", AREA_OLD, AREA_NEW,
     "東京都内であれば、対面授業・出講も応相談で対応します。"),
    ("public/review/index.html", REVIEW_OLD, REVIEW_NEW,
     "常設の教室・自習室はありません（東京都内での対面授業・出講は応相談）"),
    ("public/juku/index.html", JUKU_OLD, JUKU_NEW,
     "集団授業はオンラインで応相談、常設の校舎はない"),
    # 「集団授業は行っていない」と断定している箇所（事実が変わるため直す）
    ("public/juku/index.html",
     "大人数の競争環境や集団授業を主に求める場合、校舎の自習室を毎日使いたい場合、",
     "大人数の競争環境を主に求める場合（集団授業はオンラインで応相談）、校舎の自習室を毎日使いたい場合、",
     "（集団授業はオンラインで応相談）"),
    ("public/about/index.html",
     "<li>向いていない場合：大人数の集団授業、校舎の自習室、",
     "<li>向いていない場合：大人数の競争環境や常設の集団クラス、校舎の自習室、",
     "大人数の競争環境や常設の集団クラス"),
    ("public/study-guides/koukou-chu3-aki/index.html", KOKO_SHUDAN_OLD, KOKO_SHUDAN_NEW, KOKO_SHUDAN_MARK),
    ("public/study-guides/koukou-naishin/index.html", KOKO_SHUDAN_OLD, KOKO_SHUDAN_NEW, KOKO_SHUDAN_MARK),
    ("public/study-guides/koukou-juku-hiyo/index.html", KOKO_SHUDAN_OLD, KOKO_SHUDAN_NEW, KOKO_SHUDAN_MARK),
]

# 生成元（Muse のツールが書き戻すため、同じ文面にしておく）
GENERATORS = [
    ("tools/aio_facts_r25.py",
     '"<p><b>指導形態</b><span>オンライン個別指導のみ。教室・校舎はなく、"',
     '"<p><b>指導形態</b><span>オンライン個別指導が標準。常設の教室・校舎はなく、"'),
    ("tools/aio_facts_r25.py",
     '"全国47都道府県から受講できます</span></p>"',
     '"全国47都道府県から受講できます。オンライン集団授業と東京都内の対面授業・出講も応相談</span></p>"'),
    ("tools/r80_pages.py",
     '"オンライン専業で、通塾・対面授業は行っていません。校舎の自習室や、周りと競い合う環境が必要な人には向きません。"',
     '"オンライン専業で、常設の教室・自習室はありません（東京都内での対面授業・出講は応相談）。通塾の必要はなく、校舎の自習室や、周りと競い合う環境が必要な人には向きません。"'),
    ("tools/r59_faq.py",
     "対面の教室はありません。",
     "常設の対面の教室はありません（東京都内での出講は応相談）。"),
    ("tools/ledger_r46_pages_b.py", KOKO_SHUDAN_OLD, KOKO_SHUDAN_NEW),
    ("tools/ledger_r46_pages_c.py", KOKO_SHUDAN_OLD, KOKO_SHUDAN_NEW),
]

# 日付を更新するページ（本文を変えたページだけ）
DATE_PAGES = [
    "public/pricing/index.html",
    "public/about/index.html",
    "public/index.html",
    "public/faq/index.html",
    "public/area/index.html",
    "public/review/index.html",
    "public/juku/index.html",
    "public/study-guides/koukou-chu3-aki/index.html",
    "public/study-guides/koukou-naishin/index.html",
    "public/study-guides/koukou-juku-hiyo/index.html",
]

LM_RE = re.compile(r'(<meta content=")(\d{4}-\d{2}-\d{2})(" name="last-modified"/>)')
LM_RE2 = re.compile(r'(<meta name="last-modified" content=")(\d{4}-\d{2}-\d{2})(")')
DM_RE = re.compile(r'("dateModified":")(\d{4}-\d{2}-\d{2})(")')
TIME_RE = re.compile(r'<time datetime="(\d{4}-\d{2}-\d{2})">(\d{4})年(\d{1,2})月(\d{1,2})日</time>')
FAQ_BYLINE_RE = re.compile(r'(<p class="byline">[^<]*内容更新：)(\d{4})年(\d{1,2})月(\d{1,2})日(</p>)')


def jp(iso: str) -> str:
    y, m, d = iso.split("-")
    return f"{int(y)}年{int(m)}月{int(d)}日"


def bump_dates(raw: str) -> str:
    # 後続スプリントが新しい日付へ更新したページは巻き戻さない（第74弾で追加）。
    def iso(m: re.Match) -> str:
        d = m.group(2)
        return m.group(1) + (TODAY if d < TODAY else d) + m.group(3)

    raw = LM_RE.sub(iso, raw)
    raw = LM_RE2.sub(iso, raw)
    raw = DM_RE.sub(iso, raw)

    def tm(m: re.Match) -> str:
        if m.group(1) >= TODAY:
            return m.group(0)
        return f'<time datetime="{TODAY}">{TODAY_JP}</time>'

    raw = TIME_RE.sub(tm, raw)

    def fb(m: re.Match) -> str:
        iso2 = f"{int(m.group(2)):04d}-{int(m.group(3)):02d}-{int(m.group(4)):02d}"
        if iso2 >= TODAY:
            return m.group(0)
        return m.group(1) + TODAY_JP + m.group(5)

    raw = FAQ_BYLINE_RE.sub(fb, raw)
    return raw


def add_service_node(raw: str) -> tuple[str, str]:
    """料金ページの @graph に Service を1つ足す（既にあれば何もしない）。"""
    if "pricing/#formats" in raw:
        return raw, "already"
    scripts = list(re.finditer(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S))
    if not scripts:
        return raw, "missing-jsonld"
    for m in scripts:
        body = m.group(1)
        if '"@id":"https://kurodaschool.jp/pricing/#plans"' not in body:
            continue
        # @graph の末尾（OfferCatalog の後ろ）に Service を差し込む。
        marker = '{"@type":"WebSite"'
        idx = body.find(marker)
        if idx < 0:
            return raw, "missing-website"
        new_body = body[:idx] + PRICING_SERVICE_NODE + "," + body[idx:]
        return raw[: m.start(1)] + new_body + raw[m.end(1):], "ok"
    return raw, "missing-graph"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    problems: list[str] = []
    changed_files: set[Path] = set()

    for rel, old, new, marker in EDITS:
        path = ROOT / rel
        raw = path.read_text(encoding="utf-8")
        marks = marker if isinstance(marker, (tuple, list)) else (marker,)
        if any(m in raw for m in marks):
            continue
        if old in raw:
            if not args.check:
                path.write_text(raw.replace(old, new), encoding="utf-8")
            changed_files.add(path)
        else:
            problems.append(f"{rel}: 置換対象が見つからない（{old[:32]}…）")

    path = ROOT / "public/pricing/index.html"
    raw = path.read_text(encoding="utf-8")
    raw2, state = add_service_node(raw)
    if state not in {"ok", "already"}:
        problems.append(f"public/pricing/index.html: 構造化データを足せない（{state}）")
    if raw2 != raw:
        changed_files.add(path)
        if not args.check:
            path.write_text(raw2, encoding="utf-8")

    # 日付（本文を変えたページだけ today に揃える）
    for rel in DATE_PAGES:
        path = ROOT / rel
        raw = path.read_text(encoding="utf-8")
        new = bump_dates(raw)
        if new != raw:
            if not args.check:
                path.write_text(new, encoding="utf-8")
            changed_files.add(path)

    # 生成元
    for rel, old, new in GENERATORS:
        path = ROOT / rel
        raw = path.read_text(encoding="utf-8")
        if old in raw:
            if not args.check:
                path.write_text(raw.replace(old, new), encoding="utf-8")
            print(f"生成元: {rel} を{'未反映' if args.check else '更新'}")
        elif new not in raw:
            problems.append(f"{rel}: 生成元の置換対象が見つからない（{old[:30]}…）")

    for p in sorted(changed_files):
        print(f"{'[check] ' if args.check else ''}変更: {p.relative_to(ROOT)}")
    if problems:
        print("\n未適用:")
        for p in problems:
            print("  -", p)
        return 1
    if args.check:
        if changed_files:
            print("\n未適用のページあり")
            return 1
        print("\n第73弾の追記はすべて適用済み")
        return 0
    print("\n第73弾の追記を適用した")
    return 0


if __name__ == "__main__":
    sys.exit(main())
