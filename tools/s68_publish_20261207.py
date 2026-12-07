#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第68弾（2026-12-07 公開マージ）: 題名は origin/main の r148・r151〜r153 を正とし、
r148/r152 が題名だけ差し替えて残した head 側の食い違いを全ページで揃える。

    python3 tools/s68_publish_20261207.py           # 適用（冪等）
    python3 tools/s68_publish_20261207.py --check   # 書き込みなし。未適用があれば exit 1

背景（2026-12-07）:
- ローカルの第66弾（27ページ）・第67弾（28ページ）は title/description の改善を積んだが、
  同日 14:10 の r148（大学別ハブ63ページ）と 20:00 の r151〜r153（131ページ題名）が
  本人の同じ指示（「検索結果の見出しをもっと惹きつけられるものに」）で **より新しく**
  公開済みのため、題名は origin 側を採る（brief の「競合は origin 優先」）。
  とくに r148 は「公開後2週間は再測期間」と明記しており、6時間で再変更しない。
  第67弾の /contact/ title「無料相談30分」は r134 の45分統一と食い違うため採らない。
- その代わり、この公開で次を入れる:
  1) r148/r152 が題名だけ変えて JSON-LD（WebPage.name / Article.headline）と
     og:title・twitter:title・説明文を旧値のまま残したページの整合（site 全体で100ページ超）。
  2) 第67弾の本文改善（トップの事実バー、トップの大学群リンクを集客ハブへ、
     トップの twitter:title/description 補完、/specialty/keio/ の H1 を大学名に統一）。
  3) r151 の新規2本に、他の学習ガイドと同じ「記事中盤のLINE相談カード」（r27:cro-mid）。
  4) トップの meta last-modified を 2026-12-07 に（JSON-LD dateModified と一致）。
- 変えるのは head の対になる値と、上記の本文3点＋2ページのカードのみ。
  H1・料金・実績の数値・題名の文字列は変えない。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from html import escape
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"

# JSON-LD で「ページの題名」を持つ型。WebSite/EducationalOrganization/Person/
# DefinedTerm/Course/Service などは実体名なので触らない。
PAGE_TYPES = {"WebPage", "ProfilePage", "ContactPage", "AboutPage", "CollectionPage"}
ARTICLE_TYPES = {"Article", "BlogPosting", "NewsArticle"}

# 第67弾の本文改善（origin の題名に合わせ、twitter の値だけ現行に差し替えた）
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
    (
        "specialty/keio",
        "<h1>慶應専門対策。<br/>小論文と英語を、学部別に仕上げる。</h1>",
        "<h1>慶應義塾大学専門対策。<br/>小論文と英語を、学部別に仕上げる。</h1>",
    ),
]

# 記事中盤のLINEカードを入れるページ（r151 の新規2本。他の学習ガイドと同じ型）
MID_CRO: list[tuple[str, str]] = [
    ("study-guides/shuchu-sumaho-kankyo", "集中できない・スマホがやめられない原因の切り分け"),
    ("study-guides/sankosho-mondaisyu-susumekata", "参考書の選び方と問題集の進め方"),
]

TOP_LAST_MODIFIED = "2026-12-07"


def width(s: str) -> int:
    return sum(2 if ord(c) > 0x2E7F else 1 for c in s)


def find_meta(html: str, attr: str, key: str) -> tuple[str, int, int] | None:
    """meta の (現在値, 開始, 終了)。content が先の形と属性が先の形の両方を見る。"""
    pat_a = re.compile(r'<meta ' + attr + r'="' + re.escape(key) + r'" content="([^"]*)"\s*/?>')
    pat_b = re.compile(r'<meta content="([^"]*)" ' + attr + r'="' + re.escape(key) + r'"\s*/?>')
    for pat in (pat_a, pat_b):
        m = pat.search(html)
        if m:
            return m.group(1), m.start(), m.end()
    return None


def set_meta(html: str, attr: str, key: str, value: str) -> tuple[str, bool]:
    found = find_meta(html, attr, key)
    if not found:
        return html, False
    cur, s, e = found
    if cur == value:
        return html, False
    tag = html[s:e]
    if tag.index("content=") < tag.index(attr + "="):
        new = re.sub(r'content="[^"]*"', 'content="' + escape(value, quote=True) + '"', tag, count=1)
    else:
        new = re.sub(r'content="[^"]*"', 'content="' + escape(value, quote=True) + '"', tag, count=1)
    return html[:s] + new + html[e:], True


def sync_jsonld(html: str, url: str, title: str, desc: str) -> tuple[str, list[str]]:
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    if not m:
        return html, []
    data = json.loads(m.group(1))
    changed: list[str] = []
    for node in data.get("@graph", []):
        nid = str(node.get("@id", ""))
        if not nid.startswith(url + "#"):
            continue
        typ = node.get("@type")
        if typ in PAGE_TYPES:
            if "name" in node and node["name"] != title:
                node["name"] = title
                changed.append(f"{typ}.name")
            if "description" in node and node["description"] != desc:
                node["description"] = desc
                changed.append(f"{typ}.description")
        elif typ in ARTICLE_TYPES:
            if "headline" in node and node["headline"] != title:
                node["headline"] = title
                changed.append(f"{typ}.headline")
            if "description" in node and node["description"] != desc:
                node["description"] = desc
                changed.append(f"{typ}.description")
    if not changed:
        return html, []
    out = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return html[: m.start(1)] + out + html[m.end(1):], changed


def mid_block(rel: str, label: str) -> str:
    msg = (
        f"学習ガイド「{label}」を読みました。学年・志望校・今の模試の結果を送ります。"
        "学習の優先順位を相談したいです。"
    )
    href = "https://line.me/R/oaMessage/%40670gzfpd/?" + quote(msg, safe="")
    return (
        '<!-- r27:cro-mid:start --><section aria-labelledby="r27-cta-title" class="r27-cta">'
        '<p class="r27-kicker">LINEで無料相談・登録1分</p>'
        '<h2 class="r27-heading" id="r27-cta-title">この記事の内容を、自分の状況で確かめる</h2>'
        '<p class="r27-lead">読んだだけで終わらせず、いまの学年・志望校・模試の結果に当てはめて整理します。'
        "記事をそのまま当てはめる必要はありません。</p>"
        '<ul class="r27-points"><li>無理な勧誘はしません（相談だけでも歓迎）</li>'
        "<li>東大教育学部卒の黒田が直接返信（原則24時間以内）</li>"
        "<li>学年・志望校・模試の結果を送るだけで、学習の優先順位を整理</li></ul>"
        '<div class="r27-actions">'
        f'<a class="r27-line" href="{href}" target="_blank" rel="noopener" '
        f'data-line-cta="mid-{rel}" data-cta-variant="b">自分の条件でLINE相談する（無料）</a>'
        f'<a class="r27-alt" href="/contact/?topic={rel}&amp;source=r27#consultation-form">'
        "相談文を作ってLINEで送る（通話なし）</a></div>"
        '<p class="r27-fact">無料・45分／オンライン（通話が苦手ならテキストのみでも可）'
        "／継続受講は月額24,000円〜（税込・月4セット）</p></section><!-- r27:cro-mid:end -->"
    )


def page_files() -> list[Path]:
    return sorted(p for p in PUBLIC.glob("**/index.html") if p.is_file())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    changed_files: list[str] = []
    detail: list[str] = []

    for f in page_files():
        rel = str(f.parent.relative_to(PUBLIC))
        rel = "" if rel == "." else rel
        html = orig = f.read_text(encoding="utf-8")
        tm = re.search(r"<title>(.*?)</title>", html, re.S)
        if not tm:
            continue
        title = tm.group(1)
        dm = find_meta(html, "name", "description")
        desc = dm[0] if dm else ""
        url = f"{SITE}/{'' if rel == '' else rel + '/'}"

        html, ok1 = set_meta(html, "property", "og:title", title)
        html, ok2 = set_meta(html, "name", "twitter:title", title)
        html, ok3 = set_meta(html, "property", "og:description", desc)
        html, ok4 = set_meta(html, "name", "twitter:description", desc)
        if ok1 or ok2 or ok3 or ok4:
            detail.append(f"meta: {rel or '/'}")
        html, jl = sync_jsonld(html, url, title, desc)
        if jl:
            detail.append(f"jsonld({','.join(sorted(set(jl)))}): {rel or '/'}")

        for brel, old, new in BODY:
            if brel != rel:
                continue
            if new in html and old not in html:
                pass
            elif old in html:
                html = html.replace(old, new, 1)
                detail.append(f"body: {rel or '/'} {old[:24]}…")

        if html != orig:
            changed_files.append(rel or "/")
            if not args.check:
                f.write_text(html, encoding="utf-8")

    # トップの twitter:title / twitter:description 補完（題名の直後に一度だけ）
    top = PUBLIC / "index.html"
    html = orig = top.read_text(encoding="utf-8")
    if 'name="twitter:title"' not in html:
        title = re.search(r"<title>(.*?)</title>", html, re.S).group(1)
        dm = find_meta(html, "name", "description")
        desc = dm[0] if dm else ""
        anchor = '<meta name="twitter:card" content="summary_large_image">'
        add = (
            anchor
            + f'<meta name="twitter:title" content="{escape(title, quote=True)}">'
            + f'<meta name="twitter:description" content="{escape(desc, quote=True)}">'
        )
        if anchor in html:
            html = html.replace(anchor, add, 1)
            detail.append("meta: / twitter:title/description 追加")
    if html != orig:
        if "/" not in changed_files:
            changed_files.append("/")
        if not args.check:
            top.write_text(html, encoding="utf-8")

    # r151 新規2本の記事中盤カード
    for rel, label in MID_CRO:
        f = PUBLIC / rel / "index.html"
        html = orig = f.read_text(encoding="utf-8")
        if "r27:cro-mid:start" in html:
            continue
        anchor = "<h2>よくある質問</h2>"
        if anchor not in html:
            raise SystemExit(f"挿入位置が見つからない: {rel}")
        html = html.replace(anchor, mid_block(rel, label) + anchor, 1)
        if html != orig:
            changed_files.append(rel)
            detail.append(f"mid-cro: {rel}")
            if not args.check:
                f.write_text(html, encoding="utf-8")

    # トップの更新日を JSON-LD と揃える
    html = orig = top.read_text(encoding="utf-8")
    html, date_changed = set_meta(html, "name", "last-modified", TOP_LAST_MODIFIED)
    if date_changed:
        detail.append(f"last-modified / -> {TOP_LAST_MODIFIED}")
        if html != orig:
            if "/" not in changed_files:
                changed_files.append("/")
            if not args.check:
                top.write_text(html, encoding="utf-8")

    for d in detail[:30]:
        print(" ", d)
    if len(detail) > 30:
        print(f"  … 他 {len(detail) - 30} 件")
        for d in detail[-8:]:
            print(" [末]", d)
    print(f"変更ページ {len(set(changed_files))} / 変更箇所 {len(detail)}")
    if args.check and detail:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
