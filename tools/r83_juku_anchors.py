#!/usr/bin/env python3
"""r83: 5大学群の塾ページへのアンカーテキスト統一・パンくず・学習ガイドからの文中リンク（冪等）。"""
import re
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "public"

# 1. アンカーテキスト（hrefが柱ページで、文字列が完全一致するものだけ）
A = {
 "/specialty/kyodai/": (["京都大学専門対策", "京大専門対策", "京都大学の専門対策"], "京大対策の塾"),
 "/specialty/kankandoritsu/": (["関関同立の専門対策", "関関同立専門対策"], "関関同立対策の塾"),
 "/specialty/march/": (["MARCH専門対策", "MARCHの専門対策", "MARCH受験の対策ページ"], "MARCH対策の塾"),
 "/specialty/sokei-juku/": (["早慶受験の対策ページ"], "早慶対策の塾"),
 "/todai-juku/": (["東大受験"], "東大受験の塾"),
}
n_anchor = 0
for f in P.rglob("index.html"):
    s = f.read_text(); o = s
    for href, (olds, new) in A.items():
        for old in olds:
            s = re.sub(r'(<a [^>]*href="' + re.escape(href) + r'"[^>]*>)' + re.escape(old) + r'</a>', r'\g<1>' + new + '</a>', s)
    if s != o:
        n_anchor += 1; f.write_text(s)
print("anchor pages changed:", n_anchor)

# 2. パンくず（表示とJSON-LD）
B = {"specialty/kyodai": ("京都大学専門対策", "京大対策の塾"),
     "specialty/kankandoritsu": ("関関同立専門対策", "関関同立対策の塾"),
     "specialty/march": ("MARCH専門対策", "MARCH対策の塾"),
     "specialty/sokei-juku": (None, "早慶対策の塾")}
for rel, (old, new) in B.items():
    f = P / rel / "index.html"; s = f.read_text(); o = s
    m = re.search(r'<li aria-current="page">([^<]+)</li>', s)
    cur = m.group(1) if m else None
    if cur and cur != new:
        s = s.replace(f'<li aria-current="page">{cur}</li>', f'<li aria-current="page">{new}</li>', 1)
        s = s.replace(f'"position":3,"name":"{cur}"', f'"position":3,"name":"{new}"')
    if s != o: f.write_text(s); print("breadcrumb", rel, cur, "->", new)
    else: print("skip (already) breadcrumb", rel, cur)

# 3. 学習ガイドからの文中リンク
L = {"todai": ("/todai-juku/", "東大対策の塾", "東大受験"),
     "kyodai": ("/specialty/kyodai/", "京大対策の塾", "京大受験"),
     "sokei": ("/specialty/sokei-juku/", "早慶対策の塾", "早慶受験"),
     "march": ("/specialty/march/", "MARCH対策の塾", "MARCH受験")}
GUIDES = {
 "todai": ["todai-ashikiri", "todai-bunkei-math-strategy", "todai-english-review", "todai-english-strategy",
           "todai-english-summary", "todai-english-time-allocation", "todai-english-writing", "todai-juku-choosing",
           "todai-kakomon-review", "todai-listening", "todai-math-2026-3", "todai-math-review", "todai-study-plan"],
 "kyodai": ["kyodai-tokushoku"],
 "sokei": ["keio-keizai-a", "keio-law", "keio-sho-a", "sokei-passing-score", "waseda-seikei", "waseda-sho-math"],
 "march": ["march-bunkei-math", "march-exam-subjects", "march-passing-score"],
 "multi": ["chihou-online-strategy", "math-kijutsu-tensaku"],
}
def para(keys):
    if len(keys) == 1:
        href, name, exam = L[keys[0]]
        body = f'{exam}を塾で対策する場合の指導内容・料金・塾の選び方は、<a href="{href}">{name}</a>のページにまとめています。'
    else:
        links = "・".join(f'<a href="{L[k][0]}">{L[k][1]}</a>' for k in keys)
        body = f'志望校ごとに塾で対策する場合の指導内容・料金・塾の選び方は、{links}の各ページにまとめています。'
    return f'<p class="r83-juku-link">{body}</p>'
for grp, slugs in GUIDES.items():
    keys = ["todai", "kyodai", "sokei"] if grp == "multi" else [grp]
    for slug in slugs:
        f = P / "study-guides" / slug / "index.html"
        if not f.exists(): print("missing", slug); continue
        s = f.read_text()
        if 'class="r83-juku-link"' in s: print("skip (already)", slug); continue
        i = s.find('<section id="faq"')
        if i < 0: i = s.find("</main>")
        f.write_text(s[:i] + para(keys) + s[i:]); print("guide", slug)
