#!/usr/bin/env python3
"""src/*.txt を検査して words.json を作る（標準ライブラリのみ）。

1行1語:  単語|品詞|コアイメージ|意味1／意味2|英例文（*対象語*）|和訳|語源・派生（任意）
ファイル名の先頭 s1〜s4 がステージ。# で始まる行と空行は無視。

ほかの単語アプリ（toeic/ など）も compile_words / write_words / publish を使う。
"""
import json, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent
POS = {"動", "名", "形", "副", "前", "接", "助", "熟"}


def compile_words(root):
    errors, seen, rows = [], {}, []
    for f in sorted((root / "src").glob("s[1-4]_*.txt")):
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
    return rows


def write_words(root, rows):
    out = root / "words.json"
    out.write_text("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n", encoding="utf-8")
    by = {s: sum(1 for r in rows if r[7] == s) for s in (1, 2, 3, 4)}
    print(f"OK {len(rows)}語  " + "  ".join(f"S{s}:{c}" for s, c in by.items()) + f"  {out.stat().st_size//1024}KB")


def publish(root, name, files):
    """塾サイト（Netlify の public/）へ配信用にコピーする。
    public/<name>/ は生成物なので直接編集せず、元のフォルダを直してビルドする。"""
    site = root.parent / "public" / name
    if not site.parent.is_dir():
        return
    site.mkdir(exist_ok=True)
    for src, dst in files:
        if (root / src).is_file():
            shutil.copyfile(root / src, site / dst)
    print(f"→ public/{name}/ に " + "・".join(d for s, d in files if (root / s).is_file()) + " をコピー")


if __name__ == "__main__":
    write_words(ROOT, compile_words(ROOT))
    publish(ROOT, "eitango", [("index.html", "index.html"), ("words.json", "words.json"), ("promo/og.png", "og.png")])
