#!/usr/bin/env python3
"""r367a: 縦・横リンク配線（内部リンクグラフ監査＋文脈リンク節の追加）。

監査（2026-12-20, wt-r366 76f553123, 2,006ページ）:
  被リンク（ distinct 送信元ページ数） min=2（17ページ）/ <=3 が199 / <=4 が292 /
  中央値9 / 孤立0 / パンくず欠落はトップのみ / 親ハブ（URL階層）欠落0 /
  破損リンク0 / トップから到達不能0。
  真の親子関係（大学→学部→科目、タイトル名照合で確定）873辺のうち
  子→親リンク欠落632辺、親→子欠落57辺。/study-guides/ ハブ→子欠落38、
  /nantonaku/ ハブ→子欠落3、都市別オンライン塾⇔地域ページ相互リンク全欠落。

施策:
  V1 真の親子辺を双方向に補完（子ページに「上位ページへ戻る」、
     親ページに「配下の学部・科目・方式ページ」）。
  V2 科目ページ→科目ハブ（/specialty/<科目>/ 等）の欠落を補完。
  V3 ハブ→子欠落（study-guides / nantonaku）と、大学群ハブ
     （/online-juku/<群>/ ⇔ /specialty/<群>/）・都市⇔地域の相互リンク補完。
  H1 同じ大学の兄弟ページ（被リンクの少ない順）への横リンク。
  H2 被リンク<=4 のページを、同学部・同科目・同テーマ・ハブ等の
     関連ページから文脈リンクし、被リンク6件以上へ引き上げる。

追加節は全て id="r367a-wiring" の1節にまとめ、末尾に標準文言
（相談だけでも歓迎・無理な勧誘はしない・原則24時間以内返信＋公式LINE）と
料金正本 /pricing/ へのリンクを置く。医学部ページでは
「対策可能・ただし二次試験の理科は除く」を明記する。
合格実績・料金額は書かない。4先の名称は使わない。

使い方: python3 tools/r367a_link_wiring.py [--apply]
"""
from __future__ import annotations

import collections
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
LINE_URL = "https://lin.ee/VKV65IQ"
TODAY = "2026-12-20"

pages: dict[str, pathlib.Path] = {}
for p in PUBLIC.rglob("index.html"):
    rel = str(p.parent.relative_to(PUBLIC))
    pages["/" if rel == "." else f"/{rel}/"] = p
texts = {u: p.read_text(encoding="utf-8", errors="ignore") for u, p in pages.items()}


def out_links(u: str) -> set[str]:
    out = set()
    for href in re.findall(r'href="([^"]+)"', texts[u]):
        if href.startswith("https://kurodaschool.jp"):
            href = href[len("https://kurodaschool.jp"):] or "/"
        if not href.startswith("/"):
            continue
        href = href.split("#")[0].split("?")[0]
        if "." in href.rstrip("/").rsplit("/", 1)[-1]:
            continue
        if not href.endswith("/"):
            href += "/"
        out.add(href)
    return out


OUT = {u: out_links(u) for u in pages}
INB = collections.Counter()
for u, ls in OUT.items():
    for t in ls:
        if t != u:
            INB[t] += 1


def title(u: str) -> str:
    m = re.search(r"<title>(.*?)</title>", texts[u], re.S)
    return html.unescape(m.group(1)).strip() if m else u


def anchor(u: str) -> str:
    t = title(u).split("｜")[0].strip()
    t = re.sub(r"[・\-]?\s*黒田塾$", "", t).strip()
    t = re.sub(r"(なら|は)$", "", t).strip() if "オンライン塾" in t else t
    if len(t) > 42 and "。" in t:
        t = t.split("。")[0]
    return t[:48]


def name_of(u: str) -> str:
    t = title(u)
    for sep in ["に強い塾", "対策", "の大学受験", " オンライン塾", "の塾",
                "塾｜", "塾・", "｜", "に強い黒田塾"]:
        if sep in t:
            t = t.split(sep)[0]
    return t.strip()


# ---------------------------------------------------------------- specialty 階層
spec = {u.split("/")[2]: u for u in pages
        if u.startswith("/specialty/") and u != "/specialty/"}
names = {s: name_of(u) for s, u in spec.items()}
slugs_by_len = sorted(spec, key=len, reverse=True)


def prefix_parent(s: str) -> str | None:
    for cand in slugs_by_len:
        if s.startswith(cand + "-"):
            return cand
    return None


SUBJECT_SUFFIX = {
    "eigo", "sugaku", "kokugo", "gendaibun", "kobun", "kanbun", "nihonshi",
    "sekaishi", "seikei", "shoronbun", "shouronbun", "suisen", "mensetsu",
    "butsuri", "kagaku", "seibutsu", "chiri", "rinri", "joho",
}
# 接頭辞が別大学・別地域を指すため親子としないもの（タイトル照合で確認済み）
FALSE_PARENT = {
    "kansai-shakai-anzen",  # 社会安全学部は社会学部の子ではない（兄弟）
    "kobe-gaidai", "kobe-shi-gaikokugo-daigaku", "kobe-online-juku",
    "kyushu-kogyo", "kyushu-sangyo", "kyushu-okinawa",
    "kyoto-furitsu-ika", "chiba-ken",
}
# slug接頭辞では拾えない真の親（タイトル名照合で確認済み）
ALIAS_PARENT = {
    "aoyama-keizai": "aoyama-gakuin",
    "aoyama-kokusai-seikei": "aoyama-gakuin",
    "hiroshima-eigo": "hiroshima-daigaku",
    "hiroshima-igaku-eigo": "hiroshima-daigaku-igaku",
    "kanazawa-eigo": "kanazawa-daigaku",
    "kumamoto-sugaku": "kumamoto-daigaku",
    "okayama-sugaku": "okayama-daigaku",
    "okayama-igaku-mensetsu": "okayama-daigaku-igaku",
    "kansai-shakai-anzen": "kansai",
    "tokyo-ichi-eigo": "tokyo-ichi-juku",
    "tokyo-ichi-sugaku": "tokyo-ichi-juku",
    "tokyo-ichi-shoronbun": "tokyo-ichi-juku",
    "chihou-kokkouritsu-eigo": "chihou-kokkouritsu-juku",
    "chihou-kokkouritsu-sugaku": "chihou-kokkouritsu-juku",
    "chihou-kokkouritsu-shouronbun": "chihou-kokkouritsu-juku",
    "hokkaido-tohoku-kokkouritsu-eigo": "hokkaido-tohoku-kokkouritsu-juku",
    "hokuriku-tokai-kokkouritsu-eigo": "hokuriku-tokai-kokkouritsu-juku",
    "chugoku-shikoku-kokkouritsu-eigo": "chugoku-shikoku-kokkouritsu-juku",
    "kanto-koshinetsu-kokkouritsu-sugaku": "kanto-koshinetsu-kokkouritsu-juku",
    "kinki-kokkouritsu-sugaku": "kinki-kokkouritsu-juku",
    "kyushu-okinawa-kokkouritsu-sugaku": "kyushu-okinawa-kokkouritsu-juku",
}
GROUP_SLUGS = {  # 大学群・区分ハブ（配下は科目ページ）
    "march", "sokei", "kankandoritsu", "kyutei", "nitto-komasen",
    "daitoa-teikoku", "seisei-meigaku", "sankinkoryu", "igakubu-juku",
    "kyodai-juku", "todai", "kyodai", "keio", "waseda",
}

parent: dict[str, str] = {}
for s in spec:
    if s in ALIAS_PARENT and ALIAS_PARENT[s] in spec:
        parent[s] = ALIAS_PARENT[s]
        continue
    p = prefix_parent(s)
    if not p or s in FALSE_PARENT or s.endswith("-online-juku"):
        continue
    pn = names[p]
    if pn.endswith(("県", "府", "都", "区", "地方")):
        continue  # 地域ページは大学の親としない
    ct = title(spec[s])
    core = re.sub(r"(義塾大学|大学|学部)$", "", pn)
    suffix = s[len(p) + 1:].rsplit("-", 1)[-1]
    if pn and pn in ct:
        parent[s] = p
    elif suffix in SUBJECT_SUFFIX and len(core) >= 2 and core in ct:
        parent[s] = p  # 慶應〜・〜の推薦 など略称タイトル
    elif p in GROUP_SLUGS and suffix in SUBJECT_SUFFIX:
        parent[s] = p

children: dict[str, list[str]] = collections.defaultdict(list)
for s, p in parent.items():
    children[p].append(s)

# ---------------------------------------------------------------- 追加計画
# plan[source][group] = [target, ...]
plan: dict[str, dict[str, list[str]]] = collections.defaultdict(
    lambda: collections.defaultdict(list))
planned_inb = collections.Counter(INB)  # 計画込み被リンク


def add(src: str, tgt: str, group: str) -> bool:
    if src == tgt or src not in pages or tgt not in pages:
        return False
    if tgt in OUT[src]:
        return False
    if any(tgt in v for v in plan[src].values()):
        return False
    plan[src][group].append(tgt)
    planned_inb[tgt] += 1
    return True


# V1 真の親子辺の双方向補完
v1_up = v1_down = 0
for s, p in sorted(parent.items()):
    if add(spec[s], spec[p], "up"):
        v1_up += 1
    # 祖父（大学全体）へも戻れるようにする（学部→大学→…の縦導線）
    gp = parent.get(p)
    if gp and add(spec[s], spec[gp], "up"):
        v1_up += 1
    if add(spec[p], spec[s], "down"):
        v1_down += 1

# H1 同じ大学の兄弟（被リンクの少ない兄弟を優先、上限5）
h1 = 0
for s, p in sorted(parent.items()):
    sibs = [x for x in children[p] if x != s]
    sibs.sort(key=lambda x: (planned_inb[spec[x]], x))
    added = 0
    for x in sibs:
        if added >= 5:
            break
        if planned_inb[spec[x]] <= 8 and add(spec[s], spec[x], "sibling"):
            h1 += 1
            added += 1

# V2 科目ページ→科目ハブ
SUBJ_HUB = {
    "eigo": "/specialty/eigo/", "sugaku": "/specialty/sugaku/",
    "kokugo": "/specialty/kokugo/", "shoronbun": "/specialty/shoronbun/",
    "shouronbun": "/online-juku/shoronbun/", "suisen": "/specialty/suisen/",
    "seikei": "/specialty/seikei/", "nihonshi": "/subject/nihonshi/",
    "sekaishi": "/subject/sekaishi/", "mensetsu": "/subject/mensetsu/",
}
v2 = 0
for s in spec:
    suffix = s.rsplit("-", 1)[-1]
    hub = SUBJ_HUB.get(suffix)
    if hub and s not in ("eigo", "sugaku", "kokugo", "shoronbun", "suisen",
                         "seikei") and add(spec[s], hub, "subject"):
        v2 += 1

# V3a ハブ→子欠落（study-guides / nantonaku）
v3 = 0
for hub in ("/study-guides/", "/nantonaku/"):
    for u in sorted(pages):
        if u.startswith(hub) and u != hub and u.count("/") == 3:
            if add(hub, u, "hub_child"):
                v3 += 1

# V3b 大学群ハブ相互（online-juku ⇔ specialty）
for g in ["sokei", "march", "kankandoritsu", "kyutei", "todai", "kyodai",
          "suisen", "eigo", "sugaku", "kokugo", "shoronbun"]:
    oj, sp = f"/online-juku/{g}/", f"/specialty/{g}/"
    if oj in pages and sp in pages:
        if add(oj, sp, "group"):
            v3 += 1
        if add(sp, oj, "group"):
            v3 += 1
for oj, sp in [("/online-juku/igakubu/", "/specialty/igakubu-juku/"),
               ("/online-juku/nittokomasen/", "/specialty/nitto-komasen/"),
               ("/online-juku/seiseimeigaku/", "/specialty/seisei-meigaku/"),
               ("/online-juku/kankandoritsu/", "/specialty/kankandoritsu-juku/"),
               ("/online-juku/kyutei/", "/specialty/kyutei-juku/"),
               ("/online-juku/kyodai/", "/specialty/kyodai-juku/")]:
    if oj in pages and sp in pages:
        if add(oj, sp, "group"):
            v3 += 1
        if add(sp, oj, "group"):
            v3 += 1

# V3c 都市別オンライン塾 ⇔ 地域ページ・県ページ・他都市
CITY = {  # specialty slug -> (area slug, 県ページ slug or None)
    "fukuoka-online-juku": ("fukuoka", "fukuoka"),
    "hiroshima-online-juku": ("hiroshima", "hiroshima"),
    "kobe-online-juku": ("kobe", None),
    "kyoto-online-juku": ("kyoto", "kyoto"),
    "nagoya-online-juku": ("nagoya", None),
    "sapporo-online-juku": ("sapporo", "hokkaido"),
    "sendai-online-juku": ("sendai", "miyagi"),
    "yokohama-online-juku": ("yokohama-kawasaki", "kanagawa"),
}
city_urls = [f"/specialty/{s}/" for s in CITY if s in spec]
for s, (area, pref) in CITY.items():
    if s not in spec:
        continue
    u = spec[s]
    if add(u, f"/area/{area}/", "region"):
        v3 += 1
    if add(f"/area/{area}/", u, "region"):
        v3 += 1
    if pref and pref in spec:
        if add(u, spec[pref], "region"):
            v3 += 1
        if add(spec[pref], u, "region"):
            v3 += 1
    for other in city_urls:  # 他都市のオンライン塾ページと見比べる
        if other != u and add(u, other, "region"):
            v3 += 1

# ---------------------------------------------------------------- H2 低被リンク引き上げ
BOILERPLATE = ["に強い塾", "黒田塾", "個別指導", "大学受験", "オンライン塾",
               "オンライン", "対策", "受験", "大学", "学部", "塾", "の",
               "東大卒", "直接指導", "専門"]


def bigrams(t: str) -> set[str]:
    for w in BOILERPLATE:
        t = t.replace(w, "")
    t = re.sub(r"[^ぁ-んァ-ヶ一-龠a-zA-Z0-9]", "", t)
    return {t[i:i + 2] for i in range(len(t) - 1)}


TITLE_BG = {u: bigrams(title(u).split("｜")[0]) for u in pages}
FACULTY_SUFFIX = {
    "bungaku", "hogaku", "keizai", "keiei", "igaku", "kyoiku", "riko",
    "nogaku", "yakugaku", "shakai", "shogaku", "gaikokugo", "kango",
    "rigaku", "ko", "fukushi", "kyoyo", "bunka", "jinbun", "kankyo",
    "ningen", "shinri", "eiyo", "bungei", "shika", "seimei", "bunri",
    "koryu", "chiiki", "sosei", "seisaku", "kankei", "gakuin", "joshi",
    "ika", "management", "design", "sports", "science", "kenko",
}
# タイトルで確認できる大学の種別（併願・比較の横リンク用。レベル主張はしない）
UNI_KIND = ["私立大学", "公立大学", "国公立", "女子大学", "医科大学",
            "教育大学", "外国語大学", "工業大学", "薬科大学", "看護",
            "県立", "市立", "府立", "都立", "公立", "女学院", "女子",
            "芸術", "文化", "国際", "経済", "経営", "法学", "理工", "工学"]
by_kind: dict[str, list[str]] = collections.defaultdict(list)
for s, u in spec.items():
    for kind in UNI_KIND:
        if kind in title(u).split("｜")[0]:
            by_kind[kind].append(s)
# 大学全体ページ（親を持たず、タイトルに大学を含む）= 併願・比較の横リンク先候補
UNI_ROOTS = [s for s, u in spec.items()
             if s not in parent
             and re.search(r"大学(に強い塾|対策|学部|・| )",
                           title(u).split("｜")[0])]
by_suffix: dict[str, list[str]] = collections.defaultdict(list)
for s in spec:
    by_suffix[s.rsplit("-", 1)[-1]].append(s)
by_segment: dict[str, list[str]] = collections.defaultdict(list)
for u in pages:
    if u != "/":
        by_segment[u.split("/")[1]].append(u)

# 個別の関連付け（タイトルから確認できる対応のみ）
MANUAL_SOURCES = {
    "/data/hitotsubashi-math/": ["/specialty/hitotsubashi/", "/data/",
                                 "/study-guides/nijishiken-math-data-kyuteidai/"],
    "/data/kyoto-rikei-math/": ["/specialty/kyodai/", "/data/",
                                "/study-guides/nijishiken-math-data-kyuteidai/"],
    "/data/osaka-rikei-math/": ["/specialty/osaka/", "/data/",
                                "/study-guides/nijishiken-math-data-kyuteidai/"],
    "/data/tohoku-rikei-math/": ["/specialty/tohoku/", "/data/",
                                 "/study-guides/nijishiken-math-data-kyuteidai/"],
    "/hikaku/oote-vs-kojinjuku/": ["/for-parents/", "/hikaku/erabikata-daigaku/",
                                   "/online-juku/"],
    "/ai-training/": ["/press/", "/media/"],
    "/referral/": ["/about/", "/contact/"],
    "/eitango/": ["/study-guides/", "/specialty/eigo/", "/online-juku/eigo/"],
    "/naming/": ["/about/naming/", "/legal/", "/privacy/"],
    "/about/naming/": ["/naming/", "/legal/", "/privacy/"],
    "/business/ai-training/": ["/site-map/", "/press/"],
    "/materials/roadmap/": ["/materials/terms/", "/study-guides/", "/pricing/"],
}

assigned_per_source = collections.Counter()
h2 = 0
targets = sorted([u for u in pages if INB[u] <= 5],
                 key=lambda u: (planned_inb[u], u))
for tgt in targets:
    need = 6 - planned_inb[tgt]
    if need <= 0:
        continue
    seg = tgt.split("/")[1] if tgt != "/" else ""
    slug = tgt.rstrip("/").rsplit("/", 1)[-1]
    suffix = slug.rsplit("-", 1)[-1]
    cand: dict[str, float] = {}

    def offer(src: str, score: float) -> None:
        if src in pages and src != tgt:
            cand[src] = max(cand.get(src, 0), score)

    for src in MANUAL_SOURCES.get(tgt, []):
        offer(src, 120)
    if tgt.startswith("/specialty/") and slug in spec:
        p = parent.get(slug)
        if p:
            offer(spec[p], 110)
            for sib in children[p]:
                if sib != slug:
                    offer(spec[sib], 100)
        for ch in children.get(slug, []):
            offer(spec[ch], 100)
        if suffix in FACULTY_SUFFIX or suffix in SUBJECT_SUFFIX:
            for peer in by_suffix.get(suffix, []):
                if peer != slug:
                    offer(spec[peer], 80)
        if "私立大学" in title(tgt):
            offer("/online-juku/shiritsu/", 90)
        if "国公立" in title(tgt) or "公立大学" in title(tgt):
            offer("/online-juku/kokkoritsu/", 90)
        for kind in UNI_KIND:
            if kind in title(tgt).split("｜")[0]:
                for peer in by_kind.get(kind, []):
                    if peer != slug and peer not in children.get(slug, []):
                        offer(spec[peer], 65)
        if slug in UNI_ROOTS:  # 他大学の全体ページと見比べる横リンク
            for peer in UNI_ROOTS:
                if peer != slug:
                    offer(spec[peer], 55)
        # 学部・科目名がタイトルに含まれる他ページ（同学部系統の横リンク）
        for peer in by_segment.get("specialty", []):
            if peer != tgt:
                overlap = len(TITLE_BG[tgt] & TITLE_BG[peer])
                if overlap >= 3:
                    offer(peer, 45 + overlap * 4)
        offer("/specialty/", 60)
        offer("/online-juku/", 50)
        offer("/daigaku-juken/", 45)
        offer("/hikaku/erabikata-daigaku/", 45)
    else:
        offer(f"/{seg}/", 70)
        for peer in by_segment.get(seg, []):
            if peer != tgt:
                overlap = len(TITLE_BG[tgt] & TITLE_BG[peer])
                offer(peer, 40 + overlap * 6)
        # 同テーマが他セグメントにある場合（例: 通信制・不登校・推薦）
        for peer in pages:
            if peer == tgt or peer == "/":
                continue
            overlap = len(TITLE_BG[tgt] & TITLE_BG[peer])
            if overlap >= 4:
                offer(peer, 35 + overlap * 6)
    ranked = sorted(
        cand.items(),
        key=lambda kv: (-(kv[1] - assigned_per_source[kv[0]] * 4
                          + min(INB[kv[0]], 60) * 0.1), kv[0]))
    for src, _score in ranked:
        if need <= 0:
            break
        if assigned_per_source[src] >= 12:
            continue
        total_src = sum(len(v) for v in plan[src].values())
        if total_src >= 20:
            continue
        if add(src, tgt, "peer"):
            assigned_per_source[src] += 1
            h2 += 1
            need -= 1

# ---------------------------------------------------------------- 節の生成
GROUP_HEAD = {
    "up": "大学全体・上位の対策ページへ戻る",
    "down": "配下の学部・科目・方式ページへ進む",
    "sibling": "同じ大学の学部・科目ページを見比べる",
    "subject": "科目別の専門対策ページで横に比べる",
    "hub_child": "この一覧から探せる関連ページ",
    "group": "大学群・区分の対策ページとあわせて見る",
    "region": "地域から探すオンライン塾のページ",
    "peer": "あわせて読み比べたい関連ページ（同じ学部・科目／他大学／近いテーマ）",
}
GROUP_ORDER = ["up", "down", "sibling", "subject", "group", "region",
               "hub_child", "peer"]


def section_html(src: str) -> str:
    groups = plan[src]
    is_spec = src.startswith("/specialty/")
    h2t = ("関連する対策ページへ進む（大学・学部・科目のつながり）" if is_spec
           else "近いテーマのページとあわせて読む")
    intro = (
        "学部・科目を絞る前に大学全体の方式と配点を確認し、併願先と比べるときは"
        "同じ学部・科目の他大学ページを並べて見ると、対策の優先順位を決めやすく"
        "なります。志望校や科目がまだ決まっていない段階でも、近いページから"
        "読み比べられます。"
        if is_spec else
        "塾選びや勉強の進め方は、時期・学年・科目で判断材料が変わります。"
        "近いテーマのページとあわせて読むと、自分の状況に合う順番を決めやすく"
        "なります。")
    parts = [f'<section id="r367a-wiring"><h2>{h2t}</h2><p>{intro}</p>']
    medical = "-igaku" in src or "医学部" in title(src).split("｜")[0]
    for g in GROUP_ORDER:
        tgts = groups.get(g)
        if not tgts:
            continue
        # 被リンクの少ない順に並べ、上限を設ける（down/hub_child は全件）
        tgts = sorted(tgts, key=lambda u: (INB[u], u))
        if g not in ("down", "hub_child"):
            tgts = tgts[:10]
        if any("-igaku" in t or "医学部" in title(t).split("｜")[0]
               for t in tgts):
            medical = True
        items = "".join(
            f'<li><a href="{t}">{html.escape(anchor(t))}</a></li>' for t in tgts)
        parts.append(f"<h3>{GROUP_HEAD[g]}</h3><ul>{items}</ul>")
    if medical:
        parts.append("<p>医学部対策は可能ですが、二次試験の理科は除きます。"
                     "対応できる科目と範囲は、相談のときに確認してください。</p>")
    parts.append(
        f'<p>どのページから始めるか迷う場合は、相談だけでも歓迎です。'
        f'無理な勧誘はしないので、まずは公式LINEから現在の状況をお聞かせください。'
        f'原則24時間以内に返信します。</p>'
        f'<p><a href="{LINE_URL}">無料相談を申し込む（公式LINE）</a>／'
        f'<a href="/pricing/">料金を確認する</a></p></section>')
    return "".join(parts)


def main() -> int:
    apply = "--apply" in sys.argv
    total_links = sum(len(v) for g in plan.values() for v in g.values())
    print(f"V1 up={v1_up} down={v1_down} / H1 sibling={h1} / V2 subject={v2}"
          f" / V3 hub-group-region={v3} / H2 peer={h2}")
    print(f"plan: sources={len(plan)} links={total_links}")
    after = [planned_inb[u] for u in pages]
    dist = collections.Counter(after)
    print("inbound after: min", min(after),
          "<=2", sum(1 for v in after if v <= 2),
          "<=3", sum(1 for v in after if v <= 3),
          "<=4", sum(1 for v in after if v <= 4),
          "<=5", sum(1 for v in after if v <= 5))
    print("dist 2-8:", [(k, dist[k]) for k in range(2, 9)])
    low_after = sorted(pages, key=lambda u: (planned_inb[u], u))[:15]
    print("lowest after:", [(planned_inb[u], u) for u in low_after])
    if not apply:
        for src in ["/specialty/aoyama-gakuin-bungaku/", "/specialty/chiba/",
                    "/specialty/fukuoka-online-juku/", "/study-guides/",
                    "/hikaku/oote-vs-kojinjuku/"]:
            if src in plan:
                print("\n===", src, {g: len(v) for g, v in plan[src].items()})
                print(section_html(src)[:1200])
        return 0
    changed = 0
    for src in sorted(plan):
        p = pages[src]
        t = texts[src]
        if 'id="r367a-wiring"' in t:
            continue
        sec = section_html(src)
        idx = t.rfind("</main>")
        assert idx > 0, src
        t = t[:idx] + sec + t[idx:]
        # lastmod を当日へ（未来日にはしない）
        t = re.sub(r'(<meta[^>]*name="last-modified"[^>]*content=")\d{4}-\d{2}-\d{2}(")',
                   rf"\g<1>{TODAY}\g<2>", t)
        t = re.sub(r'(<meta[^>]*content=")\d{4}-\d{2}-\d{2}("[^>]*name="last-modified")',
                   rf"\g<1>{TODAY}\g<2>", t)
        t = re.sub(r'("dateModified":")\d{4}-\d{2}-\d{2}(")',
                   rf"\g<1>{TODAY}\g<2>", t)
        p.write_text(t, encoding="utf-8")
        changed += 1
    print(f"applied: {changed} pages")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
