#!/usr/bin/env python3
"""d144: 大学×科目ページから、同じ大学のトップページと学部別ページへのリンクを足す。

科目ページ（/specialty/{大学}-{科目}/）の本文末に「{大学}の学部別ページ」を1ブロック置く。
学部ページは、タイトルが同じ大学名で始まるものだけを選ぶ（別大学の取り違えを防ぐ）。
グループページ（旧帝・早慶・MARCH など）と早慶の個別ページは対象外。冪等。
"""
from __future__ import annotations
import argparse, html, re
from pathlib import Path

PUB = Path(__file__).resolve().parent.parent / "public"
SP = PUB / "specialty"
SUB = {"eigo": "英語", "sugaku": "数学", "kokugo": "国語", "nihonshi": "日本史", "sekaishi": "世界史",
       "chiri": "地理", "seikei": "政治・経済", "kobun": "古文", "shoronbun": "小論文"}
SKIP_PREFIX = ("waseda", "keio", "sodai", "sokei", "kyutei", "march", "kankandoritsu", "seisei-meigaku", "nitto", "sankin")
ALIAS = {"kwansei": "kwansei-gakuin"}
MARK_S, MARK_E = "<!-- d144:faculty -->", "<!-- /d144:faculty -->"
TAIL = re.compile(rf"-({'|'.join(SUB)}|suisen|juku|online-juku|taisaku)$")


def title(slug: str) -> str:
    raw = (SP / slug / "index.html").read_text(encoding="utf-8")
    return html.unescape(re.search(r"<title>([^<]+)</title>", raw).group(1)).strip()


def short(t: str) -> str:
    return re.split(r"｜|\|", t)[0].strip()


def plan():
    slugs = sorted(p.name for p in SP.iterdir() if (p / "index.html").exists())
    have = set(slugs)
    jobs = {}
    for s in slugs:
        m = re.match(rf"^(.*?)-({'|'.join(SUB)})$", s)
        if not m or s.startswith(SKIP_PREFIX):
            continue
        p, subj = m.group(1), SUB[m.group(2)]
        hub = next((h for h in (p + "-daigaku", p, ALIAS.get(p, "")) if h in have), None)
        if not hub:
            continue
        nm = re.match(r"^(.+?大学)", title(hub))
        if not nm:
            continue
        univ = nm.group(1)
        facs, seen = [], set()
        for x in slugs:
            if x == s or not (x.startswith(hub + "-") or x.startswith(p + "-")) or TAIL.search(x):
                continue
            t = short(title(x))
            fm = re.match(rf"^{re.escape(univ)}\s*([^（(｜\s]+?(?:学部|学類|学域|学院))", t)
            if fm and fm.group(1) not in seen:
                seen.add(fm.group(1))
                facs.append((x, f"{univ}{fm.group(1)}の対策"))
        if not facs:
            continue
        items = [(hub, f"{univ}の入試対策（大学トップ）")] + facs[:14]
        jobs[s] = (univ, subj, items)
    return jobs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    changed = 0
    jobs = plan()
    for s, (univ, subj, items) in jobs.items():
        path = SP / s / "index.html"
        raw = path.read_text(encoding="utf-8")
        PAT = re.compile(re.escape(MARK_S) + r".*?" + re.escape(MARK_E) + r"\n?", re.S)
        body = PAT.sub("", raw)
        lis = "".join(f'<li><a href="/specialty/{h}/">{t}</a></li>' for h, t in items)
        chunk = (f'{MARK_S}<section class="d144-faculty"><h2>{univ}の学部別ページ</h2>'
                 f'<p>{univ}の{subj}は、学部と入試方式によって配点や試験時間、出題の形が変わります。'
                 f'志望学部のページと学生募集要項で条件を確かめてから、このページの手順を当てはめてください。</p>'
                 f'<ul>{lis}</ul></section>{MARK_E}\n')
        new = PAT.sub(lambda _m: chunk, raw, count=1) if PAT.search(raw) else body
        for anchor in (() if PAT.search(raw) else ("</article>\n</main>", "</article></main>", "</main>")):
            if anchor in new:
                new = new.replace(anchor, chunk + anchor, 1)
                break
        if new != raw:
            changed += 1
            if not a.check:
                path.write_text(new, encoding="utf-8")
    print(f"d144 subject_faculty_links: 対象 {len(jobs)}・更新 {changed}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
