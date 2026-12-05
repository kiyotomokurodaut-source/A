#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r133 (2026-12-06): Pickle 64観点実測分析に沿うSEO改善ウェーブ。冪等。

正本: ~/workspace/seo-sprint/ranking-analysis-64points-2026-12-06.md
- A. CTR改善: 5〜10位で表示が多いのにクリックほぼゼロのクエリの受けページ
  title / meta description を書き換え（TITLE 12〜40字・DESC 60〜130字）。
- B. 「あと一歩」の受け皿強化: 日東駒専（7.2位/6.0位）・ICU（9.0位）の
  専門ページへ、冒頭の結論ボックス・比較表・FAQ+2問（JSON-LD同期）。
  r129-trust（実績・進め方）とは重複しない内容にする。
- C. 新分野への内部リンク網: トップ・/university-exam/・/specialty/ から
  不登校・発達障害・塾なし系ページへ分野語アンカーでリンク追加。
- D. 用語集の未登録対策: 「クロール済み・インデックス未登録」の用語
  11ページへ、テンプレートでない固有の加筆（具体例・似た用語との違い・
  次に取る行動・専門ページへのリンク）を sec-6 として新設。

検証できない数値（足切り点・合格最低点・配点など）は書かない。
料金・実績の新規主張はしない。

    python3 tools/r133_ranking_analysis.py
"""
from __future__ import annotations

import html as htmllib
import json
import re
from pathlib import Path

PUBLIC = Path(__file__).resolve().parents[1] / "public"
TODAY = "2026-12-06"
TODAY_JA = "2026年12月6日"
TITLE_MIN, TITLE_MAX = 12, 40
DESC_MIN, DESC_MAX = 60, 130

CHANGED: list[str] = []
SKIPPED: list[str] = []


def bump(raw: str) -> str:
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                 f'<meta content="{TODAY}" name="last-modified"/>', raw)
    raw = re.sub(r'"dateModified":\s*"\d{4}-\d{2}-\d{2}"',
                 f'"dateModified":"{TODAY}"', raw)
    raw = re.sub(r'(更新日：\s*)<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JA}</time>', raw)
    raw = re.sub(r'(更新日：)\d{4}年\d{1,2}月\d{1,2}日', rf'\g<1>{TODAY_JA}', raw)
    raw = re.sub(r'(\| 更新日：\s*)\d{4}年\d{1,2}月\d{1,2}日', rf'\g<1>{TODAY_JA}', raw)
    return raw


def get_title(raw: str) -> str:
    m = re.search(r"<title>(.*?)</title>", raw, re.S)
    return htmllib.unescape(m.group(1)) if m else ""


def get_desc(raw: str) -> str:
    m = re.search(r'<meta content="([^"]*)" name="description"/>', raw)
    return htmllib.unescape(m.group(1)) if m else ""


def replace_title(raw: str, old: str, new: str) -> str:
    out = raw.replace(f"<title>{htmllib.escape(old, quote=False)}</title>",
                      f"<title>{new}</title>")
    out = out.replace(f"<title>{old}</title>", f"<title>{new}</title>")
    for q in (old, htmllib.escape(old)):
        out = out.replace(f'content="{q}"', f'content="{new}"')
        out = out.replace(f'"name":"{q}"', f'"name":"{new}"')
        out = out.replace(f'"name": "{q}"', f'"name": "{new}"')
        out = out.replace(f'"headline":"{q}"', f'"headline":"{new}"')
        out = out.replace(f'"headline": "{q}"', f'"headline": "{new}"')
    return out


def replace_desc(raw: str, old: str, new: str) -> str:
    out = raw.replace(f'content="{old}"', f'content="{new}"')
    out = out.replace(f'content="{htmllib.escape(old)}"', f'content="{new}"')
    out = out.replace(f'"description":"{old}"', f'"description":"{new}"')
    out = out.replace(f'"description": "{old}"', f'"description": "{new}"')
    return out


def load(rel: str) -> tuple[Path, str]:
    f = PUBLIC / rel
    return f, f.read_text(encoding="utf-8")


def save(f: Path, rel: str, raw: str, orig: str) -> None:
    if raw != orig:
        f.write_text(raw, encoding="utf-8")
        CHANGED.append(rel)
    else:
        SKIPPED.append(rel)


# ---------------------------------------------------------------- A. CTR
# (rel, new_title, new_desc) — 旧title/descはファイルから取得して置換する。
CTR_PAGES = [
(
"study-guides/kyotsu-2027-yoso/index.html",
"共通テスト2027｜日程・難易度予想と科目別の対策の順番｜黒田塾",
"2027年度共通テストの日程・時間割と、2026年度の平均点から読む難易度予想、科目別の対策の順番を整理します。新課程3年目に狙われる単元、予想問題の使い方、いまから本番までにやることまでまとめました。",
),
(
"study-guides/kijutsu-kakenai/index.html",
"記述問題の書き方｜書けない原因3つと答案の組み立て方｜黒田塾",
"記述問題が書けない原因を、根拠の拾い方・構成・表現の3段階に分けて解説します。答案の組み立て手順、添削の受け方と書き直しの進め方まで、国語・英語・数学・小論文に共通する記述の型を整理しました。",
),
(
"terms/heigan/index.html",
"併願とは｜何校受ける？決め方と専願との違い・日程管理｜黒田塾",
"併願とは、複数の大学・方式を受験して結果を見て進学先を選ぶ受験の組み方です。何校受けるかの決め方、専願との違い、合格発表と入学手続期限の管理で失敗しないための確認点を整理します。",
),
(
"study-guides/kyutei-towa/index.html",
"旧帝大とは｜7大学の一覧・入試の共通点と目指し方の順番｜黒田塾",
"旧帝大（旧七帝大）とは、北海道・東北・東京・名古屋・京都・大阪・九州の7大学です。7大学の一覧と設立の順、共通テストと記述式の二次試験という入試の共通点、大学ごとの違い、目指すときの準備の順番を整理します。",
),
(
"terms/naishin-ten/index.html",
"内申・内申点とは｜評定平均との違いと推薦での使われ方｜黒田塾",
"内申・内申点は主に高校受験で使われる数値で、大学受験では評定平均と調査書が資料になります。2つの違い、高校生が見るべき数字、推薦入試の出願要件や校内選考での使われ方を整理します。",
),
(
"terms/chosasho/index.html",
"調査書とは｜何が書かれる？推薦で見られる項目と準備｜黒田塾",
"調査書とは、高校が作成して大学へ提出する、評定・出欠・活動記録を記載した書類です。何が書かれるか、推薦入試でどう見られるか、本人が事前にできる準備と、直前では変えられない点の見極めを整理します。",
),
(
"terms/koto-shimon/index.html",
"口頭試問とは｜面接との違い・聞かれる内容と対策の進め方｜黒田塾",
"口頭試問とは、試験官の質問に口頭で答える形式の学力試験です。面接との違い、聞かれる内容の型、答え方の組み立てと対策の進め方を、総合型選抜や学校推薦型選抜で実施される場面に沿って整理します。",
),
(
"terms/sengan/index.html",
"専願とは｜辞退できない理由と併願との違い・決める前に｜黒田塾",
"専願とは、合格した場合にその大学へ入学することを条件として出願する方式です。辞退できない理由、併願との違い、指定校推薦・公募推薦・総合型選抜での扱いと、出願を決める前に確認すべき点を整理します。",
),
(
"study-guides/mock-e-hantei-recovery/index.html",
"模試E判定から逆転する方法｜失点の内訳と優先順位の決め方｜黒田塾",
"模試でE判定が出たときの巻き返し方を解説します。判定を科目ごとの失点の内訳として読み直す方法、失点原因の分類、優先順位の決め方、週単位の計画への落とし込みまで、逆転に向けた手順を整理します。",
),
(
"study-guides/keio-keizai-a/index.html",
"慶應経済A方式とは｜B方式との違いと3科目の配分の決め方｜黒田塾",
"慶應義塾大学経済学部のA方式（英語・数学・小論文）の対策を整理します。B方式との違いと選び方、数学の出題の性格、小論文の備え、3科目の配分をどう決めるかまでをまとめました。",
),
(
"study-guides/kanbun-kuho/index.html",
"漢文句法の覚え方｜基本句形の一覧・返り点と書き下しの手順｜黒田塾",
"漢文句法の覚え方を、否定・受身・使役などの基本句形の整理、返り点と書き下しの手順、重要語と古文とのつながり、白文への応用まで解説します。共通テストで漢文を得点源にするための土台の作り方を整理します。",
),
(
"study-guides/todai-english-time-allocation/index.html",
"東大英語の時間配分解く順番と120分の使い方｜黒田塾",
"東大英語120分の時間配分を、解く順番の理由とともに、試験開始からの経過時刻つきの配分表で示します。リスニングの下読みの選び方、大問ごとの目安と見直しの確保、演習記録から自分用の配分へ直す方法まで解説します。",
),
]


def do_ctr() -> None:
    for rel, new_title, new_desc in CTR_PAGES:
        assert TITLE_MIN <= len(new_title) <= TITLE_MAX, (rel, len(new_title))
        assert DESC_MIN <= len(new_desc) <= DESC_MAX, (rel, len(new_desc))
        f, raw = load(rel)
        orig = raw
        old_title, old_desc = get_title(raw), get_desc(raw)
        if old_title == new_title and old_desc == new_desc:
            SKIPPED.append(rel)
            continue
        if old_title and old_title != new_title:
            raw = replace_title(raw, old_title, new_title)
        if old_desc and old_desc != new_desc:
            raw = replace_desc(raw, old_desc, new_desc)
        raw = bump(raw)
        save(f, rel, raw, orig)


# ---------------------------------------------------------------- B. 受け皿
def sync_faq_jsonld(raw: str, qa_pairs: list[tuple[str, str]]) -> str:
    """FAQPage JSON-LD の mainEntity へ Q&A を追加する（r123方式・冪等）。"""
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S):
        block = m.group(1)
        if '"FAQPage"' not in block:
            continue
        try:
            data = json.loads(block)
        except Exception:
            print("  !! JSON-LD parse failed, skip schema sync")
            return raw
        if json.dumps(data, ensure_ascii=False, separators=(",", ":")) != block:
            print("  !! JSON-LD serialization not faithful, skip schema sync")
            return raw
        nodes = data.get("@graph", [data]) if isinstance(data, dict) else []
        faq_node = next((n for n in nodes if isinstance(n, dict)
                         and n.get("@type") == "FAQPage"), None)
        if faq_node is None:
            print("  !! FAQPage node not found")
            return raw
        existing = {q.get("name") for q in faq_node.get("mainEntity", [])}
        added = False
        for q, a in qa_pairs:
            if q in existing:
                continue
            faq_node.setdefault("mainEntity", []).append(
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": a}})
            added = True
        if added:
            new_block = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
            raw = raw[:m.start(1)] + new_block + raw[m.end(1):]
        return raw
    print("  !! FAQPage JSON-LD block not found")
    return raw


def append_faq_details(raw: str, qa_pairs: list[tuple[str, str]]) -> str:
    """<section id="faq"> 内の details.answer-box へ Q&A を追加し JSON-LD も同期。"""
    new_items = "".join(
        f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
        for q, a in qa_pairs
        if f"<summary>{q}</summary>" not in raw
    )
    if new_items:
        m = re.search(r'(<section id="faq">.*?)</section>', raw, re.S)
        if not m:
            print("  !! faq section not found")
            return raw
        raw = raw[:m.end(1)] + new_items + raw[m.end(1):]
    return sync_faq_jsonld(raw, qa_pairs)


def do_specialty(rel: str, box: str, compare: str, faq: list) -> None:
    f, raw = load(rel)
    orig = raw
    # 1) 冒頭の結論ボックス: intro段落の直後
    if 'id="r133-point"' not in raw:
        m = re.search(r'(<p class="intro">.*?</p>)', raw, re.S)
        if m:
            raw = raw[:m.end(1)] + box + raw[m.end(1):]
        else:
            print(f"  !! intro not found: {rel}")
    # 2) 比較表: FAQ節の直前 + 目次へ追加
    if 'id="r133-compare"' not in raw:
        i = raw.find('<section id="faq">')
        if i >= 0:
            raw = raw[:i] + compare + raw[i:]
        toc_anchor = '<li><a href="#faq">'
        j = raw.find(toc_anchor)
        if j >= 0:
            label = "進め方の比較" if "nitto" in rel else "方式ごとの準備"
            raw = raw[:j] + f'<li><a href="#r133-compare">{label}</a></li>' + raw[j:]
    # 3) FAQ追加 + JSON-LD同期
    raw = append_faq_details(raw, faq)
    raw = bump(raw)
    save(f, rel, raw, orig)


NITTO_BOX = (
    '<div class="summary-box" id="r133-point"><strong>先に結論：日東駒専の塾選びで見るべき3点</strong><ul>'
    "<li>日東駒専の合否は難問ではなく、教科書〜標準レベルの取りこぼしで決まります。対策の中心は「知識の穴を潰す順番」です。</li>"
    "<li>4大学で出題形式や科目の扱いが違うため、おすすめの進め方は第一志望の形式を確認してから決まります。</li>"
    "<li>塾を比べるときは、授業の時間数ではなく「答案を見て穴を特定し、週単位で計画を組み替えるか」で判断してください。</li>"
    "</ul></div>"
)

NITTO_COMPARE = (
    '<section id="r133-compare"><h2>日東駒専対策の進め方を比べる｜集団授業・映像授業・個別指導の違い</h2>'
    "<p>日東駒専を目指す場合、どの形式の指導を受けるかで「基礎の穴への対処の仕方」が変わります。一般的な違いを整理します。どの形式が合うかは、現在の答案で穴がどこにあるかによって決まります。</p>"
    '<table><thead><tr><th>比べる観点</th><th>集団授業（予備校）</th><th>映像授業</th><th>個別指導（黒田塾）</th></tr></thead><tbody>'
    "<tr><td>基礎の穴の特定</td><td>クラス全体の進度が基準。自分の穴は自分で見つける必要がある</td><td>単元を選んで視聴できるが、穴の診断は自己判断になる</td><td>答案を直接見て、科目・単元ごとに穴の場所と潰す順番を決める</td></tr>"
    "<tr><td>志望校の形式への対応</td><td>大学群単位のコースが中心で、学部ごとの形式差は自分で補う</td><td>形式別の講座はあるが、演習の配分は自己管理になる</td><td>第一志望の形式に合わせて、過去問演習の配分を計画に入れる</td></tr>"
    "<tr><td>計画の組み替え</td><td>カリキュラムは固定。遅れの調整は自己責任になりやすい</td><td>視聴ペースは自由な分、遅れに気づきにくい</td><td>面談のたびに答案と計画を並べ、次の一週間で潰す穴を更新する</td></tr>"
    "<tr><td>併願校への対応</td><td>併願校の形式差は自分で管理する</td><td>同上</td><td>基礎の共通部分と形式の差分を分け、第一志望を軸に配分を決める</td></tr>"
    "</tbody></table>"
    "<p>集団授業や映像授業が合うのは、自分の穴の場所がすでに分かっていて、進度を自分で管理できる人です。穴の場所が曖昧なまま演習量だけ増やすと、点が安定しません。黒田塾は、まず答案から穴を特定することに時間を使う形の個別指導です。</p></section>"
)

NITTO_FAQ = [
    (
        "日東駒専の塾は、いつから通い始めるのがよいですか？",
        "基礎の穴は、学年が上がるほど他の単元と絡んで直しにくくなります。高2のうちに単元ごとの穴を特定できれば、高3では志望校の形式に合わせた演習へ素早く移れます。高3からでも、残り期間で潰せる穴の範囲を答案から診断して順番を決めます。",
    ),
    (
        "日東駒専の過去問は、いつから解き始めますか？",
        "基礎が固まった科目から段階的に入れます。最初は制限時間を意識しすぎず、形式の確認と「知っているはずの問題を落としていないか」の点検に使い、直前期に時間を計った演習へ移行します。全科目一斉に始めるのではなく、科目ごとに開始時期をずらすのが基本です。",
    ),
]

ICU_BOX = (
    '<div class="summary-box" id="r133-point"><strong>先に結論：ICU対策で先に決めるべき3点</strong><ul>'
    "<li>ICUは選抜方式によって選考内容が大きく異なります。対策の出発点は、募集要項で自分の方式の科目と配点を確認することです。</li>"
    "<li>英語は、単語や文法の知識量よりも、長文とリスニングを時間内に処理する読み方と時間配分で得点が安定します。</li>"
    "<li>小論文・面接型の準備は短期間では仕上がらないため、英語の学習と並行して早い時期から少しずつ入れる設計が必要です。</li>"
    "</ul></div>"
)

ICU_COMPARE = (
    '<section id="r133-compare"><h2>ICUの選抜方式ごとに、準備の中心は変わる</h2>'
    "<p>ICU（国際基督教大学）は、方式によって選考の材料と準備の中心が異なります。概要を整理します。具体的な科目・配点・日程は年度で変わるため、必ず最新の募集要項で確認してください。</p>"
    '<table><thead><tr><th>方式</th><th>主な選考の材料</th><th>準備の中心</th></tr></thead><tbody>'
    "<tr><td>一般選抜</td><td>学力試験（英語を中心とした教科の試験）</td><td>長文・リスニングの処理速度と時間配分。志望する学系で求められる科目の仕上げ</td></tr>"
    "<tr><td>総合型選抜</td><td>書類・小論文・面接など（方式の定めによる）</td><td>志望理由と学びの計画の言語化。小論文で考えを組み立てる練習</td></tr>"
    "<tr><td>学校推薦型選抜</td><td>学校長の推薦と書類・面接など（方式の定めによる）</td><td>評定を含む高校での記録の確認と、面接で学びの方向を説明する準備</td></tr>"
    "</tbody></table>"
    "<p>どの方式でも共通するのは、英語の運用力と思考を言葉にする力が土台になることです。方式を決めずに一般的な対策を続けると、準備の比重を間違えます。黒田塾では、要項の確認結果をもとに、方式ごとに科目配分と週の計画を設計します。</p></section>"
)

ICU_FAQ = [
    (
        "ICU対策は、いつから始めるのがよいですか？",
        "英語の運用力と、考えを文章や言葉で組み立てる力は、積み上げに時間がかかります。高2までに英語の読み方の土台を作り、高3では方式に合わせた演習と小論文・面接の準備へ比重を移す流れが基本です。高3からでも、要項の確認と現在地の診断から優先順位を決めます。",
    ),
    (
        "ICUの英語対策は、共通テストの英語対策と何が違いますか？",
        "共通テストは限られた時間で多くの情報を処理する形式が中心ですが、ICUでは長文の内容を深く読み取り、考えを表現する場面も想定した準備が必要です。単語・文法の土台は共通しますが、演習では長文の読み方と時間配分の設計がより重要になります。具体的な形式は募集要項と大学の公開情報で確認します。",
    ),
]
# ---------------------------------------------------------------- C. 内部リンク
def do_links() -> None:
    # トップ: guide-links 内、/hattatsu/ リンクの直後に「塾なし」を追加
    rel = "index.html"
    f, raw = load(rel)
    orig = raw
    anchor = '<a href="/hattatsu/">発達障害・グレーゾーンの子の学習支援</a>'
    add = '<a href="/daigaku-juken/juku-nashi/">塾なしで大学受験する進め方</a>'
    if "juku-nashi" not in raw and anchor in raw:
        raw = raw.replace(anchor, anchor + add, 1)
    raw = bump(raw)
    save(f, rel, raw, orig)

    # /university-exam/: 学習環境リンク節へ1文追加
    rel = "university-exam/index.html"
    f, raw = load(rel)
    orig = raw
    marker = "整理しています："
    add_sentence = (
        "あわせて、不登校のまま受験を考える場合は<a href=\"/futoko/\">不登校の子の学習支援と受験の進め方</a>、"
        "発達障害・グレーゾーンの特性に合わせた進め方は<a href=\"/hattatsu/\">発達障害の学習支援</a>、"
        "不登校・通信制からの受験全体の設計は<a href=\"/specialty/futoukou-tsushin/\">不登校・通信制からの大学受験</a>、"
        "塾に通わずに進める場合は<a href=\"/daigaku-juken/juku-nashi/\">塾なしの大学受験</a>で整理しています。"
    )
    if "r133-links" not in raw and marker in raw:
        # 既存文の末尾（。</p>）の直前に追記文を差し込む
        idx = raw.find(marker)
        end = raw.find("。</p>", idx)
        if end >= 0:
            raw = raw[:end + 1] + "<!-- r133-links -->" + add_sentence + raw[end + 1:]
    raw = bump(raw)
    save(f, rel, raw, orig)

    # /specialty/: 状況別カード群へ3カード追加（保健室登校カードの後）
    rel = "specialty/index.html"
    f, raw = load(rel)
    orig = raw
    cards = (
        '<article class="r9-card"><h3><a href="/futoko/">不登校の学習支援と受験</a></h3>'
        "<p>登校の負担を前提にしない学習の進め方と、卒業資格・進学経路の確認を整理する、不登校の生徒向けの案内です。</p></article>"
        '<article class="r9-card"><h3><a href="/hattatsu/">発達障害の学習支援</a></h3>'
        "<p>発達障害・グレーゾーンの特性に合わせて、学習の量と進め方を設計する学習支援の案内です。支援は学習の範囲で行います。</p></article>"
        '<article class="r9-card"><h3><a href="/daigaku-juken/juku-nashi/">塾なしで大学受験</a></h3>'
        "<p>塾に通わず独学で大学受験を進める場合の、計画の立て方とつまずきやすい点を整理した案内です。</p></article>"
    )
    if 'href="/daigaku-juken/juku-nashi/"' not in raw:
        m = re.search(r'(<article class="r9-card"><h3><a href="/specialty/futoukou-hokenshitsu/">.*?</article>)', raw, re.S)
        if m:
            raw = raw[:m.end(1)] + "<!-- r133:links -->" + cards + raw[m.end(1):]
        else:
            print("  !! futoukou-hokenshitsu card not found")
    raw = bump(raw)
    save(f, rel, raw, orig)


# ---------------------------------------------------------------- D. 用語集
# slug -> (目次ラベル, 見出し, 本文HTML)
TERM_ADDITIONS = {
    "sengan": (
        "専願の具体例と決め方",
        "専願の具体例：指定校推薦で出願が決まるまでの流れ",
        "<p>具体例で見ます。指定校推薦の枠が高校に示され、校内選考で出願者が決まると、その時点で「合格したら入学する」ことが事実上確定します。大学の選考はその後にありますが、進学先を選ぶ余地は校内選考の前にしかありません。専願は「第一志望かどうか」という気持ちの問題ではなく、出願の条件そのものです。</p>"
        "<p>併願との違いが効いてくるのは、一般選抜との日程の重なりです。専願で秋に合格が決まれば、冬の一般選抜に向けた勉強は不要になります。逆に、専願の出願を迷っている段階では、一般選抜の勉強を止めないことが安全です。次に取る行動は2つです。志望校の募集要項で「合格した場合は入学すること」という条件の文言を確認すること、そして家族と「合格したら入学する」意思を共有しておくことです。方式ごとの進め方は<a href=\"/specialty/suisen/\">学校推薦型選抜の対策</a>、併願校全体の組み方は<a href=\"/study-guides/heiganko-kimekata/\">併願校の決め方</a>で扱っています。</p>",
    ),
    "koto-shimon": (
        "口頭試問の具体例と答え方",
        "口頭試問の具体例：質問にどう答えるか",
        "<p>具体例で見ます。口頭試問では、たとえば「この現象が起きる理由を、身の回りの例を使って説明してください」のように、知識そのものではなく説明の組み立てが問われます。答えが途中で詰まっても、知っている範囲で根拠を示しながら考えを進める過程自体が見られます。黙り込んでしまうことが一番の不利になります。</p>"
        "<p>面接との違いは、面接が「なぜこの大学・学部か」という動機を聞くのに対し、口頭試問は教科や専門の内容を聞く点です。小論文とも違い、その場で追加の質問が返ってくるため、書いた内容を暗記する準備では対応できません。次に取る行動は、志望分野の基礎用語を「声に出して1分で説明する」練習を始めることです。実施の有無と形式は大学で異なるため、<a href=\"/specialty/sogogata/\">総合型選抜の対策</a>とあわせて募集要項で確認してください。面接そのものの進め方は<a href=\"/terms/mensetsu/\">面接</a>のページで扱っています。</p>",
    ),
    "naishin-ten": (
        "内申と評定平均の具体例",
        "内申と評定平均の具体例：同じ「4」でも意味が違う",
        "<p>具体例で見ます。中学校の内申点は、たとえば「9教科の評定を都道府県の方式で合計する」といった換算で作られる、高校受験専用の点数です。一方、高校の評定「4」は換算されず、そのまま評定平均の一部として調査書に載り、大学の推薦入試の要件や校内選考の材料になります。同じ「成績の数字」でも、作られ方と使われ方がまったく異なります。</p>"
        "<p>混同が起きやすいのは、保護者の方が高校受験で経験した「内申」の感覚を、大学受験の話に持ち込む場面です。大学受験で「内申を上げたい」と言われたら、実際に上げるべきは高校の評定です。次に取る行動は、学校の進路資料を評定平均の表記で読み直し、志望校の要件が「全体の評定平均」か「特定科目の評定」かを確認することです。評定平均そのものの見方は<a href=\"/terms/hyotei-heikin/\">評定平均</a>、上げるための進め方は<a href=\"/study-guides/naishin-agekata/\">内申（評定）の上げ方</a>で扱っています。</p>",
    ),
    "chosasho": (
        "調査書の具体例と準備",
        "調査書の具体例：校内選考で見られる順番と、できる準備",
        "<p>具体例で見ます。学校推薦型の校内選考では、まず評定平均が出願要件を満たすかが入口になり、次に出欠の記録、部活動や資格などの活動記録が並べて見られます。評定が同じ水準の希望者が並んだ場合に、出欠や活動の記録が判断材料になることがあります。調査書は、試験当日の出来ではなく「3年間の記録そのもの」が資料になる書類です。</p>"
        "<p>成績証明書との違いは、成績証明書が科目の成績を示す書類であるのに対し、調査書は出欠や特別活動、指導上参考となる事項まで含む点です。本人ができる準備は、記録を作ることではなく、欠席が続く場合に理由の扱いを学校へ早めに確認することと、活動の記録が残る形（大会・検定・役職など）を意識することです。選抜での使われ方は<a href=\"/specialty/suisen/\">学校推薦型選抜の対策</a>、評定の見方は<a href=\"/terms/hyotei-heikin/\">評定平均</a>で扱っています。</p>",
    ),
    "sogogata-senbatsu": (
        "総合型選抜の具体例",
        "総合型選抜の具体例：同じ活動でも「接続」で評価が変わる",
        "<p>具体例で見ます。たとえば「地域の清掃ボランティアに参加した」という活動は、そのまま書けば実績の列挙で終わります。しかし「活動で高齢者の生活課題に触れた→福祉の仕組みに疑問を持った→志望学部の講義テーマとつながった」という接続が説明できると、志望理由書と面接の材料になります。総合型選抜で問われるのは実績の大きさより、この接続の具体性です。</p>"
        "<p>学校推薦型選抜との違いは、学校推薦型が評定と学校長の推薦を土台にするのに対し、総合型は本人の説明する力が中心になる点です。評定に強みがあれば学校推薦型、活動と学びの接続に強みがあれば総合型が合う傾向があります。次に取る行動は、手元の活動を「経験→気づき→学びたいこと」の3点でメモに書き出すことです。準備の進め方は<a href=\"/specialty/sogogata/\">総合型選抜の対策</a>、学校推薦型との使い分けは<a href=\"/terms/gakko-suisen-gata/\">学校推薦型選抜</a>で扱っています。</p>",
    ),
    "shiteiko-suisen": (
        "指定校推薦の具体例",
        "指定校推薦の具体例：枠が出てからでは遅い準備",
        "<p>具体例で見ます。高3の秋に志望大学の指定校枠が高校へ示されたとき、校内選考で比べられるのは、その時点までの評定平均です。枠が出てから評定を上げることはできないため、指定校推薦の対策は「枠がある大学を高3で選ぶこと」ではなく「高1・高2で評定を落とさないこと」が実体になります。枠の有無自体は高校によって決まり、選ぶことはできません。</p>"
        "<p>公募制の学校推薦型との違いは、公募制は要件を満たせばどの高校からでも出願できるのに対し、指定校制は枠のある高校の生徒だけが出願でき、関門が校内選考になる点です。次に取る行動は、進路指導室で「昨年度はどの大学・学部に枠があったか」を確認することです。枠の傾向が分かれば、評定をどの水準に置くべきかの目安になります。進め方は<a href=\"/specialty/suisen/\">学校推薦型選抜の対策</a>、方式全体の違いは<a href=\"/terms/gakko-suisen-gata/\">学校推薦型選抜</a>で扱っています。</p>",
    ),
    "gakko-suisen-gata": (
        "学校推薦型の具体例",
        "学校推薦型選抜の具体例：指定校制と公募制で準備が違う",
        "<p>具体例で見ます。指定校制では、関門は校内選考です。準備の中心は評定平均をそろえることと、欠席日数を増やさないことにあります。一方、公募制では要件を満たしたうえで、大学の選考（面接・小論文・学力検査など）で比べられます。同じ「学校推薦型」でも、指定校制は「高校の中での競争」、公募制は「大学の選考への対策」と、準備の形が変わります。</p>"
        "<p>総合型選抜との使い分けは、評定に強みがある人は学校推薦型、活動実績とその説明に強みがある人は総合型が軸になる傾向です。ただし、志望校がどちらの方式を実施しているかが先に決まります。次に取る行動は、志望校の入試方式一覧で「指定校制か公募制か」「評定の要件はいくつか」を確認することです。対策の進め方は<a href=\"/specialty/suisen/\">学校推薦型選抜の対策</a>、指定校制の詳細は<a href=\"/terms/shiteiko-suisen/\">指定校推薦</a>で扱っています。</p>",
    ),
    "tanisei": (
        "単位制の具体例",
        "単位制の具体例：1科目を取り直すときの動き",
        "<p>具体例で見ます。学年制では、年度末の結果によっては学年ごと留年になりますが、単位制では、修得できなかった科目だけを次の学期・年度に取り直します。たとえば数学の1科目が未修得でも、他の科目の単位はそのまま残り、卒業時期はその科目の取り直し方次第で決まります。「留年がない」代わりに、履修の組み方を自分で管理する責任が大きくなります。</p>"
        "<p>定時制との違いは、定時制が通学する時間帯の区分であるのに対し、単位制は単位の修得方法の仕組みだという点です。両方が組み合わさる学校もあります。次に取る行動は、学期ごとに「修得済みの単位数と、卒業までに残っている単位数」を学校と確認し、受験勉強の計画とは分けて一つのカレンダーで見ることです。通信制高校での単位の進み方は<a href=\"/specialty/tsushin-kou/\">通信制高校生の対策</a>、定時制そのものは<a href=\"/terms/teijisei-koko/\">定時制高校</a>で扱っています。</p>",
    ),
    "shutsugan-yoken": (
        "出願要件の具体例",
        "出願要件の具体例：「あと0.1」と資格の期限で起きる失敗",
        "<p>具体例で見ます。評定平均の要件が「全体で基準値以上」の大学と「特定の科目で基準値以上」の大学では、同じ評定でも出願できるかどうかが変わります。あと少し届かない場合に、高3の残りの定期テストで届く範囲かどうかは、早い段階で計算しなければ分かりません。もう一つの典型は資格です。英語検定などは「出願時点で有効なスコア・級」が求められることがあり、取得していても時期によって使えない場合があります。</p>"
        "<p>出願資格（卒業見込みなど、受験生としての身分の条件）との違いは、出願要件が方式ごとに定められる個別の条件だという点です。要件は方式単位で確認します。次に取る行動は、志望校ごとに「要件の一覧表」を作り、評定・資格・専願条件・推薦の要否を要項から写しておくことです。書類全体の流れは<a href=\"/terms/shutsugan-shorui/\">出願書類</a>、推薦方式の進め方は<a href=\"/specialty/suisen/\">学校推薦型選抜の対策</a>で扱っています。</p>",
    ),
    "futoko": (
        "不登校からの進学の具体例",
        "不登校からの進学の具体例：土台の作り方は3つある",
        "<p>具体例で見ます。進学の土台の作り方は大きく3つです。(1)現在の高校で卒業を目指す場合は、出席の扱い（保健室登校・別室登校・課題提出など）を学校と確認し、単位の見通しを先に立てます。(2)通信制高校へ移る場合は、転入学の時期と単位の引き継ぎを確認し、卒業までの期間を計算します。(3)高校に在籍せず高卒認定を使う場合は、認定試験の科目と、大学ごとの出願資格の扱いを確認します。どの経路でも、大学受験の勉強そのものは並行して進められます。</p>"
        "<p>「欠席が多いと調査書で不利になるのでは」という心配については、方式によって見られ方が異なります。一般選抜では学力試験が中心で、総合型選抜では事情とその後の取り組みを説明する余地があります。次に取る行動は、勉強の前に「卒業資格をどの経路で確保するか」を学校と確認することです。不登校・通信制からの受験設計は<a href=\"/specialty/futoukou-tsushin/\">不登校・通信制からの大学受験</a>、高卒認定そのものは<a href=\"/terms/kosotsu-nintei/\">高卒認定</a>で扱っています。</p>",
    ),
    "ten-nyugaku": (
        "転入学の具体例",
        "転入学の具体例：移る前に確認する3点",
        "<p>具体例で見ます。全日制から通信制へ移る場合、確認する順番は3つです。(1)前に修得した単位が何単位認められるか、(2)受け入れの時期と卒業までの期間、(3)移った直後の学習の空白をどう埋めるか、です。特に単位認定は学校の判断で幅があるため、「移れば何とかなる」ではなく、移る前に見通しを数値で持つことが卒業時期を守ります。</p>"
        "<p>編入学との違いは、在籍したまま移るのが転入学、退学して学籍のない状態から入り直すのが編入学だという点です。退学を先に済ませてしまうと、選考に落ちた場合に戻る場所がなくなるため、順番を間違えないことが大切です。次に取る行動は、現在の学校で成績証明書の発行手続きを確認し、転校先へ単位認定の見通しを問い合わせることです。通信制高校の仕組みは<a href=\"/terms/tsushinsei-koko/\">通信制高校</a>、移った後の受験設計は<a href=\"/specialty/tsushin-kou/\">通信制高校生の対策</a>で扱っています。</p>",
    ),
}


def do_terms() -> None:
    for slug, (toc_label, heading, body) in TERM_ADDITIONS.items():
        rel = f"terms/{slug}/index.html"
        f, raw = load(rel)
        orig = raw
        if 'id="sec-6"' not in raw:
            section = f'<section id="sec-6"><h2>{heading}</h2>{body}</section>'
            anchor = "<!-- r27:cro-mid:start -->"
            if anchor in raw:
                raw = raw.replace(anchor, section + anchor, 1)
            else:
                print(f"  !! r27 anchor not found: {rel}")
            toc_item = f'<li><a href="#sec-6">{toc_label}</a></li>'
            faq_toc = '<li><a href="#faq">よくある質問</a></li>'
            if faq_toc in raw and 'href="#sec-6"' not in raw:
                raw = raw.replace(faq_toc, toc_item + faq_toc, 1)
        raw = bump(raw)
        save(f, rel, raw, orig)


def main() -> int:
    do_ctr()
    do_specialty("specialty/nitto-komasen/index.html", NITTO_BOX, NITTO_COMPARE, NITTO_FAQ)
    do_specialty("specialty/icu/index.html", ICU_BOX, ICU_COMPARE, ICU_FAQ)
    do_links()
    do_terms()
    print(f"changed={len(CHANGED)}")
    for c in CHANGED:
        print(" ", c)
    print(f"skipped={len(SKIPPED)}")
    for s in SKIPPED:
        print(" ", s)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
