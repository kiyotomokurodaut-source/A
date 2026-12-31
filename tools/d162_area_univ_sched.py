#!/usr/bin/env python3
"""d162: 地域ページの「このページで挙げた大学の対策と、○○の高校入試」の節に、
そこで挙げた国公立大学について、国立大学協会の入試日程（2026年12月31日に確認）にもとづく
2027年度の一般選抜の主な日程を一文で添える。私立大学と、独自日程の国際教養大学は含めない。冪等・--check対応。"""
from __future__ import annotations
import argparse, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from d131_guides_enrich import bump

PUB = Path(__file__).resolve().parent.parent / "public"
PRIVATE = {"中央大学", "専修大学", "帝京大学", "慶應義塾大学", "摂南大学", "日本大学", "早稲田大学", "東京理科大学",
           "東北学院大学", "東海大学", "法政大学", "産業医科大学", "福岡大学", "立教大学", "自治医科大学",
           "西南学院大学", "近畿大学", "金沢工業大学", "青山学院大学", "国際教養大学"}
A, B = "<!-- d162:univ -->", "<!-- /d162:univ -->"
JANU = '<a href="https://www.janu.jp/exam/" rel="noopener" target="_blank">国立大学協会の入試日程</a>'


def para(names: list[str]) -> str:
    return (f"{A}<p>このページで挙げた国公立大学（{'・'.join(names)}）を含む2027年度の国公立大学の一般選抜は、"
            f"出願期間が1月25日（月）〜2月3日（水）、前期日程の試験が2月25日（木）から、後期日程の試験が3月12日（金）以降です"
            f"（{JANU}で2026年12月31日に確認）。後期日程を行わない大学・学部もあるため、大学ごとの試験日・科目・後期日程と中期日程の有無は、各大学の学生募集要項で確かめてください。</p>{B}")


def main() -> int:
    ap = argparse.ArgumentParser(); ap.add_argument("--check", action="store_true"); a = ap.parse_args()
    n = 0
    for p in sorted(PUB.glob("area/*/index.html")):
        raw = p.read_text(encoding="utf-8")
        m = re.search(r"<!-- d139:local -->(.*?)</section><!-- /d139:local -->", raw, re.S)
        if not m:
            continue
        names = [x for x in re.findall(r">([^<]*大学)の対策</a>", m.group(1)) if x not in PRIVATE]
        if not names:
            continue
        block = para(names)
        if A in raw:
            cur = re.search(re.escape(A) + ".*?" + re.escape(B), raw, re.S)
            if cur.group(0) == block:
                continue
            new = raw[:cur.start()] + block + raw[cur.end():]
        else:
            end = m.end() - len("</section><!-- /d139:local -->")
            new = raw[:end] + block + raw[end:]
        new = bump(new)
        n += 1
        if not a.check:
            p.write_text(new, encoding="utf-8")
    print(f"d162 area_univ_sched: {'未適用' if a.check else '更新'} {n}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
