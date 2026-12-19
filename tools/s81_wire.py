#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第81弾: 新設ページへの内部リンク配線と、既存ページの強化。

    python3 tools/s81_wire.py            # 配線を適用（冪等）
    python3 tools/s81_wire.py --check    # 何も書かず、配線の対象だけ確認

* 追加は <!-- s81:...:start --> 〜 <!-- s81:...:end --> のマーカーで行い、再実行で同じ結果。
* 既存ページの更新日（meta last-modified と JSON-LD dateModified）を 2026-12-20 にそろえる。
* 触るのは本文への追記だけで、既存の題名・見出し・料金・実績の文言は変えない。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from s81_common import PUBLIC, TODAY, esc, island_ok, strip_tags  # noqa: E402
from s81_uni_data import PREF, REGION_LABEL, UNIS, IGAKU  # noqa: E402

UNI_TEXT = {u[0]: u[1] for u in UNIS}
IGAKU_TEXT = {u[0]: u[1] for u in IGAKU}
UNI_PREF = {u[0]: u[2] for u in UNIS}
UNI_PREF.update({u[0]: u[2] for u in IGAKU})

UNI_SLUGS = [u[0] for u in UNIS]
IGAKU_SLUGS = [u[0] for u in IGAKU]

# origin/main の r347〜r349 と同じ大学のページ（別slug）がある場合は origin を正とし、
# リンクは origin 側のURLへ向ける。
DUP_MAP = {
    "muroran-kogyo-daigaku": "muroran-kogyo",
    "hirosaki-daigaku": "hirosaki",
    "utsunomiya-daigaku": "utsunomiya",
    "denki-tsushin-daigaku": "denki-tsushin",
    "tokyo-noko-daigaku": "tokyo-noko",
    "shinshu-daigaku": "shinshu",
    "nagoya-shiritsu-daigaku": "nagoya-shiritsu",
    "shizuoka-kenritsu-daigaku": "shizuoka-kenritsu",
    "kyoto-furitsu-daigaku": "kyoto-furitsu",
    "nara-joshi-daigaku": "nara-joshi",
    "ryukyu-daigaku": "ryukyu",
    "kyushu-kogyo-daigaku": "kyushu-kogyo",
    "kitakyushu-shiritsu-daigaku": "kitakyushu-shiritsu",
}


def target_slug(slug: str) -> str:
    return DUP_MAP.get(slug, slug)


def exists_specialty(slug: str) -> bool:
    return (PUBLIC / "specialty" / slug / "index.html").is_file()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def touch_dates(raw: str) -> str:
    raw = re.sub(
        r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
        lambda m: m.group(1) + TODAY + m.group(2),
        raw,
    )
    raw = re.sub(
        r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")',
        lambda m: m.group(1) + TODAY + m.group(2),
        raw,
    )
    return raw


def insert_block(raw: str, start: str, end: str, block: str) -> str:
    """マーカーがあれば置換、なければ FAQ の前（なければ関連ページ・main末）に挿入。"""
    if start in raw:
        return re.sub(re.escape(start) + r".*?" + re.escape(end), lambda _m: block, raw, flags=re.S)
    for anchor in ('<section id="faq">', '<nav aria-label="関連ページ"', "</main>"):
        pos = raw.find(anchor)
        if pos != -1:
            return raw[:pos] + block + "\n" + raw[pos:]
    return raw


def apply(path: Path, start: str, end: str, block: str) -> int:
    raw = read(path)
    new = insert_block(raw, start, end, block)
    new = touch_dates(new)
    if new != raw:
        path.write_text(new, encoding="utf-8")
        return 1
    return 0


def ul(items: list[tuple[str, str]]) -> str:
    return "<ul>" + "".join(f'<li><a href="{esc(h)}">{esc(t)}</a></li>' for h, t in items) + "</ul>"


# --------------------------------------------------------------------------- #
# 1. /specialty/ ハブ
# --------------------------------------------------------------------------- #
def specialty_hub_block() -> str:
    old_tei = [("todai", f"{UNI_TEXT['todai']}に強い塾")]
    igaku = [(f"/specialty/{s}/", f"{IGAKU_TEXT[s]} 対策") for s in IGAKU_SLUGS if exists_specialty(s)]
    private = [("kokugakuin", "國學院大學に強い塾"), ("nanzan", "南山大学に強い塾"),
               ("meijo", "名城大学に強い塾"), ("fukuoka-daigaku", "福岡大学に強い塾"),
               ("seinan-gakuin", "西南学院大学に強い塾")]
    private_items = [(f"/specialty/{s}/", label) for s, label in private]
    regions = ["hokkaido", "tohoku-chiho", "kanto-chiho", "chubu-chiho",
               "kinki-chiho", "chugoku-chiho", "shikoku-chiho", "kyushu-okinawa"]
    parts = [
        "<!-- s81:specialty-links:start -->",
        '<section id="s81-new-specialty"><h2>大学別・医学部・地方国公立の対策ページ（第81弾追加）</h2>',
        "<p>第81弾で、旧帝大・難関国公立、医学部（国公立・私立・大学別）、地域難関私大、"
        "全国の地方国公立大学の対策ページを追加しました。志望校の配点と出題形式を確認する入口として使ってください。</p>",
        "<h3>旧帝大・最難関国公立</h3>" + ul([(f"/specialty/{s}/", t) for s, t in old_tei]),
        "<h3>医学部（国公立・私立・大学別）</h3>" + ul(igaku),
        "<h3>地域難関私大</h3>" + ul(private_items),
    ]
    for r in regions:
        items = [(f"/specialty/{target_slug(s)}/", f"{UNI_TEXT[s]}に強い塾")
                 for s in UNI_SLUGS if PREF.get(UNI_PREF.get(s, ""), (0, 0))[1] == r
                 and exists_specialty(target_slug(s))]
        if items:
            parts.append(f"<h3>地方国公立（{REGION_LABEL[r]}）</h3>" + ul(items))
    parts.append(
        '<p><a href="/kyotsu/">共通テスト科目別の対策（12科目）</a>／'
        '<a href="/moshi/">模試を受けた後の復習法</a>／'
        '<a href="/chugaku-juken/kumiwake-test/">組分けテスト対策</a>／'
        '<a href="/chugaku-juken/gouhei-handan-test/">合不合判定テスト対策</a>も追加しました。</p>'
    )
    parts.append("</section><!-- s81:specialty-links:end -->")
    return "\n".join(parts)


# --------------------------------------------------------------------------- #
# 2. 都道府県ページ・地方ページ
# --------------------------------------------------------------------------- #
def pref_block(pref_slug: str) -> str:
    pref_name = PREF[pref_slug][0]
    items = []
    for s in UNI_SLUGS:
        if UNI_PREF.get(s) == pref_slug and exists_specialty(target_slug(s)):
            items.append((f"/specialty/{target_slug(s)}/", f"{UNI_TEXT[s]}に強い塾"))
    for s in IGAKU_SLUGS:
        if UNI_PREF.get(s) == pref_slug and exists_specialty(s):
            items.append((f"/specialty/{s}/", f"{IGAKU_TEXT[s]} 対策"))
    if not items:
        return ""
    return (
        "<!-- s81:pref-links:start -->\n"
        f'<section id="s81-pref-universities"><h2>{pref_name}の大学別・医学部対策（第81弾追加）</h2>'
        f"<p>{pref_name}にある大学のうち、第81弾で対策ページを追加した大学です。"
        "志望校の配点・科目は、各ページから2027年度の募集要項の確認手順を確かめられます。</p>"
        f"{ul(items)}</section>\n"
        "<!-- s81:pref-links:end -->"
    )


def region_block(region_slug: str) -> str:
    label = REGION_LABEL[region_slug]
    items = []
    for s in UNI_SLUGS:
        if PREF.get(UNI_PREF.get(s, ""), (None, None, None))[1] == region_slug \
                and exists_specialty(target_slug(s)):
            items.append((f"/specialty/{target_slug(s)}/", f"{UNI_TEXT[s]}に強い塾"))
    for s in IGAKU_SLUGS:
        p = UNI_PREF.get(s)
        if p and PREF[p][1] == region_slug and exists_specialty(s):
            items.append((f"/specialty/{s}/", f"{IGAKU_TEXT[s]} 対策"))
    if not items:
        return ""
    return (
        "<!-- s81:region-links:start -->\n"
        f'<section id="s81-region-universities"><h2>{label}の大学別・医学部対策（第81弾追加）</h2>'
        f"<p>{label}の大学のうち、第81弾で対策ページを追加した大学です。"
        "オンラインの個別指導なので、住んでいる場所に関係なく同じ条件で対策できます。</p>"
        f"{ul(items)}</section>\n"
        "<!-- s81:region-links:end -->"
    )


# --------------------------------------------------------------------------- #
# 3. 共通テスト・模試・中学受験・新ガイドへの配線
# --------------------------------------------------------------------------- #
KYOTSU_SUBJECTS = ["gendaibun", "kobun", "kanbun", "nihonshi", "sekaishi", "chiri",
                   "rinri", "seikei", "suugaku", "rika", "eigo", "joho"]
KYOTSU_LABEL = {
    "gendaibun": "共通テスト現代文の対策", "kobun": "共通テスト古文の対策",
    "kanbun": "共通テスト漢文の対策", "nihonshi": "共通テスト日本史の対策",
    "sekaishi": "共通テスト世界史の対策", "chiri": "共通テスト地理の対策",
    "rinri": "共通テスト公共・倫理の対策", "seikei": "共通テスト公共・政治経済の対策",
    "suugaku": "共通テスト数学の対策", "rika": "共通テスト理科の対策",
    "eigo": "共通テスト英語の対策", "joho": "共通テスト情報Iの対策",
}

KYOTSU_TEST_BLOCK = (
    "<!-- s81:kyotsu-links:start -->\n"
    '<section id="s81-kyotsu-links"><h2>共通テスト科目別の対策（12科目・第81弾追加）</h2>'
    "<p>共通テストの12科目について、配点・時間配分・演習の順番を科目別にまとめました。</p>"
    + ul([("/kyotsu/", "共通テスト科目別の対策（一覧）")]
         + [(f"/kyotsu/{s}/", KYOTSU_LABEL[s]) for s in KYOTSU_SUBJECTS])
    + '<p><a href="/moshi/">模試を受けた後の復習法（駿台全国模試・全統模試・進研模試）</a>も参考にしてください。</p>'
    "</section>\n<!-- s81:kyotsu-links:end -->"
)

KYOTSU_GUIDE_LINKS = {
    "kyotsu-gendaibun": "gendaibun", "kyotsu-kokugo": "gendaibun",
    "kyotsu-kobun-chokuzen": "kobun", "kyotsu-kanbun-chokuzen": "kanbun",
    "kyotsu-nihonshi-shiryo": "nihonshi", "kyotsu-sekaishi-shiryo": "sekaishi",
    "kyotsu-chiri-tokei": "chiri", "kyotsu-koukyo-rinri": "rinri",
    "kyotsu-koukyo-seikei": "seikei", "kyotsu-math-1a": "suugaku",
    "kyotsu-math-2bc": "suugaku", "kyotsu-math-time": "suugaku",
    "kyotsu-rika": "rika", "kyotsu-rika-kiso": "rika",
    "kyotsu-english-time": "eigo", "kyotsu-listening": "eigo",
    "kyotsu-joho-programming": "joho", "kyotsu-joho-data": "joho",
    "joho-1-taisaku": "joho",
}

MOSHI_GUIDE_PAGES = ["mock-exam-review", "moshi-kekka-mikata", "moshi-kekka-warui",
                     "moshi-erabikata", "moshi-de-tsukaenai", "parents-mock-exam-bad-result",
                     "parents-mock-exam-hantei", "kyotsu-research-shussan", "kyotsu-after-switch"]

CHUGAKU_NEW = [("kumiwake-test", "組分けテストの対策"), ("gouhei-handan-test", "合不合判定テストの対策"),
               ("yoshushiriizu", "予習シリーズの進め方"), ("gakushu-keikaku", "中学受験の学習計画の立て方")]
CHUGAKU_GUIDES = ["chugaku-juken-chokuzen", "chugaku-sansu-zukei", "chugaku-kokugo-dokkai",
                  "chugaku-teiki-test", "chugaku-juken-12gatsu-shutsugan"]

NEW_GUIDE_PAGES = [("teiki-test-seiseki", "定期テストの成績を上げる勉強法"),
                   ("shoronbun-sogogata", "小論文対策（総合型・学校推薦型）")]
TEIKI_X = ["chugaku-teiki-test", "koukou-teiki-test", "teiki-test-juken-ryoritsu",
           "naishin-agekata", "benkyou-shuukan", "jishu-kanri"]
SHORON_X = ["shoronbun-kakikata", "shibou-riyusho", "mensetsu-taisaku",
            "suisen-juku-hikaku", "koubo-suisen-taisaku", "kobetsu-vs-shudan"]


def paragraph_links(prefix: str, links: list[tuple[str, str]], lead: str) -> str:
    anchors = "・".join(f'<a href="{esc(h)}">{esc(t)}</a>' for h, t in links)
    return f'<p class="s81-related"><strong>{esc(lead)}</strong>{anchors}</p>'


def wire_all(check: bool = False) -> None:
    changed: dict[str, int] = {}
    problems: list[str] = []

    def do(path: Path, start: str, end: str, block: str, tag: str) -> None:
        if not path.is_file():
            problems.append(f"missing: {path}")
            return
        changed[tag] = changed.get(tag, 0) + (0 if check else apply(path, start, end, block))

    # 1) /specialty/ ハブ
    do(PUBLIC / "specialty/index.html", "<!-- s81:specialty-links:start -->",
       "<!-- s81:specialty-links:end -->", specialty_hub_block(), "specialty")

    # 2) 都道府県ページ（新設大学がある県のみ）
    for ps in PREF:
        block = pref_block(ps)
        if not block:
            continue
        do(PUBLIC / "specialty" / ps / "index.html", "<!-- s81:pref-links:start -->",
           "<!-- s81:pref-links:end -->", block, "pref")

    # 3) 地方ページ（北海道は道ページ＝県ページに統合済みのため除く）
    for r in ["tohoku-chiho", "kanto-chiho", "chubu-chiho", "kinki-chiho",
              "chugoku-chiho", "shikoku-chiho", "kyushu-okinawa"]:
        do(PUBLIC / "specialty" / r / "index.html", "<!-- s81:region-links:start -->",
           "<!-- s81:region-links:end -->", region_block(r), "region")

    # 4) 共通テストハブ・専用ページ
    do(PUBLIC / "specialty/kyotsu-test/index.html", "<!-- s81:kyotsu-links:start -->",
       "<!-- s81:kyotsu-links:end -->", KYOTSU_TEST_BLOCK, "kyotsu-test")
    for slug, sub in KYOTSU_GUIDE_LINKS.items():
        p = PUBLIC / "study-guides" / slug / "index.html"
        block = paragraph_links("s81-kyotsu", [(f"/kyotsu/{sub}/", KYOTSU_LABEL[sub]),
                                              ("/kyotsu/", "共通テスト科目別の対策（一覧）")],
                                "共通テスト科目別の対策ページ：")
        do(p, "<!-- s81:kyotsu-link:start -->", "<!-- s81:kyotsu-link:end -->",
           f"<!-- s81:kyotsu-link:start -->{block}<!-- s81:kyotsu-link:end -->", "kyotsu-guides")

    # 5) 模試ページ
    moshi_block = (
        "<!-- s81:moshi-links:start -->"
        + paragraph_links("s81-moshi", [("/moshi/", "模試を受けた後の復習法"),
                                        ("/moshi/sundai-zenkoku/", "駿台全国模試の復習法"),
                                        ("/moshi/zento/", "全統模試の復習法"),
                                        ("/moshi/shinken/", "進研模試の復習法")],
                          "模試を受けた後の復習ページ：")
        + "<!-- s81:moshi-links:end -->"
    )
    for slug in MOSHI_GUIDE_PAGES:
        p = PUBLIC / "study-guides" / slug / "index.html"
        if not p.is_file():
            continue
        do(p, "<!-- s81:moshi-links:start -->", "<!-- s81:moshi-links:end -->", moshi_block, "moshi-guides")

    # 6) 中学受験
    chugaku_block = (
        "<!-- s81:chugaku-links:start -->\n"
        '<section id="s81-chugaku-links"><h2>中学受験のテスト・教材・学習計画（第81弾追加）</h2>'
        "<p>組分けテスト・合不合判定テスト・予習シリーズ・学習計画の立て方をまとめました。</p>"
        + ul([(f"/chugaku-juken/{s}/", t) for s, t in CHUGAKU_NEW])
        + "</section>\n<!-- s81:chugaku-links:end -->"
    )
    for path in ["chugaku-juken/index.html", "junior-high-exam/index.html"]:
        do(PUBLIC / path, "<!-- s81:chugaku-links:start -->", "<!-- s81:chugaku-links:end -->",
           chugaku_block, "chugaku-hub")
    for slug in CHUGAKU_GUIDES:
        p = PUBLIC / "study-guides" / slug / "index.html"
        if not p.is_file():
            continue
        block = (
            "<!-- s81:chugaku-link:start -->"
            + paragraph_links("s81-chugaku-g", [(f"/chugaku-juken/{s}/", t) for s, t in CHUGAKU_NEW],
                              "中学受験のテスト・教材・計画のページ：")
            + "<!-- s81:chugaku-link:end -->"
        )
        do(p, "<!-- s81:chugaku-link:start -->", "<!-- s81:chugaku-link:end -->", block, "chugaku-guides")

    # 7) 新設ガイド（定期テスト・小論文）
    guide_hub_block = (
        "<!-- s81:guides-new:start -->\n"
        '<section id="s81-new-guides"><h2>第81弾で追加した学習ガイド（定期テスト・小論文）</h2>'
        "<p>定期テストの勉強法と、総合型・学校推薦型の小論文対策を追加しました。無料で読めます。</p>"
        + ul([(f"/study-guides/{s}/", t) for s, t in NEW_GUIDE_PAGES])
        + "</section>\n<!-- s81:guides-new:end -->"
    )
    do(PUBLIC / "study-guides/index.html", "<!-- s81:guides-new:start -->",
       "<!-- s81:guides-new:end -->", guide_hub_block, "guides-hub")
    for slug in TEIKI_X:
        p = PUBLIC / "study-guides" / slug / "index.html"
        block = (
            "<!-- s81:guide-x:start -->"
            + paragraph_links("s81-guide-x", [("/study-guides/teiki-test-seiseki/", "定期テストの成績を上げる勉強法")],
                              "あわせて読むガイド：")
            + "<!-- s81:guide-x:end -->"
        )
        do(p, "<!-- s81:guide-x:start -->", "<!-- s81:guide-x:end -->", block, "teiki-guides")
    for slug in SHORON_X:
        p = PUBLIC / "study-guides" / slug / "index.html"
        block = (
            "<!-- s81:guide-x:start -->"
            + paragraph_links("s81-guide-x", [("/study-guides/shoronbun-sogogata/", "小論文対策（総合型・学校推薦型）")],
                              "あわせて読むガイド：")
            + "<!-- s81:guide-x:end -->"
        )
        do(p, "<!-- s81:guide-x:start -->", "<!-- s81:guide-x:end -->", block, "shoron-guides")

    # 8) 既存の主要大学ページへ関連リンク＋短い補足（上智は別関数で強化）
    related_map = {
        "kyodai": [("kyodai-igaku", "京都大学医学部 対策")],
        "hokudai": [("hokudai-igaku", "北海道大学医学部 対策"), ("otaru-shoka-daigaku", "小樽商科大学に強い塾"),
                    ("muroran-kogyo-daigaku", "室蘭工業大学に強い塾")],
        "tohoku": [("tohoku-igaku", "東北大学医学部 対策"), ("hirosaki-daigaku", "弘前大学に強い塾"),
                   ("iwate-daigaku", "岩手大学に強い塾"), ("akita-daigaku", "秋田大学に強い塾"),
                   ("yamagata-daigaku", "山形大学に強い塾"), ("fukushima-daigaku", "福島大学に強い塾"),
                   ("aizu-daigaku", "会津大学に強い塾")],
        "tohoku-dai": [("tohoku-igaku", "東北大学医学部 対策"), ("hirosaki-daigaku", "弘前大学に強い塾"),
                       ("iwate-daigaku", "岩手大学に強い塾"), ("akita-daigaku", "秋田大学に強い塾"),
                       ("yamagata-daigaku", "山形大学に強い塾"), ("fukushima-daigaku", "福島大学に強い塾")],
        "nagoya": [("nagoya-igaku", "名古屋大学医学部 対策"), ("nagoya-shiritsu-daigaku", "名古屋市立大学に強い塾"),
                   ("gifu-daigaku", "岐阜大学に強い塾"), ("mie-daigaku", "三重大学に強い塾"),
                   ("nanzan", "南山大学に強い塾"), ("meijo", "名城大学に強い塾")],
        "osaka": [("osaka-igaku", "大阪大学医学部 対策"), ("shiga-daigaku", "滋賀大学に強い塾"),
                  ("kyoto-furitsu-daigaku", "京都府立大学に強い塾"), ("wakayama-daigaku", "和歌山大学に強い塾")],
        "kyushu": [("kyushu-igaku", "九州大学医学部 対策"), ("fukuoka-daigaku", "福岡大学に強い塾"),
                   ("seinan-gakuin", "西南学院大学に強い塾"), ("kyushu-kogyo-daigaku", "九州工業大学に強い塾"),
                   ("kitakyushu-shiritsu-daigaku", "北九州市立大学に強い塾"), ("saga-daigaku", "佐賀大学に強い塾"),
                   ("nagasaki-daigaku", "長崎大学に強い塾"), ("kumamoto-daigaku", "熊本大学に強い塾"),
                   ("oita-daigaku", "大分大学に強い塾"), ("miyazaki-daigaku", "宮崎大学に強い塾"),
                   ("kagoshima-daigaku", "鹿児島大学に強い塾"), ("ryukyu-daigaku", "琉球大学に強い塾")],
        "kyushu-dai": [("kyushu-igaku", "九州大学医学部 対策"), ("fukuoka-daigaku", "福岡大学に強い塾"),
                       ("seinan-gakuin", "西南学院大学に強い塾")],
        "hitotsubashi": [("todai", "東京大学に強い塾"), ("kyotsu", "共通テスト科目別の対策")],
        "tokyo-kagaku": [("tokyo-kagaku-igaku", "東京科学大学医学部 対策"), ("denki-tsushin-daigaku", "電気通信大学に強い塾"),
                         ("tokyo-noko-daigaku", "東京農工大学に強い塾"), ("tokyo-kaiyo-daigaku", "東京海洋大学に強い塾")],
        "waseda": [("kyotsu", "共通テスト科目別の対策"), ("keio-igaku", "慶應医学部 対策")],
        "keio": [("keio-igaku", "慶應医学部 対策"), ("kyotsu", "共通テスト科目別の対策")],
        "meiji": [("kyotsu", "共通テスト科目別の対策")],
        "rikkyo": [("kyotsu", "共通テスト科目別の対策")],
        "aoyama-gakuin": [("kyotsu", "共通テスト科目別の対策")],
        "chuo": [("kyotsu", "共通テスト科目別の対策")],
        "hosei": [("kyotsu", "共通テスト科目別の対策")],
        "gakushuin": [("kyotsu", "共通テスト科目別の対策")],
        "seikei": [("kyotsu", "共通テスト科目別の対策")],
        "seijo": [("kyotsu", "共通テスト科目別の対策")],
        "meiji-gakuin": [("kyotsu", "共通テスト科目別の対策")],
        "kansai": [("kyotsu", "共通テスト科目別の対策")],
        "kwansei-gakuin": [("kyotsu", "共通テスト科目別の対策")],
        "doshisha": [("kyotsu", "共通テスト科目別の対策")],
        "ritsumeikan": [("kyotsu", "共通テスト科目別の対策")],
        "keio-igaku": [("todai-igaku", "東京大学医学部 対策"), ("jikei-igaku", "東京慈恵会医科大学医学部 対策"),
                       ("juntendo-igaku", "順天堂大学医学部 対策"), ("nihon-ika-igaku", "日本医科大学医学部 対策"),
                       ("showa-igaku", "昭和医科大学医学部 対策")],
        "igakubu-juku": [(s, f"{IGAKU_TEXT[s]} 対策") for s in IGAKU_SLUGS],
        "kanazawa-daigaku": [("kanazawa-daigaku", "金沢大学に強い塾")][:0] + [("toyama-daigaku", "富山大学に強い塾"),
                            ("fukui-daigaku", "福井大学に強い塾"), ("niigata-daigaku", "新潟大学に強い塾")],
        "chiba": [("chiba-igaku", "千葉大学医学部 対策"), ("tokyo-kagaku", "東京科学大学に強い塾")],
        "saitama": [("tsuru-bunka-daigaku", "都留文科大学に強い塾")],
        "yokohama-kokuritsu": [("yokohama-shiritsu", "横浜市立大学に強い塾"),
                               ("yokohama-shiritsu-igaku", "横浜市立大学医学部 対策")],
        "tsukuba": [("ibaraki-daigaku", "茨城大学に強い塾")],
        "kobe": [("kobe-gaidai", "神戸市外国語大学に強い塾"), ("hyogo-kenritsu-daigaku", "兵庫県立大学に強い塾")],
        "hiroshima-daigaku": [("yamaguchi-daigaku", "山口大学に強い塾"), ("shimane-daigaku", "島根大学に強い塾"),
                              ("tottori-daigaku", "鳥取大学に強い塾")],
        "okayama-daigaku": [("tottori-daigaku", "鳥取大学に強い塾"), ("shimane-daigaku", "島根大学に強い塾"),
                            ("yamaguchi-daigaku", "山口大学に強い塾")],
        "ochanomizu": [("nara-joshi-daigaku", "奈良女子大学に強い塾")],
    }
    for slug, links in related_map.items():
        p = PUBLIC / "specialty" / slug / "index.html"
        if not p.is_file():
            continue
        mapped = []
        for s, t in links:
            if s.startswith("kyotsu"):
                mapped.append((f"/{s}/", t))
            elif exists_specialty(target_slug(s)):
                mapped.append((f"/specialty/{target_slug(s)}/", t))
        if not mapped:
            continue
        block = (
            "<!-- s81:rel:start -->"
            + paragraph_links("s81-rel", mapped, "第81弾で追加・強化した関連ページ：")
            + "<!-- s81:rel:end -->"
        )
        do(p, "<!-- s81:rel:start -->", "<!-- s81:rel:end -->", block, "existing-uni")

    # 9) 上智の最強化
    do_sophia(check)

    # 10) origin の学習ガイド12本への文脈リンク
    if not check:
        changed['origin-guide-links'] = wire_origin_guide_links()

    if check:
        print("check only:", changed)
        if problems:
            print("\n".join(problems))
        return
    print("wired:", changed)
    if problems:
        print("\n".join(problems))


# --------------------------------------------------------------------------- #
# 上智大学（反応があったため最強化）
# --------------------------------------------------------------------------- #
SOPHIA_START = "<!-- s81:sophia-strengthen:start -->"
SOPHIA_END = "<!-- s81:sophia-strengthen:end -->"


def sophia_block() -> str:
    islands = [
        "上智大学の対策は、まず2027年度の募集要項で受ける方式を確定させるところから始まります。",
        "上智大学は学部ごとに配点と独自問題が違うため、志望学部の対策の重心を先に決めます。",
        "上智大学の英語外部検定は方式によって扱いが違うため、募集要項で使い方を確認します。",
        "上智大学の併願は、早慶やMARCHの日程・形式と並べて、出願校の組み合わせを決めます。",
    ]
    for i, t in enumerate(islands):
        if not island_ok(t):
            raise SystemExit(f"sophia island {i}: {len(strip_tags(t))}字: {t}")
    return f"""{SOPHIA_START}
<section id="s81-sophia-method"><h2>2027年度の上智大学一般選抜は、どの方式から確認する？</h2>
<p class="s58-island">{esc(islands[0])}</p>
<p>上智大学の一般選抜は、学部・学科ごとに複数の方式を設けています。同じ学部でも方式によって科目・配点・英語外部検定の扱いが変わるため、最初に「どの方式で受けるか」を1つに決めます。募集要項の2027年度版で、志望学部の方式を確認してください。</p>
<p>方式が決まったら、共通テストと個別試験の配点比率を書き出します。上智大学は個別試験の配点が大きい方式が中心ですが、方式によっては共通テストの結果が合否に影響します。配点を確認せずに勉強を始めると、配点の小さい科目に時間を使いすぎることになります。</p>
<ul>
<li>志望学部・学科の方式を1つに決め、募集要項で科目と配点を確認する</li>
<li>英語外部検定を出願資格型・得点換算型・加点型のどれで使うか確認する</li>
<li>共通テストと個別試験の配点比率を書き出し、勉強時間を配分する</li>
<li>推薦・総合型も視野に入れる場合は、出願条件と時期を早めに確認する</li>
</ul>
</section>
<section id="s81-sophia-faculty"><h2>上智大学の学部別の特徴と、対策の重心</h2>
<p class="s58-island">{esc(islands[1])}</p>
<p>上智大学は、神学部・文学部・総合人間科学部・法学部・経済学部・外国語学部・総合グローバル学部・国際教養学部・理工学部で構成されます。文系の学部が中心ですが、学部ごとに独自問題の科目と配点が違います。</p>
<table class="grade-table"><caption>上智大学の学部別・対策の重心（黒田塾の整理）</caption>
<thead><tr><th>学部</th><th>対策の重心</th><th>確認すること</th></tr></thead>
<tbody>
<tr><td>神学部・文学部</td><td>英語と国語（現代文・小論文）の記述</td><td>方式ごとの科目と配点</td></tr>
<tr><td>総合人間科学部</td><td>英語と国語、学部独自の出題形式</td><td>学科ごとの配点</td></tr>
<tr><td>法学部・経済学部</td><td>英語と地歴・数学の選択</td><td>選択科目の指定</td></tr>
<tr><td>外国語学部・総合グローバル学部</td><td>英語の読解・作文とリスニング</td><td>外部検定の扱い</td></tr>
<tr><td>国際教養学部</td><td>英語の長文と小論文・面接</td><td>方式ごとの試験内容</td></tr>
<tr><td>理工学部</td><td>英語・数学・理科2科目の配点</td><td>学科ごとの理科の指定</td></tr>
</tbody></table>
<p>黒田塾では、志望学部の配点をもとに、英語・国語・地歴・数学・小論文のどこを伸ばすかを決めます。理科は大学二次試験レベルの内容が指導対象外のため、理工学部は学校・予備校との分担を前提に、学習計画と英語・社会を担当します。</p>
</section>
<section id="s81-sophia-eigo"><h2>上智大学の英語外部検定は、方式でどう使う？</h2>
<p class="s58-island">{esc(islands[2])}</p>
<p>上智大学では、英語外部検定（英検・TEAP・IELTSなど）の扱いが方式によって異なります。出願資格として使う方式、得点に換算する方式、加点に使う方式があるため、自分の受ける方式で「どの級・どのスコアがどう使われるか」を募集要項で確認します。</p>
<p>外部検定を使う場合も、使わない場合も、上智大学の英語対策の中心は長文読解と英作文です。過去問で出題形式に慣れ、時間配分を測って解く練習を重ねます。英語外部検定の詳細は、学習ガイド「英検などの外部検定を使う入試」で確認できます。</p>
<p><a href="/study-guides/eigo-gaibu-kentei-nyushi/">英検などの外部検定を使う入試の確認手順</a>／<a href="/study-guides/soukei-eigo/">早慶上智の英語対策</a>／<a href="/kyotsu/eigo/">共通テスト英語の対策</a></p>
</section>
<section id="s81-sophia-heigan"><h2>上智大学の併願校と、推薦・総合型のつなげ方</h2>
<p class="s58-island">{esc(islands[3])}</p>
<p>上智大学を第一志望にする場合、早稲田大学・慶應義塾大学やMARCH各校を併願先に置くことが多くなります。学部・方式ごとに試験日程と形式が違うため、併願校は「出題形式が近いか」「日程が重ならないか」で選びます。</p>
<p>推薦・総合型選抜を考える場合は、一般選抜の勉強と共通する英語・小論文の準備を先に進め、志望理由書と面接の準備は時期をずらして前倒しします。出願条件（評定・資格・活動）は募集要項で確認してください。</p>
<ul>
<li><a href="/specialty/sophia-suisen/">上智大学の推薦・総合型対策</a></li>
<li><a href="/specialty/waseda/">早稲田大学に強い塾</a>／<a href="/specialty/keio/">慶應義塾大学に強い塾</a></li>
<li><a href="/online-juku/sokei/">オンライン塾で早慶を目指す</a></li>
<li><a href="/kyotsu/gendaibun/">共通テスト現代文の対策</a>／<a href="/kyotsu/sekaishi/">共通テスト世界史の対策</a>／<a href="/kyotsu/nihonshi/">共通テスト日本史の対策</a></li>
<li><a href="/moshi/">模試を受けた後の復習法</a></li>
</ul>
<p>上智大学の配点・出題形式は年度で変わることがあります。この記事の内容は確認の手順を示すもので、大学の募集要項が正本です。合格を保証するものではありません。</p>
</section>
{SOPHIA_END}"""


def do_sophia(check: bool) -> None:
    p = PUBLIC / "specialty/sophia/index.html"
    if not p.is_file():
        return
    block = sophia_block()
    if check:
        print("sophia block chars:", len(block))
        return
    apply(p, SOPHIA_START, SOPHIA_END, block)



# --------------------------------------------------------------------------- #
# 10. origin の学習ガイド12本（r347〜r349）への文脈リンク（被リンク5本以上に）
# --------------------------------------------------------------------------- #
ORIGIN_GUIDE_LINKS = {
    "kyotsu/chiri": [("kyotsu-chiri", "共通テスト地理対策（科目別ガイド）")],
    "kyotsu/eigo": [("kyotsu-eigo", "共通テスト英語対策（科目別ガイド）")],
    "kyotsu/kanbun": [("kyotsu-kanbun", "共通テスト漢文対策（科目別ガイド）")],
    "kyotsu/kobun": [("kyotsu-kobun", "共通テスト古文対策（科目別ガイド）")],
    "kyotsu/nihonshi": [("kyotsu-nihonshi", "共通テスト日本史対策（科目別ガイド）")],
    "kyotsu/sekaishi": [("kyotsu-sekaishi", "共通テスト世界史対策（科目別ガイド）")],
    "kyotsu": [("kyotsu-chiri", "共通テスト地理対策"), ("kyotsu-eigo", "共通テスト英語対策"),
               ("kyotsu-kobun", "共通テスト古文対策"), ("kyotsu-kanbun", "共通テスト漢文対策")],
    "moshi/sundai-zenkoku": [("sundai-moshi-review", "駿台全国模試を受けた後の復習")],
    "moshi/zento": [("zentou-moshi-review", "全統模試を受けた後の復習")],
    "moshi/shinken": [("shinken-moshi-review", "進研模試を受けた後の復習")],
    "moshi": [("sundai-moshi-review", "駿台全国模試の復習"), ("zentou-moshi-review", "全統模試の復習"),
              ("shinken-moshi-review", "進研模試の復習")],
    "chugaku-juken/kumiwake-test": [("kumiwake-test", "組分けテストの対策と受けた後の進め方")],
    "chugaku-juken/gouhei-handan-test": [("goufugou-test", "合不合判定テストの対策と受けた後の進め方")],
    "chugaku-juken/yoshushiriizu": [("yoshu-series", "予習シリーズの対策と受けた後の進め方")],
    "chugaku-juken/gakushu-keikaku": [("kumiwake-test", "組分けテストの対策"),
                                       ("goufugou-test", "合不合判定テストの対策"),
                                       ("yoshu-series", "予習シリーズの対策")],
    "chugaku-juken": [("kumiwake-test", "組分けテストの対策"), ("goufugou-test", "合不合判定テストの対策"),
                      ("yoshu-series", "予習シリーズの対策")],
}


def wire_origin_guide_links() -> int:
    n = 0
    for path, targets in ORIGIN_GUIDE_LINKS.items():
        p = PUBLIC / path / "index.html"
        if not p.is_file():
            continue
        links = [(f"/study-guides/{sg}/", label) for sg, label in targets
                 if (PUBLIC / "study-guides" / sg / "index.html").is_file()]
        if not links:
            continue
        block = ("<!-- s81:oglink:start -->"
                 + paragraph_links("s81-oglink", links, "あわせて読む関連ガイド：")
                 + "<!-- s81:oglink:end -->")
        raw = p.read_text(encoding="utf-8")
        new = insert_block(raw, "<!-- s81:oglink:start -->", "<!-- s81:oglink:end -->", block)
        if new != raw:
            p.write_text(new, encoding="utf-8")
            n += 1
    return n


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    wire_all(args.check)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
