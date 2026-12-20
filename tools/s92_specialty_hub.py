#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第92弾: /specialty/ ハブ再編（1,000本リンク置き場の解消）。

    python3 tools/s92_specialty_hub.py            # 適用（冪等）
    python3 tools/s92_specialty_hub.py --check    # 未適用なら exit 1

やること:
1. /specialty/index.html の本文を「要点＋理由＋3つの指導＋大学群7リンク＋主要軸＋
   料金＋FAQ＋CTA＋学習ガイド」にスリム化する。
2. 崩れていた見出し構造（#method の3カードの間に地域H3が混入）を修正し、
   地域導線は /area/ へ寄せる。
3. 旧トップにあった過剰リンク（大学別・学部別・推薦・医学部・地域など）は、
   大学群／学部／分野の子ハブへ「あわせて確認したい専門対策ページ」として移す。
4. linkgraph の被リンク3本以上・深度3以内・404なしを検証し、満たさないページは
   子ハブへの追加リンクで補う。
"""
from __future__ import annotations

import argparse
import collections
import html
import posixpath
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SPEC = PUBLIC / "specialty" / "index.html"
START = "<!-- s92:hub:start -->"
END = "<!-- s92:hub:end -->"
REL_START = "<!-- s92:related:start -->"
REL_END = "<!-- s92:related:end -->"

STATIONS = {
    "myogadani", "gokokuji", "edogawabashi", "iidabashi", "ochanomizu-eki",
    "nezu", "yushima",
}
REGION_PAGES = {
    "hokkaido", "tohoku-chiho", "kanto-chiho", "chubu-chiho", "kinki-chiho",
    "chugoku-chiho", "shikoku-chiho", "kyushu-okinawa",
}
PREF_PAGES = set("""
hokkaido aomori iwate miyagi akita yamagata fukushima ibaraki tochigi gunma
saitama-ken chiba-ken tokyo kanagawa niigata toyama ishikawa fukui yamanashi
nagano gifu shizuoka aichi mie shiga kyoto osaka-fu hyogo nara wakayama tottori
shimane okayama hiroshima yamaguchi tokushima kagawa ehime kochi fukuoka saga
nagasaki kumamoto oita miyazaki kagoshima okinawa
bunkyo chiyoda shinjuku todaimae hongo-sanchome kasuga korakuen
""".split())

NEW_SECTIONS = """{start}
<section id="daigakugun-hub"><h2>大学群から専門対策を探す（7つ）</h2>
<p>志望校の大学群を選ぶと、その大学群の対策ハブに進めます。配点・方式・出題形式の違いから、塾に頼む範囲と学習計画を決めるページです。学部別・科目別のページは、各ハブからたどれます。</p>
<div class="r9-card-grid">
<article class="r9-card"><h3><a href="/online-juku/todai/">東大（東京大学）</a></h3><p>全科目記述式の東大二次試験。科類別の配点と過去問の使い方は<a href="/specialty/todai/">東京大学の専門対策</a>で確認できます。</p></article>
<article class="r9-card"><h3><a href="/specialty/kyodai-juku/">京大（京都大学）</a></h3><p>前期日程・記述中心の二次試験。<a href="/online-juku/kyodai/">京大受験のオンライン塾</a>もあわせて確認できます。</p></article>
<article class="r9-card"><h3><a href="/online-juku/sokei/">早慶（早稲田・慶應）</a></h3><p>学部・方式ごとに配点が大きく違う2大学。<a href="/specialty/sokei/">早慶の科目別対策</a>から学部別のページへ進めます。</p></article>
<article class="r9-card"><h3><a href="/online-juku/march/">MARCH（明治・青山学院・立教・中央・法政）</a></h3><p>5大学の配点・方式の違いから、塾に頼む範囲を1つに絞る考え方。<a href="/specialty/march/">MARCHの専門対策</a>も参照してください。</p></article>
<article class="r9-card"><h3><a href="/specialty/kankandoritsu-juku/">関関同立（同志社・立命館・関西学院・関西）</a></h3><p>関西の私立4大学。<a href="/online-juku/kankandoritsu/">関関同立のオンライン塾</a>で日程と配点を整理できます。</p></article>
<article class="r9-card"><h3><a href="/specialty/kyutei-juku/">旧帝大・国公立</a></h3><p>旧帝大の二次試験の性格と共通テストの足切り。<a href="/specialty/kokkouritsu/">国公立大学の専門対策</a>・<a href="/specialty/chihou-kokkouritsu-juku/">地方国公立大学の専門対策</a>も確認できます。</p></article>
<article class="r9-card"><h3><a href="/specialty/nitto-komasen/">中堅私大（日東駒専・成成明学・産近甲龍）</a></h3><p>基礎・標準の精度で決まる大学群。<a href="/specialty/sankinkoryu/">産近甲龍の専門対策</a>・<a href="/specialty/seisei-meigaku/">成成明学の専門対策</a>も確認できます。</p></article>
</div></section>
<section id="jiku-hub"><h2>地域・試験種別・科目・状況から探す</h2>
<ul>
<li><strong>地域別：</strong><a href="/area/">全国47都道府県の大学受験対策ページ</a>（文京区・茗荷谷・護国寺などの地域ページもここから）</li>
<li><strong>学部別（大学×学部）：</strong><a href="/specialty/zenkoku-gakubu/">全国大学の学部別対策</a></li>
<li><strong>共通テスト：</strong><a href="/specialty/kyotsu-test/">共通テスト科目別の専門対策</a>・<a href="/kyotsu/">共通テストの科目別対策</a></li>
<li><strong>推薦・総合型：</strong><a href="/specialty/suisen/">大学別の推薦・総合型対策</a>・<a href="/suisen/">推薦・総合型の大学別一覧</a></li>
<li><strong>科目別：</strong><a href="/subject/">科目別の勉強法</a>・<a href="/specialty/eigo/">英語の専門対策</a></li>
<li><strong>状況別：</strong><a href="/specialty/nijishiken/">二次試験・記述の専門対策</a>・<a href="/online-juku/ronin/">浪人・宅浪</a>・<a href="/online-juku/futoko/">不登校</a>・<a href="/online-juku/shakaijin/">社会人・再受験</a></li>
<li><strong>医学部：</strong><a href="/specialty/igakubu-juku/">医学部の塾（二次試験の理科は除きます）</a></li>
<li><strong>過去問・参考書：</strong><a href="/kakomon-taisaku/">過去問の使い方</a>・<a href="/sankosho-fukushuu/">参考書・復習の進め方</a></li>
<li><strong>公開データ：</strong><a href="/data/">大学入試・共通テストの一次データ</a></li>
<li><strong>料金・相談：</strong><a href="/pricing/">料金</a>・<a href="/contact/">無料の受験戦略診断</a>・<a href="/site-map/">サイトマップ</a></li>
</ul></section>
{end}"""

NEW_CTA = (
    '<div class="cta-box"><h2>志望校に向けた、いま最優先の一手を決める。</h2>'
    '<p>45分の無料相談で、現在地・科目配分・次の7日を整理します。無料・勧誘なし・24時間以内返信（東大教育学部卒の黒田が直接返信します）。</p>'
    '<a class="btn btn-line" href="/contact/?topic=specialty-strategy&amp;source=site#consultation-flow" rel="nofollow">無料の受験戦略診断へ</a></div>'
)

AREA_NOTE = (
    '<p>文京区や茗荷谷・護国寺・飯田橋など、地域ごとの受験環境は'
    '<a href="/area/">全国47都道府県の大学受験対策ページ</a>にまとめています。</p>'
)

# 移転先の候補（最初に意味の合う子ハブ、足りなければプールから補う）
POOL = [
    "/specialty/zenkoku-gakubu/", "/specialty/igakubu-juku/", "/specialty/suisen/",
    "/specialty/shoronbun/", "/specialty/kokkouritsu/", "/specialty/chihou-kokkouritsu-juku/",
    "/specialty/kyutei-juku/", "/specialty/march/", "/specialty/sokei/",
    "/specialty/waseda/", "/specialty/keio/", "/specialty/joshi/",
    "/specialty/tokyo/", "/area/", "/online-juku/suisen/", "/online-juku/",
]


def host_for(href: str) -> str | None:
    if not href.startswith("/specialty/"):
        return None
    slug = href[len("/specialty/"):].strip("/")
    if "/" in slug or not slug:
        return None
    if slug in STATIONS or slug in REGION_PAGES or slug in PREF_PAGES:
        return "/area/"
    if "suisen" in slug:
        return "/specialty/suisen/"
    if "shoronbun" in slug:
        return "/specialty/shoronbun/"
    if "igaku" in slug or slug.endswith("-ika") or "igakubu" in slug:
        return "/specialty/igakubu-juku/"
    for pre, host in (
        ("waseda", "/specialty/waseda/"), ("keio", "/specialty/keio/"),
        ("sokei", "/specialty/sokei/"), ("meiji", "/specialty/meiji/"),
        ("aoyama", "/specialty/aoyama-gakuin/"), ("rikkyo", "/specialty/rikkyo/"),
        ("chuo", "/specialty/chuo/"), ("hosei", "/specialty/hosei/"),
        ("todai", "/specialty/todai/"), ("kyodai", "/specialty/kyodai/"),
        ("osaka", "/specialty/osaka/"), ("nagoya", "/specialty/nagoya/"),
        ("tohoku", "/specialty/tohoku-dai/"), ("kyushu", "/specialty/kyushu-dai/"),
        ("hokudai", "/specialty/hokudai/"), ("kyotsu", "/specialty/kyotsu-test/"),
        ("joshi", "/specialty/joshi/"),
    ):
        if slug.startswith(pre):
            return host
    return "/specialty/zenkoku-gakubu/"


def pages_map() -> dict[str, Path]:
    out = {}
    for p in PUBLIC.rglob("index.html"):
        u = "/" + str(p.relative_to(PUBLIC)).replace("index.html", "")
        out[u] = p
    return out


def page_weight(path: Path) -> int:
    s = path.read_text(errors="ignore")
    total = len(s.encode())
    for m in re.finditer(
        r'<link[^>]*rel=["\']stylesheet["\'][^>]*href=["\']([^"\']+)|'
        r'<link[^>]*href=["\']([^"\']+)["\'][^>]*rel=["\']stylesheet', s):
        h = m.group(1) or m.group(2)
        f = PUBLIC / h.split("?")[0].lstrip("/")
        if f.is_file():
            total += f.stat().st_size
    for m in re.finditer(r'<script[^>]*src=["\']([^"\']+)', s):
        f = PUBLIC / m.group(1).split("?")[0].lstrip("/")
        if f.is_file():
            total += f.stat().st_size
    return total


def build_slim_main(raw: str) -> tuple[str, str, dict[str, str]]:
    """旧 main から新しい main を組み立てる。(new_main, old_main, anchors)"""
    a = raw.find("<main")
    b = raw.find("</main>")
    main = raw[a:b]

    # 1) 冒頭（パンくず・h1・intro・byline）〜 cite-summary/why/method の手前まで
    head_end = main.find('<section id="cite-summary"')
    head = main[:head_end]

    # 2) cite-summary + why + method（<section id="pages"> の直前まで）
    pages_i = main.find('<section id="pages">')
    body_top = main[head_end:pages_i]
    # #method の3カードの間に混じった地域H3カードを撤去
    region_card = re.compile(
        r'<article class="r9-card"><h3><a href="/specialty/(?:'
        + "|".join(sorted(STATIONS)) + r')/">.*?</article>', re.S)
    body_top, n_region = region_card.subn("", body_top)
    if n_region != 7:
        raise SystemExit(f"地域カードの除去数が想定外: {n_region}")
    # /area/ への地域導線を method 内（3カードのグリッドの後）に置く
    body_top = body_top.replace(
        '</article></div><p>指導を担当するのは、',
        '</article></div>' + AREA_NOTE + '<p>指導を担当するのは、', 1)

    def grab(start_marker: str, end_marker: str | None = None) -> str:
        i = main.find(start_marker)
        if i < 0:
            raise SystemExit(f"見つからない: {start_marker}")
        if end_marker is None:
            j = main.find("</section>", i)
            return main[i:j + len("</section>")]
        j = main.find(end_marker, i)
        if j < 0:
            raise SystemExit(f"見つからない: {end_marker}")
        return main[i:j + len(end_marker)]

    pricing = grab('<section id="pricing-note">')
    cta_mid = grab("<!-- r27:cro-mid:start -->", "<!-- r27:cro-mid:end -->")
    faq = grab('<section id="faq">')
    guides = grab("<!-- r31:hub-guides:start -->", "<!-- r31:hub-guides:end -->")
    ed = re.search(r'<p class="editor-note">.*?</p>', main, re.S)
    editor = ed.group(0) if ed else ""

    new_main = "".join([
        head,
        body_top,
        NEW_SECTIONS.format(start=START, end=END),
        pricing,
        cta_mid,
        faq,
        NEW_CTA,
        guides,
        '<nav aria-label="関連ページ" class="jump-links">'
        '<a href="/university-exam/">大学受験の個別指導</a>'
        '<a href="/study-guides/">学習ガイド一覧</a>'
        '<a href="/faq/">よくある質問</a>'
        '<a href="/data/">公開データ</a></nav>',
        editor,
    ])

    anchors: dict[str, str] = {}
    for m in re.finditer(r'<a[^>]*href="(/[^"#?]+)"[^>]*>(.*?)</a>', main, re.S):
        href = m.group(1)
        t = html.unescape(re.sub(r"<[^>]+>", "", m.group(2))).strip()
        t = re.sub(r"\s+", " ", t)
        if href not in anchors and t:
            anchors[href] = t

    # 目次（r7-toc）のリンク先を新しい見出しへ差し替える
    new_main = new_main.replace(
        '<li><a href="#pages">志望校別の専門対策ページ</a></li>'
        '<li><a href="#grade">学年別の専門対策の進め方</a></li>',
        '<li><a href="#daigakugun-hub">大学群から専門対策を探す</a></li>'
        '<li><a href="#jiku-hub">地域・試験種別・科目・状況から探す</a></li>',
    )
    return new_main, main, anchors


def add_related(path: Path, items: list[tuple[str, str]]) -> int:
    raw = path.read_text(encoding="utf-8")
    # ページ内のどこか（本文・フッター含む）に既にあるリンクは重複させない
    items = [(h, t) for h, t in items if f'href="{h}"' not in raw]
    if not items:
        return 0
    if REL_START in raw:
        add = "".join(f'<li><a href="{h}">{html.escape(t)}</a></li>' for h, t in items)
        raw = raw.replace(REL_END, add + REL_END, 1)
    else:
        add = ("".join(f'<li><a href="{h}">{html.escape(t)}</a></li>' for h, t in items))
        block = (REL_START + '<section class="s92-related" id="s92-related">'
                 '<h2>あわせて確認したい専門対策ページ</h2><ul>' + add + '</ul></section>'
                 + REL_END)
        i = raw.rfind("</main>")
        raw = raw[:i] + block + raw[i:]
    path.write_text(raw, encoding="utf-8")
    return len(items)


def verify() -> list[str]:
    """linkgraph 相当（被リンク3本以上・深度3以内・404なし）を検証。"""
    PAGES = pages_map()
    HREF = re.compile(r'href="([^"#]+)"')

    def resolve(base, href):
        if href.startswith(("http://", "https://", "mailto:", "tel:", "javascript:", "data:")):
            return None
        href = href.split("?")[0].split("#")[0]
        if not href:
            return None
        u = href if href.startswith("/") else posixpath.normpath(posixpath.join(base, href))
        if not u.startswith("/"):
            u = "/" + u
        if u.endswith("/index.html"):
            u = u[:-len("index.html")]
        elif not u.endswith("/") and "." not in u.rsplit("/", 1)[-1]:
            u += "/"
        return u

    graph = collections.defaultdict(set)
    dead = []
    for url, f in PAGES.items():
        for h in HREF.findall(f.read_text(errors="ignore")):
            r = resolve(url, h)
            if r is None:
                continue
            if r in PAGES and r != url:
                graph[url].add(r)
            elif ("." not in r.rsplit("/", 1)[-1]) and not (PUBLIC / r.strip("/")).exists():
                dead.append(f"{url} -> {h}")
    inbound = collections.Counter()
    for s, ds in graph.items():
        for d in ds:
            inbound[d] += 1
    depth = {"/": 0}
    q = collections.deque(["/"])
    while q:
        cur = q.popleft()
        for d in graph.get(cur, ()):
            if d not in depth:
                depth[d] = depth[cur] + 1
                q.append(d)
    issues = []
    for u in PAGES:
        if u == "/":
            continue
        if inbound[u] <= 2:
            issues.append(f"inbound {inbound[u]}: {u}")
        if u not in depth:
            issues.append(f"unreached: {u}")
        elif depth[u] > 3:
            issues.append(f"depth {depth[u]}: {u}")
    issues += dead[:20]
    return issues


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    raw = SPEC.read_text(encoding="utf-8")
    if START in raw:
        print("s92_specialty_hub: 適用済み")
        if args.check:
            return 0
        issues = verify()
        print("verify:", "OK" if not issues else f"{len(issues)}件")
        for i in issues[:20]:
            print("  ", i)
        return 0 if not issues else 1

    if args.check:
        print("s92_specialty_hub: 未適用（/specialty/ がスリム化されていない）")
        return 1

    new_main, old_main, anchors = build_slim_main(raw)
    a = raw.find("<main")
    b = raw.find("</main>")
    new_raw = raw[:a] + new_main + raw[b:]
    SPEC.write_text(new_raw, encoding="utf-8")

    old_hrefs = set(re.findall(r'href="(/[^"#?]+)"', old_main))
    new_hrefs = set(re.findall(r'href="(/[^"#?]+)"', new_main))
    removed = sorted(old_hrefs - new_hrefs)
    print(f"/specialty/ outlink: {len(old_hrefs)} -> {len(new_hrefs)} (removed {len(removed)})")

    # 1) 意味の合う子ハブへ移転（重複はスキップ）
    buckets = collections.defaultdict(list)
    for href in removed:
        host = host_for(href)
        if host and host != href:
            buckets[host].append((href, anchors.get(href, href)))
        elif href.startswith('/study-guides/'):
            # 共通テスト系ガイドは /specialty/kyotsu-test/ へ集約
            if 'kyotsu' in href:
                buckets['/specialty/kyotsu-test/'].append((href, anchors.get(href, href)))
    moved = 0
    for host, items in sorted(buckets.items()):
        hp = PUBLIC / host.strip("/") / "index.html"
        if not hp.exists():
            continue
        moved += add_related(hp, items)
    print(f"子ハブへ移転したリンク: {moved}")

    # 2) 被リンク・深度を検証し、足りないページはプールの子ハブへ補う
    for _round in range(20):
        issues = verify()
        low = [i for i in issues if i.startswith("inbound ")]
        if not low:
            break
        targets = [i.split(": ", 1)[1] for i in low]
        added = 0
        for t in targets:
            for host in POOL:
                hp = PUBLIC / host.strip("/") / "index.html"
                if not hp.exists() or host == t:
                    continue
                hraw = hp.read_text(encoding="utf-8")
                if f'href="{t}"' in hraw:
                    continue
                if page_weight(hp) > 210_000:
                    continue
                add_related(hp, [(t, anchors.get(t, t) or t)])
                added += 1
                break
        if not added:
            break
    issues = verify()
    print("verify:", "OK" if not issues else f"{len(issues)}件")
    for i in issues[:30]:
        print("  ", i)
    return 0 if not issues else 1


if __name__ == "__main__":
    sys.exit(main())
