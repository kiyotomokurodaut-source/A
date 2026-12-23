#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r438: 穴場度（五角形・レーダーチャート）の導入。冪等。

本人の指示（2026-12-23 14:49 星型指標 → 14:51 五角形指標へ設計変更）に
基づく。指標は大学公表データだけから機械的に採点する。

5軸（各1〜5、5が「穴場側」）:
  軸1 倍率の低さ: 実質倍率（志願者数÷合格者数、大学公表の入試結果から算出）
      1.5以下→5 / 2.0以下→4 / 2.5以下→3 / 3.5以下→2 / 3.5超→1
  軸2 科目負担の軽さ: その方式の試験科目数（公式要項）
      1科目以下→5 / 2→4 / 3→3 / 4→2 / 5以上→1
  軸3 受験者層のレベルの低さ: 合格最低点率から推定する層の目安を反転。
      層は方式タイプ別バンドで推定する（共通テスト利用は得点率が高く
      出るため別バンド）。独自・国立: 55%未満→層1 / 60未満→2 / 65未満→3
      / 70未満→4 / 70以上→5。共テ利用: 70未満→1 / 75未満→2 / 80未満→3
      / 85未満→4 / 85以上→5。軸3スコア = 6 − 層。
  軸4 最低点の低さ: 合格最低点率（大学公表）の絶対バンド（補正なし）
      55%未満→5 / 60未満→4 / 65未満→3 / 70未満→2 / 70以上→1
      ※立教大学の「英語以外2科目」のセル値は全体の最低点ではないため使わない。
  軸5 認知度の低さ: 志願者数を代理指標とする
      15人以下→5 / 40以下→4 / 150以下→3 / 500以下→2 / 500超→1

穴場度（総合）: 利用可能な軸スコアの単純平均（等重み）を四捨五入。
軸が3つ以上そろう方式にだけ五角形と穴場度を付ける。3つ未満は
数値と理由のみを併記し、総合は付けない。

データ源: ~/workspace/seo-sprint/data/anaba-dataset.csv
（大学公表の入試結果・公式要項から構築。算出値はCSVの列名で明示）。

    python3 tools/r438_radar.py
"""
from __future__ import annotations

import csv
import importlib.util
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
CSV_PATH = ROOT.parents[1] / "seo-sprint" / "data" / "anaba-dataset.csv"

spec = importlib.util.spec_from_file_location("r433_map", ROOT / "tools" / "r433_map.py")
r433 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r433)

build_page = r433.build_page
insert_before_main_end = r433.insert_before_main_end
tbl = r433.tbl
LINE_LINE = r433.LINE_LINE
TEMPLATE = r433.TEMPLATE

AXES = ["倍率の低さ", "科目負担の軽さ", "受験者層のレベル", "最低点の低さ", "認知度の低さ"]
AXIS_SHORT = ["倍率", "科目負担", "受験者層", "最低点", "認知度"]

# --------------------------------------------------------------------------- #
# 採点
# --------------------------------------------------------------------------- #

def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def score_bairitsu(b):
    if b is None:
        return None
    return 5 if b <= 1.5 else 4 if b <= 2.0 else 3 if b <= 2.5 else 2 if b <= 3.5 else 1


def score_kamoku(n):
    if n is None:
        return None
    return 5 if n <= 1 else 4 if n == 2 else 3 if n == 3 else 2 if n == 4 else 1


def level_of(rate, kyotsu):
    """受験者層のレベルの目安（1=低い層〜5=高い層）。"""
    if rate is None:
        return None
    if kyotsu:
        return 1 if rate < 70 else 2 if rate < 75 else 3 if rate < 80 else 4 if rate < 85 else 5
    return 1 if rate < 55 else 2 if rate < 60 else 3 if rate < 65 else 4 if rate < 70 else 5


def score_floor(rate):
    if rate is None:
        return None
    return 5 if rate < 55 else 4 if rate < 60 else 3 if rate < 65 else 2 if rate < 70 else 1


def score_ninchi(a):
    if a is None:
        return None
    return 5 if a <= 15 else 4 if a <= 40 else 3 if a <= 150 else 2 if a <= 500 else 1


def load_items():
    rows = list(csv.DictReader(CSV_PATH.open(encoding="utf-8")))
    items = []
    for r in rows:
        b = _f(r["実質倍率（算出）"])
        rate = _f(r["最低点率（算出）"])
        nsub = _f(r["科目数"])
        appl = _f(r["志願者"])
        way = r["方式"]
        partial = "英語以外" in way          # 全体の最低点ではないセル値は使わない
        kyotsu = "共通テスト利用" in way
        eff_rate = None if partial else rate
        lvl = level_of(eff_rate, kyotsu)
        axes = [
            score_bairitsu(b),
            score_kamoku(nsub),
            (6 - lvl) if lvl is not None else None,
            score_floor(eff_rate),
            score_ninchi(appl),
        ]
        avail = [a for a in axes if a is not None]
        anaba = None
        if len(avail) >= 3:
            anaba = math.floor(sum(avail) / len(avail) + 0.5)
        name = " ".join(x for x in [r["大学"], r["学部"], r["学科"], way] if x)
        items.append(dict(
            uni=r["大学"], fac=r["学部"], dep=r["学科"], way=way, year=r["年度"],
            name=name, b=r["実質倍率（算出）"], rate=r["最低点率（算出）"],
            nsub=r["科目数"], appl=r["志願者"], axes=axes, anaba=anaba,
            partial=partial, kyotsu=kyotsu, memo=r["出典メモ"],
            secondary=(r.get("出典種別") == "二次情報源"),
        ))
    return items


ITEMS = load_items()
CHARTED = [i for i in ITEMS if i["anaba"] is not None]
UNRATED = [i for i in ITEMS if i["anaba"] is None and any(a is not None for a in i["axes"])]
NOAXIS = [i for i in ITEMS if all(a is None for a in i["axes"])]


def stars(n):
    s = "★" * n + "☆" * (5 - n)
    return (f'<span class="anaba-stars" role="img" aria-label="穴場度5つ星中{n}つ星">'
            f"{s}</span> 穴場度{n}")


def evidence(i):
    parts = []
    if i["b"]:
        parts.append(f"実質倍率 約{i['b']}倍（算出）")
    if i["rate"] and not i["partial"]:
        parts.append(f"合格最低点率 {i['rate']}%")
    if i["nsub"]:
        parts.append(f"科目数 {i['nsub']}")
    if i["appl"]:
        parts.append(f"志願者 {i['appl']}人")
    txt = "／".join(parts) if parts else "公表数値なし"
    if i.get("secondary"):
        txt += "（一部は二次情報源で確認した参考値）"
    return txt


def radar_svg(item, size=340):
    """利用可能な軸だけを結んだレーダーチャート（SVG）。欠損軸は注記する。"""
    cx = cy = size / 2
    R = size * 0.34
    angles = [math.radians(-90 + 72 * k) for k in range(5)]

    def pt(k, v):
        r = R * v / 5
        return (cx + r * math.cos(angles[k]), cy + r * math.sin(angles[k]))

    out = [f'<svg viewBox="0 0 {size} {size}" width="{size}" height="{size}" '
           f'role="img" aria-label="{item["name"]}の穴場度（五角形）" '
           'style="max-width:100%;height:auto">']
    out.append(f"<title>{item['name']}の穴場度{item['anaba']}（五角形）</title>")
    for lv in range(5, 0, -1):
        pts = " ".join(f"{pt(k, lv)[0]:.1f},{pt(k, lv)[1]:.1f}" for k in range(5))
        out.append(f'<polygon points="{pts}" fill="none" stroke="#d8d2c4" stroke-width="1"/>')
    for k in range(5):
        x, y = pt(k, 5)
        out.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#d8d2c4"/>')
    pts = []
    for k, a in enumerate(item["axes"]):
        if a is not None:
            x, y = pt(k, a)
            pts.append(f"{x:.1f},{y:.1f}")
    if len(pts) >= 3:
        out.append(f'<polygon points="{" ".join(pts)}" fill="rgba(177,146,47,0.25)" '
                   'stroke="#b1922f" stroke-width="2"/>')
    for k, a in enumerate(item["axes"]):
        if a is not None:
            x, y = pt(k, a)
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="#b1922f"/>')
    for k, label in enumerate(AXIS_SHORT):
        x, y = pt(k, 6.1)
        miss = "（欠損）" if item["axes"][k] is None else ""
        out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" '
                   f'font-size="11" fill="#444">{label}{miss}</text>')
    out.append("</svg>")
    return "".join(out)


def chart_block(item, size=340):
    miss = [AXES[k] for k, a in enumerate(item["axes"]) if a is None]
    note = ""
    if miss:
        note = f'<p>欠損している軸：{"・".join(miss)}（根拠になる公表データがないため、残りの軸で描いています）</p>'
    return (f'<div class="anaba-chart"><h3>{item["name"]}（{item["year"]}年度）</h3>'
            f'{radar_svg(item, size)}<p>{stars(item["anaba"])}｜{evidence(item)}</p>{note}</div>')


# --------------------------------------------------------------------------- #
# r442: 図を先に出すための共通部品（読み方ガイド・横棒グラフ・軸の対応説明）
# --------------------------------------------------------------------------- #

READING_LINES = [
    "倍率＝志願者÷合格者の実質倍率。小さいほど外に広がる",
    "科目負担＝試験の科目数。少ないほど外に広がる",
    "受験者層＝合格最低点率から推定した層。層が低いほど外に広がる",
    "最低点＝合格最低点率。低いほど外に広がる",
    "認知度＝志願者数。少ないほど外に広がる",
]


LEGEND_ABS = ('<p class="anaba-legend"><strong>穴場度</strong>は ★★★★★ のように<strong>5段階</strong>で、'
              '<strong>5に近いほど穴場</strong>です。もう1つの数値「帯内穴場スコア」は<strong>100点満点</strong>で、'
              '同じレベル帯の中での位置を表す数値です。</p>')


def reading_guide():
    """五角形の直下に置く「この図の読み方」（凡例＋各軸1行）。"""
    lis = "".join(f"<li>{t}</li>" for t in READING_LINES)
    return (LEGEND_ABS
            + '<div class="anaba-howto"><p><strong>この図の読み方</strong>'
            '（5つの軸とも、外に広がるほど「穴場側」です）</p>'
            f"<ul>{lis}</ul></div>")


def bar_svg(pairs, unit="点", color="#b1922f", max_v=100):
    """(ラベル, 値0〜100) の横棒グラフ（SVG）。帯内スコア等の図解用。"""
    pairs = [(label, v) for label, v in pairs if v is not None]
    if not pairs:
        return ""
    label_w, bar_w, val_w, row_h = 300, 260, 52, 30
    W = label_w + bar_w + val_w
    H = row_h * len(pairs) + 6

    def esc(s):
        return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    out = [f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
           f'aria-label="スコアの横棒グラフ" style="max-width:100%;height:auto">']
    for idx, (label, v) in enumerate(pairs):
        y = 6 + idx * row_h
        short = label if len(label) <= 34 else label[:33] + "…"
        out.append(f'<text x="0" y="{y + 17}" font-size="12" fill="#444">'
                   f"<title>{esc(label)}</title>{esc(short)}</text>")
        out.append(f'<rect x="{label_w}" y="{y + 4}" width="{bar_w}" height="16" fill="#eee7d6"/>')
        out.append(f'<rect x="{label_w}" y="{y + 4}" width="{bar_w * v / max_v:.0f}" height="16" fill="{color}"/>')
        out.append(f'<text x="{label_w + bar_w + 8}" y="{y + 17}" font-size="13" '
                   f'fill="#222"><tspan font-weight="bold">{v:g}</tspan>{unit}</text>')
    out.append("</svg>")
    return "".join(out)


def explain_axes(item):
    """代表例の五角形と対応させて、軸ごとに「これは何を表すか＋この方式の実数」を1行ずつ示す。"""
    b, nsub, rate, appl = item["b"], item["nsub"], item["rate"], item["appl"]
    ax = item["axes"]
    lvl = level_of(None if item["partial"] else _f(rate), item["kyotsu"])

    def sc(k):
        return f"スコア{ax[k]}" if ax[k] is not None else "公表データがないため欠損"

    lines = [
        f"<li><strong>倍率（図の上）</strong>＝志願者÷合格者の実質倍率を表します。"
        + (f"この方式は約{b}倍で、{sc(0)}です" if b else f"この方式は{sc(0)}です") + "</li>",
        f"<li><strong>科目負担（図の右上）</strong>＝試験の科目数を表します。"
        + (f"この方式は{nsub}科目で、{sc(1)}です" if nsub else f"この方式は{sc(1)}です") + "</li>",
        f"<li><strong>受験者層（図の右下）</strong>＝合格最低点率から推定した「集まる層の水準」を表します。"
        + (f"この方式は層{lvl}と推定され、{sc(2)}です" if lvl is not None else f"この方式は{sc(2)}です") + "</li>",
        f"<li><strong>最低点（図の左下）</strong>＝合格最低点率を表します。"
        + (f"この方式は{rate}%で、{sc(3)}です" if rate and not item["partial"] else f"この方式は{sc(3)}です") + "</li>",
        f"<li><strong>認知度（図の左上）</strong>＝志願者数を表します（少ないほど知られていないとみなす代理指標）。"
        + (f"この方式は{appl}人で、{sc(4)}です" if appl else f"この方式は{sc(4)}です") + "</li>",
    ]
    return "<ul>" + "".join(lines) + "</ul>"


def score_table(items, caption):
    rows = []
    for i in items:
        cells = [str(a) if a is not None else "—" for a in i["axes"]]
        anaba = stars(i["anaba"]) if i["anaba"] is not None else "—（軸が3つ未満）"
        rows.append([i["name"] + f'（{i["year"]}年度）', *cells, anaba, evidence(i)])
    return tbl(["大学・学部・方式", *AXES, "穴場度", "根拠の数値"], rows, caption)


# --------------------------------------------------------------------------- #
# 新規ページ: 指標の説明
# --------------------------------------------------------------------------- #

def shihyo_page():
    rep = []
    for key in ["京都大学 医学部 人間健康科学科", "学習院大学 文学部 フランス語圏文化学科 一般選抜 コア試験",
                "中央大学 文学部 英語文学文化専攻 学部別選抜", "東洋大学 法学部 企業法学科",
                "法政大学 経済学部 現代ビジネス学科 一般選抜 T日程", "名古屋大学 文学部 学校推薦型選抜"]:
        for i in CHARTED:
            if i["name"].startswith(key):
                rep.append(i)
                break
    charts = "".join(chart_block(i) for i in rep[1:])
    hero = rep[0]
    hero_block = chart_block(hero, size=400) + explain_axes(hero) + reading_guide()
    unrated_rows = "".join(
        f'<li>{i["name"]}（{i["year"]}年度）：そろっている軸は'
        f'{"・".join(AXES[k] + " " + str(a) for k, a in enumerate(i["axes"]) if a is not None)}'
        f'のみのため、総合の穴場度は付けていません（{evidence(i)}）</li>'
        for i in UNRATED)
    return dict(
        slug="anaba-shihyo",
        title="穴場度の決め方｜公表データで算出｜黒田塾",
        desc="黒田塾の穴場度は、倍率・科目負担・受験者層・最低点・認知度の5軸を、大学公表の入試結果と要項から機械的に採点します。公表されていない一部の数値は、二次情報源の参考値として明示します。",
        h1="穴場度：5つの軸の決め方と、算出方法の全公開",
        phrase="穴場 穴場度",
        kw="穴場度, 大学受験 穴場学部 数値, 実質倍率 最低点率 比較, レーダーチャート 入試",
        definition="穴場度とは、大学公表の倍率・最低点・科目数・志願者数から5軸で方式を採点し、五角形で示す黒田塾の5段階の目安です。",
        intro="このサイトの「穴場」は、印象ではなく数値で決めています。大学が公表した入試結果と公式要項の科目数を中心に、5つの軸で採点して五角形（レーダーチャート）で示します。大学が公表していない一部の数値は、大学公表値を引いた教育メディア等の二次情報源で裏を取り、根拠の欄に「参考値」と明示して使います。まず代表例の図を見てから、定義と算出方法を読んでください。根拠データのない方式には五角形を付けません。",
        summary=[
            "5軸は大学公表データを中心に機械的に採点する（大学が公表していない一部の数値は二次情報源の参考値として明示）。偏差値（予備校の公表値）は星の根拠に使わない",
            "穴場度は5軸の単純平均（等重み）。軸が3つ未満しかそろわない方式には総合を付けない",
            f"現在、五角形と穴場度が付いているのは{len(CHARTED)}件。データが足りない方式は、理由とあわせてこのページに明記する",
        ],
        rows=[
            ["倍率の低さ", "実質倍率1.5以下で5、3.5超で1（5段階）", "各大学が公表する入試結果（志願者数・合格者数）から算出"],
            ["科目負担の軽さ", "試験科目数1以下で5、5以上で1", "各大学の公式要項・入試ガイド"],
            ["受験者層のレベル", "合格最低点率から方式タイプ別に推定し、低い層ほど高スコア", "各大学が公表する合格最低点"],
            ["最低点の低さ", "合格最低点率55%未満で5、70%以上で1", "各大学が公表する合格最低点"],
            ["認知度の低さ", "志願者数15人以下で5、500人超で1（代理指標）", "各大学が公表する志願者数"],
        ],
        secs=[
            ("まず図を見る：代表例の五角形",
             "<p>代表例として、京都大学・人間健康科学科の五角形を大きく示します。軸ごとに「これは何を表すか」と、この方式の実数を対応させて説明します。</p>"
             + hero_block),
            ("5つの軸の定義と採点バンド",
             "<p>各軸は1〜5の5段階で、5が「穴場側」です。バンドは、現在データがそろっている方式の分布（実質倍率は約1.0〜13倍、合格最低点率は約49〜77%、志願者数は1〜4,423人）の中で、方式同士の差が読めるように切っています。恣意性を残さないため、バンドはこのページで固定して公開し、変えるときは変更履歴に残します。</p>"
             + tbl(["軸", "5", "4", "3", "2", "1"],
                   [
                       ["倍率の低さ（実質倍率）", "1.5以下", "2.0以下", "2.5以下", "3.5以下", "3.5超"],
                       ["科目負担の軽さ（試験科目数）", "1以下", "2", "3", "4", "5以上"],
                       ["受験者層のレベル（の低さ）", "層1", "層2", "層3", "層4", "層5"],
                       ["最低点の低さ（合格最低点率）", "55%未満", "60%未満", "65%未満", "70%未満", "70%以上"],
                       ["認知度の低さ（志願者数）", "15人以下", "40人以下", "150人以下", "500人以下", "500人超"],
                   ],
                   "穴場度の採点バンド（黒田塾の定義、2026-12-23公開）")
             + "<p>軸3「受験者層のレベル」は、直接の公表値がありません。合格最低点率から「その方式に集まる層の水準」を推定し、方式タイプ別にバンドを分けます（独自試験・国立：55%未満を層1、70%以上を層5／共通テスト利用：得点率が高く出るため70%未満を層1、85%以上を層5）。軸のスコアは層を反転し、層が低いほど高くなります。軸4「最低点の低さ」は補正なしの絶対値です。独自試験系では軸3と軸4は同じ数値の裏表になりますが、共通テスト利用では2軸がずれることで、「方式タイプの中での位置」と「絶対的な水準」を両方読めるようにしています。</p>"
             "<p>軸5「認知度」は直接測れないため、志願者数を代理指標にしています。志願者数には大学の規模や募集人員の大きさも影響するため、認知度そのものではない点は限界として明記します。新設からの年数など、数値化できる公表データがそろわない要素は使っていません。</p>"),
            ("穴場度の算出方法（重み付けを含む）",
             "<p>穴場度は、利用できる軸スコアの単純平均（5軸とも等重み）を取り、四捨五入した1〜5の値です。特定の軸を重くする重み付けはしていません。軸の根拠データがない場合は、その軸を除いて平均します（欠損を0点にはしません）。</p>"
             "<ul>"
             "<li>五角形と穴場度を付けるのは、5軸のうち3軸以上がそろう方式だけです。3軸の場合は三角形、4軸の場合は四角形で描き、欠損している軸を図の下に明記します</li>"
             "<li>軸が2つ以下の方式は、数値と軸スコアだけを示し、総合の穴場度は付けません（理由は後述の一覧に明記）</li>"
             "<li>立教大学の「英語以外2科目」の合格者最低点のように、全体の最低点ではない部分的な数値は、軸3・軸4の根拠に使いません</li>"
             "<li>倍率と最低点率は年度で動きます。星は表示している年度の公表結果にもとづきます</li>"
             "</ul>"),
            ("五角形の見本（ほかの代表例）",
             "<p>ほかの代表的な方式の五角形です。各図の下に、根拠の数値（実質倍率・合格最低点率・科目数・志願者数）を併記しています。</p>" + charts),
            ("五角形と穴場度が付いている方式の一覧",
             "<p>根拠データが3軸以上そろった方式の一覧です。軸スコアの「—」は、その軸の根拠データがないことを示します。</p>"
             + score_table(CHARTED, "穴場度の一覧（大学公表データから算出、2026年度結果が中心）")),
            ("五角形が付かない方式と、その理由",
             "<p>次の方式は、公表されている数値が倍率と志願者数など2軸以下にとどまるため、五角形と総合の穴場度を付けていません。数値自体は各大学のページに記載しています。</p>"
             f"<ul>{unrated_rows}</ul>"
             "<p>このほか、科目数だけが確認できている方式（立命館大学の後期分割方式、京都産業大学の2科目型、東京都立大学法学部の後期日程、北海道大学・東北大学・名古屋大学法学部の二次試験、明治大学農学部・食料環境政策学科）は、「科目負担の軽さ」の軸だけを示し、総合は付けません。早稲田大学政治経済学部の一般選抜は、共通テスト必須という「穴場でない条件」の記録であり、穴場度の対象にしていません。</p>"
             "<p>総合型・推薦に軸を足さない理由は2つです。1つ目は、科目負担の軸は一般選抜の「試験科目数」を数えるもので、総合型の選考（書類・小論文・面接の組み合わせ）を同じ物差しで数えると意味が変わってしまうこと。2つ目は、合格最低点は総合型・推薦では公表しない大学が大半で、最低点と受験者層の軸が作れないことです。公表データが増えれば再検討しますが、推測で軸を作ることはしません。</p>"),
            ("穴場度の限界（正直な注記）",
             "<ul>"
             "<li>合格最低点率は、大学ごとに得点調整（偏差点化など）の方法が違い、大学をまたいだ単純比較には限界があります。星は「公表数値の水準」の目安として読んでください</li>"
             "<li>志願者数が極端に少ない方式（数人規模）は、1人の増減で倍率が大きく動きます。星が高く出ても、翌年度も同じとは限りません</li>"
             "<li>軸3（受験者層のレベル）は合格最低点率からの推定で、実際の受験者層を直接測ったものではありません</li>"
             "<li>軸5（認知度）は志願者数による代理指標で、大学の規模・募集人員の影響を受けます</li>"
             "<li>穴場度は「合格のしやすさの保証」ではありません。出願資格（評定・英語資格など）を満たすことが前提の方式も多く、資格を持つ人同士の競争になります</li>"
             "<li>偏差値（河合塾など外部の公表値）は、この穴場度の採点には一切使っていません</li>"
             "</ul>"),
            ("更新方針",
             "<p>各大学の入試結果が公表されるたびに、データセットへ追加し、星を付けられる方式を広げます。採点バンドを変える場合は、このページに変更日と理由を残します。数値の出典と年度は、各大学のページとデータの記録に併記しています。</p>"),
        ],
        rel=[
            ("/specialty/daigaku-map/", "大学入試総合マップ"),
            ("/specialty/sogogata-anaba/", "総合型・推薦の穴場の仕組み"),
            ("/specialty/kyutei-bunkei-anaba/", "旧帝大の文系で数学・社会を外せる学部"),
            ("/specialty/sokei-kamoku/", "早慶で受けなくてよい教科"),
            ("/specialty/march-kobun/", "MARCHで古文がいらない方式"),
            ("/specialty/kankandoritsu-kobun/", "関関同立で古文がいらない方式"),
        ],
        faq=[
            ("穴場度が高い方式は、合格しやすいですか？",
             "穴場度は、倍率・最低点・科目数・志願者数という公表数値の組み合わせの目安で、合格のしやすさの保証ではありません。総合型・推薦では出願資格を満たす人同士の競争になること、倍率は年度で動くこともあわせて見てください。"),
            ("五角形が付いていない方式があるのはなぜですか？",
             "根拠になる公表データ（倍率・合格最低点・志願者数）が3軸分そろっていないためです。数値が公表されていない方式に、推測で星を付けることはしません。データが追加されれば対象を広げます。"),
            ("偏差値は使っていますか？",
             "使っていません。5軸はすべて、各大学が公表した入試結果と公式要項の科目数から採点しています。予備校の偏差値は大学の公式データではないため、この穴場度には混ぜていません。"),
            ("認知度はどうやって測っていますか？",
             "直接は測れないため、志願者数を代理指標にしています。志願者が少ない方式ほど知られていないとみなす考え方で、大学の規模や募集人員の影響を受ける点は限界として明記しています。"),
        ],
    )


# --------------------------------------------------------------------------- #
# 大学ページ等への節追加
# --------------------------------------------------------------------------- #

def uni_section(uni, heading_note=""):
    items = [i for i in ITEMS if i["uni"] == uni]
    if not items:
        return None
    charted = [i for i in items if i["anaba"] is not None]
    body = score_table(items, f"{uni}の穴場度（五角形・大学公表データから算出）")
    charts = ""
    for i in sorted(charted, key=lambda x: -x["anaba"])[:2]:
        charts += chart_block(i)
    note = ('<p>採点方法は<a href="/specialty/anaba-shihyo/">穴場度の決め方</a>で全て公開しています。'
            '穴場度は合格のしやすさの保証ではありません。</p>')
    return (f"<h2>穴場度で見る{uni}の方式（五角形）</h2>{heading_note}{charts}{reading_guide()}{body}{note}")


UNI_PAGES = [
    ("specialty/kyodai/index.html", "r438-kyodai-radar", "京都大学"),
    ("specialty/osaka-gaikokugo/index.html", "r438-osaka-gaikokugo-radar", "大阪大学"),
    ("specialty/gakushuin/index.html", "r438-gakushuin-radar", "学習院大学"),
    ("specialty/chuo/index.html", "r438-chuo-radar", "中央大学"),
    ("specialty/chuo-bungaku/index.html", "r438-chuo-bungaku-radar", "中央大学"),
    ("specialty/hosei/index.html", "r438-hosei-radar", "法政大学"),
    ("specialty/hosei-keizai/index.html", "r438-hosei-keizai-radar", "法政大学"),
    ("specialty/aoyama-gakuin/index.html", "r438-aoyama-radar", "青山学院大学"),
    ("specialty/rikkyo/index.html", "r438-rikkyo-radar", "立教大学"),
    ("specialty/doshisha/index.html", "r438-doshisha-radar", "同志社大学"),
    ("specialty/meiji/index.html", "r438-meiji-radar", "明治大学"),
    ("specialty/kwansei-gakuin/index.html", "r438-kwansei-radar", "関西学院大学"),
    ("specialty/ritsumeikan/index.html", "r438-ritsumeikan-radar", "立命館大学"),
    ("specialty/kansai/index.html", "r438-kansai-radar", "関西大学"),
]

# chuo 本体ページは法学部のみ、chuo-bungaku は文学部のみに絞る
UNI_FILTER = {
    "specialty/chuo/index.html": lambda i: i["fac"] == "法学部",
    "specialty/chuo-bungaku/index.html": lambda i: i["fac"] == "文学部",
    "specialty/hosei/index.html": lambda i: i["fac"] != "経済学部",
    "specialty/hosei-keizai/index.html": lambda i: i["fac"] == "経済学部",
    "specialty/osaka-gaikokugo/index.html": lambda i: i["fac"] == "外国語学部",
}


def filtered_uni_section(rel, uni):
    items = [i for i in ITEMS if i["uni"] == uni]
    f = UNI_FILTER.get(rel)
    if f:
        items = [i for i in items if f(i)]
    if not items:
        return None
    charted = [i for i in items if i["anaba"] is not None]
    body = score_table(items, f"{uni}の穴場度（五角形・大学公表データから算出）")
    charts = ""
    for i in sorted(charted, key=lambda x: -x["anaba"])[:2]:
        charts += chart_block(i)
    note = ('<p>採点方法は<a href="/specialty/anaba-shihyo/">穴場度の決め方</a>で全て公開しています。'
            '穴場度は合格のしやすさの保証ではありません。</p>')
    return f"<h2>穴場度で見る方式の数値（五角形）</h2>{charts}{reading_guide()}{body}{note}"


def wire_all():
    # 新規ページ
    d = shihyo_page()
    out = PUBLIC / "specialty" / d["slug"] / "index.html"
    if out.exists():
        print("already built:", d["slug"])
    else:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(build_page(d, TEMPLATE.read_text(encoding="utf-8")), encoding="utf-8")
        print("built:", d["slug"])

    # 大学ページへの節追加
    for rel, marker, uni in UNI_PAGES:
        sec = filtered_uni_section(rel, uni)
        if sec is None:
            print("skip (no items):", rel)
            continue
        insert_before_main_end(rel, marker, f'<!-- {marker} --><section id="{marker}">{sec}</section>')

    # 旧帝大文系の穴場ページ
    kyodai_ningen = next(i for i in CHARTED if i["uni"] == "京都大学" and i["dep"] == "人間健康科学科")
    sec = ('<h2>穴場度で見る：京都大学・人間健康科学科（五角形）</h2>'
           "<p>このページで取り上げた方式のうち、五角形の根拠データ（倍率・最低点率・志願者数）がそろっているのは京都大学の人間健康科学科です。大阪大学外国語学部は合格最低点率のみのため2軸にとどまり、五角形は付けていません。北海道大学・東北大学・名古屋大学法学部は科目数だけが確認できているため、総合は付けません。</p>"
           + score_table([i for i in ITEMS if i["uni"] in ("京都大学", "大阪大学")],
                         "国立の穴場度（五角形・大学公表データから算出）")
           + chart_block(kyodai_ningen)
           + '<p>採点方法は<a href="/specialty/anaba-shihyo/">穴場度の決め方</a>で公開しています。</p>')
    insert_before_main_end("specialty/kyutei-bunkei-anaba/index.html", "r438-kyutei-radar",
                           f'<!-- r438-kyutei-radar --><section id="r438-kyutei-radar">{sec}</section>')

    # 総合マップ: ピックアップ
    picks = []
    for key in ["京都大学 医学部 人間健康科学科", "中央大学 文学部 英語文学文化専攻 学部別選抜",
                "東洋大学 法学部 企業法学科"]:
        for i in CHARTED:
            if i["name"].startswith(key):
                picks.append(i)
                break
    sec = ('<h2>穴場度のピックアップ</h2>'
           "<p>倍率・最低点・科目数・志願者数を5軸で採点する「穴場度」から、代表例を示します。穴場度の付け方と、全対象の一覧は"
           '<a href="/specialty/anaba-shihyo/">穴場度の決め方</a>にまとめています。</p>'
           + "".join(chart_block(i) for i in picks))
    insert_before_main_end("specialty/daigaku-map/index.html", "r438-map-radar",
                           f'<!-- r438-map-radar --><section id="r438-map-radar">{sec}</section>')

    # 総合型ページ: 指標の注記
    sec = ('<h2>穴場度について（総合型・推薦の扱い）</h2>'
           "<p>このサイトでは、方式ごとに5軸（倍率の低さ・科目負担の軽さ・受験者層のレベル・最低点の低さ・認知度の低さ）で採点する"
           '<a href="/specialty/anaba-shihyo/">穴場度</a>を使っています。総合型・推薦は、大学が公表する数値が実質倍率と志願者数に限られる方式が多く、'
           "このページの実例も軸が2つ以下にとどまるため、五角形と総合の穴場度は付けていません。倍率の数値そのものは上の表のとおりです。"
           "合格最低点まで公表されている一般選抜の方式から、順に五角形を広げています。</p>")
    insert_before_main_end("specialty/sogogata-anaba/index.html", "r438-sogogata-radar",
                           f'<!-- r438-sogogata-radar --><section id="r438-sogogata-radar">{sec}</section>')

    # 早慶科目比較: 指標なしの明記
    sec = ('<h2>穴場度について（早慶の扱い）</h2>'
           "<p>このサイトの<a href=\"/specialty/anaba-shihyo/\">穴場度</a>は、大学が公表した実質倍率・合格最低点率・志願者数がそろう方式にだけ付けています。"
           "早稲田大学・慶應義塾大学は、方式別の合格最低点や志願者数の公表データが現時点ではそろっていないため、このページの方式には五角形を付けていません。"
           "科目の要否（このページの比較）は公式要項で確認できる事実として、そのまま使えます。公表データがそろえば対象に加えます。</p>")
    insert_before_main_end("specialty/sokei-kamoku/index.html", "r438-sokei-radar",
                           f'<!-- r438-sokei-radar --><section id="r438-sokei-radar">{sec}</section>')


def main():
    wire_all()
    print(f"items={len(ITEMS)} charted={len(CHARTED)} unrated={len(UNRATED)} noaxis={len(NOAXIS)}")


if __name__ == "__main__":
    main()
