#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第49弾: 旧帝大の重複URL `/specialty/kyutei/` を `/specialty/kyutei-juku/` へ一本化する。

    python3 tools/merge_dup_kyutei_r49.py            # 統合（削除・リンク差し替え・301）
    python3 tools/merge_dup_kyutei_r49.py --check    # 変更せず、状態だけ確認

背景:
    本番（origin/main）には `/specialty/kyutei/` と `/specialty/kyutei-juku/` が並んで
    存在し、どちらも「旧帝大対策・塾選び」の同じ意図のページになっている。ローカル
    main では第47弾で `/specialty/kyutei-juku/` を正規（統合先）として内容を厚くして
    あるため、`/specialty/kyutei/` を削除し、301で正規URLへ寄せる。

やること:
    1. origin/main の `/specialty/kyutei/` の見出しが、正規ページのどの見出しに
       対応するかを突き合わせる（対応表はこのファイルに固定）。対応先が消えていたら
       エラーで止める（中身を黙って捨てない）。
    2. 作業ツリーに `public/specialty/kyutei/` があれば削除する（origin をマージした
       あとに実行すると、ここで重複が消える）。
    3. `public/` 配下の HTML・Markdown・TXT・JSON の内部参照 `/specialty/kyutei/` を
       正規URLへ差し替え、更新日を 2026-12-01 にそろえる。
    4. `public/_redirects` に 301 を足す（末尾スラッシュあり・なしの両方）。
    5. 台帳（coordination/seo-keyword-ledger-*）の URL も正規側へ直す。

何度実行しても同じ結果になる。pushはしない。
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-12-01"
DUP = "/specialty/kyutei/"
CANON = "/specialty/kyutei-juku/"

# origin/main の /specialty/kyutei/ の見出し → 正規ページで受けている見出し
TOPIC_MAP = [
    ("旧帝大の対策で、つまずきやすい点", "旧帝大の対策で、つまずきやすい点"),
    ("試験と方式の確認手順", "共通テストの配分と、足切りの確認"),
    ("大学ごとの確認手順：配点・二段階選抜・出題形式", "共通テストの配分と、足切りの確認"),
    ("オンライン専業だからできること", "オンライン専業だからできること"),
    ("黒田塾の旧帝大対策", "黒田塾の旧帝大対策"),
    ("料金について", "料金について"),
    ("確認しておきたいこと", "確認しておきたいこと"),
    ("旧帝大の対策についてよくある質問", "旧帝大の対策についてよくある質問"),
]

TEXT_SUFFIXES = {".html", ".md", ".txt", ".json"}


def origin_html() -> str | None:
    try:
        out = subprocess.run(
            ["git", "show", f"origin/main:public/specialty/kyutei/index.html"],
            cwd=ROOT, capture_output=True, text=True, check=True).stdout
        return out or None
    except subprocess.CalledProcessError:
        return None


def headings(html: str, tag: str = "h2") -> list[str]:
    return [re.sub(r"<[^>]+>", "", h).strip()
            for h in re.findall(rf"<{tag}[^>]*>.*?</{tag}>", html, re.S)]


def bump_dates(raw: str) -> str:
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                 f'<meta content="{TODAY}" name="last-modified"/>', raw, count=1)
    for d in set(re.findall(r'"dateModified": ?"(\d{4}-\d{2}-\d{2})"', raw)):
        raw = raw.replace(f'"dateModified":"{d}"', f'"dateModified":"{TODAY}"')
        raw = raw.replace(f'"dateModified": "{d}"', f'"dateModified": "{TODAY}"')
    return raw


def rewrite_refs() -> list[str]:
    changed: list[str] = []
    for path in sorted(PUBLIC.rglob("*")):
        if not path.is_file() or path.suffix not in TEXT_SUFFIXES:
            continue
        if path.parts[-3:-1] == ("specialty", "kyutei"):  # 削除対象そのもの
            continue
        raw = path.read_text(encoding="utf-8", errors="ignore")
        if DUP not in raw and f'"{DUP.rstrip("/")}"' not in raw:
            continue
        new = raw.replace(DUP, CANON)
        new = new.replace(f'"{CANON.rstrip("/")}"', f'"{CANON}"')  # 念のため
        new = new.replace('"/specialty/kyutei"', f'"{CANON}"')
        new = new.replace("https://kurodaschool.jp/specialty/kyutei\n",
                          f"https://kurodaschool.jp{CANON}\n")
        if new != raw:
            if path.suffix == ".html":
                new = bump_dates(new)
            path.write_text(new, encoding="utf-8")
            changed.append(str(path.relative_to(ROOT)))
    return changed


def rewrite_ledger() -> list[str]:
    changed: list[str] = []
    for name in ("seo-keyword-ledger-all.md", "seo-keyword-ledger-data.json"):
        p = ROOT / "coordination" / name
        if not p.is_file():
            continue
        raw = p.read_text(encoding="utf-8")
        if DUP not in raw:
            continue
        p.write_text(raw.replace(DUP, CANON), encoding="utf-8")
        changed.append(f"coordination/{name}")
    return changed


def ensure_redirects() -> str | None:
    p = PUBLIC / "_redirects"
    raw = p.read_text(encoding="utf-8")
    need = [
        f"{DUP}  {CANON}  301",
        f"{DUP.rstrip('/')}  {CANON}  301",
    ]
    missing = [line for line in need if line not in raw]
    if not missing:
        return None
    block = ("\n# 第49弾: 旧帝大の重複URLを正規ページへ一本化\n" + "\n".join(missing) + "\n")
    p.write_text(raw.rstrip("\n") + "\n" + block, encoding="utf-8")
    return "public/_redirects に301を追加"


def check_dup_dir() -> Path | None:
    d = PUBLIC / "specialty" / "kyutei"
    return d if d.exists() else None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    canon = PUBLIC / "specialty" / "kyutei-juku" / "index.html"
    if not canon.is_file():
        raise SystemExit(f"正規ページがない: {canon}")
    canon_html = canon.read_text(encoding="utf-8")
    canon_heads = headings(canon_html) + headings(canon_html, "h3")
    canon_text = re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", canon_html))

    # 1) 見出しの対応表を検査
    problems = []
    for src, dst in TOPIC_MAP:
        if dst not in canon_heads:
            problems.append(f"正規ページに見出しがない: {dst}（origin側: {src}）")
    if problems:
        for p in problems:
            print("NG", p)
        return 1
    print(f"統合の対応: origin /specialty/kyutei/ の見出し {len(TOPIC_MAP)}件は"
          f"すべて {CANON} 側で受けている")

    o = origin_html()
    if o:
        # 章（h2）だけを突き合わせる。h3の小見出しは、対応する章の中で扱っている。
        # CTA・著者ボックスは全ページ共通の部品なので、突き合わせの対象外。
        skip = ("無料相談", "旧帝大の対策で、いま最優先", "このページの作成者",
                "旧帝大対策は")
        unknown = [h for h in headings(o)
                   if not any(h == src for src, _ in TOPIC_MAP)
                   and not h.startswith(skip)]
        if unknown:
            print("注意: origin側に未対応の章:", unknown)
        else:
            print("origin側の章（h2）はすべて対応表にある")

    dup = check_dup_dir()
    print("作業ツリーの重複ディレクトリ:", "あり（削除する）" if dup else "なし")

    if args.check:
        n = sum(1 for path in PUBLIC.rglob("*")
                if path.is_file() and path.suffix in TEXT_SUFFIXES
                and DUP in path.read_text(encoding="utf-8", errors="ignore"))
        red = (PUBLIC / "_redirects").read_text(encoding="utf-8")
        print(f"重複URLを参照するファイル: {n}件")
        print("301あり:", f"{DUP}  {CANON}  301" in red)
        return 0

    if dup:
        shutil.rmtree(dup)
        print("削除: public/specialty/kyutei/")

    for c in rewrite_refs():
        print("リンク差し替え:", c)
    for c in rewrite_ledger():
        print("台帳:", c)
    note = ensure_redirects()
    if note:
        print(note)

    # 正規ページが重複側の文言を取り込んでいるか（同じ意図の内容が残っているか）
    leftover = [src for src, _ in TOPIC_MAP if src not in canon_text and src not in canon_heads]
    print("対応表のうち正規ページに文字列として見つからない見出し:",
          leftover if leftover else "なし（同義の見出しで受けている）")
    print("完了。build.py で sitemap/llms を再生成してください。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
