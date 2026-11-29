#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r55（2026-11-29）第33弾: 学校関係者・進路指導向けの1枚案内PDFを作る。

    python3 tools/make_school_guide_r33.py            # 生成
    python3 tools/make_school_guide_r33.py --check    # 生成せず、条件だけ確認

出力: public/downloads/kuroda-juku-school-guide-r33.pdf（A4・1ページ・100KB以下）

* 料金・指導形態・連絡先はサイトの正本（build.py の PRICING、/pricing/、/contact/）と
  同じ値だけを書く。ここで新しい事実を作らない。
* 紙で配る前提なので、URLは短く・そのまま打ちやすい形にし、QRは入れない。
* 日本語フォントは環境の IPAゴシック（/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf）。
  サブセット埋め込みで1ページ100KB以下に収める。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (KeepTogether, Paragraph, SimpleDocTemplate, Spacer,
                                Table, TableStyle)

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/downloads/kuroda-juku-school-guide-r33.pdf"
FONT = "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf"
FONT_B = "/usr/share/fonts/opentype/ipafont-gothic/ipagp.ttf"

SITE = "https://kurodaschool.jp"
UPDATED = "2026年11月"

# 料金は build.py の PRICING と同じ値（税込・月4セット）
PLANS = [
    ("面談のみ（月4回・30分）", "24,000円"),
    ("授業のみ（週1回・90分）", "30,000円"),
    ("面談＋授業（週1回）", "54,990円"),
    ("面談＋授業（週2回）", "79,990円"),
    ("面談＋授業（週3回）", "104,990円"),
]
SINGLE = [
    ("答案添削（1答案）", "3,000円"),
    ("スポット相談（60分）", "12,000円"),
]


def styles():
    base = ParagraphStyle(
        "base", fontName="IPA", fontSize=8.6, leading=12.2, alignment=TA_LEFT,
        textColor=colors.HexColor("#1c1917"), spaceAfter=2,
    )
    h1 = ParagraphStyle("h1", parent=base, fontName="IPA", fontSize=15, leading=19,
                        textColor=colors.HexColor("#0f172a"), spaceAfter=4)
    lead = ParagraphStyle("lead", parent=base, fontSize=9.2, leading=13.4,
                          spaceAfter=5)
    h2 = ParagraphStyle("h2", parent=base, fontName="IPA", fontSize=10.2, leading=13,
                        textColor=colors.HexColor("#0f172a"), spaceBefore=5, spaceAfter=2)
    small = ParagraphStyle("small", parent=base, fontSize=7.4, leading=10,
                           textColor=colors.HexColor("#44403c"))
    return base, h1, lead, h2, small


def subset_font(src: str, dst: Path) -> Path:
    """この1枚で使う文字だけに絞ったTTFを作る（1ページ100KB以下に収めるため）。"""
    import ast
    from fontTools import subset

    chars = set(chr(c) for c in range(0x20, 0x7F))
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            chars.update(node.value)
    opts = subset.Options()
    opts.layout_features = []
    opts.hinting = False
    opts.desubroutinize = True
    opts.name_IDs = ["*"]
    opts.notdef_outline = True
    opts.drop_tables += ["GSUB", "GPOS", "GDEF", "DSIG", "kern", "VORG"]
    font = subset.load_font(src, opts)
    subsetter = subset.Subsetter(options=opts)
    subsetter.populate(text="".join(sorted(chars)))
    subsetter.subset(font)
    subset.save_font(font, str(dst), opts)
    return dst


def build(path: Path) -> None:
    sub = subset_font(FONT, path.with_suffix(".font.ttf"))
    pdfmetrics.registerFont(TTFont("IPA", str(sub)))
    pdfmetrics.registerFont(TTFont("IPAB", FONT_B))
    base, h1, lead, h2, small = styles()

    doc = SimpleDocTemplate(
        str(path), pagesize=A4,
        leftMargin=15 * mm, rightMargin=15 * mm, topMargin=13 * mm, bottomMargin=12 * mm,
        title="黒田塾 学校関係者・進路指導の先生方へ（1枚案内）",
        author="黒田塾（黒田清友）", subject="学校関係者・進路指導向け案内",
        creator="kurodaschool.jp",
        pageCompression=1,
    )
    story = [
        Paragraph("黒田塾　学校関係者・進路指導の先生方へ", h1),
        Paragraph(
            "東京大学教育学部卒の黒田清友が、一人で指導を担当するオンライン専業の個別指導塾です。"
            "教室・校舎は持たず、全国47都道府県から同じ内容・同じ料金で受講できます。"
            "学校の指導方針を前提に、答案の見方と学習計画の立て方だけを補う使い方をしています。", lead),

        Paragraph("塾の概要", h2),
        Paragraph(
            "・代表: 黒田清友（東京大学文科二類に現役合格、東京大学教育学部卒業）。全回を本人が担当し、講師の交代はありません。<br/>"
            "・形態: オンライン専業。指導はビデオ通話またはテキスト（答案は撮影して共有）。通塾・対面指導は行いません。<br/>"
            "・対象: 中学受験・大学受験（高校生・浪人生）。大学二次試験レベルの理科は指導対象外です。<br/>"
            "・科目: 英語・数学（算数）・国語・社会・小論文・面接。", base),

        Paragraph("指導の内容", h2),
        Paragraph(
            "・個別授業（90分）: 答案を前に、どこで失点しているかを科目ごとに分け、次の一手を決めます。<br/>"
            "・週次の面談（30分）: 計画と実際を比べ、終わらなかった理由を量・難度・時間に分けて翌週に反映します。<br/>"
            "・答案添削: 返却に「次に直す一点」を添えます。単発の添削だけでも依頼できます。<br/>"
            "・小論文・志望理由書・面接: 総合型選抜・学校推薦型選抜の準備にも対応します。", base),

        Paragraph("料金（税込）", h2),
    ]

    rows = [["継続受講（月額・月4セット）", "料金"]] + [[a, b] for a, b in PLANS]
    t1 = Table(rows, colWidths=[105 * mm, 30 * mm], hAlign="LEFT")
    t1.setStyle(TableStyle([
        ("FONT", (0, 0), (-1, -1), "IPA", 8.2),
        ("FONT", (0, 0), (-1, 0), "IPA", 8.2),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f1f5f9")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#cbd5e1")),
        ("ALIGN", (1, 0), (1, -1), "RIGHT"),
        ("TOPPADDING", (0, 0), (-1, -1), 1.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1.6),
    ]))
    story += [t1, Spacer(1, 2)]

    rows2 = [["単発メニュー", "料金"]] + [[a, b] for a, b in SINGLE]
    rows2.append(["年間一括（12か月前払い）", "2か月分無料"])
    t2 = Table(rows2, colWidths=[105 * mm, 30 * mm], hAlign="LEFT")
    t2.setStyle(TableStyle([
        ("FONT", (0, 0), (-1, -1), "IPA", 8.2),
        ("FONT", (0, 0), (-1, 0), "IPA", 8.2),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f1f5f9")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#cbd5e1")),
        ("ALIGN", (1, 0), (1, -1), "RIGHT"),
        ("TOPPADDING", (0, 0), (-1, -1), 1.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1.6),
    ]))
    story += [t2, Spacer(1, 2),
              Paragraph("志望校や地域によって料金が変わることはありません。入塾は任意で、面談だけの利用もできます。", small)]

    story += [
        Paragraph("生徒・保護者の方からの相談", h2),
        Paragraph(
            "・無料の受験戦略診断（30分）: 志望校・現在の答案・模試の結果をうかがい、次に優先することを整理します。<br/>"
            "・連絡方法: サイトのフォームまたはLINE。通話が苦手な場合はテキストのみでも進められます。返信は原則24時間以内です。<br/>"
            "・勧誘はしません。相談だけ、単発添削だけの利用も受け付けています。", base),

        Paragraph("学校関係者の方との連携", h2),
        Paragraph(
            "・単発の答案添削から始められます。学校の模試・課題の答案をそのままお送りいただければ、"
            "「次に直す一点」を添えて返します。<br/>"
            "・生徒の答案・成績・志望校の情報は、本人と保護者の同意の範囲で共有いただいた分だけを使います。<br/>"
            "・学校の指導計画を前提にするため、塾から別の教材を大量に追加することはしません。", base),

        Paragraph("進路指導でよく聞かれる3点", h2),
        Paragraph(
            "・費用は: 継続受講は月額5プラン（24,000円〜104,990円・税込・月4セット）、"
            "単発は答案添削1答案3,000円、スポット相談60分12,000円です。年間一括は2か月分無料。<br/>"
            "・学校や予備校と重なるとき: 先方の進度を前提に、不足している部分と答案の直し方だけを設計します。"
            "教材を大量に追加することはしません。<br/>"
            "・推薦・総合型の準備: 志望理由書・小論文・面接に対応します。評定や出願条件の確認は、"
            "学校の先生と生徒・保護者の間で決めていただく前提です。", base),

        Spacer(1, 3),
        Paragraph(
            f"問い合わせ: {SITE}/contact/　｜　料金の詳細: {SITE}/pricing/　｜　指導の考え方: {SITE}/about/<br/>"
            f"保護者向け案内: {SITE}/for-parents/　｜　中学受験: {SITE}/junior-high-exam/　｜　大学受験: {SITE}/university-exam/", small),
        Paragraph(
            f"オンライン専業のため、教室への訪問・対面での面談は行っていません。合格は保証しません。"
            f"料金・内容は{UPDATED}時点のものです（最新はサイトで確認してください）。", small),
    ]

    doc.build(story)
    path.with_suffix(".font.ttf").unlink(missing_ok=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if args.check:
        if not OUT.is_file():
            print("missing", OUT)
            return 1
        print(f"{OUT.name}: {OUT.stat().st_size} bytes")
        return 0
    OUT.parent.mkdir(parents=True, exist_ok=True)
    build(OUT)
    size = OUT.stat().st_size
    print(f"wrote {OUT.relative_to(ROOT)} ({size} bytes)")
    if size > 100_000:
        print("ERROR: over 100KB", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
