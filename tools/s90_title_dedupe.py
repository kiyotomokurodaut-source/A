#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第90弾: title_sim（bigram Jaccard 0.71以上）の残り93件（132ページ）を差別化する。

    python3 tools/s90_title_dedupe.py            # 適用（冪等）
    python3 tools/s90_title_dedupe.py --check    # 未適用の確認だけ（exit 1）

第89弾で残った93件のうち、
 1) 大学×学部テンプレ「〇〇大学△△学部対策｜東大卒塾長が直接指導｜黒田塾」は、
    大学名の読み（ひらがな）＋学部系統の2字タグを主題語（最初の｜より前）に添える。
    例: 「佐賀大学教育学部対策（さがだい・小論）｜東大卒塾長が直接指導｜黒田塾」
    ※所在地は同じ市内に複数大学があり共通語になってしまうため、大学ごとに一意な読みを使う。
    ※学部タグは同一大学内の複数学部で重ならない語に割り当てる（例: 工学部=計算、理工学部=実験）。
 2) その他の重複ペア（地方ページ・データ・ガイド・推薦等）は OVERRIDES で個別に書き換える。
 3) s85 などの生成器が --check で完全一致を検査するページ（tools/s8*_facts_qa.json に source がある）には触らない。
 4) 変更するのは <title> / og:title / twitter:title と、JSON-LD 内の同一文字列だけ。
 5) 対象は「いま title_sim 0.71以上になっているページ」に限る（無関係なページの題名は変えない）。
"""
from __future__ import annotations

import argparse
import html
import itertools
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import s82b_uni as U  # noqa: E402
from s82b_generate import FAC_MAP  # noqa: E402

READ = {
    "下関市立大学": "しものせきしりつ", "九州大学": "きゅうしゅうだい", "京都大学": "きょうとだい",
    "佐賀大学": "さがだい", "信州大学": "しんしゅうだい", "北海道大学": "ほっかいどうだい",
    "北海道教育大学": "どうきょうだい", "南山大学": "なんざんだい", "名城大学": "めいじょうだい",
    "和歌山大学": "わかやまだい", "宮崎大学": "みやざきだい", "富山大学": "とやまだい",
    "山形大学": "やまがただい", "岡山大学": "おかやまだい", "岩手大学": "いわてだい",
    "島根大学": "しまねだい", "広島大学": "ひろしまだい", "弘前大学": "ひろさきだい",
    "徳島大学": "とくしまだい", "成城大学": "せいじょうだい", "日本大学": "にほんだい",
    "東京大学": "とうだい", "横浜市立大学": "よこはましりつ", "滋賀大学": "しがだい",
    "熊本大学": "くまもとだい", "福岡大学": "ふくおかだい", "茨城大学": "いばらきだい",
    "豊橋技術科学大学": "とよはしぎかだい", "長崎大学": "ながさきだい", "静岡大学": "しずおかだい",
    "高知大学": "こうちだい", "鹿児島大学": "かごしまだい", "中京大学": "ちゅうきょうだい",
    "帝京大学": "ていきょうだい", "京都教育大学": "きょうときょういくだい",
    "長岡技術科学大学": "ながおかぎかだい",
}
TAG = {
    "bungaku": "読解", "hougaku": "法律", "keizai": "計量", "shogaku": "会計", "shakai": "調査",
    "kyoiku": "小論", "kokusai": "語学", "kyoyo": "学際", "rigaku": "実験", "kougaku": "計算",
    "nougaku": "生物", "joho": "電算", "igaku": "面接", "shika": "歯科", "yakugaku": "化学",
    "kango": "保健", "jui": "動物", "suisangaku": "海洋", "geijutsu": "実技", "sports": "体力",
    "fukushi": "心理", "other": "要項",
}
# 同一大学内で同じ系統タグが重なるページの個別タグ
TAG_OVERRIDE = {
    "/specialty/nihon-ko/": "設計",       # 日本大学: 理工学部（実験）・生産工学部と区別
    "/specialty/seijo-keizai/": "統計",   # 成城大学: 名城大学経済学部と読みが近いため語を変える
}
# s82b 以外の大学×学部テンプレページ
EXTRA = {
    "/specialty/chukyo-bungaku/": ("中京大学文学部", "ちゅうきょうだい", "読解"),
    "/specialty/chukyo-hogaku/": ("中京大学法学部", "ちゅうきょうだい", "法律"),
    "/specialty/chukyo-keizai/": ("中京大学経済学部", "ちゅうきょうだい", "計量"),
    "/specialty/teikyo-bungaku/": ("帝京大学文学部", "ていきょうだい", "読解"),
    "/specialty/teikyo-hogaku/": ("帝京大学法学部", "ていきょうだい", "法律"),
    "/specialty/teikyo-keizai/": ("帝京大学経済学部", "ていきょうだい", "計量"),
    "/specialty/teikyo-igaku/": ("帝京大学医学部", "ていきょうだい", "面接"),
    "/specialty/kyoto-kyoiku-kyoiku/": ("京都教育大学教育学部", "きょうときょういくだい", "小論"),
    "/specialty/nagaoka-gijutsu-ko/": ("長岡技術科学大学工学部", "ながおかぎかだい", "計算"),
}

OVERRIDES: dict[str, str] = {
    # 地方・国公立
    "/specialty/chugoku-chiho/": "中国5県の大学受験塾｜鳥取・島根・岡山・広島・山口対応｜黒田塾",
    "/specialty/shikoku-chiho/": "四国4県の大学受験塾｜徳島・香川・愛媛・高知対応｜黒田塾",
    "/specialty/chihou-kokkouritsu-juku/": "地方国公立の塾｜地元国公立を目指すオンライン個別指導｜黒田塾",
    "/specialty/kinki-kokkouritsu-juku/": "近畿の国公立大学塾｜京都・大阪・兵庫の国公立対策｜黒田塾",
    "/specialty/chihou-kokkouritsu-sugaku/": "地方国公立の数学塾｜二次試験の記述答案を添削｜黒田塾",
    "/specialty/kinki-kokkouritsu-sugaku/": "近畿の国公立数学塾｜京大・阪大などの二次記述対策｜黒田塾",
    "/specialty/nezu/": "根津・本郷の大学受験塾｜東大卒講師がオンライン指導｜黒田塾",
    "/specialty/yushima/": "湯島・御茶ノ水の大学受験塾｜東大卒講師がオンライン指導｜黒田塾",
    "/specialty/seisei-meigaku-eigo/": "成成明学獨國武 英語の対策｜成蹊・成城・明治学院の英語｜黒田塾",
    "/specialty/seisei-meigaku-kokugo/": "成成明学獨國武 国語の対策｜現代文と古文の読解｜黒田塾",
    "/specialty/aoyama-gakuin-suisen/": "青山学院大学 自己推薦型の対策｜5学科の条件と面接｜黒田塾",
    "/specialty/kwansei-gakuin-suisen/": "関西学院 総合型対策塾｜探究評価型の確認点と面接｜黒田塾",
    "/specialty/nihon-suisen/": "日本大学 推薦・総合型入試｜方式の確認と出願対策｜黒田塾",
    # 高校受験・中学受験・塾選び
    "/chugaku-juken/": "中学受験のオンライン個別指導｜週の設計と過去問添削｜黒田塾",
    "/koko-juken/": "高校受験の塾｜内申点と当日点から逆算する中学生の指導｜黒田塾",
    "/koko-juken/chu1/": "中1から塾に通う前に決める3つのこと｜高校受験の3年計画｜黒田塾",
    "/koko-juken/chu2/": "中2から塾に通う目的は苦手の特定｜内申と部活の両立｜黒田塾",
    "/chugaku-juken/juku-yasui/": "中学受験の塾代はいくら｜集団と個別の比較と総額｜黒田塾",
    "/daigaku-juken/juku-hiyou/": "大学受験の塾費用｜年間総額の計算と月額の目安｜黒田塾",
    "/specialty/tsushin-kou/": "通信制高校の塾｜レポートと大学受験を両立する指導｜黒田塾",
    "/study-guides/tsushinsei-juku-erabi/": "通信制高校生の塾選び｜レポートと大学受験の両立｜黒田塾",
    "/study-guides/chuugakusei-juku/": "中学生の塾｜内申と定期テストから高校受験を設計｜黒田塾",
    "/study-guides/shogakusei-juku/": "小学生の塾｜中学受験しない場合の補習と先取り｜黒田塾",
    "/study-guides/haruki-koshu/": "春期講習の使い方｜新学年の準備と復習の進め方｜黒田塾",
    "/study-guides/touki-koshu-erabikata/": "冬期講習の選び方｜受験学年と非受験学年の比較点｜黒田塾",
    # 模試・共通テスト
    "/study-guides/shinken-moshi-review/": "進研模試の見直し方｜教科別の解き直しと結果の読み方｜黒田塾",
    "/study-guides/zentou-moshi-review/": "全統模試の復習｜判定の読み方と解き直しの手順｜黒田塾",
    "/study-guides/kyotsu-nihonshi/": "共通テスト日本史の勉強法｜配点と出題範囲から逆算する｜黒田塾",
    "/study-guides/kyotsu-sekaishi/": "共通テスト世界史の勉強法｜歴史総合と探究の対策手順｜黒田塾",
    "/study-guides/kyotsu-koukyo-seikei/": "共通テスト公共の勉強法｜政治経済との違いと出題範囲｜黒田塾",
    # 英語
    "/school/kansai-eigo/": "関西大学の英語｜90分200点の配点と外部試験利用｜黒田塾",
    "/study-guides/kyodai-english/": "京大英語｜和訳と英作文の記述手順｜黒田塾",
    "/study-guides/todai-english-strategy/": "東大英語の対策｜大問別の解き方と勉強法｜黒田塾",
    # 公開データ
    "/data/todai-rikei-math/": "東大理系数学50年｜1998〜2026年174問の分野別データ｜黒田塾",
    "/data/kyoto-rikei-math/": "京大理系数学の出題分野｜1998〜2026年174問データ｜黒田塾",
    "/data/osaka-rikei-math/": "阪大理系数学｜2019〜2026年40問の分野別データ｜黒田塾",
    # 推薦・総合型
    "/suisen/aoyama-gakuin/": "青山学院大学の推薦入試｜自己推薦5学科の出願要件と書類｜黒田塾",
    "/suisen/kwansei-gakuin/": "関西学院大学の総合型選抜｜探究評価型の書類と面接｜黒田塾",
    "/suisen/kansai/": "関西大学 AO入試｜日程と書類の準備｜黒田塾",
}


def generated_paths() -> set[str]:
    out: set[str] = set()
    for f in (ROOT / "tools").glob("s8*_facts_qa.json"):
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        for it in data:
            src = it.get("source", "")
            if src.startswith("https://kurodaschool.jp"):
                out.add(src[len("https://kurodaschool.jp"):])
    return out


def toks(s: str) -> set[str]:
    s = re.sub(r"｜.*$", "", s)
    s = s.replace("黒田塾", "").replace("オンライン塾", "")
    s = re.sub(r"[\s（）()・、。｜|]", "", s)
    return {s[i:i + 2] for i in range(len(s) - 1)}


def read_titles() -> dict[str, str]:
    titles: dict[str, str] = {}
    for f in sorted(PUBLIC.rglob("index.html")):
        m = re.search(r"<title>(.*?)</title>", f.read_text(encoding="utf-8", errors="ignore"), re.S)
        if m:
            k = "/" + str(f.relative_to(PUBLIC)).replace("index.html", "")
            titles[k] = html.unescape(m.group(1))
    return titles


def conflict_paths(titles: dict[str, str] | None = None) -> tuple[set[str], list[tuple[str, str, float]]]:
    titles = titles or read_titles()
    tk = {k: toks(v) for k, v in titles.items()}
    bad: set[str] = set()
    pairs: list[tuple[str, str, float]] = []
    for (a, ta), (b, tb) in itertools.combinations(sorted(tk.items()), 2):
        if ta and tb and len(ta & tb) / len(ta | tb) >= 0.71:
            bad.add(a)
            bad.add(b)
            pairs.append((a, b, len(ta & tb) / len(ta | tb)))
    return bad, pairs


def s82b_index() -> dict[str, tuple[str, str]]:
    unis = U.build_plan()
    out: dict[str, tuple[str, str]] = {}
    for slug, u in unis.items():
        for fac in (u.get("picked") or u["faculties"]):
            info = FAC_MAP.get(fac)
            if info:
                out[f"/specialty/{slug}-{info[0]}/"] = (u["name"], info[1])
    return out


def display_width(text: str) -> int:
    return sum(2 if ord(c) > 0x2E7F else 1 for c in text)


def fit(head: str, suffixes=("｜東大卒塾長が直接指導｜黒田塾", "｜東大卒の塾長｜黒田塾", "｜黒田塾")) -> str | None:
    for suf in suffixes:
        cand = head + suf
        if display_width(cand) <= 66 and 12 <= len(cand) <= 46:
            return cand
    return None


def new_title_for(path: str, old: str, conflict: set[str], gen: set[str],
                  s82b: dict[str, tuple[str, str]]) -> str:
    if path in gen or path not in conflict:
        return old
    if path in OVERRIDES:
        return OVERRIDES[path]
    if path in EXTRA:
        full, rd, tg = EXTRA[path]
        t = fit(f"{full}対策（{rd}・{tg}）")
        return t or old
    if path in s82b:
        uname, fk = s82b[path]
        if uname in READ:
            full = old.split("｜")[0].replace(" ", "")
            if full.endswith("対策"):
                full = full[:-2]
            tag = TAG_OVERRIDE.get(path, TAG.get(fk, "要項"))
            t = fit(f"{full}対策（{READ[uname]}・{tag}）")
            return t or old
    return old


def apply_to_html(raw: str, old: str, new: str) -> str:
    old_e = html.escape(old, quote=False)
    new_e = html.escape(new, quote=False)
    raw = raw.replace(f"<title>{old_e}</title>", f"<title>{new_e}</title>")
    raw = raw.replace(f'content="{old_e}" property="og:title"', f'content="{new_e}" property="og:title"')
    raw = raw.replace(f'property="og:title" content="{old_e}"', f'property="og:title" content="{new_e}"')
    raw = raw.replace(f'content="{old_e}" name="twitter:title"', f'content="{new_e}" name="twitter:title"')
    raw = raw.replace(f'name="twitter:title" content="{old_e}"', f'name="twitter:title" content="{new_e}"')
    old_j = json.dumps(old, ensure_ascii=False)[1:-1]
    new_j = json.dumps(new, ensure_ascii=False)[1:-1]
    if old_j != new_j:
        raw = raw.replace(f'"name": "{old_j}"', f'"name": "{new_j}"')
        raw = raw.replace(f'"headline": "{old_j}"', f'"headline": "{new_j}"')
        raw = raw.replace(f'"name":"{old_j}"', f'"name":"{new_j}"')
        raw = raw.replace(f'"headline":"{old_j}"', f'"headline":"{new_j}"')
    return raw


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    gen = generated_paths()
    s82b = s82b_index()
    titles = read_titles()
    conflict, pairs = conflict_paths(titles)
    changed = 0
    problems: list[str] = []
    remainder: list[str] = []
    for path in sorted(conflict):
        if path in gen:
            continue
        f = PUBLIC / path.strip("/") / "index.html"
        raw = f.read_text(encoding="utf-8")
        old = titles[path]
        new = new_title_for(path, old, conflict, gen, s82b)
        if new == old:
            remainder.append(path)
            continue
        if display_width(new) > 66:
            problems.append(f"{path}: 幅 {display_width(new)} :: {new}")
            continue
        if not 12 <= len(new) <= 46:
            problems.append(f"{path}: 長さ {len(new)} :: {new}")
            continue
        h1m = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
        h1 = re.sub(r"<[^>]+>", "", h1m.group(1)) if h1m else ""
        head = new.split("｜")[0]
        grams = {head[i:i + 3] for i in range(max(0, len(head) - 2))}
        if grams and not any(g in h1 for g in grams):
            problems.append(f"{path}: H1に主題語なし ({head} / {h1[:24]})")
            continue
        if args.check:
            print(f"未適用: {path} :: {old[:36]} -> {new[:36]}")
            changed += 1
            continue
        out = apply_to_html(raw, old, new)
        if out != raw:
            f.write_text(out, encoding="utf-8")
            changed += 1
    if problems:
        print("\n".join(problems[:60]))
        print(f"問題 {len(problems)}件")
        return 1
    if remainder:
        print("変換ルールなし:\n" + "\n".join(remainder[:40]))
    if args.check:
        print("第90弾 title_dedupe: PASS（未適用 0）" if changed == 0 else f"未適用 {changed}件")
        return 1 if changed else 0
    print(f"第90弾 title_dedupe 適用: {changed}ページ")
    rest, rest_pairs = conflict_paths()
    print(f"適用後の title_sim 0.71以上: ページ{len(rest)}・ペア{len(rest_pairs)}")
    for a, b, j in sorted(rest_pairs, key=lambda x: -x[2])[:20]:
        print(f"  {j:.2f} {a} <-> {b}")
    return 1 if rest_pairs else 0


if __name__ == "__main__":
    raise SystemExit(main())
