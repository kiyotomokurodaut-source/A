#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第98弾: 被リンク不足の解消（aio #35/#75/#76・deep #120）。冪等・--check対応。

  * /site-map/ の本文に、被リンクの弱いページ（ガイド25・ページ10）へのリンク節を追加
  * さらに1本必要な5ページへ、関連ページの本文から文脈リンクを1本ずつ追加
  * /specialty/ の本文に学習ガイドへの文脈導線（3本以上）を追加
"""
from __future__ import annotations

import argparse
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

WEAK_GUIDES = [
    "/study-guides/chihou-kokuritsu-exam-guide/", "/study-guides/chugaku-koritsu-ikkan/",
    "/study-guides/eigo-chobun-yomenai/", "/study-guides/eigo-jiyu-eisakubun/",
    "/study-guides/eigo-listening-taisaku/", "/study-guides/heigan-kamoku-kyotsu-sekkei/",
    "/study-guides/heigan-kenteiryo-yosan/", "/study-guides/heigan-nittei-kasanari/",
    "/study-guides/heigan-nyugaku-tetsuzuki-kigen/", "/study-guides/heigan-suberidome-suijun/",
    "/study-guides/hogosha-juku-erabi-shippai/", "/study-guides/juken-fuan-support/",
    "/study-guides/kakomon-1nenbun-jikan/", "/study-guides/kanbun-yomikata-taisaku/",
    "/study-guides/kankandoritsu-exam-guide/", "/study-guides/kobun-shugo-hakaku/",
    "/study-guides/kokugo-gendaibun-tensu/", "/study-guides/kokugo-jikan-haibun/",
    "/study-guides/kyotsu-kyukei-jikan/", "/study-guides/moshi-hantei-agaranai-shiboukou/",
    "/study-guides/nyushi-henkou-teiin-henko-mikata/", "/study-guides/shingakubu-nyushi-yomikata/",
    "/study-guides/sugaku-bunya-junban/", "/study-guides/sugaku-keisan-miss-herasu/",
    "/study-guides/tanki-daigaku-heigan-sekkei/",
]

WEAK_PAGES = [
    "/daigaku-juken/sankosho-route/keio-hogaku-eigo/",
    "/daigaku-juken/sankosho-route/keio-shogaku-eigo/",
    "/daigaku-juken/sankosho-route/meiji-seikei-eigo/",
    "/daigaku-juken/sankosho-route/todai-bunkei-eigo/",
    "/daigaku-juken/sankosho-route/waseda-hogaku-eigo/",
    "/daigaku-juken/sankosho-route/waseda-kokusai-kyoyo-eigo/",
    "/daigaku-juken/soten-gyakusan/",
    "/eiken-riyou/kyu-betsu/",
    "/kijutsu/ukaru-toan/",
    "/suisen/sogogata-sekkei/",
]

EXTRA_LINKS = [
    ("/specialty/chihou-kokkouritsu-juku/", "/study-guides/chihou-kokuritsu-exam-guide/"),
    ("/for-parents/", "/study-guides/juken-fuan-support/"),
    ("/study-guides/eiken-2kyu/", "/eiken-riyou/kyu-betsu/"),
    ("/study-guides/kijutsu-kakenai/", "/kijutsu/ukaru-toan/"),
    ("/specialty/sogogata/", "/suisen/sogogata-sekkei/"),
]

HUB_GUIDES = [
    "/study-guides/eigo-chobun-yomenai/",
    "/study-guides/eiken-suisen-nyushi/",
    "/study-guides/anaba-gakubu-mitsukekata/",
    "/study-guides/heigan-kamoku-kyotsu-sekkei/",
]


def p_of(url: str) -> Path:
    return PUBLIC / url.strip("/") / "index.html"


def label(url: str) -> str:
    p = p_of(url)
    if p.is_file():
        raw = p.read_text(encoding="utf-8")
        m = re.search(r'<h1[^>]*>(.*?)</h1>', raw, re.S)
        if m:
            t = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
            t = t.split("。")[0].split("｜")[0].strip()
            if t:
                return t[:40]
        m = re.search(r"<title>(.*?)</title>", raw)
        if m:
            return m.group(1).split("｜")[0][:40]
    return url


def add_site_map_block(raw: str) -> str:
    if "<!-- s98:link-boost -->" in raw:
        return raw
    items = []
    for u in WEAK_GUIDES + WEAK_PAGES:
        items.append(f'<li><a href="{u}">{html.escape(label(u))}</a></li>')
    block = (
        '<!-- s98:link-boost --><section id="s98-link-boost"><h2>関連ページ（補強）</h2>'
        '<p>学習ガイドと大学別・学部別の対策ページから、あわせて読まれやすいページをまとめています。</p>'
        "<ul>" + "".join(items) + "</ul></section>"
    )
    i = raw.find("</main>")
    if i < 0:
        return raw
    return raw[:i] + block + raw[i:]


def add_extra(raw: str, donor: str, target: str) -> str:
    mark = f"<!-- s98:extra:{target} -->"
    if mark in raw:
        return raw
    p = (
        f'{mark}<p class="s98-related">関連ページ：<a href="{target}">{html.escape(label(target))}</a></p>'
    )
    i = raw.find("</main>")
    if i < 0:
        return raw
    return raw[:i] + p + raw[i:]


def add_specialty_hub(raw: str) -> str:
    if "<!-- s98:hub-guides -->" in raw:
        return raw
    items = "".join(
        f'<li><a href="{u}">{html.escape(label(u))}</a></li>' for u in HUB_GUIDES
    )
    block = (
        '<!-- s98:hub-guides --><section id="s98-hub-guides"><h2>あわせて読む学習ガイド</h2>'
        '<p>学部・科目を選ぶ前に読まれている無料の学習ガイドです。'
        '<a href="/study-guides/">学習ガイド一覧</a>からも探せます。</p>'
        f"<ul>{items}</ul></section>"
    )
    i = raw.find("</main>")
    if i < 0:
        return raw
    return raw[:i] + block + raw[i:]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changed = []
    p = p_of("/site-map/")
    raw = p.read_text(encoding="utf-8")
    new = add_site_map_block(raw)
    if new != raw:
        changed.append("/site-map/")
        if not args.check:
            p.write_text(new, encoding="utf-8")
    for donor, target in EXTRA_LINKS:
        p = p_of(donor)
        raw = p.read_text(encoding="utf-8")
        new = add_extra(raw, donor, target)
        if new != raw:
            changed.append(donor)
            if not args.check:
                p.write_text(new, encoding="utf-8")
    p = p_of("/specialty/")
    raw = p.read_text(encoding="utf-8")
    new = add_specialty_hub(raw)
    if new != raw:
        changed.append("/specialty/")
        if not args.check:
            p.write_text(new, encoding="utf-8")
    print(f"s98_links: changed {len(changed)} pages {changed}")
    if args.check and changed:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
