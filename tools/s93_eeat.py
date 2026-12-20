#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第93弾: E-E-A-T の補強（著者ページの活動年表・指導科目・連載・メディア出演）と
著者ページの整合。

    python3 tools/s93_eeat.py            # 適用（冪等）
    python3 tools/s93_eeat.py --check    # 未適用なら exit 1

- /about/（塾長プロフィールページ）に `<section id="career-timeline">` を追加する。
  内容はサイト既存の公開事実だけ（卒業年月・データ公開日・出演日・放送予定日・連載・
  指導科目）。年が確認できない事項は年表に入れない。
- /about/ の「外部で確認できる講師プロフィール」から、勤務先塾の1つ（学習塾Shiok!）への
  リンクを外す（勤務先4塾の名前・言及は public/ で0件を維持する絶対遵守ライン）。
- /about/ のヒーロー画像（/profile-600.webp・fetchpriority=high）を preload する。
- /about/ の更新日を3点（meta last-modified・dateModified・可視の更新日）そろえて TODAY にする。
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

START = "<!-- s93:career-timeline:start -->"
END = "<!-- s93:career-timeline:end -->"

BLOCK = (
    START
    + '<section id="career-timeline"><h2>経歴・活動の年表｜指導科目・連載・メディア出演</h2>'
    '<p>黒田清友と黒田塾の活動を、公開情報で確認できる事実だけから時系列にまとめました'
    '（2026年12月21日時点）。年月が確認できない事項は年表に含めていません。</p>'
    '<div class="table-scroll"><table class="guide-table">'
    '<caption>黒田清友・黒田塾の活動年表（確認できる事実）</caption>'
    '<thead><tr><th scope="col">時期</th><th scope="col">出来事</th>'
    '<th scope="col">確認先</th></tr></thead><tbody>'
    '<tr><th scope="row">2026年3月</th><td>東京大学 教育学部を卒業（東京大学文科二類に現役合格）</td>'
    '<td><a href="/about/#s74-keireki">経歴と指導実績</a></td></tr>'
    '<tr><th scope="row">2026年11月28日</th>'
    '<td>「東大文系数学 過去問データベース（1977〜2026年・200問）」を公開</td>'
    '<td><a href="/data/todai-bunkei-math-50years/">公開データ</a></td></tr>'
    '<tr><th scope="row">2026年12月16日</th>'
    '<td>「東大理系数学 出題データ（1998〜2026年・174問）」を公開</td>'
    '<td><a href="/data/todai-rikei-math/">公開データ</a></td></tr>'
    '<tr><th scope="row">2026年12月18日</th>'
    '<td>エフエムたちかわ「ヨコオケイタ♡ハートフライデー」にゲスト出演</td>'
    '<td><a href="/press/">取材・寄稿・引用のご案内</a></td></tr>'
    '<tr><th scope="row">2027年1月23日</th>'
    '<td>FMヨコハマ「Flow of Hope」にゲスト出演（放送予定）</td>'
    '<td><a href="/press/">取材・寄稿・引用のご案内</a></td></tr>'
    '<tr><th scope="row">連載中</th>'
    '<td>みんなの学校新聞（桐生タイムス社）で学習コラム'
    '「東大卒 黒田塾長と考える 学びの進め方」を連載</td>'
    '<td><a href="/press/">掲載・出演の記録</a></td></tr>'
    '</tbody></table></div>'
    '<p>このほか、学習塾情報サイト「アメ塾」への掲載、指導実績 累計50人以上、'
    '19科目分の教材制作、2027年度予想の黒田塾模試の制作があります。'
    '<a href="/about/#s74-keireki">経歴と指導実績</a>と'
    '<a href="/about/#editorial-policy">編集方針と誤りの連絡先</a>もあわせてご覧ください。</p>'
    '<h3>指導科目（大学受験）</h3>'
    '<ul>'
    '<li>英語・数学（算数）・国語・社会・小論文・面接。</li>'
    '<li>理科は中学受験・高校受験と、大学受験の基礎科目'
    '（物理基礎・化学基礎・生物基礎・地学基礎）まで。'
    '大学二次試験レベルの理科は対象外です。</li>'
    '</ul>'
    '</section>'
    + END
)

SHIOK_LI = re.compile(
    r'<li><a href="https://shiok\.tokyo/[^"]*"[^>]*>[^<]*Shiok[^<]*</a></li>', re.I
)
PRELOAD = '<link rel="preload" as="image" href="/profile-600.webp" fetchpriority="high"/>'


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


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    p = PUBLIC / "about" / "index.html"
    raw = p.read_text(encoding="utf-8")
    need: list[str] = []

    if "s93:career-timeline:start" not in raw:
        need.append("timeline")
    if SHIOK_LI.search(raw):
        need.append("shiok")
    if PRELOAD not in raw:
        need.append("preload")

    if args.check:
        # 4塾名が public/ に残っていないことを常に確認する
        bad = []
        for f in PUBLIC.rglob("*"):
            if f.is_file() and f.suffix in (".html", ".md", ".txt", ".json", ".xml"):
                t = f.read_text(encoding="utf-8", errors="ignore")
                if re.search(r"shiok|究進塾|東大伴走|ゴウカライズ", t, re.I):
                    bad.append(str(f.relative_to(PUBLIC)))
        if need or bad:
            print(f"s93_eeat: 未適用 {need} / 4塾名の残存 {len(bad)} {bad[:5]}")
            return 1
        print("s93_eeat: PASS")
        return 0

    if "timeline" in need:
        anchor = "</section><section class=\"r7-content\" id=\"choose-tutor\">"
        if anchor not in raw:
            raise SystemExit("s93_eeat: 挿入先が見つかりません")
        raw = raw.replace(anchor, "</section>" + BLOCK + '<section class="r7-content" id="choose-tutor">', 1)
    if "shiok" in need:
        raw = SHIOK_LI.sub("", raw)
    if "preload" in need:
        raw = raw.replace("</head>", PRELOAD + "</head>", 1)
    raw = bump(raw)
    p.write_text(raw, encoding="utf-8")
    print(f"s93_eeat: 適用 {need} / 更新日 {TODAY}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
