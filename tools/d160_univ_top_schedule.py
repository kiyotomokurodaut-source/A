#!/usr/bin/env python3
"""d160: 国公立大学の大学トップページのうち、2027年度の一般選抜の日程が載っていないページに、
国立大学協会の入試日程（2026年12月31日に確認）にもとづく前期・後期の主な日程の表を足す。冪等・--check対応。
大学ごとの試験日・科目・中期日程の有無は各大学の学生募集要項で確かめるよう明記する。"""
from __future__ import annotations
import argparse, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from d131_guides_enrich import bump  # 更新日の書き換えを共通化

PUB = Path(__file__).resolve().parent.parent / "public"
UNIVS = {
    "shizuoka-daigaku": "静岡大学", "gifu-daigaku": "岐阜大学", "kumamoto-daigaku": "熊本大学",
    "yokohama-shiritsu": "横浜市立大学", "yamagata-daigaku": "山形大学", "ibaraki-daigaku": "茨城大学",
    "shinshu": "信州大学", "niigata-daigaku": "新潟大学", "gunma-daigaku": "群馬大学", "mie-daigaku": "三重大学",
    "kyoto-furitsu": "京都府立大学", "tokushima-daigaku": "徳島大学", "kagoshima-daigaku": "鹿児島大学",
    "saitama": "埼玉大学", "hyogo-kenritsu-daigaku": "兵庫県立大学", "yamaguchi-daigaku": "山口大学",
    "ehime-daigaku": "愛媛大学", "ryukyu": "琉球大学", "ochanomizu": "お茶の水女子大学",
    "nara-joshi": "奈良女子大学", "shiga-daigaku": "滋賀大学",
}
A = "<!-- d160:sched -->"
B = "<!-- /d160:sched -->"
JANU = '<a href="https://www.janu.jp/exam/" rel="noopener" target="_blank">国立大学協会の入試日程</a>'


def block(name: str) -> str:
    return f"""{A}<section id="nittei-2027"><h2>{name}を含む国公立大学の2027年度一般選抜の主な日程</h2>
<p>{JANU}（2026年12月31日に確認）では、2027年度の国公立大学の一般選抜の主な日程は次のとおりです。{name}の個別の試験日、試験科目、中期日程の有無は、{name}の学生募集要項で確かめてください。</p>
<div class="table-scroll"><table class="guide-table"><caption>2027年度 国公立大学の一般選抜の主な日程</caption><thead><tr><th scope="col">項目</th><th scope="col">前期日程</th><th scope="col">後期日程</th></tr></thead><tbody>
<tr><th scope="row">出願期間</th><td colspan="2">1月25日（月）〜2月3日（水）</td></tr>
<tr><th scope="row">試験</th><td>2月25日（木）から</td><td>3月12日（金）以降</td></tr>
<tr><th scope="row">合格発表</th><td>3月6日（土）〜10日（水）</td><td>3月20日（土）〜24日（水）</td></tr>
<tr><th scope="row">入学手続きの締切</th><td>3月15日（月）</td><td>3月27日（土）（第1次）</td></tr>
</tbody></table></div>
<p>共通テストの本試験は2027年1月16日（土）・17日（日）です。自己採点のあと、出願の締切まではおよそ2週間あります。</p>
</section>{B}
"""


def main() -> int:
    ap = argparse.ArgumentParser(); ap.add_argument("--check", action="store_true"); a = ap.parse_args()
    n = 0; miss = []
    for slug, name in UNIVS.items():
        p = PUB / "specialty" / slug / "index.html"
        raw = p.read_text(encoding="utf-8")
        if A in raw:
            continue
        i = raw.find('<section id="faq">')
        if i < 0:
            miss.append(slug); continue
        new = bump(raw[:i] + block(name) + raw[i:])
        n += 1
        if not a.check:
            p.write_text(new, encoding="utf-8")
    print(f"d160 univ_top_schedule: {'未適用' if a.check else '更新'} {n}ページ" + (f" 位置なし{miss}" if miss else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
