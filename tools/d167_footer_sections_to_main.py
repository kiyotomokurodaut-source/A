#!/usr/bin/env python3
"""d167（2027-01-01）: <footer> の末尾に入り込んでいた本文の節（r400 の wave-f 節、r398/r399/r57x などの
関連リンク節）を、文言も順番も変えずに </main> の直前へ移す。フッター内の本文は検索エンジンにも
AI向けのMarkdown版（main だけを書き出す）にも本文として扱われにくいため。
移すのは、フッター内で最初の <!-- r400:wave-f --> か <section から </footer> 直前までが、
section 要素とコメントだけでできている場合に限る。冪等・--check対応。"""
from __future__ import annotations
import argparse, re
from pathlib import Path

PUB = Path(__file__).resolve().parent.parent / "public"


def only_sections(seg: str) -> bool:
    s = re.sub(r"<!--.*?-->", "", seg, flags=re.S)
    depth = 0; i = 0
    for m in re.finditer(r"<(/?)section\b[^>]*>", s):
        if depth == 0 and s[i:m.start()].strip():
            return False
        depth += -1 if m.group(1) else 1
        if depth < 0:
            return False
        i = m.end()
    return depth == 0 and not s[i:].strip()


def main() -> int:
    ap = argparse.ArgumentParser(); ap.add_argument("--check", action="store_true"); a = ap.parse_args()
    n = 0; skipped = []
    for p in sorted(PUB.rglob("index.html")):
        raw = p.read_text(encoding="utf-8")
        f = raw.find("<footer"); fe = raw.find("</footer>", f); me = raw.rfind("</main>", 0, f if f >= 0 else None)
        if f < 0 or fe < 0 or me < 0:
            continue
        seg = raw[f:fe]
        cands = [k for k in (seg.find("<!-- r400:wave-f -->"), seg.find("<section")) if k >= 0]
        if not cands:
            continue
        k = min(cands)
        # 直前のコメント（<!-- ...:start --> など）は含めない。r400 の目印だけは節と一緒に移す
        body = seg[k:]
        if not only_sections(body):
            skipped.append(str(p.parent.relative_to(PUB))); continue
        n += 1
        if not a.check:
            new = raw[:me] + body.strip() + "\n" + raw[me:f + k] + raw[f + k + len(body):]
            p.write_text(new, encoding="utf-8")
    print(f"d167 footer_sections_to_main: {'未適用' if a.check else '移動'} {n}ページ" + (f" 対象外{len(skipped)}: {skipped[:5]}" if skipped else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
