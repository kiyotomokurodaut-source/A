#!/usr/bin/env python3
"""r420: near-miss page strengthening + targeted links + sibling-link densification (floor 7 -> up to 10).

Part A (near-miss, based on GSC 2026-09-30..12-03 recorded averages in
seo-sprint/r388-inventory-2026-12-21.md / ranking-analysis-64points-2026-12-06.md):
  - /specialty/meiji/ title: add the exact "明治大学の塾" phrasing (query 明治大学 塾, 18.2)
  - /daigaku-juken/kobetsu/ (大学受験 個別指導 12.9 / 個別指導塾 受験対策 16.4):
    add a 4-step procedure section and 2 FAQ entries (HTML + FAQPage JSON-LD)
  - /online-tutoring/ (オンライン家庭教師 個人契約 11.4): add 1 FAQ entry on personal contracts
  - /daigaku-juken/ (大学受験 塾 17.8): add 1 FAQ entry (塾と予備校の使い分け)
  - targeted contextual links: -> /study-guides/juku-yametai/ (塾 やめたい 13.8) from 3 pages,
    -> /daigaku-juken/kobetsu/ from 5 pages, -> /daigaku-juken/ from /juku/daigaku/
Part B: sibling contextual links for pages with exactly 7 unique inbound sources
  (r411/r412 method, up to 3 sources per target, same top-level category).
Idempotent via markers / content checks.
"""
import pathlib, re, html as htmllib, json
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
STD = "相談だけでも歓迎・無理な勧誘はしない・原則24時間以内に返信します。"
FUNNEL = (f'<p>どの順で進めるか迷う場合は、<a href="/shindan/">簡易AI診断で現在地を確認する</a>方法もあります。'
          f'黒田塾（大学受験・オンライン）への相談は、{STD}</p>'
          f'<p><a href="/pricing/">料金を確認する</a> ／ <a href="https://lin.ee/VKV65IQ">無料相談を申し込む</a></p>')

def read(u):
    return (ROOT / u.strip("/") / "index.html").read_text(encoding="utf-8")

def write(u, t):
    (ROOT / u.strip("/") / "index.html").write_text(t, encoding="utf-8")

log = []

# ---------- Part A1: Meiji title ----------
p = ROOT / "specialty/meiji/index.html"
t = p.read_text(encoding="utf-8")
OLD_T = "明治大学｜明治受験の個別指導・対策｜黒田塾"
NEW_T = "明治大学の塾｜明治受験の個別指導・専門対策｜黒田塾"
if OLD_T in t:
    n = t.count(OLD_T)
    p.write_text(t.replace(OLD_T, NEW_T), encoding="utf-8")
    log.append(f"meiji title replaced x{n}")
else:
    log.append("meiji title: already updated")

# ---------- Part A2: kobetsu section + FAQ ----------
u = "/daigaku-juken/kobetsu/"
t = read(u)
if "r420-kobetsu-steps" not in t:
    section = """<section id="r420-kobetsu-steps"><h2>個別指導で大学受験を進める4つの手順</h2>
<p>個別指導は、頼んだ科目をただ進めるだけでは点につながりません。黒田塾では、次の4つの手順で回します。</p>
<ol>
<li><strong>現在地を分ける</strong>：模試や答案から、知識の抜け・読み違い・時間不足のどれで失点しているかを分けます。理由が違うと、やるべき演習も変わります。</li>
<li><strong>科目を1〜2に絞る</strong>：全部の科目を個別で見ると、1科目あたりの時間が減ります。差が大きい科目から扱います。</li>
<li><strong>週の型を決める</strong>：授業（1回60分）で扱う範囲と自習で進める範囲を分け、宿題と記録を残します。</li>
<li><strong>添削と定着確認で回す</strong>：理解した内容を再現し、模試で応用できる状態まで持っていくのが黒田式メソッド（理解→再現→適用）です。解き直しと確認を繰り返します。</li>
</ol>
""" + FUNNEL + "</section>\n"
    assert '<section id="summary">' in t
    t = t.replace('<section id="summary">', section + '<section id="summary">', 1)
    write(u, t)
    log.append("kobetsu steps section added")

KOBETSU_FAQ = [
    ("個別指導と集団授業は、どう使い分けますか？",
     "集団授業は進度が決まっていて、ついていける科目の先取りに向きます。個別指導は、失点の理由が人によって違う科目や、計画の立て直しが必要な場合に向きます。両方を使う場合は、集団で進める科目と個別で見る科目を分け、同じ範囲を重ねてやらないことが大切です。"),
    ("個別指導を受けても成績が上がらないときは、何を見直しますか？",
     "授業の時間ではなく、授業の外の演習量と直しの記録を見直してください。説明を聞く時間が増えても、解き直しと定着確認がなければ点にはつながりません。科目を絞る、宿題の量と範囲を具体化する、確認の頻度を上げる、の順で調整します。"),
]
def add_faq(url, pairs, last_html_anchor):
    t = read(url)
    changed = False
    for q, a in pairs:
        if f"<summary>{q}</summary>" in t:
            continue
        details = f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
        assert last_html_anchor in t, (url, "html anchor")
        t = t.replace(last_html_anchor, last_html_anchor + details, 1)
        changed = True
    if changed:
        write(url, t)
    return t

# HTML-side FAQ additions first (JSON-LD handled by dedicated function below)
add_faq("/daigaku-juken/kobetsu/", KOBETSU_FAQ,
        '<details class="answer-box"><summary>体験授業では、何を見ればよいですか？</summary><p>同じ問題を解かせてもらい、講師がどこを見るか、説明の順番、宿題と記録が残るかの3つを確認してください。</p></details>')
log.append("kobetsu faq html added")

add_faq("/online-tutoring/", [
    ("オンライン家庭教師を個人契約で頼むときの注意点は？",
     "個人契約は、会社を通さない分、料金を抑えやすい一方で、契約条件の取り決め、支払い、日程調整、講師が続けられなくなったときの代替手配を、家庭側で担うことになります。講師の経歴や指導内容の確認も、自分で行う必要があります。会社経由は、代替手配や相談窓口などの管理の仕組みがある代わりに、その分の費用が料金に含まれます。黒田塾は個人運営の塾ですが、料金と契約条件は料金ページと特定商取引法に基づく表記で公開し、代表が全回担当します。"),
], '<details class="answer-box"><summary>オンライン塾は、何年生から利用できますか？</summary><p>中学受験・高校受験・大学受験に対応しており、小学生（小学4年生から）の中学受験対策から、高校生・浪人の大学受験まで相談できます。学年だけでプランを決めるのではなく、現在の答案と1週間に使える時間を確認して、必要な回数を提案します。</p></details>')
log.append("online-tutoring faq html added")

add_faq("/daigaku-juken/", [
    ("大学受験の塾と予備校は、どう使い分けますか？",
     "予備校は、決まったカリキュラムを集団で進める形で、進度に乗れる科目の先取りに向きます。個別指導の塾は、失点の理由や進み具合に合わせて科目と範囲を調整する形です。併用する場合は、予備校で進める科目と塾で見る科目を分け、同じ範囲を二重にやらないようにします。迷う場合は、まず苦手が集中している1〜2科目だけを塾で見る形から始める方法があります。"),
], '<details class="answer-box"><summary>大学受験のオンライン塾はどこがいいですか？</summary><p>授業・計画・添削のどこを任せるかを先に決めると、候補は2〜3に絞られます。黒田塾は3つを同じ担当者が見る形で、東大文科二類入学・教育学部卒の代表が全回担当し、月額20,000円（税込・月4セット）から受講できます。</p></details>')
log.append("daigaku-juken faq html added")

# ---------- FAQ JSON-LD appends ----------
def faq_json_append(url, pairs, last_question_name):
    t = read(url)
    dirty = False
    for q, a in pairs:
        if f'"name":"{q}"' in t:
            continue
        anchor = f'"name":"{last_question_name}"'
        i = t.find(anchor)
        assert i >= 0, (url, "json anchor missing")
        # find end of this Question object: the matching '"}}' followed by ']' or ','
        j = t.find('"}}', i)
        assert j >= 0
        insert_at = j + 3  # after '"}}'  -> object closes with '}' : text ends '"}' + '}' = positions j..j+2
        obj = ',{"@type":"Question","name":' + json.dumps(q, ensure_ascii=False) + \
              ',"acceptedAnswer":{"@type":"Answer","text":' + json.dumps(a, ensure_ascii=False) + '}}'
        t = t[:insert_at] + obj + t[insert_at:]
        dirty = True
    if dirty:
        write(url, t)
    return dirty

faq_json_append("/daigaku-juken/kobetsu/", KOBETSU_FAQ, "体験授業では、何を見ればよいですか？")
log.append("kobetsu faq json appended")
faq_json_append("/online-tutoring/", [
    ("オンライン家庭教師を個人契約で頼むときの注意点は？",
     "個人契約は、会社を通さない分、料金を抑えやすい一方で、契約条件の取り決め、支払い、日程調整、講師が続けられなくなったときの代替手配を、家庭側で担うことになります。講師の経歴や指導内容の確認も、自分で行う必要があります。会社経由は、代替手配や相談窓口などの管理の仕組みがある代わりに、その分の費用が料金に含まれます。黒田塾は個人運営の塾ですが、料金と契約条件は料金ページと特定商取引法に基づく表記で公開し、代表が全回担当します。"),
], "オンライン塾は、何年生から利用できますか？")
log.append("online-tutoring faq json appended")
faq_json_append("/daigaku-juken/", [
    ("大学受験の塾と予備校は、どう使い分けますか？",
     "予備校は、決まったカリキュラムを集団で進める形で、進度に乗れる科目の先取りに向きます。個別指導の塾は、失点の理由や進み具合に合わせて科目と範囲を調整する形です。併用する場合は、予備校で進める科目と塾で見る科目を分け、同じ範囲を二重にやらないようにします。迷う場合は、まず苦手が集中している1〜2科目だけを塾で見る形から始める方法があります。"),
], "大学受験のオンライン塾はどこがいいですか？")
log.append("daigaku-juken faq json appended")

# ---------- Part A3: targeted contextual links ----------
YAMETAI_H1 = "「塾をやめたい」は、続けるか辞めるかを決める前に、何が足りないかの合図"
KOBETSU_H1 = "大学受験の個別指導は、5つの基準で選ぶ"
HUB_H1 = "大学受験の塾は、おすすめの前に「任せる範囲」で選ぶ。"
TARGETED = {
    "/nantonaku/yamedoki/": [("/study-guides/juku-yametai/", YAMETAI_H1,
        "やめる時期を考える前に、続けるか辞めるかの判断材料をそろえることが先です。")],
    "/nantonaku/tsutaekata/": [("/study-guides/juku-yametai/", YAMETAI_H1,
        "伝え方を考える前に、やめたいと感じる理由と、続ける・辞めるの判断に必要な確認を済ませておくと、話がぶれません。")],
    "/koko-juken/yametai/": [("/study-guides/juku-yametai/", YAMETAI_H1,
        "高校受験に限らず、「塾をやめたい」と感じたときの判断の進め方は共通しています。")],
    "/juku/daigaku/": [
        ("/daigaku-juken/kobetsu/", KOBETSU_H1,
         "大学受験で個別指導を選ぶ場合は、講師・科目・演習量・添削・記録の基準で比べます。"),
        ("/daigaku-juken/", HUB_H1,
         "大学受験の塾選び全体の設計は、任せる範囲から決めます。")],
    "/hikaku/kobetsu-juku-osusume/": [("/daigaku-juken/kobetsu/", KOBETSU_H1,
        "個別指導のおすすめを比べるときは、大学受験に絞った基準で確認すると判断がぶれません。")],
    "/hikaku/erabikata-daigaku/": [("/daigaku-juken/kobetsu/", KOBETSU_H1,
        "選び方の中で個別指導を候補にする場合は、基準を先に決めてから比べます。")],
    "/online-juku/": [("/daigaku-juken/kobetsu/", KOBETSU_H1,
        "オンラインの個別指導を選ぶときも、講師が固定か、演習と添削が含まれるかが判断の軸になります。")],
    "/online-juku/sokei/": [("/daigaku-juken/kobetsu/", KOBETSU_H1,
        "早慶対策で個別指導を使う場合は、科目の絞り方と演習量の基準が先に必要です。")],
}
for src, links in TARGETED.items():
    t = read(src)
    if "r420-links" in t:
        log.append(f"targeted {src}: already present")
        continue
    paras = []
    for target, h1, lead in links:
        if f'href="{target}"' in t:
            continue
        paras.append(f'<p>{lead}<a href="{target}">{htmllib.escape(h1)}</a></p>')
    if not paras:
        log.append(f"targeted {src}: all links already present")
        continue
    section = ('<section id="r420-links"><h2>あわせて確認したいページ</h2>\n' + "\n".join(paras) + "\n" + FUNNEL + "</section>\n")
    assert "</main>" in t, src
    write(src, t.replace("</main>", section + "</main>", 1))
    log.append(f"targeted {src}: +{len(paras)} links")

# ---------- Part B: sibling densification for inbound == 7 ----------
pages = {}
for p in sorted(ROOT.rglob("index.html")):
    rel = p.parent.relative_to(ROOT)
    url = "/" if str(rel) == "." else "/" + str(rel) + "/"
    pages[url] = p
texts = {u: p.read_text(encoding="utf-8", errors="ignore") for u, p in pages.items()}
href_re = re.compile(r'href="(/[^"#]*)"')
def norm(h):
    h = h.split("?")[0]
    if not h.endswith("/"):
        if "." in h.split("/")[-1]:
            return None
        h += "/"
    return h
inbound = Counter()
for url, txt in texts.items():
    for h in set(href_re.findall(txt)):
        n = norm(h)
        if n in pages and n != url:
            inbound[n] += 1

def h1_of(path):
    t = path.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
    if not m:
        return path.parent.name
    txt = re.sub(r"<[^>]+>", "", m.group(1))
    return htmllib.unescape(re.sub(r"\s+", " ", txt)).strip()

def topseg(u):
    parts = [s for s in u.split("/") if s]
    return parts[0] if parts else ""

EXCLUDE_TARGETS = {"/legal/", "/privacy/", "/search/", "/site-map/", "/ai-training/", "/business/ai-training/", "/eitango/"}
low = [u for u in pages if inbound[u] == 7 and u not in EXCLUDE_TARGETS and topseg(u)]
by_cat = defaultdict(list)
for u in pages:
    by_cat[topseg(u)].append(u)

assign = defaultdict(list)
skipped_no_source = []
for target in sorted(low):
    cat = topseg(target)
    hub = f"/{cat}/"
    cands = [u for u in by_cat[cat] if u != target and u != hub and inbound[u] > 7]
    cands.sort(key=lambda u: (-inbound[u], u))
    if not cands:
        skipped_no_source.append(target)
    for src in cands[:3]:
        assign[src].append(target)

changed = []
total = 0
for src, targets in sorted(assign.items()):
    p = pages[src]
    t = p.read_text(encoding="utf-8")
    if "r420-sibling-links" in t:
        continue
    targets = [x for x in targets if f'href="{x}"' not in t]
    if not targets:
        continue
    items = "\n".join(f'<li><a href="{x}">{htmllib.escape(h1_of(pages[x]))}</a></li>' for x in targets)
    section = f"""<section id="r420-sibling-links"><h2>近いテーマの関連ページ</h2>
<p>同じ分野でも、学年や志望校、現在のつまずきによって確認する順番は変わります。近いテーマのページもあわせて読むと、準備の抜けに気づきやすくなります。どの順で進めるか迷う場合は、<a href="/shindan/">簡易AI診断で現在地を確認する</a>方法もあります。黒田塾（大学受験・オンライン）への相談は、{STD}</p>
<ul>
{items}
</ul>
<p><a href="/pricing/">料金を確認する</a> ／ <a href="https://lin.ee/VKV65IQ">無料相談を申し込む</a></p></section>"""
    assert "</main>" in t, str(p)
    p.write_text(t.replace("</main>", section + "\n</main>", 1), encoding="utf-8")
    changed.append((src, len(targets)))
    total += len(targets)

log.append(f"sibling: targets(=7) {len(low)}, no-source {len(skipped_no_source)} {skipped_no_source[:5]}, sources changed {len(changed)}, links added {total}")
print("\n".join(log))
