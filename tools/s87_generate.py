#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第87弾: 検索網羅＋55ページ（英検利用・共通テスト利用・学部系統別 小論文/志望理由書/面接・
高3夏秋冬スタート・地方からオンライン難関大）と AI検索向けQ&Aの生成。

    python3 tools/s87_generate.py            # 生成
    python3 tools/s87_generate.py --check    # 未適用の確認だけ（exit 1）

内訳:
  A. /eiken-riyou/ 16ページ（ハブ＋早慶・MARCH・関関同立・上智・東京理科・日東駒専＋準1級と2級）
  B. /kyotsu-riyou/ 12ページ（ハブ＋早慶・上智・MARCH・関関同立・日東駒専）
  C. /shoronbun-gakubu/ 11ページ（ハブ＋10学部系統の小論文・志望理由書・面接）
  D. /daigaku-juken/ 8ページ（高3の夏・秋・冬スタートの戦略）
  E. /chiho-juku/ 8ページ（地方から東大・京大・早慶・国公立・MARCH・医学部・離島・進学校）

s81_common 規約（Answer Island 40〜60字・FAQPage 同期・中盤LINEカード・
Article/BreadcrumbList/Speakable）に準拠。大学の配点・要件の数値は書かず、
最新年度の学生募集要項で確認する前提とする。
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import s81_common as C  # noqa: E402
import s84_generate as G  # noqa: E402

import s87_data_eiken  # noqa: E402
import s87_data_kyotsu  # noqa: E402
import s87_data_shogon  # noqa: E402
import s87_data_kou3  # noqa: E402
import s87_data_chiho  # noqa: E402

SITE = C.SITE
NG_WORDS = ("究進塾", "東大伴走", "SHIOK", "ゴウカライズ")


def _hub_crumbs(label: str, hub: str, rec: dict):
    if rec["slug"] == "":
        return [("黒田塾", "/"), (label, hub)]
    return [("黒田塾", "/"), (label, hub), (rec["title"].split("｜")[0], rec["path"])]


def build_eiken(rec: dict, siblings):
    spec = G.build_online(rec, siblings)
    spec["crumbs"] = _hub_crumbs("英検利用入試の塾", "/eiken-riyou/", rec)
    extra = [("/eiken-riyou/", "英検利用入試の塾（早慶・GMARCH・関関同立）")] if rec["slug"] else []
    spec["related"] = list(rec["related"]) + (siblings if rec["slug"] else []) + extra + [
        ("/online-juku/sokei/", "早慶 塾"),
        ("/specialty/suisen/", "推薦入試 塾"),
        ("/pricing/", "料金・プラン"),
    ]
    return spec


def build_kyotsu(rec: dict, siblings):
    spec = G.build_online(rec, siblings)
    spec["crumbs"] = _hub_crumbs("共通テスト利用入試の塾", "/kyotsu-riyou/", rec)
    extra = [("/kyotsu-riyou/", "共通テスト利用入試の塾（私大併願の設計）")] if rec["slug"] else []
    spec["related"] = list(rec["related"]) + (siblings if rec["slug"] else []) + extra + [
        ("/specialty/kyotsu-test/", "共通テスト 塾"),
        ("/daigaku-juken/", "大学受験 塾"),
        ("/specialty/march/", "MARCH 塾"),
        ("/pricing/", "料金・プラン"),
    ]
    return spec


def build_shogon(rec: dict, siblings):
    spec = G.build_online(rec, siblings)
    spec["crumbs"] = _hub_crumbs("小論文・志望理由書・面接 学部系統別", "/shoronbun-gakubu/", rec)
    extra = [("/shoronbun-gakubu/", "小論文・志望理由書・面接 学部系統別（10学部）")] if rec["slug"] else []
    spec["related"] = list(rec["related"]) + (siblings if rec["slug"] else []) + extra + [
        ("/specialty/suisen/", "推薦入試 塾"),
        ("/daigaku-juken/", "大学受験 塾"),
        ("/pricing/", "料金・プラン"),
    ]
    return spec


def build_kou3(rec: dict, siblings):
    spec = G.build_juku(rec, siblings)
    spec["crumbs"] = _hub_crumbs("大学受験の塾", "/daigaku-juken/", rec)
    spec["related"] = list(rec["related"]) + siblings + [
        ("/daigaku-juken/", "大学受験 塾（塾選びと料金）"),
        ("/online-juku/osusume/", "大学受験 オンライン塾 おすすめ"),
        ("/specialty/kyotsu-test/", "共通テスト 塾"),
        ("/pricing/", "料金・プラン"),
    ]
    return spec


def build_chiho(rec: dict, siblings):
    spec = G.build_online(rec, siblings)
    spec["crumbs"] = _hub_crumbs("近くに塾がない方のオンライン塾", "/chiho-juku/", rec)
    spec["related"] = list(rec["related"]) + siblings + [
        ("/chiho-juku/", "近くに塾がない方のオンライン塾"),
        ("/online-juku/osusume/", "大学受験 オンライン塾 おすすめ"),
        ("/online-juku/todai/", "東大 塾"),
        ("/online-juku/sokei/", "早慶 塾"),
        ("/daigaku-juken/", "大学受験 塾"),
        ("/area/", "対応エリア・全国47都道府県"),
        ("/pricing/", "料金・プラン"),
    ]
    return spec


def categories():
    return [
        ("eiken", s87_data_eiken.RECORDS, build_eiken),
        ("kyotsu", s87_data_kyotsu.RECORDS, build_kyotsu),
        ("shogon", s87_data_shogon.RECORDS, build_shogon),
        ("kou3", s87_data_kou3.RECORDS, build_kou3),
        ("chiho", s87_data_chiho.RECORDS, build_chiho),
    ]


# AI検索（ChatGPT・Gemini・Perplexity・Google AI概要）で聞かれやすい自然な質問。
# 回答はサイト本文・公開料金・確認済み事実・公式情報だけを使い、新しい数値は作らない。
NATURAL_QA = [
    ("英検利用入試とは？仕組みを教えて",
     "英検などの英語外部検定の級やスコアを、大学入試の出願資格・得点換算・加点として使う方式です。"
     "大学・学部・方式ごとに扱いが異なり、必要級・CSEスコア・取得時期は学生募集要項で確認します。"
     "英検の一次試験の合格基準CSEスコアは2級1520、準1級1792です（日本英語検定協会）。",
     "/eiken-riyou/"),
    ("英検準1級はいつまでに取ればいい？",
     "出願の締切と、英検の合格発表・証明書発行の時期から逆算します。英検は年3回（第1回5月下旬〜7月中旬、"
     "第2回9月下旬〜11月下旬、第3回翌年1月中旬〜3月上旬）実施されるので、志望校の要件を確認したら"
     "間に合う回を1つに決めて準備します。",
     "/eiken-riyou/jun1kyu-2kyu/"),
    ("英検利用入試に向けて塾では何を教えてもらえますか？",
     "黒田塾では、志望校の募集要項の要件整理から、英検の受検回の逆算、大学英語の過去問・英作文・リスニングまで、"
     "東大教育学部卒の黒田清友が同じ担当で見ます。月額24,000円（面談のみ）から・入塾金なし、45分の無料相談があります。",
     "/eiken-riyou/"),
    ("共通テスト利用入試とは？私立大の併願はどう組む？",
     "私立大で共通テストの成績によって合否を判定する方式です。出願資格・必要教科・科目・配点・併願条件は"
     "大学・学部・方式ごとに異なるため、学生募集要項で確認してから、第一志望・実力相応・安全校のバランスで"
     "出願校を並べます。",
     "/kyotsu-riyou/"),
    ("共通テスト利用入試と一般選抜はどちらが有利？",
     "有利不利ではなく、必要教科・科目と配点、併願の条件で決めます。共通テストの得点と二次の得点の比率を見て、"
     "募集要項から出願校を選びます。地歴・公民・理科の選択条件は要項で確認してください。",
     "/kyotsu-riyou/"),
    ("経済学部の小論文は何を書けばいい？",
     "経済学部の小論文は、働き方・物価・環境などの論点を、原因→影響→対策の順に、資料や数字を根拠にして書きます。"
     "志望校の過去問で出題テーマを確認し、書いた答案は添削で直します。黒田塾の単発添削は1答案3,000円からです。",
     "/shoronbun-gakubu/keizai/"),
    ("法学部の志望理由書はどう書く？",
     "法学部の志望理由書は、ニュースや判例で考えた経験から、法学部で学びたい法的な問いと将来の目標を結び付けて書きます。"
     "小論文は賛成・反対の両方の理由を書いてから自分の立場を決めると、論証が強くなります。",
     "/shoronbun-gakubu/hogaku/"),
    ("医学部の面接で聞かれることは？",
     "志望動機、医療ニュースへの考え、高校で力を入れたこと、将来の目標などが聞かれます。"
     "黒田塾では医学部の小論文・面接・志望理由書・英語・数学・国語・共通テスト等に対応します。ただし、二次試験の理科は除きます。",
     "/shoronbun-gakubu/igakubu/"),
    ("高3の秋から共通テスト対策を始めても間に合う？",
     "配点と時間配分を確認し、過去問を回す回数を決めれば、秋からでも間に合う余地があります。"
     "新しい教材は増やさず、年度ごとの過去問と解き直しを中心にします。共通テストは国語90分200点、"
     "英語はリーディング80分100点＋リスニング60分（解答30分）100点です。",
     "/daigaku-juken/kou3-aki-kyotsu/"),
    ("高3の秋から志望校を下げるべき？",
     "判定だけで決めず、志望校の配点と失点の内訳を見てから判断します。配点の高い科目で失点の原因が"
     "はっきりしている場合は、志望校を保つ選択肢があります。黒田塾では45分の無料相談で立て直しの順番を整理します。",
     "/daigaku-juken/kou3-aki-ketsui/"),
    ("地方から東大を目指すことはできますか？",
     "できます。東京大学の入学者選抜要項と過去問を揃え、答案添削をオンラインで受ければ、必要な対策は進められます。"
     "東大の令和9年度一般選抜は共通テスト110点＋第2次学力試験440点の550点満点です。黒田塾は全国47都道府県から受講できます。",
     "/chiho-juku/todai-online/"),
    ("離島に住んでいてもオンライン塾は使えますか？",
     "使えます。黒田塾は教室を持たないオンライン個別指導で、全国47都道府県から受講できます。"
     "授業はビデオ通話で行い、答案は撮影して共有し、添削は文章で返します。45分の無料相談があります。",
     "/chiho-juku/ritou-online/"),
]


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
    for cat_name, records, builder in categories():
        for i, rec in enumerate(records):
            sibs = G.sibling_links(records, i, 4) if len(records) > 1 else []
            spec = builder(rec, sibs)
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
    manifest_path = ROOT / "tools" / "s87_facts_qa.json"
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
            notapplied.append("tools/s87_facts_qa.json: 未更新")
        if notapplied:
            print("\n".join(notapplied[:60]))
            print(f"未適用 {len(notapplied)}件")
            return 1
        print(f"第87弾の新設ページ: PASS（{len(specs)}ページ・未適用 0）")
        return 0

    for spec in specs:
        target = ROOT / "public" / spec["path"].strip("/") / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(C.build_page(spec), encoding="utf-8")
    manifest_path.write_text(manifest_text, encoding="utf-8")
    print(f"生成: 第87弾 {len(specs)}ページ")
    for cat_name, records, _b in categories():
        print(f"  {cat_name}: {len(records)}ページ")
    print(f"  facts_qa 追記: {len(manifest)}問")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
