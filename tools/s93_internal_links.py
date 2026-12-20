#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第93弾: 内部リンクのルール統一（関連ページ nav を 6〜10本・4分類へ）。

    python3 tools/s93_internal_links.py            # 適用（冪等）
    python3 tools/s93_internal_links.py --check    # 未適用なら exit 1

対象は第93弾で題名を直した主要44ページのうち、`nav.jump-links` が4本しかなく
4分類（①同大学の他科目 ②同科目の他大学 ③同方式 ④親ハブ）に届いていない23ページ。
- 日東駒専・大東亜帝国・成成明学獨國武の科目別ページ19本: 同グループ他科目1本＋
  他グループ同科目1本を足して 6本にし、アンカーテキストをクエリ寄りに変える。
- 早稲田 国際教養・文化構想・社会科学部、慶應 小論文の4本: 同学部・同科目の
  対策ページを2本足して 6本にする。
- 既存のリンク先はすべて実在ページ。リンクを足すだけで、被リンク0/1/2=0 は維持される。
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

GROUP_LABEL = {"nitto-komasen": "日東駒専", "daitoa-teikoku": "大東亜帝国", "seisei-meigaku": "成成明学獨國武"}
SUBJ_LABEL = {"eigo": "英語", "kokugo": "国語", "nihonshi": "日本史", "seikei": "政治経済",
              "sekaishi": "世界史", "shoronbun": "小論文", "sugaku": "数学"}
SUBJECTS = ["eigo", "kokugo", "nihonshi", "seikei", "sekaishi", "shoronbun", "sugaku"]
GROUPS = ["nitto-komasen", "daitoa-teikoku", "seisei-meigaku"]

PLAN: dict[str, list[tuple[str, str]]] = {}

for gi, g in enumerate(GROUPS):
    for si, s in enumerate(SUBJECTS):
        path = f"/specialty/{g}-{s}/"
        other_s = SUBJECTS[(si + 1) % len(SUBJECTS)]
        other_g = GROUPS[(gi + 1) % len(GROUPS)]
        PLAN[path] = [
            (f"/specialty/{g}-{other_s}/", f"{GROUP_LABEL[g]} {SUBJ_LABEL[other_s]} 対策"),
            (f"/specialty/{other_g}-{s}/", f"{GROUP_LABEL[other_g]} {SUBJ_LABEL[s]}の塾"),
        ]

PLAN.update({
    "/specialty/waseda-kokusai-kyoyo/": [
        ("/specialty/waseda-bunka-koso/", "早稲田 文化構想学部 対策"),
        ("/specialty/waseda-kyoiku/", "早稲田 教育学部 対策"),
    ],
    "/specialty/waseda-bunka-koso/": [
        ("/specialty/waseda-kokusai-kyoyo/", "早稲田 国際教養学部 対策"),
        ("/specialty/waseda-shakai-kagaku/", "早稲田 社会科学部 対策"),
    ],
    "/specialty/waseda-shakai-kagaku/": [
        ("/specialty/waseda-bunka-koso/", "早稲田 文化構想学部 対策"),
        ("/specialty/waseda-kokusai-kyoyo/", "早稲田 国際教養学部 対策"),
    ],
    "/specialty/keio-shoronbun/": [
        ("/specialty/keio-hogaku-shoronbun/", "慶應法学部 小論文 配点"),
        ("/specialty/keio-bungaku-shoronbun/", "慶應文学部 小論文 配点"),
    ],
})

NAV_RE = re.compile(r'(<nav[^>]*class="jump-links"[^>]*>)(.*?)(</nav>)', re.S)


def bump(raw: str) -> str:
    m = re.search(r'<meta[^>]*content="(\d{4}-\d{2}-\d{2})"[^>]*name="last-modified"[^>]*>', raw)
    if not m:
        return raw
    old = m.group(1)
    if old == TODAY:
        return raw
    raw = raw.replace(f'content="{old}" name="last-modified"', f'content="{TODAY}" name="last-modified"')
    raw = raw.replace(f'"dateModified":"{old}"', f'"dateModified":"{TODAY}"')
    raw = raw.replace(f'"dateModified": "{old}"', f'"dateModified": "{TODAY}"')
    raw = re.sub(rf'(更新日：\s*<time datetime="){old}(">)', rf'\g<1>{TODAY}\g<2>', raw)
    raw = raw.replace(f'<time datetime="{TODAY}">2026年12月20日</time>', f'<time datetime="{TODAY}">{TODAY_JP}</time>')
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
        raw = p.read_text(encoding="utf-8")
        cur = jump_links(raw)
        hrefs = {h for h, _ in cur}
        missing = [(h, a) for h, a in adds if h not in hrefs]
        if len(cur) + len(missing) > 10:
            problems.append(f"{path}: jump-links {len(cur)}+{len(missing)} > 10")
        for h, _a in missing:
            if not (PUBLIC / h.strip("/") / "index.html").is_file():
                problems.append(f"{path}: リンク先なし {h}")
        if missing:
            todo.append((path, missing))
        if len(cur) + len(missing) < 6:
            problems.append(f"{path}: jump-links {len(cur) + len(missing)} < 6")

    if args.check:
        if todo or problems:
            print(f"s93_internal_links: 未適用 {len(todo)} / 問題 {len(problems)}")
            for x in problems[:10]:
                print("  ", x)
            return 1
        # 44ページ全体の点検: 関連リンク6〜10本・本文内リンク2本以上
        sys.path.insert(0, str(ROOT / "tools"))
        import s93_title_types as t93  # noqa: E402
        bad = []
        for path in t93.PLAN:
            raw = (PUBLIC / path.strip("/") / "index.html").read_text(encoding="utf-8")
            n = len(jump_links(raw))
            if not 6 <= n <= 10:
                bad.append(f"{path}: jump-links {n}")
            main_html = raw.split("<main", 1)[1].split("</main>")[0]
            body = re.sub(r'<nav[^>]*aria-label="パンくずリスト".*?</nav>', "", main_html, flags=re.S)
            body = re.sub(r'<(?:section|nav)[^>]*class="[^"]*(?:cluster|jump-links|related|same-level-links|deep-links|xlink|-rel|hub-guides|hub-links|toc)[^"]*"[^>]*>.*?</(?:section|nav)>', "", body, flags=re.S)
            inbound = {h.split("#")[0].split("?")[0] for h in re.findall(r'<a[^>]*href="(/[^"]+)"', body)}
            if len(inbound) < 2:
                bad.append(f"{path}: 本文内リンク {len(inbound)} < 2")
        if bad:
            print(f"s93_internal_links: 点検NG {len(bad)}")
            for x in bad[:10]:
                print("  ", x)
            return 1
        print("s93_internal_links: PASS")
        return 0

    if problems:
        print("問題:", problems[:10])
        return 1
    changed = 0
    for path, missing in todo:
        p = PUBLIC / path.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        m = NAV_RE.search(raw)
        ins = "".join(f'<a href="{h}">{a}</a>' for h, a in missing)
        raw = raw[:m.end(2)] + ins + raw[m.end(2):]
        raw = bump(raw)
        p.write_text(raw, encoding="utf-8")
        changed += 1
    print(f"s93_internal_links: {changed}ページの jump-links を6本へ補強")
    return 0


if __name__ == "__main__":
    sys.exit(main())
