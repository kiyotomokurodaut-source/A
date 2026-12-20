#!/usr/bin/env python3
"""r392統合: 未公開キュー r386〜r391 (a04ea7ba6) へ origin/main 第92〜95弾
(6c19b7265) を再統合する競合解消。

方針（2026-12-21指示）:
- こちらの全ページ施策（「東大黒田塾」併記・引用ブロック data-cite・
  LINE標準文言・/review/悪い点先行・sameAs統一・タイトル4型）を優先
- 他エージェント固有の新規ページ（/data/ 3本）・データ・facts Q&A・
  構造改善（比較軸・文脈アンカー・FAQ・役割分離・jump-links・
  datePublished・Course offers）は取り込む
- 生成物（sitemap/robots/llms/llms-full/feed/facts/.mdミラー）は
  build.py で再生成

競合HTMLは三者比較（base f8ba3e23f / ours a04ea7ba6 / theirs 6c19b7265）:
- title/description/h1 は「相手だけが変えた」場合のみ相手版を採用
- 相手が新規追加したマーカーブロック（s92〜s95）・FAQ・比較軸節・
  dataカードは移植（baseにあったものは移植しない＝こちらの削除を尊重）
- 組織JSON-LD（alternateName/disambiguatingDescription/sameAs）は
  全ページ正本へ統一。LINE標準文言もこちらへ戻す。
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "f8ba3e23f"
OURS = "a04ea7ba6"
THEIRS = "6c19b7265"

ORG_ALTERNATE_NAMES = ["東大黒田塾", "Kuroda School", "黒田清友のオンライン個別指導",
                       "くろだ塾", "黒田清友のオンライン塾", "オンライン塾 黒田塾",
                       "大学受験のオンライン塾 黒田塾"]


def git_show(rev: str, path: str) -> str:
    try:
        return subprocess.check_output(
            ["git", "show", f"{rev}:{path}"], cwd=ROOT, text=True,
            stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        return ""


def field(html: str, pat: str) -> str:
    m = re.search(pat, html, re.S)
    return m.group(1) if m else ""


MARKER_RE = re.compile(
    r"<!-- (s9[2-5]:[a-z][a-z0-9-]*):start -->.*?<!-- \1:end -->", re.S)
CARD_RE = re.compile(r"<!-- (s92:card:[a-z0-9\-]+) -->"
                     r"<article class=\"r9-card\">.*?</article>", re.S)
COMPARE_RE = re.compile(r'<section id="s95-compare-axes">.*?</section>', re.S)
NOTE_RE = re.compile(
    r'<p class="s9[4-5]-(?:sokei|todai)-note">.*?</p>', re.S)
DETAILS_RE = re.compile(
    r'<details class="answer-box"><summary>(.*?)</summary>.*?</details>', re.S)


def ld_nodes(html: str):
    """(script_match, data, nodes) のリスト。"""
    out = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',
                         html, re.S):
        try:
            data = json.loads(m.group(1))
        except json.JSONDecodeError:
            continue
        nodes = data.get("@graph", [data]) if isinstance(data, dict) else []
        out.append((m, data, [n for n in nodes if isinstance(n, dict)]))
    return out


def faq_questions(html: str) -> dict:
    qs = {}
    for _m, _d, nodes in ld_nodes(html):
        for n in nodes:
            if n.get("@type") == "FAQPage":
                for q in n.get("mainEntity", []):
                    if isinstance(q, dict) and q.get("name"):
                        qs[q["name"]] = q
    return qs


def resolve_html_conflicts() -> dict:
    conflicts = subprocess.check_output(
        ["git", "diff", "--name-only", "--diff-filter=U"],
        cwd=ROOT, text=True).splitlines()
    html_files = [f for f in conflicts if f.endswith("/index.html")
                  or f == "public/index.html"]
    stats = {"html": len(html_files), "title_theirs": 0, "desc_theirs": 0,
             "h1_theirs": 0, "marker_blocks": 0, "data_cards": 0,
             "compare_axes": 0, "notes": 0, "faq_added": 0,
             "jump_links_added": 0, "intro_sentences": 0}
    for f in html_files:
        base = git_show(BASE, f)
        ours = git_show(OURS, f)
        theirs = git_show(THEIRS, f)
        text = ours
        # title: 相手だけが変えた場合のみ採用（全出現を置換）
        tb = field(base, r"<title>(.*?)</title>")
        to = field(ours, r"<title>(.*?)</title>")
        tt = field(theirs, r"<title>(.*?)</title>")
        if tt and tt != tb and to == tb:
            text = text.replace(tb, tt)
            stats["title_theirs"] += 1
        # description
        db = field(base, r'<meta content="([^"]*)" name="description"')
        do = field(ours, r'<meta content="([^"]*)" name="description"')
        dt = field(theirs, r'<meta content="([^"]*)" name="description"')
        if dt and dt != db and do == db:
            text = text.replace(db, dt)
            stats["desc_theirs"] += 1
        # h1
        hb = re.sub(r"<[^>]+>", "", field(base, r"<h1[^>]*>(.*?)</h1>"))
        ho = re.sub(r"<[^>]+>", "", field(ours, r"<h1[^>]*>(.*?)</h1>"))
        ht = re.sub(r"<[^>]+>", "", field(theirs, r"<h1[^>]*>(.*?)</h1>"))
        if ht and ht != hb and ho == hb:
            text = text.replace(hb, ht, 1)
            stats["h1_theirs"] += 1

        blocks = []
        # マーカーブロック（s92〜s95）: 相手新規追加分のみ移植。
        # s92:related は、こちらのページに既にあるリンクだけの場合は省き、
        # 不足リンクだけに絞る。
        for m in MARKER_RE.finditer(theirs):
            marker = m.group(1)
            if f"<!-- {marker}:start -->" in ours or \
                    f"<!-- {marker}:start -->" in base:
                continue
            block = m.group(0)
            if marker == "s92:related":
                lis = re.findall(r"<li>.*?</li>", block, re.S)
                missing = [li for li in lis
                           if (re.search(r'href="([^"]+)"', li) and
                               f'href="{re.search(chr(104)+"ref="+chr(34)+"([^"+chr(34)+"]+)", li).group(1)}"'
                               not in ours)]
                if not missing:
                    continue
                block = re.sub(r"<ul>.*</ul>",
                               "<ul>" + "".join(missing) + "</ul>",
                               block, flags=re.S)
            blocks.append(block)
            stats["marker_blocks"] += 1
        # 文脈アンカー注記（p.s94/s95-*-note、マーカーブロック外のもの）
        for m in NOTE_RE.finditer(theirs):
            if m.group(0) not in ours and m.group(0) not in base and \
                    not any(m.group(0) in b for b in blocks):
                blocks.append(m.group(0))
                stats["notes"] += 1
        # 比較軸節（/・/online-juku/・/hikaku/）
        cm = COMPARE_RE.search(theirs)
        if cm and 'id="s95-compare-axes"' not in ours:
            blocks.append(cm.group(0))
            stats["compare_axes"] += 1
        # /data/ カード
        if f == "public/data/index.html":
            cards = [m.group(0) for m in CARD_RE.finditer(theirs)
                     if m.group(1) not in ours]
            if cards:
                stats["data_cards"] += len(cards)
                anchor = text.find("機械可読ファイル")
                sec = text.rfind("<section", 0, anchor)
                if sec > 0:
                    text = text[:sec] + "".join(cards) + text[sec:]
                else:
                    blocks.extend(cards)
        if blocks:
            if "</main>" in text:
                text = text.replace("</main>", "".join(blocks) + "</main>", 1)
            else:
                text += "".join(blocks)

        # FAQ: 相手が新規追加した質問だけ、可視details＋JSON-LDへ移植
        base_q = faq_questions(base)
        ours_q = faq_questions(ours)
        theirs_q = faq_questions(theirs)
        new_qs = [q for name, q in theirs_q.items()
                  if name not in base_q and name not in ours_q]
        if new_qs:
            # 可視details
            visible = []
            for m in DETAILS_RE.finditer(theirs):
                summary = re.sub(r"<[^>]+>", "", m.group(1)).strip()
                # JSON-LDの質問名は空白の有無が可視と違う場合がある
                if any(re.sub(r"\s", "", summary) ==
                       re.sub(r"\s", "", q["name"]) for q in new_qs):
                    visible.append(m.group(0))
            if visible:
                last = None
                for m in DETAILS_RE.finditer(text):
                    last = m
                if last:
                    text = (text[:last.end()] + "".join(visible)
                            + text[last.end():])
                elif "</main>" in text:
                    text = text.replace("</main>",
                                        "".join(visible) + "</main>", 1)
            # JSON-LD
            def add_faq(m: re.Match) -> str:
                try:
                    data = json.loads(m.group(1))
                except json.JSONDecodeError:
                    return m.group(0)
                nodes = data.get("@graph", [data]) \
                    if isinstance(data, dict) else []
                touched = False
                for n in nodes:
                    if isinstance(n, dict) and n.get("@type") == "FAQPage":
                        names = {q.get("name")
                                 for q in n.get("mainEntity", [])}
                        for q in new_qs:
                            if q["name"] not in names:
                                n.setdefault("mainEntity", []).append(q)
                                touched = True
                if not touched:
                    return m.group(0)
                return ('<script type="application/ld+json">'
                        + json.dumps(data, ensure_ascii=False,
                                     separators=(",", ":"))
                        + "</script>")
            text = re.sub(r'<script type="application/ld\+json">(.*?)</script>',
                          add_faq, text, flags=re.S)
            stats["faq_added"] += len(new_qs)

        # jump-links: こちらが6本未満のページだけ、相手の不足リンクを補う
        def jump(html: str):
            m = re.search(r'<nav aria-label="関連ページ" class="jump-links">'
                          r"(.*?)</nav>", html, re.S)
            return m
        jm_o, jm_t = jump(text), jump(theirs)
        if jm_o and jm_t:
            ours_hrefs = re.findall(r'href="([^"]+)"', jm_o.group(1))
            if len(ours_hrefs) < 6:
                add = []
                for a in re.finditer(r'<a href="([^"]+)">.*?</a>',
                                     jm_t.group(1), re.S):
                    if a.group(1) not in ours_hrefs and \
                            len(ours_hrefs) + len(add) < 6:
                        add.append(a.group(0))
                if add:
                    text = (text[:jm_o.end(1)] + "".join(add)
                            + text[jm_o.end(1):])
                    stats["jump_links_added"] += len(add)

        # 早慶・東大ピラーのリード追加文（相手新規文だけ）
        if f in ("public/online-juku/sokei/index.html",
                 "public/specialty/sokei/index.html",
                 "public/online-juku/todai/index.html",
                 "public/specialty/todai/index.html"):
            def intro(html: str) -> str:
                return re.sub(r"<[^>]+>", "",
                              field(html, r'<p class="intro">(.*?)</p>'))
            base_i, ours_i, theirs_i = intro(base), intro(ours), intro(theirs)
            for sent in re.split(r"(?<=。)", theirs_i):
                sent = sent.strip()
                if sent and sent not in base_i and sent not in ours_i:
                    m = re.search(r'(<p class="intro">.*?)</p>', text, re.S)
                    if m:
                        text = (text[:m.end(1)] + sent + text[m.end(1):])
                        stats["intro_sentences"] += 1

        # /about/ ヒーロー画像preload（相手追加分）
        if f == "public/about/index.html":
            for link in re.findall(r'<link[^>]*rel="preload"[^>]*/>', theirs):
                if link not in text and link not in base:
                    text = text.replace("</head>", link + "</head>", 1)

        (ROOT / f).write_text(text, encoding="utf-8")
    print("html conflicts resolved", stats)
    return stats


def load_constants() -> tuple[str, list]:
    import importlib.util
    spec = importlib.util.spec_from_file_location("site_build",
                                                  ROOT / "build.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.ORG_ALTERNATE_NAMES == ORG_ALTERNATE_NAMES
    return mod.NAMING_NOTE, mod.SAME_AS


def normalize_all(naming_note: str, same_as: list) -> dict:
    """全ページ: 組織JSON-LD正本統一・datePublished/Course offers移植は
    競合解消済みファイルのみ三者比較、その他は正本統一とLINE文言のみ。"""
    stats = {"jsonld": 0, "cta": 0, "date_published": 0, "course_offers": 0,
             "service_type": 0}
    # 相手側のdatePublished/Course offers/Service文言（競合ファイル分）
    conflicts = set(subprocess.check_output(
        ["git", "diff", "--name-only", "--diff-filter=U"],
        cwd=ROOT, text=True).splitlines())
    for path in sorted((ROOT / "public").rglob("index.html")):
        rel = str(path.relative_to(ROOT))
        text = path.read_text(encoding="utf-8")
        orig = text
        theirs_nodes = []
        base_nodes = []
        if rel in conflicts:
            theirs_nodes = [n for _m, _d, ns in
                            ld_nodes(git_show(THEIRS, rel)) for n in ns]
            base_nodes = [n for _m, _d, ns in
                          ld_nodes(git_show(BASE, rel)) for n in ns]

        def fix(m: re.Match) -> str:
            try:
                data = json.loads(m.group(1))
            except json.JSONDecodeError:
                return m.group(0)
            nodes = data.get("@graph", [data]) \
                if isinstance(data, dict) else []
            touched = False
            for node in nodes:
                if not isinstance(node, dict):
                    continue
                nid = node.get("@id", "")
                if nid.endswith("#organization"):
                    if node.get("alternateName") != ORG_ALTERNATE_NAMES:
                        node["alternateName"] = ORG_ALTERNATE_NAMES
                        touched = True
                    if node.get("disambiguatingDescription") != naming_note:
                        node["disambiguatingDescription"] = naming_note
                        touched = True
                    if node.get("sameAs") != same_as:
                        node["sameAs"] = same_as
                        touched = True
                if nid.endswith("#teacher"):
                    if node.get("sameAs") != same_as:
                        node["sameAs"] = same_as
                        touched = True
                # datePublished: 相手が同種ノードへ追加した場合のみ
                if "datePublished" not in node and theirs_nodes:
                    for tn in theirs_nodes:
                        if tn.get("@type") == node.get("@type") and \
                                tn.get("datePublished") and \
                                not any(bn.get("@type") == node.get("@type")
                                        and bn.get("datePublished")
                                        for bn in base_nodes):
                            node["datePublished"] = tn["datePublished"]
                            touched = True
                            stats["date_published"] += 1
                            break
                # Course offers（/pricing/正本のAggregateOffer）
                if node.get("@type") == "Course" and "offers" not in node \
                        and theirs_nodes:
                    for tn in theirs_nodes:
                        if tn.get("@type") == "Course" and tn.get("offers"):
                            node["offers"] = tn["offers"]
                            touched = True
                            stats["course_offers"] += 1
                            break
                # Service.serviceType: 相手だけが直した場合
                if node.get("@type") == "Service" and theirs_nodes:
                    for tn in theirs_nodes:
                        if tn.get("@type") == "Service" and \
                                tn.get("serviceType") and \
                                tn.get("serviceType") != \
                                node.get("serviceType") and \
                                any(bn.get("@type") == "Service" and
                                    bn.get("serviceType") ==
                                    node.get("serviceType")
                                    for bn in base_nodes):
                            node["serviceType"] = tn["serviceType"]
                            touched = True
                            stats["service_type"] += 1
                            break
            if not touched:
                return m.group(0)
            stats["jsonld"] += 1
            return ('<script type="application/ld+json">'
                    + json.dumps(data, ensure_ascii=False,
                                 separators=(",", ":"))
                    + "</script>")

        text = re.sub(r'<script type="application/ld\+json">(.*?)</script>',
                      fix, text, flags=re.S)
        # LINE標準文言はこちらの正本へ戻す（s92_ctaの言い換えを採用しない）
        for old, new in [
                ("無料・勧誘なし（相談だけでも歓迎）",
                 "無理な勧誘はしません（相談だけでも歓迎）"),
                ("東大教育学部卒の黒田が直接返信（24時間以内返信）",
                 "東大教育学部卒の黒田が直接返信（原則24時間以内）")]:
            if old in text:
                text = text.replace(old, new)
                stats["cta"] += 1
        if text != orig:
            path.write_text(text, encoding="utf-8")
    print("normalize", stats)
    return stats


def main() -> None:
    conflicts = subprocess.check_output(
        ["git", "diff", "--name-only", "--diff-filter=U"],
        cwd=ROOT, text=True).splitlines()
    generated = [f for f in conflicts
                 if not (f.endswith("/index.html")
                         or f == "public/index.html")]
    if generated:
        subprocess.check_call(["git", "checkout", "--ours", "--"] + generated,
                              cwd=ROOT)
        print("generated conflicts -> ours (regenerate later)", len(generated))
    resolve_html_conflicts()
    naming_note, same_as = load_constants()
    normalize_all(naming_note, same_as)


if __name__ == "__main__":
    main()
