#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第79弾（2026-12-17）: 比較表HTML（guide-table）の破損を全数修復する。

    python3 tools/s79_tables.py           # 修復（冪等）
    python3 tools/s79_tables.py --check   # 書かずに点検だけ行い、残っていれば exit 1
    python3 tools/s79_tables.py --report  # 対応表だけ表示

## 何が壊れていたか
`tools/ledger_r46_common.py` などの `tbl(caption, head, widths, rows)` は、行のセルを
`"".join(cells)` で連結するだけで、`str` を `<td>` で包まない。行データを
`[td("明治大学", True), "学部別入試と…", "志望学部の…"]` の形で渡した箇所では、
2列目と3列目が `<td>` の外に出て、**見出しだけの表・明細セルが空の表**として描画されていた。

## どう直すか
壊れた `<table>` の caption を手がかりに、生成元（`tools/*.py` の `tbl(...)` 呼び出し）から
行データを AST で取り出し、各セルを `<td>` で包んだ正しい `<tbody>` を組み直して、
その表の `<tbody>` だけを差し替える。ページの他の部分（本文・見出し・JSON-LD）は触らない。

検証: 生成元の行データから作った「セル文字列の連結」が、現在の壊れた行のテキストと
一致することを確かめてから差し替える（一致しなければ触らずに報告）。
"""
from __future__ import annotations

import argparse
import ast
import collections
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TOOLS = ROOT / "tools"

NOWRAP = ' style="white-space:nowrap"'


# ---------------------------------------------------------------- AST helpers
def _ev(node: ast.AST, env: dict, depth: int = 0):
    """小さな式だけを評価する（文字列・+・f-string・td()・モジュール定数）。"""
    if depth > 8:
        return None
    if isinstance(node, ast.Constant):
        return node.value if isinstance(node.value, (str, bool)) else None
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        a = _ev(node.left, env, depth + 1)
        b = _ev(node.right, env, depth + 1)
        return a + b if isinstance(a, str) and isinstance(b, str) else None
    if isinstance(node, ast.JoinedStr):
        parts = []
        for v in node.values:
            if isinstance(v, ast.Constant) and isinstance(v.value, str):
                parts.append(v.value)
            elif isinstance(v, ast.FormattedValue):
                x = _ev(v.value, env, depth + 1)
                if not isinstance(x, str):
                    return None
                parts.append(x)
            else:
                return None
        return "".join(parts)
    if isinstance(node, ast.Name) and node.id in env:
        return _ev(env[node.id], env, depth + 1)
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        fid = node.func.id
        if fid == "td":
            if not node.args:
                return None
            txt = _ev(node.args[0], env, depth + 1)
            if not isinstance(txt, str):
                return None
            nw = (len(node.args) > 1 and isinstance(node.args[1], ast.Constant)
                  and node.args[1].value is True)
            return f"<td{NOWRAP if nw else ''}>{txt}</td>"
        return None
    return None


# 生成後に別のスプリントが文面を書き換えた表は、生成元と一致しない。現在のページの文面から
# 列を復元して直す（「範囲」「備考」の切れ目は本文の語尾「…まで」で判断した）。
MANUAL_ROWS: dict[str, list[list[str]]] = {
    "黒田塾で指導できる範囲": [
        ['<td style="white-space:nowrap">英語</td>', "<td>中学受験・高校受験・大学受験（二次の記述を含む）</td>", "<td>長文・英作文・要約・和訳</td>"],
        ['<td style="white-space:nowrap">数学</td>', "<td>中学受験・高校受験・大学受験（二次の記述を含む）</td>", "<td>医学部の数学は配点が高い学部がある</td>"],
        ['<td style="white-space:nowrap">国語</td>', "<td>中学受験・高校受験・大学受験（二次の記述を含む）</td>", "<td>現代文・古文・漢文</td>"],
        ['<td style="white-space:nowrap">社会</td>', "<td>高校受験・大学受験（地歴・公民）</td>", "<td>論述の添削を含む</td>"],
        ['<td style="white-space:nowrap">小論文・面接</td>', "<td>大学受験（医学部の面接を含む）</td>", "<td>志望理由・資料読解・受け答え</td>"],
        ['<td style="white-space:nowrap">理科</td>', "<td>中学受験・高校受験と、大学受験の基礎科目（物理基礎・化学基礎・生物基礎・地学基礎）まで</td>", "<td>大学二次試験レベルは対象外</td>"],
    ],
}


def load_sources() -> dict[str, list[tuple[str, list[list[str]]]]]:
    """caption -> [(生成元ファイル名, [[セルHTML, ...], ...]), ...]"""
    out: dict[str, list[tuple[str, list[list[str]]]]] = collections.defaultdict(list)
    for f in sorted(TOOLS.glob("*.py")):
        src = f.read_text(encoding="utf-8", errors="ignore")
        try:
            tree = ast.parse(src)
        except SyntaxError:
            continue
        env: dict[str, ast.AST] = {}
        for n in tree.body:
            if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
                env[n.targets[0].id] = n.value
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call):
                continue
            fn = node.func
            name = fn.id if isinstance(fn, ast.Name) else (fn.attr if isinstance(fn, ast.Attribute) else "")
            if name not in ("tbl", "table"):
                continue
            cap = _ev(node.args[0], env) if node.args else None
            for kw in node.keywords:
                if kw.arg == "caption":
                    cap = _ev(kw.value, env)
            if not isinstance(cap, str):
                continue
            rowsnode = None
            for kw in node.keywords:
                if kw.arg == "rows":
                    rowsnode = kw.value
            if rowsnode is None and len(node.args) >= 4:
                rowsnode = node.args[3]
            if not isinstance(rowsnode, (ast.List, ast.Tuple)):
                continue
            rows: list[list[str]] = []
            ok = True
            for elt in rowsnode.elts:
                if not isinstance(elt, (ast.List, ast.Tuple)):
                    ok = False
                    break
                cells: list[str] = []
                for c in elt.elts:
                    v = _ev(c, env)
                    if not isinstance(v, str):
                        ok = False
                        break
                    cells.append(v if v.startswith("<td") else f"<td>{v}</td>")
                if not ok:
                    break
                rows.append(cells)
            if ok and rows:
                out[cap.strip()].append((f.name, rows))
    return out


# ---------------------------------------------------------------- HTML helpers
TABLE_RE = re.compile(r"<table\b.*?</table>", re.S)
ROW_RE = re.compile(r"<tr\b.*?</tr>", re.S)
TBODY_RE = re.compile(r"(<tbody>)(.*?)(</tbody>)", re.S)


def text_of(fragment: str) -> str:
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", fragment))


def row_is_broken(row: str) -> bool:
    rest = re.sub(r"<(td|th)\b.*?</\1>", "", row, flags=re.S)
    rest = re.sub(r"</?tr[^>]*>", "", rest)
    return bool(text_of(rest))


def scan_page(raw: str) -> list[tuple[str, str]]:
    """壊れた表だけを (caption, table HTML) で返す。"""
    out = []
    for m in TABLE_RE.finditer(raw):
        t = m.group(0)
        if not any(row_is_broken(r) for r in ROW_RE.findall(t)):
            continue
        cap = re.search(r"<caption>(.*?)</caption>", t, re.S)
        out.append((text_of(cap.group(1)) if cap else "", t))
    return out


def build_tbody(rows: list[list[str]]) -> str:
    return "".join("<tr>" + "".join(cells) + "</tr>" for cells in rows)


def repair_table(table: str, rows: list[list[str]]) -> str | None:
    """caption と行データが一致する表の tbody を組み直す。一致しなければ None。"""
    m = TBODY_RE.search(table)
    if not m:
        return None
    current_rows = [r for r in ROW_RE.findall(m.group(2))]
    if len(current_rows) != len(rows):
        return None
    for cur, new in zip(current_rows, rows):
        if text_of(cur) != text_of("".join(new)):
            return None
    new_tbody = build_tbody(rows)
    return table[: m.start(2)] + new_tbody + table[m.end(2):]


def apply(dry_run: bool) -> tuple[int, int, list[str], list[str]]:
    sources = load_sources()
    fixed_tables = 0
    fixed_rows = 0
    changed_files: list[str] = []
    unresolved: list[str] = []
    for f in sorted(PUBLIC.rglob("*.html")):
        raw = f.read_text(encoding="utf-8")
        broken = scan_page(raw)
        if not broken:
            continue
        new_raw = raw
        touched = False
        for cap, table in broken:
            n_rows = len(ROW_RE.findall(TBODY_RE.search(table).group(2))) if TBODY_RE.search(table) else 0
            cands = sources.get(cap, [])
            if cap in MANUAL_ROWS:
                cands = [("manual", MANUAL_ROWS[cap])] + cands
            done = False
            for _src, rows in cands:
                rebuilt = repair_table(table, rows)
                if rebuilt is None:
                    continue
                new_raw = new_raw.replace(table, rebuilt, 1)
                fixed_tables += 1
                fixed_rows += len(rows)
                touched = True
                done = True
                break
            if not done:
                unresolved.append(f"{f.relative_to(PUBLIC)} :: {cap} ({n_rows}行)")
        if touched and not dry_run:
            f.write_text(new_raw, encoding="utf-8")
            changed_files.append(str(f.relative_to(ROOT)))
        elif touched:
            changed_files.append(str(f.relative_to(ROOT)))
    return fixed_tables, fixed_rows, changed_files, unresolved


def remaining() -> list[str]:
    left: list[str] = []
    for f in sorted(PUBLIC.rglob("*.html")):
        for cap, table in scan_page(f.read_text(encoding="utf-8")):
            left.append(f"{f.relative_to(PUBLIC)} :: {cap}")
    return left


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="修復せずに残存を数える")
    ap.add_argument("--report", action="store_true", help="対応表の表示だけ")
    args = ap.parse_args()

    if args.report:
        for f in sorted(PUBLIC.rglob("*.html")):
            for cap, table in scan_page(f.read_text(encoding="utf-8")):
                print(f"{f.relative_to(PUBLIC)} :: {cap}")
        return 0

    tables, rows, files, unresolved = apply(dry_run=args.check)
    if args.check:
        left = remaining()
        print(f"修復対象: 表 {tables} / 行 {rows} / ページ {len(files)}")
        print(f"未修復: {len(unresolved)} 表")
        for u in unresolved[:20]:
            print("  -", u)
        if left:
            print(f"RESULT: FAIL（壊れた表 {len(left)}）")
            return 1
        print("RESULT: PASS（壊れた表 0）")
        return 0

    print(f"修復: 表 {tables} / 行 {rows} / ページ {len(files)}")
    if unresolved:
        print(f"生成元が見つからない表: {len(unresolved)}")
        for u in unresolved:
            print("  -", u)
    left = remaining()
    print(f"残存: {len(left)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
