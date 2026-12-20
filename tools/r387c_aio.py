#!/usr/bin/env python3
"""r387c AIO wave C: citation attrs, speakable, related links, Course schema.

Facts only from each page's own title/description. No new claims.
Modified pages get last-modified 2026-12-21 (meta + JSON-LD dateModified).
"""
import collections, html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
TODAY = "2026-12-21"
SITE = "https://kurodaschool.jp"

files = sorted(PUB.rglob("index.html"))
def url_of(f):
    rel = f.relative_to(PUB).parent.as_posix()
    return "/" if rel == "." else f"/{rel}/"
def file_of(u):
    return PUB / "index.html" if u == "/" else PUB / u.strip("/") / "index.html"

texts = {url_of(f): f.read_text(encoding="utf-8") for f in files}
orig = dict(texts)
stats = collections.Counter()

def title_of(t):
    m = re.search(r"<title>(.*?)</title>", t, re.S)
    return html.unescape(m.group(1).strip()) if m else ""
def desc_of(t):
    m = re.search(r'<meta[^>]+name="description"[^>]+content="([^"]*)"'
                  r'|<meta[^>]+content="([^"]*)"[^>]+name="description"', t)
    return html.unescape((m.group(1) or m.group(2)) if m else "")

# --- 1. data-cite-type on first existing 1-sentence island / summary box ---
for u, t in list(texts.items()):
    if "data-cite-type" in t:
        continue
    if 'class="s58-island"' in t:
        texts[u] = t.replace('class="s58-island"', 'class="s58-island" data-cite-type="claim"', 1)
        stats["cite_attr_s58"] += 1
    elif 'class="summary-box"' in t:
        texts[u] = t.replace('class="summary-box"', 'class="summary-box" data-cite-type="claim"', 1)
        stats["cite_attr_summary"] += 1
    elif u not in ("/materials/terms/", "/privacy/"):
        # content page without an island: quote its own description's 1st sentence
        d = desc_of(t)
        sent = d.split("。")[0] + "。" if "。" in d else d
        m = re.search(r"</h1>", t)
        if m and sent:
            block = f'<p class="s58-island" data-cite-type="claim">{html.escape(sent)}</p>'
            texts[u] = t[:m.end()] + block + t[m.end():]
            stats["cite_block_new"] += 1

# --- 2. speakable on WebPage node where missing ---
for u, t in list(texts.items()):
    if "speakable" in t or 'class="summary-box"' not in t:
        continue
    def fix(m):
        try:
            data = json.loads(m.group(1))
        except Exception:
            return m.group(0)
        nodes = data if isinstance(data, list) else data.get("@graph", [data])
        changed = False
        for n in nodes:
            if isinstance(n, dict) and n.get("@type") == "WebPage" and "speakable" not in n:
                n["speakable"] = {"@type": "SpeakableSpecification",
                                  "cssSelector": ["h1", ".summary-box"]}
                changed = True
        if not changed:
            return m.group(0)
        return ('<script type="application/ld+json">'
                + json.dumps(data, ensure_ascii=False, separators=(",", ":"))
                + "</script>")
    new = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix, t, flags=re.S)
    if new != t:
        texts[u] = new
        stats["speakable_added"] += 1

# --- 3. Course schema on service-intent pages lacking it ---
def has_course(t):
    return '"@type":"Course"' in t or '"@type": "Course"' in t
course_targets = []
for u in texts:
    if has_course(texts[u]):
        continue
    if u.startswith("/online-juku/") or u in (
        "/chugaku-juken/", "/koko-juken/", "/futoko/", "/hattatsu/", "/suisen/",
        "/specialty/kyodai-suisen/", "/specialty/tokyo-kagaku-suisen/",
        "/online-tutoring/", "/study-coaching/",
    ):
        course_targets.append(u)
for u in course_targets:
    t = texts[u]
    name = re.sub(r"[｜|].*$", "", title_of(t)).strip() or "黒田塾のオンライン個別指導"
    desc = desc_of(t)
    if "医学部" in name + desc and "二次試験の理科は除" not in desc and "二次" not in desc:
        desc += "医学部の対策は可能ですが、二次試験の理科は除きます。"
    node = {
        "@type": "Course", "@id": f"{SITE}{u}#course",
        "name": f"{name}｜黒田塾のオンライン個別指導",
        "description": desc,
        "provider": {"@id": f"{SITE}/#organization"},
        "url": f"{SITE}{u}", "inLanguage": "ja",
        "hasCourseInstance": {
            "@type": "CourseInstance", "courseMode": "online",
            "location": {"@type": "VirtualLocation", "url": f"{SITE}{u}"},
            "offers": {"@type": "AggregateOffer", "lowPrice": 24000,
                       "highPrice": 104990, "priceCurrency": "JPY",
                       "category": "税込・月額・月4セット（5プラン）",
                       "url": f"{SITE}/pricing/"},
        },
    }
    # append node to the first JSON-LD graph
    done = []
    def add(m):
        if done:
            return m.group(0)
        try:
            data = json.loads(m.group(1))
        except Exception:
            return m.group(0)
        if isinstance(data, list):
            data.append(node)
        elif isinstance(data, dict) and "@graph" in data:
            data["@graph"].append(node)
        else:
            return m.group(0)
        done.append(1)
        return ('<script type="application/ld+json">'
                + json.dumps(data, ensure_ascii=False, separators=(",", ":"))
                + "</script>")
    new = re.sub(r'<script type="application/ld\+json">(.*?)</script>', add, t, flags=re.S)
    if done:
        texts[u] = new
        stats["course_added"] += 1

# --- 4. related-link densification for inbound <= 4 ---
inbound = collections.Counter()
links_of = {}
for u, t in texts.items():
    ls = set()
    for href in re.findall(r'href="(/[^"#?]*)', t):
        href = href if href.endswith("/") or "." in href.rsplit("/", 1)[-1] else href + "/"
        ls.add(href)
    links_of[u] = ls
    for l in ls:
        if l in texts and l != u:
            inbound[l] += 1
targets = sorted([u for u in texts if inbound[u] <= 4 and u != "/"],
                 key=lambda u: (inbound[u], u))
stats["low_inbound_targets"] = len(targets)
additions = collections.defaultdict(list)  # source -> [target]
for tgt in targets:
    parts = [p for p in tgt.split("/") if p]
    section = parts[0] if parts else ""
    slug_tokens = set(parts[-1].split("-")) if len(parts) > 1 else set()
    cands = []
    hub = f"/{section}/"
    if hub in texts and hub != tgt:
        cands.append(hub)
    sibs = [u for u in texts if u != tgt and u.startswith(f"/{section}/")
            and inbound[u] >= 8]
    sibs.sort(key=lambda u: (-len(slug_tokens & set(u.rstrip("/").split("/")[-1].split("-"))),
                             -inbound[u], u))
    cands += sibs[:12]
    for extra in ("/online-juku/", "/study-guides/", "/hikaku/erabikata-daigaku/"):
        if extra in texts and extra not in cands:
            cands.append(extra)
    picked = 0
    for src in cands:
        if picked >= 2:
            break
        if tgt in links_of[src] or tgt in additions[src]:
            continue
        if len(additions[src]) >= 8:
            continue
        additions[src].append(tgt)
        picked += 1
    stats["related_links_added"] += picked
    if picked < 2:
        stats["targets_under2"] += 1
for src, tgts in additions.items():
    items = "".join(
        f'<li><a href="{tg}">{html.escape(re.sub(r"[｜|].*$", "", title_of(texts[tg])).strip())}</a></li>'
        for tg in tgts)
    block = (f'<!-- r387c:related --><nav aria-label="関連ページ" class="r387c-related">'
             f"<h2>関連ページ</h2><ul>{items}</ul></nav>")
    t = texts[src]
    if "</main>" in t:
        texts[src] = t.replace("</main>", block + "</main>", 1)
        stats["related_blocks"] += 1

# --- 5. /review/ repeated sentence (keep one, medical wording preserved) ---
u = "/review/"
sent = "医学部の対策は可能ですが、二次試験の理科は除きます。"
if sent * 2 in texts[u]:
    texts[u] = re.sub(re.escape(sent) + r"(?:" + re.escape(sent) + r")+", sent, texts[u])
    stats["review_repeat_fixed"] += 1

# --- 6. title-core cannibalisation (2 pairs) ---
renames = {
    "/study-guides/kokugo-juku/": (
        "国語 塾｜現代文・古文・漢文を東大卒塾長が直接指導",
        "国語の塾の選び方｜現代文・古文・漢文の記述添削と根拠の示し方｜黒田塾"),
    "/study-guides/futoko-kousotsu-nintei-daigaku/": (
        "高卒認定から大学受験｜科目・免除と出願資格の確認｜黒田塾",
        "不登校から高卒認定で大学受験｜科目・免除と出願資格の確認｜黒田塾"),
}
for u, (old, new) in renames.items():
    if old in texts[u]:
        texts[u] = texts[u].replace(old, new)
        stats["title_renamed"] += 1

# --- write + lastmod bump for changed pages ---
changed = 0
for u, t in texts.items():
    if t == orig[u]:
        continue
    m = re.search(r'name="last-modified"[^>]*content="(\d{4}-\d{2}-\d{2})"'
                  r'|content="(\d{4}-\d{2}-\d{2})"[^>]*name="last-modified"', t)
    if m:
        old = m.group(1) or m.group(2)
        if old < TODAY:
            t = t.replace(f'content="{old}" name="last-modified"',
                          f'content="{TODAY}" name="last-modified"')
            t = t.replace(f'name="last-modified" content="{old}"',
                          f'name="last-modified" content="{TODAY}"')
            t = t.replace(f'"dateModified":"{old}"', f'"dateModified":"{TODAY}"')
            t = t.replace(f'"dateModified": "{old}"', f'"dateModified": "{TODAY}"')
    file_of(u).write_text(t, encoding="utf-8")
    changed += 1
stats["pages_changed"] = changed
print(dict(stats))
