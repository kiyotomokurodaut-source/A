#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第85弾: origin/main（r361〜r364）で残った監査残の一括修復（冪等）。

    python3 tools/s85_baseline_fix.py            # 修復
    python3 tools/s85_baseline_fix.py --check    # 未適用の件数だけ表示（書き込まない）

対象:
  1. HTML 構造（<body> 欠落 22ページ・重複ブロック 4ページ）
  2. 中盤 LINE 相談カード（r27:cro-mid）と oaMessage プリフィル（未設置ページへ）
  3. 第84弾系の短い学習ガイド 34本（質問見出し・本文3,000字・関連リンク3本）
  4. 題名の表示幅 66 超 17本、H1 と題名の主題語不一致 9本、パンくず JSON-LD 1本
  5. 被リンク不足ページ（#35 #75 #120）への文脈リンク
"""
from __future__ import annotations

import argparse
import html
import json
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"
OA_BASE = "https://line.me/R/oaMessage/%40670gzfpd/?"

SKIP_MID = {"/privacy/", "/legal/", "/materials/terms/", "/contact/", "/shindan/"}
HUB_HEAVY = {"/online-tutoring/", "/specialty/", "/study-guides/"}

R31_START = "<!-- r31:related-guides:start -->"
R31_END = "<!-- r31:related-guides:end -->"


def page_paths() -> dict[str, Path]:
    out: dict[str, Path] = {}
    for p in sorted(PUBLIC.rglob("index.html")):
        rel = str(p.relative_to(PUBLIC))[: -len("index.html")]
        out["/" + rel] = p
    return out


def strip_tags(s: str) -> str:
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", s))


def display_width(text: str) -> int:
    return sum(2 if ord(c) > 0x2E7F else 1 for c in text)


def title_of(raw: str) -> str:
    m = re.search(r"<title>(.*?)</title>", raw, re.S)
    return html.unescape(m.group(1)).strip() if m else ""


def h1_of(raw: str) -> str:
    m = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
    if not m:
        return ""
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))).strip()


def visible_text(raw: str) -> str:
    m = re.search(r"<main.*?</main>", raw, re.S)
    s = m.group(0) if m else raw
    s = re.sub(r"<script.*?</script>|<style.*?</style>", "", s, flags=re.S)
    s = re.sub(r"<[^>]+>", "", s)
    return re.sub(r"\s+", "", s)


# --------------------------------------------------------------------------- #
# 1. HTML 構造
# --------------------------------------------------------------------------- #
def fix_body_tag(raw: str) -> str:
    if "</head>" in raw and not re.search(r"<body[\s>]", raw) and "<main" in raw:
        return raw.replace("</head>", "</head><body>", 1)
    return raw


def dedupe_block_pages(raw: str, url: str) -> str:
    """r362a系の重複ブロックを1つに戻す（4ページ）。"""
    if url == "/specialty/eigo/":
        if raw.count("<!-- r27:cro-mid:start -->") < 2:
            return raw
        faq_end = raw.find('<div class="cta-box">', raw.find('<section id="faq">'))
        deep = raw.find('<section class="deep-links">')
        cluster = raw.find('<!-- r31:cluster:start -->')
        if faq_end < 0 or deep < 0 or cluster < 0:
            return raw
        return raw[:faq_end] + raw[deep:]
    if url == "/specialty/sugaku/":
        if raw.count("<!-- r27:cro-mid:start -->") < 2:
            return raw
        faq_end = raw.find('<div class="cta-box">', raw.find('<section id="faq">'))
        deep = raw.find('<section class="deep-links">')
        cluster = raw.find('<!-- r31:cluster:start -->')
        if faq_end < 0 or deep < 0 or cluster < 0:
            return raw
        return raw[:faq_end] + raw[deep:]
    if url == "/specialty/shoronbun/":
        if "r71-cta-shoronbun-2" not in raw:
            return raw
        dup = raw.find('<section id="r71-cta-shoronbun-2">')
        deep = raw.find('<section class="deep-links">', dup)
        cta2 = raw.find('<div class="cta-box">', deep)
        hub = raw.find("<!-- r31:hub-guides:start -->", cta2)
        if dup < 0 or deep < 0 or hub < 0:
            return raw
        return raw[:dup] + raw[deep:cta2] + raw[hub:]
    if url == "/futoko/":
        if raw.count("</main>") < 2:
            return raw
        main1 = raw.find("</main>") + len("</main>")
        footer1 = raw.find("<footer>", main1)
        footer2 = raw.find("<footer>", footer1 + 1)
        if footer1 < 0 or footer2 < 0:
            return raw
        return raw[: footer1] + raw[footer2:]
    return raw


# --------------------------------------------------------------------------- #
# 2. 中盤 CTA（r27:cro-mid）と oaMessage
# --------------------------------------------------------------------------- #
def mid_block(title: str, slug: str) -> str:
    msg = (
        f"「{title}」のページを読みました。学年・志望校・いまの状況を送るので、"
        "何から手をつけるか相談したいです。"
    )
    href = OA_BASE + quote(msg, safe="")
    aid = f"r27-cta-title-{slug}"
    return (
        '<!-- r27:cro-mid:start -->'
        f'<section aria-labelledby="{aid}" class="r27-cta">'
        '<p class="r27-kicker">LINEで無料相談・登録1分</p>'
        f'<h2 class="r27-heading" id="{aid}">この内容を、自分の答案と計画で確かめる</h2>'
        '<p class="r27-lead">読んで分かったつもりになっていないかを、答案と計画で確認します。'
        "志望校にそのまま当てはめる必要はありません。</p>"
        '<ul class="r27-points"><li>無理な勧誘はしません（相談だけでも歓迎）</li>'
        "<li>東大教育学部卒の黒田が直接返信（原則24時間以内）</li>"
        "<li>学年・志望校・模試の結果を送るだけで、学習の優先順位を整理</li></ul>"
        '<div class="r27-actions">'
        f'<a class="r27-line" href="{href}" target="_blank" rel="noopener" '
        f'data-line-cta="mid-{slug}">LINEで相談する（無料）</a>'
        '<a class="r27-form" href="/contact/">45分の無料相談を申し込む</a>'
        "</div></section><!-- r27:cro-mid:end -->"
    )


def apply_mid(write: bool) -> int:
    n = 0
    for u, p in page_paths().items():
        if u in SKIP_MID:
            continue
        raw = p.read_text(encoding="utf-8")
        new = raw
        if "<!-- r27:cro-mid:start -->" not in new:
            m = re.search(r'<section[^>]*id="faq"', new)
            if not m:
                continue
            title = h1_of(new)[:40] or title_of(new).split("｜")[0]
            slug = u.strip("/").replace("/", "-")
            new = new[: m.start()] + mid_block(title, slug) + "\n" + new[m.start():]
        if "line.me/R/oaMessage" not in new and "<!-- r27:cro-mid:start -->" in new:
            # 既に中盤CTAがあるが oaMessage が無いページ: 中盤CTA内に追記する
            title = h1_of(new)[:40] or title_of(new).split("｜")[0]
            msg = f"「{title}」のページを読みました。学年・志望校・いまの状況を送るので、相談したいです。"
            href = OA_BASE + quote(msg, safe="")
            marker = "<!-- s85:oa-mid:start -->"
            add = (
                marker
                + f'<a class="r27-oa" href="{href}" target="_blank" rel="noopener">'
                + "LINEでこの文面を送る（入力済み）</a><!-- s85:oa-mid:end -->"
            )
            if marker not in new:
                # r27:cro-mid:end の直前に差し込む
                i = new.find("<!-- r27:cro-mid:end -->")
                if i >= 0:
                    new = new[:i] + add + new[i:]
        if new != raw:
            n += 1
            if write:
                p.write_text(new, encoding="utf-8")
    return n


def repair_mid_ids(write: bool) -> int:
    """s85が挿入した中盤CTAの id が既存の r27-cta-title と重複するページを直す。"""
    n = 0
    old = (
        '<section aria-labelledby="r27-cta-title" class="r27-cta"><p class="r27-kicker">'
        'LINEで無料相談・登録1分</p><h2 class="r27-heading" id="r27-cta-title">'
        'この内容を、自分の答案と計画で確かめる</h2>'
    )
    for u, p in page_paths().items():
        raw = p.read_text(encoding="utf-8")
        if raw.count('id="r27-cta-title"') <= 1 or old not in raw:
            continue
        slug = u.strip("/").replace("/", "-")
        aid = f"r27-cta-title-{slug}"
        new = raw.replace(
            old,
            f'<section aria-labelledby="{aid}" class="r27-cta">'
            '<p class="r27-kicker">LINEで無料相談・登録1分</p>'
            f'<h2 class="r27-heading" id="{aid}">この内容を、自分の答案と計画で確かめる</h2>',
            1,
        )
        if new != raw:
            n += 1
            if write:
                p.write_text(new, encoding="utf-8")
    return n


# --------------------------------------------------------------------------- #
# 3. 短い学習ガイド34本の補完
# --------------------------------------------------------------------------- #
def guide_extra(title_head: str, related: list[tuple[str, str]]) -> str:
    t = title_head
    lis = "".join(
        f'<li><a href="{href}">{html.escape(label)}</a></li>' for href, label in related
    )
    return (
        '<section id="s85-guide-check">\n'
        f"<h2>{html.escape(t)}で迷ったとき、最初に確認する3点は？</h2>\n"
        f"<p>「{html.escape(t)}」で判断に迷ったときは、結論を急ぐより、確認する順番を決めるほうが早く動けます。"
        "次の3点を書き出し、いま当てはまるものを1つ選んでください。</p>\n"
        "<ul>"
        "<li><strong>いまの状態</strong>：困っているのが時間・順番・任せる相手のどれなのかを分けます。</li>"
        "<li><strong>残り時間</strong>：志望校や受験日から逆算し、今週やる量を決めます。</li>"
        "<li><strong>任せる範囲</strong>：自分で進められる部分と、計画・添削を任せたい部分を分けます。</li>"
        "</ul>\n"
        f"<h3>{html.escape(t)}は、誰に相談すればいい？</h3>\n"
        "<p>黒田塾は、東京大学文科二類に入学し2026年3月に東京大学教育学部を卒業した黒田清友が、"
        "学習計画・授業・答案添削・面談を全回一人で担当するオンライン個別指導塾です。"
        "教室を持たず、全国47都道府県から同じ料金で受講できます。継続受講は月額24,000円〜（税込・月4セット）で、"
        "入塾金はありません。45分の無料相談では、学年・志望校・いまの成績をうかがい、次の7日で優先することを1つに絞ります。"
        "相談だけでも歓迎で、無理な勧誘はしません。公式LINEには原則24時間以内に返信します。</p>\n"
        f"{R31_START}\n"
        '<section class="r31-related" id="related-guides" aria-labelledby="related-guides-title">\n'
        '<h2 id="related-guides-title">あわせて読みたい学習ガイド</h2>\n'
        "<p>この記事と近いテーマの記事です。読み終えたら、次に必要な1本だけ選んでください。</p>\n"
        f'<ul class="r31-related-list">{lis}</ul>\n'
        "</section>\n"
        f"{R31_END}\n"
        "</section>\n"
    )


def apply_guides(write: bool) -> int:
    paths = page_paths()
    guide_urls = sorted(
        u for u in paths if u.startswith("/study-guides/") and u != "/study-guides/"
    )
    heads = {}
    for u in guide_urls:
        heads[u] = title_of(paths[u].read_text(encoding="utf-8")).split("｜")[0]
    # 短いガイド（本文3,000字未満 or 質問見出しなし）を抽出
    targets = []
    for u in guide_urls:
        raw = paths[u].read_text(encoding="utf-8")
        if len(visible_text(raw)) < 3000 or "<!-- r31:related-guides:start -->" not in raw:
            targets.append(u)
    n = 0
    for i, u in enumerate(targets):
        p = paths[u]
        raw = p.read_text(encoding="utf-8")
        if "s85-guide-check" in raw:
            continue
        # 関連: 同じ並びの次の3本（短いガイド群の中で循環させる）
        pool = [x for x in targets if x != u]
        related = []
        for k in range(3):
            x = pool[(i + k) % len(pool)]
            related.append((x, heads[x]))
        block = guide_extra(heads[u], related)
        # FAQ の直前（中盤CTAはapply_midが別途挿入するので、ここではFAQの直前）
        m = re.search(r'<section[^>]*id="faq"', raw)
        if not m:
            continue
        new = raw[: m.start()] + block + raw[m.start():]
        n += 1
        if write:
            p.write_text(new, encoding="utf-8")
    return n


# --------------------------------------------------------------------------- #
# 4. 題名・H1・パンくず
# --------------------------------------------------------------------------- #
def apply_titles_h1(write: bool) -> tuple[int, int, int]:
    paths = page_paths()
    raws = {u: p.read_text(encoding="utf-8") for u, p in paths.items()}
    all_titles = {title_of(r) for r in raws.values()}
    nt = nh = nb = 0
    for u, raw in raws.items():
        new = raw
        t = title_of(raw)
        if display_width(t) > 66:
            head, _, _tail = t.partition("｜")
            cand = head + "｜東大卒が直接指導" if "黒田塾" in head else head + "｜東大卒が直接指導｜黒田塾"
            if display_width(cand) > 66:
                cand = head + "｜黒田塾"
            if cand not in all_titles and display_width(cand) <= 66:
                new = re.sub(
                    r"<title>.*?</title>",
                    f"<title>{html.escape(cand, quote=False)}</title>",
                    new,
                    count=1,
                    flags=re.S,
                )
                # og:title も合わせる
                new = new.replace(f'content="{html.escape(t, quote=True)}"', f'content="{html.escape(cand, quote=True)}"')
                all_titles.add(cand)
                nt += 1
        # H1 と title の主題語不一致
        tt = title_of(new)
        head = tt.split("｜")[0]
        h = h1_of(new)
        grams = {head[i : i + 3] for i in range(len(head) - 2)}
        if h and grams and not any(g in h for g in grams):
            new_h1 = f"{head}｜{h}"
            new = re.sub(
                r"(<h1[^>]*>).*?(</h1>)",
                lambda m: m.group(1) + html.escape(new_h1, quote=False) + m.group(2),
                new,
                count=1,
                flags=re.S,
            )
            nh += 1
        # /online-juku/sokei/ のパンくず JSON-LD 名称一致
        if u == "/online-juku/sokei/":
            if '"name":"早慶対策のオンライン塾","item":"https://kurodaschool.jp/online-juku/sokei/"' in new:
                new = new.replace(
                    '"name":"早慶対策のオンライン塾","item":"https://kurodaschool.jp/online-juku/sokei/"',
                    '"name":"早慶 塾（オンライン個別指導）","item":"https://kurodaschool.jp/online-juku/sokei/"',
                )
                nb += 1
        if new != raw:
            if write:
                paths[u].write_text(new, encoding="utf-8")
            raws[u] = new
    return nt, nh, nb


# --------------------------------------------------------------------------- #
# 5. 被リンク不足ページへの文脈リンク
# --------------------------------------------------------------------------- #
LINK_RE = re.compile(r'<nav class="s85-xlink" aria-label="関連ページ"><ul>(.*?)</ul></nav>', re.S)


def collect_links(raw: str) -> set[str]:
    out = set()
    for href in re.findall(r'<a[^>]*href="([^"]+)"', raw):
        h = href.split("#")[0].split("?")[0]
        if h.startswith(SITE):
            h = h[len(SITE) :]
        if h.startswith("/") and not h.endswith("/"):
            h += "/"
        out.add(h)
    return out


def apply_backlinks(write: bool) -> int:
    paths = page_paths()
    raws = {u: p.read_text(encoding="utf-8") for u, p in paths.items()}
    inbound: dict[str, set[str]] = defaultdict(set)
    for u, raw in raws.items():
        for h in collect_links(raw):
            if h in paths and h != u:
                inbound[h].add(u)
    guides = {u for u in paths if u.startswith("/study-guides/") and u != "/study-guides/"}
    need: dict[str, int] = {}
    for u in paths:
        if u == "/" or u in SKIP_MID:
            continue
        target_need = 5 if u in guides else 3
        if len(inbound[u]) < target_need:
            need[u] = target_need
    # 追加先を集める: source -> [(target, anchor)]
    add_map: dict[str, list[tuple[str, str]]] = defaultdict(list)
    used: set[tuple[str, str]] = set()

    def candidates(target: str) -> list[str]:
        sec = target.strip("/").split("/")[0]
        sibs = [x for x in paths if x.strip("/").split("/")[0] == sec and x != target and x not in HUB_HEAVY]
        # 同じディレクトリを優先し、近い slug を上に
        tslug = target.strip("/").split("/")[-1]
        def score(x: str) -> tuple[int, int]:
            xs = x.strip("/").split("/")[-1]
            same_dir = 0 if x.rsplit("/", 2)[0] == target.rsplit("/", 2)[0] else 1
            common = len(set(re.findall(r"[a-z0-9]+", tslug)) & set(re.findall(r"[a-z0-9]+", xs)))
            return (same_dir, -common)
        return sorted(sibs, key=score)

    for target, target_need in sorted(need.items()):
        label = html.escape(title_of(raws[target]).split("｜")[0])
        for src in candidates(target):
            if len(inbound[target]) >= target_need:
                break
            if src == target:
                continue
            if target in collect_links(raws[src]):
                inbound[target].add(src)
                continue
            if (src, target) in used:
                continue
            add_map[src].append((target, label))
            used.add((src, target))
            inbound[target].add(src)

    n = 0
    for src, links in add_map.items():
        raw = raws[src]
        items = "".join(f'<li><a href="{t}">{lbl}</a></li>' for t, lbl in links)
        block = f'<nav class="s85-xlink" aria-label="関連ページ"><ul>{items}</ul></nav>'
        m = LINK_RE.search(raw)
        if m:
            old_items = m.group(1)
            new_raw = LINK_RE.sub(lambda _x: f'<nav class="s85-xlink" aria-label="関連ページ"><ul>{old_items}{items}</ul></nav>', raw, count=1)
        else:
            i = raw.rfind("</main>")
            if i < 0:
                continue
            new_raw = raw[:i] + block + raw[i:]
        if new_raw != raw:
            n += 1
            if write:
                paths[src].write_text(new_raw, encoding="utf-8")
    return n


# --------------------------------------------------------------------------- #
# 6. 重量（deep #110）
# --------------------------------------------------------------------------- #
def apply_weight(write: bool) -> int:
    n = 0
    # /specialty/ : ItemList（163件・13.2KB）を外して 220KB 以内に戻す
    p = PUBLIC / "specialty" / "index.html"
    raw = p.read_text(encoding="utf-8")
    new = raw
    for m in re.finditer(r'(<script[^>]*application/ld\+json[^>]*>)(.*?)(</script>)', raw, re.S):
        body = m.group(2)
        try:
            d = json.loads(body)
        except Exception:
            continue
        g = d.get("@graph", [])
        if any(x.get("@type") == "ItemList" for x in g):
            d2 = {"@context": d.get("@context"), "@graph": [x for x in g if x.get("@type") != "ItemList"]}
            s = json.dumps(d2, ensure_ascii=False, separators=(",", ":"))
            new = new.replace(m.group(0), m.group(1) + s + m.group(3), 1)
            break
    if new != raw:
        n += 1
        if write:
            p.write_text(new, encoding="utf-8")
    # /online-tutoring/ : r34:compare-cta の重複CTA段落を外す（約900B）
    p2 = PUBLIC / "online-tutoring" / "index.html"
    raw2 = p2.read_text(encoding="utf-8")
    new2 = re.sub(r'<!-- r34:compare-cta:start -->.*?<!-- r34:compare-cta:end -->', '', raw2, count=1, flags=re.S)
    if new2 != raw2:
        n += 1
        if write:
            p2.write_text(new2, encoding="utf-8")
    return n


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    write = not args.check

    # 1. HTML
    n_html = 0
    for u, p in page_paths().items():
        raw = p.read_text(encoding="utf-8")
        new = fix_body_tag(raw)
        new = dedupe_block_pages(new, u)
        if new != raw:
            n_html += 1
            if write:
                p.write_text(new, encoding="utf-8")
    print("html:", n_html)

    # 2. mid CTA
    print("mid:", apply_mid(write))
    print("mid-id-repair:", repair_mid_ids(write))
    # 3. guides
    print("guides:", apply_guides(write))
    # 4. titles/h1/breadcrumb
    print("titles/h1/bc:", apply_titles_h1(write))
    # 5. backlinks
    print("backlinks:", apply_backlinks(write))
    # 6. weight
    print("weight:", apply_weight(write))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
