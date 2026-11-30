#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第58弾: AIO強化（Answer Island・対応科目表記・AIクローラの確認）。

    python3 tools/s58_aio.py            # 反映
    python3 tools/s58_aio.py --check    # 書き込まずに点検だけ

1) Answer Island（各H2直下の40〜60字の結論言い切り）
   主要な推薦ピラー `/specialty/suisen/` と `/specialty/sogogata/` の本文H2に、
   `<p class="s58-island">` を1つずつ置く。CTA・記事一覧・ナビゲーションの
   H2には置かない（答えを書く節ではないため）。何度実行しても同じ結果になる。

2) 対応科目の表記ゆれ
   地域・駅ページの「英語・数学・国語・社会・小論文が担当科目です。理科は
   指導対象外です。」は、公開中の /pricing/ と facts.json の
   「理科は中学受験・高校受験・共通テストのレベルまで」と食い違う。
   事実に合わせて書き換え、生成元（generate_region_pages_r24.py）も直す。
   公開中の /pricing/ の文言自体は正しいため、変更しない。

3) robots.txt / llms.txt
   GPTBot・OAI-SearchBot・ClaudeBot・PerplexityBot・Google-Extended の許可を
   確認し、llms.txt に新設ページが載っているかを点検する（書き込みはbuild.py）。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

BOTS = ["GPTBot", "OAI-SearchBot", "ClaudeBot", "PerplexityBot", "Google-Extended"]

SUBJECT_FIXES = [
    ("英語・数学・国語・社会・小論文が担当科目です。理科は指導対象外です。",
     "英語・数学・国語・社会・小論文・面接を担当します。理科は中学受験・高校受験・"
     "共通テストのレベルまでで、大学二次試験レベルは指導対象外です。"),
    ("英語・数学・国語・社会が担当科目です。理科は指導対象外です。",
     "英語・数学・国語・社会を担当します。理科は共通テストのレベルまでで、"
     "大学二次試験レベルは指導対象外です。"),
]

GENERATOR_FIXES = [
    ("決めます。英語・数学・国語・社会・小論文が担当科目です。理科は指導対象外です。</p></article>",
     "決めます。英語・数学・国語・社会・小論文・面接を担当します。理科は中学受験・"
     "高校受験・共通テストのレベルまでで、大学二次試験レベルは指導対象外です。</p></article>"),
]

# ピラーの本文H2 → Answer Island（40〜60字）
PILLAR_ISLANDS = {
    "/specialty/suisen/": {
        "学校推薦型選抜を目指す受験生の課題":
            "推薦の課題は、評定を守ることと、秋の選考対策を同じ学期に並べることの2点に絞られます。",
        "黒田塾の学校推薦型対策は、評定と選考の両軸で組み立てる":
            "黒田塾は、定期テストの計画と、書類・小論文・面接の仕上げを2本の軸で担当します。",
        "指定校制と公募制の違いと、出願資格の確認":
            "指定校制は校内選考が入口、公募制は大学の出願資格が入口で、準備の順番が違います。",
        "推薦と一般選抜は、どこまで併願できるか":
            "推薦と一般選抜の併願は方式で決まります。専願の方式は、合格後の手続まで決めておきます。",
        "対策の進め方":
            "対策は診断、計画、形式への仕上げの3段階で進め、各段階の終了条件を先に決めます。",
        "予備校・学校の勉強とどうつなぐか":
            "学校の授業と定期テストは評定を決める場なので、塾はその代替ではなく補完になります。",
        "料金について":
            "料金は通常の5プランと同じで、月額・税込・月4セット。地域で変わることはありません。",
        "小論文・書類の添削だけを、単発で試す":
            "添削だけなら1答案3,000円から試せます。継続の前に、1通で相性を確かめられます。",
        "学校推薦型対策についてよくある質問":
            "指定校と公募制の違い、評定の計算、併願の可否について、質問ごとに短く答えています。",
    },
    "/specialty/sogogata/": {
        "総合型選抜を目指す受験生の課題":
            "総合型の課題は、活動の棚卸しと、大学で学ぶ理由の言語化を早い時期に始めることです。",
        "黒田塾の総合型選抜対策は、一貫した軸作りから組み立てる":
            "黒田塾は、経験の棚卸しから軸を作り、書類・小論文・面接を同じ軸で通していきます。",
        "選考の形式と、募集要項で先に確認する4点":
            "総合型は書類・小論文・面接の組み合わせが大学ごとに違うため、要項で4点を先に確認します。",
        "総合型と一般選抜は、どう両立させるか":
            "総合型と一般選抜は9月から2月まで並びます。国公立は入学手続の順番まで決めます。",
        "対策の進め方":
            "対策は診断、軸作り、書類と面接の仕上げの3段階で進め、各段階の終了条件を決めます。",
        "予備校・学校の勉強とどうつなぐか":
            "学校の探究活動や部活動は総合型の材料そのもので、塾はその言語化の部分を担当します。",
        "料金について":
            "料金は通常の5プランと同じで、月額・税込・月4セット。地域で変わらない設定です。",
        "志望理由書1本から、添削を試す":
            "志望理由書は下書き1本から添削できます。1答案3,000円で相性を確かめられます。",
        "総合型選抜対策についてよくある質問":
            "実績の有無、書類の書き方、併願の可否について、よくある質問ごとに短く答えています。",
    },
}


def island(text: str) -> str:
    n = len(text)
    assert 40 <= n <= 60, (n, text)
    return f'<p class="s58-island">{text}</p>'


def insert_islands(html: str, mapping: dict[str, str]) -> tuple[str, list[str]]:
    """H2直下に Island を置く。既にあれば触らない。"""
    done = []
    for title, text in mapping.items():
        pat = re.compile(r"(<h2[^>]*>)" + re.escape(title) + r"(</h2>)")
        m = pat.search(html)
        if not m:
            raise SystemExit(f"H2 not found: {title}")
        tail = html[m.end():m.end() + 80]
        if 'class="s58-island"' in tail:
            continue
        html = html[:m.end()] + island(text) + html[m.end():]
        done.append(title)
    return html, done


def run_islands(check: bool) -> list[str]:
    notes = []
    for url, mapping in PILLAR_ISLANDS.items():
        p = PUBLIC / url.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        head, sep, rest = raw.partition("<main")
        new_main, done = insert_islands(sep + rest, mapping)
        new = head + new_main
        notes.append(f"{url}: Island {len(done)}件" + ("（check）" if check else ""))
        if not check and new != raw:
            p.write_text(new, encoding="utf-8")
    return notes


def run_subject_fix(check: bool) -> list[str]:
    notes = []
    for old, new in SUBJECT_FIXES:
        hits = []
        for f in sorted(PUBLIC.rglob("*.html")):
            s = f.read_text(encoding="utf-8")
            if old in s:
                hits.append(f)
                if not check:
                    f.write_text(s.replace(old, new), encoding="utf-8")
        notes.append(f"「{old[:12]}…」: {len(hits)}ページ" + ("（check）" if check else "を修正"))
    for old, new in GENERATOR_FIXES:
        g = ROOT / "tools" / "generate_region_pages_r24.py"
        s = g.read_text(encoding="utf-8")
        if old in s:
            if not check:
                g.write_text(s.replace(old, new), encoding="utf-8")
            notes.append("生成元 generate_region_pages_r24.py も修正" + ("（check）" if check else ""))
    return notes


LEAD = "大学二次試験レベルの理科は指導対象外です"


def run_subject_fix_secondary(check: bool) -> list[str]:
    """「理科は指導対象外です」を、二次レベルの限定つきに直す（全HTML）。"""
    needle = "理科は指導対象外です"
    hits = []
    for f in sorted(PUBLIC.rglob("*.html")):
        s = f.read_text(encoding="utf-8")
        out = []
        i = 0
        changed = False
        while True:
            j = s.find(needle, i)
            if j < 0:
                out.append(s[i:])
                break
            before = s[max(0, j - 12):j]
            out.append(s[i:j])
            if "大学二次試験レベル" in before or "二次レベル" in before:
                out.append(needle)
            else:
                out.append(LEAD)
                changed = True
            i = j + len(needle)
        if changed:
            hits.append(f)
            if not check:
                f.write_text("".join(out), encoding="utf-8")
    return [f"「理科は指導対象外です」の限定つき修正: {len(hits)}ページ"
            + ("（check）" if check else "")]


def check_bots() -> list[str]:
    robots = (PUBLIC / "robots.txt").read_text(encoding="utf-8")
    notes = []
    for bot in BOTS:
        ok = re.search(rf"User-agent: {re.escape(bot)}\s*\nAllow: /", robots)
        notes.append(f"robots.txt {bot}: " + ("許可" if ok else "未許可"))
    llms = PUBLIC / "llms.txt"
    text = llms.read_text(encoding="utf-8") if llms.is_file() else ""
    for slug in ("/suisen/", "/suisen/waseda/", "/suisen/tsukuba/"):
        notes.append(f"llms.txt {slug}: " + ("あり" if slug in text else "なし"))
    return notes


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    for notes in (run_subject_fix(args.check), run_subject_fix_secondary(args.check),
                  run_islands(args.check), check_bots()):
        for n in notes:
            print(n)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
