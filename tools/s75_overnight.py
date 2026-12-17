#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第75弾（2026-12-16）: 夜通しのSEO・AIO強化（10施策以上・冪等）。

    python3 tools/s75_overnight.py           # 適用
    python3 tools/s75_overnight.py --check   # 書かずに未適用だけ確認（未適用があれば exit 1）

施策（このスクリプトが扱う範囲）:
 1. 題名の表示幅 ≤66 への是正（deep #121 の18件）
 2. H1 と題名の主題語の一致（deep #123 の19件）
 3. 主要6ページに「検索意図への直答」節（塾 オンライン／大学受験 塾／東大 塾／
    MARCH 塾／不登校 塾／社会人 英語 学び直し）
 4. 中学受験・大学受験・高校受験の各クラスタ47ページから主戦場への文脈リンク
 5. 47都道府県ページの独自節（設置区分別の大学数・志望校別の確認項目・黒田式メソッド）
 6. /terms/ 用語集ハブのクラスタ分け（72語を9クラスタに整理）
 7. /study-guides/ の12本に「先に結論」ブロック（数値つき直答）
 8. 主要ページのLINE相談CTAのマイクロコピーを検索意図別に
 9. 配信重量（deep #104/#105/#106/#110）: インラインCSS/JSの外部化・r21 lite・画像srcset
10. /contact/ に HowTo、/pricing/ に Course（受講形態3種）の構造化データ

build.py（facts_qa の増強）と tools/guides_itemlist_r31.py（ItemListの軽量化）は
別途このスクリプトから呼ぶ。第74弾の上に積む。公開はしない（ローカルのみ）。
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
ASSETS = PUBLIC / "assets"
SITE = "https://kurodaschool.jp"
TODAY = "2026-12-16"

sys.path.insert(0, str(ROOT / "tools"))
import d114_fix as D  # noqa: E402

D.TODAY = TODAY
D.TODAY_JA = "2026年12月16日"


def page(rel: str) -> Path:
    if rel == "index":
        return PUBLIC / "index.html"
    return PUBLIC / rel / "index.html"


class W(D.W):
    """d114 の W に、まとめて書き出す flush を足したもの。"""

    def flush(self) -> None:
        for p, s in list(self.changed.items()):
            p.write_text(s, encoding="utf-8")
        self.changed.clear()


def write_if_changed(w: "D.W", p: Path, new: str, why: str, bump: bool = True) -> None:
    raw = w.read(p)
    if new != raw:
        w.put(p, D.bump(new) if bump else new, why)


# --------------------------------------------------------------------------- #
# 1-2. 題名の表示幅と H1 の主題語（deep #121 / #123）
# --------------------------------------------------------------------------- #
RETITLE = {
    "study-guides/kyotsu-mark-sheet": "共通テストのマークミスを防ぐ｜塗り方と確認の手順｜黒田塾",
    "study-guides/sokei-exam-guide": "早慶受験対策の全体像｜早稲田と慶應の入試方式の違い｜黒田塾",
    "study-guides/chihou-kokuritsu-exam-guide": "地方国立大学の受験対策｜配点から逆算する学習設計｜黒田塾",
    "materials/roadmap": "無料教材ロードマップ｜584件を何からどの順で使うか｜黒田塾",
    "study-guides/nagoya-border": "名古屋大学の共通テストボーダーは何割か｜学部別の得点率｜黒田塾",
    "study-guides/kyotsu-taicho-furyo": "共通テスト直前に体調を崩したら｜追試験と当日の判断｜黒田塾",
    "study-guides/hokudai-border": "北海道大学の共通テストボーダーは何割か｜区分別の得点率｜黒田塾",
    "study-guides/tohoku-border": "東北大学の共通テストボーダーは何割か｜学部別の得点率｜黒田塾",
    "study-guides/todai-border": "東京大学の共通テストボーダーは何割か｜科類別の得点率｜黒田塾",
    "study-guides/kyushu-border": "九州大学の共通テストボーダーは何割か｜学部別の得点率｜黒田塾",
    "study-guides/kyotsu-chokuzen-kyozai": "共通テスト直前に参考書を買わない理由｜手持ち教材の回し方｜黒田塾",
    "study-guides/kyodai-border": "京都大学の共通テストボーダーは何割か｜学部別の得点率｜黒田塾",
    "study-guides/koubo-suisen-taisaku": "公募推薦の対策ガイド｜出願から面接・小論文までの順番｜黒田塾",
    "study-guides/handai-border": "大阪大学の共通テストボーダーは何割か｜学部別の得点率｜黒田塾",
    "study-guides/juku-toriaezu": "とりあえず塾｜何から決めるかと逆転合格の実績｜黒田塾",
    "hattatsu": "発達障害の学習支援なら黒田塾｜東大卒塾長のオンライン個別指導",
    "study-guides/kankandoritsu-exam-guide": "関関同立の受験対策｜4大学の入試方式と学習計画の立て方｜黒田塾",
    "data": "公開データ｜大学別数学の出題データベース｜黒田塾",
}

# H1 は「題名の主題語（3文字n-gram）を含む」ように直す（意味は変えない）
H1_FIX = [
    ("area", "対応エリアは全国47都道府県。教室はなく、どこからでも同じ指導を。",
     "大学受験のオンライン塾、黒田塾の対応エリアは全国47都道府県。教室はなく、どこからでも同じ指導を。"),
    ("chugaku-juken/sho4", "小4の1年は、点数より「型」を作る年にする",
     "小4からの中学受験。最初の1年は、点数より「型」を作る年にする"),
    ("hoshu", "学校の授業の補習：オンライン個別指導",
     "学校の授業の補習に。補習塾としてのオンライン個別指導"),
    ("math-support", "解説は分かる。でも、自分では方針が出ない。",
     "数学に強い黒田塾。解説は分かるのに、自分では方針が出ない人のための数学指導"),
    ("school/kansai-eigo", "関西大学の英語は、90分200点と外部試験利用の使い分けから決める",
     "関大英語の対策。関西大学の英語は、90分200点と外部試験利用の使い分けから決める"),
    ("school/kwansei-gakuin-eigo", "関西学院大学の英語は、200〜300点の傾斜配点から組み立てる",
     "関学英語の対策。関西学院大学の英語は、200〜300点の傾斜配点から組み立てる"),
    ("specialty/eigo", "英語専門対策。土台・長文・英作文を分けて、失点を止める。",
     "英語に強い黒田塾の英語専門対策。土台・長文・英作文を分けて、失点を止める。"),
    ("specialty", "大学受験の専門対策。志望校ごとに、出題傾向から逆算する。",
     "東大・早慶・MARCHに強い黒田塾の専門対策。志望校ごとに、出題傾向から逆算する。"),
    ("specialty/kokugo", "国語専門対策。感覚ではなく、手順で読み、手順で書く。",
     "国語に強い黒田塾の国語専門対策。感覚ではなく、手順で読み、手順で書く。"),
    ("specialty/kyodai-juku", "京大塾。前期日程の配点と記述答案の添削で選ぶ。",
     "京都大学に強い塾、京大塾。前期日程の配点と記述答案の添削で選ぶ。"),
    ("specialty/shakai", "社会専門対策。流れで理解し、用語を点に変える。",
     "社会に強い黒田塾の社会専門対策。流れで理解し、用語を点に変える。"),
    # 第80弾（2026-12-17）: 第79弾の勝負ページ組み直しでH1が新しい文面になったため、
    # 期待値を現行正本（オンライン塾で早慶を目指す…）に合わせた。
    ("specialty/sokei-juku", "早慶対策のオンライン塾。学部と方式ごとに、頼む範囲を決める。",
     "オンライン塾で早慶を目指す。学部ごとの配点から、頼む範囲を1つに絞る。"),
    ("specialty/sophia", "上智専門対策。英語と学部独自問題を、方式選択から設計する。",
     "上智大学に強い塾の上智専門対策。英語と学部独自問題を、方式選択から設計する。"),
    ("specialty/sugaku", "数学専門対策。計算・方針・答案を分けて、自力で解ける形へ。",
     "文系数学に強い黒田塾の数学専門対策。計算・方針・答案を分けて、自力で解ける形へ。"),
    ("specialty/takuro", "宅浪の大学受験。予備校なしの一年を、崩れない仕組みにする。",
     "宅浪に強い黒田塾。予備校なしの一年を、崩れない仕組みにする。"),
    ("specialty/tenjuku", "転塾専門対策。合わない理由を分け、移行を失敗させない。",
     "転塾に強い黒田塾。合わない理由を分け、移行を失敗させない。"),
    ("study-guides/choosing-a-juku", "塾の選び方",
     "塾の選び方。塾の種類を比較して、自分に合う形を決める"),
    ("specialty/todai-kokugo",
     "東大文系の国語専門対策。現代文の記述の型と古文・漢文の土台を分け、根拠を示して書く力を仕上げる。",
     "東大国語に強い黒田塾。東大文系の国語専門対策として、現代文の記述の型と古文・漢文の土台を分け、根拠を示して書く力を仕上げる。"),
    # 第80弾: 同じく第79弾のH1に合わせる（見出しの語「オンライン塾で東大」を巻き戻さない）。
    ("todai-juku", "東大対策のオンライン塾。東大卒の代表が、答案と学習計画を直接見る。",
     "オンライン塾で東大を目指す。東大卒の代表が、答案と週次計画を直接見る。"),
]


def display_width(text: str) -> int:
    return sum(2 if ord(c) > 0x2E7F else 1 for c in text)


def fix_titles(w: "D.W") -> int:
    n = 0
    for rel, new_t in RETITLE.items():
        f = page(rel)
        raw = w.read(f)
        old = D.title_of(raw)
        if old == new_t:
            continue
        assert 12 <= len(new_t) <= 40, (rel, len(new_t))
        assert display_width(new_t) <= 66, (rel, display_width(new_t))
        assert old, rel
        write_if_changed(w, f, D.replace_title(raw, old, new_t), "題名（幅66以内）")
        n += 1
    return n


def fix_h1(w: "D.W") -> int:
    """H1 は <br/> を含むことがあるので、中の文字（タグを除く）で照合する。"""
    n = 0
    for rel, old, new in H1_FIX:
        f = page(rel)
        raw = w.read(f)
        m = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
        assert m, rel
        text = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
        if text == new:
            continue
        assert text == old, (rel, text[:40])
        new_raw = raw[: m.start()] + f"<h1>{new}</h1>" + raw[m.end():]
        write_if_changed(w, f, new_raw, "H1（題名の主題語）")
        n += 1
    return n


def check_titles_h1() -> list[str]:
    bad = []
    for rel, new_t in RETITLE.items():
        raw = page(rel).read_text(encoding="utf-8")
        if D.title_of(raw) != new_t:
            bad.append(f"{rel}: 題名が未適用")
        if display_width(new_t) > 66:
            bad.append(f"{rel}: 題名幅 {display_width(new_t)}")
    for rel, _old, new in H1_FIX:
        raw = page(rel).read_text(encoding="utf-8")
        m = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
        text = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else ""
        if text != new:
            bad.append(f"{rel}: H1が未適用")
    return bad


# --------------------------------------------------------------------------- #
# 9. 配信重量（deep #104 / #105 / #106 / #110）
# --------------------------------------------------------------------------- #
def _asset_name(stem: str, content: bytes, suffix: str) -> str:
    digest = hashlib.sha256(content).hexdigest()[:12]
    return f"/assets/{stem}-{digest}{suffix}"


def _write_asset(w: "D.W", name: str, content: bytes) -> None:
    if getattr(w, "check", False):
        return
    p = PUBLIC / name.lstrip("/")
    p.parent.mkdir(parents=True, exist_ok=True)
    if not p.exists() or p.read_bytes() != content:
        p.write_bytes(content)


def move_inline_styles(w: "D.W") -> int:
    """トップのインラインCSS（3ブロック・計6.4KB）を1つの外部CSSにする（#105）。"""
    f = page("index")
    raw = w.read(f)
    if re.search(r'href="/assets/top-r75-[0-9a-f]{12}\.css"', raw):
        return 0
    blocks = list(re.finditer(r'<style[^>]*>(.*?)</style>', raw, re.S))
    assert blocks, "top: no inline style"
    css = "\n".join(m.group(1).strip() for m in blocks)
    data = (css + "\n").encode("utf-8")
    name = _asset_name("top-r75", data, ".css")
    _write_asset(w, name, data)
    link = f'<link href="{name}" rel="stylesheet"/>'
    new = raw[: blocks[0].start()] + link
    cursor = blocks[0].end()
    for m in blocks[1:]:
        new += raw[cursor: m.start()]
        cursor = m.end()
    new += raw[cursor:]
    write_if_changed(w, f, new, "トップのインラインCSSを外部化（#105）")
    return 1


def move_inline_js(w: "D.W") -> int:
    """ /eitango/ のインラインJS（20KB）を外部JSにする（#106）。"""
    f = page("eitango")
    raw = w.read(f)
    if re.search(r'src="/assets/eitango-app-r75-[0-9a-f]{12}\.js"', raw):
        return 0
    blocks = [m for m in re.finditer(r"<script(?![^>]*\bsrc=)([^>]*)>(.*?)</script>", raw, re.S)
              if m.group(2).strip() and "ld+json" not in m.group(1)]
    assert blocks, "eitango: no inline script"
    body = max(blocks, key=lambda m: len(m.group(2)))
    assert len(body.group(2).encode()) > 10_000, len(body.group(2))
    code = body.group(2).strip() + "\n"
    data = code.encode("utf-8")
    name = _asset_name("eitango-app-r75", data, ".js")
    _write_asset(w, name, data)
    tag = f'<script defer src="{name}"></script>'
    new = raw[: body.start()] + tag + raw[body.end():]
    write_if_changed(w, f, new, "/eitango/ のインラインJSを外部化（#106）")
    return 1


def _rules(css: str) -> list[str]:
    """トップレベルの規則（@media は丸ごと）を取り出す。"""
    out, depth, buf = [], 0, ""
    for ch in css:
        buf += ch
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                out.append(buf.strip())
                buf = ""
    if buf.strip():
        out.append(buf.strip())
    return out


def r21_lite(w: "D.W") -> int:
    """growth-r21（5.4KB）のうち、2ページで実際に使う規則だけの小さいCSS（#104）。"""
    src = ASSETS / "growth-r21-360509ff81fc.css"
    if not src.is_file():
        return 0
    keep = (".r21-section", ".r21-inline-links")
    css = src.read_text(encoding="utf-8")

    def wanted(rule: str) -> bool:
        sel = rule.split("{", 1)[0].strip()
        if sel.startswith("@media"):
            return False
        if sel.startswith("@") or ":root" in sel:
            return True
        parts = [p.strip() for p in sel.split(",")]
        return all(any(k in p for k in keep) for p in parts)

    kept: list[str] = []
    for rule in _rules(css):
        head = rule.split("{", 1)[0].strip()
        if head.startswith("@media"):
            inner = rule[rule.find("{") + 1: rule.rfind("}")]
            sub = [r for r in _rules(inner) if wanted(r)]
            if sub:
                kept.append(rule[: rule.find("{") + 1] + "".join(sub) + "}")
        elif wanted(rule):
            kept.append(rule)
    data = ("".join(kept) + "\n").encode("utf-8")
    name = _asset_name("r21-lite-r75", data, ".css")
    _write_asset(w, name, data)
    n = 0
    for rel in ("contact", "todai-juku"):
        f = page(rel)
        raw = w.read(f)
        if name in raw:
            continue
        old = '<link rel="stylesheet" href="/assets/growth-r21-360509ff81fc.css"/>'
        assert old in raw, rel
        write_if_changed(w, f, raw.replace(old, f'<link rel="stylesheet" href="{name}"/>'),
                         "r21 の軽量CSSへ差し替え（#104）")
        n += 1
    return n


IMAGE_DERIVED = [  # (元画像, 生成する幅, 出力名)
    ("profile-600.webp", 300, "profile-300.webp"),
    ("images/kuroda-hero.webp", 320, "images/kuroda-hero-320w.webp"),
]


# --------------------------------------------------------------------------- #
# 9b. /study-guides/ のCSSを、そのページで使う規則だけに絞る（deep #110）
# --------------------------------------------------------------------------- #
STATE_HINTS = ("[hidden]", ".is-", ".has-", ".js-", "sr-only", "skip-link", "print")


def _keep_selector(sel: str, classes: set[str], tags: set[str], script_classes: set[str]) -> bool:
    sel = sel.strip()
    if not sel:
        return False
    if any(h in sel for h in STATE_HINTS):
        return True
    tokens = set(re.findall(r"\.([A-Za-z][\w-]+)", sel))
    if tokens:
        return bool(tokens & (classes | script_classes))
    m = re.match(r"^([a-zA-Z][\w-]*)", sel)
    if m:
        tag = m.group(1).lower()
        return tag in tags
    return True  # 属性・:root・* など


def _filter_css(css: str, classes: set[str], tags: set[str], script_classes: set[str]) -> str:
    out: list[str] = []
    for rule in _rules(css):
        head = rule.split("{", 1)[0].strip()
        if head.startswith(("@font-face", "@keyframes", "@supports", "@charset")):
            out.append(rule)
            continue
        if head.startswith("@media"):
            inner = rule[rule.find("{") + 1: rule.rfind("}")]
            sub = _filter_css(inner, classes, tags, script_classes)
            if sub.strip():
                out.append(rule[: rule.find("{") + 1] + sub + "}")
            continue
        if ":root" in head or "html" == head or "body" == head:
            out.append(rule)
            continue
        sels = [s for s in head.split(",")]
        if any(_keep_selector(s, classes, tags, script_classes) for s in sels):
            out.append(rule)
    return "".join(out)


CATEGORY_LABELS = {
    "english": "英語",
    "math": "数学",
    "planning": "計画・復習",
    "choice": "塾・指導の選び方",
    "support": "保護者・学習支援",
    "kyotsu": "共通テスト",
    "strategy": "受験戦略",
}

CARD_CSS = (
    ".r17-guide-card::before{display:inline-block;color:#31566a;font-size:.8rem;"
    "font-weight:700;background:#edf3f5;border-radius:4px;padding:.1rem .5rem}"
    + "".join(
        f'.r17-guide-card[data-category="{k}"]::before{{content:"{v}"}}'
        for k, v in CATEGORY_LABELS.items()
    )
)


def _compact_cards(raw: str) -> str:
    """一覧カードの分類ラベルをCSSの ::before に移し、題名のブランド反復を落とす（#110）。

    見た目は同じ（分類チップはCSSで描く）。1ページに151枚並ぶため、実測で約8KB減る。
    """
    raw = re.sub(r'<span class="r17-category">[^<]*</span>', "", raw)

    def strip_brand(m: re.Match) -> str:
        return m.group(0).replace("｜黒田塾", "")

    return re.sub(
        r'<article class="r17-guide-card".*?</article>', strip_brand, raw, flags=re.S
    )


STUDY_GUIDE_SHEETS = [
    "/assets/site-r13-94a529657bd3.css",
    "/assets/conversion-r14-8afd3127941f.css",
    "/assets/search-guide-r15-07e09aa80f72.css",
    "/assets/r17-components-3ce7c136239f.css",
    "/assets/line-cro-r27.css",
    "/assets/r28-ux-ca19fc05964c.css",
    "/assets/line-cta-s48-0def98406d83.css",
    "/assets/ed-pol-s61-4c2592dbc517.css",
]


def critical_css(w: "D.W") -> int:
    f = page("study-guides")
    raw = w.read(f)
    src = _compact_cards(raw)
    # 生成物を入力にしない（何度実行しても同じ結果にする）
    hrefs = STUDY_GUIDE_SHEETS
    raw_links = re.findall(r'<link[^>]*?href="([^"]+\.css[^"]*)"[^>]*?rel="stylesheet"', raw)
    raw_links += re.findall(r'<link[^>]*?rel="stylesheet"[^>]*?href="([^"]+\.css[^"]*)"', raw)
    kept = [h for h in dict.fromkeys(raw_links) if not h.startswith("/assets/study-guides-r75-")]
    existing = re.search(r'href="(/assets/study-guides-r75-[0-9a-f]{12}\.css)"', raw)
    assert kept or existing, "study-guides: no stylesheet"
    classes = {c for cl in re.findall(r'class="([^"]*)"', src) for c in cl.split()}
    tags = {t.lower() for t in re.findall(r"<([a-zA-Z][\w-]*)", src)}
    scripts = "\n".join(m.group(0) for m in re.finditer(r"<script.*?</script>", src, re.S))
    script_classes = set(re.findall(r"['\"]([a-z][\w-]{2,})['\"]", scripts))
    parts: list[str] = []
    for href in hrefs:
        p = PUBLIC / href.split("?")[0].lstrip("/")
        if not p.is_file():
            continue
        css = re.sub(r"/\*.*?\*/", "", p.read_text(encoding="utf-8"), flags=re.S)
        parts.append(_filter_css(css, classes, tags, script_classes))
    body = "".join(parts) + CARD_CSS
    data = body.encode("utf-8")
    name = _asset_name("study-guides-r75", data, ".css")
    _write_asset(w, name, data)
    defined = set(re.findall(r"\.([A-Za-z][\w-]+)", body))
    missing = sorted(c for c in classes if c not in defined and c not in script_classes)
    if len(missing) > 6:
        raise AssertionError(f"study-guides: {len(missing)} classes without rules: {missing[:8]}")
    new = src
    if kept:
        for i, href in enumerate(kept):
            link = f'<link href="{name}" rel="stylesheet"/>' if i == 0 else ""
            new = new.replace(f'<link href="{href}" rel="stylesheet"/>', link, 1)
            new = new.replace(f'<link rel="stylesheet" href="{href}"/>', link, 1)
    elif existing and existing.group(1) != name:
        new = new.replace(existing.group(1), name)
    write_if_changed(w, f, new, "/study-guides/ のCSSを実使用分に絞る（#110）")
    print(f"  study-guides css: {len(data)} bytes, 未定義クラス {missing}")
    return 1


def shrink_images(w: "D.W") -> int:
    """モバイルが先に読む小さい画像を作り、srcsetに加える（#110）。"""
    from PIL import Image

    for src_rel, width, out_rel in IMAGE_DERIVED:
        src = PUBLIC / src_rel
        out = PUBLIC / out_rel
        if not getattr(w, "check", False) and not out.exists() and src.is_file():
            im = Image.open(src).convert("RGB")
            height = round(im.height * width / im.width)
            im.resize((width, height), Image.LANCZOS).save(out, "WEBP", quality=82, method=6)
    n = 0
    for rel in ("index", "about"):
        f = page(rel)
        raw = w.read(f)
        new = raw
        for old, add in [
            ('srcset="/profile-600.webp 600w, /profile-900.webp 900w"',
             'srcset="/profile-300.webp 300w, /profile-600.webp 600w, /profile-900.webp 900w"'),
            ('srcset="/images/kuroda-hero-480w.webp 480w, /images/kuroda-hero-640w.webp 640w, /images/kuroda-hero.webp 800w"',
             'srcset="/images/kuroda-hero-320w.webp 320w, /images/kuroda-hero-480w.webp 480w, /images/kuroda-hero-640w.webp 640w, /images/kuroda-hero.webp 800w"'),
        ]:
            new = new.replace(old, add)
        if new != raw:
            write_if_changed(w, f, new, "小さい画像をsrcsetに追加（#110）")
            n += 1
    return n



# --------------------------------------------------------------------------- #
# 3. 主要6ページの「検索意図への直答」節
# --------------------------------------------------------------------------- #
INTENT = {
    "online-tutoring": {
        "h2": "「塾 オンライン」で探すときの結論｜教室型と比べて変わること",
        "lead": (
            "<strong>結論：</strong>「塾 オンライン」で選ぶときの判断軸は、料金の安さではなく、"
            "①担当が固定か、②週の計画を誰が点検するか、③答案の添削が含まれるかの3点です。"
            "黒田塾はこの3点を、東京大学文科二類に入学し教育学部を2026年3月に卒業した"
            "代表・黒田清友が一人で担当します。継続受講は月額24,000円（面談のみ・税込・月4セット）"
            "からで、入塾金はありません。"
        ),
        "items": [
            "授業はオンライン個別90分。通塾の往復がないぶん、演習と添削に時間を回せます",
            "迷ったら45分の無料相談。相談だけでも受けられます（勧誘はしません）",
            "オンライン集団授業と、東京都内での対面授業・出講も応相談で切り替えられます",
        ],
        "links": (
            '<a href="/pricing/#formats">受講形態と料金（オンライン個別・集団・都内対面）</a>・'
            '<a href="/study-guides/online-tutoring-fees/">オンライン個別指導の費用の内訳</a>・'
            '<a href="/contact/?topic=online&amp;source=s75#consultation-flow" rel="nofollow">45分の無料相談</a>'
        ),
    },
    "daigaku-juken": {
        "h2": "大学受験塾を選ぶときの確認点｜黒田塾の場合",
        "lead": (
            "<strong>結論：</strong>大学受験塾は「集団・個別・映像・オンライン」で役割が違います。"
            "黒田塾はオンライン個別指導で、志望校の配点から逆算した学習計画、答案の添削、"
            "週ごとの進捗確認までを、東京大学文科二類に入学し教育学部を2026年3月に卒業した"
            "黒田清友が全回担当します。"
        ),
        "items": [
            "月額24,000円（面談のみ・税込・月4セット）から。入塾金なし、授業のみは30,000円",
            "答案は撮影して共有し、直す点を文章で残します（口頭だけで終わりません）",
            "45分の無料相談で、志望校・模試・教材を見て次の7日を決めます",
        ],
        "links": (
            '<a href="/pricing/">料金と5プラン</a>・'
            '<a href="/online-tutoring/">オンライン個別指導の内容</a>・'
            '<a href="/contact/?topic=daigaku&amp;source=s75#consultation-flow" rel="nofollow">45分の無料相談</a>'
        ),
    },
    "todai-juku": {
        "h2": "東大の塾を選ぶとき、合格者数より先に見るのは答案の戻り方",
        "island": "東大の塾は合格者数より答案が誰に返るかを確認し、東大卒の塾長が指導と添削を全回担当する形を選びます。",
        "lead": (
            "<strong>結論：</strong>東大の塾を選ぶとき、先に確かめたいのは「書いた答案が誰に返ってくるか」です。"
            "黒田塾は、東京大学文科二類に入学し教育学部を2026年3月に卒業した黒田清友が、"
            "答案の添削と週の計画を全回担当します。東大文系数学は1977〜2026年の50年分・200問の"
            "出題データを無料で公開しています。"
        ),
        "items": [
            "添削は代表が直接。講師の交代はありません",
            "東大文系数学50年分のデータ（分野・難易度の目安つき）を公開",
            "学校や大手予備校との併用を前提に、塾に頼む範囲を絞れます",
        ],
        "links": (
            '<a href="/data/todai-bunkei-math-50years/">東大文系数学50年分の出題データ</a>・'
            '<a href="/pricing/">料金と5プラン</a>・'
            '<a href="/contact/?topic=todai&amp;source=s75#consultation-flow" rel="nofollow">45分の無料相談</a>'
        ),
    },
    "specialty/march-juku": {
        "h2": "MARCH塾で頼む範囲の決め方｜5大学の配点から逆算する",
        "island": "MARCH5大学の配点と英語長文の比率から逆算し、1科目からでも必要な範囲だけを選んで対策します。",
        "lead": (
            "<strong>結論：</strong>MARCHの塾を選ぶときは、5大学・学部ごとの配点と方式の違いを先に並べ、"
            "塾に頼む範囲を1つに絞るのが近道です。黒田塾は入塾金なし・月額24,000円"
            "（面談のみ・税込・月4セット）からで、答案の添削と計画の点検を代表が全回担当します。"
        ),
        "items": [
            "英語の配点は学部で差が大きいので、学部を決めてから科目配分を決めます",
            "過去問は年度と方式（全学部統一・個別）を分けて解きます",
            "45分の無料相談で、いまの模試のどこで落としているかを確認します",
        ],
        "links": (
            '<a href="/specialty/march/">MARCHの専門対策（出題傾向）</a>・'
            '<a href="/pricing/">料金と5プラン</a>・'
            '<a href="/contact/?topic=march&amp;source=s75#consultation-flow" rel="nofollow">45分の無料相談</a>'
        ),
    },
    "futoko": {
        "h2": "不登校の塾を探す前に、確認しておく3点",
        "lead": (
            "<strong>結論：</strong>不登校の状態で塾を探すときは、勉強より先に、"
            "①卒業資格をどの経路で確保するか、②1日の勉強時間をどこまで戻すか、"
            "③通話が難しい日にどう進めるかの3点を決めます。黒田塾はオンライン1対1で、"
            "通話が難しい時期はテキストだけで進められます。"
        ),
        "items": [
            "全日制の継続・通信制への転入学・高卒認定の3経路を並べてから計画を立てます",
            "相談は通話なしでも可。文章だけで現在地を整理できます",
            "月額24,000円（面談のみ・税込・月4セット）から。入塾金なし",
        ],
        "links": (
            '<a href="/specialty/futoukou-tsushin/">不登校・通信制からの大学受験</a>・'
            '<a href="/study-guides/futoko-daigaku-juken/">不登校から大学受験する手順</a>・'
            '<a href="/contact/?topic=futoko&amp;source=s75#consultation-flow" rel="nofollow">通話なしで相談する</a>'
        ),
    },
    "study-guides/otona-eigo-manabinaoshi": {
        "h2": "社会人英語の学び直しは、入口を1つに決めると続く",
        "lead": (
            "<strong>結論：</strong>社会人の英語学び直しは、教材を増やす前に入口を1つに決めます。"
            "中学英語の文法と基本語彙の確認 → 目的（仕事・TOEIC・英検）に合わせた練習 → "
            "週の固定枠、の順です。黒田塾では45分の無料相談で現在地を確かめ、"
            "独学で進める範囲と伴走を使う範囲を分けます。"
        ),
        "items": [
            "戻る範囲は中学英語の文法と基本語彙から。ここを飛ばすと長文で止まります",
            "週に1つ、動かさない固定枠を決めます（平日夜・週末朝など）",
            "月額24,000円（面談のみ・税込・月4セット）から。入試英語と同じ担当が診ます",
        ],
        "links": (
            '<a href="/english-support/">英語の学習支援（社会人・大人）</a>・'
            '<a href="/pricing/">料金と5プラン</a>・'
            '<a href="/contact/?topic=otona&amp;source=s75#consultation-flow" rel="nofollow">45分の無料相談</a>'
        ),
    },
}


def intent_blocks(w: "D.W") -> int:
    n = 0
    for rel, d in INTENT.items():
        f = page(rel)
        raw = w.read(f)
        if 'id="s75-intent"' in raw:
            continue
        island = f'<p class="s58-island">{d["island"]}</p>' if d.get("island") else ""
        section = (
            '<section id="s75-intent"><h2>' + d["h2"] + "</h2>" + island
            + '<p>' + d["lead"] + "</p><ul>"
            + "".join(f"<li>{i}</li>" for i in d["items"])
            + "</ul><p>" + d["links"] + "</p></section>"
        )
        toc = re.search(r'<nav[^>]*aria-label="このページの目次"[^>]*>.*?</nav>', raw, re.S)
        if toc:
            pos = toc.end()
        else:
            byline = re.search(r'<p class="byline">.*?</p>', raw, re.S)
            assert byline, rel
            pos = byline.end()
        new = raw[:pos] + section + raw[pos:]
        write_if_changed(w, f, new, "検索意図への直答節")
        n += 1
    return n


# --------------------------------------------------------------------------- #
# 4. クラスタの各ページから主戦場への文脈リンク（アンカーテキストは分野別）
# --------------------------------------------------------------------------- #
CLUSTER_ANCHOR = {
    "chugaku-juken": "中学受験のオンライン個別指導（料金と進め方）",
    "daigaku-juken": "大学受験のオンライン塾（料金と指導内容）",
    "koko-juken": "高校受験のオンライン個別指導（5教科・内申）",
}
JUMP_NAV = '<nav aria-label="関連ページ" class="jump-links">'


def cluster_links(w: "D.W") -> int:
    n = 0
    for p in sorted(PUBLIC.rglob("index.html")):
        rel = str(p.parent.relative_to(PUBLIC))
        prefix = rel.split("/")[0]
        if prefix not in CLUSTER_ANCHOR or rel == prefix:
            continue
        raw = w.read(p)
        m = re.search(r"<main.*?</main>", raw, re.S)
        if not m:
            continue
        if 'href="/online-tutoring/"' in m.group(0):
            continue
        assert JUMP_NAV in raw, rel
        link = f'<a href="/online-tutoring/">{CLUSTER_ANCHOR[prefix]}</a>'
        new = raw.replace(JUMP_NAV, JUMP_NAV + link, 1)
        write_if_changed(w, p, new, "主戦場への文脈リンク")
        n += 1
    return n


# --------------------------------------------------------------------------- #
# 5. 47都道府県ページの独自節
# --------------------------------------------------------------------------- #
def _pref_section(p: dict) -> str:
    from collections import Counter

    name = p["name"]
    capital = p["capital"]
    unis = p["unis"]
    counts = Counter(u[2] for u in unis)
    kinds = [("国立", counts.get("国立", 0)), ("公立", counts.get("公立", 0)),
             ("私立", counts.get("私立", 0))]
    table = "".join(f"<tr><td>{k}</td><td>{v}校</td></tr>" for k, v in kinds if v)
    names = "・".join(u[0] for u in unis[:3])
    first = unis[0]
    second = unis[1] if len(unis) > 1 else None
    body = [
        f'<section id="s75-local"><h2>{name}の大学受験を、黒田式メソッドで組み直す</h2>',
        f'<p>{name}で志望校として名前が挙がりやすいのは{names}など{len(unis)}校です。'
        f'設置区分は国立{counts.get("国立", 0)}校・公立{counts.get("公立", 0)}校・'
        f'私立{counts.get("私立", 0)}校で、{capital}に大学が集まるため、通える範囲と'
        f'志望校の組み合わせによって必要な科目配分が変わります。</p>',
        '<div class="table-scroll"><table class="guide-table">'
        f'<caption>{name}で確認できる大学の設置区分別の数</caption>'
        '<thead><tr><th scope="col">設置区分</th><th scope="col">掲載している大学の数</th></tr></thead>'
        f'<tbody>{table}</tbody></table></div>',
        f'<p>黒田式メソッドは、基礎を確実に定着させ、模試で応用できるまで力を広げる独自メソッドです。'
        f'第一志望を{first[0]}にする場合、最初に確認するのは「{first[3]}」です。'
        + (f'{second[0]}を併願に入れるなら、「{second[3]}」も並べて確認します。' if second else '')
        + '</p>',
        f'<p>受講はオンライン個別指導が標準で、{name}のご自宅から受けられます。'
        f'オンライン集団授業と、東京都内での対面授業・出講は応相談です。'
        f'料金は地域で変わらず、月額24,000円（面談のみ・税込・月4セット）からで入塾金はありません。'
        '<a href="/pricing/#formats">受講形態の確認</a>・'
        '<a href="/online-tutoring/">オンライン個別指導の内容</a>・'
        '<a href="/study-coaching/">学習計画だけの受講</a></p></section>',
    ]
    return "".join(body)


def prefecture_sections(w: "D.W") -> int:
    sys.path.insert(0, str(ROOT / "tools"))
    from prefecture_data_r24 import PREFECTURES

    n = 0
    for slug, data in PREFECTURES.items():
        f = PUBLIC / "specialty" / slug / "index.html"
        if not f.is_file():
            continue
        raw = w.read(f)
        # 第76弾で都道府県ページの本文を組み直した（s76:pref マーカー）。以後は s76 が担当。
        if f"<!-- s76:pref:{slug} -->" in raw:
            continue
        section = _pref_section(data)
        if section in raw:
            continue
        marker = '<div class="cta-box">'
        assert marker in raw, slug
        new = raw.replace(marker, section + marker, 1)
        write_if_changed(w, f, new, "都道府県ページの独自節")
        n += 1
    return n


# --------------------------------------------------------------------------- #
# 6. 用語集: 同じ分野の用語リンク（72ページ）
# --------------------------------------------------------------------------- #
CLUSTER_LABEL = {
    "suisen": "推薦・総合型",
    "ippan": "一般選抜・出願",
    "hyotei": "評定・調査書",
    "senko": "面接・小論文などの選考",
    "futoko": "不登校・通信制・高卒認定",
    "juku": "塾・学習の進め方",
}


def term_siblings(w: "D.W") -> int:
    terms: list[dict] = []
    for f in sorted((ROOT / "tools").glob("terms_r75_data_*.json")):
        terms += json.loads(f.read_text(encoding="utf-8"))["terms"]
    by_cluster: dict[str, list[dict]] = {}
    for t in terms:
        by_cluster.setdefault(t["cluster"], []).append(t)
    n = 0
    for t in terms:
        f = PUBLIC / "terms" / t["slug"] / "index.html"
        if not f.is_file():
            continue
        raw = w.read(f)
        siblings = [x for x in by_cluster[t["cluster"]] if x["slug"] != t["slug"]][:4]
        links = "".join(
            f'<a href="/terms/{s["slug"]}/">{s["term"]}</a>' for s in siblings
        )
        if not links or links in raw:
            continue
        assert JUMP_NAV in raw, t["slug"]
        new = raw.replace(JUMP_NAV, JUMP_NAV + links, 1)
        write_if_changed(w, f, new, "同分野の用語リンク")
        n += 1
    return n


# --------------------------------------------------------------------------- #
# 8. 主要ページのLINE相談カードに「料金を先に見る」導線を足す
# --------------------------------------------------------------------------- #
PRICING_CTA = (
    '<a class="r27-alt" href="/pricing/#formats">先に料金と受講形態を見る</a>'
)
CRO_PAGES = [
    "online-tutoring", "daigaku-juken", "todai-juku", "specialty/march-juku",
    "futoko", "juku", "university-exam", "study-guides/otona-eigo-manabinaoshi",
    "specialty/futoukou-tsushin", "english-support", "specialty/kyotsu-test",
    "chugaku-juken",
]


def pricing_cta(w: "D.W") -> int:
    n = 0
    for rel in CRO_PAGES:
        f = page(rel)
        if not f.is_file():
            continue
        raw = w.read(f)
        if PRICING_CTA in raw:
            continue
        m = re.search(r'<div class="r27-actions">', raw)
        if not m:
            continue
        new = raw[: m.end()] + PRICING_CTA + raw[m.end():]
        write_if_changed(w, f, new, "相談カードに料金への導線")
        n += 1
    return n



# --------------------------------------------------------------------------- #
# 10. 構造化データ: /contact/ に HowTo、/pricing/ に Course
# --------------------------------------------------------------------------- #
def _insert_graph_node(raw: str, node: dict) -> str:
    """最初の JSON-LD ブロックの @graph の末尾に1ノードを足す（既存の記述は変えない）。"""
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', raw, re.S)
    assert m, "no json-ld"
    body = m.group(2)
    idx = body.rfind("]")
    assert idx > 0
    node_txt = json.dumps(node, ensure_ascii=False, separators=(",", ":"))
    new_body = body[:idx] + "," + node_txt + body[idx:]
    json.loads(new_body)  # 妥当性の確認
    return raw[: m.start(2)] + new_body + raw[m.end(2):]


HOWTO_NODE = {
    "@type": "HowTo",
    "@id": f"{SITE}/contact/#howto",
    "name": "黒田塾の45分・無料相談の申し込み手順",
    "description": "公式LINEまたは相談フォームから送り、日程を決めて45分の面談で現在地と次の7日を整理します。",
    "totalTime": "PT45M",
    "estimatedCost": {"@type": "MonetaryAmount", "currency": "JPY", "value": 0},
    "step": [
        {"@type": "HowToStep", "position": 1, "name": "LINEか相談フォームで送る",
         "text": "公式LINE（@670gzfpd）か相談フォームから、学年・志望校・いま困っていることを送ります。通話が難しい場合はテキストだけで相談できます。"},
        {"@type": "HowToStep", "position": 2, "name": "面談の日時を決める",
         "text": "返信は原則24時間以内です。候補日時から45分の枠を決めます。"},
        {"@type": "HowToStep", "position": 3, "name": "45分の面談で整理する",
         "text": "模試の結果・使っている教材・学習時間を共有し、最優先の課題と次の7日を決めます。入塾は必須ではありません。"},
    ],
    "provider": {"@id": f"{SITE}/#organization"},
}

COURSE_NODE = {
    "@type": "Course",
    "@id": f"{SITE}/pricing/#course-online-individual",
    "name": "オンライン個別指導（90分・月4セット）",
    "description": (
        "東京大学文科二類に入学し教育学部を2026年3月に卒業した黒田清友が全回担当するオンライン個別指導。"
        "週1回90分の授業と、学習計画の確認・答案添削を組み合わせます。オンライン集団授業と"
        "東京都内での対面授業・出講は応相談です。入塾金はありません。"
    ),
    "provider": {"@id": f"{SITE}/#organization"},
    "inLanguage": "ja",
    "teaches": "大学受験（英語・数学・国語・社会・小論文・面接）と中学受験",
    "hasCourseInstance": {
        "@type": "CourseInstance",
        "courseMode": ["Online"],
        "courseWorkload": "PT1H30M",
        "offers": {
            "@type": "Offer",
            "price": 24000,
            "priceCurrency": "JPY",
            "category": "月額・税込・月4セット（面談のみ24,000円〜面談＋授業・週3回104,990円）",
            "url": f"{SITE}/pricing/",
        },
    },
    "url": f"{SITE}/pricing/",
}


def schema_additions(w: "D.W") -> int:
    n = 0
    f = page("contact")
    raw = w.read(f)
    if '"@type":"HowTo"' not in raw:
        write_if_changed(w, f, _insert_graph_node(raw, HOWTO_NODE), "HowTo（無料相談の手順）")
        n += 1
    f = page("pricing")
    raw = w.read(f)
    if '"@type":"Course"' not in raw:
        write_if_changed(w, f, _insert_graph_node(raw, COURSE_NODE), "Course（オンライン個別指導）")
        n += 1
    return n



# --------------------------------------------------------------------------- #
# 11. 説明文の磨き上げ（商業語の受け＋重複文の修正）
# --------------------------------------------------------------------------- #
DESC_FIX = {
    "specialty/march-juku": (
        "MARCH対策なら黒田塾。5大学の総点と英語の配点を並べ、答案添削・過去問の直し・"
        "計画管理のどれを頼むかを絞ります。東大教育学部卒の代表が全回担当、東大卒の代表が全回担当。"
        "入塾金なし・費用は月額のみです。",
        "オンライン塾でMARCH（マーチ）を目指すなら黒田塾。明治・青山学院・立教・中央・法政の配点から頼む範囲を1つに絞り、"
        "東大文科二類入学・教育学部卒の代表が答案添削まで全回担当。入塾金なし、45分の無料相談。",
    ),
    "daigaku-juken": (
        "大学受験のオンライン塾・黒田塾の学習設計。志望校・入試方式・科目・時間の4層から逆算する"
        "順番、学年別カレンダー、塾4形態の使い分けと料金を東大教育学部卒の代表が整理します。"
        "入塾金なし、45分の無料相談あり。",
        "大学受験のオンライン塾は、任せる範囲で選びます。集団・映像・個別・コーチングの4形態を比べ、"
        "東大文科二類入学・教育学部卒の代表が全回担当する黒田塾の料金と進め方を整理。入塾金なし、45分の無料相談。",
    ),
    "futoko": (
        "不登校の小学生・中学生・高校生の勉強と大学進学を、東大文科二類入学・教育学部卒の塾長が"
        "オンライン1対1で担当。指導実績50人以上、黒田式メソッドで基礎から模試まで。"
        "通話が難しい時期はテキストのみも可。45分の無料相談。",
        "不登校の子のオンライン塾なら黒田塾。小・中・高校生の勉強と大学進学を、東大文科二類入学・教育学部卒の塾長が"
        "1対1で担当。通話が難しい時期はテキストだけでも進められます。指導実績50人以上、45分の無料相談。",
    ),
}


def desc_polish(w: "D.W") -> int:
    n = 0
    for rel, (old, new) in DESC_FIX.items():
        f = page(rel)
        raw = w.read(f)
        assert 60 <= len(new) <= 120, (rel, len(new))
        if new in raw:
            continue
        assert old in raw, rel
        write_if_changed(w, f, raw.replace(old, new), "説明文の磨き上げ")
        n += 1
    return n


def run(w: "D.W") -> None:
    print(f"題名: {fix_titles(w)}件")
    print(f"H1: {fix_h1(w)}件")
    print(f"トップのインラインCSS: {move_inline_styles(w)}件")
    print(f"/eitango/ のインラインJS: {move_inline_js(w)}件")
    print(f"r21 lite: {r21_lite(w)}件")
    print(f"画像: {shrink_images(w)}件")
    print(f"study-guidesのCSS: {critical_css(w)}件")
    print(f"検索意図の直答節: {intent_blocks(w)}件")
    print(f"クラスタから主戦場へ: {cluster_links(w)}件")
    print(f"都道府県の独自節: {prefecture_sections(w)}件")
    print(f"用語の同分野リンク: {term_siblings(w)}件")
    print(f"相談カードの料金導線: {pricing_cta(w)}件")
    print(f"構造化データ（HowTo・Course）: {schema_additions(w)}件")
    print(f"説明文の磨き上げ: {desc_polish(w)}件")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    w = W(check=args.check)
    run(w)
    if args.check:
        print(f"check: {len(w.changed)} ファイルが未適用")
        for p in list(w.changed)[:10]:
            print("  -", p.relative_to(ROOT))
        return 1 if w.changed else 0
    w.flush()
    print("第75弾: 書き出し完了")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
