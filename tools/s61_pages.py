#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第61弾・手順3: 主要6ページのタイトル整備と一次情報ブロック。

    python3 tools/s61_pages.py          # 適用
    python3 tools/s61_pages.py --check  # 適用済みかだけ確認

* クリックが伸びていない `/study-guides/kyotsu-english-time/` は、
  サジェスト実測（2026-12-04）で最も出る「共通テスト 英語 時間配分」「…目安」に
  タイトル・H1・description を合わせる（「共テ」略称だけに頼らない）。
* 5大学群の看板ページと上記ガイドに、指導現場で繰り返し見るつまずきを
  `<div class="jp-scene">` で1か所ずつ置く（`s61:genba` マーカーで冪等）。
  合格実績・他塾の相場・数値の主張は書かない。
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
CSS_HREF = "/assets/genba-s61.css"
CSS = """/* 第61弾: 一次情報（指導現場でよくあるつまずき） */
.jp-scene { margin: 26px 0; padding: 16px 18px; border-left: 3px solid #b1922f; background: #fbf9f2; border-radius: 4px; }
.jp-scene h3 { margin: 0 0 8px; font-size: 1.02rem; }
.jp-scene ul { margin: 0 0 10px; padding-left: 1.3em; }
.jp-scene li { margin: 4px 0; line-height: 1.8; }
.jp-scene p { margin: 0; font-size: .92rem; line-height: 1.8; color: #4a4638; }
"""

NEW_TITLE = "共通テスト英語の時間配分｜80分の大問別目安と足りない原因｜黒田塾"
NEW_H1 = "共通テスト英語で時間が足りないとき：80分の配分を先に決め、止まる作業を分ける"
NEW_DESC = (
    "共通テスト英語の時間配分を、大問別の目標時刻と80分の目安から整理。"
    "時間が足りない・余る・おかしいと感じたときの原因の分け方と見直しの使い方を、"
    "自作3問と復習シートつきで示します。"
)

SCENES = {
    "/todai-juku/": (
        '<section id="faq"><h2>東大対策についてよくある質問</h2>',
        [
            "参考書を科目ごとに1冊ずつ進めていて、総合点の配分に落とせない（英語は動くのに国語・地歴が動かない）",
            "模試の判定だけを見て、失点を「理解不足・時間配分・書き方」に分けていない",
            "過去問を年度順にこなすだけで、同じ大問で同じ落とし方を繰り返す",
        ],
        "面談では、答案と模試の記録から止まっている種類を1つに絞り、次の1週間で直す作業を決めます。"
        "当てはまるかどうかは、現在地の答案で変わります。",
    ),
    "/specialty/sokei-juku/": (
        '<section id="faq"><h2>早慶の対策についてよくある質問</h2>',
        [
            "学部と方式（一般・共通テスト利用・推薦）が違うのに、対策を1本にまとめてしまう",
            "「早慶英語」と一括りにして、学部ごとの配点と記述量の差を確認しない",
            "併願校の日程から逆算せず、第一志望の過去問を最後に回してしまう",
        ],
        "面談では、志望学部の方式と配点を先に並べ、同じ過去問をどの順で使うかを決めます。"
        "方式が変われば、必要な練習も変わります。",
    ),
    "/specialty/march-juku/": (
        '<section id="faq"><h2>MARCH受験の塾についてよくある質問</h2>',
        [
            "5大学を「MARCH」と一括りにし、英語の形式（マーク中心か記述ありか）と配点の差を見ない",
            "学部を偏差値だけで決め、配点の高い科目の時間配分を決めていない",
            "一般・共通テスト利用・推薦のどれで出すかを決めずに勉強を始めてしまう",
        ],
        "面談では、併願の組み合わせと各学部の配点を表にしてから、科目ごとの配分を決めます。"
        "同じ大学名でも、学部で必要な練習は変わります。",
    ),
    "/specialty/kyodai/": (
        '<section id="faq"><h2>京都大学専門対策についてよくある質問</h2>',
        [
            "記述の答えだけを合わせ、途中の筋道でどこまで点が来るかを意識していない",
            "英語と国語の記述量に対して、時間の区切りを決めていない",
            "前期・特色入試・共通テスト利用の方式差と配点を確認しないまま過去問に入る",
        ],
        "面談では、記述答案を見て「考え方は合っているが点にならない箇所」を先に拾います。"
        "方式が違えば、同じ学部でも配点は変わります。",
    ),
    "/specialty/kankandoritsu/": (
        '<section id="faq"><h2>関関同立の対策についてよくある質問</h2>',
        [
            "4大学を同じ「関関同立」として扱い、英語の形式と配点の差を確認しない",
            "関西の併願パターン（同じ日程で受けられる組合せ）を見ずに出願を決める",
            "学部ごとの英語の比重を見ず、科目の時間配分を均等にしてしまう",
        ],
        "面談では、第一志望の配点から逆算し、併願校の過去問をどの順で使うかを決めます。"
        "日程と配点が分かると、直前の1か月でやることが絞れます。",
    ),
    "/study-guides/kyotsu-english-time/": (
        '<section id="faq"><h2>よくある質問</h2>',
        [
            "大問ごとの目標時刻を決めず、「速く読む」練習だけを繰り返す",
            "時間を追加すると解ける問題と、追加しても解けない問題を分けていない",
            "時計を見るのが大問の切れ目だけで、後半に入って初めて遅れに気づく",
        ],
        "この記事の表と記録シートは、この3つを分けて確かめるために置いています。"
        "原因が違えば、次にやる練習も変わります。",
    ),
}


def scene_html(items: list[str], closing: str) -> str:
    lis = "".join(f"<li>{i}</li>" for i in items)
    return (
        "<!-- s61:genba:start -->"
        '<div class="jp-scene" id="genba"><h3>黒田塾の指導現場で、よく出るつまずき</h3>'
        f"<ul>{lis}</ul><p>{closing}</p></div>"
        "<!-- s61:genba:end -->"
    )


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    css_path = PUBLIC / "assets" / "genba-s61.css"
    if not args.check and (not css_path.is_file() or css_path.read_text(encoding="utf-8") != CSS):
        css_path.write_text(CSS, encoding="utf-8")

    problems: list[str] = []
    done = 0
    for url, (anchor, items, closing) in SCENES.items():
        path = PUBLIC / url.strip("/") / "index.html"
        html = path.read_text(encoding="utf-8")
        changed = False
        if "s61:genba:start" not in html:
            if anchor not in html:
                problems.append(f"{url}: 挿入位置が見つからない")
                continue
            html = html.replace(anchor, scene_html(items, closing) + anchor, 1)
            if CSS_HREF not in html:
                html = html.replace(
                    "</head>", f'<link rel="stylesheet" href="{CSS_HREF}"/></head>', 1
                )
            changed = True
        if url == "/study-guides/kyotsu-english-time/":
            old_title = re.search(r"<title>(.*?)</title>", html).group(1)
            if old_title != NEW_TITLE:
                html = html.replace(f"<title>{old_title}</title>", f"<title>{NEW_TITLE}</title>", 1)
                html = html.replace(
                    f'<meta content="{old_title}" property="og:title"/>',
                    f'<meta content="{NEW_TITLE}" property="og:title"/>',
                    1,
                )
                html = html.replace(
                    f'<meta content="{old_title}" name="twitter:title"/>',
                    f'<meta content="{NEW_TITLE}" name="twitter:title"/>',
                    1,
                )
                html = html.replace(
                    f'"name":"{old_title}"', f'"name":"{NEW_TITLE}"'
                )
                changed = True
            old_h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html).group(1)
            if old_h1 != NEW_H1:
                html = html.replace(f"<h1>{old_h1}</h1>", f"<h1>{NEW_H1}</h1>", 1)
                html = html.replace(f'"headline":"{old_h1}"', f'"headline":"{NEW_H1}"')
                changed = True
            m = re.search(r'<meta content="(.*?)" name="description"/>', html)
            if m and m.group(1) != NEW_DESC:
                old_desc = m.group(1)
                html = html.replace(f'content="{old_desc}" name="description"',
                                    f'content="{NEW_DESC}" name="description"', 1)
                html = html.replace(f'content="{old_desc}" property="og:description"',
                                    f'content="{NEW_DESC}" property="og:description"', 1)
                html = html.replace(f'content="{old_desc}" name="twitter:description"',
                                    f'content="{NEW_DESC}" name="twitter:description"', 1)
                html = html.replace(f'"description":"{old_desc}"', f'"description":"{NEW_DESC}"')
                changed = True
            # 一次情報の位置を示すアンカーを目次に足す（ページ内リンク切れを防ぐ）
        if changed:
            done += 1
            if not args.check:
                path.write_text(html, encoding="utf-8")

    print(f"更新 {done}ページ" if not args.check else f"未適用 {done}ページ")
    if problems:
        print("\n".join(problems))
        return 1
    return 0 if (not args.check or done == 0) else 1


if __name__ == "__main__":
    raise SystemExit(main())
