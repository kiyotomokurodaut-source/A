#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第95弾: 「早慶 塾」「オンライン塾 東大」の押し上げ（文脈アンカー・FAQ・リード・比較表）。

    python3 tools/s95_push.py            # 適用（冪等）
    python3 tools/s95_push.py --check    # 未適用なら exit 1

- 早慶 塾（未ログイン31位以下）:
  * /online-juku/sokei/・/specialty/sokei/ の r364 題名は変えない。
  * 関連する早慶ページ10本の本文冒頭に、文脈アンカー「早慶 塾」→ /online-juku/sokei/ を1本追加。
  * /online-juku/sokei/ に FAQ「早慶 塾を選ぶとき、最初に確認することは？」を追加（画面＋FAQPage）。
  * /specialty/sokei/ に FAQ「早慶 塾はどこがいいですか？」を追加（画面＋FAQPage）。
  * 2ページのリード（p.intro）に「早慶 塾」の一文を足す。
- オンライン塾 東大（未ログイン31位以下）:
  * /online-juku/todai/・/specialty/todai/ の r364 題名は変えない。
  * 関連する東大ページ10本の本文冒頭に、文脈アンカー「オンライン塾 東大」→ /online-juku/todai/ を1本追加。
  * /online-juku/todai/ に FAQ「オンライン塾 東大を探すとき、何を確認すればいいですか？」を追加。
  * /specialty/todai/ に FAQ「オンライン塾 東大はどこがいいですか？」を追加。
  * /online-juku/todai/ の比較表の見出しに「オンライン塾 東大」を入れ、東大に特化したオンライン講座の行を追加。
  * 2ページのリード（p.intro）に「オンライン塾 東大」の一文を足す。
- FAQ の JSON-LD name は、s59_audit の照合（可視FAQの空白を除去して比較）に合わせ、
  空白除去後の文字列を入れる。回答は40字以上。数値は /pricing/ 正本の範囲だけ。
- 変更したページの更新日を3点そろえて TODAY にする。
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

# ---- 文脈アンカー ----
SOKEI_ANCHOR_PAGES = [
    "/specialty/sokei/",
    "/specialty/sokei-eigo/",
    "/specialty/sokei-kokugo/",
    "/specialty/sokei-shoronbun/",
    "/specialty/sokei-sugaku/",
    "/specialty/waseda/",
    "/specialty/keio/",
    "/specialty/waseda-seikei/",
    "/specialty/keio-keizai/",
    "/specialty/waseda-hogaku/",
]
SOKEI_NOTE_START = "<!-- s95:sokei-note:start -->"
SOKEI_NOTE_END = "<!-- s95:sokei-note:end -->"
SOKEI_NOTE_HTML = (
    SOKEI_NOTE_START
    + '<p class="s95-sokei-note">早慶 塾の選び方と費用は'
      '<a href="/online-juku/sokei/">早慶 塾</a>で整理しています。</p>'
    + SOKEI_NOTE_END
)

TODAI_ANCHOR_PAGES = [
    "/specialty/todai/",
    "/specialty/todai-bunkei/",
    "/specialty/todai-bunkei-eigo/",
    "/specialty/todai-eigo/",
    "/specialty/todai-kokugo/",
    "/specialty/todai-sugaku/",
    "/specialty/todai-hogaku/",
    "/specialty/todai-kyoiku/",
    "/specialty/todai-keizai/",
    "/specialty/todai-rigaku/",
]
TODAI_NOTE_START = "<!-- s95:todai-note:start -->"
TODAI_NOTE_END = "<!-- s95:todai-note:end -->"
TODAI_NOTE_HTML = (
    TODAI_NOTE_START
    + '<p class="s95-todai-note">東大受験の塾選びと費用は'
      '<a href="/online-juku/todai/">オンライン塾 東大</a>で整理しています。</p>'
    + TODAI_NOTE_END
)

# ---- FAQ 追加（可視の質問, JSON-LD name, 回答） ----
FAQ_ADD: dict[str, list[tuple[str, str, str]]] = {
    "/online-juku/sokei/": [
        (
            "早慶 塾を選ぶとき、最初に確認することは？",
            "早慶塾を選ぶとき、最初に確認することは？",
            "早慶 塾を選ぶときは、志望学部の配点と方式を最初に確定し、その形式に合わせた演習と答案添削が毎週あるかを確認します。"
            "黒田塾は東大教育学部卒の代表が全回を担当し、早稲田大学・慶應義塾大学の両方に合格実績があります。"
            "料金は月額24,000円（面談のみ）から104,990円（面談＋授業・週3回）までの5プランで、入塾金はありません。",
        ),
    ],
    "/specialty/sokei/": [
        (
            "早慶 塾はどこがいいですか？",
            "早慶 塾はどこがいいですか？",
            "早慶 塾は、早慶専門塾かどうかより、志望学部の配点と方式に合わせて計画と答案添削を組めるかで選びます。"
            "黒田塾は東大教育学部卒の代表が全回を担当し、2027年度の募集要項で学部ごとの配点を確認しながら、週の計画と答案添削を進めます。"
            "45分の無料相談はオンラインで受け付けています。",
        ),
    ],
    "/online-juku/todai/": [
        (
            "オンライン塾 東大を探すとき、何を確認すればいいですか？",
            "オンライン塾東大を探すとき、何を確認すればいいですか？",
            "オンライン塾 東大を探すときは、志望科類の共通テストと二次の配点比率を確認し、記述答案の添削が毎回同じ担当者に返るか、週の計画を一緒に立てられるかを確かめてください。"
            "黒田塾は東大文科二類に入学し教育学部を2026年3月に卒業した黒田清友が全回を担当し、入塾金なしの月額制です（面談のみ24,000円〜面談＋授業・週3回104,990円・税込・月4セット）。",
        ),
    ],
    "/specialty/todai/": [
        (
            "オンライン塾 東大はどこがいいですか？",
            "オンライン塾 東大はどこがいいですか？",
            "オンライン塾 東大は、志望科類の共通テストと二次の配点比率から計画を組め、記述答案の添削を毎回同じ担当者が見るかで選びます。"
            "黒田塾は東京大学文科二類に入学し教育学部を2026年3月に卒業した黒田清友が全回を担当し、45分の無料相談はオンラインで受け付けています。",
        ),
    ],
}

# ---- リード（p.intro の末尾に足す一文） ----
LEAD_ADD: dict[str, str] = {
    "/online-juku/sokei/": "早慶 塾を選ぶときは、志望学部の配点と方式に合わせて計画と答案添削を組めるかを先に確認してください。",
    "/specialty/sokei/": "早慶 塾を選ぶときも、まず志望学部の配点と方式の確認から始めてください。",
    "/online-juku/todai/": "オンライン塾 東大を探すときは、記述答案の添削と週の計画を同じ担当者が見られるかを確認してください。",
    "/specialty/todai/": "オンライン塾 東大を探すときは、共通テストと二次の配点比率から計画を組めるかを確認してください。",
}

# ---- /online-juku/todai/ の比較表 ----
TODAI_CAP_OLD = "<caption>オンライン塾の型と、東大志望での向き不向き</caption>"
TODAI_CAP_NEW = "<caption>オンライン塾 東大の比較表：塾の型と向き不向き</caption>"
TODAI_ROW_ANCHOR = "<tr><td>学習管理・コーチング型</td>"
TODAI_ROW_OLD = "<tr><td>黒田塾（オンライン個別）</td><td>答案を毎回同じ担当者に見てほしい</td><td>月額24,000円〜・入塾金なし・45分の無料相談</td></tr>"
TODAI_ROW_NEW = (
    "<tr><td>東大に特化したオンライン講座</td><td>東大の過去問解説をまとめて聴きたい</td>"
    "<td>併用できます。講座で形式をつかみ、答案の添削と週の計画を黒田塾に寄せる形</td></tr>"
    + TODAI_ROW_OLD
)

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


def faq_visible(raw: str, q: str, a: str) -> str:
    item = (f'<details class="answer-box"><summary>{html.escape(q, quote=False)}</summary>'
            f'<p>{html.escape(a, quote=False)}</p></details>')
    m = re.search(r'<section id="faq">.*?</section>', raw, re.S)
    if not m:
        raise SystemExit("faq section not found")
    seg = m.group(0)
    return raw[:m.start()] + seg[:seg.rfind("</section>")] + item + "</section>" + raw[m.end():]


def faq_jsonld(raw: str, name: str, a: str) -> str:
    def repl(m: re.Match) -> str:
        blk = m.group(2)
        if '"FAQPage"' not in blk:
            return m.group(0)
        d = json.loads(blk)
        nodes = d.get("@graph", [d]) if isinstance(d, dict) else d
        for node in nodes:
            if isinstance(node, dict) and node.get("@type") == "FAQPage":
                names = {it.get("name") for it in node.get("mainEntity", [])}
                if name not in names:
                    node.setdefault("mainEntity", []).append({
                        "@type": "Question",
                        "name": name,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    })
        return m.group(1) + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + m.group(3)

    return LD_RE.sub(repl, raw)


def add_anchor_note(raw: str, start: str, end: str, block: str, after: str | None) -> str:
    if start in raw:
        return raw
    if after and after in raw:
        i = raw.find(after) + len(after)
        return raw[:i] + block + raw[i:]
    m = re.search(r'<p class="intro"[^>]*>.*?</p>', raw, re.S)
    if not m:
        raise SystemExit("intro not found")
    return raw[:m.end()] + block + raw[m.end():]


def add_lead(raw: str, sentence: str) -> str:
    m = re.search(r'<p class="intro"[^>]*>.*?</p>', raw, re.S)
    if not m:
        raise SystemExit("intro not found")
    seg = m.group(0)
    if sentence in seg:
        return raw
    seg2 = seg[:-4] + sentence + "</p>"
    return raw[:m.start()] + seg2 + raw[m.end():]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    todo: list[str] = []
    problems: list[str] = []

    def load(path: str) -> tuple[Path, str]:
        p = PUBLIC / path.strip("/") / "index.html"
        if not p.is_file():
            problems.append(f"{path}: missing")
            return p, ""
        return p, p.read_text(encoding="utf-8")

    # 1) anchor notes
    for path in SOKEI_ANCHOR_PAGES:
        _p, raw = load(path)
        if raw and SOKEI_NOTE_START not in raw:
            todo.append(f"sokei-note:{path}")
    for path in TODAI_ANCHOR_PAGES:
        _p, raw = load(path)
        if raw and TODAI_NOTE_START not in raw:
            todo.append(f"todai-note:{path}")

    # 2) FAQ
    for path, items in FAQ_ADD.items():
        _p, raw = load(path)
        if not raw:
            continue
        for q, _name, _a in items:
            if f"<summary>{html.escape(q, quote=False)}</summary>" not in raw:
                todo.append(f"faq:{path}:{q[:14]}")
        # FAQがJSON-LDに1件以上あること
        for _q, name, _a in items:
            if name not in raw:
                todo.append(f"faq-ld:{path}:{name[:14]}")

    # 3) lead
    for path, sentence in LEAD_ADD.items():
        _p, raw = load(path)
        if raw and sentence not in raw:
            todo.append(f"lead:{path}")

    # 4) table
    _p, traw = load("/online-juku/todai/")
    if traw:
        if TODAI_CAP_OLD in traw:
            todo.append("table:caption")
        elif TODAI_CAP_NEW not in traw:
            problems.append("todai caption: neither old nor new")
        if TODAI_ROW_NEW not in traw:
            todo.append("table:row")
        elif TODAI_ROW_OLD not in traw:
            problems.append("todai row: old row missing")

    if problems:
        print("問題:", problems[:10])
        return 1

    if args.check:
        if todo:
            print(f"s95_push: 未適用 {len(todo)}件 {todo[:12]}")
            return 1
        print("s95_push: PASS")
        return 0

    changed = 0
    # 1) anchor notes
    for path in SOKEI_ANCHOR_PAGES:
        p, raw = load(path)
        if not raw:
            continue
        new = add_anchor_note(raw, SOKEI_NOTE_START, SOKEI_NOTE_END, SOKEI_NOTE_HTML,
                              "<!-- s94:sokei-note:end -->")
        if new != raw:
            p.write_text(bump(new), encoding="utf-8")
            changed += 1
    for path in TODAI_ANCHOR_PAGES:
        p, raw = load(path)
        if not raw:
            continue
        new = add_anchor_note(raw, TODAI_NOTE_START, TODAI_NOTE_END, TODAI_NOTE_HTML, None)
        if new != raw:
            p.write_text(bump(new), encoding="utf-8")
            changed += 1

    # 2) FAQ
    for path, items in FAQ_ADD.items():
        p, raw = load(path)
        if not raw:
            continue
        new = raw
        for q, name, a in items:
            if f"<summary>{html.escape(q, quote=False)}</summary>" not in new:
                new = faq_visible(new, q, a)
            new = faq_jsonld(new, name, a)
        if new != raw:
            p.write_text(bump(new), encoding="utf-8")
            changed += 1

    # 3) lead
    for path, sentence in LEAD_ADD.items():
        p, raw = load(path)
        if not raw:
            continue
        new = add_lead(raw, sentence)
        if new != raw:
            p.write_text(bump(new), encoding="utf-8")
            changed += 1

    # 4) table
    p, raw = load("/online-juku/todai/")
    if raw:
        new = raw.replace(TODAI_CAP_OLD, TODAI_CAP_NEW)
        if TODAI_ROW_NEW not in new:
            new = new.replace(TODAI_ROW_OLD, TODAI_ROW_NEW)
        if new != raw:
            p.write_text(bump(new), encoding="utf-8")
            changed += 1

    print(f"s95_push: {changed}ページ更新（アンカー{len(SOKEI_ANCHOR_PAGES) + len(TODAI_ANCHOR_PAGES)}・"
          f"FAQ{sum(len(v) for v in FAQ_ADD.values())}・リード{len(LEAD_ADD)}・比較表1）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
