#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第100弾: 第99弾（ローカル 590a0bb7）で作った保護者向け新規3ページの移植と相互リンク。

対象（public/specialty/）:
    waseda-hiyou         早稲田大学 受験 費用｜親が確認する総額と内訳
    keio-oya-dekirukoto  慶應義塾大学 受験で親ができること｜学年別の関わり方
    todai-oya-hantai     東京大学が第一志望｜親が反対したときの整理

やること（すべて冪等）:
  1. origin/main（d126 時点）の現行テンプレートに合わせる
     - head: growth-r20 CSS の読み込みを追加（current テンプレの並び）
     - og:image / twitter:image を /og/university-exam.png に統一（/specialty/ の既定）
     - header の data-line-cta と mobile-menu の topic を specialty-<slug> に統一
     - footer の「早慶対策の塾」→「早慶 塾」、公開版 2026-11-29 へ
     - sticky バーの data-* を sticky-specialty-<slug> に統一
     - mid CTA の data-line-cta を mid-specialty-<slug> に
  2. /for-parents/ に「大学別の保護者向けガイド（早稲田・慶應・東大）」節（3ページへのリンク）
  3. 大学ハブ（/specialty/waseda/・keio/・todai/）の d126:parents 節に固有ガイドへのリンク
  4. 早稲田・慶應・東大の学部・科目ページ（waseda-* / keio-* / todai-*）に
     保護者向けの関連リンク（/for-parents/ ＋ 固有ガイド）を追加
  5. 変更したページの更新日を 2026-12-23 に揃える（last-modified / dateModified /
     article:modified_time / 画面の更新日 / .md の updated）

    python3 tools/s100_port_parent_pages.py           # 適用
    python3 tools/s100_port_parent_pages.py --check   # 未適用があれば 1（書き込みなし）
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
SPEC = PUBLIC / "specialty"

TODAY = "2026-12-23"
TODAY_JA = "2026年12月23日"
PREV = "2026-12-22"

PAGES = {
    "waseda-hiyou": {
        "hub": "waseda",
        "label": "早稲田大学 受験 費用（総額と内訳）",
    },
    "keio-oya-dekirukoto": {
        "hub": "keio",
        "label": "慶應義塾大学 受験で親ができること（学年別）",
    },
    "todai-oya-hantai": {
        "hub": "todai",
        "label": "東京大学が第一志望｜親が反対したときの整理",
    },
}

# 大学別「対策」ページ群（早慶・MARCH・関関同立・旧帝・一橋・東京科学・国公立医学部）の
# 学部・科目ページに「保護者向け」の関連リンクを足す。値は固有ガイド（あれば）。
FACULTY_PREFIXES = {
    "waseda-": "waseda-hiyou",
    "keio-": "keio-oya-dekirukoto",
    "todai-": "todai-oya-hantai",
    "meiji-": None, "aoyama-gakuin-": None, "rikkyo-": None, "chuo-": None, "hosei-": None,
    "kansai-": None, "kwansei-gakuin-": None, "doshisha-": None, "ritsumeikan-": None,
    "kyodai-": None, "osaka-": None, "nagoya-": None, "kyushu-": None,
    "tohoku-": None, "hokudai-": None,
    "hitotsubashi-": None, "tokyo-kagaku-": None,
}


def is_target_faculty(slug: str) -> bool:
    if slug.endswith("-igaku") or slug.startswith("igakubu"):
        return True
    return any(slug.startswith(p) for p in FACULTY_PREFIXES)

FOR_PARENTS_MARK = '<section id="oya-university-guides">'
FOR_PARENTS_HTML = (
    '<section id="oya-university-guides"><h2>大学別の保護者向けガイド（早稲田・慶應・東大）</h2>'
    "<p>志望大学が決まっているご家庭向けに、受験費用と親の関わり方を大学別にまとめています。"
    '<a href="/specialty/waseda-hiyou/">早稲田大学 受験の費用（総額と内訳）</a>・'
    '<a href="/specialty/keio-oya-dekirukoto/">慶應義塾大学 受験で親ができること（学年別）</a>・'
    '<a href="/specialty/todai-oya-hantai/">東京大学が第一志望｜親が反対したときの整理</a>'
    "をご覧ください。</p></section>"
)
FOR_PARENTS_MD = (
    "## 大学別の保護者向けガイド（早稲田・慶應・東大）\n\n"
    "志望大学が決まっているご家庭向けに、受験費用と親の関わり方を大学別にまとめています。 "
    "[早稲田大学 受験の費用（総額と内訳）](https://kurodaschool.jp/specialty/waseda-hiyou/)・ "
    "[慶應義塾大学 受験で親ができること（学年別）](https://kurodaschool.jp/specialty/keio-oya-dekirukoto/)・ "
    "[東京大学が第一志望｜親が反対したときの整理](https://kurodaschool.jp/specialty/todai-oya-hantai/)"
    "をご覧ください。"
)

HUB_LINK = {
    "waseda": "早稲田大学 受験の費用（保護者向け）",
    "keio": "慶應義塾大学 受験で親ができること（保護者向け）",
    "todai": "東京大学が第一志望｜親が反対したときの整理（保護者向け）",
}
HUB_SLUG = {"waseda": "waseda-hiyou",
            "keio": "keio-oya-dekirukoto",
            "todai": "todai-oya-hantai"}


def bump_date(raw: str) -> str:
    """更新日を TODAY に揃える（公開日 datePublished は触らない）。"""
    raw = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                 rf"\g<1>{TODAY}\g<2>", raw)
    raw = re.sub(r'(<meta name="last-modified" content=")\d{4}-\d{2}-\d{2}(">)',
                 rf"\g<1>{TODAY}\g<2>", raw)
    raw = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")', rf"\g<1>{TODAY}\g<2>", raw)
    raw = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" property="article:modified_time"/>)',
                 rf"\g<1>{TODAY}\g<2>", raw)
    raw = re.sub(r'(<meta property="article:modified_time" content=")\d{4}-\d{2}-\d{2}(")',
                 rf"\g<1>{TODAY}\g<2>", raw)
    raw = re.sub(r'(更新日：\s*)<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JA}</time>', raw)
    return raw


def bump_md(md: str) -> str:
    md = re.sub(r'^updated: "\d{4}-\d{2}-\d{2}"', f'updated: "{TODAY}"', md, count=1, flags=re.M)
    md = md.replace("更新日：2026年12月22日", f"更新日：{TODAY_JA}")
    return md


def align_page(slug: str, raw: str) -> str:
    """3ページを現行テンプレートへ揃える。

    ※ growth-r20 CSS は追加しない。この3ページは r20 のクラス（r20-help 等）を使わないため、
    読み込むと deep audit #1051（未使用スタイルシート）に引っかかる。
    """
    # 1) og:image を /specialty/ 既定へ
    raw = raw.replace("/og/study-guides.png", "/og/university-exam.png")
    # 3) header CTA id・topic
    raw = raw.replace('data-line-cta="study-guides/kyotsu-6weeks-student-line-1"',
                      f'data-line-cta="specialty-{slug}-line-1"')
    raw = raw.replace("topic=study-guides-kyotsu-6weeks-student&amp;",
                      f"topic=specialty-{slug}&amp;")
    raw = raw.replace(f"topic=study-guides-{slug}&amp;", f"topic=specialty-{slug}&amp;")
    raw = raw.replace(f"topic={slug}&amp;", f"topic=specialty-{slug}&amp;")
    # 4) footer の現行文言
    raw = raw.replace(">早慶対策の塾</a>", ">早慶 塾</a>")
    raw = raw.replace("公開版 2026-11-24", "公開版 2026-11-29")
    # 5) sticky・mid の data id
    raw = raw.replace(f"sticky-study-guides-{slug}", f"sticky-specialty-{slug}")
    raw = raw.replace(f'data-line-cta="mid-{slug}"', f'data-line-cta="mid-specialty-{slug}"')
    return raw


def add_hub_link(hub: str, raw: str) -> str:
    """大学ハブの d126:parents 節に固有ガイドへのリンクを足す。"""
    slug = HUB_SLUG[hub]
    label = HUB_LINK[hub]
    href = f'/specialty/{slug}/'
    if f'href="{href}"' in raw:
        return raw
    old = ('<a href="/for-parents/">保護者の方への案内を読む</a></p></section><!-- /d126:parents -->')
    new = (f'<a href="/for-parents/">保護者の方への案内を読む</a> ／ '
           f'<a href="{href}">{label}</a></p></section><!-- /d126:parents -->')
    if old in raw:
        raw = raw.replace(old, new, 1)
    return raw


def add_hub_link_md(hub: str, md: str) -> str:
    slug = HUB_SLUG[hub]
    label = HUB_LINK[hub]
    url = f"https://kurodaschool.jp/specialty/{slug}/"
    if f"({url})" in md:
        return md
    old = "[保護者の方への案内を読む](https://kurodaschool.jp/for-parents/)"
    new = old + f" ／ [{label}]({url})"
    if old in md:
        md = md.replace(old, new, 1)
    return md


def add_for_parents(raw: str) -> str:
    if FOR_PARENTS_MARK in raw:
        return raw
    anchor = '<section id="seasonal-links-27">'
    if anchor in raw:
        raw = raw.replace(anchor, FOR_PARENTS_HTML + anchor, 1)
    return raw


def add_for_parents_md(md: str) -> str:
    if "## 大学別の保護者向けガイド" in md:
        return md
    anchor = "## 時期に合わせた塾選びで保護者の方が確認したいこと"
    if anchor in md:
        md = md.replace(anchor, FOR_PARENTS_MD + "\n\n" + anchor, 1)
    return md


def faculty_link(slug: str) -> tuple[str, str]:
    """学部・科目ページに足す保護者向けリンク（html, md）。"""
    if not is_target_faculty(slug):
        return "", ""
    guide = None
    for pref, g in FACULTY_PREFIXES.items():
        if slug.startswith(pref):
            guide = g
            break
    head_html = ('<p class="related-guides">保護者の方へ：'
                 '<a href="/for-parents/">保護者の方へ（確認チェックリスト）</a>')
    head_md = "保護者の方へ： [保護者の方へ（確認チェックリスト）](https://kurodaschool.jp/for-parents/)"
    if guide:
        label = PAGES[guide]["label"]
        href = f"/specialty/{guide}/"
        url = f"https://kurodaschool.jp/specialty/{guide}/"
        head_html += f'・<a href="{href}">{label}</a>'
        head_md += f"・ [{label}]({url})"
    return head_html + "</p>", head_md


def apply_faculty(slug: str, raw: str) -> str:
    html, _ = faculty_link(slug)
    if not html or "/for-parents/" in raw:
        return raw
    idx = raw.rfind("</main>")
    if idx < 0:
        return raw
    return raw[:idx] + html + raw[idx:]


def apply_faculty_md(slug: str, md: str) -> str:
    _, line = faculty_link(slug)
    if not line or "https://kurodaschool.jp/for-parents/" in md:
        return md
    md = md.rstrip("\n") + "\n\n" + line + "\n"
    return md


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changes: list[str] = []

    def push(path: Path, new: str):
        old = path.read_text(encoding="utf-8")
        if old == new:
            return
        changes.append(str(path.relative_to(ROOT)))
        if not args.check:
            path.write_text(new, encoding="utf-8")

    # 1) 3ページのテンプレート整合
    for slug in PAGES:
        hp = SPEC / slug / "index.html"
        mp = SPEC / slug / "index.md"
        if not hp.exists():
            print(f"missing: {hp}")
            return 2
        raw = hp.read_text(encoding="utf-8")
        raw2 = bump_date(align_page(slug, raw))
        push(hp, raw2)
        md = mp.read_text(encoding="utf-8")
        push(mp, bump_md(md))

    # 2) /for-parents/
    fp = PUBLIC / "for-parents" / "index.html"
    fpm = PUBLIC / "for-parents" / "index.md"
    raw = fp.read_text(encoding="utf-8")
    push(fp, bump_date(add_for_parents(raw)))
    md = fpm.read_text(encoding="utf-8")
    push(fpm, bump_md(add_for_parents_md(md)))

    # 3) 大学ハブ 3本
    for hub in ("waseda", "keio", "todai"):
        hp = SPEC / hub / "index.html"
        mp = SPEC / hub / "index.md"
        raw = hp.read_text(encoding="utf-8")
        push(hp, bump_date(add_hub_link(hub, raw)))
        md = mp.read_text(encoding="utf-8")
        push(mp, bump_md(add_hub_link_md(hub, md)))

    # 4) 対象大学群の学部・科目ページ
    for d in sorted(SPEC.iterdir()):
        if not d.is_dir():
            continue
        name = d.name
        if name in PAGES:
            continue
        if not is_target_faculty(name):
            continue
        hp = d / "index.html"
        mp = d / "index.md"
        if not hp.exists():
            continue
        raw = hp.read_text(encoding="utf-8")
        new = bump_date(apply_faculty(name, raw))
        if new != raw:
            push(hp, new)
            if mp.exists():
                push(mp, bump_md(apply_faculty_md(name, mp.read_text(encoding="utf-8"))))

    print(f"changes: {len(changes)}")
    for c in changes[:40]:
        print("  ", c)
    if args.check and changes:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
