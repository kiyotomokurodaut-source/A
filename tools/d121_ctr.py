#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""d121（2026-12-06）: 表示は多いのにクリックが少ないページと、未登録の用語集を直す。

    python3 tools/d121_ctr.py           # 適用（何度実行しても同じ結果）
    python3 tools/d121_ctr.py --check   # 適用が残っていれば 1 を返す（書き込みなし）

根拠（Search Console・過去3か月・2026-12-06 確認）:
- 表示回数の多い学習ガイド・用語集の多くが平均5〜10位にあるのに、クリック率が0〜1%台。
  題名に、検索語と本文の中身（表・手順）を合わせて書き直す。数値の追加はしない。
- 用語集19本が「クロール済み - インデックス未登録」。本文が短く、どの用語集も同じ型だった。
  r133 が加筆した11本を除き、一般に確かめられる事実と本人が確かめる手順の節を足す（tools/d121_terms_data.py）。
- 不登校・発達障害・塾なしのページへの導線が、全ページのフッターになかった。
  「あと一歩」の大学別ページ（日東駒専・ICU・獨協・明治・慶應法）への導線も足す。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import d114_fix as D  # noqa: E402
from d121_terms_data import TERMS  # noqa: E402

D.TODAY = "2026-12-06"
D.TODAY_JA = "2026年12月6日"

TITLES: dict[str, str] = {
    "study-guides/kyotsu-kokugo": "共通テスト国語の時間配分【大問別の目安表】90分の解く順｜黒田塾",
    "study-guides/kyotsu-math-1a": "共通テスト数学ⅠAの時間配分【70分の目安表】撤退ラインつき｜黒田塾",
    "study-guides/winter-chugakusei": "中学生の冬休みの勉強法｜中1・中2・中3の優先順位｜黒田塾",
    "study-guides/naishin-tarinai": "内申点が足りない高校受験｜当日点で逆転できるかの測り方｜黒田塾",
    "study-guides/todai-ashikiri": "東大の足切り（第一段階選抜）とは｜目安の見方と出願判断｜黒田塾",
    "study-guides/kyotsu-rika": "共通テスト理科の時間配分と平均点｜物理・化学・生物・基礎｜黒田塾",
    "study-guides/kyotsu-math-time": "共通テスト数学の時間配分【早見表】ⅠA・ⅡBC各70分｜黒田塾",
    "specialty/kyutei": "旧帝大対策の塾｜7大学の二次試験・配点の違いと確認手順｜黒田塾",
    "study-guides/kyotsu-english-time": "共通テスト英語の時間配分｜80分の大問別目安と足りない原因｜黒田塾",
    "study-guides/march-exam-subjects": "MARCHの受験科目【表】学部・方式で変わる科目と数学の可否｜黒田塾",
    "study-guides/hyotei-heikin": "評定平均の計算方法（式と手順）｜足りない時の3つの選択肢｜黒田塾",
    "study-guides/math-vector": "ベクトルが苦手な人の克服法｜成分・内積・位置ベクトルの順｜黒田塾",
    "terms/kobosei-suisen": "公募制推薦とは？指定校推薦との違いと出願条件の見方｜黒田塾",
    "study-guides/parents-mock-exam-bad-result": "模試の結果が悪いときの親の関わり方｜やってはいけないこと｜黒田塾",
    "terms/hoketsu-gokaku": "補欠合格とは？繰り上げまでの流れと待つ間にやること｜黒田塾",
    "specialty/icu": "ICU対策の塾｜英語と小論文を軸にした個別指導｜黒田塾",
    "specialty/hongo-sanchome": "本郷三丁目の個別指導｜東大卒講師のオンライン大学受験｜黒田塾",
    "specialty/nitto-komasen": "日東駒専の塾｜おすすめの選び方と比較する5つの基準｜黒田塾",
}

# 用語集の未登録ページで「とは」の検索に合わせる題名（本文の定義と一致するもの）
TERM_TITLES: dict[str, str] = {
    "terms/futoko": "不登校とは？定義と、高校・大学への進学の道筋｜黒田塾",
    "terms/shibou-riyusho": "志望理由書とは？評価される点と下書きの作り方｜黒田塾",
    "terms/ao-nyushi": "AO入試とは？総合型選抜への名称変更と違い｜黒田塾",
    "terms/teijisei-koko": "定時制高校とは？通信制との違いと大学進学｜黒田塾",
}

# r133（同日・別作業）が題名を書き換えたページと、sec-6 を足した用語集11本は触らない。
R133_TERMS = {
    "sengan", "koto-shimon", "naishin-ten", "chosasho", "sogogata-senbatsu", "shiteiko-suisen",
    "gakko-suisen-gata", "tanisei", "shutsugan-yoken", "futoko", "ten-nyugaku",
}

TERMS_MARK = "<!-- d121:terms -->"
TERMS_ANCHOR = "<!-- r27:cro-mid:start -->"

FOOT_MARK = "<!-- d121:footer -->"
FOOT_END = "<!-- /d121:footer -->"
FOOT_GROUPS: list[tuple[str, list[tuple[str, str]]]] = [
    ("状況から探す", [
        ("/futoko/", "不登校の子の個別指導"),
        ("/hattatsu/", "発達障害・グレーゾーンの学習支援"),
        ("/daigaku-juken/juku-nashi/", "塾なしで大学受験"),
        ("/chugaku-juken/juku-nashi/", "塾なしで中学受験"),
        ("/specialty/tsushin-kou/", "通信制高校からの大学受験"),
        ("/nagare/", "黒田塾の進め方"),
    ]),
    ("ほかの大学の対策", [
        ("/specialty/nitto-komasen/", "日東駒専の塾"),
        ("/specialty/icu/", "ICU対策"),
        ("/specialty/dokkyo/", "獨協大学対策"),
        ("/specialty/meiji/", "明治大学対策"),
        ("/specialty/keio-hogaku/", "慶應法学部対策"),
    ]),
]

GENERATORS = sorted((ROOT / "tools").glob("*.py"))


def retitle(w: D.W, table: dict[str, str]) -> dict[str, str]:
    done: dict[str, str] = {}
    for rel, new_t in table.items():
        assert 12 <= len(new_t) <= 40, (rel, len(new_t))
        f = D.page(rel)
        if not f.exists():
            print(f"  （ページなし）{rel}")
            continue
        raw = w.read(f)
        old = D.title_of(raw)
        if old != new_t:
            done[old] = new_t
            w.put(f, D.bump(D.replace_title(raw, old, new_t)), "題名")
    return done


def fix_titles(w: D.W) -> None:
    changed = retitle(w, TITLES)
    changed.update(retitle(w, TERM_TITLES))
    for f in GENERATORS:
        if f.name.startswith("d121_"):
            continue
        raw = w.read(f)
        new = raw
        for old, nt in changed.items():
            new = new.replace(f'"{old}"', f'"{nt}"').replace(f"'{old}'", f"'{nt}'")
            new = new.replace(f"<title>{old}</title>", f"<title>{nt}</title>")
        if new != raw:
            w.put(f, new, "題名（生成元）")


def fix_terms(w: D.W) -> None:
    for slug, (h2, body) in TERMS.items():
        if slug in R133_TERMS:
            continue
        f = D.page(f"terms/{slug}")
        raw = w.read(f)
        block = (f'{TERMS_MARK}<section id="d121-steps"><h2>{h2}</h2>{body}</section>'
                 f'<!-- /d121:terms -->\n')
        if TERMS_MARK in raw:
            new = re.sub(r"<!-- d121:terms -->.*?<!-- /d121:terms -->\n", lambda m: block, raw, flags=re.S)
        else:
            if raw.count(TERMS_ANCHOR) != 1:
                print(f"  （差し込み位置なし）{slug}")
                continue
            new = raw.replace(TERMS_ANCHOR, block + TERMS_ANCHOR, 1)
        if new != raw:
            w.put(f, D.bump(new), "用語集の手順の節")


def footer_block(raw_footer: str) -> str:
    parts: list[str] = []
    for head, links in FOOT_GROUPS:
        items = [(h, t) for h, t in links if f'href="{h}"' not in raw_footer]
        if not items:
            continue
        a = "".join(f'<a href="{h}">{t}</a>' for h, t in items)
        parts.append(f'<p class="footer-group"><strong>{head}</strong></p>'
                     f'<nav aria-label="{head}" class="footer-links">{a}</nav>')
    return f"{FOOT_MARK}{''.join(parts)}{FOOT_END}" if parts else ""


def fix_footer(w: D.W) -> None:
    for f in sorted(PUBLIC.rglob("*.html")):
        raw = w.read(f)
        i = raw.rfind("<footer")
        j = raw.rfind("</footer>")
        if i < 0 or j < i:
            continue
        foot = raw[i:j]
        clean = re.sub(r"<!-- d121:footer -->.*?<!-- /d121:footer -->", "", foot, flags=re.S)
        block = footer_block(clean)
        if not block:
            new_foot = clean
        else:
            k = clean.find("<p>黒田塾｜講師：")
            if k < 0:
                k = clean.find('<nav class="footer-nav legal-nav"')
            if k < 0:
                continue
            new_foot = clean[:k] + block + clean[k:]
        if new_foot != foot:
            w.put(f, raw[:i] + new_foot + raw[j:], "フッターの導線")  # 導線だけなので更新日は動かさない


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    w = D.W(a.check)
    for step in (fix_titles, fix_terms, fix_footer):
        step(w)
        if not a.check:
            for p, s in w.changed.items():
                p.write_text(s, encoding="utf-8")
            w.changed.clear()
    print(f"d121 ctr: {'未適用 ' + str(len(w.changed)) + '件' if a.check else '完了'}")
    return 1 if a.check and w.changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
