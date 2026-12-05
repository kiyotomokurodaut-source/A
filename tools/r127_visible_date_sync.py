#!/usr/bin/env python3
"""r127: Sync visible '内容更新' date to page's own JSON-LD dateModified where they differ.
Idempotent. Only touches pages where a visible date exists and mismatches dateModified."""
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent / "public"
changed=[]
for f in sorted(root.rglob("index.html")):
    t=f.read_text(encoding="utf-8", errors="ignore")
    m=re.search(r'"dateModified":"(\d{4})-(\d{2})-(\d{2})"', t)
    if not m: continue
    y,mo,d=int(m.group(1)),int(m.group(2)),int(m.group(3))
    norm=f"{y}年{mo}月{d}日"
    # replace any 内容更新：<date> not equal to norm
    def repl(mm):
        return mm.group(0) if mm.group(1)==norm else f"内容更新：{norm}"
    nt, n = re.subn(r'内容更新：(\d{4}年\d{1,2}月\d{1,2}日)', repl, t)
    if nt!=t:
        f.write_text(nt, encoding="utf-8")
        changed.append(str(f.relative_to(root)))
print(f"changed={len(changed)}")
for c in changed: print(c)
