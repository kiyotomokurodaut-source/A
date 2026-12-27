#!/usr/bin/env python3
"""Step 12 (AIO: ChatGPT / Gemini / Claude / Perplexity 強化, idempotent):
- Register the 4 flagship AIO entry/tool pages (`/juku/toriaezu-juku/`,
  `/tools/benkyo-keikaku/`, `/data/kyotsu-heikinten/`,
  `/daigaku-juken/sankosho-route/level-betsu/`) and `/chiho-juku/` into
  `build.py` so `public/facts.json` and `public/llms.txt` (kept strictly
  under 50,000 bytes) expose them directly to AI search crawlers.
"""
import pathlib

BUILD_PY = pathlib.Path("build.py")


def main() -> None:
    orig = BUILD_PY.read_text(encoding="utf-8")
    txt = orig

    # 1. Update facts.json gyakubikiTools in build.py
    old_tools = (
        '                f"{SITE}/tools/naishin-keisan/",\n'
        '            ],\n'
        '        },'
    )
    new_tools = (
        '                f"{SITE}/tools/naishin-keisan/", f"{SITE}/tools/benkyo-keikaku/",\n'
        '                f"{SITE}/data/kyotsu-heikinten/", f"{SITE}/daigaku-juken/sankosho-route/level-betsu/",\n'
        '            ],\n'
        '            "entryGuides": [\n'
        '                f"{SITE}/juku/toriaezu-juku/", f"{SITE}/area/", f"{SITE}/chiho-juku/",\n'
        '            ],\n'
        '        },'
    )
    if '"entryGuides":' not in txt:
        assert old_tools in txt, "old_tools anchor not found in build.py"
        txt = txt.replace(old_tools, new_tools, 1)

    # 2. Update llms.txt Optional section in build.py (compact, stays <50KB)
    old_llms = (
        '            f"- [テーマ別・大学別ガイド一覧]({SITE}/site-map/): '
        '英検・共テ利用、中高一貫、宅浪・一浪、推薦・小論文・面接、MARCH・関関同立・難関国公立の2027年度データ、'
        '共通テスト分野別、参考書・模試・併願対策ほか（全URLはllms-full.txt）。",\n'
    )
    new_llms = (
        '            f"- [とりあえず塾を探している人へ]({SITE}/juku/toriaezu-juku/): 入塾を迷う段階の比較軸と45分無料相談の使い方。",\n'
        '            f"- [無料ツール・一次データ]({SITE}/tools/benkyo-keikaku/): 勉強計画表自動作成・共テ平均点（/data/kyotsu-heikinten/）・志望校別参考書ルート24分野（/daigaku-juken/sankosho-route/level-betsu/）。",\n'
        '            f"- [地方・近くに塾がない人向け]({SITE}/chiho-juku/): 地方・離島から東大・京大・早慶・MARCH・医学部（二次理科除く）を目指す対策。",\n'
        '            f"- [テーマ別・大学別ガイド一覧]({SITE}/site-map/): 英検・共テ利用、中高一貫、宅浪・一浪、推薦・小論文・面接、2027年度データほか（全URLはllms-full.txt）。",\n'
    )
    if "とりあえず塾を探している人へ" not in txt:
        assert old_llms in txt, "old_llms anchor not found in build.py"
        txt = txt.replace(old_llms, new_llms, 1)

    if txt != orig:
        BUILD_PY.write_text(txt, encoding="utf-8")
        print("Step 12 AIO: build.py updated")
    else:
        print("Step 12 AIO: already up to date (0 changes)")


if __name__ == "__main__":
    main()
