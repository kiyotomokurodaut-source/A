#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r190（2026-12-10）: SEO・AIO抜本強化の次ウェーブ（未公開キュー）。

    python3 tools/r190_seo_aio_wave.py           # 適用（冪等）
    python3 tools/r190_seo_aio_wave.py --check   # 適用が残っていれば 1 を返す

内容:
  A. メタ改革第4波：未改革ページから効果の大きい30ページの title/description を
     検索意図＋フック型へ書き換え（r133 CTR計測中12ページは除外済み）。
     「合格実績多数」の新規使用は MARCH ページ（specialty/march-juku）のみ。
     他は「東大卒の塾長が教える／○○に強い黒田塾」型と検証済み事実の範囲。
  B. 著者ボックス展開：サイト既存の <section id="author-profile"> と同一文面を、
     未設置の主要ページ10件へ </main> 直前に追加（E-E-A-T・被リンクの受け皿）。
  C. AIO構造：summary-box（要点）未設置の主要ページ10件へ、最初のH2直後に
     40〜60字の結論を含む要点ボックスを追加。

公開はしない（未公開キュー。本人の指示でチャット側がまとめて公開する）。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import d114_fix as D  # noqa: E402

D.TODAY = "2026-12-10"
D.TODAY_JA = "2026年12月10日"

# ---------------------------------------------------------------------------
# A. メタ改革（30ページ）
# ---------------------------------------------------------------------------
META: list[dict] = [
    {"rel": "faq",
     "title": "よくある質問｜料金・科目・オンライン受講を東大卒の塾長が回答",
     "desc": "黒田塾によく寄せられる質問に、東大教育学部卒の代表が回答します。5プランの料金と月4セットの意味、対応科目、オンライン受講の進め方、45分の無料相談と体験授業、教材費や契約前の確認事項まで。"},
    {"rel": "for-parents",
     "title": "保護者の方へ｜東大卒の塾長が全回担当するオンライン個別指導",
     "desc": "英語の長文、数学の自力演習、中学受験の宿題で困っている保護者の方へ。東大教育学部卒の代表が全回担当する指導の進め方と学習管理、5つの料金プラン、45分の無料相談をまとめました。入塾金はかかりません。"},
    {"rel": "review",
     "title": "黒田塾の評判・口コミ｜良い点も悪い点も代表が正直に整理",
     "desc": "黒田塾の評判を、代表の黒田清友が良い点7つ・悪い点7つで正直に整理しました。講師1人の固定担当、月額24,000円からの料金公開、体験授業は1時間3,000円。自習室なしなどの弱点も隠さず書いています。"},
    {"rel": "cases",
     "title": "指導事例｜東大文Ⅰ・医学部・不登校からの大学合格｜黒田塾",
     "desc": "黒田塾の匿名の指導事例です。東大文科一類の生徒への日本史・数学、医学部受験の数学・英語、不登校から関西の外国語大学に合格するまで、確認できる事実だけを掲載します。東大卒の代表が全回担当しました。"},
    {"rel": "hoshu",
     "title": "補習塾なら黒田塾｜学校の復習と苦手克服を東大卒が1対1指導",
     "desc": "学校の授業の補習、苦手科目のやり直し、定期テスト対策を、東大教育学部卒の黒田清友がオンラインで1対1で担当します。体験授業は1時間3,000円、継続受講は月額24,000円から、入塾金はかかりません。"},
    {"rel": "data/todai-bunkei-math-50years",
     "title": "東大文系数学50年分の出題データ｜200問を分野別に無料公開",
     "desc": "1977〜2026年の東大文系数学200問を、年度・大問番号・出題分野・難易度の目安で整理したデータベースを無料公開しています。分野別の出題頻度ランキングと年次推移、JSON・CSVの機械可読ファイルも配布します。"},
    {"rel": "specialty/march-juku",
     "title": "MARCHに強い黒田塾｜MARCH合格実績多数のオンライン塾",
     "desc": "MARCH対策なら黒田塾。5大学の総点と英語の配点を並べ、答案添削・過去問の直し・計画管理のどれを頼むかを絞ります。東大教育学部卒の代表が全回担当、入塾金なし・費用は月額のみです。"},
    {"rel": "specialty/kankandoritsu-juku",
     "title": "関関同立に強い黒田塾｜4大学対策のオンライン個別指導",
     "desc": "関関同立対策なら黒田塾。4大学の総点と英語の配点、費用、始める時期を並べ、塾に頼む範囲を1つに絞ります。東大教育学部卒の代表が全回担当、入塾金なし・費用は月額のみです。"},
    {"rel": "specialty/kyutei-juku",
     "title": "旧帝大に強い黒田塾｜7大学対策のオンライン個別指導",
     "desc": "旧帝大対策なら黒田塾。7大学の共通テストと2次の配分を並べ、答案添削・過去問の直し・計画管理のどれを頼むかを決めます。東大教育学部卒の代表が全回担当、入塾金なし・費用は月額のみです。"},
    {"rel": "specialty/kyushu-dai",
     "title": "九州大学に強い黒田塾｜九大対策のオンライン個別指導",
     "desc": "九州大学対策なら黒田塾。共通テストと2次の配分から、答案添削・過去問の直し・計画管理のどれを頼むかを決めます。東大教育学部卒の代表が全回担当、入塾金なし・費用は月額のみです。"},
    {"rel": "specialty/tohoku-dai",
     "title": "東北大学に強い黒田塾｜東北大対策のオンライン個別指導",
     "desc": "東北大学対策なら黒田塾。文系4学部の2次配分から、答案添削・過去問の直し・計画管理のどれを頼むかを決めます。東大教育学部卒の代表が全回担当、入塾金なし・費用は月額のみです。"},
    {"rel": "specialty/ashikiri",
     "title": "旧帝大の共通テスト足切り｜基準の確認先と避け方｜黒田塾",
     "desc": "旧帝大・医学部の共通テスト足切り（第一段階選抜）の仕組みを、要項での確認先、基準の公表状況、足切りを避ける勉強の順番、自己採点後の動きまで整理しました。目標点の決め方も、東大卒の塾長が解説します。"},
    {"rel": "nantonaku/nantonaku",
     "title": "なんとなく塾に通っている人へ｜続ける・変えるの判断材料",
     "desc": "なんとなく塾に通っている中学生・高校生に向けて、自分の状態を8問で確かめ、続ける・変える・辞めるの判断材料を整理します。親や先生に何を伝えればいいかもまとめました。辞める前提でなくて構いません。"},
    {"rel": "nantonaku/seiseki",
     "title": "塾で成績が上がらない理由｜3つの点検を東大卒の塾長が解説",
     "desc": "塾に通っているのに成績が上がらないときは、通う時間とできるようになった量のズレを疑います。演習量・再現性・答案の返却の3点を数字で点検する手順を、東大卒の塾長が解説します。"},
    {"rel": "nantonaku/hiyoutaikouka",
     "title": "塾の費用対効果の計算方法｜月謝の元が取れているかの確かめ方",
     "desc": "塾の費用対効果は、時間単価・総額・添削単価の3つで計算できます。黒田塾の公開料金（月額24,000円〜・入塾金なし）を例に、計算式と成果指標の置き方をまとめました。"},
    {"rel": "nantonaku/kaeru",
     "title": "塾を変えるべきタイミング｜辞める前に見る3点｜黒田塾",
     "desc": "塾を変えるべきタイミングを、辞める前に見る3点（担当・進度・目的）で整理します。塾以外を変える選択肢と、減らす→変える→辞めるの順番、変えた先で失敗しない確認点もまとめました。"},
    {"rel": "hikaku/coach-vs-kobetsu",
     "title": "コーチング塾と個別指導の違い｜5軸の比較と選び方｜黒田塾",
     "desc": "学習コーチング塾（学生コーチ中心）と、塾長が全授業を担当するオンライン個別塾を、講師の質・添削の回数・総額・自習管理・向き不向きの5軸で比べます。契約前に確認する7項目もまとめました。"},
    {"rel": "hikaku/online-demerit",
     "title": "オンライン塾のデメリットと対策｜入る前の確認7項目｜黒田塾",
     "desc": "オンライン塾のデメリットを、通信・集中・質問・進度・費用の5領域で整理します。不安の正体、入る前に確かめる7項目、黒田塾が補っている点まで、東大卒の塾長が具体的に説明します。"},
    {"rel": "study-guides/juku-hiyo-souba",
     "title": "塾の費用相場はいくら？文科省調査から東大卒の塾長が解説",
     "desc": "塾の費用相場を、文部科学省「令和5年度子供の学習費調査」の学習塾費から読み解きます。全家庭の平均と支出した家庭の平均の違い、月謝の内訳、安い塾の見極め、黒田塾の月額5プランとの照らし合わせまで。"},
    {"rel": "study-guides/juku-itsukara",
     "title": "大学受験の塾はいつから？学年別の判断基準を東大卒が解説",
     "desc": "大学受験の塾を始める時期を、高1・高2・高3・夏・秋に分けて、始めるサインと始めない判断の両方から整理します。費用の考え方、塾のタイプの選び方、独学で足りる条件まで、東大卒の塾長が解説します。"},
    {"rel": "study-guides/kyotsu-1month-left",
     "title": "共通テストまで1ヶ月でやること｜優先順位を東大卒が組み立て",
     "desc": "共通テストまで残り1ヶ月。新しく手を広げる時期ではなく、科目ごとに「伸びる余地」と「本番の配点」から優先順位を付け、やめることを決める時期です。週単位の組み立て方と直前1週間に残すことを解説します。"},
    {"rel": "study-guides/kyotsu-juku-hitsuyo",
     "title": "共通テスト対策に塾は必要か｜独学の条件を東大卒が判定",
     "desc": "共通テスト対策に塾が必要かどうかを、独学で進められる3つの条件から判断します。条件を満たす場合の進め方、塾を使うと変わる点、科目を絞る使い方、始める時期の目安まで整理しました。"},
    {"rel": "study-guides/online-tutoring-fees",
     "title": "オンライン個別指導の料金と追加費用｜見抜き方を東大卒が解説",
     "desc": "オンライン個別指導の料金は、コマ制・月額制・セット制の違いと、学習管理や添削を含むかで中身が変わります。月額の内訳、追加費用の見抜き方、黒田塾の5プラン（入塾金なし）との照合を整理します。"},
    {"rel": "study-guides/chugaku-juku-hiyo",
     "title": "中学受験の塾の費用はいくら？内訳と総額を東大卒が計算",
     "desc": "中学受験の塾の費用を、文部科学省の学習塾費の平均、月謝・講習会費・教材費・模試代・受験料の内訳、学年別の増え方、払えないときの選択肢から整理します。総額を1枚で出す計算例も掲載しました。"},
    {"rel": "study-guides/koukou-juku-hiyo",
     "title": "高校受験の塾代はいくら？平均と内訳を東大卒の塾長が解説",
     "desc": "高校受験の塾の費用を、文部科学省の学習塾費の平均、月謝の内訳、学年別の増え方、自治体の塾代助成、払えないときの見直し順から整理します。中学生の学習管理の受け方も掲載しました。"},
    {"rel": "study-guides/touki-koshu-erabikata",
     "title": "冬期講習の選び方｜学年別の比較ポイントを東大卒が解説",
     "desc": "冬期講習の選び方を、受験生・高2・高1の学年別に整理します。講座数を増やす前に目的を一つに絞る考え方、普段の学習との重複チェック、費用と日程の確認点、申し込み前に比べるべき項目をまとめました。"},
    {"rel": "study-guides/suisen-juku-hikaku",
     "title": "推薦・総合型に塾は必要か｜費用相場と判断基準｜黒田塾",
     "desc": "推薦・総合型に塾は必要かを、必要な人と不要な人、費用の相場（専門塾・個別指導・オンライン）、比較の軸で整理します。黒田塾は書類1本3,000円の単発添削から試せます。"},
    {"rel": "study-guides/juku-ittemo-nobinai",
     "title": "塾に行っても伸びない理由｜5つの数字の点検法を東大卒が解説",
     "desc": "塾に行っても成績が上がらないときは、効果を5つの数字で測ります。量・質・時期の3つに原因を分け、授業を受けているだけになっていないか、塾に伝える3つを整理します。"},
    {"rel": "study-guides/ima-kara-maniau",
     "title": "今から始めて間に合う？受験勉強の始め方を東大卒が解説",
     "desc": "今から受験勉強を始めても間に合うかを、残り時間と科目数から考えます。高2・高3・夏以降の時期別に最初にやる3つ、直前期に過去問から入る進め方、間に合わなくなる典型例を整理します。"},
    {"rel": "study-guides/chihou-online-strategy",
     "title": "地方から東大・京大・早慶へ｜情報格差を埋めるオンライン戦略",
     "desc": "地方から東大・京大・早慶を目指すとき、差が出やすいのは受験情報・答案添削の機会・過去問演習のペース管理です。その差をオンラインでどう埋めるか、週次運用例と記述添削の体制まで整理します。"},
]

# ---------------------------------------------------------------------------
# B. 著者ボックス（サイト既存の author-profile と同一文面）
# ---------------------------------------------------------------------------
AUTHOR_BOX = (
    '<section id="author-profile"><h2>この記事の著者</h2><p>黒田清友（東京大学教育学部卒、黒田塾代表）。'
    '東京大学文科二類に現役合格し、プロ講師として累計50人以上の生徒を指導してきました。'
    '合格実績は東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・医学部・難関中学・外国語大学など多数です。'
    '教育メディア「<a href="https://np-schools.com/news/29554/" rel="noopener" target="_blank">みんなの学校新聞</a>」'
    'で学習コラムを連載しています。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>'
)
AUTHOR_PAGES = [
    "", "juku", "faq", "for-parents", "review", "cases",
    "online-tutoring", "university-exam", "todai-juku", "specialty/futoukou-tsushin",
]

# ---------------------------------------------------------------------------
# C. AIO要点ボックス（最初のH2直後・結論40〜60字）
# ---------------------------------------------------------------------------
AIO: list[dict] = [
    {"rel": "juku", "point": "塾選びで差がつくのは授業の時間数ではなく、計画・添削・進捗確認まで担当が一貫しているかどうかです。"},
    {"rel": "faq", "point": "料金は月額5プランで入塾金はなく、無料相談は45分です。迷ったら料金と受講の仕組みから確認してください。"},
    {"rel": "for-parents", "point": "保護者の役割は管理ではなく、状況に合う入口を選ぶことです。学年と困りごとから必要な支援を整理します。"},
    {"rel": "online-tutoring", "point": "オンライン塾は、教室に通わず授業・学習計画・答案添削までをオンラインで受ける塾で、通塾時間ゼロが特徴です。"},
    {"rel": "university-exam", "point": "伸びない原因は量・質・計画のどこかにあります。まず原因を分けることが、大学受験の立て直しの第一歩です。"},
    {"rel": "specialty/futoukou-tsushin", "point": "不登校・通信制からでも、現在地の把握と段階的な学習計画で大学受験は目指せます。学習支援の範囲で伴走します。"},
    {"rel": "specialty/tenjuku", "point": "転塾の判断は、合わない理由が環境か方法かで変わります。理由を分けてから、移る・補う・続けるを選んでください。"},
    {"rel": "materials", "point": "教材は、必要な科目と範囲だけを選ぶのが原則です。黒田塾の教材プランと価格を、買い方とあわせて確認できます。"},
    {"rel": "learning-check", "point": "無料学習チェックでは、英語・数学・中学受験・学習計画の現在地を確かめ、次にやることを絞れます。"},
    {"rel": "junior-homework-support", "point": "中学受験の宿題は、量をこなすより優先順位を付けることで回ります。算数を中心に塾の宿題の整理を支援します。"},
]


def apply_meta(w: D.W) -> None:
    for spec in META:
        f = D.page(spec["rel"]) if spec["rel"] else PUBLIC / "index.html"
        raw = w.read(f)
        new = raw
        old_title = D.title_of(raw)
        if old_title != spec["title"]:
            new = D.replace_title(new, old_title, spec["title"])
        old_desc = D.desc_of(raw)
        if old_desc != spec["desc"]:
            assert old_desc and new.count(old_desc) >= 1, f"{spec['rel']}: desc not found"
            new = new.replace(old_desc, spec["desc"])
        if new != raw:
            w.put(f, D.bump(new), "r190 メタ改革")


def apply_author(w: D.W) -> None:
    for rel in AUTHOR_PAGES:
        f = D.page(rel) if rel else PUBLIC / "index.html"
        raw = w.read(f)
        if 'id="author-profile"' in raw:
            continue
        assert raw.count("</main>") == 1, f"{rel or '(top)'}: </main> count != 1"
        new = raw.replace("</main>", AUTHOR_BOX + "</main>")
        w.put(f, D.bump(new), "r190 著者ボックス")


def apply_aio(w: D.W) -> None:
    for spec in AIO:
        f = D.page(spec["rel"])
        raw = w.read(f)
        if 'class="summary-box' in raw:
            continue  # 適用済み相当（冪等）
        box = ('<div class="summary-box"><strong>この記事の要点</strong><ul><li>'
               + spec["point"] + "</li></ul></div>")
        m = re.search(r"</h2>", raw)
        assert m, f"{spec['rel']}: no </h2>"
        new = raw[: m.end()] + box + raw[m.end():]
        w.put(f, D.bump(new), "r190 AIO要点ボックス")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    for spec in META:
        t, d = spec["title"], spec["desc"]
        assert 12 <= len(t) <= 40, f"title length {len(t)}: {t}"
        assert 60 <= len(d) <= 130, f"desc length {len(d)}: {spec['rel']}"
    for spec in AIO:
        assert 40 <= len(spec["point"]) <= 60, f"point length {len(spec['point'])}: {spec['rel']}"

    w = D.W(check=args.check)
    apply_meta(w)
    apply_author(w)
    apply_aio(w)

    if args.check:
        if w.changed:
            print(f"check: {len(w.changed)} file(s) would change")
            return 1
        print("check: no changes pending")
        return 0
    for p, content in w.changed.items():
        p.write_text(content, encoding="utf-8")
    print(f"applied: {len(w.changed)} file(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
