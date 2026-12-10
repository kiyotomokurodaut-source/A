#!/usr/bin/env python3
"""真髄シリーズ 最終監査。

各書について次を検査し、textbooks/AUDIT.md に結果を書く。
  1. PDF が存在し、ページ数が下限以上
  2. LaTeX ログにエラー・未定義参照・未定義命令・欠落文字がない
  3. 必須構成（出題傾向・体系講義・例題・実戦演習・詳細解説・採点基準・チェックリスト）が揃う
  4. 例題2題以上・実戦演習3題以上、各実戦演習に解答・解説・採点基準がある
  5. 採点基準の配点合計が満点表示と一致する
  6. PDF 本文から抽出したテキストに文字化け（U+FFFD）がない
  7. フォントがすべて埋め込まれている
"""
import re, subprocess, sys, pathlib
from build import BOOKS, ROOT, BUILD, PDF

MIN_PAGES = 12
REQUIRED = ["出題傾向の分析", "体系講義", "例題", "実戦演習", "詳細解説・採点基準", "最終チェックリスト"]

def check(bid):
    errs, info = [], {}
    pdf, log = PDF / f"{bid}.pdf", BUILD / f"{bid}.log"
    src = (ROOT / "books" / f"{bid}.tex").read_text(encoding="utf-8")
    if not pdf.exists():
        return ["PDF がない"], info
    out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    pages = int(re.search(r"Pages:\s+(\d+)", out).group(1)); info["pages"] = pages
    if pages < MIN_PAGES: errs.append(f"ページ数不足 {pages}")
    L = log.read_text(encoding="utf-8", errors="replace")
    for pat, msg in [(r"^! ", "LaTeX エラー"), (r"undefined on input line", "未定義参照"),
                     (r"Undefined control sequence", "未定義命令"), (r"Missing character", "欠落文字"),
                     (r"Rerun to get", "再実行が必要")]:
        n = len(re.findall(pat, L, re.M))
        if n: errs.append(f"{msg} {n}件")
    over = [float(x) for x in re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide", L)]
    big = [x for x in over if x > 5]
    info["overfull>5pt"] = len(big)
    if big: errs.append(f"大きな行あふれ {len(big)}件（最大 {max(big):.1f}pt）")
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True).stdout
    for h in REQUIRED:
        if h not in txt: errs.append(f"構成欠落: {h}")
    if "\ufffd" in txt: errs.append("文字化け（U+FFFD）")
    nr, ne = src.count(r"\begin{reidai}"), src.count(r"\begin{enshu}")
    info["例題"], info["演習"] = nr, ne
    if nr < 2: errs.append(f"例題不足 {nr}")
    if ne < 3: errs.append(f"実戦演習不足 {ne}")
    tail = src.split(r"\chapter{詳細解説・採点基準}")[-1]
    blocks = tail.split(r"\section*{")[1:]
    if len(blocks) < ne: errs.append(f"詳細解説の数 {len(blocks)} < 演習数 {ne}")
    total = 0
    for i, b in enumerate(blocks, 1):
        for env in ("kaito", "kaisetsu", "saiten"):
            if r"\begin{%s}" % env not in b: errs.append(f"解説{i}: {env} 欠落")
        m = re.search(r"\\begin\{saiten\}\{(\d+)\}(.*?)\\end\{saiten\}", b, re.S)
        if m:
            full = int(m.group(1)); pts = [int(x) for x in re.findall(r"&\s*(\d+)\s*\\\\", m.group(2))]
            total += full
            if sum(pts) != full: errs.append(f"解説{i}: 配点合計 {sum(pts)} ≠ 満点 {full}")
    info["満点合計"] = total
    fonts = subprocess.run(["pdffonts", str(pdf)], capture_output=True, text=True).stdout.splitlines()[2:]
    notemb = [f for f in fonts if len(f.split()) > 4 and f.split()[-5] != "yes"]
    if notemb: errs.append(f"非埋め込みフォント {len(notemb)}")
    return errs, info

def main():
    want = set(sys.argv[1:])
    rows, bad = [], 0
    for bid, title, univ, subj, core in BOOKS:
        if want and bid not in want: continue
        errs, info = check(bid)
        bad += bool(errs)
        rows.append((bid, title, info, errs))
        print(("PASS " if not errs else "NG   ") + f"{bid:24s} {info}" + ("" if not errs else "  " + "; ".join(errs)))
    if not want:
        md = ["# 真髄シリーズ 最終監査レポート", "", "`python3 textbooks/build.py` が全冊を組版したあと自動で実行する `audit.py` の結果。", "",
              "| No. | 書名 | ページ | 例題 | 演習 | 採点満点合計 | 判定 |", "|---|---|---|---|---|---|---|"]
        for i, (bid, title, info, errs) in enumerate(rows, 1):
            md.append(f"| {i:02d} | {title} | {info.get('pages','-')} | {info.get('例題','-')} | {info.get('演習','-')} | {info.get('満点合計','-')} | {'合格' if not errs else '不合格: ' + '; '.join(errs)} |")
        md += ["", "検査項目: PDF生成・ページ数・LaTeXエラー／未定義参照／欠落文字・5pt超の行あふれ・必須構成の有無・例題と演習の数・各演習の解答／解説／採点基準の有無・配点合計と満点の一致・文字化け・フォント埋め込み。"]
        (ROOT / "AUDIT.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
