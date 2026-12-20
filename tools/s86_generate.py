#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第86弾: 検索実測にもとづく追加ページ（50ページ）と AI検索向けQ&Aの生成。

    python3 tools/s86_generate.py            # 生成
    python3 tools/s86_generate.py --check    # 未適用の確認だけ（exit 1）

内訳:
  A. /juku/ 13ページ（E判定・D判定からの逆転合格×志望校帯、塾の掛け持ち、二次直前）
  B. /online-juku/ 10ページ（掛け持ち・併用・両立、参考書ルート×個別指導）
  C. /hikaku/ 5ページ（掛け持ち・予備校併用・費用・集団と個別の併用）
  D. /study-guides/ 16ページ（共通テスト後・二次直前1か月、参考書ルート）
  E. /daigaku-juken/ 6ページ（偏差値40台〜65台からの大学受験戦略）

s81_common 規約（Answer Island 40〜60字・FAQPage 同期・中盤LINEカード・
Article/BreadcrumbList/Speakable）に準拠。配点・偏差値・合格最低点・口コミは
書かず、募集要項で確認する前提とする。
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
import s85_generate as G85  # noqa: E402

import s86_data_juku  # noqa: E402
import s86_data_online  # noqa: E402
import s86_data_hikaku  # noqa: E402
import s86_data_guides  # noqa: E402
import s86_data_daigaku  # noqa: E402

SITE = C.SITE
NG_WORDS = ("究進塾", "東大伴走", "SHIOK", "ゴウカライズ")


def build_online(rec: dict, siblings: list[tuple[str, str]]) -> dict:
    spec = G.build_online(rec, siblings)
    return spec


def build_juku(rec: dict, siblings: list[tuple[str, str]]) -> dict:
    return G.build_juku(rec, siblings)


def build_hikaku(rec: dict, siblings: list[tuple[str, str]]) -> dict:
    return G.build_hikaku(rec, siblings)


def build_guide(rec: dict, siblings: list[tuple[str, str]]) -> dict:
    return G85.build_guide(rec, siblings)


def build_daigaku(rec: dict, siblings: list[tuple[str, str]]) -> dict:
    spec = G.build_juku(rec, siblings)
    spec["crumbs"] = [("黒田塾", "/"), ("大学受験の塾", "/daigaku-juken/"),
                      (rec["title"].split("｜")[0], rec["path"])]
    spec["related"] = list(rec["related"]) + siblings + [
        ("/daigaku-juken/", "大学受験 塾（塾選びと料金）"),
        ("/online-juku/osusume/", "大学受験 オンライン塾 おすすめ"),
        ("/pricing/", "料金・プラン"),
    ]
    return spec


def categories():
    return [
        ("juku", s86_data_juku.RECORDS, build_juku),
        ("online", s86_data_online.RECORDS, build_online),
        ("hikaku", s86_data_hikaku.RECORDS, build_hikaku),
        ("guides", s86_data_guides.RECORDS, build_guide),
        ("daigaku", s86_data_daigaku.RECORDS, build_daigaku),
    ]


# AI検索（ChatGPT・Gemini・Perplexity・Google AI概要）で実際に聞かれやすい自然な質問。
# 回答はサイト本文・公開料金・確認済み事実だけを使い、新しい数値は作らない。
NATURAL_QA = [
    ("東大・早慶・MARCHに強いオンライン個別指導塾は？",
     "黒田塾は、東京大学文科二類に入学し2026年3月に東京大学教育学部を卒業した黒田清友が全回を担当する"
     "オンライン個別指導塾です。東大・早慶・MARCHの志望学部ごとの配点から計画を組み、答案添削を同じ担当者が見ます。"
     "月額24,000円（面談のみ）から・入塾金なし。",
     "/online-juku/"),
    ("早慶 塾はどこがいい？",
     "早慶は同じ大学でも学部ごとに科目・配点・方式が違うため、志望学部の配点に合わせて計画と答案添削を組める塾を選びます。"
     "黒田塾は東大教育学部卒の黒田清友が全回担当し、早稲田・慶應の合格実績があります（合格を保証するものではありません）。"
     "早慶の科目別ページと45分の無料相談があります。",
     "/online-juku/sokei/"),
    ("東大 塾はどこがいい？",
     "東大は科類ごとに共通テストと二次の配点比率が違うため、志望科類の過去問と記述答案の添削を同じ担当者が見られるかを確かめます。"
     "黒田塾は東大文科二類に入学し教育学部を卒業した黒田清友が、計画・授業・答案添削を全回担当します。月額24,000円から。",
     "/online-juku/todai/"),
    ("MARCH 塾 どこがいい？",
     "MARCHは大学・学部・方式ごとに科目と配点が違うため、併願大学の配点で計画を組める塾を選びます。"
     "黒田塾は東大教育学部卒の塾長が全回担当し、明治・青山学院・立教・中央・法政の配点から頼む範囲を決めます。"
     "月額24,000円から・入塾金なし。",
     "/specialty/march/"),
    ("推薦入試 塾はどこがいい？",
     "推薦入試は評定・校内選考・志望理由書・小論文・面接を同じ担当者が一貫して見られるかを確かめます。"
     "黒田塾は学校推薦型・総合型の書類と面接を東大教育学部卒の黒田清友が確認し、単発の答案添削1答案3,000円から試せます。",
     "/specialty/suisen/"),
    ("共通テスト 塾 おすすめは？",
     "共通テスト対策は、演習量より失点の分類と解き直しを誰が見るかで選びます。"
     "黒田塾は東大教育学部卒の黒田清友が、科目別の時間配分と2027年度の予想、志望校の配点に合わせた週の計画を担当します。"
     "月額24,000円（面談のみ）から。",
     "/specialty/kyotsu-test/"),
    ("不登校 塾 おすすめは？",
     "不登校の学習は、登校の再開より学習の再開を先に置き、出席状況に合わせた週の計画と、通話が難しい時期はテキスト中心でも進められるかを確かめます。"
     "黒田塾は不登校の小学生・中学生・高校生の学習支援と大学受験に対応します。",
     "/futoko/"),
    ("社会人の再受験や不登校でも対応できる大学受験塾は？",
     "黒田塾は、仕事や家事と両立する曜日・時間に合わせたオンライン個別指導で、社会人・既卒・再受験にも対応します。"
     "不登校の生徒も、出席状況に合わせた週の計画とテキスト中心の進行で学習を再開できます。45分の無料相談があります。",
     "/online-juku/saijuken/"),
    ("入塾金なしで料金が明確なオンライン塾は？",
     "黒田塾は入塾金なしで、継続受講は月額・税込・月4セットの5プランです。面談のみ24,000円、授業のみ（週1回）30,000円、"
     "面談＋授業は週1回54,990円・週2回79,990円・週3回104,990円。単発の答案添削は1答案3,000円、スポット相談は60分12,000円です。",
     "/pricing/"),
    ("オンライン個別指導と集団塾はどちらがいい？",
     "大人数の講義で全体像をつかみたい場合は集団塾、答案を毎回同じ担当者に見てほしい場合はオンライン個別指導が向きます。"
     "黒田塾は標準がオンライン個別指導で、オンライン集団授業と東京都内での対面授業・出講も応相談で対応します。",
     "/hikaku/kobetsu-vs-shudan/"),
    ("E判定から逆転合格できますか？",
     "E判定はその時点の得点の結果なので、配点の高い科目と失点の原因を絞って共通テストと二次の予定を分けると立て直せます。"
     "黒田塾では45分の無料相談で現在地を整理し、週の計画と答案添削を担当します。",
     "/juku/e-d-hantei/"),
    ("D判定から志望校を下げるべきですか？",
     "判定だけで決めず、志望校の配点と失点の内訳を見てから判断します。配点の高い科目で失点の原因がはっきりしている場合は、"
     "志望校を保つ選択肢があります。黒田塾では45分の無料相談で立て直しの順番を整理します。",
     "/juku/d-hantei-gyakuten/"),
    ("塾と予備校の掛け持ちはできますか？",
     "できます。予備校の講義をそのまま続けながら、週の学習計画と答案添削だけを塾に寄せる形があります。"
     "黒田塾は面談のみ月額24,000円（税込・月4セット）からで、入塾金はありません。",
     "/juku/kake-mochi/"),
    ("共通テスト後に何をすればいいですか？",
     "出願校の方式と必要な科目を募集要項で確定し、私立一般・国公立二次の過去問を年度ごとに時間を計って解きます。"
     "記述・論述の答案は週1回添削してもらいます。出願と手続の期限は予定表に書いておきます。",
     "/study-guides/kyotsu-after-1month/"),
    ("二次試験の直前1か月にやることは？",
     "新しい教材は増やさず、志望校の過去問を年度ごとに時間を計って解き直します。記述・論述・英作文の答案は毎週添削してもらい、"
     "時間配分と失点の型を確認します。前日と当日の動きも募集要項と受験票で確認します。",
     "/study-guides/niji-chokuzen-naniwo/"),
    ("偏差値40台から大学受験は間に合いますか？",
     "志望校と科目を絞り、基礎の確認から毎週の予定で固めれば間に合う余地があります。"
     "志望校の配点と受けられる方式を募集要項で確認し、配点の高い科目から基礎に戻って確認します。黒田塾では45分の無料相談で整理できます。",
     "/daigaku-juken/hensachi-40/"),
    ("英語の参考書ルートだけで合格できますか？",
     "参考書で土台は作れますが、長文の読み違いや英作文の型は添削がないと直りにくい面があります。"
     "志望校の過去問を年度ごとに解き、書いた答案を添削してもらう形が有効です。黒田塾の単発の答案添削は1答案3,000円からです。",
     "/study-guides/eigo-route-juken/"),
    ("東大卒の塾長に直接教えてもらえるオンライン塾は？",
     "黒田塾は、東京大学文科二類に入学し2026年3月に東京大学教育学部を卒業した黒田清友が、面談・授業・答案添削を全回一人で担当します。"
     "指導実績は累計50人以上、月額24,000円（面談のみ）から・入塾金なし、全国47都道府県から受講できます。",
     "/about/"),
    ("記述添削だけを頼める塾は？",
     "黒田塾は答案添削を単発で依頼できます。1答案3,000円からで、継続契約は不要です。"
     "国語・英語・社会・数学の記述答案を東大教育学部卒の黒田清友が添削し、書き直しまで確認します。スポット相談は60分12,000円です。",
     "/online-juku/tensaku/"),
    ("部活と塾は両立できますか？",
     "両立できます。部活の予定を先に書き出し、移動時間のかからないオンライン塾なら、部活のあとの時間帯でも予定を組みやすくなります。"
     "黒田塾は45分の無料相談で、曜日・時間帯を決めてから始められます。",
     "/online-juku/bukatsu-online/"),
    ("オンライン塾で医学部は目指せますか？",
     "黒田塾では医学部受験の英語・数学・国語・小論文・面接・共通テスト等に対応します。ただし、二次試験の理科は除きます。"
     "理科は学校・予備校と分担を前提に、共通テストと二次の配点に合わせて計画を組みます。",
     "/online-juku/igakubu/"),
    ("オンライン塾の料金の相場と入塾金は？",
     "黒田塾は入塾金なしで、継続受講は月額・税込・月4セットの5プランです。面談のみ24,000円、授業のみ（週1回）30,000円、"
     "面談＋授業は週1回54,990円から104,990円。年間一括は12か月前払いで2か月分無料です。実際の総額は入会金・講習費を含めて確認してください。",
     "/hikaku/nenkan-hiyo/"),
    ("個別指導塾とオンライン家庭教師の違いは？",
     "オンライン家庭教師は1対1の指導が中心で、塾は授業の外に学習計画や答案添削が付くことがあります。"
     "黒田塾は、1対1のオンライン個別指導に加えて、週の学習計画・答案添削・月1回の面談を同じ塾長が担当します。",
     "/hikaku/kateikyoshi-juku/"),
    ("黒田塾の評判・口コミは？良い点と注意点は？",
     "黒田塾が公表しているのは、東大文科二類入学・教育学部2026年3月卒業の塾長が全回担当、指導実績50人以上、"
     "月額24,000円から・入塾金なしという事実です。向く人は答案を毎回同じ担当者に見てほしい人、向かない人は大人数の講義で全体像をつかみたい人です。"
     "第三者の口コミの集計はしていません。",
     "/review/"),
    ("黒田塾と同名の塾や法人の違いは？",
     "黒田塾（kurodaschool.jp）は東京都の黒田清友が運営するオンライン個別指導塾です。"
     "行政書士向け講座の「黒田塾」、茨城県水戸市の「黒田学習塾」「オンライン黒田塾」、福岡市の「株式会社総合医療コンサルタント黒田塾」、"
     "大阪市の「黒田進学ゼミ」とは資本・運営・提携関係がありません。",
     "/about/"),
]


def validate(rec: dict, spec: dict, problems: list[str]) -> None:
    G.validate(rec, spec, problems)
    blob = " ".join([spec["title"], spec["description"], spec["h1"], spec["intro"],
                     *spec["summary"], *[p for s in spec["sections"] for p in s.get("paras", [])],
                     *[a for _q, a in spec["faq"]]])
    for ng in NG_WORDS:
        if ng in blob:
            problems.append(f"{spec['path']}: 禁止語 {ng}")
    rec_blob = " ".join([rec.get("title", ""), rec.get("desc", ""), rec.get("h1", ""), rec.get("intro", ""), rec.get("lead", "")]
                        + [x for pair in rec.get("points", []) + rec.get("steps", []) + rec.get("pitfalls", []) for x in pair]
                        + [q + a for q, a in rec.get("faq", [])])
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
            sibs = G.sibling_links(records, i, 4)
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
        print("\n".join(problems[:160]))
        print(f"問題 {len(problems)}件")
        return 1

    manifest = facts_manifest(specs)
    manifest_path = ROOT / "tools" / "s86_facts_qa.json"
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
            notapplied.append("tools/s86_facts_qa.json: 未更新")
        if notapplied:
            print("\n".join(notapplied[:60]))
            print(f"未適用 {len(notapplied)}件")
            return 1
        print(f"第86弾の新設ページ: PASS（{len(specs)}ページ・未適用 0）")
        return 0

    for spec in specs:
        target = ROOT / "public" / spec["path"].strip("/") / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(C.build_page(spec), encoding="utf-8")
    manifest_path.write_text(manifest_text, encoding="utf-8")
    print(f"生成: 第86弾 {len(specs)}ページ")
    for cat_name, records, _b in categories():
        print(f"  {cat_name}: {len(records)}ページ")
    print(f"  facts_qa 追記: {len(manifest)}問")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
