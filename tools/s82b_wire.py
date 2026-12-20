#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第82弾: 大学×学部ページの内部リンク配線と、既存ページの軽微な補強。

    python3 tools/s82b_wire.py            # 適用（冪等）
    python3 tools/s82b_wire.py --check    # 未適用の確認のみ

やること:
  1. /specialty/ ハブ: 全国大学×学部の一覧ハブ（/specialty/zenkoku-gakubu/）への導線を追加。
     あわせて重くなった /specialty/（deep #110: 220KB超）を軽くするため、
     ItemList の position を外して容量を削減する。
  2. 大学別ページ: その大学の学部別ページ一覧（生成分 + 既存の学部ページ）を追加。
  3. 都道府県ページ: その県の大学×学部ページ一覧を追加（ハブへの導線つき）。
  4. 学習ガイド8本の被リンク補強（#75 / deep #120）: 関連ハブから文脈リンクを追加。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from s81_common import PUBLIC, TODAY, esc  # noqa: E402
from s81_uni_data import PREF, UNIS  # noqa: E402
from s82b_uni import FAC_MAP, build_plan  # noqa: E402

HUB_SLUG = "zenkoku-gakubu"


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def touch_dates(raw: str) -> str:
    raw = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                 lambda m: m.group(1) + TODAY + m.group(2), raw)
    raw = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")',
                 lambda m: m.group(1) + TODAY + m.group(2), raw)
    return raw


def insert_before_faq(raw: str, block: str, start_marker: str, end_marker: str) -> str:
    if start_marker in raw:
        return re.sub(re.escape(start_marker) + r".*?" + re.escape(end_marker),
                      lambda _m: block, raw, flags=re.S)
    for anchor in ('<section id="faq"', '<section id="sources"', '<section id="author-profile"',
                   '<nav aria-label="関連ページ"', "</main>"):
        pos = raw.find(anchor)
        if pos != -1:
            return raw[:pos] + block + "\n" + raw[pos:]
    return raw


# --------------------------------------------------------------------------- #
# 対象ページの割り出し
# --------------------------------------------------------------------------- #
def new_faculty_pages() -> dict[str, list[tuple[str, str]]]:
    """{uni_slug: [(full_label, slug_path_dir), ...]}（第82弾で生成したページ）"""
    plan = build_plan()
    existing = {d.name for d in (PUBLIC / "specialty").iterdir() if d.is_dir()}
    out: dict[str, list[tuple[str, str]]] = {}
    for uslug, u in plan.items():
        facs = u.get("picked", u["faculties"])
        rows = []
        for fac in facs:
            if fac not in FAC_MAP:
                continue
            fs, fk = FAC_MAP[fac]
            if uslug == "aoyama-gakuin" and fac in ("経済学部", "国際政治経済学部"):
                continue
            d = f"{uslug}-{fs}"
            if d in existing and not (PUBLIC / "specialty" / d / "index.html").is_file():
                continue
            if d not in existing:
                continue
            rows.append((f"{u['name']}{fac}", d))
        if rows:
            out[uslug] = rows
    return out


def legacy_faculty_aliases() -> dict[str, list[tuple[str, str]]]:
    """Muse 先行公開など、別slugの既存学部ページ（大学別ページからリンクする）。"""
    return {
        "meiji": [("明治大学法学部", "meiji-hogaku"), ("明治大学経営学部", "meiji-keiei"),
                  ("明治大学政治経済学部", "meiji-seikei")],
        "chuo": [("中央大学法学部", "chuo-hogaku"), ("中央大学経済学部", "chuo-keizai")],
        "hosei": [("法政大学法学部", "hosei-hogaku"), ("法政大学経済学部", "hosei-keizai")],
        "doshisha": [("同志社大学経済学部", "doshisha-keizai"), ("同志社大学商学部", "doshisha-shogaku")],
        "rikkyo": [("立教大学文学部", "rikkyo-bungaku"), ("立教大学経営学部", "rikkyo-keiei")],
        "ritsumeikan": [("立命館大学経営学部", "ritsumeikan-keiei")],
        "aoyama-gakuin": [("青山学院大学経済学部", "aoyama-keizai"),
                          ("青山学院大学国際政治経済学部", "aoyama-kokusai-seikei")],
        "sophia": [("上智大学外国語学部", "sophia-gaikokugo"),
                   ("上智大学総合人間科学部", "sophia-sogo-ningen")],
    }


# --------------------------------------------------------------------------- #
# 1. /specialty/ ハブ
# --------------------------------------------------------------------------- #
def apply_specialty_hub(check: bool) -> int:
    p = PUBLIC / "specialty" / "index.html"
    raw = read(p)
    changed = 0
    # 1a. ItemList の position を外して軽量化（deep #110）
    if '"@type":"ItemList"' in raw or '"@type": "ItemList"' in raw:
        # JSON-LD ブロックを取り出して処理
        def slim(m):
            nonlocal changed
            try:
                d = json.loads(m.group(2))
            except Exception:
                return m.group(0)
            did = False
            for n in d.get("@graph", []):
                if n.get("@type") == "ItemList":
                    for e in n.get("itemListElement", []):
                        if "position" in e or "name" in e:
                            e.pop("position", None)
                            e.pop("name", None)
                            did = True
            if not did:
                return m.group(0)
            changed += 1
            body = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
            return m.group(1) + body + m.group(3)

        if not check:
            raw = re.sub(r'(<script type="application/ld\+json"[^>]*>)(.*?)(</script>)',
                         slim, raw, count=1, flags=re.S)
        else:
            if '"position":' in raw:
                changed += 1
    # 1b. ハブへの導線
    block = (
        '<!-- s82b:hub-link:start --><section id="s82b-zenkoku-gakubu">'
        "<h2>全国大学の学部別対策（大学×学部）</h2>"
        "<p>旧帝大・早慶・GMARCH・関関同立から地方国公立、医学部まで、"
        "全国の大学を大学×学部の単位で探せる一覧を用意しました。</p>"
        '<p><a href="/specialty/zenkoku-gakubu/">全国大学の学部別対策一覧を見る</a></p>'
        "</section><!-- s82b:hub-link:end -->"
    )
    if "s82b:hub-link:start" not in raw:
        if check:
            changed += 1
        else:
            raw = insert_before_faq(raw, block, "<!-- s82b:hub-link:start -->", "<!-- s82b:hub-link:end -->")
            raw = touch_dates(raw)
            changed += 1
    if not check and changed:
        p.write_text(raw, encoding="utf-8")
    return changed


# --------------------------------------------------------------------------- #
# 2. 大学別ページ
# --------------------------------------------------------------------------- #
def uni_block(uslug: str, u: dict, rows: list[tuple[str, str]]) -> str:
    items = "".join(f'<li><a href="/specialty/{d}/">{esc(label)}</a></li>' for label, d in rows)
    return (
        '<!-- s82b:faculty-links:start -->'
        f'<section id="s82b-faculties"><h2>{esc(u["name"])}の学部別対策ページ</h2>'
        f'<p class="s58-island">{esc(u["name"])}の学部別対策ページです。志望学部の入試方式と配点の確認手順をまとめています。</p>'
        f'<p>{esc(u["name"])}の学部ごとに、入試方式・科目・配点の確認手順と黒田塾の対策をまとめました。'
        f'志望学部のページを開いてください。医学部は対策が可能です（英語・数学・国語・小論文・面接・共通テスト等）。'
        f'ただし、二次試験の理科は除きます。</p>'
        f"<ul>{items}</ul>"
        f'<p><a href="/specialty/zenkoku-gakubu/">全国大学の学部別対策一覧</a></p>'
        "</section><!-- s82b:faculty-links:end -->"
    )


def apply_uni_pages(check: bool) -> int:
    plan = build_plan()
    newmap = new_faculty_pages()
    alias = legacy_faculty_aliases()
    changed = 0
    for uslug, u in plan.items():
        uni_page = u["uni_page"]
        p = PUBLIC / "specialty" / uni_page / "index.html"
        if not p.is_file():
            continue
        rows = newmap.get(uslug, []) + alias.get(uslug, [])
        if not rows:
            continue
        raw = read(p)
        if "s82b:faculty-links:start" in raw:
            # 内容が変わっていれば更新
            blk = uni_block(uslug, u, rows)
            new = re.sub(r"<!-- s82b:faculty-links:start -->.*?<!-- s82b:faculty-links:end -->",
                         lambda _m: blk, raw, flags=re.S)
            if new != raw and not check:
                p.write_text(new, encoding="utf-8")
                changed += 1
            continue
        if check:
            changed += 1
            continue
        raw = insert_before_faq(raw, uni_block(uslug, u, rows),
                                "<!-- s82b:faculty-links:start -->", "<!-- s82b:faculty-links:end -->")
        raw = touch_dates(raw)
        p.write_text(raw, encoding="utf-8")
        changed += 1
    return changed


# --------------------------------------------------------------------------- #
# 3. 都道府県ページ
# --------------------------------------------------------------------------- #
def pref_block(pref_slug: str, groups: list[tuple[str, list[tuple[str, str]]]]) -> str:
    pref_name = PREF[pref_slug][0]
    parts = [
        '<!-- s82b:pref-faculty:start -->',
        f'<section id="s82b-pref-faculties"><h2>{esc(pref_name)}の大学×学部別対策</h2>',
        f'<p class="s58-island">{esc(pref_name)}にある大学の学部別対策ページです。志望学部の入試方式と配点の確認手順をまとめています。</p>',
        f"<p>{esc(pref_name)}にある大学の学部別対策ページです。志望学部を選んで、入試方式と配点の確認手順を見てください。</p>",
    ]
    for uname, rows in groups:
        parts.append(f"<h3>{esc(uname)}</h3><ul>" + "".join(
            f'<li><a href="/specialty/{d}/">{esc(label)}</a></li>' for label, d in rows) + "</ul>")
    parts.append('<p><a href="/specialty/zenkoku-gakubu/">全国大学の学部別対策一覧</a></p>')
    parts.append("</section><!-- s82b:pref-faculty:end -->")
    return "".join(parts)


def apply_pref_pages(check: bool) -> int:
    plan = build_plan()
    newmap = new_faculty_pages()
    by_pref: dict[str, list[tuple[str, list[tuple[str, str]]]]] = {}
    for uslug, rows in newmap.items():
        u = plan[uslug]
        by_pref.setdefault(u["pref"], []).append((u["name"], rows))
    changed = 0
    for pref_slug, groups in by_pref.items():
        p = PUBLIC / "specialty" / pref_slug / "index.html"
        if not p.is_file():
            continue
        raw = read(p)
        blk = pref_block(pref_slug, groups)
        if "s82b:pref-faculty:start" in raw:
            new = re.sub(r"<!-- s82b:pref-faculty:start -->.*?<!-- s82b:pref-faculty:end -->",
                         lambda _m: blk, raw, flags=re.S)
            if new != raw and not check:
                p.write_text(new, encoding="utf-8"); changed += 1
            continue
        if check:
            changed += 1
            continue
        raw = insert_before_faq(raw, blk, "<!-- s82b:pref-faculty:start -->", "<!-- s82b:pref-faculty:end -->")
        raw = touch_dates(raw)
        p.write_text(raw, encoding="utf-8")
        changed += 1
    return changed


# --------------------------------------------------------------------------- #
# 4. 学習ガイド8本の被リンク補強
# --------------------------------------------------------------------------- #
GUIDE_LINKS = {
    "igakubu-heigan": [
        ("specialty/igakubu-juku", "医学部に強い塾"),
        ("specialty/igakubu-kokkouritsu", "国公立医学部の対策"),
        ("specialty/igakubu-shiritsu", "私立医学部の対策"),
        ("specialty/igakubu-buntan", "医学部受験の分担型対策"),
    ],
    "joshi-dai-heigan": [
        ("specialty/joshi", "女子大受験に強い塾"),
        ("specialty/tsuda", "津田塾大学対策"),
        ("specialty/tokyo-joshi", "東京女子大学対策"),
        ("specialty/nihon-joshi", "日本女子大学対策"),
    ],
    "kokuritsu-shiritsu-heigan": [
        ("specialty/kokkouritsu", "国公立大学に強い塾"),
        ("specialty/chihou-kokkouritsu-juku", "地方国公立に強い塾"),
        ("specialty/kyutei-juku", "旧帝大の塾"),
    ],
    "kyotsu-tokuten-ichiran": [
        ("specialty/kyotsu-test", "共通テスト対策"),
        ("specialty/ashikiri", "旧帝大の共通テスト足切り"),
        ("specialty/kyutei-juku", "旧帝大の塾"),
    ],
    "march-heigan": [
        ("online-juku/march", "MARCH受験の塾"),
        ("specialty/march", "MARCH塾はどこがいい？"),
        ("specialty/march-eigo", "MARCH英語の対策"),
    ],
    "sokei-march-heigan": [
        ("online-juku/sokei", "早慶の塾"),
        ("specialty/march", "MARCH塾はどこがいい？"),
        ("specialty/march-eigo", "MARCH英語の対策"),
    ],
    "sophia-march-heigan": [
        ("specialty/sophia", "上智大学に強い塾"),
        ("online-juku/march", "MARCH受験の塾"),
        ("specialty/march", "MARCH塾はどこがいい？"),
    ],
    "teidai-chiho-heigan": [
        ("specialty/kyutei-juku", "旧帝大の塾"),
        ("specialty/chihou-kokkouritsu-juku", "地方国公立に強い塾"),
        ("specialty/kyutei", "旧帝大に強い塾"),
    ],
}


def apply_guide_links(check: bool) -> int:
    # {page_rel: [(guide_slug, guide_title)]}
    targets: dict[str, list[tuple[str, str]]] = {}
    for gslug, pages in GUIDE_LINKS.items():
        gp = PUBLIC / "study-guides" / gslug / "index.html"
        t = re.search(r"<title>(.*?)</title>", read(gp), re.S).group(1).split("｜")[0]
        for rel, _label in pages:
            targets.setdefault(rel, []).append((gslug, t))
    changed = 0
    for rel, guides in targets.items():
        p = PUBLIC / rel / "index.html"
        if not p.is_file():
            continue
        raw = read(p)
        items = "".join(f'<li><a href="/study-guides/{g}/">{esc(t)}</a></li>' for g, t in guides)
        blk = (
            '<!-- s82b:guide-links:start -->'
            '<section id="s82b-related-guides"><h2>あわせて読みたい学習ガイド（併願・配点）</h2>'
            '<p class="s58-island">志望校の組み合わせと共通テスト得点率の目安をまとめた学習ガイドです。併願の設計に役立ててください。</p>'
            '<p>志望校の組み合わせと共通テスト得点率の目安をまとめた学習ガイドです。</p>'
            f'<ul class="r31-related-list">{items}</ul>'
            "</section><!-- s82b:guide-links:end -->"
        )
        if "s82b:guide-links:start" in raw:
            new = re.sub(r"<!-- s82b:guide-links:start -->.*?<!-- s82b:guide-links:end -->",
                         lambda _m: blk, raw, flags=re.S)
            if new != raw and not check:
                p.write_text(new, encoding="utf-8"); changed += 1
            continue
        if check:
            changed += 1
            continue
        raw = insert_before_faq(raw, blk, "<!-- s82b:guide-links:start -->", "<!-- s82b:guide-links:end -->")
        raw = touch_dates(raw)
        p.write_text(raw, encoding="utf-8")
        changed += 1
    return changed


# --------------------------------------------------------------------------- #
# 5. 既存の医学部ページへ対応範囲の統一記載（第82弾）
# --------------------------------------------------------------------------- #
IGAKU_HUB_SLUGS = {"igakubu-juku", "igakubu-kokkouritsu", "igakubu-shiritsu", "igakubu-buntan"}


def igaku_note_block() -> str:
    return (
        '<!-- s82b:igaku-note:start -->'
        '<section id="s82b-igaku-scope"><h2>黒田塾の医学部対策の対応範囲</h2>'
        '<p class="s58-island">黒田塾では各大学の医学部対策が可能です（英語・数学・国語・小論文・面接・共通テスト等）。ただし、二次試験の理科は除きます。</p>'
        "<p>黒田塾では、それぞれの大学の医学部対策が可能です（英語・数学・国語・小論文・面接・共通テスト等）。"
        "<strong>ただし、二次試験の理科は除きます。</strong>理科は学校・予備校で進めていただき、"
        "その演習時間を週の計画に組み込み、進み具合を面談で確認する形でご相談ください。</p>"
        "</section><!-- s82b:igaku-note:end -->"
    )


def apply_igaku_note(check: bool) -> int:
    changed = 0
    for d in sorted((PUBLIC / "specialty").iterdir()):
        f = d / "index.html"
        if not f.is_file():
            continue
        raw = read(f)
        t = re.search(r"<title>(.*?)</title>", raw, re.S)
        if not t:
            continue
        title = t.group(1)
        is_med = ("医学部" in title and "医学部志望" not in title) or d.name.endswith("-igaku") or d.name.endswith("-ika") or d.name in IGAKU_HUB_SLUGS
        if not is_med:
            continue
        if "s82b:igaku-note:start" in raw or "ただし、二次試験の理科は除きます" in raw:
            continue
        if check:
            changed += 1
            continue
        blk = igaku_note_block()
        raw = insert_before_faq(raw, blk, "<!-- s82b:igaku-note:start -->", "<!-- s82b:igaku-note:end -->")
        raw = touch_dates(raw)
        f.write_text(raw, encoding="utf-8")
        changed += 1
    return changed


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    counts = {
        "specialty_hub": apply_specialty_hub(args.check),
        "uni_pages": apply_uni_pages(args.check),
        "pref_pages": apply_pref_pages(args.check),
        "guide_links": apply_guide_links(args.check),
        "igaku_note": apply_igaku_note(args.check),
    }
    print(counts)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
