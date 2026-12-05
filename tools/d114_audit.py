#!/usr/bin/env python3
"""d114: 黒田塾サイトの SEO・MEO・LLMO を 70 観点で「強い／弱い」判定する点検ツール（読み取り専用）。

使い方:
  python3 tools/d114_audit.py                 # 標準出力に表
  python3 tools/d114_audit.py --md OUT.md     # Markdown の点検表を書き出す
  python3 tools/d114_audit.py --json OUT.json

判定は public/ の静的ファイルだけから行う（本番への通信はしない）。
"""
from __future__ import annotations

import argparse
import hashlib
import datetime as dt
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUB = ROOT / "public"
SITE = "https://kurodaschool.jp"
TODAY = dt.date(2026, 12, 4)

LD_RE = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
A_RE = re.compile(r'<a\s[^>]*href="([^"#?]*)[^"]*"[^>]*>(.*?)</a>', re.S)
TAG_RE = re.compile(r"<[^>]+>")


def url_of(p: Path) -> str:
    rel = p.parent.relative_to(PUB).as_posix()
    return "/" if rel == "." else f"/{rel}/"


def text_of(html: str) -> str:
    html = re.sub(r"<(script|style|noscript)[^>]*>.*?</\1>", " ", html, flags=re.S)
    return re.sub(r"\s+", " ", TAG_RE.sub(" ", html)).strip()


def main_of(html: str) -> str:
    m = re.search(r"<main[^>]*>(.*?)</main>", html, re.S)
    return m.group(1) if m else html


def disp_width(s: str) -> int:
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in s)


def meta(html: str, key: str, attr: str = "name") -> str | None:
    m = re.search(rf'<meta content="([^"]*)" {attr}="{re.escape(key)}"', html) or re.search(
        rf'<meta {attr}="{re.escape(key)}" content="([^"]*)"', html)
    return m.group(1) if m else None


def lds(html: str):
    out = []
    for m in LD_RE.finditer(html):
        try:
            d = json.loads(m.group(1))
        except Exception:
            out.append(None)
            continue
        out.extend(d.get("@graph", [d]) if isinstance(d, dict) else d)
    return out


def types(nodes):
    ts = set()
    for n in nodes:
        if not n:
            continue
        t = n.get("@type")
        ts.update(t if isinstance(t, list) else [t])
    return ts


class Page:
    def __init__(self, p: Path):
        self.path = p
        self.url = url_of(p)
        self.html = p.read_text(encoding="utf-8")
        self.main = main_of(self.html)
        self.text = text_of(self.main)
        m = re.search(r"<title>(.*?)</title>", self.html, re.S)
        self.title = (m.group(1).strip() if m else "")
        self.desc = meta(self.html, "description") or ""
        self.robots = meta(self.html, "robots") or ""
        m = re.search(r'<link href="([^"]+)" rel="canonical"', self.html) or re.search(
            r'<link rel="canonical" href="([^"]+)"', self.html)
        self.canonical = m.group(1) if m else ""
        self.nodes = lds(self.html)
        self.types = types(self.nodes)
        self.h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", self.html, re.S)
        self.noindex = "noindex" in self.robots
        self.is_guide = self.url.startswith("/study-guides/") and self.url != "/study-guides/"


def load():
    pages = [Page(p) for p in sorted(PUB.rglob("index.html"))]
    return [p for p in pages if not p.url.startswith("/vtuber")]


def check_all():
    pages = load()
    idx = [p for p in pages if not p.noindex]
    by_url = {p.url: p for p in pages}
    guides = [p for p in idx if p.is_guide]
    R = []

    def add(cat, name, ok, detail, examples=()):
        R.append({"cat": cat, "name": name, "verdict": "強い" if ok else "弱い",
                  "detail": detail, "examples": list(examples)[:5]})

    # ---------- 技術SEO ----------
    sm = (PUB / "sitemap.xml").read_text()
    locs = set(re.findall(r"<loc>([^<]+)</loc>", sm))
    want = {SITE + p.url for p in idx if p.canonical == SITE + p.url}
    miss = sorted(want - locs)
    extra = sorted(locs - want)
    add("技術SEO", "sitemap.xml と索引対象ページが一致", not miss and not extra,
        f"sitemap {len(locs)}件／索引対象 {len(want)}件、漏れ {len(miss)}・余分 {len(extra)}", miss + extra)
    bad = [p.url for p in idx if p.canonical != SITE + p.url]
    add("技術SEO", "canonical が全ページで自己参照", not bad, f"不一致 {len(bad)}件", bad)
    ni = [p.url for p in pages if p.noindex]
    add("技術SEO", "noindex は 404 などの意図したページだけ", len(ni) <= 3, f"noindex {len(ni)}件", ni)
    rb = (PUB / "robots.txt").read_text()
    add("技術SEO", "robots.txt が全体を許可し sitemap を示す",
        "Allow: /" in rb and "Sitemap:" in rb and "Disallow: /\n" not in rb, "Allow: / と Sitemap 行を確認")
    redir = (PUB / "_redirects").read_text() if (PUB / "_redirects").exists() else ""
    rlines = [l.split() for l in redir.splitlines() if l.strip() and not l.startswith("#")]
    srcs = {l[0] for l in rlines if len(l) >= 2}
    dead, chain = [], []
    for l in rlines:
        if len(l) < 2 or l[1].startswith("http"):
            continue
        dest = l[1].split("?")[0].split("#")[0]
        if "*" in dest or ":splat" in dest:
            continue
        if dest.rstrip("/") + "/" not in by_url and dest not in by_url and not (PUB / dest.lstrip("/")).exists():
            dead.append(f"{l[0]} → {l[1]}")
        if dest in srcs or dest.rstrip("/") in srcs:
            chain.append(f"{l[0]} → {l[1]}")
    add("技術SEO", "_redirects の行き先が実在する", not dead, f"行き先なし {len(dead)}件", dead)
    add("技術SEO", "リダイレクトの連鎖がない", not chain, f"連鎖 {len(chain)}件", chain)
    broken = []
    for p in idx:
        for href, _ in A_RE.findall(p.main):
            if href.startswith("/") and not href.startswith("//"):
                h = href if href.endswith("/") or "." in href.rsplit("/", 1)[-1] else href + "/"
                if h not in by_url and not (PUB / h.lstrip("/")).exists() and not (PUB / h.lstrip("/") / "index.html").exists():
                    broken.append(f"{p.url} → {href}")
    add("技術SEO", "本文の内部リンク切れがない", not broken, f"リンク切れ {len(broken)}件", broken)
    noslash = sorted({href for p in idx for href, _ in A_RE.findall(p.main)
                      if href.startswith("/") and not href.endswith("/") and "." not in href.rsplit("/", 1)[-1] and href != ""})
    add("技術SEO", "内部リンクの末尾スラッシュがそろう（301を経由しない）", not noslash, f"スラッシュなし {len(noslash)}種", noslash)
    big = [f"{p.url} ({len(p.html.encode())//1024}KB)" for p in idx if len(p.html.encode()) > 250_000]
    add("技術SEO", "HTML が 250KB 未満", not big, f"超過 {len(big)}件", big)
    hdr = (PUB / "_headers").read_text() if (PUB / "_headers").exists() else ""
    assets = sorted({m for p in idx for m in re.findall(r'(?:href|src)="(/assets/[^"]+)"', p.html)})
    mut, stale = [], []
    blocks = re.split(r"\n(?=/)", hdr)
    for a in assets:
        tag = re.search(r"-([0-9a-f]{12})\.(?:css|js)$", a)
        f = PUB / a.lstrip("/")
        if not tag or not f.exists():
            continue
        if hashlib.sha256(f.read_bytes()).hexdigest()[:12] != tag.group(1):
            stale.append(a)  # 名前の印と中身が違う＝配信側が安全のため再検証にしている
            continue
        ok = any(b.split("\n", 1)[0].strip() == a and "immutable" in b for b in blocks)
        if not ok:
            mut.append(a)
    add("技術SEO", "ハッシュ付きの CSS・JS が immutable で長期キャッシュ", not mut and not stale,
        f"immutable なし {len(mut)}件・名前の印と中身がずれて再検証 {len(stale)}件", mut + stale)
    sec = {k: (k.lower() in hdr.lower()) for k in
           ["Strict-Transport-Security", "X-Content-Type-Options", "Referrer-Policy", "X-Frame-Options", "Permissions-Policy"]}
    add("技術SEO", "セキュリティヘッダー（HSTS など）を設定", all(sec.values()),
        "、".join(f"{k}:{'あり' if v else 'なし'}" for k, v in sec.items()))
    nolang = [p.url for p in pages if '<html lang="ja"' not in p.html]
    add("技術SEO", '<html lang="ja"> が全ページ', not nolang, f"なし {len(nolang)}件", nolang)
    novp = [p.url for p in pages if 'name="viewport"' not in p.html]
    add("技術SEO", "viewport 指定（モバイル対応）", not novp, f"なし {len(novp)}件", novp)
    imgs = [(p.url, m) for p in idx for m in re.findall(r"<img\b[^>]*>", p.html)]
    nowh = [u for u, m in imgs if "width=" not in m or "height=" not in m]
    add("技術SEO", "画像に width・height（CLS 対策）", not nowh, f"画像 {len(imgs)}枚中 指定なし {len(nowh)}", nowh)
    noalt = [u for u, m in imgs if not re.search(r'alt="[^"]+"', m) and 'alt=""' not in m]
    add("技術SEO", "画像に alt", not noalt, f"alt なし {len(noalt)}", noalt)
    add("技術SEO", "RSS（feed.xml）がある", (PUB / "feed.xml").exists(), "feed.xml")
    keyf = [f for f in PUB.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}\.txt", f.name)]
    add("技術SEO", "IndexNow の鍵ファイルがある", bool(keyf), f"{len(keyf)}件")
    nf = by_url.get("/404/") or next((p for p in pages if p.path.name == "404.html"), None)
    p404 = PUB / "404.html"
    ok404 = p404.exists() and "noindex" in p404.read_text(encoding="utf-8")
    add("技術SEO", "404 ページが noindex で用意されている", ok404, "public/404.html")

    # クリック深度
    links = {p.url: {h if h.endswith("/") else h + "/" for h, _ in A_RE.findall(p.html)
                     if h.startswith("/") and not h.startswith("//") and "." not in h.rsplit("/", 1)[-1]} for p in idx}
    depth = {"/": 0}
    q = ["/"]
    while q:
        u = q.pop(0)
        for v in links.get(u, ()):
            if v in by_url and v not in depth:
                depth[v] = depth[u] + 1
                q.append(v)
    deep = [f"{u} (深さ{depth.get(u, '到達不能')})" for u in (p.url for p in idx) if depth.get(u, 99) > 3]
    add("技術SEO", "トップから3クリック以内に全ページ", not deep, f"4クリック以上・到達不能 {len(deep)}件", deep)

    # ---------- ページ内SEO ----------
    tc = Counter(p.title for p in idx)
    dup = [t for t, c in tc.items() if c > 1]
    add("ページ内SEO", "title が全ページで固有", not dup, f"重複 {len(dup)}種", dup)
    wide = sorted(((disp_width(p.title) // 2, p.url) for p in idx if disp_width(p.title) / 2 > 33), reverse=True)
    add("ページ内SEO", "title が検索結果で切れない長さ（全角33字相当以内）", len(wide) <= 5,
        f"超過 {len(wide)}件", [f"{u} ({w}字相当)" for w, u in wide])
    dc = Counter(p.desc for p in idx)
    dd = [d[:40] for d, c in dc.items() if c > 1]
    add("ページ内SEO", "description が全ページで固有", not dd, f"重複 {len(dd)}種", dd)
    dl = [f"{p.url} ({len(p.desc)}字)" for p in idx if not (50 <= len(p.desc) <= 140)]
    add("ページ内SEO", "description が50〜140字", len(dl) <= 5, f"範囲外 {len(dl)}件", dl)
    h1bad = [p.url for p in idx if len(p.h1) != 1]
    add("ページ内SEO", "h1 が各ページ1つ", not h1bad, f"0個か2個以上 {len(h1bad)}件", h1bad)
    skip = []
    for p in idx:
        lv = [int(x) for x in re.findall(r"<h([1-6])[\s>]", p.main)]
        if any(b - a > 1 for a, b in zip(lv, lv[1:])):
            skip.append(p.url)
    add("ページ内SEO", "見出しの階層が飛ばない", len(skip) <= 3, f"飛び {len(skip)}件", skip)
    og = [p.url for p in idx if not all(meta(p.html, k, "property") for k in ("og:title", "og:description", "og:image"))]
    add("ページ内SEO", "OGP（title・description・image）", not og, f"欠け {len(og)}件", og)
    tw = [p.url for p in idx if not meta(p.html, "twitter:card")]
    add("ページ内SEO", "X（Twitter）カード", not tw, f"なし {len(tw)}件", tw)
    bc = [p.url for p in idx if p.url != "/" and "BreadcrumbList" not in p.types]
    add("ページ内SEO", "パンくず（BreadcrumbList）", not bc, f"なし {len(bc)}件", bc)
    lm = [p.url for p in idx if not meta(p.html, "last-modified")]
    add("ページ内SEO", "更新日（last-modified）を明示", not lm, f"なし {len(lm)}件", lm)
    short = [f"{p.url} ({len(p.text)}字)" for p in guides if len(p.text) < 3000]
    add("ページ内SEO", "学習ガイドの本文が3,000字以上", not short, f"不足 {len(short)}/{len(guides)}", short)
    thin = [f"{p.url} ({len(p.text)}字)" for p in idx if len(p.text) < 1200 and p.url not in ("/contact/", "/site-map/")]
    add("ページ内SEO", "薄いページ（本文1,200字未満）がない", len(thin) <= 5, f"{len(thin)}件", thin)
    head = defaultdict(list)
    for p in idx:
        head[p.title.split("｜")[0].strip()].append(p.url)
    cann = [f"{k}: {', '.join(v)}" for k, v in head.items() if len(v) > 1]
    add("ページ内SEO", "同じ主題名の title がない（共食い防止）", not cann, f"{len(cann)}組", cann)

    # ---------- 内部リンク ----------
    inbound = Counter()
    inmain = Counter()
    for p in idx:
        for h in links[p.url]:
            if h != p.url:
                inbound[h] += 1
        for h, _ in A_RE.findall(p.main):
            h2 = h if h.endswith("/") else h + "/"
            if h2 != p.url:
                inmain[h2] += 1
    orph = [f"{p.url} ({inbound[p.url]})" for p in idx if p.url != "/" and inbound[p.url] < 3]
    add("内部リンク", "被リンク3本以上（孤立ページなし）", not orph, f"3本未満 {len(orph)}件", orph)
    weakm = [f"{p.url} ({inmain[p.url]})" for p in idx if p.url != "/" and inmain[p.url] < 2]
    add("内部リンク", "本文中からの被リンク2本以上", not weakm, f"2本未満 {len(weakm)}件", weakm)
    g5 = [f"{p.url} ({inbound[p.url]})" for p in guides if inbound[p.url] < 5]
    add("内部リンク", "学習ガイドの被リンク5本以上", not g5, f"5本未満 {len(g5)}/{len(guides)}", g5)
    generic = Counter()
    for p in idx:
        for _, a in A_RE.findall(p.main):
            t = text_of(a)
            if t in ("こちら", "ここ", "詳しくはこちら", "こちらから", "click", "more"):
                generic[p.url] += 1
    add("内部リンク", "「こちら」など中身のないアンカーがない", not generic, f"{sum(generic.values())}本", list(generic))
    rel = [p.url for p in guides if len(re.findall(r'<a ', (re.search(r'class="r31-related(.*?)</(section|aside|div)>', p.html, re.S) or re.search(r'class="r15-related(.*?)</(section|aside|div)>', p.html, re.S) or [None, ""])[1] if (re.search(r'class="r31-related(.*?)</(section|aside|div)>', p.html, re.S) or re.search(r'class="r15-related(.*?)</(section|aside|div)>', p.html, re.S)) else "")) < 3]
    add("内部リンク", "学習ガイドの末尾に関連記事3本以上", not rel, f"不足 {len(rel)}件", rel)

    # ---------- 構造化データ ----------
    badld = [p.url for p in pages if None in p.nodes]
    add("構造化データ", "JSON-LD がすべて読める", not badld, f"壊れ {len(badld)}件", badld)
    faqbad = []
    for p in idx:
        n = next((n for n in p.nodes if n and n.get("@type") == "FAQPage"), None)
        if n:
            fsec = re.search(r'<section[^>]*id="faq"[^>]*>(.*?)</section>', p.main, re.S)
            shown = max(len(re.findall(r'<details', p.main)), len(re.findall(r'class="faq-q', p.main)),
                        len(re.findall(r'<h3', fsec.group(1))) if fsec else 0)
            if shown and shown < len(n.get("mainEntity", [])):
                faqbad.append(f"{p.url} (表示{shown}/LD{len(n.get('mainEntity', []))})")
    add("構造化データ", "FAQPage の問いが画面にも出ている", not faqbad, f"不一致 {len(faqbad)}件", faqbad)
    top = by_url["/"]
    org = next((n for n in top.nodes if n and "EducationalOrganization" in str(n.get("@type"))), {})
    add("構造化データ", "組織（EducationalOrganization）に logo・sameAs・contactPoint",
        all(org.get(k) for k in ("logo", "sameAs", "contactPoint")), f"sameAs {len(org.get('sameAs', []))}件")
    per = next((n for n in top.nodes if n and n.get("@type") == "Person"), {})
    add("構造化データ", "代表（Person）に出身校・肩書・sameAs", all(per.get(k) for k in ("alumniOf", "jobTitle", "sameAs")),
        f"alumniOf {'あり' if per.get('alumniOf') else 'なし'}")
    rev = [p.url for p in idx if {"Review", "AggregateRating"} & p.types or '"aggregateRating"' in p.html]
    add("構造化データ", "架空の評価（Review・AggregateRating）を載せていない", not rev, f"{len(rev)}件", rev)
    art = [p.url for p in guides if not any(n and n.get("@type") in ("Article", "BlogPosting") and n.get("author") and n.get("dateModified") for n in p.nodes)]
    add("構造化データ", "学習ガイドの Article に著者・更新日", not art, f"欠け {len(art)}件", art)
    sp = [p.url for p in idx if '"speakable"' not in p.html]
    add("構造化データ", "speakable（音声・AI 向けの要点指定）", len(sp) <= 2, f"なし {len(sp)}件", sp)

    # ---------- 中身・信頼性 ----------
    nob = [p.url for p in guides if 'class="byline"' not in p.html and "著者" not in p.text[:3000]]
    add("中身・信頼性", "学習ガイドに著者表示", not nob, f"なし {len(nob)}件", nob)
    nosrc = [p.url for p in guides if not re.search(r'href="https?://[^"]*(\.go\.jp|\.ac\.jp|\.lg\.jp|dnc\.ac\.jp)', p.main)]
    add("中身・信頼性", "学習ガイドが一次情報（大学・官公庁）にリンク", len(nosrc) <= len(guides) * 0.4,
        f"一次情報リンクなし {len(nosrc)}/{len(guides)}", nosrc)
    banned = re.compile(r"合格保証|合格率\s*\d|No\.?1|ナンバーワン|業界最安|\d+名合格|合格者数\s*\d")
    def claims(t):  # 「合格保証」に注意、のような読者への注意喚起は除く
        for m in banned.finditer(t):
            near = t[max(0, m.start() - 2):m.end() + 30]
            if near[:2].endswith("「") or re.search(r"確認|表現|注意|うのみ|見分け", near):
                continue
            return True
        return False
    bc2 = [p.url for p in idx if claims(p.text)]
    add("中身・信頼性", "誇大表現（合格保証・No.1・合格者数）がない", not bc2, f"{len(bc2)}件", bc2)
    sci = [p.url for p in idx if re.search(r"理科は[^。]{0,30}共通テストレベルまで", p.text)]
    add("中身・信頼性", "理科の範囲が正確（高校受験は全範囲・大学受験は基礎科目まで）", not sci,
        f"あいまいな表記 {len(sci)}件", sci)
    rikei = [p.url for p in idx if re.search(r"理系数学[^。]{0,15}(指導|対応)します", p.text)]
    add("中身・信頼性", "数学の範囲が正確（文系数学まで）", not rikei, f"{len(rikei)}件", rikei)
    trial = Counter()
    for p in idx:
        for m in re.findall(r"体験授業[^。]{0,25}?([0-9,]+)円", p.text):
            trial[m] += 1
    add("中身・信頼性", "体験授業の料金表記が1つにそろう（1時間3,000円）", set(trial) <= {"3,000"}, f"{dict(trial)}")
    addr = [p.url for p in pages if "西片" in p.html]
    add("中身・信頼性", "住所を出していない（方針どおり）", not addr, f"{len(addr)}件", addr)
    fresh = sum(1 for p in idx if (meta(p.html, "last-modified") or "2000-01-01") >= str(TODAY - dt.timedelta(days=90)))
    add("中身・信頼性", "90日以内に更新したページが8割以上", fresh >= len(idx) * 0.8, f"{fresh}/{len(idx)}")

    # ---------- 狙う検索語 ----------
    def has_page(pat):
        return [p.url for p in idx if re.search(pat, p.title)]
    for label, pat in [
        ("東大対策の塾", r"東大.*塾|東京大学.*塾"), ("早慶対策の塾", r"早慶.*塾|早稲田.*塾"),
        ("MARCH対策の塾", r"MARCH.*塾"), ("京大対策の塾", r"京大.*塾|京都大学.*塾"),
        ("関関同立対策の塾", r"関関同立.*塾"), ("上智対策の塾", r"上智.*塾"),
        ("成成明学（成蹊・成城・明治学院）対策の塾", r"成成明学.*塾|成蹊.*塾|明治学院.*塾"),
        ("一橋対策の塾", r"一橋.*塾"), ("東京科学大（旧東工大）対策の塾", r"科学大.*塾|東工大.*塾"),
        ("医学部対策の塾", r"医学部.*塾"), ("地方・近くに塾がない人向け", r"塾がない|地方.*塾|田舎.*塾"),
        ("中学受験の塾・家庭教師", r"中学受験.*(塾|家庭教師|個別)"), ("補習・学校の勉強の塾", r"補習"),
        ("なんとなく塾を探す人（塾の選び方）", r"塾の選び方|塾選び|塾 選び方"),
    ]:
        hit = has_page(pat)
        add("狙う検索語", f"「{label}」を title に持つ受け皿ページ", bool(hit), f"{len(hit)}件", hit)

    # ---------- MEO ----------
    tels = Counter()
    for p in idx:
        for t in re.findall(r'href="tel:([^"]+)"', p.html):
            tels[t] += 1
    add("MEO", "電話番号の表記が全ページで1つ", len(tels) <= 1, f"{dict(tels)}")
    names = Counter(n.get("name") for p in idx for n in p.nodes if n and "Organization" in str(n.get("@type")))
    add("MEO", "組織名が全ページで「黒田塾」に統一", set(names) <= {"黒田塾"}, f"{dict(names)}")
    add("MEO", "対応地域（areaServed）と受付時間を構造化", bool(org.get("areaServed")) and bool(org.get("openingHoursSpecification")),
        f"areaServed {len(org.get('areaServed', []))}件")
    gbp = [s for s in org.get("sameAs", []) if re.search(r"google\.[a-z.]+/maps|g\.page|maps\.app\.goo\.gl|business\.google", s)]
    add("MEO", "Googleビジネスプロフィールを sameAs で結ぶ", bool(gbp), f"{gbp or 'なし（GBPのURLが必要）'}")
    pref = [p.url for p in idx if re.search(r"(北海道|[一-龥]{2,3}[県府都])[^｜]{0,12}(オンライン塾|塾|家庭教師)", p.title)]
    add("MEO", "地域名つきの受け皿ページ（例：〇〇県 オンライン塾）", len(pref) >= 10, f"{len(pref)}件", pref)
    ct = by_url.get("/contact/")
    add("MEO", "問い合わせページに電話・メール・LINEの3経路", bool(ct) and all(k in ct.html for k in ("tel:", "mailto:", "line.me")),
        "contact")
    ab = by_url.get("/about/")
    add("MEO", "オンライン専業・全国対応を about に明記", bool(ab) and "全国" in ab.text and "オンライン" in ab.text, "about")

    # ---------- LLMO ----------
    bots = ["GPTBot", "OAI-SearchBot", "ClaudeBot", "PerplexityBot", "Google-Extended", "Applebot", "Bingbot", "CCBot"]
    allowed = [b for b in bots if f"User-agent: {b}" in rb]
    add("LLMO", "主要AIクローラーを robots.txt で許可", len(allowed) >= 6, f"{', '.join(allowed)}")
    ll = (PUB / "llms.txt").read_bytes()
    add("LLMO", "llms.txt が簡潔（50KB以下で全体像と主要URL）", len(ll) <= 50_000, f"{len(ll)//1024}KB")
    add("LLMO", "llms-full.txt がある", (PUB / "llms-full.txt").exists(), f"{(PUB / 'llms-full.txt').stat().st_size//1024}KB")
    try:
        fj = json.loads((PUB / "facts.json").read_text())
        okf = True
    except Exception:
        fj, okf = {}, False
    add("LLMO", "facts.json が正しい JSON", okf, f"{(PUB / 'facts.json').stat().st_size//1024}KB")
    nomd = [p.url for p in idx if not (p.path.parent / "index.md").exists()]
    add("LLMO", "全ページに Markdown 版（index.md）", not nomd, f"なし {len(nomd)}件", nomd)
    nosum = [p.url for p in guides if 'class="summary-box"' not in p.html and "要点" not in p.text[:1500]]
    add("LLMO", "学習ガイドの冒頭に要点（答えから）", not nosum, f"なし {len(nosum)}件", nosum)
    add("LLMO", "同名の別塾との区別（disambiguatingDescription）", bool(org.get("disambiguatingDescription")), "トップの組織情報")
    faqn = sum(len(n.get("mainEntity", [])) for p in idx for n in p.nodes if n and n.get("@type") == "FAQPage")
    add("LLMO", "サイト全体のQ&Aが十分（500問以上）", faqn >= 500, f"{faqn}問")
    ent = [p.url for p in idx if "黒田清友" not in p.text]
    add("LLMO", "全ページで代表者名（黒田清友）が本文に出る", len(ent) <= len(idx) * 0.05, f"なし {len(ent)}件", ent)
    return R, len(idx), len(guides)


def to_md(R, n, g):
    weak = [r for r in R if r["verdict"] == "弱い"]
    out = [f"# 黒田塾 SEO・MEO・LLMO 点検表（{TODAY.isoformat()}）", "",
           f"対象：public/ の索引対象 {n} ページ（うち学習ガイド {g} 本）。観点 {len(R)}、強い {len(R)-len(weak)}・弱い {len(weak)}。",
           "判定は `python3 tools/d114_audit.py` の実測。本番への通信はしていない。", ""]
    cat = None
    for i, r in enumerate(R, 1):
        if r["cat"] != cat:
            cat = r["cat"]
            out += ["", f"## {cat}", "", "| # | 観点 | 判定 | 実測 | 例 |", "|---|---|---|---|---|"]
        ex = "<br>".join(r["examples"]).replace("|", "／")
        out.append(f"| {i} | {r['name']} | {'**弱い**' if r['verdict']=='弱い' else '強い'} | {r['detail'].replace('|','／')} | {ex} |")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--md")
    ap.add_argument("--json")
    a = ap.parse_args()
    R, n, g = check_all()
    if a.md:
        Path(a.md).write_text(to_md(R, n, g), encoding="utf-8")
    if a.json:
        Path(a.json).write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
    weak = [r for r in R if r["verdict"] == "弱い"]
    for i, r in enumerate(R, 1):
        print(f"{i:2d} [{r['verdict']}] {r['cat']}｜{r['name']}：{r['detail']}" + (f"  例 {r['examples'][:3]}" if r['verdict'] == '弱い' else ""))
    print(f"観点 {len(R)}／強い {len(R)-len(weak)}／弱い {len(weak)}")
