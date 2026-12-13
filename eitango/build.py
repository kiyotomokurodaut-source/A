#!/usr/bin/env python3
"""src/*.txt を検査して words.json を作る（標準ライブラリのみ）。

1行1語:  単語|品詞|コアイメージ|意味1／意味2|英例文（*対象語*）|和訳|語源・派生（任意）
ファイル名の先頭 s1〜s4 がステージ。# で始まる行と空行は無視。
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent
POS = {"動", "名", "形", "副", "前", "接", "助"}
errors, seen, rows = [], {}, []

for f in sorted((ROOT / "src").glob("s[1-4]_*.txt")):
    stage = int(f.name[1])
    for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        p = [x.strip() for x in line.split("|")]
        where = f"{f.name}:{n}"
        if len(p) == 6:
            p.append("")
        if len(p) != 7:
            errors.append(f"{where}: 項目数{len(p)} {line[:40]}")
            continue
        w, pos, core, mean, en, ja, note = p
        key = w.lower()
        if key in seen:
            errors.append(f"{where}: 重複 {w}（{seen[key]}）")
            continue
        seen[key] = where
        if not all(c in POS for c in pos.split("・")):
            errors.append(f"{where}: 品詞 {pos}")
        if "ダミー" in line or not re.fullmatch(r"[A-Za-z][A-Za-z\-' ]*", w):
            errors.append(f"{where}: 不正な見出し語 {w}")
        if not (core and mean and en and ja):
            errors.append(f"{where}: 空欄あり {w}")
        if len(re.findall(r"\*[^*]+\*", en)) != 1:
            errors.append(f"{where}: 例文の*印 {w}")
        rows.append([w, pos, core, mean, en, ja, note, stage])

if errors:
    print("\n".join(errors))
    sys.exit(1)

out = ROOT / "words.json"
out.write_text("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n", encoding="utf-8")
by = {s: sum(1 for r in rows if r[7] == s) for s in (1, 2, 3, 4)}
print(f"OK {len(rows)}語  " + "  ".join(f"S{s}:{c}" for s, c in by.items()) + f"  {out.stat().st_size//1024}KB")

# 塾サイト（Netlify の public/）へ配信用にコピーする。
# public/eitango/ は生成物なので直接編集せず、eitango/ 側を直してこのスクリプトを実行する。
import shutil
site = ROOT.parent / "public" / "eitango"
if site.parent.is_dir():
    site.mkdir(exist_ok=True)
    for src, name in (("index.html", "index.html"), ("words.json", "words.json"), ("promo/og.png", "og.png")):
        shutil.copyfile(ROOT / src, site / name)
    print(f"→ {site.relative_to(ROOT.parent)}/ に index.html・words.json・og.png をコピー")
