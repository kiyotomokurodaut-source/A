#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第98弾: 統合(r394)で崩れた技術項目の一括修復（冪等・--check対応）。

対象（すべて public/**/index.html の静的修復）:
  1. <body> 開始タグ欠落ページへ <body> を補う
  2. /futoko/ の重複末尾（初回 </main> 以降〜2回目 </main> まで）を除去
  3. /specialty/eigo/・/specialty/sugaku/ の余剰 </ul> を除去
  4. r27-cta-title の id 重複を連番化（2個目以降に -2, -3 …）
  5. r27:cro-mid はあるが oaMessage が無いページの LINE ボタンを相談文プリフィルへ
  6. <img src="/profile.jpg"> を /profile-160.webp（srcset付き）へ
  7. FAQPage JSON-LD のうち、画面上に表示されていない質問を mainEntity から外す
  8. Course.hasCourseInstance.offers に price（最安プラン 24,000円）を補う
  9. /online-juku/sokei/ のパンくず JSON-LD 名を画面表記へ一致
 10. /study-guides/chokuzen-1kagetsu-yuusenjunni/ の短いFAQ回答を補筆（画面＋JSON-LD）
 11. /site-map/ の重複 <li> を除去（250KB未満へ）
 12. /study-guides/kobun-shugo-hakaku/ の title を15字以上へ

    python3 tools/s98_repair_core.py            # 適用
    python3 tools/s98_repair_core.py --check    # 残件の点検のみ
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

OPEN = '<script type="application/ld+json">'
CLOSE = "</script>"


def route(p: Path) -> str:
    rel = p.relative_to(PUBLIC).as_posix()
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[: -len("index.html")]
    return "/" + rel


def pages():
    return sorted(PUBLIC.rglob("index.html"))


def separators(body: str):
    if '": ' in body and '", "' in body:
        return ", ", ": "
    return ",", ":"


def nodes_of(data):
    """JSON-LD データのノード一覧（@graph が無い単一ノードも扱う）。"""
    if isinstance(data, dict):
        if isinstance(data.get("@graph"), list):
            return data["@graph"]
        return [data]
    if isinstance(data, list):
        return data
    return []


def rewrite_jsonld(raw: str, fn) -> str:
    """全 JSON-LD ブロックに関数 fn(data)->(data, changed) を適用。"""
    out = []
    cursor = 0
    changed = False
    while True:
        s = raw.find(OPEN, cursor)
        if s < 0:
            out.append(raw[cursor:])
            break
        e = raw.find(CLOSE, s)
        if e < 0:
            out.append(raw[cursor:])
            break
        out.append(raw[cursor:s])
        body = raw[s + len(OPEN): e]
        try:
            data = json.loads(body)
        except Exception:
            out.append(raw[s:e])
            cursor = e
            continue
        new, ch = fn(data)
        if ch:
            changed = True
            sep = separators(body)
            out.append(OPEN + json.dumps(new, ensure_ascii=False, separators=sep))
        else:
            out.append(raw[s:e])
        cursor = e
    return "".join(out) if changed else raw


def visible_text(raw: str) -> str:
    t = re.sub(r"<script\b.*?</script>", "", raw, flags=re.S)
    t = re.sub(r"<style\b.*?</style>", "", t, flags=re.S)
    t = re.sub(r"<[^>]+>", "", t)
    return html.unescape(re.sub(r"\s+", "", t))


def fix_dup_chunk(raw: str) -> str:
    """faq の直後〜faq-2 の末尾まで（重複ブロック）を除去（eigo / sugaku）。"""
    i = raw.find('<section id="faq">')
    if i < 0 or '<section id="faq-2">' not in raw:
        return raw
    je = raw.find("</section>", i) + len("</section>")
    j2 = raw.find('<section id="faq-2">')
    je2 = raw.find("</section>", j2) + len("</section>")
    if je <= 0 or je2 <= je:
        return raw
    return raw[:je] + raw[je2:]


def fix_body(raw: str) -> str:
    if re.search(r"<body\b", raw):
        return raw
    if "</head>" in raw:
        return raw.replace("</head>", "</head><body>", 1)
    return raw


def fix_futoko(raw: str) -> str:
    if raw.count("</main>") > 1:
        i1 = raw.find("</main>")
        i2 = raw.find("</main>", i1 + 1)
        if i2 > 0:
            return raw[:i1] + raw[i2:]
    return raw


def fix_ul(raw: str) -> str:
    if "</div>\n</ul><p>進め方は、" in raw:
        return raw.replace("</div>\n</ul><p>進め方は、", "</div>\n<p>進め方は、")
    return raw


def fix_dup_cta_id(raw: str) -> str:
    if raw.count('id="r27-cta-title"') <= 1:
        return raw
    pat = re.compile(
        r'(<section aria-labelledby=")r27-cta-title(" class="r27-cta">)(.*?)(<h2 class="r27-heading" id=")r27-cta-title(")',
        re.S,
    )
    count = 0
    res = []
    pos = 0
    for mm in pat.finditer(raw):
        count += 1
        res.append(raw[pos:mm.start()])
        if count == 1:
            res.append(mm.group(0))
        else:
            res.append(
                f"{mm.group(1)}r27-cta-title-{count}{mm.group(2)}{mm.group(3)}"
                f"{mm.group(4)}r27-cta-title-{count}{mm.group(5)}"
            )
        pos = mm.end()
    res.append(raw[pos:])
    return "".join(res)


def oa_href_for(url: str) -> str:
    from urllib.parse import quote
    sys.path.insert(0, str(ROOT / "tools"))
    import line_cro_r27 as L  # type: ignore
    cat = L.category(url)
    return cat  # placeholder


def fix_oa_missing(raw: str, url: str) -> str:
    if "line.me/R/oaMessage" in raw:
        return raw
    m = re.search(r"<!-- r27:cro-mid:start -->(.*?)<!-- r27:cro-mid:end -->", raw, re.S)
    if not m:
        return raw
    block = m.group(1)
    if 'href="https://lin.ee/VKV65IQ"' not in block:
        return raw
    from urllib.parse import quote
    import line_cro_r27 as L  # type: ignore
    cat = L.category(url)
    label = L.page_label(raw, url)
    prompt = L.prompt_text(cat, label)
    href = L.OA_BASE + quote(prompt, safe="")
    newblock = block.replace('href="https://lin.ee/VKV65IQ"', f'href="{html.escape(href)}"', 1)
    return raw[:m.start()] + "<!-- r27:cro-mid:start -->" + newblock + "<!-- r27:cro-mid:end -->" + raw[m.end():]


def fix_profile_img(raw: str) -> str:
    if 'src="/profile.jpg"' not in raw:
        return raw
    # img タグ内だけを対象（JSON-LD の "image":"...profile.jpg" は触らない）
    def repl(mm: re.Match) -> str:
        tag = mm.group(0)
        if 'src="/profile.jpg"' not in tag:
            return tag
        tag = tag.replace('src="/profile.jpg"', 'src="/profile-160.webp"')
        if "srcset=" not in tag:
            tag = tag.replace("/>", ' srcset="/profile-160.webp 160w, /profile-300.webp 300w" sizes="96px"/>')
            if not tag.endswith("/>"):
                tag = tag[:-1] + ' srcset="/profile-160.webp 160w, /profile-300.webp 300w" sizes="96px">'
        return tag
    return re.sub(r"<img\b[^>]*>", repl, raw)


def fix_hidden_faq(raw: str) -> str:
    if "FAQPage" not in raw:
        return raw
    text = visible_text(raw)

    def fn(data):
        changed = False
        nodes = nodes_of(data)
        for n in nodes:
            if isinstance(n, dict) and n.get("@type") == "FAQPage":
                ent = n.get("mainEntity") or []
                keep = [it for it in ent if isinstance(it, dict) and re.sub(r"\s", "", it.get("name", "")) in text]
                if len(keep) != len(ent):
                    n["mainEntity"] = keep
                    changed = True
        return data, changed

    return rewrite_jsonld(raw, fn)


def fix_course_price(raw: str) -> str:
    if '"Course"' not in raw:
        return raw

    def fn(data):
        changed = False
        nodes = nodes_of(data)
        for n in nodes:
            if isinstance(n, dict) and n.get("@type") == "Course":
                hci = n.get("hasCourseInstance")
                if isinstance(hci, dict):
                    off = hci.get("offers")
                else:
                    off = n.get("offers")
                opts = off if isinstance(off, list) else ([off] if isinstance(off, dict) else [])
                if not opts:
                    n["hasCourseInstance"] = {
                        "@type": "CourseInstance",
                        "courseMode": "online",
                        "offers": {
                            "@type": "Offer",
                            "price": 24000,
                            "priceCurrency": "JPY",
                            "category": "月額（税込・月4セット分）",
                            "url": "https://kurodaschool.jp/pricing/",
                        },
                    }
                    changed = True
                    continue
                for o in opts:
                    if isinstance(o, dict) and not o.get("price"):
                        o["price"] = int(o.get("lowPrice") or 24000)
                        if not o.get("priceCurrency"):
                            o["priceCurrency"] = "JPY"
                        changed = True
        return data, changed

    return rewrite_jsonld(raw, fn)


def fix_sokei_bc(raw: str) -> str:
    if '"早慶対策のオンライン塾"' not in raw:
        return raw
    return raw.replace('"name": "早慶対策のオンライン塾"', '"name": "早慶 塾（オンライン個別指導）"').replace(
        '"name":"早慶対策のオンライン塾"', '"name":"早慶 塾（オンライン個別指導）"')


OLD_ANS = "形式確認の範囲にとどめ、解き直しの比重を上げてください。"
NEW_ANS = "新しい年度は形式確認の範囲にとどめ、1回解いたら解き直しと失点の見直しに時間を使ってください。"


def fix_short_answer(raw: str) -> str:
    return raw.replace(OLD_ANS, NEW_ANS)


def fix_site_map(raw: str) -> str:
    m = re.search(r"<main\b.*?</main>", raw, re.S)
    if not m:
        return raw
    main = m.group(0)
    seen = set()
    parts = []
    last = 0

    def repl(mm: re.Match) -> str:
        chunk = mm.group(0)
        hm = re.search(r'href="(/[^"#]*)"', chunk)
        if hm:
            h = hm.group(1)
            if h in seen:
                return ""
            seen.add(h)
        return chunk

    new_main = re.sub(r"<li\b[^>]*>.*?</li>", repl, main, flags=re.S)
    if new_main == main:
        return raw
    return raw[:m.start()] + new_main + raw[m.end():]


def fix_kobun_title(raw: str) -> str:
    old = "<title>古文の主語把握のコツ｜黒田塾</title>"
    if old in raw:
        return raw.replace(old, "<title>古文の主語把握のコツ｜敬語と助動詞から主語を追う｜黒田塾</title>")
    return raw


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changed = 0
    remain = []

    for path in pages():
        url = route(path)
        raw = path.read_text(encoding="utf-8")
        orig = raw
        if url in ("/specialty/eigo/", "/specialty/sugaku/"):
            raw = fix_dup_chunk(raw)
        raw = fix_body(raw)
        if url == "/futoko/":
            raw = fix_futoko(raw)
        if url in ("/specialty/eigo/", "/specialty/sugaku/"):
            raw = fix_ul(raw)
        raw = fix_dup_cta_id(raw)
        raw = fix_oa_missing(raw, url)
        raw = fix_profile_img(raw)
        raw = fix_hidden_faq(raw)
        raw = fix_course_price(raw)
        if url == "/online-juku/sokei/":
            raw = fix_sokei_bc(raw)
        if url == "/study-guides/chokuzen-1kagetsu-yuusenjunni/":
            raw = fix_short_answer(raw)
        if url == "/site-map/":
            raw = fix_site_map(raw)
        if url == "/study-guides/kobun-shugo-hakaku/":
            raw = fix_kobun_title(raw)
        if raw != orig:
            changed += 1
            if not args.check:
                path.write_text(raw, encoding="utf-8")

    # 残件確認
    for path in pages():
        url = route(path)
        raw = path.read_text(encoding="utf-8")
        cur = raw
        if url in ("/specialty/eigo/", "/specialty/sugaku/"):
            cur = fix_dup_chunk(cur)
        cur = fix_body(cur)
        if url == "/futoko/":
            cur = fix_futoko(cur)
        if url in ("/specialty/eigo/", "/specialty/sugaku/"):
            cur = fix_ul(cur)
        cur = fix_dup_cta_id(cur)
        cur = fix_oa_missing(cur, url)
        cur = fix_profile_img(cur)
        cur = fix_hidden_faq(cur)
        cur = fix_course_price(cur)
        if url == "/online-juku/sokei/":
            cur = fix_sokei_bc(cur)
        if url == "/study-guides/chokuzen-1kagetsu-yuusenjunni/":
            cur = fix_short_answer(cur)
        if url == "/site-map/":
            cur = fix_site_map(cur)
        if url == "/study-guides/kobun-shugo-hakaku/":
            cur = fix_kobun_title(cur)
        if cur != raw:
            remain.append(url)

    print(f"s98_repair_core: changed {changed} pages / remaining {len(remain)}")
    if remain:
        print("\n".join(remain[:30]), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
