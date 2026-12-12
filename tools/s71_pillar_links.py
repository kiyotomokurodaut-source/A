#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第71弾-2: 大学別ページ・学習ガイドから主戦場 `/online-tutoring/` へ、本文中の文脈リンクを張る。

    python3 tools/s71_pillar_links.py            # 実行（冪等）
    python3 tools/s71_pillar_links.py --check    # 書かずに適用状況だけ確認（未適用があれば exit 1）

なぜ:
- サイトの 695 ページはすべてナビ／フッターで `/online-tutoring/` を指しているが、**本文中**の
  リンクを持つページは 121 ページだけ（実測 2026-12-12）。しかも大学別ページ（`/suisen/*` 16・
  `/school/*` 15）と学習ガイド上位は 0 本だった。
- これらのページには「黒田塾で…頼む場合」「塾で頼む範囲」という、まさに受講を検討している
  読み手のための節が既にある。そこに受講の全体像（1回90分・週1回の面談・対応科目・月額の内訳）
  への導線がなく、料金表だけを見て去る形になっていた。
- 主戦場（「塾 オンライン」の受け皿）へ内部リンクの評価を集めるのは、第69弾で
  `/online-tutoring/` を単一ハブと決めた方針の続き。ナビは変えず、本文の文脈リンクだけを足す。

決めたこと:
- 挿入位置は、その節の `</section>` の直前（節の最後に1文）。既存の料金表・出典・注意書きは動かさない。
- 文はページごとに主題（大学名・科目名・記事の論点）を織り込む。同じ文をサイト全体に貼らない。
- 事実は既存ページの公開値のみ（1回90分の授業・週1回30分の面談・入塾金なし・月額24,000円〜）。
  料金の正本は `/pricing/`、受講の全体像は `/online-tutoring/`。
- アンカーは具体的な語（「オンライン塾の受講案内」等）。「こちら」は使わない（aio #81）。
- `/contact/?topic=` の `rel="nofollow"` は既存のまま（第69弾のルール）。このツールは
  `/online-tutoring/` へのリンクだけを足す。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
MARK = "<!-- s71:pillar -->"

V1 = "{s}をオンラインで受講する場合の授業の形（1回90分）と週1回の面談、月額に含まれる範囲は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>で確認できます。"
V2 = "{s}の答案添削と週の計画をオンラインで頼む場合、対応科目・進め方・月額の内訳は<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>にまとめています。"
V3 = "{s}を始める前に、使う機材（パソコン・タブレット・スマホ）と月額に含まれない費用は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>で確かめられます。"

# (path, 節のH2文字列, 主題) — 「黒田塾で…頼む場合」「塾で頼む範囲」の節を持つページ
UNIVERSITY = [
    ("/suisen/", "黒田塾で推薦・総合型の対策を頼む場合", "推薦・総合型の対策"),
    ("/suisen/aoyama-gakuin/", "黒田塾で青学の推薦対策を頼む場合", "青学の推薦対策"),
    ("/suisen/chuo/", "黒田塾で中央の推薦対策を頼む場合", "中央の推薦対策"),
    ("/suisen/doshisha/", "黒田塾で推薦対策を頼む場合", "同志社大学の推薦・総合型対策"),
    ("/suisen/hosei/", "黒田塾で法政の推薦対策を頼む場合", "法政の推薦対策"),
    ("/suisen/kansai/", "黒田塾で推薦対策を頼む場合", "関西大学の推薦・総合型対策"),
    ("/suisen/keio/", "黒田塾で慶應の推薦対策を頼む場合", "慶應の推薦対策"),
    ("/suisen/kwansei-gakuin/", "黒田塾で推薦対策を頼む場合", "関西学院大学の推薦・総合型対策"),
    ("/suisen/kyodai/", "黒田塾で特色入試の対策を頼む場合", "京大の特色入試"),
    ("/suisen/meiji/", "黒田塾で明治の推薦対策を頼む場合", "明治の推薦対策"),
    ("/suisen/rikkyo/", "黒田塾で立教の推薦対策を頼む場合", "立教の推薦対策"),
    ("/suisen/ritsumeikan/", "黒田塾で推薦対策を頼む場合", "立命館大学の推薦・総合型対策"),
    ("/suisen/sophia/", "黒田塾で上智の推薦対策を頼む場合", "上智の推薦対策"),
    ("/suisen/tokyo-rika/", "黒田塾で理科大の推薦対策を頼む場合", "理科大の推薦対策"),
    ("/suisen/tsukuba/", "黒田塾で筑波の推薦対策を頼む場合", "筑波の推薦対策"),
    ("/suisen/waseda/", "黒田塾で早稲田の推薦対策を頼む場合", "早稲田の推薦対策"),
    ("/school/", "黒田塾で志望校別の対策を頼む場合", "志望校別の対策"),
    ("/school/doshisha-eigo/", "塾で頼む範囲（英語の答案）", "同志社大学の英語"),
    ("/school/kansai-eigo/", "塾で頼む範囲（英語の答案）", "関西大学の英語"),
    ("/school/kwansei-gakuin-eigo/", "塾で頼む範囲（英語の答案）", "関西学院大学の英語"),
    ("/school/ritsumeikan-eigo/", "塾で頼む範囲（英語の答案）", "立命館大学の英語"),
    ("/school/hitotsubashi-eigo/", "黒田塾で一橋英語を頼む場合", "一橋英語"),
    ("/school/hitotsubashi-sugaku/", "黒田塾で一橋数学を頼む場合", "一橋数学"),
    ("/school/igakubu-sugaku/", "黒田塾で医学部の数学を頼む場合", "医学部の数学"),
    ("/school/keio-eigo/", "黒田塾で慶應英語を頼む場合", "慶應英語"),
    ("/school/kyodai-eigo/", "黒田塾で京大英語を頼む場合", "京大英語"),
    ("/school/kyodai-kokugo/", "黒田塾で京大国語を頼む場合", "京大国語"),
    ("/school/kyodai-sugaku/", "黒田塾で京大数学を頼む場合", "京大数学"),
    ("/school/march-bunkei-sugaku/", "黒田塾でMARCHの数学を頼む場合", "MARCHの数学"),
    ("/school/todai-bunkei-sugaku/", "黒田塾で東大文系数学を頼む場合", "東大文系数学"),
    ("/school/waseda-bunkei-sugaku/", "黒田塾で早稲田の数学を頼む場合", "早稲田の数学"),
    ("/todai-juku/", "黒田塾の東大対策は、4つを同じ担当者が見る", "東大対策"),
    ("/specialty/", "黒田塾の専門対策は、3つを同じ担当者が見る", "志望校の専門対策"),
    ("/specialty/daitoa-teikoku/", "黒田塾の大東亜帝国対策は、習慣と穴の両方から組み立てる", "大東亜帝国の対策"),
    ("/specialty/nitto-komasen/", "黒田塾の日東駒専対策は、穴を潰す順番から組み立てる", "日東駒専の対策"),
    ("/specialty/meiji/", "黒田塾の明治大学対策は、学部確定と合計点の逆算から組み立てる", "明治大学の対策"),
]

# (path, 節のH2文字列, 本文) — 学習ガイド上位（GSCの表示回数順）。文は記事の論点ごとに書く。
GUIDES = [
    ("/study-guides/todai-english-time-allocation/", "黒田塾で相談した場合の進め方",
     "配分を決めても制限時間に終わらない原因は、書いた答案を読むと分かります。東大英語の答案と週の計画を同じ担当が見る形は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>にまとめています。"),
    ("/study-guides/daigaku-12gatsu-kara/", "黒田塾で相談した場合の進め方",
     "12月から残り期間を逆算した計画を、模試や過去問の結果ごとに組み直していく形は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>で確認できます。"),
    ("/study-guides/kijutsu-kakenai/", "黒田塾で相談した場合の進め方",
     "書けない原因を答案ごとに特定するには、書いたものを第三者に読ませる必要があります。記述答案の添削を含む受講の形は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>にまとめています。"),
    ("/study-guides/kyotsu-kokugo/", "黒田塾で相談した場合の進め方",
     "大問ごとの目標時刻を守れない原因は、演習の記録と答案で確かめられます。共通テスト国語の配分を週の計画に落とす形は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>で確認できます。"),
    ("/study-guides/kyotsu-kakomon/", "黒田塾で相談した場合の進め方",
     "解いた年度の記録と失点の内訳を、次の1週間の計画に反映させる形は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>にまとめています。"),
    ("/study-guides/naishin-tarinai/", "黒田塾で相談した場合の進め方",
     "内申と当日点のどちらで挽回するかを決めたあと、定期テストと入試の準備を1つの週間計画にまとめる形は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>で確認できます。"),
    ("/study-guides/todai-ashikiri/", "黒田塾で相談した場合の進め方",
     "足切りを超える得点を共通テストで確保する計画と、二次の記述答案の添削を同じ担当に置く形は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>にまとめています。"),
    ("/study-guides/kyotsu-math-time/", "黒田塾で相談した場合の進め方",
     "取る大問と撤退ラインを決めたあと、70分で回せるかを答案で確かめる形は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>で確認できます。"),
    ("/study-guides/weekly-study-plan/", "黒田塾で相談した場合の進め方",
     "計画表を作ったあと続くかどうかは、毎週の点検と組み直しを誰が持つかで決まります。週1回の面談で計画を更新する形は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>にまとめています。"),
    ("/study-guides/kakomon-start-timing/", "黒田塾で相談した場合の進め方",
     "過去問を始める時期を決めたあと、答案の失点を知識・形式・時間に分けて記録する形は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>で確認できます。"),
    ("/study-guides/shoronbun-kakikata/", "黒田塾で相談した場合の進め方",
     "原稿用紙のルールを覚えたあとに伸びるのは、書いた小論文を読んで直す段階です。小論文の添削を含む受講の形は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>にまとめています。"),
    ("/study-guides/suisen-fugoukaku/", "黒田塾で相談した場合の進め方",
     "推薦で不合格になったあと、一般選抜へ切り替える計画を残り期間から組み直す形は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>で確認できます。"),
    ("/study-guides/mock-e-hantei-recovery/", "黒田塾で相談した場合の進め方",
     "E判定からの巻き返しは、失点の内訳を出して優先順位を決めるところから始まります。模試の答案から計画を組み直す形は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>にまとめています。"),
    ("/study-guides/kounai-senko/", "黒田塾で相談した場合の進め方",
     "校内選考の基準を確かめたあと、志望理由書と面接の準備を前倒しする形は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>で確認できます。"),
    ("/study-guides/kyotsu-riyo-nyushi/", "黒田塾での出願相談の進め方",
     "共通テスト利用で出す大学を決めたあと、二次・私大の対策に残り時間を配分する形は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>で確認できます。"),
    ("/study-guides/todai-juku-choosing/", "黒田塾での東大受験対策",
     "塾を選ぶ基準を整理したあと、実際に答案と計画を誰が見るかを確かめる段階は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>にまとめています。"),
    ("/study-guides/mensetsu-taisaku/", "黒田塾での面接対策の進め方",
     "面接は、答えの型を作ったあとに第三者と練習する段階で仕上がります。面接の練習を含む受講の形は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>で確認できます。"),
    ("/study-guides/kyotsu-math-1a/", "黒田塾で相談した場合の進め方",
     "取る大問を決めても、Ⅰ・Aは第1問と第2問の計算量で時間が崩れます。70分で回せたかを答案で確かめる形は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>にまとめています。"),
    ("/study-guides/winter-chugakusei/", "黒田塾で相談した場合の進め方",
     "2週間の計画を立てても、冬休みは生活のリズムが崩れやすいです。冬休みの計画を週1回の面談で組み直す形は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>で確認できます。"),
    ("/study-guides/kyotsu-rika/", "黒田塾で理科をどこまで見られるか",
     "対応科目と、理科をどこまで見られるかの範囲（大学二次試験レベルの理科は対象外）は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>にまとめています。"),
    ("/study-guides/keio-keizai-a/", "黒田塾で相談した場合の進め方",
     "A方式とB方式のどちらで出すかを決めたあと、小論文と英語の答案を誰が見るかを確かめる段階は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>で確認できます。"),
]


def snippet_html(text: str) -> str:
    return f'{MARK}<p class="s71-pillar">{text}</p>'


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    targets: list[tuple[str, str, str]] = []
    for i, (path, h2, subject) in enumerate(UNIVERSITY):
        body = (V1, V2, V3)[i % 3].format(s=subject)
        targets.append((path, h2, snippet_html(body)))
    for path, h2, body in GUIDES:
        targets.append((path, h2, snippet_html(body)))

    problems: list[str] = []
    todo = 0
    for path, h2, block in targets:
        page = PUBLIC / path.strip("/") / "index.html"
        if not page.exists():
            problems.append(f"{path}: ページが見つからない")
            continue
        html = page.read_text(encoding="utf-8")
        if MARK in html:
            if "--check" in sys.argv:
                pass
            continue
        todo += 1
        # 目次にも同じ文字列があるため、必ず <h2> タグとして探す（第71弾の初回で目次の直後に入れた反省）
        m = re.search(r"<h2[^>]*>" + re.escape(h2) + r"</h2>", html)
        if not m:
            problems.append(f"{path}: 節「{h2}」の <h2> が見つからない")
            continue
        idx = m.start()
        end = html.find("</section>", m.end())
        if end < 0:
            problems.append(f"{path}: 節「{h2}」の後に </section> がない")
            continue
        if html.rfind("<main", 0, idx) < 0 or "</main>" in html[idx:end]:
            problems.append(f"{path}: 挿入位置が本文の外")
            continue
        if args.check:
            print(f"[未適用] {path} ← {h2}")
            continue
        html = html[:end] + block + html[end:]
        page.write_text(html, encoding="utf-8")
        print(f"[適用] {path} ← {h2}")

    if problems:
        print("\n=== 問題 ===")
        for p in problems:
            print(" -", p)
        return 1
    if args.check and todo:
        print(f"\n未適用 {todo}ページ")
        return 1
    if args.check:
        print(f"第71弾-2: 主戦場への文脈リンク {len(targets)}ページ = 適用済み")
    else:
        print(f"\n第71弾-2: {todo}ページに追加（対象 {len(targets)}ページ）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
