#!/usr/bin/env python3
"""r394公開統合: 未公開キュー r386〜r393 (dda9393c2) へ origin/main
第96・97弾 (81b35dc06) を再統合する。

競合HTMLは自側（東大黒田塾併記・sameAs13件・引用ブロック・LINE標準文言・
/review/悪い点先行・タイトル4型・L2対策型）を土台とし、相手側の
base(6c19b7265)->theirs(81b35dc06) チャンク差分（大学説明文誤記修正・
役割分離・結論ファースト等）を、baseチャンクが自側にそのまま残っている
箇所へ移植する。head/JSON-LDチャンクは移植せず、title/description等の
フィールド単位で「相手だけが変えた」場合のみ相手版を採用する。
s96/s97マーカー節は相手の冪等スクリプトで別途再適用する。
生成物（sitemap/llms/feed/.mdミラー）は build.py で再生成する。
"""
from __future__ import annotations

import difflib
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "6c19b7265"
OURS = "dda9393c2"
THEIRS = "81b35dc06"

CHUNK_RE = re.compile(r"(?<=>)\s*(?=<)")


def git_show(rev: str, path: str) -> str:
    try:
        return subprocess.check_output(
            ["git", "show", f"{rev}:{path}"], cwd=ROOT, text=True,
            stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        return ""


def chunks(html: str) -> list[tuple[str, str]]:
    """(直前の区切り空白, チャンク) のリスト。結合で原文を復元できる。"""
    parts = re.split(r"((?<=>)\s*(?=<))", html)
    out = []
    sep = ""
    for i, p in enumerate(parts):
        if i % 2 == 1:
            sep = p
        else:
            out.append((sep, p))
            sep = ""
    return out


def unchunks(cs: list[tuple[str, str]]) -> str:
    return "".join(sep + c for sep, c in cs)


def find_seq(hay: list[tuple[str, str]], needle: list[tuple[str, str]]) -> int:
    if not needle:
        return -1
    hay_t = [c for _s, c in hay]
    needle_t = [c for _s, c in needle]
    first = needle_t[0]
    for i in range(len(hay_t) - len(needle_t) + 1):
        if hay_t[i] == first and hay_t[i:i + len(needle_t)] == needle_t:
            return i
    return -1


FIELD_PATTERNS = [
    (r"<title>(.*?)</title>", "<title>{}</title>"),
    (r'<meta content="(.*?)" name="description"/>',
     '<meta content="{}" name="description"/>'),
    (r'<meta content="(.*?)" property="og:title"/>',
     '<meta content="{}" property="og:title"/>'),
    (r'<meta content="(.*?)" property="og:description"/>',
     '<meta content="{}" property="og:description"/>'),
    (r"<h1[^>]*>(.*?)</h1>", None),  # h1はタグ属性保持のため別処理
]


def field(html: str, pat: str) -> str:
    m = re.search(pat, html, re.S)
    return m.group(1) if m else ""


def transplant(path: str) -> dict:
    base = git_show(BASE, path)
    theirs = git_show(THEIRS, path)
    cur_path = ROOT / path
    cur = cur_path.read_text(encoding="utf-8")
    if not base or not theirs or base == theirs:
        return {"applied": 0, "skipped": 0, "fields": 0}
    stats = {"applied": 0, "skipped": 0, "fields": 0}

    # フィールド単位（相手だけが変えた場合のみ採用）
    for pat, tmpl in FIELD_PATTERNS:
        b, o, t = field(base, pat), field(cur, pat), field(theirs, pat)
        if t and t != b and o == b:
            if tmpl:
                cur = re.sub(pat, tmpl.format(re.escape(t).replace(r"\ ", " ")),
                             cur, count=1, flags=re.S) \
                    if False else cur.replace(
                        re.search(pat, cur, re.S).group(0),
                        tmpl.format(t), 1)
            else:
                m = re.search(pat, cur, re.S)
                cur = cur[:m.start(1)] + t + cur[m.end(1):]
            stats["fields"] += 1

    if cur == theirs:
        return stats
    cb, ct = chunks(base), chunks(theirs)
    sm = difflib.SequenceMatcher(
        None, [c for _s, c in cb], [c for _s, c in ct], autojunk=False)
    # 後ろから適用して位置ずれを避けるため、まず全オペコードを集める
    ops = [op for op in sm.get_opcodes() if op[0] != "equal"]
    for tag, i1, i2, j1, j2 in ops:
        base_seq = cb[i1:i2]
        theirs_seq = ct[j1:j2]
        joined_base = "".join(c for _s, c in base_seq)
        # head / JSON-LD / 日付のみのチャンクは移植しない
        if "<title>" in joined_base or "application/ld+json" in joined_base:
            stats["skipped"] += 1
            continue
        if tag == "insert":
            # 直前のbaseチャンクをアンカーにする
            if i1 == 0:
                stats["skipped"] += 1
                continue
            anchor = cb[i1 - 1]
            cc = chunks(cur)
            idx = find_seq(cc, [anchor])
            if idx < 0:
                stats["skipped"] += 1
                continue
            cc[idx + 1:idx + 1] = theirs_seq
            cur = unchunks(cc)
            stats["applied"] += 1
            continue
        cc = chunks(cur)
        idx = find_seq(cc, base_seq)
        if idx < 0:
            stats["skipped"] += 1
            continue
        cc[idx:idx + len(base_seq)] = theirs_seq
        cur = unchunks(cc)
        stats["applied"] += 1

    # 引用ブロック等に複写された東洋テンプレ誤記を、相手側の修正済み
    # 説明文（trait）で置換する
    trap = re.compile(
        r"[^<>。]*は東京都文京区に本部を置き、埼玉県川越市などに"
        r"キャンパスを持つ私立大学です。文学部・経済学部・経営学部・"
        r"法学部・社会学部・理工学部など幅広い学部を展開します。")
    if trap.search(cur) and "specialty/toyo" not in path:
        plain = re.sub(r"<[^>]+>", "", theirs)
        m = re.search(r"更新日：[^。]*?日\s*([^。]*。[^。]*。)このページでは",
                      plain)
        if m:
            cur = trap.sub(m.group(0), cur)
            stats["applied"] += 1

    if cur != cur_path.read_text(encoding="utf-8"):
        cur_path.write_text(cur, encoding="utf-8")
    return stats


def main() -> int:
    changed = subprocess.check_output(
        ["git", "diff", "--name-only", BASE, THEIRS, "--", "public/"],
        cwd=ROOT, text=True).splitlines()
    html_files = [p for p in changed if p.endswith(".html")]
    total = {"applied": 0, "skipped": 0, "fields": 0}
    for path in html_files:
        # 非競合で既にマージ済みのファイルは現行=theirsなので差分なしで素通り
        s = transplant(path)
        for k in total:
            total[k] += s[k]
        if s["skipped"]:
            print(f"{path}: applied={s['applied']} skipped={s['skipped']} "
                  f"fields={s['fields']}")
    print(f"TOTAL files={len(html_files)} applied={total['applied']} "
          f"skipped={total['skipped']} fields={total['fields']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
