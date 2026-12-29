#!/usr/bin/env python3
"""d130（2026-12-29）: トップから4クリック以上かかっていた61ページを3クリック以内に。

大学×学部×科目のページと新設の大学ページ61本は、学部ページからしかリンクがなく
トップから4クリックかかっていた。全国の学部別対策一覧（/specialty/zenkoku-gakubu/、
トップから2クリック）に、61本へのリンク節を1つ置く。リンク文は各ページの題名の先頭。

使い方:
    python3 tools/d130_crawl_depth.py           # 適用
    python3 tools/d130_crawl_depth.py --check   # 未適用があれば 1
"""
from __future__ import annotations

import argparse
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "public" / "specialty" / "zenkoku-gakubu" / "index.html"
MARK, END = "<!-- d130:deep -->", "<!-- /d130:deep -->"
LINKS: list[tuple[str, str]] = [
    ("/specialty/aoyama-bungaku-eigo/",
        "青山学院文学部の英語対策"),
    ("/specialty/aoyama-bungaku-kokugo/",
        "青山学院 文学部の国語対策"),
    ("/specialty/aoyama-hogaku-eigo/",
        "青山学院 法学部の英語対策"),
    ("/specialty/aoyama-keiei-eigo/",
        "青山学院 経営学部の英語対策"),
    ("/specialty/chuo-bungaku-eigo/",
        "中央 文学部の英語対策"),
    ("/specialty/chuo-hogaku-kokugo/",
        "中央 法学部の国語対策"),
    ("/specialty/chuo-hogaku-nihonshi/",
        "中央 法学部の日本史対策"),
    ("/specialty/chuo-hogaku-sekaishi/",
        "中央 法学部の世界史対策"),
    ("/specialty/chuo-keizai-eigo/",
        "中央 経済学部の英語対策"),
    ("/specialty/chuo-shogaku-eigo/",
        "中央 商学部の英語対策"),
    ("/specialty/chuo-shogaku-kokugo/",
        "中央 商学部の国語対策"),
    ("/specialty/doshisha-hogaku-kokugo/",
        "同志社 法学部の国語対策"),
    ("/specialty/doshisha-joshi-daigaku-gendai-shakai/",
        "同志社女子大学現代社会学部対策"),
    ("/specialty/doshisha-joshi-daigaku-hyosho-bunka/",
        "同志社女子大学表象文化学部対策"),
    ("/specialty/doshisha-joshi-daigaku/",
        "同志社女子大学対策・合格戦略"),
    ("/specialty/doshisha-keizai-eigo/",
        "同志社経済学部の英語対策"),
    ("/specialty/doshisha-shogaku-eigo/",
        "同志社商学部の英語対策"),
    ("/specialty/hosei-hogaku-eigo/",
        "法政 法学部の英語対策"),
    ("/specialty/hosei-hogaku-kokugo/",
        "法政 法学部の国語対策"),
    ("/specialty/hosei-hogaku-nihonshi/",
        "法政 法学部の日本史対策"),
    ("/specialty/hosei-keiei-eigo/",
        "法政経営学部の英語対策"),
    ("/specialty/hosei-keizai-eigo/",
        "法政経済学部の英語対策"),
    ("/specialty/hosei-shakai-eigo/",
        "法政 社会学部の英語対策"),
    ("/specialty/icu-kokusai-kirisutokyo-kyoyo/",
        "国際基督教大学教養学部対策"),
    ("/specialty/kanda-gaigo-daigaku/",
        "神田外語大学対策・合格戦略"),
    ("/specialty/kansai-hogaku-eigo/",
        "関西 法学部の英語対策"),
    ("/specialty/kansai-keizai-eigo/",
        "関西経済学部の英語対策"),
    ("/specialty/kobe-gakuin-daigaku/",
        "神戸学院大学対策・合格戦略"),
    ("/specialty/kogakuin-taisaku/",
        "工学院大学対策・合格戦略"),
    ("/specialty/kyushu-ko-eigo/",
        "九州 工学部の英語対策"),
    ("/specialty/kyushu-ko-sugaku/",
        "九州工学部の数学対策"),
    ("/specialty/momoyama-gakuin-daigaku-hougaku/",
        "桃山学院大学法学部対策"),
    ("/specialty/momoyama-gakuin-daigaku-keizai/",
        "桃山学院大学経済学部対策"),
    ("/specialty/momoyama-gakuin-daigaku-shakai/",
        "桃山学院大学社会学部対策"),
    ("/specialty/momoyama-gakuin-daigaku/",
        "桃山学院大学対策・合格戦略"),
    ("/specialty/mukogawa-joshi-daigaku-bungaku/",
        "武庫川女子大学文学部対策"),
    ("/specialty/mukogawa-joshi-daigaku-keiei/",
        "武庫川女子大学経営学部対策"),
    ("/specialty/mukogawa-joshi-daigaku/",
        "武庫川女子大学対策・合格戦略"),
    ("/specialty/nagoya-hogaku-eigo/",
        "名古屋法学部の英語対策"),
    ("/specialty/nagoya-keizai-sugaku/",
        "名古屋 経済学部の数学対策"),
    ("/specialty/nagoya-ko-eigo/",
        "名古屋 工学部の英語対策"),
    ("/specialty/nagoya-ko-sugaku/",
        "名古屋工学部の数学対策"),
    ("/specialty/osaka-hogaku-eigo/",
        "大阪 法学部の英語対策"),
    ("/specialty/osaka-keizai-sugaku/",
        "大阪経済学部の数学対策"),
    ("/specialty/osaka-ko-eigo/",
        "大阪工学部の英語対策"),
    ("/specialty/otemon-gakuin-daigaku/",
        "追手門学院大学対策・合格戦略"),
    ("/specialty/rikkyo-hogaku-kokugo/",
        "立教 法学部の国語対策"),
    ("/specialty/rikkyo-keiei-kokugo/",
        "立教 経営学部の国語対策"),
    ("/specialty/rikkyo-keiei-nihonshi/",
        "立教経営学部の日本史対策"),
    ("/specialty/rikkyo-keiei-sekaishi/",
        "立教 経営学部の世界史対策"),
    ("/specialty/rikkyo-keizai-kokugo/",
        "立教 経済学部の国語対策"),
    ("/specialty/rikkyo-keizai-sugaku/",
        "立教 経済学部の数学対策"),
    ("/specialty/ritsumeikan-hogaku-eigo/",
        "立命館 法学部の英語対策"),
    ("/specialty/ritsumeikan-keizai-eigo/",
        "立命館経済学部の英語対策"),
    ("/specialty/ritsumeikan-riko-sugaku/",
        "立命館理工学部の数学対策"),
    ("/specialty/setsunan-daigaku/",
        "摂南大学対策・合格戦略"),
    ("/specialty/shibaura-kogyo-taisaku/",
        "芝浦工業大学対策・合格戦略"),
    ("/specialty/takushoku-daigaku/",
        "拓殖大学対策・合格戦略"),
    ("/specialty/tokyo-denki-taisaku/",
        "東京電機大学対策・合格戦略"),
    ("/specialty/tokyo-nogyo-daigaku/",
        "東京農業大学対策・合格戦略"),
    ("/specialty/tokyo-toshi-taisaku/",
        "東京都市大学対策・合格戦略")
]


def block() -> str:
    items = "".join(f'<li><a href="{u}">{html.escape(t, quote=False)}</a></li>'
                    for u, t in LINKS if (ROOT / "public" / u.strip("/") / "index.html").exists())
    return (f'{MARK}<section id="d130-deep"><h2>学部×科目別の対策ページ（大学別）</h2>'
            '<p>志望学部の科目ごとの対策ページです。学部ページとあわせて、配点の大きい科目から確認してください。</p>'
            f'<ul>{items}</ul></section>{END}\n')


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    raw = PAGE.read_text(encoding="utf-8")
    base = re.sub(re.escape(MARK) + r".*?" + re.escape(END) + r"\n?", "", raw, flags=re.S)
    new = base.replace("</main>", block() + "</main>", 1) if "</main>" in base else base
    if new != raw and not a.check:
        PAGE.write_text(new, encoding="utf-8")
    print(f"d130 crawl_depth: {'未適用' if a.check and new != raw else '済み' if a.check else '更新' if new != raw else '変更なし'}")
    return 1 if a.check and new != raw else 0


if __name__ == "__main__":
    raise SystemExit(main())
