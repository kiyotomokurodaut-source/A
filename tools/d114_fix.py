#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""d114（2026-12-04）: 82観点の点検（tools/d114_audit.py）で「弱い」と出た項目を直す。

    python3 tools/d114_fix.py           # 適用（何度実行しても同じ結果）
    python3 tools/d114_fix.py --check   # 適用が残っていれば 1 を返す（書き込みなし）

直すもの（すべて本人の方針どおり・事実の追加なし）:
1. 理科の範囲表記を本人の指定へ（高校受験は全範囲・大学受験は基礎科目まで）。
   置き換え規則は r101 と同じ（tools/r101_pages.py の rika_text）を使い、二重管理しない。
2. 主題名が重なる title（共食い）を、ページごとの意図が分かる題名へ。
   東京科学大のページに「対策の塾選び」を入れ、題名に黒田塾を付ける。
3. 都道府県ページ（46件）の title を「〇〇県の大学受験オンライン塾｜…」へ
   （教室はないので「オンライン塾」と明記。地域名＋塾の検索の受け皿）。
4. 学習ガイド一覧（/study-guides/）: 古い ItemList（167件・重複）を外して 250KB 未満へ。
   一覧カードに未掲載だった7本を足す（トップから3クリック以内にする）。
5. 被リンクが少ないページへ、内容の近いページの「あわせて読みたい」から1本ずつ足す。
   /referral/ と /naming/ は料金・FAQの本文から案内する。
6. /study-guides/online-juku-demerit/ に、ほかの記事と同じ関連記事・LINE相談カード・追従バーを置く。
7. FAQ の構造化データにあって画面にない問い（2ページ・3問）を画面にも出す。
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import d114_audit as A  # noqa: E402
import line_cro_r27 as CRO  # noqa: E402
import prefecture_data_r24 as PD  # noqa: E402
from r101_pages import KISO, rika_text as _rika_r101  # noqa: E402


def rika_text(s: str) -> str:
    """r101 の規則に、r101 で拾えなかった言い回しを1つ足す。"""
    s = _rika_r101(s)
    return s.replace("理科は共通テストレベルまで対応します。", f"理科は大学受験では{KISO}まで対応します。")

TODAY = "2026-12-04"
TODAY_JA = "2026年12月4日"

RETITLE = {
    "study-guides/junior-high-online-tutoring": "集団塾とオンライン個別指導の併用｜中学受験の使い分け｜黒田塾",
    "specialty/kyotsu-test": "共通テストの時間配分｜科目別の目安と2027年度予想｜黒田塾",
    "study-guides/online-tutoring-fees": "オンライン個別指導の追加費用｜月額の仕組みと見抜き方｜黒田塾",
    "study-guides/todai-bunkei-math-strategy": "東大文系数学の方針と場合分け｜自作例題で練習｜黒田塾",
    "specialty/kansai-suisen": "関西大学AO・推薦の出願条件｜学部別の確認手順｜黒田塾",
    "specialty/tokyo-kagaku": "東京科学大対策の塾選び｜理工750点と医歯学の配点｜黒田塾",
}

PREF_OLD = "の大学受験対策｜"
PREF_NEW = "の大学受験オンライン塾｜"

HUB_ADD = [  # (slug, data-category, 表示ラベル)
    ("juku-itsukara-daigaku", "choice", "塾・指導の選び方"),
    ("online-juku-demerit", "choice", "塾・指導の選び方"),
    ("tenjuku-timing", "choice", "塾・指導の選び方"),
    ("kyotsu-juku-hitsuyo", "kyotsu", "共通テスト"),
    ("kounin-daigaku-juken", "strategy", "受験戦略"),
    ("benkyou-shuukan", "support", "計画・復習"),
    ("fukushuu-dekinai", "support", "計画・復習"),
]

# 被リンクを足すときに、送り元を選ぶ語（題名に含む記事から選ぶ）
KW = {
    "kankandoritsu-eigo": ["関関同立", "関西", "同志社", "立命館", "関西学院", "関西大", "長文", "英語"],
    "kounin-daigaku-juken": ["不登校", "通信制", "高卒", "浪人", "独学", "定時制"],
    "juku-itsukara-daigaku": ["いつから", "塾選び", "塾の選び", "塾は必要", "高1", "高2", "塾"],
    "chihou-kokkouritsu-border": ["地方国公立", "国公立", "ボーダー", "共通テスト"],
    "chugaku-koritsu-ikkan": ["中高一貫", "適性検査", "中学受験"],
    "igakubu-mensetsu": ["医学部", "面接"],
    "juku-nantonaku": ["転塾", "辞め", "やめ", "塾選び", "塾"],
    "keio-keizai-a": ["慶應経済", "慶應", "早慶"],
    "keio-law": ["慶應法", "慶應", "早慶"],
    "keio-sho-a": ["慶應商", "慶應", "早慶"],
    "kyotsu-juku-hitsuyo": ["塾は必要", "独学", "共通テスト"],
    "sogogata-jisseki-nai": ["総合型", "推薦", "活動実績", "志望理由"],
}
GENERIC = {"対策", "英語", "数学", "国語", "社会", "進め方", "方法", "黒田塾", "塾", "勉強", "大学", "受験", "大学受験"}

ONLINE_DEMERIT_RELATED = [
    ("juku-sagashikata", "塾・指導の選び方"),
    ("tenjuku-timing", "塾選び"),
    ("juku-itsukara-daigaku", "塾選び"),
    ("online-tutoring-fees", "料金"),
]

R31_START = "<!-- r31:related-guides:start -->"
R31_END = "<!-- r31:related-guides:end -->"


def bump(raw: str) -> str:
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                 f'<meta content="{TODAY}" name="last-modified"/>', raw)
    raw = re.sub(r'"dateModified":\s*"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{TODAY}"', raw)
    raw = re.sub(r'(更新日：\s*)<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JA}</time>', raw)
    return raw


def page(rel: str) -> Path:
    return PUBLIC / rel / "index.html"


def title_of(raw: str) -> str:
    m = re.search(r"<title>(.*?)</title>", raw, re.S)
    return html.unescape(m.group(1)).strip() if m else ""


def desc_of(raw: str) -> str:
    m = re.search(r'<meta content="([^"]*)" name="description"', raw) or re.search(
        r'<meta name="description" content="([^"]*)"', raw)
    return m.group(1) if m else ""


class W:
    """書き込みをまとめる（--check では書かない）。"""

    def __init__(self, check: bool):
        self.check = check
        self.changed: dict[Path, str] = {}

    def read(self, p: Path) -> str:
        return self.changed.get(p) or p.read_text(encoding="utf-8")

    def put(self, p: Path, new: str, why: str) -> None:
        if new != self.read(p):
            self.changed[p] = new
            print(f"  {why}: {p.relative_to(ROOT)}")


# 0. 名前の印と中身がずれた資産 -----------------------------------------------
ASSET_SWAP = {  # 中身が同じで、名前の印が中身と一致するファイルへ参照を移す（immutable で配信される）
    "/assets/r17-components-7643958526ba.js": "/assets/r17-components-57293ff87914.js",
    "/assets/shindan-diagnosis-r32-1117687acf29.js": "/assets/shindan-diagnosis-r32-2a53c17bd5f7.js",
}


def fix_assets(w: W) -> None:
    for old, new in ASSET_SWAP.items():
        a, b = PUBLIC / old.lstrip("/"), PUBLIC / new.lstrip("/")
        if not (a.exists() and b.exists() and a.read_bytes() == b.read_bytes()):
            continue
        for f in sorted(PUBLIC.rglob("*.html")):
            raw = w.read(f)
            if old in raw:
                w.put(f, raw.replace(old, new), "資産の参照先")


# 1. 理科 ---------------------------------------------------------------
def fix_rika(w: W) -> None:
    for f in sorted(PUBLIC.rglob("index.html")):
        if "/vtuber/" in str(f):
            continue
        raw = w.read(f)
        new = rika_text(raw)
        if new != raw:
            w.put(f, bump(new), "理科の範囲")
    # 本文を生成し直すと古い表記が戻らないよう、生成元も直す
    for rel in ["tools/ledger_r46_pages_b.py", "tools/ledger_r46_pages_c.py", "tools/r80_pages.py"]:
        f = ROOT / rel
        raw = w.read(f)
        new = rika_text(raw)
        if new != raw:
            w.put(f, new, "理科の範囲（生成元）")
    f = ROOT / "build.py"
    raw = w.read(f)
    kiso = "大学受験の基礎科目（物理基礎・化学基礎・生物基礎・地学基礎）まで"
    new = raw.replace(
        '"英語・数学・国語・社会・小論文・面接を担当します。理科は中学受験・高校受験・"\n'
        '                "共通テストレベルまでで、大学二次試験レベルの理科（物理・化学・生物・地学）は"',
        '"英語・数学・国語・社会・小論文・面接を担当します。理科は中学受験・高校受験と、"\n'
        f'                "{kiso}で、物理・化学・生物・地学と大学二次試験レベルの理科は"',
    ).replace(
        '"数学（算数）・国語・社会・小論文・面接で、理科は中学受験・高校受験・"\n'
        '        "共通テストレベルまで対応します。受講形式はオンライン個別指導のみで、"',
        '"数学（算数）・国語・社会・小論文・面接で、理科は中学受験・高校受験と、"\n'
        f'        "{kiso}対応します。受講形式はオンライン個別指導のみで、"',
    )
    w.put(f, new, "理科の範囲（build.py の llms.txt・facts）")


# 2. 題名 ---------------------------------------------------------------
def replace_title(raw: str, old: str, new: str) -> str:
    out = raw.replace(f"<title>{html.escape(old, quote=False)}</title>", f"<title>{new}</title>")
    out = out.replace(f"<title>{old}</title>", f"<title>{new}</title>")
    for q in (old, html.escape(old)):
        out = out.replace(f'content="{q}"', f'content="{new}"')
        out = out.replace(f'"name":"{q}"', f'"name":"{new}"').replace(f'"name": "{q}"', f'"name": "{new}"')
        out = out.replace(f'"headline":"{q}"', f'"headline":"{new}"').replace(f'"headline": "{q}"', f'"headline": "{new}"')
    return out


def fix_titles(w: W) -> None:
    for rel, new_t in RETITLE.items():
        f = page(rel)
        raw = w.read(f)
        old = title_of(raw)
        if old != new_t:
            w.put(f, bump(replace_title(raw, old, new_t)), "題名")
    # 都道府県
    data = ROOT / "tools" / "prefecture_data_r24.py"
    draw = w.read(data)
    for slug, d in PD.PREFECTURES.items():
        old = d["title"]
        if PREF_OLD not in old:
            continue
        new_t = old.replace(PREF_OLD, PREF_NEW)
        draw = draw.replace(f'"title": "{old}"', f'"title": "{new_t}"')
        f = page(f"specialty/{slug}")
        if not f.exists():
            continue
        raw = w.read(f)
        cur = title_of(raw)
        if cur == old:
            w.put(f, bump(replace_title(raw, old, new_t)), "都道府県の題名")
    w.put(data, draw, "都道府県の題名（生成元）")


# 4. 学習ガイド一覧 -------------------------------------------------------
def fix_hub(w: W) -> None:
    f = page("study-guides")
    raw = w.read(f)
    # 4a. @graph 内の古い ItemList（data-r31 の新しい一覧と重複）を外す
    m = re.search(r'(<script type="application/ld\+json">)(\{"@context".*?)(</script>)', raw, re.S)
    if m:
        d = json.loads(m.group(2))
        g = d.get("@graph", [])
        keep = [n for n in g if n.get("@type") != "ItemList"]
        for n in keep:  # 一覧の本体は data-r31 の ItemList（#guides）を指す
            if n.get("@type") == "CollectionPage" and n.get("mainEntity", {}).get("@id", "").endswith("#resources"):
                n["mainEntity"] = {"@id": "https://kurodaschool.jp/study-guides/#guides"}
                d["@graph"] = keep
        if len(keep) != len(g) or d.get("@graph") is keep:
            d["@graph"] = keep
            new_ld = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
            raw = raw[:m.start(2)] + new_ld + raw[m.end(2):]
    # 4b. 一覧カードに未掲載の記事を足す
    cards = list(re.finditer(r'<article class="r17-guide-card".*?</article>', raw, re.S))
    if cards:
        add = []
        for slug, cat, label in HUB_ADD:
            href = f'href="/study-guides/{slug}/"'
            if href in raw:
                continue
            g = page(f"study-guides/{slug}").read_text(encoding="utf-8")
            add.append(
                f'<article class="r17-guide-card" data-r17-card data-category="{cat}">'
                f'<span class="r17-category">{label}</span><h3><a {href}>'
                f'{html.escape(title_of(g), quote=False)}</a></h3><p>{desc_of(g)}</p></article>')
        if add:
            end = cards[-1].end()
            raw = raw[:end] + "".join(add) + raw[end:]
    w.put(f, bump(raw), "学習ガイド一覧")


# 5. 被リンク --------------------------------------------------------------
def inbound() -> tuple[Counter, Counter, dict]:
    pages = [p for p in A.load() if not p.noindex]
    inb, inm = Counter(), Counter()
    for p in pages:
        for h in {h if h.endswith("/") else h + "/" for h, _ in A.A_RE.findall(p.html) if h.startswith("/")}:
            if h != p.url:
                inb[h] += 1
        for h, _ in A.A_RE.findall(p.main):
            h2 = h if h.endswith("/") else h + "/"
            if h2 != p.url:
                inm[h2] += 1
    return inb, inm, {p.url: p for p in pages}


def add_related_li(raw: str, href: str, label: str) -> str | None:
    if R31_START not in raw or f'href="{href}"' in raw:
        return None
    head, _, rest = raw.partition(R31_START)
    block, _, tail = rest.partition(R31_END)
    if block.count("<li>") >= 6 or "</ul>" not in block:
        return None
    li = f'<li><a href="{href}">{html.escape(label, quote=False)}</a></li>\n'
    block = block.replace("</ul>", li + "</ul>", 1)
    return head + R31_START + block + R31_END + tail


def fix_links(w: W) -> None:
    inb, inm, by = inbound()
    guides = sorted(u for u in by if u.startswith("/study-guides/") and u != "/study-guides/")
    targets = [u for u in guides if inb[u] < 5]
    used: set[str] = set()
    for t in targets:
        slug = t.strip("/").split("/")[-1]
        tp = page(f"study-guides/{slug}")
        label = title_of(w.read(tp)).split("｜")[0]
        head = label
        kws = KW.get(slug) or [k for k in re.split(r"[のと・、？?。は（）()｜]", head) if len(k) >= 2 and k not in GENERIC]
        need = 5 - inb[t] + (1 if inm[t] < 2 else 0)
        cands = []
        for u in guides:
            if u == t or u in used:
                continue
            ttl = by[u].title
            hits = sum(1 for k in kws if k in ttl)
            if hits:
                cands.append((-hits, kws.index(next(k for k in kws if k in ttl)), u))
        for _, _, u in sorted(cands):
            if need <= 0:
                break
            f = page(u.strip("/"))
            new = add_related_li(w.read(f), t, label)
            if new:
                w.put(f, bump(new), f"被リンク→{t}")
                used.add(u)
                need -= 1
    # /referral/・/naming/（ガイド以外）は本文から案内する
    notes = [
        ("pricing", "/referral/",
         '<p class="d114-note">ご家族やお知り合いに黒田塾をご紹介いただいた場合の御礼（単発添削かスポット相談）は、'
         '<a href="/referral/">紹介プログラム</a>にまとめています。</p>'),
        ("faq", "/referral/",
         '<p class="d114-note">ご紹介の流れと御礼の内容は、<a href="/referral/">紹介プログラム</a>をご覧ください。</p>'),
        ("faq", "/naming/",
         '<p class="d114-note">「黒田塾」という同名・類似名の塾や法人との違いは、'
         '<a href="/naming/">黒田塾の同名・類似名との違い</a>で説明しています。</p>'),
    ]
    for rel, href, para in notes:
        f = page(rel)
        raw = w.read(f)
        main = A.main_of(raw)
        if f'href="{href}"' in main:
            continue
        anchor = "<!-- r27:cro-mid:start -->" if "<!-- r27:cro-mid:start -->" in main else "</main>"
        i = raw.find(anchor)
        if i > 0:
            w.put(f, bump(raw[:i] + para + "\n" + raw[i:]), f"本文から{href}へ")


# 6. online-juku-demerit -------------------------------------------------
def fix_online_demerit(w: W) -> None:
    f = page("study-guides/online-juku-demerit")
    raw = w.read(f)
    if R31_START not in raw:
        lis = ""
        for slug, theme in ONLINE_DEMERIT_RELATED:
            g = page(f"study-guides/{slug}").read_text(encoding="utf-8")
            lis += (f'<li><a href="/study-guides/{slug}/">{html.escape(title_of(g).split("｜")[0], quote=False)}</a>'
                    f'<span class="r31-theme">（{theme}）</span></li>\n')
        block = (f"{R31_START}\n"
                 '<section class="r31-related" id="related-guides" aria-labelledby="related-guides-title">\n'
                 '<h2 id="related-guides-title">あわせて読みたい学習ガイド</h2>\n'
                 "<p>この記事と近いテーマの記事です。読み終えたら、次に必要な1本だけ選んでください。</p>\n"
                 f'<ul class="r31-related-list">\n{lis}</ul>\n</section>\n{R31_END}\n')
        m = re.search(r'<section[^>]*id="faq"[^>]*>.*?</section>', raw, re.S)
        if m:
            raw = raw[:m.end()] + block + raw[m.end():]
        if "r31-related" in raw and "related-guides-r31.css" not in raw:
            ref = page("study-guides/todai-english-review").read_text(encoding="utf-8")
            css = re.search(r'<link[^>]*r31[^>]*\.css[^>]*>', ref)
            if css and css.group(0) not in raw:
                raw = raw.replace("</head>", css.group(0) + "</head>", 1)
    raw = CRO.apply_page(f, raw, "/study-guides/online-juku-demerit/")
    # LINEの文面に、来たページの目印を付ける（r101 と同じ規則）
    import r101_line_markers as LM
    from urllib.parse import quote, unquote
    mk = quote("［サイト:/study-guides/online-juku-demerit/］", safe="/")
    raw = LM.LINK.sub(lambda m: m.group(0) if not LM.needs(unquote(m.group(2)))
                      else m.group(1) + m.group(2) + mk, raw)
    w.put(f, bump(raw), "関連記事・LINE相談カード・追従バー")


# 7. FAQ の表示 -----------------------------------------------------------
def fix_faq(w: W) -> None:
    for slug in ["juku-yametai", "kakomon-start-timing"]:
        f = page(f"study-guides/{slug}")
        raw = w.read(f)
        sec = re.search(r'(<section[^>]*id="faq"[^>]*>)(.*?)(</section>)', raw, re.S)
        if not sec:
            continue
        shown = set(html.unescape(x) for x in re.findall(r"<h3[^>]*>(.*?)</h3>", sec.group(2)))
        qa = []
        for x in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', raw, re.S):
            d = json.loads(x)
            for n in d.get("@graph") or [d]:
                if n.get("@type") == "FAQPage":
                    qa = [(q["name"], q["acceptedAnswer"]["text"]) for q in n["mainEntity"]]
        add = "".join(f"<h3>{html.escape(q, quote=False)}</h3><p>{html.escape(a, quote=False)}</p>"
                      for q, a in qa if q not in shown)
        if add:
            raw = raw[:sec.end(2)] + add + raw[sec.end(2):]
            w.put(f, bump(raw), "FAQを画面にも表示")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    w = W(a.check)
    for step in (fix_assets, fix_rika, fix_titles, fix_hub, fix_online_demerit, fix_faq):
        step(w)
        if not a.check:
            for p, s in w.changed.items():
                p.write_text(s, encoding="utf-8")
            w.changed.clear()
    if not a.check:
        fix_links(w)  # 書き込み後の状態から数える
        for p, s in w.changed.items():
            p.write_text(s, encoding="utf-8")
    print(f"d114 fix: {'未適用 ' + str(len(w.changed)) + '件' if a.check else '完了'}")
    return 1 if a.check and w.changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
