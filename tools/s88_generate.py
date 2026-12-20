#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第88弾: 検索網羅＋64ページ（宅浪・一浪／中高一貫校生／推薦書類・面接／共通テスト分野別／
オンライン塾の体験・無料相談・転塾）と AI検索向けQ&Aの生成。

    python3 tools/s88_generate.py            # 生成
    python3 tools/s88_generate.py --check    # 未適用の確認だけ（exit 1）

内訳:
  A. /takkyo/        13ページ（宅浪・一浪の科目別・時期別戦略）
  B. /chuko/         13ページ（中高一貫校生 中3・高1・高2の東大・早慶・MARCH早期対策）
  C. /suisen-taisaku/ 13ページ（指定校・公募・総合型の書類と面接）
  D. /kyotsu-taisaku/ 12ページ（共通テスト 情報I・地歴公民・国語・文系数学の分野別）
  E. /tenshu/        13ページ（オンライン塾の体験授業・無料相談・転塾）

s81_common 規約（Answer Island 40〜60字・FAQPage 同期・中盤LINEカード・Article/Speakable）に準拠。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import s81_common as C  # noqa: E402
import s84_generate as G  # noqa: E402

import s88_data_a  # noqa: E402
import s88_data_b  # noqa: E402

SITE = C.SITE
NG_WORDS = ("究進塾", "東大伴走", "SHIOK", "ゴウカライズ")


def isl(text: str) -> str:
    """Answer Island（40〜60字）に調整する。ik を含むと長すぎる場合は「」の句を外して短くする。"""
    t = re.sub(r"\s+", "", text)
    n = len(C.strip_tags(t))
    if 40 <= n <= 60:
        return t
    t2 = re.sub(r"「[^」]+」", "", t)
    t2 = t2.replace("では、を", "では").replace("は、を", "は").replace("、を", "を")
    n2 = len(C.strip_tags(t2))
    if 40 <= n2 <= 60:
        return t2
    for cand in (t, t2):
        try:
            return G.island_fix(cand)
        except SystemExit:
            continue
    base = t2
    while len(C.strip_tags(base)) > 60 and len(base) > 1:
        base = base[:-1]
    while len(C.strip_tags(base)) < 40:
        base = base + "確認してください。"
    return base


CLUSTER_CFG = {
    "takkyo": {
        "hub": "/takkyo/", "hub_label": "宅浪・一浪の塾", "char": "の勉強",
        "hub_link": ("/takkyo/", "宅浪・一浪の塾（時期別・科目別）"),
        "anchors": [("/online-juku/ronin/", "浪人 オンライン塾"), ("/study-coaching/", "学習コーチング")],
    },
    "chuko": {
        "hub": "/chuko/", "hub_label": "中高一貫校生の大学受験", "char": "の対策",
        "hub_link": ("/chuko/", "中高一貫校生の大学受験（学年別）"),
        "anchors": [("/online-juku/osusume/", "大学受験 オンライン塾 おすすめ"), ("/online-juku/todai/", "東大 塾")],
    },
    "suisen": {
        "hub": "/suisen-taisaku/", "hub_label": "推薦入試の塾（書類・面接）", "char": "の対策",
        "hub_link": ("/suisen-taisaku/", "推薦入試の塾（指定校・公募・総合型）"),
        "anchors": [("/specialty/suisen/", "推薦入試 塾"), ("/specialty/sogogata/", "総合型選抜の塾")],
    },
    "kyotsu": {
        "hub": "/kyotsu-taisaku/", "hub_label": "共通テスト分野別対策", "char": "の対策",
        "hub_link": ("/kyotsu-taisaku/", "共通テスト分野別対策（情報I・地歴公民・国語・文系数学）"),
        "anchors": [("/specialty/kyotsu-test/", "共通テスト 塾"), ("/kyotsu/", "共通テスト科目別の対策")],
    },
    "tenshu": {
        "hub": "/tenshu/", "hub_label": "オンライン塾の体験・無料相談・転塾", "char": "の進め方",
        "hub_link": ("/tenshu/", "オンライン塾の体験・無料相談・転塾"),
        "anchors": [("/online-juku/osusume/", "大学受験 オンライン塾 おすすめ"), ("/pricing/", "料金・プラン")],
    },
}

CLUSTERS = [
    ("takkyo", s88_data_a.TAKKYO, "宅浪・一浪"),
    ("chuko", s88_data_a.CHUKO, "中高一貫校生"),
    ("suisen", s88_data_b.SUISEN, "推薦入試"),
    ("kyotsu", s88_data_b.KYOTSU, "共通テスト分野別"),
    ("tenshu", s88_data_b.TENSHU, "オンライン塾の体験・無料相談"),
]


def path_of(key: str, rec: dict) -> str:
    hub = CLUSTER_CFG[key]["hub"]
    return hub if rec["slug"] == "" else f"{hub}{rec['slug']}/"


def sibling_links(key: str, records: list[dict], i: int, n: int = 3) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    for step in range(1, n + 1):
        r = records[(i + step) % len(records)]
        out.append((path_of(key, r), r["title"].split("｜")[0]))
    return out


def cite_html(name: str, ik: str, rec: dict) -> str:
    items = [
        ("definition", f"定義：{name}の要点は、「{ik}」の観点で整理する。"),
        ("data", "データ：月額24,000円（面談のみ）／30,000円（授業のみ・週1回）／"
                 "54,990円〜104,990円（面談＋授業・週1〜3回）。税込・月4セット・入塾金なし。"
                 "単発添削1答案3,000円、スポット相談60分12,000円、体験授業60分3,000円、無料相談45分0円。"),
        ("procedure", f"手順：{rec['steps'][0][0]} → {rec['steps'][1][0]} → {rec['steps'][2][0]}。"),
        ("comparison", f"比較：{rec['points'][0][0]}。{rec['points'][1][0]}。"),
        ("claim", "主張：東京大学文科二類に入学し教育学部を2026年3月に卒業した黒田清友が、"
                  "面談・授業・答案添削を全回一人で担当する。"),
    ]
    cite = "".join(f'<li data-cite="{k}">{C.esc(v)}</li>' for k, v in items)
    return (
        "<!-- s88:cite:start -->"
        '<section id="s88-cite"><h2>このページの要点（引用・出典ラベル）</h2>'
        f'<p class="s58-island">{C.esc(isl(f"{name}の要点は、「{ik}」と料金・進め方の3つにまとめられます。"))}</p>'
        '<ul class="s84-cite-list">' + cite + "</ul></section><!-- s88:cite:end -->"
    )


def build_spec(key: str, rec: dict, siblings: list[tuple[str, str]]) -> dict:
    cfg = CLUSTER_CFG[key]
    name, ik = rec["name"], rec["ik"]
    path = path_of(key, rec)
    is_hub = rec["slug"] == ""
    sections = [
        {
            "h2": f"{name}で最初に決めること",
            "island": isl(f"{name}では、「{ik}」を最初に決めると進め方が定まります。"),
            "paras": [rec["intro"], rec["lead"]],
        },
        {
            "h2": f"{name}の確認点",
            "island": isl(f"{name}では、「{ik}」を先に確認すると失敗を避けられます。"),
            "paras": [
                "塾や教材を比べるときは、授業の形式より「どこまで任せるか」で見ます。次の3点を、無料相談や体験授業で確かめてください。",
            ],
            "h3": list(rec["points"]),
        },
        {
            "h2": f"{name}の進め方の順番",
            "island": isl(f"{name}は、「{ik}」の順番で固めるのが基本になります。"),
            "paras": [
                f"{name}は、いきなり量を増やすのではなく、確認する順番を決めてから進めます。"
                "次の3つを週の計画に置いてください。",
            ],
            "h3": list(rec["steps"]),
            "table": {"caption": rec["table"][0], "head": rec["table"][1], "rows": rec["table"][2]},
        },
        {
            "h2": f"黒田塾で{name}を相談するときの進め方",
            "island": isl(f"黒田塾では{name}向けに、「{ik}」を軸にした計画と答案添削を一人で担当します。"),
            "paras": [
                "黒田塾は、東京大学文科二類に入学し、2026年3月に東京大学教育学部を卒業した黒田清友が"
                "全回を一人で担当するオンライン個別指導塾です。指導実績は累計50人以上、合格実績は"
                "東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・南山中学・医学部・外国語大学などがあります"
                "（合格を保証するものではありません）。",
                "指導は、45分の無料相談 → 体験授業（60分3,000円）→ 継続受講の流れです。"
                "授業はビデオ通話で行い、答案は撮影して共有して添削します。通話が難しい時期はテキストでも進められます。",
                f"学習計画・面談・答案添削を同じ担当者が見るため、{name}の科目配分と進み具合を週単位で調整できます。",
            ],
            "bullets": [
                "東京大学文科二類に入学し、2026年3月に東京大学教育学部を卒業",
                "指導実績は累計50人以上。合格実績は東大・早慶・MARCH・南山中学・医学部・外国語大学など",
                "教室を持たない完全オンラインで、全国47都道府県から受講できる",
                "無理な勧誘はしません。相談だけでも歓迎、公式LINEには原則24時間以内に返信",
            ],
        },
        {
            "h2": f"{name}でよくあるつまずきと直し方",
            "island": isl(f"{name}の勉強では、「{ik}」を確認しないと同じ失点が続きやすくなります。"),
            "paras": [
                "うまく進まないときは、勉強量を増やす前に、失点の理由と計画のずれを確認します。"
                "次の3つに当てはまる場合は、週の計画を組み直します。",
            ],
            "h3": list(rec["pitfalls"]),
        },
    ]
    sections += G.common_end_sections(rec, key)
    # 見出しを「〜の塾の料金」から自然な表現へ（内容は共通のまま）
    for sec in sections[len(sections) - 2:]:
        sec["h2"] = sec["h2"].replace(f"{name}の塾の料金と45分の無料相談", f"{name}の相談と料金（45分の無料相談）")
        sec["h2"] = sec["h2"].replace(f"{name}の塾を選ぶときの確認事項", f"{name}の前に確認しておくこと")
        sec["h2"] = sec["h2"].replace(f"{name}の塾を選ぶ前に、", f"{name}の前に、")

    faq = G.common_faq(rec)
    related: list[tuple[str, str]] = list(rec["related"])
    related += siblings
    if not is_hub:
        related.append(cfg["hub_link"])
    else:
        related.append((cfg["hub"], cfg["hub_label"]))
    related += list(cfg["anchors"])
    related.append(("/pricing/", "料金・プラン"))
    # 重複を除く
    seen: set[str] = set()
    rel: list[tuple[str, str]] = []
    for href, label in related:
        if href in seen:
            continue
        seen.add(href)
        rel.append((href, label))

    if is_hub:
        crumbs = [("黒田塾", "/"), (cfg["hub_label"], cfg["hub"])]
    else:
        crumbs = [("黒田塾", "/"), (cfg["hub_label"], cfg["hub"]),
                  (rec["title"].split("｜")[0], path)]

    return {
        "path": path,
        "title": rec["title"],
        "description": rec["desc"],
        "h1": rec["h1"],
        "intro": rec["intro"],
        "summary": G.common_summary(rec),
        "sections": sections,
        "faq": faq,
        "after_faq": cite_html(name, ik, rec),
        "cta_h2": f"{name}を、現在地から組み直す。",
        "cta_text": "45分の無料相談（オンライン）で、学年・志望校・いまの成績と次の7日を整理します。"
                    "相談だけでも歓迎で、無理な勧誘はしません。公式LINEには原則24時間以内に返信します。",
        "related": rel,
        "crumbs": crumbs,
        "og_image": rec.get("og_image", "/og/university-exam.png"),
        "keywords": rec.get("keywords", ""),
    }


def validate(rec: dict, spec: dict, problems: list[str]) -> None:
    G.validate(rec, spec, problems)
    blob = " ".join([spec["title"], spec["description"], spec["h1"], spec["intro"],
                     *spec["summary"],
                     *[p for s in spec["sections"] for p in s.get("paras", []) + s.get("after", [])],
                     *[x for s in spec["sections"] for pair in s.get("h3", []) for x in pair],
                     *[b for s in spec["sections"] for b in s.get("bullets", [])],
                     *[a for _q, a in spec["faq"]]])
    for ng in NG_WORDS:
        if ng in blob:
            problems.append(f"{spec['path']}: 禁止語 {ng}")
    rec_blob = " ".join(
        [rec.get("title", ""), rec.get("desc", ""), rec.get("h1", ""), rec.get("intro", ""), rec.get("lead", "")]
        + [x for pair in rec.get("points", []) + rec.get("steps", []) + rec.get("pitfalls", []) for x in pair]
        + [q + a for q, a in rec.get("faq", [])]
    )
    if "医学部" in rec_blob and "二次試験の理科は除きます" not in rec_blob:
        problems.append(f"{spec['path']}: 医学部の対策に触れるが『二次試験の理科は除きます』がない")


# AI検索（ChatGPT・Gemini・Perplexity・Google AI概要）で聞かれやすい自然な質問
NATURAL_QA = [
    ("宅浪の1年計画はどう立てばいい？",
     "春（3〜6月）に基礎を固め、夏（7〜8月）に演習、秋（9〜11月）に共通テストと二次・私大の配分を決め、"
     "冬（12〜1月）に直前期を迎える順番が目安です。第88弾で宅浪・一浪の時期別・科目別ガイドを公開しています。",
     "/takkyo/"),
    ("中高一貫校生はいつから大学受験の勉強を始めればいい？",
     "中3から学校の授業と並行して英語・数学の先取りを始め、高1で土台、高2で演習、高3で過去問という順番が目安です。"
     "学年別の目安は /chuko/ にまとめています。",
     "/chuko/"),
    ("指定校推薦の校内選考は何を見られますか？",
     "学校によって異なりますが、評定平均、出席状況、志望理由、面接、校内の推薦基準などが確認されます。"
     "基準と選考方法は担任の先生に確認し、志望理由書の準備を早めに始めます。",
     "/suisen-taisaku/shiteikou-kounai/"),
    ("総合型選抜の志望理由書はどう書けばいい？",
     "結論（学びたいこと）→経験→大学で学ぶこと→将来像の順に構成を決め、下書きを書いて添削を受けます。"
     "字数・様式は募集要項で確認し、黒田塾の単発添削は1答案3,000円からです。",
     "/suisen-taisaku/sogogata-shibou/"),
    ("共通テストの情報Iはどう対策すればいい？",
     "プログラミング・データ分析・ネットワーク・情報デザインの分野ごとに、用語と手順を確認します。"
     "共通テスト情報Iは60分100点で、過去問で出題形式と時間配分に慣れます。",
     "/kyotsu-taisaku/"),
    ("塾を転塾するタイミングはいつがいい？",
     "学期の変わり目や定期テストの後、月の区切りの前が転塾しやすい時期です。"
     "成績・相性・負担の3つのサインで見直し、現在の塾の退塾規程と引き落としの日を確認してから決めます。",
     "/tenshu/tenshu-timing/"),
    ("オンライン塾の無料相談では何を聞けばいい？",
     "料金・回数・対象科目・授業の進め方、答案添削の有無、質問の方法、解約の条件を確認します。"
     "黒田塾の無料相談は45分・オンラインで、相談だけでも歓迎です。",
     "/tenshu/muryou-soudan/"),
    ("オンライン塾の体験授業の料金はいくら？",
     "塾によって異なります。黒田塾は45分の無料相談が無料、体験授業は60分3,000円（税込）、単発の答案添削は1答案3,000円（税込）です。",
     "/tenshu/jugyo-ryoukin/"),
]


def facts_manifest(specs: list[dict]) -> list[dict]:
    items: list[dict] = []
    for spec in specs:
        q, a = spec["faq"][0]
        items.append({"question": q, "answer": a, "source": SITE + spec["path"]})
    for q, a, path in NATURAL_QA:
        items.append({"question": q, "answer": a, "source": SITE + path})
    seen: set[str] = set()
    out: list[dict] = []
    for it in items:
        if it["question"] in seen:
            continue
        seen.add(it["question"])
        out.append(it)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    problems: list[str] = []
    specs: list[dict] = []
    seen_titles: set[str] = set()
    seen_descs: set[str] = set()
    seen_paths: set[str] = set()
    for key, records, _label in CLUSTERS:
        for i, rec in enumerate(records):
            sibs = sibling_links(key, records, i, 3) if len(records) > 1 else []
            spec = build_spec(key, rec, sibs)
            validate(rec, spec, problems)
            if spec["title"] in seen_titles:
                problems.append(f"{spec['path']}: title 重複")
            seen_titles.add(spec["title"])
            if spec["description"] in seen_descs:
                problems.append(f"{spec['path']}: desc 重複")
            seen_descs.add(spec["description"])
            if spec["path"] in seen_paths:
                problems.append(f"{spec['path']}: path 重複")
            seen_paths.add(spec["path"])
            specs.append(spec)

    if problems:
        print("\n".join(problems[:200]))
        print(f"問題 {len(problems)}件")
        return 1

    manifest = facts_manifest(specs)
    manifest_path = ROOT / "tools" / "s88_facts_qa.json"
    manifest_text = json.dumps(manifest, ensure_ascii=False, indent=1) + "\n"

    if args.check:
        notapplied = []
        for spec in specs:
            p = ROOT / "public" / spec["path"].strip("/") / "index.html"
            if not p.is_file():
                notapplied.append(f"{spec['path']}: ページがない")
                continue
            if p.read_text(encoding="utf-8") != C.build_page(spec):
                notapplied.append(f"{spec['path']}: 未適用")
        if not manifest_path.is_file() or manifest_path.read_text(encoding="utf-8") != manifest_text:
            notapplied.append("tools/s88_facts_qa.json: 未更新")
        if notapplied:
            print("\n".join(notapplied[:60]))
            print(f"未適用 {len(notapplied)}件")
            return 1
        print(f"第88弾の新設ページ: PASS（{len(specs)}ページ・未適用 0）")
        return 0

    for spec in specs:
        target = ROOT / "public" / spec["path"].strip("/") / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(C.build_page(spec), encoding="utf-8")
    manifest_path.write_text(manifest_text, encoding="utf-8")
    print(f"生成: 第88弾 {len(specs)}ページ")
    for key, records, _label in CLUSTERS:
        print(f"  {key}: {len(records)}ページ")
    print(f"  facts_qa 追記: {len(manifest)}問")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
