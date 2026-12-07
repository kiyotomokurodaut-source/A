#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第66弾: GSC実測にもとづく高表示・低CTRページの title / description 最適化。

    python3 tools/s66_ctr.py            # 実行（冪等）
    python3 tools/s66_ctr.py --check    # 書かずに適用状況だけ確認（未適用があれば exit 1）

根拠（2026-12-06 の64観点分析 reports/2026-12-06-50points-ranking-analysis.md）:
表示回数の73%が5〜10位に集中し、その位置のCTRは0.3〜1.3%。順位を上げるより、
すでに出ている位置で押されるタイトル・説明に直すほうが速い。

対象の選び方（downloads/gsc_perf/ページ.csv・クエリ.csv）:
- 表示100回以上、平均掲載順位4〜12位、CTRおおむね2.5%未満のページを27本。
- 第63・64弾で直近titleを最適化した主戦場塾ページ（/specialty/march-juku/ 等）、
  第61弾がtitleを固定している /study-guides/kyotsu-english-time/ は対象外。
- GSCで実際に表示されている語（記述・併願・内申・調査書・口頭試問・専願・e判定・
  東大英語 時間配分・共通テスト 2027・冬休み 中学生 など）を前半に置き、
  検索者がクリックしたくなる判断軸・数値・便益を足す。

変えるのは head の title / description と、それと対になる og・twitter・JSON-LD
（WebPage の name/description、Article・Service の headline/description）だけ。
H1・本文・料金・合格実績・方針には触れない。数値は各ページ本文にすでに書かれている
ものだけを使う（新しい事実は足さない）。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"

TITLE_MIN, TITLE_MAX = 12, 40
DESC_MIN, DESC_MAX = 60, 130

# rel -> (new title, new description)
HEAD: dict[str, dict[str, str]] = {
    "study-guides/kyotsu-2027-yoso": dict(
        new_t="共通テスト2027の日程・時間割｜難易度予想と科目別の狙い目｜黒田塾",
        new_d="2027年度（令和9年度）の共通テストは1月16日・17日。7教科21科目の時間割と、2026年度の平均点（物理45.55点・情報Ⅰ56.59点）から読む科目別の難易度予想、狙われる単元、予想問題の使い方まで整理します。",
    ),
    "study-guides/todai-english-time-allocation": dict(
        new_t="東大英語の時間配分｜120分の配分表と次へ進む時刻の決め方｜黒田塾",
        new_d="東大英語120分の配分を、試験開始からの経過時刻つきの表で示します。リスニングの時間帯を先に確保し、和訳から入って推敲の要る英作文・要約を中盤へ。大問別の目安と、記録から自分の配分に直す手順まで。",
    ),
    "study-guides/daigaku-12gatsu-kara": dict(
        new_t="大学受験は12月からでも間に合う？絞る科目と1日の組み方｜黒田塾",
        new_d="12月からでも間に合うかを、狙う試験と残り日数から判断します。共通テストに絞る科目の決め方、取る範囲の絞り方、1日の組み立て、私立一般選抜への接続まで、始める時期が遅い場合の現実的な設計を整理します。",
    ),
    "study-guides/kijutsu-kakenai": dict(
        new_t="記述問題が書けない原因は3つ｜答案の作り方と添削の受け方｜黒田塾",
        new_d="記述が書けないのは、根拠を拾う・要素を並べる・文章にするの3段階のどこかで止まっているからです。設問から本文に戻る手順、要素を並べてから書く構成、添削と書き直しの進め方を国語・英語・小論文共通で整理します。",
    ),
    "study-guides/kyotsu-kokugo": dict(
        new_t="共通テスト国語の時間配分｜第3問10分・古典35分の90分設計｜黒田塾",
        new_d="共通テスト国語（90分・200点・5大問）の配分を、大問別の目標時間で整理します。第3問を10分で処理して古典に35分を残す手順、解く順番3通りの選び方、過去問で配分を測る方法、2027年度の狙い目まで。",
    ),
    "study-guides/kyotsu-math-1a": dict(
        new_t="共通テスト数学Ⅰ・Aの時間配分｜取る大問と撤退ラインの決め方｜黒田塾",
        new_d="共通テスト数学Ⅰ・A（70分・100点・4大問）の配分を、大問別の目標時間と経過時刻で整理します。第3問で止まらない撤退ライン、解く順番、見直し5分の使い方、計算ミスを減らす手順までまとめました。",
    ),
    "study-guides/winter-chugakusei": dict(
        new_t="中学生の冬休みの勉強法｜学年別の優先順位と2週間の計画｜黒田塾",
        new_d="中学生の冬休みは、成績を上げるより苦手の持ち越しを止める2週間です。中1・中2は苦手単元の固め直し、中3は入試形式の演習と解き直しに絞る計画、宿題・部活と両立させるリズムの作り方を整理します。",
    ),
    "study-guides/kyotsu-kakomon": dict(
        new_t="共通テスト過去問は何年分・いつから｜新課程の解く順と記録法｜黒田塾",
        new_d="共通テストの過去問を何年分そろえ、いつから、どの順で解くかを整理します。軸は新課程の2025・2026年度。時間を計る条件、失点を4つに分ける記録法、公式の入手先、2027年度に気をつける点まで。",
    ),
    "study-guides/naishin-tarinai": dict(
        new_t="内申点が足りない高校受験｜当日点で挽回できる幅の測り方｜黒田塾",
        new_d="内申（調査書点）が足りないときは、まず足りない幅を換算後の点数で測ります。都道府県で違う内申と当日点の配分の確認、挽回できる範囲の見方、私立併願を含めた志望校の組み直しまでを整理します。",
    ),
    "study-guides/todai-ashikiri": dict(
        new_t="東大の足切りは何点？第一段階選抜の仕組みと目安の見方｜黒田塾",
        new_d="東大の第一段階選抜（足切り）は、科類ごとに共通テストの得点で判定されます。倍率の形で要項に示される基準、自己採点と前年の公表資料から目安を読む方法、出願判断と通過後の二次対策への切り替えを整理します。",
    ),
    "study-guides/kyotsu-rika": dict(
        new_t="共通テスト理科の選び方｜2科目の組み合わせと60分の配分｜黒田塾",
        new_d="共通テスト理科は発展4科目・基礎4科目から最大2科目。選び方と配点、2026年度の平均点（物理45.55点・地学44.29点）の振れ、60分の解く順、計算と実験考察で失点しない手順、2027年度の狙い目を整理します。",
    ),
    "study-guides/kyotsu-math-time": dict(
        new_t="共通テスト数学の時間配分｜ⅠA・ⅡBCの70分と撤退ライン｜黒田塾",
        new_d="共通テスト数学は数学①・②とも70分・100点。科目ごとに配分を分けて決める原則、見直しの時間を先に引く手順、3分で止まる判断、ⅠAとⅡBCそれぞれの配分早見への入口をまとめました。",
    ),
    "study-guides/keio-keizai-a": dict(
        new_t="慶應経済A方式｜B方式との選び方と3科目の配分の決め方｜黒田塾",
        new_d="慶應義塾大学経済学部のA方式（英語・数学・小論文）の対策を整理します。B方式（英語・地歴・小論文）との選び方、数学の出題の性格、小論文の備え、3科目の配分の決め方まで。科目の確定は募集要項で確認してください。",
    ),
    "terms/heigan": dict(
        new_t="併願とは｜専願との違いと入学手続の期限で決める組み方｜黒田塾",
        new_d="併願とは、複数の大学・方式を受けて合格した中から進学先を選ぶ受け方です。専願との違い、併願校を階段状に組む順番、入学手続締切と入学金の延納・分納で失敗しない管理のしかた、よくある誤解を整理します。",
    ),
    "terms/koto-shimon": dict(
        new_t="口頭試問とは｜面接との違いと、聞かれる内容・対策の順番｜黒田塾",
        new_d="口頭試問とは、試験官の質問に口頭で答える学力試験です。面接との違い、総合型・学校推薦型や理系・医療系で問われる内容、基礎事項を声に出して説明できる状態にする対策の順番を整理します。",
    ),
    "study-guides/todai-listening": dict(
        new_t="東大英語リスニング｜聞こえない原因を4つに分ける復習手順｜黒田塾",
        new_d="東大英語のリスニング（約30分）で聞こえない原因を、音の認識・意味理解・情報保持・選択肢処理の4つに分解。スクリプトでの原因特定、失点した位置だけを聞き直す復習、本番のメモの型と先読みの決め方を解説します。",
    ),
    "study-guides/kyotsu-1month-left": dict(
        new_t="共通テストまで1ヶ月｜やることは選別、科目の優先順位｜黒田塾",
        new_d="残り1ヶ月は、新しい参考書を増やす時期ではなく科目を選別する時期です。伸びる余地と志望校の配点から優先順位を付け、やめることを先に決める手順、4週の型、直前1週間に残すことを整理します。",
    ),
    "study-guides/kanbun-kuho": dict(
        new_t="漢文句法の覚え方｜返り点・書き下しの手順と基本句形の整理｜黒田塾",
        new_d="漢文が読めないのは、句法・語彙・読み順が分断されているためです。基本句形を形と意味のセットで覚え、返り点と書き下しを手順化し、重要語と古文をつないで共通テストで使える形にするまでを整理します。",
    ),
    "study-guides/winter-kou1": dict(
        new_t="高1の冬休みの勉強法｜先取りより基礎の穴を埋める2週間の計画｜黒田塾",
        new_d="高1の冬休みは、先取りより1学期・2学期の積み残しを埋める期間です。英語は単語と文法、数学は計算の正確さと典型問題の解き直しに絞り、始める時刻を固定して毎日の学習リズムを作る手順を整理します。",
    ),
    "university-exam": dict(
        new_t="大学受験の個別指導｜東大卒が答案と計画を見る月額24,000円〜｜黒田塾",
        new_d="大学受験の個別指導なら黒田塾。東大卒の黒田清友が、志望校の出題傾向と答案から課題を整理し、英語・数学・国語・社会・小論文の指導と学習計画を一人で担当します。入塾金なし、月額24,000円〜、全国対応、無料相談30分。",
    ),
    "study-guides/march-exam-subjects": dict(
        new_t="MARCHの受験科目｜学部・方式ごとの違いと募集要項での確認順｜黒田塾",
        new_d="MARCHの受験科目は大学名ではなく学部と方式で変わります。一般選抜の3科目型、数学を選べる学部、共通テスト利用方式の科目数を並べ、募集要項で確認する順番を表で整理します。",
    ),
    "terms/chosasho": dict(
        new_t="調査書とは｜記載される内容と、本人が直接書けない理由｜黒田塾",
        new_d="調査書とは、高校が作成して大学へ提出する書類で、評定・出欠・特別活動の記録が記載されます。書けるのは高校であり本人には変えられません。記載内容、評定平均との関係、推薦・総合型での使われ方、事前にできる準備を整理します。",
    ),
    "study-guides/hyotei-heikin": dict(
        new_t="評定平均の計算方法｜対象期間と足りないときの3つの選択肢｜黒田塾",
        new_d="評定平均は全科目の評定の合計÷科目数。小数第2位を四捨五入して小数第1位まで求めるのが一般的です。いつの成績までが対象かの確認と、足りないときの上げる・比重の小さい方式・一般選抜と併走の3択を整理します。",
    ),
    "terms/sengan": dict(
        new_t="専願とは｜辞退できない理由と出願前に確かめる期限｜黒田塾",
        new_d="専願とは、合格した場合にその大学へ入学することを条件とする出願方式です。併願との違い、辞退できない理由、指定校推薦との関係、出願前に日程表で確かめる期限と注意点を整理します。",
    ),
    "study-guides/suisen-fugoukaku": dict(
        new_t="推薦で不合格になったら｜残る方式と一般選抜への切り替え方｜黒田塾",
        new_d="推薦で不合格になっても、同じ大学の一般選抜など残っている方式は多くあります。方式と締切の一覧化、志望理由書・面接の準備の流用、出願校と科目の組み直しを、結果の当日から翌日に確認する順で整理します。",
    ),
    "study-guides/mock-e-hantei-recovery": dict(
        new_t="模試E判定からの巻き返し方｜失点の内訳から優先順位を決める｜黒田塾",
        new_d="E判定は合否の宣告ではなく、合格ラインまでの距離を科目ごとに合計した数字です。失点を3種類に分け、配点×伸びしろで取り戻す順番を決め、週の計画に落として次の模試で検証する手順を整理します。",
    ),
    "terms/kobosei-suisen": dict(
        new_t="公募制推薦とは｜指定校との違いと評定要件の読み方｜黒田塾",
        new_d="公募制推薦とは、大学が示す出願要件を満たせばどの高校からでも出願できる学校推薦型選抜です。指定校推薦との違い、評定平均などの要件の読み方、専願型と併願型の分かれ方を整理します。",
    ),
}


def width(s: str) -> int:
    return sum(2 if ord(c) > 0x2E7F else 1 for c in s)


# 2026-12-07 の公開マージ（第68弾）で、これら27ページの題名は origin/main の
# r148（14:10）と r151〜r153（20:00）が同日、本人の同じ指示でより新しく差し替えて
# 公開済みのため、第66弾の題名は採らない（brief「競合は origin 優先」）。
# 題名の効果測定のため6時間で再変更しない。ここを空にすれば従来どおり適用する。
SUPERSEDED: frozenset[str] = frozenset(HEAD)


def validate() -> None:
    problems: list[str] = []
    seen_t: dict[str, str] = {}
    seen_d: dict[str, str] = {}
    for rel, d in HEAD.items():
        t, x = d["new_t"], d["new_d"]
        if not TITLE_MIN <= len(t) <= TITLE_MAX:
            problems.append(f"{rel}: title {len(t)}字（{TITLE_MIN}-{TITLE_MAX}）")
        if width(t) > 66:
            problems.append(f"{rel}: title 表示幅 {width(t)}（>66）")
        if not DESC_MIN <= len(x) <= DESC_MAX:
            problems.append(f"{rel}: description {len(x)}字（{DESC_MIN}-{DESC_MAX}）")
        if len(x) > 120:
            problems.append(f"{rel}: description {len(x)}字（deep #122 は120字以下）")
        if t in seen_t:
            problems.append(f"{rel}: title が {seen_t[t]} と重複")
        if x in seen_d:
            problems.append(f"{rel}: description が {seen_d[x]} と重複")
        seen_t[t] = rel
        seen_d[x] = rel
    if problems:
        raise SystemExit("HEADの定義に誤り:\n  " + "\n  ".join(problems))


def set_meta(html: str, attr: str, key: str, value: str) -> tuple[str, bool]:
    """content が先、name/property が後のこのサイトの meta を、値だけ差し替える。"""
    pat = re.compile(
        r'<meta content="[^"]*" ' + attr + r'="' + re.escape(key) + r'"/>'
    )
    new = f'<meta content="{escape(value, quote=True)}" {attr}="{key}"/>'
    if pat.search(html):
        out = pat.sub(lambda _m: new, html, count=1)
        return out, out != html
    return html, False


def set_json_title_desc(
    html: str, url: str, title: str, desc: str, old_title: str, old_desc: str
) -> tuple[str, bool]:
    """ページ自身のノードだけを直す。

    WebPage は name/description を新しい値へ。Article・Service などの同じページの
    ノードは、いまの値が旧 title / 旧 description と一致するときだけ差し替える
    （サービス名など別の文言を上書きしない）。
    """
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    if not m:
        return html, False
    raw = m.group(1)
    data = json.loads(raw)
    changed = False
    for node in data.get("@graph", []):
        nid = node.get("@id", "")
        typ = node.get("@type", "")
        if not nid.startswith(url + "#"):
            continue
        if typ == "WebPage":
            if node.get("name") != title:
                node["name"] = title
                changed = True
            if node.get("description") != desc:
                node["description"] = desc
                changed = True
            continue
        if typ in {"Article", "BlogPosting", "NewsArticle"}:
            # 同じページの記事ノード。見出し・説明は head と一致させる。
            if "headline" in node and node["headline"] != title:
                node["headline"] = title
                changed = True
            if "description" in node and node["description"] != desc:
                node["description"] = desc
                changed = True
            continue
        # Service・DefinedTerm など、ページ名以外の name を持ちうるノードは
        # 旧 title / 旧 description と一致するときだけ差し替える。
        if node.get("headline") == old_title and node["headline"] != title:
            node["headline"] = title
            changed = True
        if node.get("name") == old_title and node["name"] != title:
            node["name"] = title
            changed = True
        if node.get("description") == old_desc and node["description"] != desc:
            node["description"] = desc
            changed = True
    if not changed:
        return html, False
    out_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return html[: m.start(1)] + out_json + html[m.end(1):], True


def apply_one(rel: str, d: dict[str, str], check: bool) -> str:
    path = PUBLIC / rel / "index.html"
    if not path.is_file():
        raise SystemExit(f"ページがない: {rel}")
    html = path.read_text(encoding="utf-8")
    orig = html
    url = f"{SITE}/{'' if rel == '' else rel + '/'}"

    m = re.search(r"<title>(.*?)</title>", html, re.S)
    if not m:
        raise SystemExit(f"titleがない: {rel}")
    old_title = m.group(1)
    md = re.search(r'<meta content="([^"]*)" name="description"/>', html)
    old_desc = md.group(1) if md else ""
    if m.group(1) != d["new_t"]:
        html = html[: m.start(1)] + escape(d["new_t"]) + html[m.end(1):]

    html, _ = set_meta(html, "name", "description", d["new_d"])
    html, _ = set_meta(html, "property", "og:description", d["new_d"])
    html, _ = set_meta(html, "name", "twitter:description", d["new_d"])
    html, _ = set_meta(html, "property", "og:title", d["new_t"])
    html, _ = set_meta(html, "name", "twitter:title", d["new_t"])
    html, _ = set_meta(html, "property", "og:image:alt", d["new_t"])
    html, _ = set_meta(html, "name", "twitter:image:alt", d["new_t"])
    html, _ = set_json_title_desc(
        html, url, d["new_t"], d["new_d"], old_title, old_desc
    )

    if html == orig:
        return f"skip (already): {rel}"
    if check:
        return f"would apply: {rel}"
    path.write_text(html, encoding="utf-8")
    return f"applied: {rel}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="書かずに未適用だけ表示")
    args = ap.parse_args()
    validate()

    results = [apply_one(rel, d, args.check) for rel, d in HEAD.items() if rel not in SUPERSEDED]
    applied = [r for r in results if r.startswith(("applied:", "would apply:"))]
    for r in results:
        if not r.startswith("skip"):
            print(" ", r)
    print(f"対象 {len(results)}ページ / 変更 {len(applied)} / 既適用 {len(results) - len(applied)}"
          f"（origin r148・r151〜r153 採用のため対象外 {len(SUPERSEDED)}ページ）")
    if args.check and applied:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
