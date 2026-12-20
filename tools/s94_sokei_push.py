#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第94弾: 「オンライン塾 早慶」（未ログイン11位）の1ページ目押し上げ。

    python3 tools/s94_sokei_push.py            # 適用（冪等）
    python3 tools/s94_sokei_push.py --check    # 未適用なら exit 1

- /online-juku/ ハブ（11位の実測ページ）: 題名・説明文の先頭に「オンライン塾 早慶」を置き、
  FAQ「オンライン塾 早慶はどこがいいですか？」を画面と FAQPage JSON-LD の両方に追加。
- /online-juku/sokei/（受け皿・r364 の題名は変えない）: FAQ「オンライン塾 早慶を探すとき、
  何を確認すればいいですか？」を画面と FAQPage JSON-LD の両方に追加。
- 関連する主要8ページの本文冒頭に、文脈アンカー「オンライン塾 早慶」への案内文を1本追加。
- 変更したページの更新日を3点そろえて TODAY にする。数値は /pricing/ 正本の範囲だけ。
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
TODAY = "2026-12-21"
TODAY_JP = "2026年12月21日"

HUB = "/online-juku/"
OLD_TITLE = "オンライン塾の大学群別対策｜東大・早慶・MARCH｜黒田塾"
NEW_TITLE = "オンライン塾 早慶・東大・MARCHの大学群別対策｜黒田塾"
OLD_DESC = ("東大・早慶・MARCHを目指す受験生のための、黒田塾のオンライン塾案内です。"
            "大学群ごとに形式と対策が違う理由と、各大学群の対策ページへの入口、選び方と料金の考え方をまとめています。")
NEW_DESC = ("オンライン塾 早慶・東大・MARCHを目指す受験生向けの大学群別ガイド。"
            "大学群ごとの対策の違い、学部別の配点ページへの入口、選び方と料金の考え方をまとめています。")

HUB_FAQ_Q = "オンライン塾 早慶はどこがいいですか？"
HUB_FAQ_A = ("早慶は学部ごとに配点も方式も違うため、志望学部の形式に合わせて計画と答案添削を組めるかで選びます。"
             "黒田塾は早稲田大学・慶應義塾大学の両方に合格実績があり、東大教育学部卒の代表が全回を担当します。"
             "学部別の配点と選び方はオンライン塾 早慶のページで整理しています。")

SOKEI = "/online-juku/sokei/"
# s59_audit は可視FAQの空白を除去してJSON-LDのnameと照合するため、質問文には空白を入れない
SOKEI_FAQ_Q = "オンライン塾早慶を探すとき、何を確認すればいいですか？"
SOKEI_FAQ_Q_OLD = "オンライン塾 早慶を探すとき、何を確認すればいいですか？"
SOKEI_FAQ_A = ("「オンライン塾 早慶」で塾を探すときは、志望学部の配点と方式、英語・小論文の記述添削が毎回同じ担当者に返るか、"
               "料金が月額で読めるかの3点を確認してください。黒田塾は東大教育学部卒の代表が全回を担当し、"
               "入塾金なしの月額制で、早慶の学部別の対策ページを用意しています。")
SOKEI_FAQ_A_OLD = ("志望学部の配点と方式、英語・小論文の記述添削が毎回同じ担当者に返るか、料金が月額で読めるかの3点を確認してください。"
                   "黒田塾は東大教育学部卒の代表が全回を担当し、入塾金なしの月額制で、早慶の学部別の対策ページを用意しています。")

NOTE_SOURCES = [
    "/specialty/sokei/",
    "/specialty/sokei-eigo/",
    "/specialty/sokei-kokugo/",
    "/specialty/sokei-shoronbun/",
    "/specialty/sokei-sugaku/",
    "/study-guides/juku-heiyou-norikae/",
    "/study-guides/sokei-juku-choosing/",
    "/study-guides/sokei-march-heigan/",
]

NOTE_START = "<!-- s94:sokei-note:start -->"
NOTE_END = "<!-- s94:sokei-note:end -->"
NOTE_HTML = (NOTE_START
             + '<p class="s94-sokei-note">早慶の学部・方式ごとの配点と塾選びは'
               '<a href="/online-juku/sokei/">オンライン塾 早慶</a>で整理しています。</p>'
             + NOTE_END)

LD_RE = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)


def bump(raw: str) -> str:
    m = re.search(r'<meta[^>]*content="(\d{4}-\d{2}-\d{2})"[^>]*name="last-modified"[^>]*>'
                  r'|<meta[^>]*name="last-modified"[^>]*content="(\d{4}-\d{2}-\d{2})"[^>]*>', raw)
    if not m:
        return raw
    old = m.group(1) or m.group(2)
    if old == TODAY:
        return raw
    raw = raw.replace(f'content="{old}" name="last-modified"', f'content="{TODAY}" name="last-modified"')
    raw = raw.replace(f'name="last-modified" content="{old}"', f'name="last-modified" content="{TODAY}"')
    raw = raw.replace(f'"dateModified":"{old}"', f'"dateModified":"{TODAY}"')
    raw = raw.replace(f'"dateModified": "{old}"', f'"dateModified": "{TODAY}"')
    raw = raw.replace(f'更新日：<time datetime="{old}">', f'更新日：<time datetime="{TODAY}">')
    raw = raw.replace(f'更新日： <time datetime="{old}">', f'更新日： <time datetime="{TODAY}">')
    raw = re.sub(r'<time datetime="\d{4}-\d{2}-\d{2}">\d{4}年\d{1,2}月\d{1,2}日</time>',
                 f'<time datetime="{TODAY}">{TODAY_JP}</time>', raw)
    raw = re.sub(r'(更新日：)\d{4}年\d{1,2}月\d{1,2}日', rf'\g<1>{TODAY_JP}', raw)
    return raw


def add_faq_jsonld(block: str, q: str, a: str) -> tuple[str, bool]:
    d = json.loads(block)
    changed = False
    nodes = d.get("@graph", [d]) if isinstance(d, dict) else d
    for node in nodes:
        if isinstance(node, dict) and node.get("@type") == "FAQPage":
            names = {it.get("name") for it in node.get("mainEntity", [])}
            if q not in names:
                node.setdefault("mainEntity", []).append({
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a},
                })
                changed = True
    if not changed:
        return block, False
    return json.dumps(d, ensure_ascii=False, separators=(",", ":")), True


def add_faq_visible(raw: str, q: str, a: str) -> tuple[str, bool]:
    if f"<summary>{q}</summary>" in raw:
        return raw, False
    item = f'<details class="answer-box"><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(a, quote=False)}</p></details>'
    # FAQセクション（id="faq"）の閉じタグの直前に追加
    m = re.search(r'<section id="faq">.*?</section>', raw, re.S)
    if not m:
        raise SystemExit("faq section not found")
    seg = m.group(0)
    new_seg = seg[:seg.rfind("</section>")] + item + "</section>"
    return raw[:m.start()] + new_seg + raw[m.end():], True


def process_page(path: str, faq: tuple[str, str] | None, check: bool) -> tuple[bool, list[str]]:
    p = PUBLIC / path.strip("/") / "index.html"
    raw = p.read_text(encoding="utf-8")
    msgs = []
    new = raw
    if faq:
        q, a = faq
        new, _ = add_faq_visible(new, q, a)
        blocks = list(LD_RE.finditer(new))
        out = []
        last = 0
        for m in blocks:
            blk = m.group(2)
            if '"FAQPage"' in blk:
                nb, changed = add_faq_jsonld(blk, q, a)
                out.append(new[last:m.start(2)])
                out.append(nb)
                last = m.end(2)
        if out:
            out.append(new[last:])
            new = "".join(out)
        if f"<summary>{q}</summary>" not in new:
            msgs.append(f"{path}: faq visible missing")
    return new != raw, msgs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    todo = []
    problems = []

    # --- /online-juku/ hub ---
    hp = PUBLIC / HUB.strip("/") / "index.html"
    hraw = hp.read_text(encoding="utf-8")
    if OLD_TITLE in hraw:
        todo.append("hub:title")
    elif NEW_TITLE not in hraw:
        problems.append("hub: title neither old nor new")
    if OLD_DESC in hraw:
        todo.append("hub:desc")
    elif NEW_DESC not in hraw:
        problems.append("hub: desc neither old nor new")
    if f"<summary>{HUB_FAQ_Q}</summary>" not in hraw:
        todo.append("hub:faq")

    # --- /online-juku/sokei/ ---
    sp = PUBLIC / SOKEI.strip("/") / "index.html"
    sraw = sp.read_text(encoding="utf-8")
    if f"<summary>{SOKEI_FAQ_Q}</summary>" not in sraw:
        todo.append("sokei:faq")
    if SOKEI_FAQ_Q_OLD in sraw:
        todo.append("sokei:faq-space-fix")

    # --- notes ---
    for path in NOTE_SOURCES:
        p = PUBLIC / path.strip("/") / "index.html"
        if not p.is_file():
            problems.append(f"{path}: missing")
            continue
        raw = p.read_text(encoding="utf-8")
        if NOTE_START not in raw:
            if not re.search(r'<p class="intro">.*?</p>', raw, re.S):
                problems.append(f"{path}: intro not found")
            todo.append(f"note:{path}")

    if NEW_DESC and not (50 <= len(NEW_DESC) <= 120):
        problems.append(f"hub desc len {len(NEW_DESC)}")
    if not (12 <= len(NEW_TITLE) <= 42):
        problems.append(f"hub title len {len(NEW_TITLE)}")

    if problems:
        print("問題:", problems[:10])
        return 1

    if args.check:
        if todo:
            print(f"s94_sokei_push: 未適用 {len(todo)}件 {todo[:10]}")
            return 1
        print("s94_sokei_push: PASS")
        return 0

    # apply hub
    hnew = hraw
    if OLD_TITLE in hnew:
        hnew = hnew.replace(OLD_TITLE, NEW_TITLE).replace(html.escape(OLD_TITLE, quote=False), NEW_TITLE)
    if OLD_DESC in hnew:
        hnew = hnew.replace(OLD_DESC, NEW_DESC).replace(html.escape(OLD_DESC, quote=False), NEW_DESC)
    hnew, _ = add_faq_visible(hnew, HUB_FAQ_Q, HUB_FAQ_A)
    blocks = list(LD_RE.finditer(hnew))
    out = []; last = 0
    for m in blocks:
        blk = m.group(2)
        nb = blk
        if '"FAQPage"' in blk:
            nb, _ch = add_faq_jsonld(blk, HUB_FAQ_Q, HUB_FAQ_A)
        out.append(hnew[last:m.start(2)]); out.append(nb); last = m.end(2)
    out.append(hnew[last:])
    hnew = "".join(out)
    hnew = bump(hnew)
    hp.write_text(hnew, encoding="utf-8")

    # apply sokei
    snew = sraw
    if SOKEI_FAQ_Q_OLD in snew:
        snew = snew.replace(SOKEI_FAQ_Q_OLD, SOKEI_FAQ_Q).replace(SOKEI_FAQ_A_OLD, SOKEI_FAQ_A)
        snew = bump(snew)
    if f"<summary>{SOKEI_FAQ_Q}</summary>" not in snew:
        snew, _ = add_faq_visible(snew, SOKEI_FAQ_Q, SOKEI_FAQ_A)
        blocks = list(LD_RE.finditer(snew))
        out = []; last = 0
        for m in blocks:
            blk = m.group(2)
            nb = blk
            if '"FAQPage"' in blk:
                nb, _ch = add_faq_jsonld(blk, SOKEI_FAQ_Q, SOKEI_FAQ_A)
            out.append(snew[last:m.start(2)]); out.append(nb); last = m.end(2)
        out.append(snew[last:])
        snew = "".join(out)
        snew = bump(snew)
    sp.write_text(snew, encoding="utf-8")

    # apply notes
    n_changed = 0
    for path in NOTE_SOURCES:
        p = PUBLIC / path.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        if NOTE_START in raw:
            continue
        m = re.search(r'<p class="intro">.*?</p>', raw, re.S)
        raw2 = raw[:m.end()] + NOTE_HTML + raw[m.end():]
        raw2 = bump(raw2)
        p.write_text(raw2, encoding="utf-8")
        n_changed += 1

    print(f"s94_sokei_push: hub再設計・sokei FAQ追加・文脈アンカー {n_changed}ページ")
    return 0


if __name__ == "__main__":
    sys.exit(main())
