#!/usr/bin/env python3
"""
Step 21:
- Wire all remaining untouched content clusters site-wide:
  /terms/, /daigaku-juken/, /data/, /materials/, /subject/, /kousotsu-nintei/,
  /sankosho-fukushuu/, /school/, /nantonaku/, /chuko/, /takkyo/, /honban/,
  /kakomon-taisaku/, /saijuken-schedule/, /sankinkoryu-taisaku/, /tenshu/,
  and any other unwired content directories (excluding legal/privacy/tools/shindan/pricing/contact/about).
- Add dateModified to JSON-LD on /daigaku-juken/sankosho-route/level-betsu/index.html
  so 100% of content pages have dateModified.
Idempotent: running twice produces 0 diffs.
"""
import json
import os
import re
from urllib.parse import quote

PUB = "public"
MARKER_START = "<!-- gemini-step21:start -->"
MARKER_END = "<!-- gemini-step21:end -->"
MAIN_RE = re.compile(r"<main\b[^>]*>(.*?)</main>", re.S)

EXCLUDE_TOP = {
    "(root)", "404.html", "legal", "privacy", "pricing", "contact", "about",
    "tools", "shindan", "assets", "images", "img", "css", "js",
    "area", "chiho-juku", "chugaku-juken", "koko-juken", "futoko", "suisen", "suisen-taisaku",
    "specialty", "study-guides",
}

CLUSTER_CONFIG = {
    "terms": (
        "受験用語を実践の学習計画につなげる関連ガイド",
        "用語や制度の仕組みを理解したら、共通テスト・二次試験の対策ページと無料ツールで具体的な計画に落とし込みましょう。",
        [
            ("/kyotsu/", "共通テスト全12科目対策ハブ"),
            ("/kokuritsu-koryaku/", "国公立二次試験・記述対策ハブ"),
            ("/data/kyotsu-heikinten/", "共通テスト平均点・目標点データ"),
            ("/tools/benkyo-keikaku/", "無料・志望校別 勉強計画自動生成ツール"),
            ("/daigaku-juken/sankosho-route/level-betsu/", "レベル別 参考書ルート一覧"),
        ],
    ),
    "data": (
        "データをもとに志望校の学習計画を組む関連ガイド",
        "配点・平均点・ボーダーの傾向を踏まえて、科目別の優先順位と参考書ルートを確認できます。",
        [
            ("/data/kyotsu-heikinten/", "共通テスト平均点・目標点データ一覧"),
            ("/tools/benkyo-keikaku/", "無料・志望校別 勉強計画自動生成ツール"),
            ("/kyotsu/", "共通テスト全12科目対策ハブ"),
            ("/kokuritsu-koryaku/", "国公立二次試験・記述対策ハブ"),
            ("/daigaku-juken/sankosho-route/level-betsu/", "レベル別 参考書ルート一覧"),
        ],
    ),
    "subject": (
        "教科別の得点力を伸ばす関連ガイド・無料ツール",
        "教科ごとの基礎固めから共通テスト・二次記述まで、志望校に合わせた進め方を整理できます。",
        [
            ("/kyotsu/", "共通テスト全12科目対策ハブ"),
            ("/kokuritsu-koryaku/", "国公立二次試験・記述対策ハブ"),
            ("/kijutsu/", "記述・論述添削の進め方ガイド"),
            ("/daigaku-juken/sankosho-route/level-betsu/", "レベル別 参考書ルート一覧"),
            ("/tools/benkyo-keikaku/", "無料・志望校別 勉強計画自動生成ツール"),
        ],
    ),
    "materials": (
        "教材・参考書を最短ルートで使いこなす関連ガイド",
        "自分の現在地に合った教材選定と、復習ペースの設計を無料ツールとあわせて進められます。",
        [
            ("/daigaku-juken/sankosho-route/level-betsu/", "レベル別 参考書ルート一覧"),
            ("/tools/benkyo-keikaku/", "無料・志望校別 勉強計画自動生成ツール"),
            ("/kyotsu/", "共通テスト全12科目対策ハブ"),
            ("/kokuritsu-koryaku/", "国公立二次試験・記述対策ハブ"),
            ("/juku/toriaezu-juku/", "とりあえず塾に入る前に確認したいチェックリスト"),
        ],
    ),
    "sankinkoryu-taisaku": (
        "産近甲龍・関西私大の合格に向けた関連ガイド",
        "一般選抜・公募推薦・共通テスト利用のバランスと参考書ルートを整理できます。",
        [
            ("/online-juku/kankandoritsu/", "関関同立対策オンライン個別指導"),
            ("/daigaku-juken/sankosho-route/level-betsu/", "レベル別 参考書ルート一覧"),
            ("/kyotsu/", "共通テスト全12科目対策ハブ"),
            ("/tools/benkyo-keikaku/", "無料・志望校別 勉強計画自動生成ツール"),
            ("/heigan-senryaku/", "併願戦略ガイド"),
        ],
    ),
}

DEFAULT_CONFIG = (
    "志望校合格に向けた学習計画・関連ガイド",
    "今の課題に合う対策ページと無料ツールを組み合わせて、無理のない学習計画を組み立てられます。",
    [
        ("/tools/benkyo-keikaku/", "無料・志望校別 勉強計画自動生成ツール"),
        ("/daigaku-juken/sankosho-route/level-betsu/", "レベル別 参考書ルート一覧"),
        ("/kyotsu/", "共通テスト全12科目対策ハブ"),
        ("/kokuritsu-koryaku/", "国公立二次試験・記述対策ハブ"),
        ("/data/kyotsu-heikinten/", "共通テスト平均点・目標点データ"),
        ("/juku/toriaezu-juku/", "とりあえず塾に入る前に確認したいチェックリスト"),
    ],
)

def exists_url(u: str) -> bool:
    return os.path.isfile(os.path.join(PUB, u.strip("/"), "index.html"))

def extract_title(html: str) -> str:
    m = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S)
    if m:
        t = re.sub(r"<[^>]+>", "", m.group(1)).strip()
        if t:
            return t[:45]
    m = re.search(r"<title>(.*?)</title>", html, re.S)
    if m:
        return m.group(1).split("｜")[0].split("|")[0].strip()[:45]
    return "受験対策"

def fix_level_betsu_date_modified() -> bool:
    p = os.path.join(PUB, "daigaku-juken/sankosho-route/level-betsu/index.html")
    if not os.path.isfile(p):
        return False
    with open(p, "r", encoding="utf-8") as f:
        html = f.read()
    if "dateModified" in html:
        return False
    def repl(m):
        try:
            data = json.loads(m.group(1))
        except Exception:
            return m.group(0)
        graph = data.get("@graph")
        if isinstance(graph, list):
            for node in graph:
                if isinstance(node, dict) and node.get("@type") in ("Article", "WebPage", "CollectionPage", "ItemList"):
                    node.setdefault("datePublished", "2026-04-01")
                    node["dateModified"] = "2026-12-27"
                    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False, separators=(",", ":"))}</script>'
            graph.append({
                "@type": "WebPage",
                "url": "https://kurodaschool.jp/daigaku-juken/sankosho-route/level-betsu/",
                "datePublished": "2026-04-01",
                "dateModified": "2026-12-27",
            })
            return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False, separators=(",", ":"))}</script>'
        return m.group(0)
    new_html, n = re.subn(r'<script type="application/ld\+json">(.*?)</script>', repl, html, count=1, flags=re.S)
    if n > 0 and "dateModified" in new_html:
        with open(p, "w", encoding="utf-8") as f:
            f.write(new_html)
        return True
    return False

def main():
    dm_fixed = fix_level_betsu_date_modified()
    updated = 0
    by_dir = {}

    for root, _, files in os.walk(PUB):
        if "index.html" not in files:
            continue
        p = os.path.join(root, "index.html")
        rel = os.path.relpath(p, PUB)
        parts = rel.split(os.sep)
        top = parts[0] if len(parts) > 1 else "(root)"
        if top in EXCLUDE_TOP:
            continue
        self_url = "/" + os.path.relpath(root, PUB).replace(os.sep, "/") + "/"
        with open(p, "r", encoding="utf-8") as f:
            html = f.read()
        m = MAIN_RE.search(html)
        if not m:
            continue
        body = m.group(1)
        if MARKER_START in html or "data-gemini-" in body or "gemini-" in body or "/tools/benkyo-keikaku/" in body:
            continue
        title = extract_title(html)
        heading, lead, raw_links = CLUSTER_CONFIG.get(top, DEFAULT_CONFIG)
        links = [(u, lbl) for u, lbl in raw_links if u != self_url and exists_url(u)]
        items_html = "".join(f'<li><a href="{u}">{lbl}</a></li>' for u, lbl in links[:6])
        line_msg = f"「{title}」を読みました。学習計画と受験対策について45分無料相談を希望します。"
        line_url = f"https://lin.ee/VKV65IQ?text={quote(line_msg)}"
        block = (
            f"\n{MARKER_START}\n"
            f'<section class="card" data-gemini-step="21" style="margin:2rem 0;padding:1.25rem;border:1px solid #e2e8f0;border-radius:12px;background:#f8fafc;">'
            f'<h2 style="font-size:1.15rem;margin:0 0 .5rem;">{heading}</h2>'
            f'<p style="margin:0 0 .75rem;">{lead}</p>'
            f'<ul style="margin:0 0 .9rem 1.2rem;padding:0;line-height:1.8;">{items_html}</ul>'
            f'<p style="margin:.75rem 0 0;"><a class="btn btn-dark" href="{line_url}" target="_blank" rel="noopener">公式LINEで45分無料相談を予約する</a> '
            f'<a href="/pricing/" style="margin-left:.75rem;">料金・プランを確認する</a></p>'
            f"</section>\n{MARKER_END}\n"
        )
        idx = html.rfind("</main>")
        if idx == -1:
            continue
        new_html = html[:idx] + block + html[idx:]
        with open(p, "w", encoding="utf-8") as f:
            f.write(new_html)
        updated += 1
        by_dir[top] = by_dir.get(top, 0) + 1

    print(f"Step 21 complete: dateModified_fixed={dm_fixed}, total_updated={updated}")
    for k, v in sorted(by_dir.items(), key=lambda x: -x[1])[:20]:
        print(f"  {k:28s}: {v}")

if __name__ == "__main__":
    main()
