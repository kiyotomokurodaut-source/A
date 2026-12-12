#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第72弾-1: 用語集 `/terms/` の73ページ（用語72＋索引）から、主戦場 `/online-tutoring/` へ本文中の文脈リンクを張る。

    python3 tools/s72_terms_pillar_links.py            # 実行（冪等）
    python3 tools/s72_terms_pillar_links.py --check    # 書かずに適用状況だけ確認（未適用があれば exit 1）

なぜ:
- 第71弾で大学別ページ・学習ガイド57ページに主戦場への文脈リンクを入れたが、`/terms/` の73ページは
  **本文中に `/online-tutoring/` へのリンクが0本**だった（実測 2026-12-13。用語72ページは2本あるが、
  それは全ページ共通のナビとフッターだけ。索引は0本）。用語を調べに来た読み手は、意味が分かった
  時点で次に「誰に頼むか」を知りたい。
- 用語ページには第69弾で「この用語を、自分の受験計画に当てはめる」節（`#s69-depth`）がある。
  そこは各ページ固有の文で、確認項目3つで終わっている。最後に受講の全体像への導線がない。

決めたこと:
- 挿入位置は `#s69-depth` の `</section>` 直前（節の最後に1文）。既存の本文・確認項目・出典は動かさない。
- 文は用語72ページすべて書き分ける（カテゴリ＝推薦・総合型／書類・評価／面接・口述／小論文／
  日程・選抜の仕組み／併願・志望／学費・制度／学校種別・不登校／学習法・塾 ごとに語彙を変える）。
  索引 `/terms/` は「関連ページ」の直後に1文（辞典全体からの導線）。
  同じ文の貼り付けはしない（重複していれば実行時にエラーで止める）。
- 事実は既存ページの公開値のみ（1回90分の授業・週1回の面談・入塾金なし・月額24,000円〜・
  東大卒の代表が全回担当・対応科目）。料金の正本は `/pricing/`、受講の全体像は `/online-tutoring/`。
- アンカーは具体的な語（「オンライン塾の受講案内」等）。「こちら」は使わない（aio #81）。
- 追加するのは `/online-tutoring/` への1本だけ。`/contact/?topic=` の `rel="nofollow"` は既存のまま
  （第69弾のルール）触らない。同じページに同じ href が本文中に既にあれば、そのページは止める。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TERMS = PUBLIC / "terms"
MARK = "<!-- s72:terms-pillar -->"
SECTION_ID = 'id="s69-depth"'

HUB = '<a href="/online-tutoring/">{anchor}</a>'
A1 = "オンライン塾の受講案内"
A2 = "オンライン個別指導の受講案内"
A3 = "オンライン塾（個別指導）の受講案内"
A4 = "オンライン塾の受講案内（1回90分・月額24,000円〜）"
A5 = "オンライン塾の受講案内と料金"

# (slug, 本文, アンカー) — 用語のカテゴリごとに語彙を変え、ページの主題を必ず1つ織り込む。
LINES: list[tuple[str, str, str]] = [
    # ── 推薦・総合型の出願（仕組み・書類の入口） ──────────────────────────
    ("ao-nyushi",
     "AO入試の名前で対策本を選んだあと、志望理由書の添削と面接の練習を同じ担当で往復させる形は、{hub}にまとめています。", A1),
    ("gakko-suisen-gata",
     "校内選考の締切から逆算して、評定と志望理由書の準備を1本の計画に並べる形は、{hub}で確かめられます。", A2),
    ("gakkocho-suisen-sho",
     "推薦書の依頼と出願書類の締切を1枚の表で管理し、抜けを出さない進め方は、{hub}にまとめています。", A1),
    ("jiko-suisen-sho",
     "強みを1つに絞った自己推薦書を、第三者に読ませて直すところまで含めた形は、{hub}で確かめられます。", A3),
    ("kobosei-suisen",
     "公募推薦の要件を満たすかを確かめ、足りない科目と書類を並べて準備する形は、{hub}で確かめられます。", A2),
    ("kounai-senko",
     "校内選考の基準と締切を確認し、志望理由書を選考までに仕上げる形は、{hub}にまとめています。", A1),
    ("shiteiko-suisen",
     "校内の枠と基準を確かめ、評定を維持しながら出願書類をそろえる形は、{hub}で確かめられます。", A3),
    ("shiteiko-waku-kaijo",
     "枠が保証ではないことを前提に、第一志望以外の準備も並行して進める形は、{hub}にまとめています。", A1),
    ("sogogata-senbatsu",
     "夏から志望理由書を書き始め、活動実績と面接を同じ担当で見る形は、{hub}にまとめています。", A4),
    ("shutsugan-yoken",
     "評定・資格・年齢の条件を書き出し、満たせない場合に使える別の方式まで並べる形は、{hub}で確かめられます。", A2),
    ("shutsugan-shorui",
     "必要書類の一覧を作り、発行に日数がかかるものから依頼する進め方は、{hub}にまとめています。", A1),
    ("shorui-senko",
     "指定の様式と字数を守り、結論から書く書類を第三者に読ませて直す形は、{hub}で確かめられます。", A5),
    ("katsudo-jisseki",
     "活動の過程を1枚にまとめ、書類と面接で同じ説明ができる状態に整える形は、{hub}にまとめています。", A1),
    ("japan-e-portfolio",
     "記録した活動を、志望理由書と面接で同じ説明に使える形へ整えるところまでを、{hub}で確かめられます。", A3),
    ("portfolio",
     "集めた記録から出願に使う3つを選び、書類の文章に落とす形は、{hub}で確かめられます。", A2),
    ("tankyu-gakushu",
     "探究のテーマを1文で書き、発表と出願書類までつなげる形は、{hub}で確かめられます。", A1),
    # ── 書類・評価（調査書・評定・観点） ────────────────────────────────
    ("chosasho",
     "調査書の数字を前提に、評定が足りない科目をいつから上げるかを計画へ落とす形は、{hub}で確かめられます。", A2),
    ("hyotei-heikin",
     "足を引いている科目を特定し、定期テストと推薦の準備を1つの計画にする形は、{hub}で確かめられます。", A1),
    ("naishin-ten",
     "中学の内申と高校の評定を分けて考え、上げる順番を計画にする形は、{hub}にまとめています。", A3),
    ("kanten-betsu-hyoka",
     "3観点のどこが低いかを確かめ、提出物と授業の取り組みを計画に入れる形は、{hub}で確かめられます。", A1),
    ("shido-yoroku",
     "指導要録と調査書の記載を確認し、推薦の前に内容の食い違いを防ぐ進め方は、{hub}にまとめています。", A2),
    ("seiseki-shomeisho",
     "発行までの日数から逆算して書類をそろえ、併願校の分も余分に取る形は、{hub}にまとめています。", A1),
    ("rubric",
     "評価の観点を書き出し、自分の答案を観点ごとに見直す練習は、{hub}で確かめられます。", A3),
    ("tamenteki-hyoka",
     "学力の3要素のどれを見せたいかを決め、書類と面接で同じ経験を使う形は、{hub}にまとめています。", A1),
    ("shutaisei-hyoka",
     "目標と振り返りを活動ごとに残し、書類で取り組みの過程を書けるようにする形は、{hub}で確かめられます。", A2),
    ("shibou-riyusho",
     "書いた志望理由書を第三者に読ませ、面接で聞かれる前提で直す形は、{hub}で確かめられます。", A1),
    # ── 面接・口述・集団討論・発表 ──────────────────────────────────────
    ("mensetsu",
     "志望理由書の内容を口頭で説明できる状態にする練習は、{hub}で確かめられます。", A3),
    ("mensetsu-card",
     "面接カードの1行ごとに理由を説明できるよう、想定質問を用意して練習する形は、{hub}にまとめています。", A1),
    ("mensetsu-shido",
     "録音して話の順序を確かめる面接練習を、書類の仕上げと同じ担当で回す形は、{hub}で確かめられます。", A2),
    ("mogi-mensetsu",
     "本番と同じ形式・時間の模擬面接を、指摘1つに絞って繰り返す形は、{hub}にまとめています。", A1),
    ("gyakushitsumon",
     "逆質問を1つ用意したうえで、答え方まで面接の練習で確かめる形は、{hub}で確かめられます。", A3),
    ("group-discussion",
     "グループディスカッションの練習を、面接の練習と同じ担当で回す形は、{hub}で確かめられます。", A1),
    ("presentation",
     "発表資料を1枚1メッセージに絞り、想定質問への答えまで練習する形は、{hub}にまとめています。", A2),
    ("koto-shimon",
     "口頭試問で説明する内容を、提出書類と小論文から組み立てる練習は、{hub}で確かめられます。", A1),
    # ── 小論文・記述 ──────────────────────────────────────────────────
    ("shoronbun",
     "結論→理由→具体の型を固定し、書いた小論文を添削で直す循環は、{hub}で確かめられます。", A4),
    ("kadai-shoronbun",
     "下書き・推敲・清書の3段階を期限から逆算し、書いた答案を添削で直す形は、{hub}で確かめられます。", A2),
    # ── 日程・選抜の仕組み（共通テスト・足切り・判定・手続き） ────────────
    ("kyotsu-riyo",
     "必要科目と配点を確かめ、共通テスト形式の演習を冬の計画に入れる形は、{hub}にまとめています。", A1),
    ("nijidankai-senbatsu",
     "第1段階の基準を確認し、共通テストの目標点から二次の準備を逆算する形は、{hub}で確かめられます。", A3),
    ("gakuryoku-kensa",
     "使う得点の方式を決めたあと、その形式の過去問を時間どおりに解く練習を組む形は、{hub}にまとめています。", A1),
    ("keisha-haiten",
     "配点の大きい科目へ時間を寄せ、その科目の答案を添削で確かめる形は、{hub}で確かめられます。", A2),
    ("moshi-hantei",
     "模試ごとに失点を3種類に分け、次の1週間を組み直す形は、{hub}で確かめられます。", A1),
    ("geneki-kisotsu",
     "現役か既卒かで使える方式が変わるため、出願資格を確かめてから科目の配分を決める形は、{hub}にまとめています。", A5),
    ("kamen-ronin-term",
     "大学の出席と受験科目を両立させるため、週の計画を面談で組み直す形は、{hub}にまとめています。", A1),
    ("hoketsu-gokaku",
     "補欠の連絡を待つ間に、併願校の手続きと次の試験の準備を進める形は、{hub}にまとめています。", A2),
    ("kuriage-gokaku",
     "繰り上げの連絡方法を確認しながら、併願校の手続きと入学までの学習を並べる形は、{hub}で確かめられます。", A1),
    ("seiki-gokaku",
     "合格後の手続き期限を確認し、入学までの学習を続ける形は、{hub}で確かめられます。", A3),
    ("nyuugaku-tetsuzuki",
     "手続き期限と振込を1枚の一覧にし、併願校と重ならないよう管理する形は、{hub}にまとめています。", A1),
    ("enshu-ryo",
     "1冊を3周する前提の演習量を、週の計画と答案の確認で管理する形は、{hub}で確かめられます。", A2),
    # ── 併願・志望順位 ────────────────────────────────────────────────
    ("heigan",
     "試験日・科目・手続き締切を1枚に並べ、併願校の答案を同じ担当が見る形は、{hub}で確かめられます。", A1),
    ("sengan",
     "志望順位を家庭で決めたうえで、専願にした場合の準備を1本の計画にする形は、{hub}で確かめられます。", A3),
    ("tangan",
     "単願の優遇と基準を説明会で確かめ、合格後の準備まで決めておく形は、{hub}にまとめています。", A1),
    ("daiichi-shibo",
     "第一志望の配点から逆算して、授業・添削・計画管理のどこを頼むかを決める形は、{hub}にまとめています。", A4),
    ("heigan-yugu",
     "優遇の条件を高校ごとに確かめながら、当日点の準備を進める形は、{hub}にまとめています。", A1),
    ("heisetsu-shingaku",
     "内部進学の基準を確認しつつ、系列外を受ける場合の科目準備を並べる形は、{hub}で確かめられます。", A2),
    # ── 学費・制度 ────────────────────────────────────────────────────
    ("scholarship-nyushi",
     "給付と継続の条件を確かめたうえで、併願校にも同じ制度があるか並べる形は、{hub}で確かめられます。", A1),
    ("tokutaisei-seido",
     "減免の額と継続条件を確認し、入試方式との組み合わせを決める形は、{hub}にまとめています。", A3),
    # ── 学校種別・不登校・通信制 ──────────────────────────────────────
    ("free-school",
     "フリースクールと並行して、卒業資格と受験科目の準備を1つの計画にまとめる形は、{hub}にまとめています。", A1),
    ("futoko",
     "体調に合わせて1日の学習量を小さく置き、週1回の面談で調整する形は、{hub}で確かめられます。", A2),
    ("satsukiame-toko",
     "行ける日と行けない日がある前提で、学習の再開を短い時間から組む形は、{hub}にまとめています。", A1),
    ("kosotsu-nintei",
     "高卒認定の科目と免除を確認し、合格後の出願書類と受験科目を準備する形は、{hub}にまとめています。", A3),
    ("schooling",
     "スクーリングとレポートの日程を年間で押さえ、受験科目の準備を別に置く形は、{hub}にまとめています。", A1),
    ("support-ko",
     "提携する通信制高校の日程を押さえ、受験科目の準備を別の時間として置く形は、{hub}で確かめられます。", A2),
    ("tanisei",
     "卒業に必要な単位数から前期・後期の科目を決め、受験の準備を並べる形は、{hub}にまとめています。", A1),
    ("teijisei-koko",
     "昼夜の課程と通学時間を確認し、卒業までの年数から受験の計画を置く形は、{hub}にまとめています。", A3),
    ("ten-nyugaku",
     "転入学と編入学で引き継げる単位が違うため、卒業までの計画を先に組む形は、{hub}にまとめています。", A1),
    ("tsushinsei-koko",
     "スクーリングとレポートの合間に、大学受験の科目対策を週の計画として置く形は、{hub}で確かめられます。", A2),
    # ── 学習法・塾・講習 ─────────────────────────────────────────────
    ("gakushu-coaching",
     "授業を増やさず、計画と振り返りだけを週1回の面談で持つ形は、{hub}で確かめられます。", A1),
    ("jishu-shitsu",
     "自習室の代わりに、自宅の机と時間割を週単位で設計する形は、{hub}にまとめています。", A3),
    ("toki-koshu",
     "冬期講習では新しい教材を増やさず、失点の復習に使う形を{hub}で確かめられます。", A1),
    # ── 社会人・帰国生 ────────────────────────────────────────────────
    ("shakaijin-nyushi",
     "仕事と両立できる範囲で、志望理由と週の学習を組み立てる形は、{hub}にまとめています。", A5),
    ("kikokusei-nyushi",
     "帰国生枠の条件を確認したあと、英語と現地校の成績を出願書類につなげる形は、{hub}にまとめています。", A1),
    # ── 中学受験（適性検査） ──────────────────────────────────────────
    ("tekisei-kensa",
     "適性検査の型と過去問をそろえ、条件どおりに書く練習を重ねる形は、{hub}で確かめられます。", A2),
]


# 索引 /terms/ は本文の構造が違うため、関連ページの nav の直後に置く。
INDEX_TEXT = (
    "用語を調べたあとで、その対策をオンラインで頼む場合の授業の形（1回90分）と週1回の面談、"
    "月額に含まれる範囲は、{hub}で確かめられます。"
)


def body_links(html: str) -> set[str]:
    main = html[html.find("<main"): html.find("</main>")]
    return {m.group(1) for m in re.finditer(r'href="(/[^"#?]*)', main)}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    problems: list[str] = []

    # 1) カバレッジ: 用語集の73ページすべてに1文ずつ。重複文は許さない。
    on_disk = sorted(p.parent.name for p in TERMS.glob("*/index.html"))
    listed = [slug for slug, _, _ in LINES]
    if sorted(listed) != on_disk:
        missing = sorted(set(on_disk) - set(listed))
        extra = sorted(set(listed) - set(on_disk))
        problems.append(f"対象の過不足: 未定義 {missing} / 存在しない {extra}")
    dup_slug = {s for s in listed if listed.count(s) > 1}
    if dup_slug:
        problems.append(f"slug の重複: {sorted(dup_slug)}")
    texts = [t for _, t, _ in LINES]
    dup_text = {t for t in texts if texts.count(t) > 1}
    if dup_text:
        problems.append(f"同文の使い回し: {sorted(dup_text)[:2]}")
    bad_anchor = [a for _, _, a in LINES if a in {"こちら", "詳細", "リンク", "ここ"}]
    if bad_anchor:
        problems.append(f"汎用アンカー: {bad_anchor}")

    todo = 0
    # 索引: 「関連ページ」の nav の直後に1文（目次・一覧の内側には入れない）
    index_page = TERMS / "index.html"
    index_html = index_page.read_text(encoding="utf-8")
    if MARK not in index_html:
        nav = re.search(r'<nav aria-label="関連ページ"[^>]*>.*?</nav>', index_html, re.S)
        if not nav:
            problems.append("/terms/: 関連ページの nav が見つからない")
        elif "/online-tutoring/" in body_links(index_html):
            problems.append("/terms/: 本文中に /online-tutoring/ が既にある")
        else:
            todo += 1
            if args.check:
                print("[未適用] /terms/ (索引)")
            else:
                block = (
                    f'{MARK}<p class="s72-pillar">'
                    f'{INDEX_TEXT.format(hub=HUB.format(anchor=A1))}</p>'
                )
                index_html = index_html[: nav.end()] + block + index_html[nav.end():]
                index_page.write_text(index_html, encoding="utf-8")
                print("[適用] /terms/ (索引)")

    for slug, text, anchor in LINES:
        page = TERMS / slug / "index.html"
        if not page.exists():
            problems.append(f"/terms/{slug}/: ページが見つからない")
            continue
        html = page.read_text(encoding="utf-8")
        if MARK in html:
            continue
        todo += 1
        if "/online-tutoring/" in body_links(html):
            problems.append(f"/terms/{slug}/: 本文中に /online-tutoring/ が既にある")
            continue
        m = re.search(r"<section[^>]*" + re.escape(SECTION_ID) + r"[^>]*>", html)
        if not m:
            problems.append(f"/terms/{slug}/: {SECTION_ID} の節が見つからない")
            continue
        end = html.find("</section>", m.end())
        if end < 0:
            problems.append(f"/terms/{slug}/: 節の後に </section> がない")
            continue
        if html.rfind("<main", 0, m.start()) < 0 or "</main>" in html[m.start():end]:
            problems.append(f"/terms/{slug}/: 挿入位置が本文の外")
            continue
        block = f'{MARK}<p class="s72-pillar">{text.format(hub=HUB.format(anchor=anchor))}</p>'
        if args.check:
            print(f"[未適用] /terms/{slug}/")
            continue
        html = html[:end] + block + html[end:]
        page.write_text(html, encoding="utf-8")
        print(f"[適用] /terms/{slug}/")

    if problems:
        print("\n=== 問題 ===")
        for p in problems:
            print(" -", p)
        return 1
    if args.check and todo:
        print(f"\n未適用 {todo}ページ")
        return 1
    if args.check:
        print(f"第72弾-1: 用語集{len(LINES) + 1}ページ（用語{len(LINES)}＋索引）→ /online-tutoring/ の文脈リンク = 適用済み")
    else:
        print(f"\n第72弾-1: {todo}ページに追加（対象 {len(LINES) + 1}ページ）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
