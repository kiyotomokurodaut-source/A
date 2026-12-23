#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r440: レベル帯別の穴場度（6帯・帯内相対採点）。冪等。

本人の設計確定（2026-12-23 15:18〜15:23）に基づく。

帯は次の6つ（本人の帯分け。大学の公式なレベル付けではなく編集上の分類）:
  1. 東京一科レベル
  2. 医学部レベル（国公立・私立を区別しない）
  3. 旧帝レベル
  4. 早慶レベル（旧帝レベルと少し被る位置づけだが、集計では早慶帯に数える）
  5. MARCH・成成明学・関関同立レベル（ほぼ同帯として扱う）
  6. 産近甲龍・日東駒専レベル（同帯として扱う）

割り当てルール（各方式は1つの帯にだけ数える）:
  - 医学部の方式（医学科・人間健康科学科など）は、大学・国公立私立を問わず
    医学部レベル帯。京都大学の人間健康科学科は、二次試験の科目構成が医学科と
    ほぼ同じで、同じ医学部の中で最低点率だけが大きく低いため、この帯で比べる
  - 東京大学・京都大学（医学部を除く）・一橋大学・東京科学大学 → 東京一科レベル
  - 北海道大学・東北大学・名古屋大学・大阪大学・九州大学 → 旧帝レベル
  - 早稲田大学・慶應義塾大学（医学部を除く） → 早慶レベル
  - 明治・青山学院・立教・中央・法政・学習院・成蹊・成城・明治学院・獨協・
    國學院・武蔵・関西・関西学院・同志社・立命館 → MARCH・成成明学・関関同立レベル
  - 京都産業・近畿・甲南・龍谷・日本・東洋・駒澤・専修
    → 産近甲龍・日東駒専レベル
  - 地方国公立（金岡千広その他の地方国立、東京都立大学・横浜市立大学などの
    公立）は、大学名ではなく実測値で割り当てる。合格最低点率がそろう方式に
    ついて、各帯の最低点率の中央値に最も近い帯へ入れる。最低点率がない方式は
    割り当てず、保留（キュー）にする
  - どの帯にも割り当てられない方式は帯別評価の対象外とし、理由を記録する

帯内相対採点（定義の正本は /specialty/anaba-shihyo/）:
  - 母集団は、その帯で五角形が付いた方式（軸が3つ以上そろう方式）だけ
  - 軸ごとに、帯内でのパーセンタイルで 0〜100 点に採点し直す。
    rel = 100 × (W + 0.5×T) / N
    （W=その方式より不利な生値を持つ方式の数、T=同値の方式の数（自分を含む）、
      N=その軸の生値がある帯内方式の数。生値はすべて「小さいほど穴場側」）
  - 軸の生値: 軸1=実質倍率、軸2=科目数、軸3=受験者層の層（最低点率から
    方式タイプ別に推定した1〜5。共通テスト利用は得点率の出方が違うため
    層で比べる）、軸4=合格最低点率、軸5=志願者数
  - 帯内穴場スコア = 利用できる軸の帯内スコアの平均（0〜100、四捨五入）。
    欠損軸は除いて平均し、0点にはしない。軸が3つ未満の方式には付けない
  - 帯内スコアは帯が違えば比べられない。従来の絶対評価の穴場度は副次表示
    として併記する

注意: r439_radar.py の rebuild_shihyo は anaba-shihyo ページを再生成する
ため、r439 を再実行した場合は本スクリプトも再実行すること。本スクリプトは
実行開始時に既存の r440 節を全ページから除去してから再生成する。

    python3 tools/r440_bands.py
"""
from __future__ import annotations

import importlib.util
import math
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

spec = importlib.util.spec_from_file_location("r438_radar", ROOT / "tools" / "r438_radar.py")
r438 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r438)

spec439 = importlib.util.spec_from_file_location("r439_radar", ROOT / "tools" / "r439_radar.py")
r439 = importlib.util.module_from_spec(spec439)
spec439.loader.exec_module(r439)

ITEMS = r438.ITEMS
tbl = r438.tbl
stars = r438.stars
evidence = r438.evidence
AXES = r438.AXES
AXIS_SHORT = r438.AXIS_SHORT
insert_before_main_end = r438.insert_before_main_end

SEC_RE = re.compile(r"<!-- r440-[a-z0-9-]+ --><section id=\"r440-[a-z0-9-]+\">.*?</section>", re.S)


def strip_all_r440():
    out = subprocess.run(["grep", "-rl", "<!-- r440-", str(PUBLIC / "specialty")],
                         capture_output=True, text=True)
    for path in out.stdout.splitlines():
        p = Path(path)
        html = p.read_text(encoding="utf-8")
        new = SEC_RE.sub("", html)
        if new != html:
            p.write_text(new, encoding="utf-8")
            print("stripped:", p.relative_to(PUBLIC))


def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


# --------------------------------------------------------------------------- #
# 帯の割り当て
# --------------------------------------------------------------------------- #

REGIONAL_PUBLIC = ("東京都立大学",)  # データセットにある地方国公立（今後追加されうる）

BAND_DEFS = [
    ("医学部レベル",
     ["specialty/igakubu-juku/index.html"],
     "医学部の方式（医学科・人間健康科学科など）。国公立・私立を区別しない"),
    ("東京一科レベル",
     ["specialty/tokyo-ichi-juku/index.html"],
     "東京大学・京都大学（医学部を除く）・一橋大学・東京科学大学"),
    ("旧帝レベル",
     ["specialty/kyutei/index.html"],
     "北海道大学・東北大学・名古屋大学・大阪大学・九州大学"),
    ("早慶レベル",
     ["specialty/sokei/index.html"],
     "早稲田大学・慶應義塾大学（医学部を除く）。旧帝レベルと少し被る位置づけ"),
    ("MARCH・成成明学・関関同立レベル",
     ["specialty/march/index.html", "specialty/seisei-meigaku/index.html",
      "specialty/kankandoritsu/index.html"],
     "明治大学・青山学院大学・立教大学・中央大学・法政大学・学習院大学・成蹊大学・成城大学・明治学院大学・獨協大学・國學院大学・武蔵大学・関西大学・関西学院大学・同志社大学・立命館大学（ほぼ同帯として扱う）"),
    ("産近甲龍・日東駒専レベル",
     ["specialty/sankinkoryu/index.html", "specialty/nitto-komasen/index.html"],
     "京都産業大学・近畿大学・甲南大学・龍谷大学・日本大学・東洋大学・駒澤大学・専修大学（同帯として扱う）"),
]

FIXED_BAND = {}
for u in ("東京大学", "京都大学", "一橋大学", "東京科学大学"):
    FIXED_BAND[u] = "東京一科レベル"
for u in ("北海道大学", "東北大学", "名古屋大学", "大阪大学", "九州大学"):
    FIXED_BAND[u] = "旧帝レベル"
for u in ("早稲田大学", "慶應義塾大学"):
    FIXED_BAND[u] = "早慶レベル"
for u in ("明治大学", "青山学院大学", "立教大学", "中央大学", "法政大学", "学習院大学",
          "成蹊大学", "成城大学", "明治学院大学", "獨協大学", "國學院大学", "武蔵大学",
          "関西大学", "関西学院大学", "同志社大学", "立命館大学"):
    FIXED_BAND[u] = "MARCH・成成明学・関関同立レベル"
for u in ("京都産業大学", "近畿大学", "甲南大学", "龍谷大学",
          "日本大学", "東洋大学", "駒澤大学", "専修大学"):
    FIXED_BAND[u] = "産近甲龍・日東駒専レベル"


def raw_values(i):
    """帯内相対採点の生値（すべて小さいほど穴場側）。軸3は層（1〜5）。"""
    rate = None if i["partial"] else _f(i["rate"])
    lvl = r438.level_of(rate, i["kyotsu"])
    return [_f(i["b"]), _f(i["nsub"]), float(lvl) if lvl is not None else None,
            rate, _f(i["appl"])]


def median(vals):
    s = sorted(vals)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def assign_bands():
    # まず固定帯と医学部帯を割り当て、帯ごとの最低点率の中央値を出す
    for i in ITEMS:
        i["raws"] = raw_values(i)
        if i["fac"] == "医学部":
            i["band"] = "医学部レベル"
            i["band_reason"] = "医学部の方式のため"
        elif i["uni"] in FIXED_BAND:
            i["band"] = FIXED_BAND[i["uni"]]
            i["band_reason"] = "本人の帯分けによる"
        else:
            i["band"] = None
            i["band_reason"] = ""
    medians = {}
    for name, _hubs, _desc in BAND_DEFS:
        rates = [i["raws"][3] for i in ITEMS
                 if i.get("band") == name and i["anaba"] is not None and i["raws"][3] is not None]
        medians[name] = median(rates) if rates else None
    # 地方国公立は実測値（最低点率）で最も近い帯へ。最低点率がなければ保留
    pending = []
    for i in ITEMS:
        if i["band"] is None:
            if i["uni"] in REGIONAL_PUBLIC:
                rate = i["raws"][3]
                if rate is not None:
                    cand = [(abs(rate - m), name) for name, m in medians.items() if m is not None]
                    if cand:
                        cand.sort()
                        i["band"] = cand[0][1]
                        i["band_reason"] = (f"地方国公立のため実測値で割り当て：合格最低点率{rate}%に最も近い"
                                            f"中央値（{medians[cand[0][1]]}%）の帯")
                        continue
                i["band_reason"] = "地方国公立で、割り当ての根拠になる合格最低点率がないため保留"
                pending.append(i)
    return medians, pending


MEDIANS, PENDING = assign_bands()


def compute_band_scores():
    """帯ごとに帯内相対採点を行い、帯内穴場スコアと帯内順位を付ける。"""
    result = {}
    for name, hubs, desc in BAND_DEFS:
        items = [i for i in ITEMS if i.get("band") == name]
        pop = [i for i in items if i["anaba"] is not None and not i["partial"]]
        for i in pop:
            rel = []
            for k in range(5):
                vals = [j["raws"][k] for j in pop if j["raws"][k] is not None]
                v = i["raws"][k]
                if v is None or not vals:
                    rel.append(None)
                    continue
                w = sum(1 for x in vals if x > v)
                t = sum(1 for x in vals if x == v)
                rel.append(100.0 * (w + 0.5 * t) / len(vals))
            avail = [r for r in rel if r is not None]
            i["rel"] = rel
            i["band_score"] = round(sum(avail) / len(avail)) if len(avail) >= 3 else None
        scored = [i for i in pop if i.get("band_score") is not None]
        scored.sort(key=lambda i: (-i["band_score"],
                                   -(sum(a for a in i["axes"] if a is not None)
                                     / len([a for a in i["axes"] if a is not None])),
                                   i["name"]))
        prev_key, prev_rank = None, 0
        for pos, i in enumerate(scored, 1):
            if i["band_score"] != prev_key:
                prev_rank, prev_key = pos, i["band_score"]
            i["band_rank"] = prev_rank
            i["band_n"] = len(scored)
        result[name] = dict(hubs=hubs, desc=desc, items=items, pop=pop, scored=scored)
    return result


BAND_RESULT = compute_band_scores()
UNASSIGNED = [i for i in ITEMS if i.get("band") is None and i not in PENDING]


# --------------------------------------------------------------------------- #
# 表示部品
# --------------------------------------------------------------------------- #

READING_LINES_REL = [
    "倍率＝その帯の中での実質倍率の位置。帯内で低いほど外に広がる",
    "科目負担＝その帯の中での科目数の位置。少ないほど外に広がる",
    "受験者層＝その帯の中での層の位置。低いほど外に広がる",
    "最低点＝その帯の中での合格最低点率の位置。低いほど外に広がる",
    "認知度＝その帯の中での志願者数の位置。少ないほど外に広がる",
]


LEGEND_REL = ('<p class="anaba-legend"><strong>帯内穴場スコア</strong>は<strong>100点満点</strong>で、'
              '同じレベル帯の中での位置を表します。絶対評価の<strong>穴場度</strong>は ★★★★★ の'
              '<strong>5段階</strong>で、<strong>5に近いほど穴場</strong>です。</p>')


def reading_guide_rel():
    """帯内五角形の直下に置く「この図の読み方」（凡例＋帯内相対スコア版）。"""
    lis = "".join(f"<li>{t}</li>" for t in READING_LINES_REL)
    return (LEGEND_REL
            + '<div class="anaba-howto"><p><strong>この図の読み方</strong>'
            '（帯の中での位置を0〜100で採点したもの。外に広がるほど、その帯の中では「穴場側」です）</p>'
            f"<ul>{lis}</ul></div>")


def band_bar(scored, limit=5):
    """帯内スコア上位の横棒グラフ。"""
    pairs = [(f'{i["band_rank"]}位 {i["name"]}', i["band_score"]) for i in scored[:limit]]
    return r438.bar_svg(pairs, unit="点", color="#2f6ab1")


def radar_svg_rel(item, size=340):
    """帯内相対スコア（0〜100）を5段階に換算して描くレーダーチャート。"""
    cx = cy = size / 2
    R = size * 0.34
    angles = [math.radians(-90 + 72 * k) for k in range(5)]

    def pt(k, v):
        r = R * v / 5
        return (cx + r * math.cos(angles[k]), cy + r * math.sin(angles[k]))

    out = [f'<svg viewBox="0 0 {size} {size}" width="{size}" height="{size}" '
           f'role="img" aria-label="{item["name"]}の帯内五角形" '
           'style="max-width:100%;height:auto">']
    out.append(f"<title>{item['name']}の帯内五角形（{item['band']}・帯内穴場スコア{item['band_score']}点）</title>")
    for lv in range(5, 0, -1):
        pts = " ".join(f"{pt(k, lv)[0]:.1f},{pt(k, lv)[1]:.1f}" for k in range(5))
        out.append(f'<polygon points="{pts}" fill="none" stroke="#d8d2c4" stroke-width="1"/>')
    for k in range(5):
        x, y = pt(k, 5)
        out.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#d8d2c4"/>')
    pts = []
    for k, r in enumerate(item["rel"]):
        if r is not None:
            x, y = pt(k, r / 20)
            pts.append(f"{x:.1f},{y:.1f}")
    if len(pts) >= 3:
        out.append(f'<polygon points="{" ".join(pts)}" fill="rgba(47,106,177,0.22)" '
                   'stroke="#2f6ab1" stroke-width="2"/>')
    for k, r in enumerate(item["rel"]):
        if r is not None:
            x, y = pt(k, r / 20)
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="#2f6ab1"/>')
    for k, label in enumerate(AXIS_SHORT):
        x, y = pt(k, 6.1)
        miss = "（欠損）" if item["rel"][k] is None else ""
        out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" '
                   f'font-size="11" fill="#444">{label}{miss}</text>')
    out.append("</svg>")
    return "".join(out)


def chart_block_rel(item, size=340):
    miss = [AXES[k] for k, r in enumerate(item["rel"]) if r is None]
    note = ""
    if miss:
        note = f'<p>欠損している軸：{"・".join(miss)}（根拠になる公表データがないため、残りの軸で描いています）</p>'
    rel_txt = "／".join(f"{AXIS_SHORT[k]} {r:.0f}" if r is not None else f"{AXIS_SHORT[k]} —"
                        for k, r in enumerate(item["rel"]))
    return (f'<div class="anaba-chart"><h3>{item["name"]}（{item["year"]}年度）</h3>'
            f'{radar_svg_rel(item, size)}'
            f'<p>帯内穴場スコア <strong>{item["band_score"]}点</strong>（{item["band"]}・帯内{item["band_rank"]}位／{item["band_n"]}方式）'
            f'｜軸別の帯内スコア：{rel_txt}｜絶対評価では{stars(item["anaba"])}｜{evidence(item)}</p>{note}</div>')


def band_table(items, caption, limit=None):
    rows = []
    for i in (items[:limit] if limit else items):
        rel = [f"{r:.0f}" if r is not None else "—" for r in i["rel"]]
        rows.append([f'{i["band_rank"]}位', i["name"] + f'（{i["year"]}年度）',
                     f'<strong>{i["band_score"]}点</strong>', *rel,
                     stars(i["anaba"]), evidence(i)])
    return tbl(["帯内順位", "大学・学部・方式", "帯内穴場スコア",
                *[f"{s}（帯内）" for s in AXIS_SHORT], "穴場度（絶対評価）", "根拠の数値"],
               rows, caption)


DISCLAIMER = ('<p>帯内穴場スコアは、その帯の中で比べた場合の目安で、帯が違えば比べられません。'
              '合格のしやすさの保証ではありません。算出方法は'
              '<a href="/specialty/anaba-shihyo/">穴場度の決め方</a>で全て公開しています。</p>')


# --------------------------------------------------------------------------- #
# 説明ページ（anaba-shihyo）への定義節の追記
# --------------------------------------------------------------------------- #

def wire_shihyo():
    rel = "specialty/anaba-shihyo/index.html"
    med_txt = "・".join(f"{name} {m:.1f}%" for name, m in MEDIANS.items() if m is not None)
    parts = [
        "<h2>レベル帯別の穴場度（6帯・帯内相対採点）</h2>",
        "<p>絶対評価とは別に、方式を6つのレベル帯に分け、帯の中だけで5軸を採点し直す「帯内相対採点」も使います。"
        "総合は「帯内穴場スコア」（0〜100点）の1つの数値に還元し、ランキングではこのスコアを主表示にします（絶対評価の穴場度は副次表示）。</p>",
        "<h3>6つのレベル帯（本サイトの帯分け）</h3>",
        "<p>帯分けは次の6帯です。<strong>この帯分けは大学の公式なレベル付けではなく、本サイトの編集上の分類です。</strong>"
        "併願設計の目安として使うための整理であり、大学の序列を示すものではありません。</p>",
        tbl(["レベル帯", "入る大学・方式"],
            [[name, desc] for name, _h, desc in BAND_DEFS],
            "6つのレベル帯と割り当て（黒田塾の整理、2026-12-23公開）"),
        "<ul>"
        "<li>各方式は1つの帯にだけ数えます。医学部の方式は、大学が国公立でも私立でも医学部レベル帯に入れ、国公立と私立を区別せず、実測値（倍率・最低点率・科目負担）だけで並べます</li>"
        "<li>京都大学の人間健康科学科は医学部レベル帯に入れます。二次試験の科目構成（理科2科目・数学IIIを含む4教科5科目）が医学科とほぼ同じで、同じ医学部の中で比べるのが実態に合うためです。実際、令和8年度の合格最低点率は人間健康科学科が50.6%で、医学科の68.8%より大きく低く、最低点率が公表されている方式の中では医学部レベル帯で最も低い値です</li>"
        "<li>早慶レベルは旧帝レベルと少し被る位置づけですが、集計では早慶レベル帯に数えます（慶應義塾大学の医学部は医学部レベル帯です）</li>"
        "<li>MARCHレベル・成成明学レベル・関関同立レベルはほぼ同帯として1つにまとめます。産近甲龍レベルと日東駒専レベルも同帯として1つにまとめます</li>"
        "</ul>",
        "<h3>地方国公立の割り当て（大学名ではなく実測値で決める）</h3>",
        f"<p>地方国公立（金岡千広その他の地方国立大学、東京都立大学・横浜市立大学などの公立大学）は、大学名の印象では割り当てません。"
        f"合格最低点率が公表されている方式について、各帯の最低点率の中央値（現在は {med_txt} ）と比べて、最も近い帯へ入れます。"
        "合格最低点率が公表されていない方式は、根拠がないため割り当てず、保留にします。"
        "現在、データセットにある地方国公立は東京都立大学法学部の後期日程だけで、公表されているのは科目数のみ（合格最低点率は非公表）のため、割り当ては保留中です。"
        "データがそろえば、この基準で割り当てて帯内ランキングに加えます。</p>",
        "<h3>帯内相対採点の算出方法（全公開）</h3>",
        "<ul>"
        "<li>母集団は、その帯で五角形が付いた方式（軸が3つ以上そろう方式）だけです</li>"
        "<li>軸ごとに、帯内でのパーセンタイルで0〜100点に採点し直します。帯内スコア = 100 ×（その方式より不利な生値を持つ方式の数 ＋ 0.5 × 同値の方式の数）÷ その軸の生値がある帯内方式の数。同値の方式は同じスコアになります</li>"
        "<li>軸の生値（すべて小さいほど穴場側）は、倍率の低さ＝実質倍率、科目負担の軽さ＝科目数、受験者層＝最低点率から方式タイプ別に推定した層（1〜5。共通テスト利用は得点率の出方が違うため、率そのものではなく層で比べます）、最低点の低さ＝合格最低点率、認知度の低さ＝志願者数です</li>"
        "<li>帯内穴場スコアは、利用できる軸の帯内スコアの平均（等重み）を四捨五入した0〜100点です。欠損軸は除いて平均し、0点にはしません。軸が3つ未満の方式にはスコアを付けません</li>"
        "<li>帯内順位は帯内穴場スコアの高い順で、同点は同順位です。帯内の方式数が少ない帯（現在は医学部レベル帯など）では、スコアは「その帯で比べた位置」の目安にとどまります</li>"
        "<li>帯内穴場スコアは帯が違えば比べられません。帯をまたいで比べたいときは、絶対評価の穴場度と根拠の数値を見てください</li>"
        "</ul>",
    ]
    for name, _hubs, desc in BAND_DEFS:
        b = BAND_RESULT[name]
        parts.append(f"<h3>{name}（{desc}）</h3>")
        if b["scored"]:
            parts.append(
                f'<p>この帯で帯内スコアが付いた方式は{len(b["scored"])}件です'
                f'（データセット全体では{len(b["items"])}件）。上位5件を図と表で示します。全件は各帯のハブページと各大学のページにあります。</p>')
            parts.append(band_bar(b["scored"], limit=5))
            parts.append(band_table(b["scored"], f"{name}の帯内ランキング（大学公表データから算出）", limit=10))
        elif b["items"]:
            parts.append(
                f'<p>この帯にはデータセットに{len(b["items"])}方式ありますが、公表数値が2軸以下にとどまる方式ばかりで、'
                "五角形が付いた方式がまだありません。そのため帯内スコアは付けていません。公表データが増えれば対象に加えます。</p>")
        else:
            parts.append(
                "<p>この帯の大学は、まだデータセットに方式がありません（大学公表の入試結果を取り込めていないため）。"
                "帯内スコアは付けていません。データを取り込み次第、対象に加えます。</p>")
    if PENDING:
        names = "、".join(f'{i["name"]}（{i["year"]}年度）' for i in PENDING)
        parts.append(f"<h3>帯への割り当てを保留している方式</h3><p>次の方式は、割り当ての根拠になる合格最低点率が公表されていないため、帯に割り当てていません：{names}。</p>")
    if UNASSIGNED:
        names = "、".join(f'{i["name"]}（{i["year"]}年度）' for i in UNASSIGNED)
        parts.append(f"<h3>帯に割り当てなかった方式</h3><p>次の方式は、6帯のどれにも割り当てられないため帯別評価の対象外です：{names}。</p>")
    parts.append(DISCLAIMER)
    sec = "".join(parts)
    insert_before_main_end(rel, "r440-bands",
                           f'<!-- r440-bands --><section id="r440-bands">{sec}</section>')


# --------------------------------------------------------------------------- #
# 帯ハブページへのランキング節
# --------------------------------------------------------------------------- #

def hub_section(name, b):
    if len(b["scored"]) >= 2:
        top = sorted(b["scored"], key=lambda i: i["band_rank"])[:3]
        return (f"<h2>{name}の帯内穴場ランキング</h2>"
                + band_bar(b["scored"], limit=5)
                + "".join(chart_block_rel(i) for i in top)
                + reading_guide_rel()
                + band_table(b["scored"], f"{name}の帯内ランキング上位（大学公表データから算出）", limit=5)
                + DISCLAIMER)
    if len(b["scored"]) == 1:
        i = b["scored"][0]
        return (f"<h2>{name}の帯内穴場スコア</h2>"
                + chart_block_rel(i)
                + reading_guide_rel()
                + band_table(b["scored"], f"{name}で帯内スコアが付いた方式（大学公表データから算出）")
                + DISCLAIMER)
    if b["items"]:
        return (f"<h2>{name}の帯内穴場スコア</h2>"
                f"<p>この帯の方式は、大学が公表する数値が2軸以下にとどまるものが多く、現時点では帯内スコアを付けていません。"
                "数値自体は各大学のページに記載しています。定義と、スコアを付ける条件は"
                '<a href="/specialty/anaba-shihyo/">穴場度の決め方</a>にまとめています。公表データが増えれば対象に加えます。</p>')
    return (f"<h2>{name}の帯内穴場スコア</h2>"
            f"<p>この帯の大学は、まだデータセットに方式がありません（大学公表の入試結果を取り込めていないため）。"
            "帯内スコアは付けていません。定義は"
            '<a href="/specialty/anaba-shihyo/">穴場度の決め方</a>にまとめています。データを取り込み次第、対象に加えます。</p>')


def wire_hubs():
    for name, hubs, _desc in BAND_DEFS:
        b = BAND_RESULT[name]
        sec = hub_section(name, b)
        for hub in hubs:
            marker = "r440-hub-" + hub.split("/")[-2]
            insert_before_main_end(hub, marker, f'<!-- {marker} --><section id="{marker}">{sec}</section>')


# --------------------------------------------------------------------------- #
# 総合マップへの帯別サマリー
# --------------------------------------------------------------------------- #

def wire_map():
    rel = "specialty/daigaku-map/index.html"
    rows = []
    for name, hubs, _desc in BAND_DEFS:
        b = BAND_RESULT[name]
        slug = hubs[0].split("/")[-2]
        link = f'<a href="/specialty/{slug}/">{name}の入口</a>'
        if b["scored"]:
            top = b["scored"][0]
            rows.append([name, f'{len(b["scored"])}件', f'{top["band_score"]}点',
                         top["name"] + f'（{top["year"]}年度）', stars(top["anaba"]), link])
        elif b["items"]:
            rows.append([name, "0件", "—",
                         f'データセットに{len(b["items"])}方式あるが、軸が3つそろう方式がないためスコアなし', "—", link])
        else:
            rows.append([name, "0件", "—", "データセットに方式がまだないためスコアなし", "—", link])
    top_pairs = [(name.replace("レベル", ""), BAND_RESULT[name]["scored"][0]["band_score"])
                 for name, _h, _d in BAND_DEFS if BAND_RESULT[name]["scored"]]
    sec = ('<h2>レベル帯別の穴場ランキング（帯内穴場スコア）</h2>'
           "<p>下の図は、各帯のトップ方式の帯内穴場スコア（0〜100点）です。帯は本サイトの編集上の分類で、大学の公式なレベル付けではありません。"
           "帯内スコアは帯が違えば比べられないため、図は帯ごとの目安として見てください。</p>"
           + r438.bar_svg(top_pairs, unit="点", color="#2f6ab1")
           + tbl(["レベル帯", "帯内スコア付き方式数", "帯内トップのスコア", "帯内トップの方式", "穴場度（絶対評価）", "帯の入口"],
                 rows, "レベル帯別の穴場サマリー（大学公表データから算出）")
           + DISCLAIMER)
    insert_before_main_end(rel, "r440-map-bands",
                           f'<!-- r440-map-bands --><section id="r440-map-bands">{sec}</section>')


# --------------------------------------------------------------------------- #
# 大学ページへの「帯内スコア」節
# --------------------------------------------------------------------------- #

def wire_uni_pages():
    for rel, uni, f in r439.UNI_PAGES:
        items = [i for i in ITEMS if i["uni"] == uni and i.get("band_score") is not None]
        if f:
            items = [i for i in items if f(i)]
        if not items:
            print("skip bandpos (no scored items):", rel)
            continue
        items.sort(key=lambda i: -i["band_score"])
        band_name = items[0]["band"]
        rows = []
        for i in items:
            rel_txt = "／".join(f"{AXIS_SHORT[k]} {r:.0f}" if r is not None else f"{AXIS_SHORT[k]} —"
                                for k, r in enumerate(i["rel"]))
            rows.append([i["name"] + f'（{i["year"]}年度）', i["band"],
                         f'<strong>{i["band_score"]}点</strong>',
                         f'{i["band_rank"]}位／{i["band_n"]}方式', rel_txt,
                         stars(i["anaba"]), evidence(i)])
        marker = "r440-" + rel.split("/")[-2] + "-bandpos"
        charts = "".join(chart_block_rel(i) for i in items[:2])
        sec = ("<h2>帯内穴場スコア（レベル帯の中で比べた場合）</h2>"
               + charts
               + reading_guide_rel()
               + tbl(["大学・学部・方式", "レベル帯", "帯内穴場スコア", "帯内順位", "軸別の帯内スコア",
                      "穴場度（絶対評価）", "根拠の数値"],
                     rows, f"{uni}の方式の帯内スコア（大学公表データから算出）")
               + DISCLAIMER)
        insert_before_main_end(rel, marker, f'<!-- {marker} --><section id="{marker}">{sec}</section>')


def main():
    strip_all_r440()
    wire_shihyo()
    wire_hubs()
    wire_map()
    wire_uni_pages()
    print("=== band summary ===")
    for name, _hubs, _desc in BAND_DEFS:
        b = BAND_RESULT[name]
        tops = " / ".join(f'{i["band_rank"]}位 {i["name"]}（帯内{i["band_score"]}点・絶対 穴場度{i["anaba"]}）'
                           for i in b["scored"][:3])
        print(f'{name}: items={len(b["items"])} scored={len(b["scored"])} top: {tops}')
    print(f"pending={len(PENDING)} unassigned={len(UNASSIGNED)}")
    print(f"total scored={sum(len(b['scored']) for b in BAND_RESULT.values())}")


if __name__ == "__main__":
    main()
