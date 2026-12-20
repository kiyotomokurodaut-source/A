#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第95弾: jump-links が6本未満のページを4分類6本へ補強する。

    python3 tools/s95_links.py            # 適用（冪等）
    python3 tools/s95_links.py --check    # 未適用なら exit 1

対象:
  A. 第95弾で題名を4型にした11ページ（jump-links 4本 → 6本）
     … ①大学全体の対策ページ ②同区分・同方式のハブ を2本ずつ追加。
  B. /specialty/ochanomizu-eigo/（jump-links なし → 6本）
     … 親ハブ／同大学の他学部・推薦／同科目（女子大英語・英語）で6本。
  C. 早慶・東大クラスタで jump-links が4〜5本の19ページ（→ 6本）
     … 同学部・同科目の対策＋同方式のオンライン塾ハブ（「早慶 塾」「オンライン塾 東大」）を追加。
- リンク先はすべて実在ページ。既存のリンク先と重ならないものだけを足す。
- 変更したページの更新日を3点そろえて TODAY にする。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-12-21"
TODAY_JP = "2026年12月21日"

# A. 11 title-type pages: path -> [(href, anchor), ...]
PLAN: dict[str, list[tuple[str, str]]] = {
    "/specialty/fukuoka-joshi-daigaku-kokusai-bunri/": [
        ("/specialty/fukuoka-joshi-daigaku/", "福岡女子大学 対策"),
        ("/specialty/chihou-kokkouritsu-juku/", "地方国公立の塾"),
    ],
    "/specialty/joshi-eiyo-daigaku-eiyo/": [
        ("/specialty/joshi-eiyo-daigaku/", "女子栄養大学 対策"),
        ("/specialty/joshi/", "女子大 塾"),
    ],
    "/specialty/kanto-gakuin-daigaku-hogaku/": [
        ("/specialty/kanto-gakuin-daigaku/", "関東学院大学 対策"),
        ("/specialty/nitto-komasen/", "日東駒専の塾"),
    ],
    "/specialty/kenritsu-hiroshima-daigaku-chiiki-sosei/": [
        ("/specialty/kenritsu-hiroshima-daigaku/", "県立広島大学 対策"),
        ("/specialty/chugoku-chiho/", "中国地方の大学受験対策"),
    ],
    "/specialty/kobe-shi-gaikokugo-daigaku-gaikokugo/": [
        ("/specialty/kobe-shi-gaikokugo-daigaku/", "神戸市外国語大学 対策"),
        ("/specialty/kinki-kokkouritsu-juku/", "近畿国公立の塾"),
    ],
    "/specialty/kokusai-kyoyo-daigaku-kokusai-kyoyo/": [
        ("/specialty/kokusai-kyoyo-daigaku/", "国際教養大学 対策"),
        ("/specialty/tohoku-chiho/", "東北地方の大学受験対策"),
    ],
    "/specialty/nagasaki-kenritsu-daigaku-keiei/": [
        ("/specialty/nagasaki-kenritsu-daigaku/", "長崎県立大学 対策"),
        ("/specialty/kyushu-okinawa-kokkouritsu-juku/", "九州・沖縄の国公立の塾"),
    ],
    "/specialty/niigata-kenritsu-daigaku-kokusai-chiiki/": [
        ("/specialty/niigata-kenritsu-daigaku/", "新潟県立大学 対策"),
        ("/specialty/kanto-koshinetsu-kokkouritsu-juku/", "関東甲信越の国公立の塾"),
    ],
    "/specialty/sapporo-shiritsu-daigaku-kango/": [
        ("/specialty/sapporo-shiritsu-daigaku/", "札幌市立大学 対策"),
        ("/specialty/hokkaido-tohoku-kokkouritsu-juku/", "北海道・東北の国公立の塾"),
    ],
    "/specialty/tokyo-kasei-daigaku-eiyo/": [
        ("/specialty/tokyo-kasei-daigaku/", "東京家政大学 対策"),
        ("/specialty/joshi/", "女子大 塾"),
    ],
    "/specialty/toyo-eigo/": [
        ("/specialty/toyo/", "東洋大学 対策"),
        ("/online-juku/nittokomasen/", "オンライン塾 日東駒専"),
    ],
    # C. 早慶・東大クラスタ（jump-links 4〜5本 → 6本）
    "/specialty/todai-kokugo/": [
        ("/specialty/todai/", "東京大学 対策"),
        ("/online-juku/todai/", "オンライン塾 東大"),
    ],
    "/specialty/waseda-bungaku/": [
        ("/specialty/waseda-kokugo/", "早稲田 国語の対策"),
        ("/online-juku/sokei/", "早慶 塾"),
    ],
    "/specialty/waseda-eigo/": [
        ("/specialty/waseda-seikei-eigo/", "早稲田 政経 英語"),
        ("/online-juku/sokei/", "早慶 塾"),
    ],
    "/specialty/waseda-hogaku/": [
        ("/specialty/waseda-hogaku-kokugo/", "早稲田 法学部 国語"),
        ("/online-juku/sokei/", "早慶 塾"),
    ],
    "/specialty/waseda-kyoiku/": [
        ("/specialty/waseda-kyoiku-eigo/", "早稲田 教育学部 英語"),
        ("/online-juku/sokei/", "早慶 塾"),
    ],
    "/specialty/waseda-seikei/": [
        ("/specialty/waseda-seikei-eigo/", "早稲田 政経 英語"),
        ("/online-juku/sokei/", "早慶 塾"),
    ],
    "/specialty/waseda-shogaku/": [
        ("/specialty/waseda-shogaku-eigo/", "早稲田 商学部 英語"),
        ("/online-juku/sokei/", "早慶 塾"),
    ],
    "/specialty/keio-bungaku/": [
        ("/specialty/keio-bungaku-shoronbun/", "慶應文学部 小論文"),
        ("/online-juku/sokei/", "早慶 塾"),
    ],
    "/specialty/keio-hogaku/": [
        ("/specialty/keio-hogaku-eigo/", "慶應法学部 英語"),
        ("/online-juku/sokei/", "早慶 塾"),
    ],
    "/specialty/keio-igaku/": [
        ("/specialty/keio-shoronbun/", "慶應 小論文"),
        ("/online-juku/sokei/", "早慶 塾"),
    ],
    "/specialty/keio-keizai/": [
        ("/specialty/keio-keizai-eigo/", "慶應経済 英語"),
        ("/online-juku/sokei/", "早慶 塾"),
    ],
    "/specialty/keio-sfc/": [
        ("/specialty/keio-sfc-eigo/", "慶應SFC 英語"),
        ("/online-juku/sokei/", "早慶 塾"),
    ],
    "/specialty/keio-shogaku/": [
        ("/specialty/keio-shogaku-sugaku/", "慶應商学部 数学"),
        ("/online-juku/sokei/", "早慶 塾"),
    ],
    "/specialty/keio-yakugaku/": [
        ("/specialty/keio-igaku/", "慶應医学部の専門対策"),
        ("/online-juku/sokei/", "早慶 塾"),
    ],
    "/specialty/todai-bunkei/": [
        ("/specialty/todai-bunkei-eigo/", "東大文系 英語"),
        ("/specialty/todai-kokugo/", "東大国語の対策"),
    ],
    "/specialty/todai-bunkei-eigo/": [
        ("/specialty/todai-bunkei/", "東大文系の対策"),
        ("/online-juku/todai/", "オンライン塾 東大"),
    ],
    "/specialty/todai-eigo/": [
        ("/specialty/todai/", "東京大学 対策"),
        ("/online-juku/todai/", "オンライン塾 東大"),
    ],
    "/specialty/todai-sugaku/": [
        ("/specialty/todai/", "東京大学 対策"),
        ("/online-juku/todai/", "オンライン塾 東大"),
    ],
}

# B. ochanomizu-eigo: 新規の nav.jump-links を作る（6本）
OCHA_PATH = "/specialty/ochanomizu-eigo/"
OCHA_LINKS: list[tuple[str, str]] = [
    ("/specialty/ochanomizu/", "お茶の水女子大学 対策"),
    ("/specialty/ochanomizu-bunkyoiku/", "お茶の水女子大学 文教育学部"),
    ("/specialty/ochanomizu-rigaku/", "お茶の水女子大学 理学部"),
    ("/specialty/ochanomizu-suisen/", "お茶の水女子大学 推薦・総合型"),
    ("/specialty/joshi-eigo/", "女子大 英語の塾"),
    ("/specialty/eigo/", "英語 塾"),
]
OCHA_NAV = ('<nav aria-label="関連ページ" class="jump-links">'
            + "".join(f'<a href="{h}">{a}</a>' for h, a in OCHA_LINKS)
            + "</nav>")

NAV_RE = re.compile(r'(<nav[^>]*class="jump-links"[^>]*>)(.*?)(</nav>)', re.S)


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


def jump_links(raw: str) -> list[tuple[str, str]]:
    m = NAV_RE.search(raw)
    if not m:
        return []
    return re.findall(r'<a href="([^"]+)">([^<]+)</a>', m.group(2))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    todo = []
    problems = []

    for path, adds in PLAN.items():
        p = PUBLIC / path.strip("/") / "index.html"
        if not p.is_file():
            problems.append(f"{path}: missing")
            continue
        raw = p.read_text(encoding="utf-8")
        cur = jump_links(raw)
        if not cur:
            problems.append(f"{path}: jump-links なし")
            continue
        hrefs = {h for h, _ in cur}
        missing = [(h, a) for h, a in adds if h not in hrefs]
        for h, _a in missing:
            if not (PUBLIC / h.strip("/") / "index.html").is_file():
                problems.append(f"{path}: リンク先なし {h}")
        total = len(cur) + len(missing)
        if not 6 <= total <= 10:
            problems.append(f"{path}: jump-links {len(cur)}+{len(missing)}={total}")
        if missing:
            todo.append(path)

    # B. ochanomizu-eigo
    op = PUBLIC / OCHA_PATH.strip("/") / "index.html"
    oraw = op.read_text(encoding="utf-8") if op.is_file() else ""
    for h, _a in OCHA_LINKS:
        if not (PUBLIC / h.strip("/") / "index.html").is_file():
            problems.append(f"{OCHA_PATH}: リンク先なし {h}")
    if NAV_RE.search(oraw):
        cur = {h for h, _a in jump_links(oraw)}
        want = {h for h, _a in OCHA_LINKS}
        if cur != want:
            problems.append(f"{OCHA_PATH}: jump-links が既にある")
    elif 'class="jump-links"' not in oraw:
        todo.append(OCHA_PATH)

    if problems:
        print("問題:", problems[:12])
        return 1

    if args.check:
        if todo:
            print(f"s95_links: 未適用 {len(todo)}ページ {todo[:8]}")
            return 1
        print("s95_links: PASS")
        return 0

    changed = 0
    for path in todo:
        if path == OCHA_PATH:
            i = oraw.find('<p class="editor-note">')
            if i < 0:
                print("ochanomizu-eigo: editor-note not found")
                return 1
            new = oraw[:i] + OCHA_NAV + oraw[i:]
            op.write_text(bump(new), encoding="utf-8")
            changed += 1
            continue
        p = PUBLIC / path.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        m = NAV_RE.search(raw)
        cur_hrefs = {h for h, _ in jump_links(raw)}
        ins = "".join(f'<a href="{h}">{a}</a>' for h, a in PLAN[path] if h not in cur_hrefs)
        new = raw[:m.end(2)] + ins + raw[m.end(2):]
        p.write_text(bump(new), encoding="utf-8")
        changed += 1

    print(f"s95_links: {changed}ページの jump-links を6本へ補強")
    return 0


if __name__ == "__main__":
    sys.exit(main())
