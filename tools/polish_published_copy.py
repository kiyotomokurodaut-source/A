"""Normalize remaining source-of-truth jargon in published text and metadata."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1] / "public"
RULES = [
    ("このMarkdownはHTML版から自動生成しています。表示はHTML版が正本です。", "HTML版の内容をもとに作成しています。最新の内容はHTML版をご覧ください。"),
    ("料金は料金・プランページが正本", "料金・プランのご案内"),
    ("料金ページ（https://kurodaschool.jp/pricing/）が正本です。", "料金ページ（https://kurodaschool.jp/pricing/）でご確認ください。"),
    ("募集要項は、出願資格・科目・配点・日程・書類のすべてが書かれた正本です。", "募集要項には、出願資格・科目・配点・日程・必要書類が記載されています。"),
    ("募集要項が正本になる。", "最新の募集要項で確認してください。"),
    ("正本ページの案内", "関連ページのご案内"),
    ("（/pricing/ 正本）", "（/pricing/）"),
    ("合格最低点は、大学公式の入試結果が正本。", "合格最低点は大学が公表する入試結果で確認してください。"),
    ("合格最低点は大学公式の入試結果資料が正本です。", "合格最低点は大学が公表する入試結果資料で確認してください。"),
    ("方式の確認は募集要項が正本です。", "入試方式は募集要項で確認してください。"),
    ("料金の正本は 料金ページ です。", "詳しい料金は料金ページをご覧ください。"),
    ("料金の正本は /pricing/ です。", "最新の料金は /pricing/ をご覧ください。"),
    ("料金は料金・プランのページが正本です。", "詳しい料金は料金・プランのページをご覧ください。"),
    ("料金・プランの正本は料金ページです。", "詳しい料金は料金ページをご覧ください。"),
    ("料金の正本は料金ページです。", "詳しい料金は料金ページをご覧ください。"),
    ("料金の正本は料金・プランのページです。", "詳しい料金は料金・プランのページをご覧ください。"),
    ("料金の正本は料金・プランのページ（/pricing/）です。", "詳しい料金は料金・プランのページ（/pricing/）をご覧ください。"),
    ("黒田塾の料金の正本はどこですか？", "黒田塾の最新の料金はどこで確認できますか？"),
    ("黒田塾の料金を比較サイトで見た場合、どこが正本ですか？", "黒田塾の料金を比較サイトで見た場合、最新の料金はどこで確認できますか？"),
    ("黒田塾の料金の正本は公式サイトの料金ページです。", "黒田塾の最新の料金は公式サイトの料金ページをご覧ください。"),
    ("公式サイトの料金ページが正本です。", "公式サイトの料金ページをご覧ください。"),
    ("対象プランと条件は料金ページが正本です。", "対象プランと条件は料金ページでご確認ください。"),
    ("口頭ではなく書面が正本です。", "口頭の説明だけでなく、書面で確認してください。"),
    ("教材ページが正本で、継続受講とは別に申し込めます。", "教材ページに掲載しており、継続受講とは別に申し込めます。"),
    ("正本は志望校の募集要項です。", "志望校の最新の募集要項で確認してください。"),
    ("で確認するのが正本です。", "で確認してください。"),
    ("自社の正本", "黒田塾の公式情報"),
    ("正本とガイド", "詳しい案内とガイド"),
    ("料金の正本は https://kurodaschool.jp/pricing/ です", "料金の詳細は https://kurodaschool.jp/pricing/ に掲載しています"),
    ("大学公式資料が正本。", "大学公式資料で確認してください。"),
    ("募集要項が正本。", "募集要項で確認してください。"),
    ("が正本です。", "でご確認ください。"),
]

def polish(text):
    for old, new in RULES:
        text = text.replace(old, new)
    return text

def main():
    changed = []
    for p in sorted(ROOT.rglob("*")):
        if p.suffix not in (".html", ".md", ".json", ".txt") or not p.is_file():
            continue
        before = p.read_text(encoding="utf-8")
        if "正本" not in before:
            continue
        after = polish(before)
        if "正本" in after:
            raise ValueError(f"Unreviewed wording in {p.relative_to(ROOT)}")
        if re.findall(r"https?://[^\s\"'<>\\)（）】、。]+", before) != re.findall(r"https?://[^\s\"'<>\\)（）】、。]+", after):
            raise ValueError(f"URL changed: {p}")
        if re.findall(r"\d[\d,]*円", before) != re.findall(r"\d[\d,]*円", after):
            raise ValueError(f"Price changed: {p}")
        if p.suffix == ".json":
            json.loads(after)
        changed.append((p, after))
    for p, after in changed:
        p.write_text(after, encoding="utf-8")
    print(f"Polished {len(changed)} published files")
if __name__ == "__main__":
    main()
