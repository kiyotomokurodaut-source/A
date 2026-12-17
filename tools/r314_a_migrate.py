#!/usr/bin/env python3
"""r314 stage A: URL移設・301・エンティティ定義の更新。

- /todai-juku/ -> /online-juku/todai/
- /specialty/sokei-juku/ -> /online-juku/sokei/
- /specialty/march-juku/ -> /online-juku/march/
内部リンクは新URLへ張り替え、旧URLは _redirects で301にする。
エンティティ: org alternateName に2件追加、NAMING_NOTE に小説講座の同名分離を追加、
/about/ の #teacher knowsAbout に3項目追加（/about/ のみ）。
"""
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"

MOVES = [
    ("todai-juku", "online-juku/todai"),
    ("specialty/sokei-juku", "online-juku/sokei"),
    ("specialty/march-juku", "online-juku/march"),
]
URL_REPLACEMENTS = [
    ("/specialty/sokei-juku/", "/online-juku/sokei/"),
    ("/specialty/march-juku/", "/online-juku/march/"),
    ("/todai-juku/", "/online-juku/todai/"),
]


def fail(msg: str) -> None:
    print(f"ERROR: {msg}", file=sys.stderr)
    raise SystemExit(1)


# --- 1. ディレクトリ移設 ---
for src, dst in MOVES:
    s, d = PUBLIC / src, PUBLIC / dst
    if not s.is_dir():
        fail(f"move source missing: {s}")
    if d.exists():
        fail(f"move target already exists: {d}")
    d.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(s), str(d))
    print(f"moved {src} -> {dst}")

# --- 2. URL張り替え（全HTML + build.py） ---
targets = sorted(PUBLIC.rglob("*.html")) + [ROOT / "build.py"]
total = {old: 0 for old, _ in URL_REPLACEMENTS}
for path in targets:
    text = path.read_text(encoding="utf-8")
    orig = text
    for old, new in URL_REPLACEMENTS:
        n = text.count(old)
        if n:
            total[old] += n
            text = text.replace(old, new)
    if text != orig:
        path.write_text(text, encoding="utf-8")
print("url replacements:", total)
for old, n in total.items():
    if n == 0:
        fail(f"no occurrences replaced for {old}")

# --- 3. _redirects ---
red_path = PUBLIC / "_redirects"
red = red_path.read_text(encoding="utf-8")
old_todai_line = "/todai           /todai-juku/           301"
if old_todai_line not in red:
    fail("/todai redirect line not found verbatim")
red = red.replace(old_todai_line, "/todai           /online-juku/todai/    301")
block = """
# r314: 大学群ピラーを /online-juku/ 配下へ移設（旧URLからは301）
/todai-juku/            /online-juku/todai/   301
/todai-juku             /online-juku/todai/   301
/specialty/sokei-juku/  /online-juku/sokei/   301
/specialty/sokei-juku   /online-juku/sokei/   301
/specialty/march-juku/  /online-juku/march/   301
/specialty/march-juku   /online-juku/march/   301
"""
if "/online-juku/todai/" not in red:
    red = red.rstrip("\n") + "\n" + block
red_path.write_text(red, encoding="utf-8")
print("redirects updated")

# --- 4. org alternateName に2件追加（全HTML） ---
OLD_ALT = '"alternateName":["Kuroda School","黒田清友のオンライン個別指導","くろだ塾","黒田清友のオンライン塾"]'
NEW_ALT = '"alternateName":["Kuroda School","黒田清友のオンライン個別指導","くろだ塾","黒田清友のオンライン塾","オンライン塾 黒田塾","大学受験のオンライン塾 黒田塾"]'
count = 0
for path in sorted(PUBLIC.rglob("*.html")):
    text = path.read_text(encoding="utf-8")
    if OLD_ALT in text:
        text = text.replace(OLD_ALT, NEW_ALT)
        path.write_text(text, encoding="utf-8")
        count += 1
print(f"org alternateName updated in {count} files")
if count < 700:
    fail(f"alternateName replaced in only {count} files")

# --- 5. NAMING_NOTE に小説講座の同名分離を追加 ---
OLD_NOTE_PART = "「黒田進学ゼミ」。当塾への問い合わせは"
NEW_NOTE_PART = "「黒田進学ゼミ」、⑤小説講座「黒田塾」（講師は黒田順子）。当塾への問い合わせは"
count = 0
for path in sorted(PUBLIC.rglob("*.html")):
    text = path.read_text(encoding="utf-8")
    if OLD_NOTE_PART in text:
        text = text.replace(OLD_NOTE_PART, NEW_NOTE_PART)
        path.write_text(text, encoding="utf-8")
        count += 1
print(f"naming note updated in {count} files")
if count < 700:
    fail(f"naming note replaced in only {count} files")

# build.py 側の NAMING_NOTE リテラルも合わせる
bp = ROOT / "build.py"
src = bp.read_text(encoding="utf-8")
old_lit = '"④大阪府大阪市生野区の集団指導塾「黒田進学ゼミ」。"'
new_lit = '"④大阪府大阪市生野区の集団指導塾「黒田進学ゼミ」、"\n    "⑤小説講座「黒田塾」（講師は黒田順子）。"'
if src.count(old_lit) != 1:
    fail(f"build.py NAMING_NOTE literal count = {src.count(old_lit)}")
src = src.replace(old_lit, new_lit)
bp.write_text(src, encoding="utf-8")
print("build.py NAMING_NOTE updated")

# --- 6. /about/ の同名分離表に小説講座の行を追加 ---
about = PUBLIC / "about/index.html"
text = about.read_text(encoding="utf-8")
anchor_row = '<tr><td style="white-space:nowrap">黒田進学ゼミ</td>'
if text.count(anchor_row) != 1:
    fail(f"about naming table anchor count = {text.count(anchor_row)}")
new_row = ('<tr><td style="white-space:nowrap">黒田塾（小説講座）</td>'
           '<td>小説・文芸の講座（講師は黒田順子）</td><td>note ほか</td></tr>\n')
text = text.replace(anchor_row, new_row + anchor_row)
about.write_text(text, encoding="utf-8")
print("about naming table row added")

# --- 7. /about/ の #teacher knowsAbout に3項目追加（このファイルのみ） ---
text = about.read_text(encoding="utf-8")
old_ka = ',"浪人生","オンライン個別指導"]'
if text.count(old_ka) != 1:
    fail(f"about teacher knowsAbout tail count = {text.count(old_ka)}")
text = text.replace(old_ka, ',"浪人生","オンライン個別指導","早慶受験","MARCH受験","文系数学","答案添削"]')
about.write_text(text, encoding="utf-8")
print("about teacher knowsAbout extended")
print("stage A done")
