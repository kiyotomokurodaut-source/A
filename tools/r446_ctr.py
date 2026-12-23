#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r446: SEO・CTR改善 第2弾。

(1) Tier B 31ページの description を「数字3つ＋ビフォーアフター」型で書き換え。
    対象は r430 の Tier A 30ページ（CTR計測中）でも /online-juku/ 11ページ
    （r445で変更済み）でもない主要ページ。/specialty/ のタイトル型
    （個別=「対策なら黒田塾」、群=「完全対策なら黒田塾」）は変更しない。
    タイトルの微調整は /study-guides/ 索引のみ。
    数値は各ページ本文の検証済み記述と /pricing/ 正本のみ。
(2) 検索結果の見え方の監査: description の重複・文字数、BreadcrumbList /
    FAQPage の欠けを全ページで機械チェックし、結果をログに出す
    （重複は解消対象、既知の例外は記録のみ）。

実施しない項目（従来の決定）: AggregateRating の実装、Wikidata・GBP の
自己登録編集、年度の偽装、クリックベイト的な煽り。冪等。

    python3 tools/r446_ctr.py
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
log: list[str] = []

BANNED_DESC = ["解説します", "しましょう", "徹底解説", "完全ガイド", "保存版"]

# Tier A 30ページ（r430・CTR計測対象）と /online-juku/ 11ページ（r445）は対象外。
TIER_A = {
    "specialty/todai/index.html", "specialty/kyodai/index.html",
    "specialty/waseda/index.html", "specialty/keio/index.html",
    "specialty/meiji/index.html", "specialty/rikkyo/index.html",
    "specialty/aoyama-gakuin/index.html", "specialty/chuo/index.html",
    "specialty/hosei/index.html", "specialty/gakushuin/index.html",
    "specialty/sophia/index.html", "specialty/doshisha/index.html",
    "specialty/ritsumeikan/index.html", "specialty/kansai/index.html",
    "specialty/kwansei-gakuin/index.html", "specialty/chiba/index.html",
    "specialty/tsukuba/index.html", "specialty/hitotsubashi/index.html",
    "specialty/hokudai/index.html", "specialty/tohoku/index.html",
    "daigaku-juken/index.html", "daigaku-juken/kobetsu/index.html",
    "online-tutoring/index.html", "for-parents/index.html",
    "hikaku/index.html", "specialty/index.html", "suisen/index.html",
    "kyotsu-taisaku/index.html", "futoko/index.html",
    "chugaku-juken/index.html",
}

# rel path -> new description（title は原則不変）
REWRITE: dict[str, str] = {
    # ---- 大学群ハブ 9
    "specialty/march/index.html":
        "MARCHは5大学で配点と方式が違い、同じ勉強量でも届く学部と届かない学部に分かれる。5大学の配点を並べ、併願の日程と頼む範囲を先に決めると、残り期間の配分が変わる。東大教育学部卒の代表が全回担当し、45分の無料相談と累計50人以上の指導で進める。",
    "specialty/sokei/index.html":
        "早稲田13学部と慶應10学部は、学部ごとに科目と配点が違い、大学名だけでは対策が決まらない。方式と配点を学部単位で並べ、受ける学部を先に決めると演習の順番が変わる。塾長が全回担当し、45分の無料相談と累計50人以上の指導で支える。",
    "specialty/kankandoritsu/index.html":
        "関関同立は4大学で配点・日程・英語の条件が違い、第一志望の決め方で併願の組み方が変わる。4大学の配点と日程を並べ、逆算で科目の順番を決める。東大教育学部卒の代表が全回担当し、45分の無料相談と累計50人以上の指導で進める。",
    "specialty/nitto-komasen/index.html":
        "日東駒専は4大学とも基礎から標準問題の取りこぼしが合否を分け、方式の選び方で必要な精度が変わる。4大学の方式と配点を並べ、穴を潰す順番を先に決める。東大卒講師が全回担当し、45分の無料相談と累計50人以上の指導で進める。",
    "specialty/sankinkoryu/index.html":
        "産近甲龍は4大学で方式と配点が違い、関関同立との併願の組み方で対策の配分が変わる。4大学の方式を並べ、標準問題の精度を上げる順番を決める。東大教育学部卒の代表が全回担当し、45分の無料相談と累計50人以上の指導で進める。",
    "specialty/kyutei/index.html":
        "旧帝大は7大学で共通テストと二次の配分が違い、記述の比重が学部の個性を決める。7大学の配分を並べ、科目の順番と答案の作り方を先に決める。東大卒の代表が全回担当し、45分の無料相談と累計50人以上の指導で対策する。",
    "specialty/seisei-meigaku/index.html":
        "成成明学獨國武は6大学で形式が違い、標準問題の精度と大学ごとの形式対応が合否を分ける。6大学の方式と配点を並べ、自分の形式に合う受け方を先に決める。東大卒塾長が一人で担当し、45分の無料相談と累計50人以上の指導で進める。",
    "specialty/daigaku-map/index.html":
        "大学入試総合マップは、全国の大学を6つのレベル帯と入試方式の2軸で探せる地図。少科目・共通テスト利用・英語外部試験・後期など方式別の入口と、同じ帯の大学への横リンクを整理。45分の無料相談で志望校の組み立てを相談できる。",
    "specialty/anaba-shihyo/index.html":
        "穴場度は、倍率・科目負担・受験者層・最低点・認知度の5軸を、大学が公表した入試結果と要項から機械的に採点した5段階の指標。527方式に五角形をつけ、284方式に帯内スコアを算出した方法と根拠を全公開する。",
    # ---- 方式・穴場の受けページ 7
    "specialty/sokei-kamoku/index.html":
        "早慶の2大学は、学部と方式で受ける教科が変わる。早稲田16方式と慶應11方式の要否を並べると、数学なし・国語なし・共通テスト必須の学部が見える。受ける教科を先に決めると、残す科目と外す科目の判断が変わる。公式要項で確認した比較表。",
    "specialty/hosei-t-nittei/index.html":
        "法政大学のT日程は2027年2月5日、GISを除く14学部で英語150点と国語か数学100点の250点型。英語外部試験の基準を満たせば英語が免除され1科目で判定される。受ける日程を先に決めると、対策する科目が絞れる。",
    "specialty/march-kobun/index.html":
        "MARCHで古文・漢文を避けられるかは、大学ではなく方式と日程で決まる。中央の3学部は現代文のみ、法政は日程で範囲が変わり、青学の全学部日程は古文が文学部3学科のみ。5大学の範囲を並べると、受ける方式の決め方が変わる。",
    "specialty/kankandoritsu-kobun/index.html":
        "関関同立の一般方式は4大学とも古文が出る。古文なしで受けられるのは立命館の共通テスト併用と関西学院の共通テスト利用の2方式。4大学の国語の範囲を方式単位で並べると、古文に使う時間の配分が変わる。",
    "specialty/shokyouka-anaba/index.html":
        "1〜2科目で受けられる方式は、公表データのある69方式を横断比較できる。実質倍率・合格最低点・志願者数と5軸の穴場度（五角形）を並べると、科目を絞る判断の根拠が変わる。科目数が少ない方式の探し方と注意点も整理。",
    "specialty/sogogata-anaba/index.html":
        "総合型・推薦で倍率が下がる仕組みは、出願資格の絞り込み・専願・合格者数の出方など5つの条件に分けられる。公表数値のある実例を倍率順に並べると、1.1倍台の方式と3倍超の方式の違いが見える。GMARCHと関関同立の実例で整理。",
    "specialty/kyutei-bunkei-anaba/index.html":
        "旧帝大の文系でも、二次で数学や社会を外せる学部がある。東北大の文系4学部は二次が国語・数学・英語のみ、名古屋法は小論文中心。7大学の2027年度要項と配点で確認し、外せる科目を学部単位で並べた。",
    "specialty/seisei-hoshiki/index.html":
        "成蹊・成城・明治学院・獨協・國學院・武蔵の6大学の2027年度一般選抜を、科目数・古文と漢文の有無・数学の要否・英語外部試験で比較。2教科で受けられる方式と古文なしの方式が並ぶと、併願の組み方が変わる。45分の無料相談あり。",
    # ---- 保護者向け費用ページ 3
    "specialty/todai-hiyo/index.html":
        "東京大学の受験費用は、検定料17,000円・入学料282,000円・授業料年額642,960円が公式数値。塾の月額と月数の総額の考え方を並べると、初年度に必要な総額の見通しが変わる。費用を抑える始め方まで保護者向けに整理。",
    "specialty/waseda-hiyo/index.html":
        "早稲田大学の受験費用は、入学金200,000円と学部別の初年度納付金が公式数値。13学部で大きく違う納付金と、塾の月額と月数の総額を並べると、初年度の見通しが変わる。費用を抑える始め方まで保護者向けに整理。",
    "specialty/keio-hiyo/index.html":
        "慶應義塾大学の受験費用は、入学金200,000円と学部別の初年度納入金が公式数値。10学部で違う納入金と、スライド制で毎年見直される学費の注意点を並べると、初年度の見通しが変わる。保護者向けに整理。",
    # ---- サービス・ハブ 5
    "pricing/index.html":
        "黒田塾の料金は5プラン。面談のみ月額20,000円、授業のみ40,000円、面談と授業は週1回55,000円・週2回90,000円・週3回120,000円（税込・月4セット、入塾金なし）。単発添削3,000円、スポット相談12,000円、45分の無料相談。",
    "faq/index.html":
        "黒田塾のよくある質問に、東大教育学部卒の代表が回答。5プランの料金と月4セットの意味、授業1回60分・面談1回30分の内訳、対応科目、45分の無料相談と体験授業、振替・退会の条件まで、契約前に確認する項目を並べた。",
    "heigan-senryaku/index.html":
        "併願戦略は、第一志望と併願校の組み合わせを日程・配点・出願校数の3点で決める設計。東大と早慶、京大と関関同立、早慶とMARCHなど5型の組み合わせを並べると、過去問の配分と出願の順番が変わる。45分の無料相談で相談できる。",
    "heigan-senryaku/sokei-march/index.html":
        "早慶とMARCHの併願は、入試日程・科目と配点・過去問の配分の3点で決める。早稲田13学部・慶應10学部とMARCH5大学の日程を並べると、滑り止めの置き方と演習の順番が変わる。第一志望が早慶の人向けの確認項目。",
    "heigan-senryaku/kokuritsu-shiritsu/index.html":
        "国公立と私大の併願は、共通テストの得点・二次試験の日程・出願校の絞り方の3点で決める。前期・中期・後期の3日程と私大の方式を並べると、出願の順番と対策の配分が変わる。45分の無料相談で組み立てを相談できる。",
    # ---- 学習ガイド 6
    "study-guides/heiganko-kimekata/index.html":
        "併願校は、何校受けるかの前に、日程・受験料の総額・レベルの配分の3点を決める。入学金の納入期限と日程の重なりを並べると、第一志望の対策時間を削らない組み方が変わる。45分の無料相談で組み立てを相談できる。",
    "study-guides/goukaku-saiteiten-mikata/index.html":
        "合格最低点は、大学公式の入試結果が正本。年度と方式で違う最低点を科目別の目標点に落とし込むと、残り期間の配分が変わる。得点調整の扱いと、最低点だけを見て判断しないための3つの注意点を整理。45分の無料相談で目標点の置き方を相談できる。",
    "study-guides/kakomon-start-timing/index.html":
        "過去問を始める時期は、月ではなく基礎の定着・演習量・残り期間の3条件で判断する。1年分を解いた後の直し方まで決めると、始める時期の迷いが減る。中学受験と大学受験の目安、早すぎる・遅すぎるサインを整理。45分の無料相談で開始時期を相談できる。",
    "study-guides/mock-e-hantei-recovery/index.html":
        "模試のE判定は、科目ごとの失点の内訳に分解すると巻き返しの順番が見える。失点原因を3つに分類し、週単位の計画に落とし込むと、判定の数字より先にやることが変わる。優先順位の決め方を手順で整理。45分の無料相談で失点の内訳を相談できる。",
    "study-guides/kyotsu-self-scoring/index.html":
        "共通テストの自己採点後は、出願先を決める時間。自己採点のずれ、ボーダーとの距離、前期・中期・後期の3日程と私大利用の組み立てを並べると、二次への切り替えの判断が変わる。2027年度の本試験は1月16・17日。",
}

# タイトル微調整（/specialty/ の型と Tier A は対象外）
TITLE_TWEAK: dict[str, str] = {
    "study-guides/index.html":
        "受験勉強ガイド｜判断・計画・科目別の無料ガイド500本超｜黒田塾",
}


def strip_tags(t: str) -> str:
    return re.sub(r"<[^>]+>", "", t)


def main() -> None:
    assert not (set(REWRITE) & TIER_A), "Tier A page included!"
    assert not any(r.startswith("online-juku/") for r in REWRITE), "r445 page included!"
    changes = []
    for rel, new_desc in REWRITE.items():
        p = PUBLIC / rel
        t = p.read_text(encoding="utf-8")
        m = re.search(r'<meta content="([^"]*)" name="description"/>', t)
        assert m, rel
        old_desc = m.group(1)
        assert 60 <= len(new_desc) <= 130, (rel, len(new_desc), new_desc)
        assert not any(b in new_desc for b in BANNED_DESC), (rel, new_desc)
        digits = re.findall(r"\d", new_desc)
        assert len(digits) >= 3, (rel, "desc numbers", new_desc)
        # 数字の裏付け: 本文（タグ除去後）に同じ数字表記があること
        body = strip_tags(t)
        for num in set(re.findall(r"\d[\d,]*", new_desc)):
            base = num.rstrip(",")
            if base and base not in body:
                log.append(f"WARN number not in body: {rel} :: {base}")
        if old_desc == new_desc:
            log.append(f"desc skip (already): {rel}")
            continue
        t = t.replace(old_desc, new_desc)
        p.write_text(t, encoding="utf-8")
        changes.append((rel, old_desc, new_desc))
        log.append(f"desc rewrite: {rel} ({len(old_desc)} -> {len(new_desc)} chars)")
    for rel, new_title in TITLE_TWEAK.items():
        p = PUBLIC / rel
        t = p.read_text(encoding="utf-8")
        old_title = re.search(r"<title>([^<]*)</title>", t).group(1)
        assert 12 <= len(new_title) <= 42, (rel, len(new_title))
        if old_title == new_title:
            log.append(f"title skip (already): {rel}")
            continue
        t = t.replace(old_title, new_title)
        p.write_text(t, encoding="utf-8")
        changes.append((rel, old_title, new_title))
        log.append(f"title tweak: {rel} :: {old_title} -> {new_title}")

    # ---- (2) 全ページ監査
    files = sorted(PUBLIC.rglob("*.html"))
    descs: dict[str, str] = {}
    no_bc, no_faq, bad_len = [], [], []
    for f in files:
        t = f.read_text(encoding="utf-8", errors="ignore")
        rel = str(f.relative_to(PUBLIC))
        m = re.search(r'<meta content="([^"]*)" name="description"/>', t)
        if m:
            descs.setdefault(m.group(1), []).append(rel)
            if not (60 <= len(m.group(1)) <= 130):
                bad_len.append((rel, len(m.group(1))))
        if "BreadcrumbList" not in t:
            no_bc.append(rel)
        if "FAQPage" not in t:
            no_faq.append(rel)
    dup = {k: v for k, v in descs.items() if len(v) > 1}
    log.append(f"audit: total={len(files)} dupDesc={len(dup)} "
               f"descOutOfRange={bad_len} noBreadcrumb={no_bc} "
               f"noFAQPage={len(no_faq)} pages")
    for line in log:
        print(line)
    print(f"pages changed: {len(changes)}")


if __name__ == "__main__":
    main()
