#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第56弾: `/hikaku/coach-vs-kobetsu/`（学習コーチング塾と塾長直接指導の個別塾の選び方）。

    python3 tools/s56_hikaku.py            # 生成＋ピラーとサイトマップを更新
    python3 tools/s56_hikaku.py --check    # 生成せず、仕様だけ確認

* 他社名・他社の料金・評価は書かない。一般構造（学生コーチ中心の学習コーチング型と、
  塾長が全授業を担当するオンライン個別塾）を5軸で並べ、黒田塾は公開済みの事実だけを書く。
* 優劣を決めるページにはしない。「任せる範囲が自分に合うか」で選ぶ形に統一する。
* `/hikaku/` ピラーは仕様から再生成できる状態（2026-12-01時点で render と一致）なので、
  `HIKAKU_CHILDREN` に1本足して再生成し、記事一覧と CollectionPage.hasPart を同時に更新する。
* ローカル完結（pushしない）。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import s49_common as S49  # noqa: E402
import s51_common as S51  # noqa: E402
import s53_common as S53  # noqa: E402
import s53_hikaku_a as H1  # noqa: E402
from s53_common import MEXT_URL, checklist, tbl, td  # noqa: E402

HIKAKU = "/hikaku/"
PILLAR = "/hikaku/"

COACH_VS_KOBETSU: dict = {
    "path": "/hikaku/coach-vs-kobetsu/",
    "related": [
        (HIKAKU, "塾の形態比較（4形態と任せる範囲）"),
        ("/study-guides/coaching-vs-private-tutoring/", "受験コーチングと個別指導の違い"),
        ("/study-coaching/", "黒田塾の学習管理・受験コーチング"),
        ("/hikaku/kobetsu-getsu-souba/", "個別指導塾の月額相場の読み方"),
    ],
    "cluster": "hikaku",
    "crumbs": [("塾の形態比較", HIKAKU)],
    "crumb": "学習コーチング塾と塾長直接指導の個別塾",
    "title": "学習コーチング塾と塾長直接指導の個別塾の選び方｜黒田塾",
    "desc": ("学習コーチング塾（学生コーチ中心）と、塾長が全授業を担当するオンライン"
             "個別塾を、講師の質・添削の回数・総額・自習管理・向き不向きの5軸で比べます。"
             "契約前に確認する7項目もまとめました。"),
    "h1": "学習コーチング塾と塾長直接指導の塾は、5つの軸で選ぶ",
    "conclusion": (
        "学習コーチング塾と塾長直接指導の個別塾は、優劣ではなく「任せる範囲」で選びます。"
        "①誰が教えるか（講師の質・交代の有無）②答案を何通見てもらえるか（添削の回数）"
        "③初期費用を含めた年間総額④自習管理の頻度と相手⑤自分の止まり方に合うかの"
        "5軸で並べ、契約前に7項目を確認してください。黒田塾は塾長が全回を担当する"
        "オンライン個別塾の一つで、すべての家庭に向くわけではありません。"),
    "intro": [
        "「学習コーチング」と「塾長が教える個別塾」は、どちらが上という関係ではありません。"
        "毎日の自習を誰が管理するのか、答案を誰が見るのか、教える人が途中で代わるのか。"
        "任せる範囲が違うだけで、合う・合わないは家庭ごとに変わります。",
        "このページでは、2つの形態を同じ5つの軸で並べ、契約前に確認する7項目と、"
        "総額の作り方をまとめます。特定のサービス名や料金を挙げて評価することはしません。"
        "形態ごとの違いは一般構造として説明し、黒田塾については公開している事実だけを"
        "書きます。",
    ],
    "points": [
        "比べる軸は5つ。講師の質・添削の回数・総額・自習管理・向き不向き",
        "「誰が教えるか」と「誰が毎日見るか」を分けて確認する",
        "総額は月額×12＋初期費用＋オプションで作る。月額だけで比べない",
        "自習管理は毎日型と週1型で向き不向きが分かれる",
        "契約前に7項目（交代・返金・解約・追加費用など）を書面で確認する",
    ],
    "toc": [
        ("sec-1", "2つの形態の違い"),
        ("sec-2", "5つの比較軸"),
        ("sec-3", "講師の質と交代の有無"),
        ("sec-4", "添削の回数と返却"),
        ("sec-5", "総額の作り方"),
        ("sec-6", "自習管理の頻度と向き不向き"),
        ("sec-7", "契約前に確認する7項目"),
    ],
    "sections": (
        '<section id="sec-1"><h2>2つの形態の違い</h2>'
        "<p>学習コーチング型は、学生のコーチが中心になり、毎日の自習計画の改善と"
        "チャットでの質問対応を担う形が多く見られます。授業は映像教材や、"
        "別契約の個別指導で補う場合があります。塾長直接指導型は、教える人と"
        "計画を決める人が同じで、授業・面談・添削を一人が担当します。</p>"
        + "<h3>任せる範囲は、どう違う？</h3>"
        + tbl("任せる対象と、2つの形態の一般的な担い手",
              ["任せる対象", "学習コーチング型（一般構造）", "塾長直接指導型（一般構造）"],
              [22, 41, 37],
              [[td("毎日の自習計画", True), "学生コーチが日次で確認・修正", "塾長が週次で決め、日次は本人"],
               [td("授業（解法の説明）", True), "映像教材か別契約の個別指導", "塾長が全回を担当"],
               [td("答案の添削", True), "チャットで質問対応。添削は別料金のことがある", "授業か単発で添削。回数の上限はプランで決まる"],
               [td("進路・科目の設計", True), "コーチと保護者で相談", "塾長が面談で決定"]]),
        "<p>どちらの形も、サービスごとの差が大きい領域です。資料を取り寄せ、"
        "「誰が」「どの頻度で」を確認してください。4形態の全体像は"
        '<a href="/hikaku/">塾の形態比較</a>にまとまっています。</p>'
        "</section>"

        '<section id="sec-2"><h2>5つの比較軸</h2>'
        "<p>比べる軸を5つに固定すると、資料を並べたときに判断がぶれません。"
        "軸ごとに、確認する質問を1つ用意します。</p>"
        + tbl("5つの比較軸と、確認する質問",
              ["軸", "見るもの", "確認する質問"],
              [18, 34, 48],
              [[td("講師の質", True), "指導経験、担当科目、交代の有無", "「教える人は決まっていますか。代わることはありますか」"],
               [td("添削の回数", True), "答案を何通見るか、返却までの日数", "「月に何通まで見てもらえますか。返却は何日後ですか」"],
               [td("総額", True), "月額＋初期費用＋教材＋オプション", "「初年度の総額を、項目ごとに出してもらえますか」"],
               [td("自習管理", True), "頻度（毎日か週1か）と相手", "「自習の進捗は誰が、何曜日に確認しますか」"],
               [td("向き不向き", True), "自分の止まり方に合うか", "「計画が崩れたとき、どう直す前提ですか」"]]),
        "<p>5軸のうち、最初に決めるのは「向き不向き」です。他の4軸は、"
        "向き不向きが決まったあとの比較に使います。コーチングと個別指導の困りごと別の"
        "見分けは"
        '<a href="/study-guides/coaching-vs-private-tutoring/">受験コーチングと個別指導の違い</a>'
        "にまとまっています。</p>"
        "</section>"

        '<section id="sec-3"><h2>講師の質と交代の有無</h2>'
        "<p>講師の質は「学歴」より「同じ人が続くか」で見ます。毎回違う人が担当すると、"
        "前回の答案の直しが引き継がれません。</p>"
        + checklist([
            "教える人が決まっているか、交代の条件を書面で確認する",
            "担当科目と、その科目の答案を見た経験を聞く",
            "欠席時の振替が、同じ人で行われるかを確認する",
            "学生が担当する場合、指導の研修と確認の仕組みを聞く",
        ], "講師の質を確かめる4つ")
        + "<p>黒田塾は、代表の黒田清友（東京大学教育学部卒）が全回を担当し、"
        "講師の交代はありません。この点は"
        '<a href="/study-coaching/">学習管理・受験コーチングの案内</a>に'
        "書いています。</p>"
        "</section>"

        '<section id="sec-4"><h2>添削の回数と返却</h2>'
        "<p>添削は、回数と返却までの日数の両方で見ます。回数が多くても返却が遅いと、"
        "次の演習に間に合いません。</p>"
        + tbl("添削の見方（黒田塾の公開条件）",
              ["項目", "黒田塾の条件", "確認するときの注意"],
              [24, 38, 38],
              [[td("単発", True), "1答案3,000円（税込）", "科目は英語・数学・国語・社会・小論文"],
               [td("週1回のプラン", True), "月4通まで", "返却後に直す時間を確保できるか"],
               [td("週2・3回のプラン", True), "回数の制限なし", "回数より、直す時間が足りるか"],
               [td("返却", True), "申込み時に合意した期日まで", "期日を書面で決める"]]),
        "<p>他社の添削は、回数・科目・返却日数がサービスごとに違います。"
        "「答案1通あたりいくらか」に直して比べてください。"
        "添削だけで試す場合は"
        '<a href="/hikaku/kateikyoshi-juku/">家庭教師と塾の比較</a>も'
        "あわせて読むと、費用の作り方が分かります。</p>"
        "</section>"

        '<section id="sec-5"><h2>総額の作り方</h2>'
        "<p>総額は、月額×12に初期費用・教材・オプションを足して作ります。"
        "月額だけで比べると、初年度で数万円の差が出ます。</p>"
        + tbl("総額の計算式と、黒田塾の例",
              ["項目", "計算", "黒田塾の例（面談＋授業・週1回）"],
              [24, 32, 44],
              [[td("月額", True), "プランの月額", "54,990円（税込・月4セット）"],
               [td("12か月", True), "月額×12", "659,880円"],
               [td("年間一括", True), "月額×10（2か月分無料）", "549,900円"],
               [td("初期費用", True), "入会金・教材費", "入塾金はありません"],
               [td("オプション", True), "単発添削・スポット相談", "1答案3,000円／60分12,000円"]]),
        "<p>他社と比べるときは、同じ式で並べてください。"
        "文部科学省の学習費調査では、公立中学校の学習塾費は年額230,385円"
        "（支出した家庭の平均は約349,000円）と公表されています。"
        f'<a href="{MEXT_URL}" target="_blank" rel="noopener">文部科学省「子供の学習費調査」</a>'
        "が一次情報です。相場の読み方は"
        '<a href="/hikaku/kobetsu-getsu-souba/">個別指導塾の月額相場</a>に'
        "まとまっています。</p>"
        "</section>"

        '<section id="sec-6"><h2>自習管理の頻度と向き不向き</h2>'
        "<p>自習管理は、毎日型と週1型で向き不向きが分かれます。毎日型は記録が残り、"
        "週1型は自分で決める余地が大きくなります。</p>"
        + tbl("自習管理の型と、向く人・向かない人",
              ["型", "向く人", "向かない人"],
              [20, 40, 40],
              [[td("毎日型（コーチが日次で確認）", True), "一人では始められない。記録がないと止まる", "干渉が多いと反発する。自分で決めたい"],
               [td("週1型（面談で週次に確認）", True), "自分で進められるが、週の設計で迷う", "毎日の声かけがないと動けない"],
               [td("授業中心（週1〜3回）", True), "分からない問題で止まる。解法の説明が要る", "説明は不要で、量をこなしたい"]]),
        "<p>黒田塾は週1型で、30分の面談を月4回行い、日次の確認は本人に任せます。"
        "毎日の声かけが必要な場合は、こちらの形が合わないことがあります。"
        "オンラインの苦手は"
        '<a href="/hikaku/online-demerit/">オンライン塾のデメリット</a>に'
        "まとまっています。</p>"
        "</section>"

        '<section id="sec-7"><h2>契約前に確認する7項目</h2>'
        "<p>どちらの形態でも、契約前に次の7項目を確認してください。"
        "口頭の説明だけで決めず、書面かメールで残します。</p>"
        + checklist([
            "教える人と、交代の条件",
            "月額に含まれる回数と、含まれないもの（教材・テスト・オプション）",
            "初年度の総額（入会金・教材費・設備費を含む）",
            "解約・休会の条件と、返金の範囲",
            "欠席時の振替の可否と期限",
            "答案の返却までの日数",
            "成績や合格に関する説明が、保証か見込みか",
        ], "契約前の7項目")
        + "<p>7項目のうち1つでも答えが曖昧なら、その場で決めないでください。"
        "体験で聞く質問の一覧は"
        '<a href="/hikaku/taiken-jugyo/">体験授業で聞くこと</a>にあります。'
        "黒田塾が向く場合・向かない場合は"
        '<a href="/hikaku/">塾の形態比較</a>に書いています。'
        "合格を保証するものではありません。</p>"
        "</section>"
    ),
    "qa": [
        ("学習コーチング塾と塾長直接指導の塾は、どちらがよいですか？",
         "優劣ではなく、任せる範囲で選びます。毎日の自習管理を任せたいなら"
         "学習コーチング型、教える人と計画を決める人を同じにしたいなら"
         "塾長直接指導型が候補になります。"),
        ("比較するときは、何を見ればよいですか？",
         "講師の質（交代の有無）、添削の回数、初年度の総額、自習管理の頻度、"
         "自分の止まり方に合うかの5軸です。軸を固定すると、資料を並べても"
         "判断がぶれません。"),
        ("総額は、どうやって比べればよいですか？",
         "月額×12に、入会金・教材費・オプションを足して初年度の総額を作ります。"
         "月額だけを比べると、初期費用の差を見落とします。"),
        ("自習管理は、毎日型と週1型のどちらが向いていますか？",
         "一人では始められない場合は毎日型、自分で進められるが週の設計で迷う場合は"
         "週1型が向いています。干渉が多いと反対に止まる場合は、週1型を選んでください。"),
        ("契約前に確認する項目は何ですか？",
         "教える人と交代の条件、月額に含まれる範囲、初年度の総額、解約と返金、"
         "振替、答案の返却日数、成績の説明が保証か見込みかの7項目です。"),
        ("黒田塾は、どちらの形態ですか？",
         "塾長が全回を担当するオンライン個別塾です。週1回の30分面談で計画を決め、"
         "日次の確認は本人に任せます。毎日の声かけが必要な場合には向きません。"),
    ],
    "summary": (
        "学習コーチング塾と塾長直接指導の個別塾は、講師の質・添削の回数・総額・"
        "自習管理・向き不向きの5軸で並べ、任せる範囲で選びます。総額は月額×12に"
        "初期費用とオプションを足して作り、契約前に7項目を書面で確認してください。"
        "合格を保証するものではありません。"),
    "cta_heading": "5つの軸で、自分の条件に合う形を整理する",
    "mid_heading": "比べるのを止めて、任せたい範囲を1つ決める",
    "prefill_ask": "コーチング型と塾長直接指導型で迷っています。総額と自習管理で比べたいです。",
}

MAP_START = "<!-- s53:hikaku-site-map:start -->"
MAP_END = "<!-- s53:hikaku-site-map:end -->"


def site_map_section() -> str:
    rows = "".join(f'<li><a href="{u}">{label}</a></li>'
                   for u, label in S53.HIKAKU_CHILDREN)
    return (MAP_START
            + "<section><h2>塾の形態比較・費用（個別・集団・オンライン・家庭教師）</h2><ul>"
            '<li><a href="/hikaku/">塾の形態比較（ピラー）</a></li>'
            + rows
            + "</ul></section>" + MAP_END)


def rewrite_block(raw: str, start: str, end: str, block: str) -> str:
    if start in raw and end in raw:
        head, rest = raw.split(start, 1)
        _, tail = rest.split(end, 1)
        return head + block + tail
    raise SystemExit("marker not found")


def patch_pillar() -> list[str]:
    """`/hikaku/` を仕様から再生成して、新しい子ページを一覧と hasPart に入れる。"""
    spec = H1.HIKAKU_PILLAR_SPEC
    if isinstance(spec.get("sections"), (tuple, list)):
        spec["sections"] = "".join(spec["sections"])
    spec.setdefault("faq_heading", f"{spec['crumb']}についてよくある質問")
    spec["children"] = S53.HIKAKU_CHILDREN
    html = S51.render(spec)
    p = PUBLIC / "hikaku" / "index.html"
    p.write_text(html, encoding="utf-8")
    md = PUBLIC / "hikaku" / "index.md"
    if md.is_file():
        md.unlink()
    return [f"hikaku: ピラーを再生成（配下{len(S53.HIKAKU_CHILDREN)}本＋ピラー）"]


def patch_site_map() -> list[str]:
    p = PUBLIC / "site-map" / "index.html"
    raw = p.read_text(encoding="utf-8")
    p.write_text(rewrite_block(raw, MAP_START, MAP_END, site_map_section()), encoding="utf-8")
    return ["site-map: 形態比較の節に1行追加"]


def patch_guides_note() -> list[str]:
    """`/study-guides/` の案内に、コーチング型との比較ページを足す（1回だけ）。"""
    p = PUBLIC / "study-guides" / "index.html"
    raw = p.read_text(encoding="utf-8")
    if "/hikaku/coach-vs-kobetsu/" in raw:
        return []
    anchor = "<!-- s53:guides-note:end -->"
    if anchor not in raw:
        return []
    block = ('<p class="s49-guides-note">学習コーチング塾と塾長直接指導の個別塾の'
             "選び分けは"
             '<a href="/hikaku/coach-vs-kobetsu/">学習コーチング塾と塾長直接指導の'
             "個別塾の選び方</a>にまとめています。</p>")
    raw = raw.replace(anchor, anchor + block, 1)
    p.write_text(raw, encoding="utf-8")
    return ["study-guides: 比較ページへの案内を追加"]


XLINKS = {
    "/study-guides/coaching-vs-private-tutoring/": (
        "<p>学習コーチング型と塾長直接指導型を、講師の質・添削の回数・総額・"
        "自習管理の5軸で並べたものは"
        '<a href="/hikaku/coach-vs-kobetsu/">学習コーチング塾と塾長直接指導の'
        "個別塾の選び方</a>にまとめています。</p>"),
    "/hikaku/kateikyoshi-juku/": (
        "<p>学生コーチが中心の学習コーチング型と、塾長が全回を担当する個別塾の"
        "選び分けは"
        '<a href="/hikaku/coach-vs-kobetsu/">学習コーチング塾と塾長直接指導の'
        "個別塾の選び方</a>で扱っています。</p>"),
    "/study-coaching/": (
        "<p>コーチング型と塾長直接指導型の違い（誰が毎日見るか、誰が教えるか）は"
        '<a href="/hikaku/coach-vs-kobetsu/">学習コーチング塾と塾長直接指導の'
        "個別塾の選び方</a>にまとめています。</p>"),
}


def wire_xlinks() -> list[str]:
    notes = []
    for url, block in XLINKS.items():
        p = PUBLIC / url.strip("/") / "index.html"
        if not p.is_file():
            raise SystemExit(f"{url}: page not found")
        raw = p.read_text(encoding="utf-8")
        if "s56:hikaku-xlink" in raw:
            continue
        anchor = next((a for a in ('<section id="faq">',
                                   "<h2>よくある質問</h2>",
                                   '<!-- r31:hub-guides:start -->',
                                   '<!-- r31:related-guides:start -->',
                                   'id="r13-related"') if a in raw), None)
        if anchor is None:
            raise SystemExit(f"{url}: anchor not found")
        raw = raw.replace(anchor, f"<!-- s56:hikaku-xlink -->{block}" + anchor, 1)
        p.write_text(raw, encoding="utf-8")
        notes.append(f"xlink: {url}")
    return notes


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    spec = COACH_VS_KOBETSU
    if isinstance(spec.get("sections"), (tuple, list)):
        spec["sections"] = "".join(spec["sections"])
    spec.setdefault("faq_heading", f"{spec['crumb']}についてよくある質問")
    S49.check_spec(spec)

    if args.check:
        print("s56: 仕様 1件 OK")
        path = PUBLIC / spec["path"].strip("/") / "index.html"
        print(("ある" if path.exists() else "ない"), spec["path"])
        print("hikaku children:", len(S53.HIKAKU_CHILDREN))
        return 0

    html = S51.render(spec)
    dirpath = PUBLIC / spec["path"].strip("/")
    dirpath.mkdir(parents=True, exist_ok=True)
    (dirpath / "index.html").write_text(html, encoding="utf-8")
    problems = S49.audit(spec, html)
    chars = len(S49.body_text(html))
    links = len(S49.internal_links(html))
    print(f"{spec['path']:<30} 本文{chars:>5}字 FAQ{len(spec['qa']):>2} "
          f"リンク{links:>2}本  " + ("PASS" if not problems else " / ".join(problems)))

    for note in (patch_pillar() + patch_site_map() + patch_guides_note() + wire_xlinks()):
        print("配線:", note)
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
