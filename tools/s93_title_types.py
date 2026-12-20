#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第93弾: 残る「◯◯に強い塾・黒田塾」型タイトルのうち主要44ページを4型
（対策型／参考書型／データ型／判断型）へ書き換える。

    python3 tools/s93_title_types.py            # 適用（冪等）
    python3 tools/s93_title_types.py --check    # 未適用なら exit 1

- 第92弾（tools/s92_title_types.py・27ページ）の続き。対象は残り90ページのうち、
  早慶の学部×科目（2027年度の配点・時間が本文にある16ページ）、
  看護医療・理工・人間科学・スポーツ科学・文化構想・国際教養・社会科学・
  小論文・金岡千広の主要ページ、日東駒専・大東亜帝国・成成明学獨國武の科目別ページ。
- 数値は各ページ本文の記載（2027年度要項ベースの配点・時間）と突合したものだけを
  題名に使う。本文にない数値は書かない。
- Muse r364 の勝負ページ（前方一致タイトル）と s8x/s9x 生成ページには触れない。
- 制約: 12〜42字、SERP表示幅66以内、H1に題名の3文字n-gramを含む、title_sim 0.71以上0件。
- 適用したページは更新日（meta last-modified・JSON-LD dateModified・可視の更新日）を
  TODAY にそろえる（build.py --check・deep #115 の三重一致を満たす）。
"""
from __future__ import annotations

import argparse
import html
import itertools
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-12-21"
TODAY_JP = "2026年12月21日"

# path: (new_title, type)
PLAN: dict[str, tuple[str, str]] = {
    # ---- データ型（2027年度の配点・時間を本文に掲載）: 早慶 学部×科目 16 ----
    "/specialty/keio-bungaku-shoronbun/": ("慶應文学部 小論文 90分100点と地歴60分の配点｜黒田塾", "データ型"),
    "/specialty/keio-hogaku-eigo/": ("慶應法学部 英語 2027年度 80分200点の配点｜黒田塾", "データ型"),
    "/specialty/keio-hogaku-shoronbun/": ("慶應法学部 小論文 60分100点の配点｜黒田塾", "データ型"),
    "/specialty/keio-keizai-eigo/": ("慶應経済学部 英語 100分200点｜A方式とB方式の配点｜黒田塾", "データ型"),
    "/specialty/keio-keizai-sugaku/": ("慶應経済学部 数学 100分200点｜A方式の配点と選択の目安｜黒田塾", "データ型"),
    "/specialty/keio-sfc-eigo/": ("慶應SFC 英語 120分200点の配点｜第1時限の選択と時間配分｜黒田塾", "データ型"),
    "/specialty/keio-sfc-shoronbun/": ("慶應SFC 小論文 120分200点｜読む・考える・書くの配分｜黒田塾", "データ型"),
    "/specialty/keio-shogaku-sugaku/": ("慶應商学部 数学 2027年度 70分100点 A方式の配点｜黒田塾", "データ型"),
    "/specialty/waseda-bungaku-kokugo/": ("早稲田文学部 国語 2027年度 90分75点の配点｜黒田塾", "データ型"),
    "/specialty/waseda-hogaku-kokugo/": ("早稲田法学部 国語 2027年度 90分50点の配点｜黒田塾", "データ型"),
    "/specialty/waseda-kokusai-kyoyo-eigo/": ("早稲田国際教養 英語 2027年度 90分80点の配点｜黒田塾", "データ型"),
    "/specialty/waseda-kyoiku-eigo/": ("早稲田教育学部 英語 2027年度 学科別の配点とC方式90分｜黒田塾", "データ型"),
    "/specialty/waseda-seikei-eigo/": ("早稲田政経 英語 2027年度 共通テスト25点換算｜黒田塾", "データ型"),
    "/specialty/waseda-seikei-sugaku/": ("早稲田政経 数学 2027年度 数学ⅠA25点換算の配点｜黒田塾", "データ型"),
    "/specialty/waseda-shogaku-eigo/": ("早稲田商学部 英語 2027年度 90分80点の配点｜黒田塾", "データ型"),
    "/specialty/waseda-shogaku-sugaku/": ("早稲田商学部 数学 2027年度 90分60点の配点｜黒田塾", "データ型"),
    # ---- データ型: 学部の主要ページ 5 ----
    "/specialty/keio-kango/": ("慶應看護医療学部 2027年度 英語300点の配点｜黒田塾", "データ型"),
    "/specialty/keio-rikou/": ("慶應理工学部 2027年度 理科200点・数学150点の配点｜黒田塾", "データ型"),
    "/specialty/waseda-ningen-kagaku/": ("早稲田人間科学部 2027年度 共通テスト60点と本学90点｜黒田塾", "データ型"),
    "/specialty/waseda-sports/": ("早稲田スポーツ科学部 2027年度 総合問題100点の配点｜黒田塾", "データ型"),
    "/specialty/waseda-kokusai-kyoyo/": ("早稲田国際教養学部の対策｜方式の確定と合計点の逆算｜黒田塾", "対策型"),
    # ---- 対策型 ----
    "/specialty/waseda-bunka-koso/": ("早稲田文化構想学部の対策｜国語の記述と合計点の逆算｜黒田塾", "対策型"),
    "/specialty/waseda-shakai-kagaku/": ("早稲田社会科学部の対策｜英語と国語の読解を軸に｜黒田塾", "対策型"),
    "/specialty/nitto-komasen-eigo/": ("日東駒専の英語対策｜出題傾向と年間計画の立て方｜黒田塾", "対策型"),
    "/specialty/nitto-komasen-seikei/": ("日東駒専の政治経済対策｜穴を潰す順番と年間計画｜黒田塾", "対策型"),
    "/specialty/daitoa-teikoku-eigo/": ("大東亜帝国の英語対策｜教科書レベルの土台を点に変える｜黒田塾", "対策型"),
    "/specialty/daitoa-teikoku-seikei/": ("大東亜帝国の政治経済対策｜基礎を固める順番｜黒田塾", "対策型"),
    "/specialty/daitoa-teikoku-sugaku/": ("大東亜帝国の数学対策｜取る問題の順番と時間配分｜黒田塾", "対策型"),
    "/specialty/seisei-meigaku-nihonshi/": ("成成明学獨國武の日本史対策｜標準問題の精度の上げ方｜黒田塾", "対策型"),
    "/specialty/seisei-meigaku-shoronbun/": ("成成明学獨國武の小論文対策｜大学・学部ごとの形式｜黒田塾", "対策型"),
    # ---- 参考書型（過去問・教材の使い方を本文に掲載） ----
    "/specialty/nitto-komasen-kokugo/": ("日東駒専の国語 過去問と教材の使い方｜黒田塾", "参考書型"),
    "/specialty/nitto-komasen-sekaishi/": ("日東駒専の世界史 過去問の回し方と教材｜黒田塾", "参考書型"),
    "/specialty/nitto-komasen-sugaku/": ("日東駒専の数学 過去問と教材の順番｜黒田塾", "参考書型"),
    "/specialty/daitoa-teikoku-nihonshi/": ("大東亜帝国の日本史 過去問と教材の回し方｜黒田塾", "参考書型"),
    "/specialty/daitoa-teikoku-shoronbun/": ("大東亜帝国の小論文 答案の作り方と教材｜黒田塾", "参考書型"),
    "/specialty/seisei-meigaku-seikei/": ("成成明学獨國武の政治経済 過去問と教材｜黒田塾", "参考書型"),
    "/specialty/seisei-meigaku-sugaku/": ("成成明学獨國武の数学 過去問の使い方と教材｜黒田塾", "参考書型"),
    # ---- 判断型（塾選び・必要かの判断材料） ----
    "/specialty/keio-shoronbun/": ("慶應の小論文は学部でどう違う？形式と配点｜黒田塾", "判断型"),
    "/specialty/kinoka-senko/": ("金岡千広の対策はどこから？4大学の配分の見方｜黒田塾", "判断型"),
    "/specialty/nitto-komasen-nihonshi/": ("日東駒専の日本史はいつから？年間計画の組み方｜黒田塾", "判断型"),
    "/specialty/nitto-komasen-shoronbun/": ("日東駒専の小論文は何から？対策の順番｜黒田塾", "判断型"),
    "/specialty/daitoa-teikoku-kokugo/": ("大東亜帝国の国語はどこから？基礎の順番｜黒田塾", "判断型"),
    "/specialty/daitoa-teikoku-sekaishi/": ("大東亜帝国の世界史は間に合う？年間計画の立て方｜黒田塾", "判断型"),
    "/specialty/seisei-meigaku-sekaishi/": ("成成明学獨國武の世界史はどこから？形式への対応｜黒田塾", "判断型"),
}

PROTECTED = {
    "/online-juku/todai/", "/online-juku/sokei/", "/online-juku/march/",
    "/specialty/kyotsu-test/", "/specialty/suisen/", "/online-juku/osusume/",
    "/daigaku-juken/", "/online-tutoring/",
}


def display_width(text: str) -> int:
    return sum(2 if ord(c) > 0x2E7F else 1 for c in text)


def toks(s: str) -> set[str]:
    s = re.sub(r"｜.*$", "", s)
    s = s.replace("黒田塾", "").replace("オンライン塾", "")
    s = re.sub(r"[\s（）()・、。｜|]", "", s)
    return {s[i:i + 2] for i in range(len(s) - 1)}


def title_of(p: Path) -> str:
    m = re.search(r"<title>(.*?)</title>", p.read_text(encoding="utf-8"), re.S)
    return html.unescape(m.group(1)) if m else ""


def check_limits(path: str, new: str) -> list[str]:
    errs = []
    p = PUBLIC / path.strip("/") / "index.html"
    h1m = re.search(r"<h1[^>]*>(.*?)</h1>", p.read_text(encoding="utf-8"), re.S)
    h1 = re.sub(r"<[^>]+>", "", h1m.group(1)) if h1m else ""
    if not (12 <= len(new) <= 42):
        errs.append(f"{path}: len {len(new)}")
    if display_width(new) > 66:
        errs.append(f"{path}: width {display_width(new)}")
    head = new.split("｜")[0]
    grams = {head[i:i + 3] for i in range(len(head) - 2)}
    if grams and not any(g in h1 for g in grams):
        errs.append(f"{path}: H1に題名の3-gramなし ({new} / {h1[:24]})")
    return errs


def title_sim_over71(titles: dict[str, str]) -> list[tuple[float, str, str]]:
    toksd = {u: toks(t) for u, t in titles.items()}
    out = []
    for (fa, ta), (fb, tb) in itertools.combinations(sorted(toksd.items()), 2):
        if not ta or not tb:
            continue
        j = len(ta & tb) / len(ta | tb)
        if j >= 0.71:
            out.append((j, fa, fb))
    return out


def apply_page(path: str, new: str) -> int:
    p = PUBLIC / path.strip("/") / "index.html"
    raw = p.read_text(encoding="utf-8")
    old = title_of(p)
    if old == new:
        return 0
    old_e = html.escape(old, quote=False)
    new_e = html.escape(new, quote=False)
    n = raw.count(old)
    raw = raw.replace(old, new).replace(old_e, new_e)
    p.write_text(raw, encoding="utf-8")
    return n


def bump_date(path: str) -> bool:
    """対象ページの更新日を3点（meta・dateModified・可視の更新日）そろえて TODAY にする。"""
    p = PUBLIC / path.strip("/") / "index.html"
    raw = p.read_text(encoding="utf-8")
    m = re.search(r'<meta[^>]*name="last-modified"[^>]*content="(\d{4}-\d{2}-\d{2})"'
                  r'|<meta[^>]*content="(\d{4}-\d{2}-\d{2})"[^>]*name="last-modified"', raw)
    if not m:
        return False
    old = m.group(1) or m.group(2)
    if old == TODAY:
        return False
    raw = raw.replace(f'content="{old}" name="last-modified"', f'content="{TODAY}" name="last-modified"')
    raw = raw.replace(f'"dateModified":"{old}"', f'"dateModified":"{TODAY}"')
    raw = raw.replace(f'"dateModified": "{old}"', f'"dateModified": "{TODAY}"')
    raw = raw.replace(f'更新日：<time datetime="{old}">', f'更新日：<time datetime="{TODAY}">')
    raw = raw.replace(f'更新日： <time datetime="{old}">', f'更新日： <time datetime="{TODAY}">')
    # 可視の日付表記（更新日の<time>内）を差し替え
    def _jp(mo: re.Match) -> str:
        chk = mo.group(0)
        if f'datetime="{TODAY}"' in chk:
            return re.sub(r">\d{4}年\d{1,2}月\d{1,2}日<", f">{TODAY_JP}<", chk)
        return chk
    raw = re.sub(r'<time datetime="\d{4}-\d{2}-\d{2}">\d{4}年\d{1,2}月\d{1,2}日</time>', _jp, raw)
    p.write_text(raw, encoding="utf-8")
    return True


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    errs: list[str] = []
    for path, (new, _typ) in PLAN.items():
        if path in PROTECTED:
            errs.append(f"{path}: protected")
            continue
        p = PUBLIC / path.strip("/") / "index.html"
        if not p.is_file():
            errs.append(f"{path}: missing")
            continue
        errs += check_limits(path, new)

    if args.check:
        todo = [path for path, (new, _t) in PLAN.items()
                if title_of(PUBLIC / path.strip("/") / "index.html") != new]
        if todo or errs:
            print(f"s93_title_types: 未適用 {len(todo)}ページ / 制約エラー {len(errs)}件")
            for e in errs:
                print("  ", e)
            for t in todo[:10]:
                print("  todo:", t)
            return 1
        print("s93_title_types: PASS")
        return 0

    if errs:
        print("制約エラー:")
        print("\n".join(errs))
        return 1

    all_titles = {}
    for p in PUBLIC.rglob("index.html"):
        all_titles["/" + str(p.relative_to(PUBLIC)).replace("index.html", "")] = title_of(p)
    before = title_sim_over71(all_titles)
    changed = 0
    bumped = 0
    for path, (new, _typ) in PLAN.items():
        n = apply_page(path, new)
        changed += n
        if n and bump_date(path):
            bumped += 1
    all_titles = {}
    for p in PUBLIC.rglob("index.html"):
        all_titles["/" + str(p.relative_to(PUBLIC)).replace("index.html", "")] = title_of(p)
    after = title_sim_over71(all_titles)
    counts: dict[str, int] = {}
    for _p, (_n, typ) in PLAN.items():
        counts[typ] = counts.get(typ, 0) + 1
    print(f"s93_title_types: {len(PLAN)}ページ適用（{counts}） / 置換 {changed}箇所 / 更新日 {bumped}ページ / "
          f"title_sim0.71: {len(before)}→{len(after)}")
    for j, a, b in after[:10]:
        print(f"  {j:.2f} {a} <-> {b}")
    return 0 if not after else 1


if __name__ == "__main__":
    sys.exit(main())
