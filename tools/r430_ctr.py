#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r430: CTR設計の実装（外部CTR指針に基づく）。

(1) BreadcrumbList / WebSite スキーマ・favicon・og:site_name の全ページ監査と欠落修正
(2) Tier A 30ページの title / meta description を5型（数字・判断・意外性・比較・限定）で
    書き換え。title は検索語を先頭に32字以内を目安、description は120字目安・数字3つ・
    「解説します」「しましょう」不使用。数値は各ページ本文の検証済み記述と /pricing/ 正本のみ。
(3) 強調スニペット狙いの定義文（40〜60字の完結した定義、class="s58-island"
    data-cite-type="definition"）の監査を主要50ページで行い、無いページへ
    最初のH2直後に追加する。

実施しない項目（従来の決定）: AggregateRating の実装、Wikidata・GBP の自己登録編集、
年度の偽装、クリックベイト的な煽り。冪等。

    python3 tools/r430_ctr.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
log: list[str] = []

BANNED_TITLE = ["徹底解説", "必見", "完全ガイド", "保存版", "誰でもできる"]
BANNED_DESC = ["解説します", "しましょう", "徹底解説", "完全ガイド"]

# --------------------------------------------------------------------------- #
# (1) スキーマ・favicon監査
# --------------------------------------------------------------------------- #

def audit_schema() -> None:
    files = sorted(PUBLIC.rglob("*.html"))
    no_bc, no_ws, no_fav, no_og = [], [], [], []
    ws_nodes: dict[str, int] = {}
    for f in files:
        t = f.read_text(encoding="utf-8", errors="ignore")
        rel = str(f.relative_to(PUBLIC))
        if "BreadcrumbList" not in t:
            no_bc.append(rel)
        if '"@type":"WebSite"' not in t and '"@type": "WebSite"' not in t:
            no_ws.append(rel)
        if 'rel="icon"' not in t:
            no_fav.append(rel)
        if "og:site_name" not in t:
            no_og.append(rel)
        for m in re.finditer(r'\{"@type":"WebSite".*?\}\}', t):
            ws_nodes[m.group(0)] = ws_nodes.get(m.group(0), 0) + 1
    log.append(f"schema audit: total={len(files)} noBreadcrumb={no_bc} "
               f"noWebSite={no_ws} noFavicon={no_fav} noOgSiteName={no_og}")
    log.append(f"schema audit: WebSite node variants={len(ws_nodes)} "
               f"(top variant count={max(ws_nodes.values()) if ws_nodes else 0})")
    # 404 は noindex のため対象外。index はトップのためパンくず不要（WebPage に
    # breadcrumb 参照が無いことも確認済み）。実修正は eitango の favicon のみ。
    p = PUBLIC / "eitango" / "index.html"
    t = p.read_text(encoding="utf-8")
    if 'rel="icon"' not in t:
        add = ('<link href="/favicon.png" rel="icon" sizes="96x96" type="image/png"/>\n'
               '<link href="/apple-touch-icon.png" rel="apple-touch-icon" sizes="180x180"/>')
        anchor = '<link rel="canonical" href="https://kurodaschool.jp/eitango/">'
        assert anchor in t, "eitango canonical anchor missing"
        t = t.replace(anchor, add + "\n" + anchor, 1)
        p.write_text(t, encoding="utf-8")
        log.append("eitango: favicon + apple-touch-icon links added")
    else:
        log.append("eitango: favicon already present")

# --------------------------------------------------------------------------- #
# (2) Tier A 30ページの title / description 書き換え
# --------------------------------------------------------------------------- #

# rel path -> (new title, new description)
REWRITE: dict[str, tuple[str, str]] = {
    # ---- 主要大学 /specialty/ 20ページ（数値は r429 までに本文で検証済みの配点のみ）
    "specialty/todai/index.html": (
        "東京大学の受験対策｜配点の逆算と科目の優先順位｜黒田塾",
        "東京大学は10学部で配点が違う。共通テストと二次の比率、科目の優先順位、捨てる問題の決め方を先に決めると、残り期間の使い方が変わる。東大教育学部卒の塾長が全回担当し、45分の無料相談と累計50人以上の指導で現在地を示す。"),
    "specialty/kyodai/index.html": (
        "京都大学の受験対策｜学部別の配点と記述で決める｜黒田塾",
        "京都大学は学部で配点が違い、文学部は共通テスト250点・個別500点、法学部は285点・600点。記述の比重が高い分、答案の作り方が合否を分ける。塾長が全回担当し、45分の無料相談と累計50人以上の指導で進める。"),
    "specialty/waseda/index.html": (
        "早稲田大学の受験対策｜学部の配点と方式の選び方｜黒田塾",
        "早稲田大学は学部と方式で配点が違い、同じ大学でも受かり方が変わる。方式の選び方と科目の優先順位を先に決めることが出発点。塾長が全回担当し、45分の無料相談、原則24時間以内の返信、累計50人以上の指導で支える。"),
    "specialty/keio/index.html": (
        "慶應義塾大学の受験対策｜小論文と学部別の配点｜黒田塾",
        "慶應義塾大学は小論文の比重が学部の個性になる。配点と方式を先に読み、書く練習の量と順番を決めると対策がぶれない。塾長が全回担当し、45分の無料相談、原則24時間以内の返信、累計50人以上の指導で進める。"),
    "specialty/meiji/index.html": (
        "明治大学の受験対策｜英語の比重と学部別の配点｜黒田塾",
        "明治大学は学部で英語の比重が違い、配点の読み違いが計画のずれになる。学部別の配点と方式を確認し、英語と選択科目の順番を決める。塾長が全回担当し、45分の無料相談、原則24時間以内の返信、累計50人以上の指導。"),
    "specialty/rikkyo/index.html": (
        "立教大学の受験対策｜英語スコアと2科目の仕上げ｜黒田塾",
        "立教大学は英語のスコア活用と当日2科目の仕上げが要点になる。使えるスコアと残り期間から逆算し、科目ごとの目標点を置く。塾長が全回担当し、45分の無料相談、原則24時間以内の返信、累計50人以上の指導で進める。"),
    "specialty/aoyama-gakuin/index.html": (
        "青山学院大学の受験対策｜2つの日程の違いと配点｜黒田塾",
        "青山学院大学は全学部日程と個別学部日程で配点と形式が違い、同じ学部でも受け方が変わる。2つの日程を並べ、出願の組み方を先に決める。塾長が全回担当し、45分の無料相談、原則24時間以内の返信、累計50人以上の指導。"),
    "specialty/chuo/index.html": (
        "中央大学の受験対策｜配点は学部と方式で決まる｜黒田塾",
        "中央大学は学部と方式で配点が違い、同じ大学でも必要な得点の形が変わる。方式ごとの科目と配点を確認し、優先順位を決めてから演習に入る。塾長が全回担当し、45分の無料相談、原則24時間以内の返信、累計50人以上の指導で進める。"),
    "specialty/hosei/index.html": (
        "法政大学の受験対策｜A方式・T日程と外部試験｜黒田塾",
        "法政大学はA方式・T日程・英語外部試験利用で受け方が分かれ、方式の選択自体が対策になる。日程と使えるスコアを先に並べ、科目の順番を決める。塾長が全回担当し、45分の無料相談、原則24時間以内の返信、累計50人以上の指導。"),
    "specialty/gakushuin/index.html": (
        "学習院大学の受験対策｜3方式の違いと科目の配点｜黒田塾",
        "学習院大学はコア試験・プラス試験・共通テスト利用の3方式があり、方式で科目と配点が変わる。3方式を並べて比べ、自分に合う受け方を先に決める。塾長が全回担当し、45分の無料相談、原則24時間以内の返信、累計50人以上の指導。"),
    "specialty/sophia/index.html": (
        "上智大学の受験対策｜英語配点100〜200点とTEAP｜黒田塾",
        "上智大学は方式で英語の配点が100〜200点と幅があり、TEAPの使い方で計画が変わる。方式ごとの配点を読み、英語の目標点を先に置く。塾長が全回担当し、45分の無料相談、原則24時間以内の返信、累計50人以上の指導で進める。"),
    "specialty/doshisha/index.html": (
        "同志社大学の受験対策｜文系500点・英語200点｜黒田塾",
        "同志社大学は文系500点・英語200点の配点が軸になり、英語の出来が全体を引っ張る。日程の選び方と英語の目標点を先に決めると計画が立つ。塾長が全回担当し、45分の無料相談、原則24時間以内の返信、累計50人以上の指導。"),
    "specialty/ritsumeikan/index.html": (
        "立命館大学の受験対策｜全学統一320点の配点｜黒田塾",
        "立命館大学は全学統一320点と学部個別の配点方式があり、受け方で必要な得点の形が変わる。方式を並べ、科目ごとの目標点を先に置く。塾長が全回担当し、45分の無料相談、原則24時間以内の返信、累計50人以上の指導で進める。"),
    "specialty/kansai/index.html": (
        "関西大学の受験対策｜450点中の英語配点で決める｜黒田塾",
        "関西大学は全学日程450点の中で英語の配点が日程で違い、英語の目標点が出発点になる。日程ごとの配点を読み、受ける日程を先に決める。塾長が全回担当し、45分の無料相談、原則24時間以内の返信、累計50人以上の指導。"),
    "specialty/kwansei-gakuin/index.html": (
        "関西学院大学の受験対策｜傾斜と均等、2つの配点型｜黒田塾",
        "関西学院大学は傾斜配点型と均等配点型があり、同じ学部でも得意科目の活き方が変わる。2つの配点型を比べ、自分の得点の形に合う方を選ぶ。塾長が全回担当し、45分の無料相談、原則24時間以内の返信、累計50人以上の指導。"),
    "specialty/chiba/index.html": (
        "千葉大学の受験対策｜二次900点・全1,375点の配点｜黒田塾",
        "千葉大学は共通テスト475点と二次900点の合計1,375点で、二次の比重が約65％と大きい。共通テストの取り方と二次の記述対策の配分を先に決める。塾長が全回担当し、45分の無料相談、原則24時間以内の返信、累計50人以上の指導。"),
    "specialty/tsukuba/index.html": (
        "筑波大学の受験対策｜2方式で違う配点の読み方｜黒田塾",
        "筑波大学は総合選抜と学類選抜の2方式があり、二次試験の配点が49〜68％と学類で幅がある。方式と学類ごとの配点を読み、科目の順番を決める。塾長が全回担当し、45分の無料相談、原則24時間以内の返信、累計50人以上の指導。"),
    "specialty/hitotsubashi/index.html": (
        "一橋大学の受験対策｜二次700〜820点の配点｜黒田塾",
        "一橋大学は二次試験が700〜820点と学部で重みが違い、第1段階選抜は共通テストの素点で約3倍に絞る。配点の重い科目から順に仕上げる計画が要る。塾長が全回担当し、45分の無料相談、原則24時間以内の返信、累計50人以上の指導。"),
    "specialty/hokudai/index.html": (
        "北海道大学の受験対策｜文系315点・個別450点｜黒田塾",
        "北海道大学は文系で共通テスト315点・個別450点の配点が軸になり、後期の小論文も視野に入る。配点の比率から科目の目標点を置き、順番を決める。塾長が全回担当し、45分の無料相談、原則24時間以内の返信、累計50人以上の指導。"),
    "specialty/tohoku/index.html": (
        "東北大学の受験対策｜文系4学部で違う配点｜黒田塾",
        "東北大学は文系4学部で配点の置き方が違い、学部を決めないと目標点が置けない。学部ごとの配点と形式を確認し、科目の優先順位を決める。塾長が全回担当し、45分の無料相談、原則24時間以内の返信、累計50人以上の指導で進める。"),
    # ---- 主要ハブ 10ページ
    "daigaku-juken/index.html": (
        "大学受験の塾｜4形態の比べ方と料金の決め方｜黒田塾",
        "大学受験の塾は、集団・映像・個別・コーチングの4形態で任せる範囲が違う。形態と料金、担当の固定を比べ、45分の無料相談で進め方を確認できる。入塾金なし、累計50人以上の指導、代表が全回担当する黒田塾の案内。"),
    "daigaku-juken/kobetsu/index.html": (
        "大学受験の個別指導｜講師・添削・記録の5基準｜黒田塾",
        "大学受験の個別指導は、講師・科目・演習量・添削・記録の5点で比べる。1回60分の使い方と月4セットの回し方、料金の総額まで並べると違いが見える。東大教育学部卒の塾長が全回担当し、45分の無料相談で現在地を確認する。"),
    "online-tutoring/index.html": (
        "オンライン塾の料金｜月額20,000円から・全回担当｜黒田塾",
        "オンライン塾の料金は月額20,000円から、入塾金なし・月4セットが黒田塾の形。東大教育学部卒の塾長が全回担当し、指導実績は累計50人以上。45分の無料相談はオンラインで受けられ、原則24時間以内に返信する。"),
    "for-parents/index.html": (
        "保護者の塾選び｜費用と条件の12項目チェック｜黒田塾",
        "保護者の塾選びは、費用・共有・条件を12項目の表で確認するところから始める。料金5プランと45分の無料相談、累計50人以上の指導と合格実績をまとめ、東大卒の代表が全回担当する進め方を保護者向けに整理した案内。"),
    "hikaku/index.html": (
        "塾の比較｜4形態を5つの軸で比べる決め方｜黒田塾",
        "塾の比較は、個別・集団・オンライン・家庭教師の4形態を、進度・質問・計画・費用など5つの軸で並べると決めやすい。1回あたりと12か月の総額の作り方、併用の組み方まで、任せる範囲から逆算して整理する。"),
    "specialty/index.html": (
        "大学別専門対策｜東大・早慶・MARCHの配点一覧｜黒田塾",
        "大学別の専門対策は、東大・早慶・MARCHから地方国公立まで、配点と形式から逆算して決める。学部別・科目別の入口を一覧にし、東大教育学部卒の代表が全回担当。授業は1回60分・月4セット、45分の無料相談と累計50人以上の指導。"),
    "suisen/index.html": (
        "推薦・総合型選抜｜大学別の方式と時期の早見表｜黒田塾",
        "推薦・総合型選抜は、学校推薦型と総合型で準備の順番が違い、大学ごとに出願時期と選考要素が変わる。大学別の一覧と早見表で方式を確認し、志望理由書と面接の準備を東大教育学部卒の代表が設計し、累計50人以上の指導で支える。45分の無料相談あり。"),
    "kyotsu-taisaku/index.html": (
        "共通テスト対策｜科目別の時間配分と得点の順番｜黒田塾",
        "共通テスト対策は、情報I・地歴公民・国語・文系数学の分野別に、出題傾向と時間配分から決める。2027年度の本試験は1月16・17日。残り期間から科目の順番を置き、東大教育学部卒の塾長が答案添削まで担当する。"),
    "futoko/index.html": (
        "不登校の子の塾｜自宅から再開する1対1の支援｜黒田塾",
        "不登校の子のオンライン塾は、自宅から1対1で学習を再開する支援。東大教育学部卒の塾長が担当し、指導実績は累計50人以上。通話が難しい時期はテキストだけでも進められ、45分の無料相談は保護者だけでも利用できる。"),
    "chugaku-juken/index.html": (
        "中学受験の個別指導｜授業・宿題・直しの3層設計｜黒田塾",
        "中学受験の個別指導は、授業・宿題・直しの3層と週の時間設計で決まる。塾の4形態の比較と学年別の目安、志望校別の進め方を東大教育学部卒の代表が整理する。入塾金なし・費用は月額のみ、45分の無料相談あり。"),
}

def rewrite_titles() -> list[tuple[str, str, str, str, str]]:
    # 既存タイトル集合（重複検査用）
    all_titles: dict[str, str] = {}
    for f in PUBLIC.rglob("*.html"):
        t = f.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"<title>([^<]*)</title>", t)
        if m:
            all_titles[m.group(1)] = str(f.relative_to(PUBLIC))
    changes = []
    for rel, (new_title, new_desc) in REWRITE.items():
        p = PUBLIC / rel
        t = p.read_text(encoding="utf-8")
        old_title = re.search(r"<title>([^<]*)</title>", t).group(1)
        old_desc = re.search(r'<meta content="([^"]*)" name="description"/>', t).group(1)
        assert len(new_title) <= 32, (rel, len(new_title), new_title)
        assert 12 <= len(new_title), (rel, new_title)
        assert 60 <= len(new_desc) <= 130, (rel, len(new_desc))
        assert not any(b in new_title for b in BANNED_TITLE), (rel, new_title)
        assert not any(b in new_desc for b in BANNED_DESC), (rel, new_desc)
        nums = re.findall(r"\d", new_desc)
        assert len(nums) >= 3, (rel, "desc numbers", new_desc)
        if new_title in all_titles and all_titles[new_title] != rel:
            raise AssertionError(f"title collision: {new_title} vs {all_titles[new_title]}")
        if old_title == new_title and old_desc == new_desc:
            log.append(f"rewrite skip (already): {rel}")
            continue
        t = t.replace(old_title, new_title).replace(old_desc, new_desc)
        p.write_text(t, encoding="utf-8")
        changes.append((rel, old_title, new_title, old_desc, new_desc))
        log.append(f"rewrite: {rel}")
    return changes

# --------------------------------------------------------------------------- #
# (3) 定義文（s58-island）の監査と追加：主要50ページ
# --------------------------------------------------------------------------- #

FACULTY_DEFS: dict[str, str] = {
    # 学部ページは既存 island と同型の定義文（方式・科目・配点は要項確認が前提の一般論）
}
FACULTY_NAMES = {
    "todai-hogaku": "東京大学法学部", "todai-keizai": "東京大学経済学部",
    "todai-bungaku": "東京大学文学部", "todai-kyoiku": "東京大学教育学部",
    "kyodai-hogaku": "京都大学法学部", "kyodai-keizai": "京都大学経済学部",
    "hitotsubashi-hogaku": "一橋大学法学部", "hitotsubashi-keizai": "一橋大学経済学部",
    "waseda-seikei": "早稲田大学政治経済学部", "waseda-shogaku": "早稲田大学商学部",
    "waseda-hogaku": "早稲田大学法学部",
    "keio-keizai": "慶應義塾大学経済学部", "keio-hogaku": "慶應義塾大学法学部",
    "keio-shogaku": "慶應義塾大学商学部", "meiji-seikei": "明治大学政治経済学部",
    "chuo-hogaku": "中央大学法学部", "chuo-keizai": "中央大学経済学部",
    "doshisha-keizai": "同志社大学経済学部", "doshisha-hogaku": "同志社大学法学部",
    "kansai-keizai": "関西大学経済学部", "kansai-hogaku": "関西大学法学部",
}
for slug, name in FACULTY_NAMES.items():
    FACULTY_DEFS[f"specialty/{slug}/index.html"] = (
        f"{name}の受験は、入試方式・科目・配点を最初に確定し、"
        "答案との差から演習の順番を決める対策です。")

HUB_DEFS: dict[str, str] = {
    "daigaku-juken/index.html":
        "大学受験の塾選びは、集団・映像・個別・コーチングの4形態で任せる範囲を分け、料金と担当の固定を見て決めることです。",
    "daigaku-juken/kobetsu/index.html":
        "大学受験の個別指導は、講師・科目・演習量・添削・記録の5点で比べ、1回60分の使い方まで決めて選ぶ指導です。",
    "online-tutoring/index.html":
        "オンライン塾は、通塾なしで授業と面談を受け、計画と答案の確認までを画面越しに進める学習支援の形です。",
    "for-parents/index.html":
        "保護者の塾選びは、費用・共有・条件の3点を先に表で確認し、面談で担当と進め方を見てから決めることです。",
    "hikaku/index.html":
        "塾の比較は、形態ごとの進度・質問・計画・費用を同じ軸で並べ、任せる範囲から逆算して決めることです。",
    "specialty/index.html":
        "大学別の専門対策は、大学・学部・方式ごとに配点と形式を読み、科目の優先順位を決めて進める対策です。",
    "suisen/index.html":
        "推薦・総合型選抜は、評定・活動・書類・面接の配分が大学で違うため、方式ごとに準備の順番を決める入試です。",
    "futoko/index.html":
        "不登校の子の学習支援は、生活リズムに合わせて自宅から再開し、進学に必要な学習を1対1で積み直す支援です。",
    "chugaku-juken/index.html":
        "中学受験の個別指導は、授業・宿題・直しの3層に分け、週の時間設計から志望校対策を組み立てる指導です。",
}

def definition_targets() -> list[str]:
    targets = list(REWRITE.keys())  # Tier A 30
    targets += [f"specialty/{s}/index.html" for s in FACULTY_NAMES]  # 学部 21
    return targets

def audit_definitions() -> tuple[int, list[str]]:
    added: list[str] = []
    audited = 0
    for rel in definition_targets():
        p = PUBLIC / rel
        if not p.exists():
            log.append(f"def audit missing file: {rel}")
            continue
        audited += 1
        t = p.read_text(encoding="utf-8")
        main = t[t.find("<main"):t.find("</main>")]
        islands = re.findall(r'class="s58-island"[^>]*>([^<]+)</p>', main)
        ok = any(40 <= len(s) <= 65 for s in islands)
        if ok:
            continue
        deftext = FACULTY_DEFS.get(rel) or HUB_DEFS.get(rel)
        if deftext is None:
            log.append(f"def audit: no island and no def text prepared: {rel}")
            continue
        assert 40 <= len(deftext) <= 60, (rel, len(deftext), deftext)
        m = re.search(r"<h2[^>]*>.*?</h2>", main, re.S)
        assert m, rel + ": no h2 in main"
        ins = (f'<p class="s58-island" data-cite-type="definition" data-r430="def">'
               f"{deftext}</p>")
        pos = t.find("<main") + m.end()
        t = t[:pos] + ins + t[pos:]
        p.write_text(t, encoding="utf-8")
        added.append(rel)
        log.append(f"def added ({len(deftext)} chars): {rel}")
    return audited, added

def main() -> None:
    audit_schema()
    changes = rewrite_titles()
    audited, added = audit_definitions()
    print("\n".join(log))
    print(f"== titles/descs rewritten: {len(changes)}")
    for rel, ot, nt, od, nd in changes:
        print(f"[{rel}]\n  title: {ot} -> {nt} ({len(nt)} chars)\n  desc: {od} -> {nd} ({len(nd)} chars)")
    print(f"== definition audit: {audited} pages, added: {len(added)} {added}")

if __name__ == "__main__":
    main()
