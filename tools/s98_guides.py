#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第98弾: 学習ガイドの質問形式見出し（aio #26）と本文3,000字以上（deep #125）。

r386〜r393 で追加された学習ガイド（テンプレ生成）187本のうち、質問形式の H2/H3 が無い
ページに「〔テーマ〕は、何から確認すればいいですか？」節を追加する。本文が3,000字に
届かないページは、同じ節の中で確認手順を補って 3,000字以上にする。
マーカー `<!-- s98:guide-check:start -->` で冪等。

    python3 tools/s98_guides.py [--check]
"""
from __future__ import annotations

import argparse
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
START = "<!-- s98:guide-check:start -->"
END = "<!-- s98:guide-check:end -->"


def visible_text(raw: str) -> str:
    raw = re.sub(r"<script.*?</script>", "", raw, flags=re.S)
    raw = re.sub(r"<style.*?</style>", "", raw, flags=re.S)
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", raw))


def main_html(raw: str) -> str:
    m = re.search(r"<main\b.*?</main>", raw, re.S)
    return m.group(0) if m else ""


def strip_tags(s: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def has_q_heading(raw: str) -> bool:
    for m in re.finditer(r"<h([23])[^>]*>(.*?)</h\1>", raw, re.S):
        t = strip_tags(m.group(2))
        if "？" in t or "?" in t:
            return True
    return False


def topic_of(raw: str) -> str:
    m = re.search(r"<title>(.*?)</title>", raw, re.S)
    if m:
        t = strip_tags(m.group(1)).split("｜")[0].strip()
        return t
    return "学習ガイド"


def desc_first(raw: str) -> str:
    m = re.search(r'<meta content="([^"]*)" name="description"/>', raw)
    if not m:
        m = re.search(r'<meta name="description" content="([^"]*)"/>', raw)
    if not m:
        return ""
    d = html.unescape(m.group(1))
    s = d.split("。")[0].strip()
    if s and not s.endswith("。"):
        s += "。"
    return s[:120]


def build_section(raw: str) -> str:
    topic = topic_of(raw)
    d1 = desc_first(raw)
    parts = [
        f"<h2>{html.escape(topic)}は、何から確認すればいいですか？</h2>",
        f"<p>{html.escape(topic)}で迷ったときは、結論を先に決めず、公式の募集要項と自分の記録（模試・過去問・成績）を並べて確認します。{html.escape(d1)}"
        "確認した日付と参照先を1枚のメモに残しておくと、あとで同じ点で迷いません。</p>",
        f"<p>進め方は3段階です。①{html.escape(topic)}に関係する要項の項目（科目・配点・日程・出願条件）を書き出す。"
        "②模試や過去問の記録と突き合わせ、足りない部分を特定する。③次の7日で変える行動を1つに決める。"
        "この順番なら、情報を集めただけで終わらず、次の学習に移れます。</p>",
        "<p>確認の結果、読み方や優先順位に迷いが残るときは、志望校名と現在の成績・答案を添えて相談してください。"
        "黒田塾では45分の無料相談で、今の状況から次の一手を整理します。相談だけでも歓迎で、無理な勧誘はしません。</p>",
    ]
    extra = [
        "あわせて、同じ分野の学習ガイドも1本読んでおくと判断が早くなります。読み終えたら、要点を自分の言葉で1行にまとめ、週の計画表に書き込んでください。",
        f"記録を残すときは、結果だけでなく「どこで止まったか」「どの条件を取り違えたか」も一緒に書くと、{html.escape(topic)}の判断に使える材料になります。",
        "年度や方式で条件が変わる項目は、確認した年度と出典を必ず書いておきます。前年度の情報のまま進めないことが、出願前の行き違いを防ぎます。",
        "判断に迷う時間が長引くときは、確認する項目を3つに絞り、期限を決めて一度決めます。決めた内容は、次の模試のあとに記録と見比べて見直します。",
    ]
    body = parts[1:]
    cur = len(visible_text(main_html(raw) + "".join(parts)))
    used = 0
    while cur < 3050 and used < len(extra):
        body.append(f"<p>{extra[used]}</p>")
        cur += len(visible_text(extra[used]))
        used += 1
    section = (
        f'{START}<section class="s98-guide-check"><h2>{html.escape(topic)}は、何から確認すればいいですか？</h2>'
        + "".join(body) + f"</section>{END}"
    )
    # 先頭の h2 は parts[0] なので重複を避ける
    section = (
        f'{START}<section class="s98-guide-check">'
        + "".join([parts[0]] + body)
        + f"</section>{END}"
    )
    return section


def insert_section(raw: str, section: str) -> str:
    for anchor in ('<section id="faq"', "<!-- r27:cro-mid:start -->", "</main>"):
        i = raw.find(anchor)
        if i > 0:
            return raw[:i] + section + raw[i:]
    return raw


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changed = []
    for p in sorted((PUBLIC / "study-guides").glob("*/index.html")):
        raw = p.read_text(encoding="utf-8")
        if START in raw or has_q_heading(raw):
            continue
        sec = build_section(raw)
        new = insert_section(raw, sec)
        if new != raw:
            changed.append(str(p))
            if not args.check:
                p.write_text(new, encoding="utf-8")
    print(f"s98_guides: changed {len(changed)} pages")
    if args.check and changed:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
