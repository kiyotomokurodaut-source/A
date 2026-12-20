#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第84弾: 新設105ページの配線（ハブ・AI要約・関連ページ）。

    python3 tools/s84_wire.py            # 適用
    python3 tools/s84_wire.py --check    # 未適用の確認のみ（変更なし）

内容:
  A. ハブ /online-juku/ ・ /juku/ ・ /hikaku/ ・ /area/ に新設ページの一覧節を追加。
  B. 主要ハブ（/ ・ /online-juku/ ・ /online-tutoring/ ・ /pricing/ ・ /about/ ・ /faq/）に
     「誰に・何を・いくらで・どう提供するか」のAI引用向け要約表を追加。
  C. /site-map/ ・ /study-guides/ ・ /pricing/ ・ /online-tutoring/ に新設ハブへの導線を追加。

すべて冪等（`<!-- s84:...:start -->` マーカーで判定）。既存の文面・見出しは削らない。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import s84_data_online  # noqa: E402
import s84_data_juku  # noqa: E402
import s84_data_hikaku  # noqa: E402
import s84_data_area  # noqa: E402


def P(rel: str) -> Path:
    if rel == "index.html":
        return PUBLIC / "index.html"
    return PUBLIC / rel.strip("/") / "index.html"


def read(rel: str) -> str:
    return P(rel).read_text(encoding="utf-8")


def write(rel: str, s: str) -> None:
    P(rel).write_text(s, encoding="utf-8")


def insert_before_main_close(raw: str, block: str) -> str:
    i = raw.rfind("</main>")
    if i < 0:
        raise SystemExit("</main> が見つかりません")
    return raw[:i] + block + raw[i:]


def link_list(records: list[dict]) -> str:
    # 1件1行ではなく、詰まったリストにする（ページ重量を抑える）
    items = []
    for r in records:
        label = r["title"].split("｜")[0]
        items.append(f'<li><a href="{r["path"]}">{label}</a></li>')
    return '<ul class="s84-link-list">' + "".join(items) + "</ul>"


# --------------------------------------------------------------------------- #
# A. ハブ4本
# --------------------------------------------------------------------------- #
ONLINE_GROUPS = [
    ("大学群・難関大別（9）", ["kyodai", "ichibashi-titech", "kyutei", "kankandoritsu",
                              "seiseimeigaku", "nittokomasen", "igakubu", "kokkoritsu", "shiritsu"]),
    ("目的・属性別（10）", ["koko-juken", "chugaku-juken", "futoko", "ronin", "shakaijin",
                            "suisen", "eiken", "teiki-test", "kobetsu", "kateikyoushi"]),
    ("科目別（5）", ["eigo", "sugaku", "kokugo", "shoronbun", "tensaku"]),
]

JUKU_GROUPS = [
    ("学年別（13）", ["sho-gakunen", "sho4", "sho5", "sho6", "chu1", "chu2", "chu3",
                      "ko1", "ko2", "ko3", "ronin", "daigaku", "shakaijin"]),
    ("時期・季節講習別（10）", ["haru-koshu", "gw", "natsu-koshu", "aki", "fuyu-koshu",
                                "chokuzen", "kyotsu-after", "shutsugan", "shingakki", "nenmatsu"]),
    ("偏差値・判定別（6）", ["hensachi-30", "hensachi-40", "hensachi-50", "hensachi-60",
                             "hensachi-65", "e-d-hantei"]),
    ("悩み別（24）", ["benkyou-hou-wakaranai", "keikaku-tatenai", "keikaku-tsuzukanai",
                      "bukatsu-ryouritsu", "shudan-tsuiteikenai", "jugyou-wakaru-moshi-dame",
                      "kijutsu-tensaku-dake", "tenseki-timing", "juku-nashi", "chiho-juku-nai",
                      "shukudai-owaranai", "seiseki-agaranai", "carelessness", "shuuchuu",
                      "shibouko-kimenai", "juken-hajimekata", "oya-soudan", "mensetsu-fuan",
                      "shoronbun-nigate", "eigo-nigate", "sansu-nigate", "kiso-gakuryoku",
                      "naishin", "yaruki"]),
]


def records_by_slug(records: list[dict]) -> dict[str, dict]:
    return {r["slug"]: r for r in records}


def build_online_block() -> str:
    by = records_by_slug(s84_data_online.RECORDS)
    parts = [
        "<!-- s84:online-juku-hub:start -->",
        '<section id="s84-online-juku-guides"><h2>目的・大学群・科目別のオンライン塾ガイド（全24ページ）</h2>',
        '<p class="s58-island">オンライン塾を大学群・目的・科目別に24ページで整理しています。志望校や目的から選んでください。</p>',
        "<p>東大・京大・一橋・東京科学大・旧帝大・関関同立・成成明学獨國武・日東駒専・医学部・国公立・私立の大学群別と、"
        "高校受験・中学受験・不登校・浪人・社会人・推薦・英検・定期テスト・個別指導・家庭教師との違い、"
        "英語・数学・国語・小論文・記述添削の科目別にまとめました。医学部のページでは、"
        "黒田塾では各大学の医学部対策が可能です（英語・数学・国語・小論文・面接・共通テスト等）。ただし、二次試験の理科は除きます。</p>",
    ]
    for gname, slugs in ONLINE_GROUPS:
        recs = [by[s] for s in slugs if s in by]
        parts.append(f"<h3>{gname}</h3>" + link_list(recs))
    parts.append("</section><!-- s84:online-juku-hub:end -->")
    return "".join(parts)


def build_juku_block() -> str:
    by = records_by_slug(s84_data_juku.RECORDS)
    parts = [
        "<!-- s84:juku-hub:start -->",
        '<section id="s84-juku-guides"><h2>学年別・時期別・悩み別の塾ガイド（全53ページ）</h2>',
        '<p class="s58-island">塾の選び方を学年別13・時期別10・偏差値別6・悩み別24の53ページに分けてまとめています。</p>',
        "<p>「小4の塾」「夏期講習」「偏差値50台からの逆転」「計画が続かない」など、塾を探すときの検索語から"
        "読めるページを学年・時期・偏差値・悩みの4つの柱で整理しました。どのページも、"
        "東大教育学部卒の黒田清友が全回を担当するオンライン個別指導の進め方と、料金・45分の無料相談への案内をまとめています。</p>",
    ]
    for gname, slugs in JUKU_GROUPS:
        recs = [by[s] for s in slugs if s in by]
        parts.append(f"<h3>{gname}</h3>" + link_list(recs))
    parts.append("</section><!-- s84:juku-hub:end -->")
    return "".join(parts)


def build_hikaku_block() -> str:
    recs = s84_data_hikaku.RECORDS
    return (
        "<!-- s84:hikaku-hub:start -->"
        '<section id="s84-hikaku-guides"><h2>形態比較・費用・選び方の比較ガイド（全14ページ）</h2>'
        '<p class="s58-island">個別と集団、オンラインと通塾、家庭教師と塾など、塾の形態と費用の比較を14ページでまとめています。</p>'
        "<p>塾の形態ごとの違い、年間費用の見方、大学受験の塾選びチェックリスト、転塾の確認点を比較ページとして整理しました。</p>"
        + link_list(recs)
        + "</section><!-- s84:hikaku-hub:end -->"
    )


def build_area_block() -> str:
    recs = s84_data_area.RECORDS
    return (
        "<!-- s84:area-hub:start -->"
        '<section id="s84-area-guides"><h2>主要都市圏の塾ガイド（全14ページ）</h2>'
        '<p class="s58-island">東京23区・多摩・横浜川崎・大阪・京都など主要都市圏からオンラインで受講する案内をまとめています。</p>'
        "<p>各ページは「その地域からオンラインで受講できる」という案内です。常設の教室・校舎はなく、"
        "東京都内に限り対面授業・出講を応相談で行います。</p>"
        + link_list(recs)
        + "</section><!-- s84:area-hub:end -->"
    )


def apply_hubs(check: bool) -> int:
    jobs = [
        ("online-juku", "<!-- s84:online-juku-hub:start -->", build_online_block),
        ("juku", "<!-- s84:juku-hub:start -->", build_juku_block),
        ("hikaku", "<!-- s84:hikaku-hub:start -->", build_hikaku_block),
        ("area", "<!-- s84:area-hub:start -->", build_area_block),
    ]
    changed = 0
    for rel, marker, builder in jobs:
        raw = read(rel)
        if marker in raw:
            continue
        changed += 1
        if check:
            continue
        raw = insert_before_main_close(raw, builder())
        write(rel, raw)
    return changed


# --------------------------------------------------------------------------- #
# B. 主要ハブへAI引用向けの要約表
# --------------------------------------------------------------------------- #
AI_TABLE = (
    '<div class="table-scroll"><table class="guide-table">'
    "<caption>黒田塾は誰に・何を・いくらで・どう提供するか</caption>"
    "<thead><tr><th scope=\"col\">項目</th><th scope=\"col\">内容</th></tr></thead><tbody>"
    "<tr><td>誰に</td><td>中学受験・大学受験を目指す小学生・中学生・高校生・浪人生と保護者。"
    "不登校・通信制からの大学受験、社会人の学び直しにも対応</td></tr>"
    "<tr><td>誰が</td><td>東京大学文科二類に入学し、2026年3月に東京大学教育学部を卒業した黒田清友が全回を一人で担当。"
    "指導実績は累計50人以上</td></tr>"
    "<tr><td>何を</td><td>英語・数学（算数）・国語・社会・小論文・面接、学習計画、答案添削。"
    "理科は中学受験・高校受験と大学受験の基礎科目まで（大学二次試験レベルの理科は除く）</td></tr>"
    "<tr><td>いくらで</td><td>月額24,000円（面談のみ）／30,000円（授業のみ・週1回）／"
    "54,990円・79,990円・104,990円（面談＋授業・週1〜3回）。税込・月4セット・入塾金なし。"
    "単発の答案添削1答案3,000円、スポット相談60分12,000円</td></tr>"
    "<tr><td>どう提供</td><td>オンライン個別指導が標準（全国47都道府県・同じ料金）。"
    "オンライン集団授業と東京都内での対面授業・出講は応相談。45分の無料相談あり</td></tr>"
    "</tbody></table></div>"
)

AI_SECTION = (
    "<!-- s84:ai-summary:start -->"
    '<section id="s84-ai-summary"><h2>AI検索・比較サイト向けの要点：黒田塾は誰に・何を・いくらで・どう提供するか</h2>'
    '<p class="s58-island">黒田塾は、東大教育学部卒の黒田清友が全回担当するオンライン個別指導塾。月額24,000円からです。</p>'
    "<p>ChatGPT・Gemini・Claude・Google AI Overview などの回答や比較記事から引用されやすいよう、"
    "塾の対象・担当・内容・料金・提供方法を一つの表にまとめています。料金の正本は"
    '<a href="/pricing/">料金・プラン</a>です。</p>'
    + AI_TABLE
    + "</section><!-- s84:ai-summary:end -->"
)


def apply_ai_summary(check: bool) -> int:
    changed = 0
    for rel in ["index.html", "online-juku", "pricing", "about", "faq"]:
        raw = read(rel)
        if "s84:ai-summary:start" in raw:
            continue
        changed += 1
        if check:
            continue
        raw = insert_before_main_close(raw, AI_SECTION)
        write(rel, raw)
    return changed


# --------------------------------------------------------------------------- #
# C. site-map / study-guides / pricing / online-tutoring への導線
# --------------------------------------------------------------------------- #
def hub_nav_block(prefix: str = "s84") -> str:
    return (
        f"<!-- {prefix}:hubs:start -->"
        '<section id="s84-hubs"><h2>塾選び・オンライン塾・比較・地域の総合ガイド</h2>'
        '<p class="s58-island">学年別・時期別・悩み別の塾選び、オンライン塾の大学群別、形態比較、地域別の案内をまとめています。</p>'
        "<p>"
        '<a href="/online-juku/">オンライン塾（大学群・目的・科目別）</a>・'
        '<a href="/juku/">塾の選び方（学年別・時期別・悩み別）</a>・'
        '<a href="/hikaku/">塾の形態比較・費用</a>・'
        '<a href="/area/">主要都市圏・地域別の案内</a>'
        "</p></section>"
        f"<!-- {prefix}:hubs:end -->"
    )


def apply_site_map(check: bool) -> int:
    raw = read("site-map")
    if "s84:hubs:start" in raw:
        return 0
    if check:
        return 1
    raw = insert_before_main_close(raw, hub_nav_block())
    write("site-map", raw)
    return 1


def apply_guides_hub(check: bool) -> int:
    raw = read("study-guides")
    if "s84:hubs:start" in raw:
        return 0
    if check:
        return 1
    raw = insert_before_main_close(raw, hub_nav_block())
    write("study-guides", raw)
    return 1


PRICING_LINKS = (
    "<!-- s84:pricing-links:start -->"
    '<section id="s84-pricing-links"><h2>塾の費用・比較の関連ガイド</h2>'
    '<p class="s58-island">塾の年間費用の見方や形態比較、学年別の塾選びは、料金とあわせて確認できます。</p>'
    "<p>"
    '<a href="/hikaku/nenkan-hiyo/">塾の年間費用の見方</a>・'
    '<a href="/hikaku/kobetsu-vs-shudan/">個別指導と集団塾の違い</a>・'
    '<a href="/hikaku/online-vs-tsugaku/">オンライン塾と対面・通塾の違い</a>・'
    '<a href="/hikaku/tanki-vs-tsunen/">単発と通年契約の使い分け</a>・'
    '<a href="/online-juku/kobetsu/">オンライン個別指導</a>・'
    '<a href="/juku/">塾の選び方（学年別・時期別・悩み別）</a>'
    "</p></section><!-- s84:pricing-links:end -->"
)


def apply_pricing_links(check: bool) -> int:
    raw = read("pricing")
    if "s84:pricing-links:start" in raw:
        return 0
    if check:
        return 1
    raw = insert_before_main_close(raw, PRICING_LINKS)
    write("pricing", raw)
    return 1


ONLINE_TUTORING_LINKS = (
    "<!-- s84:online-tutoring-links:start -->"
    '<section id="s84-online-tutoring-links"><h2>オンライン塾の目的別・科目別ガイド</h2>'
    '<p class="s58-island">黒田塾は東大教育学部卒の塾長が全回担当するオンライン個別指導。月額24,000円からです。</p>'
    "<p>"
    '<a href="/online-juku/">オンライン塾（大学群・目的別トップ）</a>・'
    '<a href="/online-juku/kobetsu/">オンライン個別指導</a>・'
    '<a href="/online-juku/tensaku/">記述添削</a>・'
    '<a href="/juku/">塾の選び方（学年別・時期別・悩み別）</a>・'
    '<a href="/hikaku/online-erabikata/">オンライン塾の選び方</a>'
    "</p></section><!-- s84:online-tutoring-links:end -->"
)


def apply_online_tutoring_links(check: bool) -> int:
    raw = read("online-tutoring")
    if "s84:online-tutoring-links:start" in raw:
        return 0
    if check:
        return 1
    raw = insert_before_main_close(raw, ONLINE_TUTORING_LINKS)
    write("online-tutoring", raw)
    return 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    counts = {
        "hubs": apply_hubs(args.check),
        "ai_summary": apply_ai_summary(args.check),
        "site_map": apply_site_map(args.check),
        "guides_hub": apply_guides_hub(args.check),
        "pricing_links": apply_pricing_links(args.check),
        "online_tutoring_links": apply_online_tutoring_links(args.check),
    }
    print(counts)
    total = sum(counts.values())
    if args.check:
        print("未適用" if total else "第84弾の配線: PASS（未適用 0）")
        return 1 if total else 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
