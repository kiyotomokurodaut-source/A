#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第64弾: SEO網羅・記事の中身・信頼性・入会導線（CVR）の全面改修。

    python3 tools/s64_pages.py            # 実行（冪等）
    python3 tools/s64_pages.py --check    # 書かずに適用状況だけ確認

黒田さんの指示（2026-12-06 00:39）:
「SEO対策をさらに進めて、塾関連でどう調べられても上位に来るように。
 あと記事がちゃんと中身があるようにして。黒田塾の実績やこういうふうに進めます
 という信頼性が担保されたページに可能な限り作り直して。今見たところクリックは
 されても入会には繋がらなさそうだったので」

4つの柱:
1. CVR: /contact/ の先頭に3つの入口、トップの主CTAを無料相談へ、プリフィル文面の
   内部タグ削除、「押したのに送れない」ラベルの修正、安心材料の明記。
2. 信頼性: /cases/ の大幅拡充と、/juku/ /online-tutoring/ /for-parents/ /about/ / に
   指導の4ステップ・1週間の学習サイクル・他塾との違い・過去問50年分析の活かし方。
3. 記事の中身: /cases/ /hoshu/ /learning-check/ と主要都道府県ページの具体化。
4. SEO網羅: 大学群の塾ページと専門対策ページのH1カニバリ解消、サジェスト語のH2化
   （高3の塾代・浪人の費用・高1いつから・不登校 昼間）、/futoko/ /hattatsu/ /cases/
   /contact/ へのナビ・フッター導線。

線引き（不変）: 架空の合格実績・年度別人数・口コミ・Review構造化データは書かない。
料金は 24,000／30,000／54,990／79,990／104,990円（税込・月4セット）、単発添削3,000円、
スポット相談12,000円、体験授業3,000円、入塾金なし。振替・解約・休会は「契約前に
文書で共有」と書き、具体的な条件（前日まで無料など）は書かない。住所・電話は
サイト既存の記載（電話は /contact/ に既出）を超えて増やさない。診断・療育・医療の
主張はしない。
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

TODAY = "2026-12-06"

LINE_ADD = "https://lin.ee/VKV65IQ"
LINE_OA = "https://line.me/R/oaMessage/%40670gzfpd/?"

results: list[str] = []


def read(path: str) -> str:
    return (PUBLIC / path).read_text(encoding="utf-8")


def write(path: str, text: str) -> None:
    (PUBLIC / path).write_text(text, encoding="utf-8")


def apply(path: str, marker: str, fn, check: bool) -> None:
    """marker が無ければ fn(html) を適用する（冪等）。"""
    html = read(path)
    if marker in html:
        results.append(f"skip (already): {path} [{marker}]")
        return
    new = fn(html)
    if new == html:
        results.append(f"NO CHANGE: {path} [{marker}]")
        return
    if check:
        results.append(f"would apply: {path} [{marker}]")
        return
    write(path, new)
    results.append(f"applied: {path} [{marker}]")


def insert_before(html: str, needle: str, block: str) -> str:
    i = html.find(needle)
    if i < 0:
        raise SystemExit(f"needle not found: {needle[:80]}")
    return html[:i] + block + html[i:]


def insert_after(html: str, needle: str, block: str) -> str:
    i = html.find(needle)
    if i < 0:
        raise SystemExit(f"needle not found: {needle[:80]}")
    j = i + len(needle)
    return html[:j] + block + html[j:]


def replace_once(html: str, old: str, new: str) -> str:
    if old not in html:
        raise SystemExit(f"target not found: {old[:80]}")
    return html.replace(old, new, 1)


# --------------------------------------------------------------------------- #
# 部品
# --------------------------------------------------------------------------- #
def table(caption: str, head: list[str], rows: list[list[str]],
          widths: list[int] | None = None) -> str:
    cols = ""
    if widths:
        assert sum(widths) == 100, (sum(widths), head)
        cols = "<colgroup>" + "".join(
            f'<col style="width:{w}%"/>' for w in widths) + "</colgroup>"
    th = "".join(f"<th>{h}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>"
                   for r in rows)
    return (
        '<div class="table-scroll"><table class="guide-table">'
        f"<caption>{caption}</caption>{cols}<thead><tr>{th}</tr></thead>"
        f"<tbody>{body}</tbody></table></div>")


def island(text: str) -> str:
    return f'<p class="s58-island">{text}</p>'


TRUST_LIST = (
    '<ul class="s64-trust">'
    "<li><strong>無理な勧誘はしません。</strong>相談だけで終えてもかまいません。</li>"
    "<li><strong>全回、塾長の黒田清友が担当します。</strong>途中で講師が変わりません。</li>"
    "<li><strong>振替・解約・休会の条件は、契約前に文書でお渡しします。</strong>"
    "口頭の説明だけで契約を進めることはしません。</li>"
    "<li><strong>返信は原則24時間以内。</strong>通話が苦手なら、テキストだけで進められます。</li>"
    "</ul>")

TRUST_CSS = (
    "<style>"
    ".s64-trust{list-style:none;padding:0;margin:18px 0 0;display:grid;gap:8px;}"
    ".s64-trust li{background:#f4f7fb;border-left:4px solid #0e2a52;"
    "border-radius:6px;padding:10px 14px;font-size:14.5px;line-height:1.8;}"
    ".s64-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));"
    "gap:14px;margin-top:22px;}"
    ".s64-card{background:#fff;border:1px solid #d9e0ea;border-radius:12px;"
    "padding:18px 20px;display:flex;flex-direction:column;gap:8px;}"
    ".s64-card h3{margin:0;font-size:1.02rem;line-height:1.5;}"
    ".s64-card p{margin:0;font-size:13.5px;color:#5a6572;line-height:1.8;}"
    ".s64-card .s64-no{display:inline-block;background:#0e2a52;color:#fff;"
    "border-radius:999px;font-size:12px;font-weight:700;padding:2px 10px;"
    "width:max-content;letter-spacing:.06em;}"
    ".s64-card a.btn{margin-top:auto;text-align:center;}"
    ".s64-steps{list-style:none;padding:0;margin:20px 0 0;display:grid;gap:14px;"
    "counter-reset:s64;}"
    ".s64-steps>li{background:#fff;border:1px solid #d9e0ea;border-radius:12px;"
    "padding:16px 20px;}"
    ".s64-steps>li>strong{display:block;font-size:1rem;color:#0e2a52;margin-bottom:6px;}"
    ".s64-steps p{margin:0;font-size:14px;line-height:1.85;color:#5a6572;}"
    ".s64-note{font-size:13.5px;color:#5a6572;background:#fdf4e7;"
    "border-radius:8px;padding:12px 16px;line-height:1.8;}"
    "</style>")

WEEK_ROWS = [
    ["月", "30分の面談。先週の記録を見て、今週の課題と「終わりの条件」を決める",
     "黒田と本人", "30分"],
    ["火〜木", "決めた教材・範囲を解く。詰まったらLINEで質問し、返信を待たずに次へ進む",
     "本人（質問の返信は黒田）", "1日60〜120分"],
    ["金", "今週の答案・ノートを写真で送る。添削の観点を先に共有しておく",
     "本人", "10分"],
    ["土", "90分の1対1授業。答案を見ながら、考え方の順序と失点の原因を確認する",
     "黒田と本人", "90分"],
    ["日", "添削の指摘を読み、同じ型の問題を1問だけやり直す",
     "本人", "30〜60分"],
    ["翌週月", "面談で、できた点と残った点を確認し、翌週の計画を組み直す",
     "黒田と本人", "30分"],
]


def week_table(caption: str) -> str:
    return table(caption, ["曜日", "やること", "担当", "目安の時間"], WEEK_ROWS,
                 [12, 58, 18, 12])


COMPARE_ROWS = [
    ["担当", "クラス担任・講師が変わる", "教室の講師。交代がある",
     "学生中心の形態が多い", "代表1人が全回担当。変わらない"],
    ["計画", "塾のカリキュラムに沿う", "教室の進度に合わせる",
     "依頼者が決めることが多い", "志望校から逆算し、毎週組み直す"],
    ["答案添削", "提出物・模試が中心", "授業内で見る",
     "依頼した分だけ", "毎回の授業で、考え方の順序まで確認"],
    ["質問", "授業の前後", "授業の前後", "授業の時間内", "LINEで随時。返信は原則24時間以内"],
    ["通塾", "必要", "必要", "訪問", "不要（全国どこからでも）"],
    ["費用", "授業料＋講習・教材が別", "回数に比例して増える",
     "回数＋交通費", "月額5プラン＋単発。税込・月4セット"],
    ["向く人", "大人数で競争したい", "教室で対面を見てほしい",
     "自宅に来てほしい", "計画と添削を一人に任せたい"],
]


def compare_table(caption: str = "4つの形態を、7つの軸で比べる") -> str:
    return table(caption,
                 ["比べる軸", "集団塾・予備校", "教室型の個別指導", "家庭教師",
                  "黒田塾（オンライン1対1）"],
                 COMPARE_ROWS, [12, 20, 20, 20, 28])


def four_steps(head: str = "指導の進め方") -> str:
    return (
        f'<ol class="s64-steps">'
        f"<li><strong>1. 初回の無料相談で、現状を診断して方針を1つに絞る</strong>"
        "<p>志望校・受験科目・直近の模試や答案・使っている教材・1週間に使える時間を確認します。"
        "そのうえで、知識不足・読解と条件整理・方針の選び方・答案の書き方・実行管理のどこで"
        "止まっているかを分け、最初に直す1つを決めます。資料がそろっていなくても相談できます。</p></li>"
        "<li><strong>2. 週単位・日単位の学習計画と、教材の選定</strong>"
        "<p>決めた1つを、週の課題と1日の量に落とします。教材は、今使っているものを優先し、"
        "足りない分だけ足します。課題には「何を」「どこまで」「終わりの条件」を書き、"
        "部活・学校行事・体調の波があっても戻れるように、通常の日・短い日・休む日の3段階で組みます。</p></li>"
        "<li><strong>3. 毎回の1対1指導と、記述の添削</strong>"
        "<p>90分の授業では、答え合わせより先に、なぜその一手を選んだのかを確かめます。"
        "記述・論述・記号の解答は、結論だけでなく、根拠の位置と条件の拾い方まで見ます。"
        "添削では直す点を1回に1〜2個に絞り、同じ型の問題で再現できるまで戻します。</p></li>"
        "<li><strong>4. 週次・月次の軌道修正と、保護者への共有</strong>"
        "<p>毎週の面談で進み具合を確認し、計画を組み直します。月に一度は、課題の量・正答の推移・"
        "次の1か月の優先順位をまとめ、保護者の方にも共有します。共有は文章で残すため、"
        "聞き逃しても後から読み返せます。</p></li>"
        "</ol>")


PAST_PAPER = (
    '<section id="s64-kakomon">'
    "<h2>過去問50年分析を、演習の順番に変える</h2>"
    + island("過去問は年度ごとに解くのではなく、50年分を横に並べて出題の型を先に決めます。")
    + "<p>過去問は、年度ごとに1回ずつ解くだけでは使い切れません。黒田塾では、志望校の過去問を"
    "単元・設問形式・配点で横に並べ、繰り返し出ている型と、合否を分けやすい1問を先に特定します。"
    "東大文系数学は1977〜2026年の200問を分野別に整理して公開しています"
    '（<a href="/data/todai-bunkei-math-50years/">東大文系数学50年データ</a>）。'
    "同じ整理を志望校の過去問でも行い、「どの年度から解くか」「1回に何問か」を決めてから演習に入ります。</p>"
    + table("過去問分析から決めること",
            ["決めること", "見る場所", "決め方の例"],
            [["出題の型", "50年分の設問を単元・形式で並べる", "毎年出る型から先に固める"],
             ["配点と時間", "大問ごとの配点・試験時間", "配点の高い大問に時間を寄せる"],
             ["失点の位置", "自分の答案と模範解答の差", "減点された1行を書き出す"],
             ["解く順番", "年度別の得点と所要時間", "取れる大問から解く順を固定する"]],
            [22, 38, 40])
    + '<p class="s64-note">過去問の出題傾向は年度で変わります。志望校の最新の募集要項と、'
    "大学が公表する過去問・出題の意図で必ず確認してください。</p></section>")

LINE_CTA = (
    '<div class="r27-actions">'
    f'<a class="r27-line" href="{LINE_OA}%E7%84%A1%E6%96%99%E7%9B%B8%E8%AB%87%E3%82%92%E5%B8%8C%E6%9C%9B%E3%81%97%E3%81%BE%E3%81%99%E3%80%82%E5%AD%A6%E5%B9%B4%E3%81%A8%E5%BF%97%E6%9C%9B%E6%A0%A1%E3%82%92%E9%80%81%E3%82%8B%E3%81%AE%E3%81%A7%E3%80%81%E5%AD%A6%E7%BF%92%E6%96%B9%E9%87%9D%E3%82%92%E6%95%B4%E7%90%86%E3%81%97%E3%81%9F%E3%81%84%E3%81%A7%E3%81%99%E3%80%82" '
    'target="_blank" rel="noopener" data-line-cta="s64-method">'
    "無料相談を申し込む（テキストのみOK）</a></div>")


# --------------------------------------------------------------------------- #
# 1. 全ページ: プリフィル文面の内部タグ削除・CTAラベルの修正
# --------------------------------------------------------------------------- #
def strip_prefill_tags(check: bool) -> None:
    pat_attr = re.compile(r"&#10;#seo:[a-z0-9-]+&#10;#page:[a-z0-9-]+")
    pat_raw = re.compile(r"\\n#seo:[a-z0-9-]+\\n#page:[a-z0-9-]+")
    n = 0
    for p in sorted(PUBLIC.rglob("*.html")):
        raw = p.read_text(encoding="utf-8")
        new = pat_attr.sub("", raw)
        new = pat_raw.sub("", new)
        if new != raw:
            n += 1
            if not check:
                p.write_text(new, encoding="utf-8")
    results.append(f"{'would strip' if check else 'stripped'} prefill tags: {n} pages")

    js = PUBLIC / "assets/line-cta-s48.js"
    raw = js.read_text(encoding="utf-8")
    old = ("    return '黒田塾の「' + heading() + '」を読みました。' +\n"
           "      (CLUSTER_ASK[c] || DEFAULT_ASK) +\n"
           "      '\\n#seo:' + c + '\\n#page:' + slug();")
    new = ("    return '黒田塾の「' + heading() + '」を読みました。' +\n"
           "      (CLUSTER_ASK[c] || DEFAULT_ASK);")
    if old in raw:
        if not check:
            js.write_text(raw.replace(old, new, 1), encoding="utf-8")
        results.append(f"s48 JS: {'would update' if check else 'updated'} prefill message")
    elif new in raw:
        results.append("s48 JS: skip (already)")
    else:
        results.append("s48 JS: NO CHANGE (pattern mismatch)")


def relabel_form_cta(check: bool) -> None:
    """「フォームで相談する（通話なし）」→ 実体どおりのラベルへ。"""
    n = 0
    for p in sorted(PUBLIC.rglob("*.html")):
        raw = p.read_text(encoding="utf-8")
        new = raw.replace(">フォームで相談する（通話なし）<",
                          ">相談文を作ってLINEで送る（通話なし）<")
        new = new.replace(">フォームで相談（通話なし）<",
                          ">相談文を作ってLINEで送る（通話なし）<")
        new = new.replace(">通話なしのフォームで相談する<",
                          ">相談文を作ってLINEで送る（通話なし）<")
        new = new.replace('#consultation-flow">相談文を作ってLINEで送る',
                          '#consultation-form">相談文を作ってLINEで送る')
        if new != raw:
            n += 1
            if not check:
                p.write_text(new, encoding="utf-8")
        if new != raw and check:
            pass
    results.append(f"{'would relabel' if check else 'relabeled'} form CTA: {n} pages")


# --------------------------------------------------------------------------- #
# 2. /contact/ の先頭: 3つの入口と、30分相談の流れ・対応時間帯
# --------------------------------------------------------------------------- #
def contact_top(check: bool) -> None:
    path = "contact/index.html"
    block = (
        "<!-- s64:cvr-top:start -->" + TRUST_CSS +
        '<section id="s64-entries" aria-labelledby="s64-entries-h">'
        '<h2 id="s64-entries-h">相談の入口は3つ。どの入口も、押した先で「送れる」形です。</h2>'
        + island("LINEで送る・相談文を作って送る・30分の流れを読んでから決める、の3つです。")
        + '<div class="s64-cards">'
        '<div class="s64-card"><span class="s64-no">入口1</span>'
        "<h3>LINEでそのまま相談する（いちばん早い）</h3>"
        "<p>公式LINEを開くと、入力欄に短い文面が入った状態になります。"
        "学年と困りごとを足して、そのまま送ってください。返信は黒田が直接、原則24時間以内に行います。</p>"
        f'<a class="btn btn-line" href="{LINE_OA}%E5%85%88%E3%81%9A%E7%84%A1%E6%96%99%E7%9B%B8%E8%AB%87%E3%82%92%E5%B8%8C%E6%9C%9B%E3%81%97%E3%81%BE%E3%81%99%E3%80%82%E5%AD%A6%E5%B9%B4%E3%81%A8%E5%9B%B0%E3%82%8A%E3%81%94%E3%81%A8%E3%82%92%E9%80%81%E3%82%8A%E3%81%BE%E3%81%99%E3%80%82" '
        'target="_blank" rel="noopener" data-line-cta="s64-entry-line">LINEを開いて相談する</a></div>'
        '<div class="s64-card"><span class="s64-no">入口2</span>'
        "<h3>相談内容を作って、そのまま送る</h3>"
        "<p>学年・相談したいこと・いま困っている場面を選ぶと、送れる文面ができます。"
        "文面をコピーしてLINEに貼る方式です。このページから自動送信はされません。</p>"
        '<a class="btn btn-dark" href="#consultation-form">相談文を作る（無料）</a></div>'
        '<div class="s64-card"><span class="s64-no">入口3</span>'
        "<h3>30分の流れと、対応時間帯を先に読む</h3>"
        "<p>何を聞かれ、何が決まるのかを先に確認できます。"
        "申し込むかどうかは、読んでから決めてください。</p>"
        '<a class="btn" href="#s64-flow">30分相談の流れを見る</a></div>'
        "</div>"
        + TRUST_LIST +
        '<p class="s64-note">このページに、自動で送信されるフォームはありません。'
        "「フォームで相談する」と表示していた箇所は、実体に合わせて"
        "「相談文を作ってLINEで送る」に名前を直しました。"
        "ボタンを押しただけでは、送信も予約も完了しません。</p>"
        "</section>"
        '<section id="s64-flow" aria-labelledby="s64-flow-h">'
        '<h2 id="s64-flow-h">30分の無料相談ですること・対応時間帯</h2>'
        + island("申し込み→日時調整→30分の面談→希望者に90日キット、の順で進みます。")
        + "<ol class=\"s64-steps\">"
        "<li><strong>申し込む</strong><p>LINE・相談文・電話のいずれかで、学年と困りごとを送ります。"
        "志望校や答案が決まっていなくてもかまいません。</p></li>"
        "<li><strong>日時を決める</strong><p>こちらから候補日時を返信し、ご都合のよい日時を選んでもらいます。"
        "希望の時間帯があれば、先に送ってください。</p></li>"
        "<li><strong>30分の面談</strong><p>現在地と志望校の差、いま一番大きいボトルネック、"
        "次の7日と90日の方向性を整理します。入塾の判断はこの後でかまいません。</p></li>"
        "<li><strong>希望者のみ、90日キットを受け取る</strong><p>面談後に希望者へ、"
        "90日学習ロードマップ設計キット（8ページ）をLINEでお送りします。入塾は条件ではありません。</p></li>"
        "</ol>"
        + table("連絡手段と、返信の目安",
                ["手段", "受付", "返信", "向いている場面"],
                [["LINE・相談文", "24時間受け付けます（自動返信ではありません）",
                  "原則24時間以内", "まず1問だけ聞きたい"],
                 ["電話（090-8473-2403）", "授業中は出られない場合があります",
                  "折り返し", "画面や文字より、口頭で話したい"],
                 ["面談・授業の日時", "予約制。希望の時間帯を送って調整",
                  "調整のうえ確定", "平日の昼間・夜間を希望する"]],
                [22, 34, 18, 26])
        + "<p>平日の昼間や午前中を希望する場合も、まずは希望の時間帯を送ってください。"
        "空き状況を確認して日時を決めます。特定の曜日・時間帯の枠を確約するものではありません。</p>"
        '<p class="s64-note">相談は無料です。継続受講は月額24,000円〜（税込・月4セット）。'
        "単発添削1答案3,000円・スポット相談60分12,000円・体験授業1時間3,000円で、"
        "いずれも入会を条件にしません。</p>"
        "</section>"
        "<!-- s64:cvr-top:end -->")

    def fn(html: str) -> str:
        i = html.find("<main")
        j = html.find(">", html.find("<h1", i)) + 1
        # <h1> と intro 段落の直後に置く
        k = html.find('<section class="r20-help"', j)
        return html[:k] + block + html[k:]

    apply(path, "s64:cvr-top:start", fn, check)


# --------------------------------------------------------------------------- #
# 3. トップページ: 主CTAを無料相談へ、目的カード、指導の進め方
# --------------------------------------------------------------------------- #
def home_cvr(check: bool) -> None:
    path = "index.html"

    def fn(html: str) -> str:
        # ヒーロー: 主ボタンを無料相談に。診断は副導線（テキストリンク）へ。
        html = replace_once(
            html,
            '<div class="hero-actions"><a class="button primary" href="/shindan/">簡易AI診断を受ける（無料）'
            '<span aria-hidden="true">→</span></a><a class="button line-btn" href="https://lin.ee/VKV65IQ" '
            'target="_blank" rel="noopener">無料相談を申し込む<span aria-hidden="true">↗</span></a></div>',
            '<!-- s64:hero --><div class="hero-actions"><a class="button line-btn primary" '
            'href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">'
            'まずは無料相談（LINE・テキストのみOK）<span aria-hidden="true">↗</span></a>'
            '<a class="button" href="/contact/">30分の相談の流れを見る<span aria-hidden="true">→</span></a></div>')
        html = replace_once(
            html,
            '<p class="small muted">診断は登録不要・約2分。回答はブラウザの中だけで処理されます。<br>'
            '話して整理したい方はLINE相談へ、計画まで固めたい方は30分の無料受験戦略診断へ。'
            '入口は次のセクションで案内します。LINEの無料相談には、原則24時間以内に返信します。</p>',
            '<p class="small muted"><strong>無理な勧誘はしません。相談だけで終えてもかまいません。</strong><br>'
            '返信は原則24時間以内。通話が苦手なら、テキストだけで相談できます。<br>'
            'まだ相談は早い方は<a href="/shindan/">2分の簡易診断（登録不要）</a>から。'
            '回答はブラウザの中だけで処理されます。</p>')

        # ヒーロー直後の「目的から探す」カード
        cards = (
            '<!-- s64:purposes -->' + TRUST_CSS +
            '<section class="wrap" aria-labelledby="s64-purposes-h" style="margin-top:34px">'
            "<p style=\"font-size:14.5px;line-height:1.9;background:#fff;border:1px solid #d9e0ea;"
            "border-radius:10px;padding:12px 16px\"><strong>進め方：</strong>"
            "①無料相談で現状を診断 → ②週・日の計画と教材を決める → "
            "③1対1の授業と答案の添削 → ④週次・月次で組み直す（全回、塾長の黒田が担当）</p>"
            '<h2 id="s64-purposes-h" style="font-size:clamp(1.15rem,2.2vw,1.45rem)">'
            "目的から探す（学習支援・指導事例・相談）</h2>"
            '<div class="s64-cards">'
            '<a class="s64-card" href="/futoko/"><span class="s64-no">不登校・通信制</span>'
            "<h3>家から、学習を再開する</h3>"
            "<p>通塾せず、通話が難しい時期は文章だけで。学校・自治体に確認することを先に分けます。</p>"
            "<p><strong>不登校の子のオンライン個別指導 →</strong></p></a>"
            '<a class="s64-card" href="/hattatsu/"><span class="s64-no">発達特性</span>'
            "<h3>その子の学び方に合わせる</h3>"
            "<p>1問を小さく分け、課題と指摘は文章で残す。診断・療育はせず、学習を担当します。</p>"
            "<p><strong>発達障害・グレーゾーンの学習支援 →</strong></p></a>"
            '<a class="s64-card" href="/cases/"><span class="s64-no">指導事例</span>'
            "<h3>どんな課題から、どう進めたか</h3>"
            "<p>東大文科一類・医学部・不登校からの大学合格。課題・見直し・週の進め方を整理しています。</p>"
            "<p><strong>指導事例を読む →</strong></p></a>"
            '<a class="s64-card" href="/contact/"><span class="s64-no">無料相談</span>'
            "<h3>30分で、次の7日を決める</h3>"
            "<p>LINE・テキストのみOK。相談だけで終えてもかまいません。入塾は任意です。</p>"
            "<p><strong>相談の入口を見る →</strong></p></a>"
            "</div></section>")
        marker = '<section class="wrap" aria-label="保護者向けセミナーのお知らせ">'
        html = insert_before(html, marker, cards)

        # START FLOW の並びを、相談→診断の順に
        html = replace_once(
            html,
            '<article class="flow-step"><span class="fs-num">02</span><h3>簡易AI診断を受ける</h3>'
            '<p>教科ごとの理解度まで答えると、今のタイプと優先課題、合う教材と使い方がその場で分かります。'
            '登録不要・約2分です。</p><a class="text-link" href="/shindan/">診断を受ける →</a></article>',
            '<article class="flow-step"><span class="fs-num">02</span><h3>無料相談で、現在地を確かめる</h3>'
            '<p>LINEに短い文面を送るだけでも相談できます。通話が苦手ならテキストのみで構いません。'
            '計画まで固めたい場合は、30分の無料相談で次の7日を決めます。</p>'
            '<a class="text-link" href="/contact/">相談の入口を見る →</a></article>')
        html = replace_once(
            html,
            '<article class="flow-step"><span class="fs-num">04</span><h3>無料受験戦略診断（30分）</h3>'
            '<p>計画を固めたい場合は、30分の無料面談で志望校までの優先順位を確定します。'
            '入塾は必須ではありません。</p><a class="text-link" href="/contact/">無料診断の案内 →</a></article>',
            '<article class="flow-step"><span class="fs-num">04</span><h3>必要なら、診断と教材で自分で進める</h3>'
            '<p>まだ相談は早い場合は、2分の簡易診断と無料教材で、自分で進める道もあります。'
            '登録不要・回答はブラウザ内だけで処理されます。</p>'
            '<a class="text-link" href="/shindan/">簡易診断を受ける →</a></article>')

        # 診断バンド → 相談バンド
        html = replace_once(
            html,
            '<section class="wrap" aria-label="簡易AI診断とLINE相談への案内"><div class="cta-band"><div>'
            '<h2>迷ったら、まず2分の簡易AI診断から。</h2><p>教科と理解度に答えるだけで、合う教材と使い方が分かります。</p></div>'
            '<div class="hero-actions"><a class="button primary" href="/shindan/">簡易AI診断を受ける →</a>'
            '<a class="button line-btn" href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">無料相談を申し込む ↗</a>'
            '</div></div></section>',
            '<section class="wrap" aria-label="無料相談への案内"><div class="cta-band"><div>'
            '<h2>迷ったら、無料相談で現在地から。</h2><p>30分・無料。テキストのみでも構いません。'
            '相談だけで終えても、無理な勧誘はしません。</p></div>'
            '<div class="hero-actions"><a class="button line-btn" href="https://lin.ee/VKV65IQ" '
            'target="_blank" rel="noopener">無料相談を申し込む ↗</a>'
            '<a class="button" href="/shindan/">まず2分の簡易診断 →</a>'
            '</div></div></section>')

        # 最終CTA: 主ボタンを相談に、診断は小さく
        html = replace_once(
            html,
            '<div class="hero-actions centered"><a class="button primary" href="/shindan/">簡易AI診断を受ける（無料）→</a>'
            '<a class="button line-btn" href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">無料相談を申し込む ↗</a></div>',
            '<div class="hero-actions centered"><a class="button line-btn primary" href="https://lin.ee/VKV65IQ" '
            'target="_blank" rel="noopener">まずは無料相談（LINE・テキストのみOK）↗</a>'
            '<a class="button" href="/contact/">30分の相談の流れを見る →</a></div>'
            '<p class="small"><a href="/shindan/">まだ相談は早い方は、2分の簡易診断（登録不要）から →</a></p>')

        # 指導の進め方（4ステップ・週の型・他塾との違い・過去問50年）
        method = (
            '<!-- s64:method -->'
            '<section class="section wrap" id="s64-method">'
            '<div class="section-intro"><p class="eyebrow">HOW WE PROCEED</p>'
            "<h2>こういうふうに進めます。</h2>"
            "<p>相談で現状を診断し、週の計画を組み、毎回の授業と添削で確かめ、"
            "週次・月次で組み直す。同じ担当が最後まで続けます。</p></div>"
            + island("診断→週の計画→1対1の授業と添削→週次・月次の修正、の4段階です。")
            + four_steps()
            + "<h3>1週間の学習サイクル（例）</h3>"
            + week_table("面談＋授業（週1回）の場合の、1週間の型")
            + "<h3>塾の形態別に、何が違うか</h3>"
            + compare_table()
            + PAST_PAPER +
            '<p><a class="text-link" href="/contact/">この進め方を、自分の学年・志望校で確かめる →</a></p>'
            "</section>")

        # 「黒田式メソッド」セクションの直後に置く
        marker2 = 'id="method"><span id="policy" class="anchor"></span>'
        i = html.find(marker2)
        j = html.find("</section>", i) + len("</section>")
        html = html[:j] + method + html[j:]
        return html

    apply(path, "s64:purposes", fn, check)


# --------------------------------------------------------------------------- #
# 4. 指導の進め方（/juku/ /online-tutoring/ /for-parents/ /about/）
# --------------------------------------------------------------------------- #
def method_pages(check: bool) -> None:
    path = "juku/index.html"

    def fn_juku(html: str) -> str:
        block = (
            '<!-- s64:method:juku -->' + TRUST_CSS +
            '<section id="s64-method">'
            "<h2>個別指導塾の指導の進め方｜相談から入会後までの4ステップ</h2>"
            + island("診断→週の計画→1対1の授業と添削→週次・月次の修正、の4段階で進めます。")
            + "<p>塾を選ぶとき、授業の形式や回数だけを見ると、入ってからの進み方が見えません。"
            "黒田塾が相談から入会後まで、どの順番で進めるかを先に示します。</p>"
            + four_steps()
            + "<h3>1週間の学習サイクル（例）</h3>"
            + week_table("面談＋授業（週1回）の場合の、1週間の型")
            + "<h3>集団塾・個別指導・家庭教師との違い</h3>"
            + compare_table()
            + PAST_PAPER +
            '<p><a class="text-link" href="/cases/">実際の指導事例（課題・見直し・結果の言い方）を読む →</a></p>'
            "</section>")
        marker = '<h2>「塾」という名前ではなく、受けられる支援で比較する</h2>'
        return insert_before(html, marker, block)

    apply(path, "s64:method:juku", fn_juku, check)

    path = "online-tutoring/index.html"

    def fn_online(html: str) -> str:
        block = (
            '<!-- s64:method:online -->' + TRUST_CSS +
            '<section id="s64-method">'
            "<h2>オンラインでも、進め方は変えない｜4ステップと1週間の型</h2>"
            + island("画面越しでも、診断・週の計画・添削・週次の修正の4段階で進めます。")
            + "<p>オンラインでは「対面より説明が薄くなるのでは」と心配されがちです。"
            "黒田塾は、画面共有で答案を一緒に見て、指摘を文章で残します。"
            "授業の外側の計画と記録までを同じ担当が持つため、進め方は対面と同じ4段階です。</p>"
            + four_steps()
            + "<h3>オンライン授業を含む1週間の型</h3>"
            + week_table("答案は写真で提出し、授業は画面共有で進めます")
            + compare_table()
            + PAST_PAPER
            + "</section>")
        marker = '<h2>塾・家庭教師を比較したい方へ｜オンライン専業と通塾型・学生家庭教師の違い</h2>'
        return insert_before(html, marker, block)

    apply(path, "s64:method:online", fn_online, check)

    path = "for-parents/index.html"

    def fn_parents(html: str) -> str:
        block = (
            '<!-- s64:method:parents -->' + TRUST_CSS +
            '<section id="s64-method">'
            "<h2>入塾後に、何がどう進むか｜保護者の方に共有する4ステップ</h2>"
            + island("診断→週の計画→授業と添削→週次・月次の共有。毎週と毎月、同じ形で報告します。")
            + "<p>塾を決める前に保護者の方が知りたいのは、「入ってから、何がどう進むのか」です。"
            "黒田塾では、次の4段階を毎週・毎月くり返し、共有は文章で残します。</p>"
            + four_steps()
            + "<h3>週次で共有する3点</h3>"
            + table("保護者の方への週次共有",
                    ["共有する内容", "中身", "届く形"],
                    [["今週の課題と終了条件", "何を・どこまで・何で終わりとするか",
                      "面談のあとに文章で"],
                     ["できた点と、残った点", "課題の量と正答の推移。できなかった理由の分類",
                      "週次の面談メモ"],
                     ["来週の優先順位", "増やす・減らす・戻る、のどれにするか",
                      "週次の面談メモ"]],
                    [30, 46, 24])
            + "<h3>月次で共有する3点</h3>"
            + table("保護者の方への月次共有",
                    ["共有する内容", "中身", "使い道"],
                    [["課題の量の調整", "学校行事・部活・体調に合わせた増減", "来月の予定づくり"],
                     ["正答と失点の推移", "同じ型で再現できたか", "苦手の戻り先の判断"],
                     ["次の1か月の優先順位", "模試・定期テスト・過去問のどれを先にするか",
                      "家庭での声かけの材料"]],
                    [30, 42, 28])
            + "<p>共有は、面談の内容と添削の指摘を文章で残す形です。"
            "聞き逃しても後から読み返せます。相談だけでも歓迎で、入塾は任意です。</p>"
            "</section>")
        marker = "<h2>週次で、何が共有されるのか</h2>"
        return insert_before(html, marker, block)

    apply(path, "s64:method:parents", fn_parents, check)

    path = "about/index.html"

    def fn_about(html: str) -> str:
        block = (
            '<!-- s64:method:about -->' + TRUST_CSS +
            '<section id="s64-method">'
            "<h2>指導の進め方と、過去問50年分析の使い方</h2>"
            + island("診断→週の計画→1対1の授業と添削→週次・月次の修正。過去問は横に並べて使います。")
            + "<p>肩書きや教材の多さではなく、相談から入会後まで、どの順番で進めるかで塾を選べるように、"
            "黒田塾の進め方をここにまとめます。</p>"
            + four_steps()
            + week_table("1週間の学習サイクル（例）")
            + PAST_PAPER +
            '<p><a class="text-link" href="/cases/">指導事例と、実績の言い方（公表していない理由）を読む →</a></p>'
            "</section>")
        marker = "<h2>対応している科目と範囲</h2>"
        return insert_before(html, marker, block)

    apply(path, "s64:method:about", fn_about, check)


# --------------------------------------------------------------------------- #
# 5. フッター・モバイルメニューから /futoko/ /hattatsu/ /cases/ への導線
# --------------------------------------------------------------------------- #
def nav_links(check: bool) -> None:
    n_foot = n_menu = 0
    for p in sorted(PUBLIC.rglob("*.html")):
        raw = p.read_text(encoding="utf-8")
        new = raw
        old_foot = '<a href="/chiho-juku/">近くに塾がない方のオンライン塾</a></nav>'
        new_foot = ('<a href="/chiho-juku/">近くに塾がない方のオンライン塾</a>'
                    '<a href="/futoko/">不登校の子の学習支援</a>'
                    '<a href="/hattatsu/">発達障害・グレーゾーンの学習支援</a>'
                    '<a href="/cases/">指導事例</a></nav>')
        if old_foot in new:
            new = new.replace(old_foot, new_foot)
            n_foot += 1
        old_menu = ('<a href="/cases/">指導事例</a><a href="/about/">講師紹介</a>'
                    '<a href="/pricing/">料金</a>')
        new_menu = ('<a href="/cases/">指導事例</a>'
                    '<a href="/futoko/">不登校の子の学習支援</a>'
                    '<a href="/hattatsu/">発達障害・グレーゾーンの学習支援</a>'
                    '<a href="/about/">講師紹介</a><a href="/pricing/">料金</a>')
        if old_menu in new:
            new = new.replace(old_menu, new_menu)
            n_menu += 1
        if new != raw and not check:
            p.write_text(new, encoding="utf-8")
    results.append(f"{'would add' if check else 'added'} footer links: {n_foot} pages")
    results.append(f"{'would add' if check else 'added'} mobile-menu links: {n_menu} pages")




# --------------------------------------------------------------------------- #
# 6. /cases/ の大幅拡充（信頼性）
# --------------------------------------------------------------------------- #
def cases_expand(check: bool) -> None:
    path = "cases/index.html"

    def fn(html: str) -> str:
        start = html.find('<article class="case-detail" id="todai-bun1-history-math">')
        end_marker = '<!-- r27:cro-mid:start -->'
        end = html.find(end_marker)
        if start < 0 or end < 0:
            raise SystemExit("cases: region not found")

        def case(sid: str, kicker: str, h2: str, summary: str, scope: str,
                 note: str, related: str, typed: str, points: list[str],
                 week: str, extra: str = "") -> str:
            lis = "".join(f"<li>{p}</li>" for p in points)
            return (
                f'<article class="case-detail" id="{sid}">'
                f'<p class="case-kicker">{kicker}</p><h2>{h2}</h2>'
                f'<p class="case-summary">{summary}</p>'
                f'<p class="cases-scope">{scope}</p>'
                f'<p class="case-note">{note}</p>'
                f'<h3>この事例で、最初に分けたこと（課題の型）</h3><p>{typed}</p>'
                f'<h3>見直したこと（3点）</h3><ul class="s64-points">{lis}</ul>'
                f'<h3>週の進め方</h3><p>{week}</p>'
                f"{extra}"
                f'<p class="case-related">{related}</p></article>')

        todai = case(
            "todai-bun1-history-math", "日本史・数学の高難度指導",
            "東大文科一類の生徒に、日本史と数学を指導",
            "東大文科一類の生徒に、日本史と数学をハイレベルに教えた事例です。",
            "対象：東大文科一類の生徒。指導科目：日本史・数学。",
            "この記載は指導経験の紹介です。黒田塾からの東大文科一類合格実績を意味するものではありません。",
            '<a href="/study-guides/todai-math-2026-3/">数学の考え方を図解で読む</a>'
            '<a href="/university-exam/">大学受験の指導内容</a>',
            "知識は足りているのに、答案で点にならない型です。用語は覚えているが、"
            "「なぜそうなったか」を条件に合わせて書けない。数学は方針は合っているが、"
            "条件の書き出しと検算が抜けて部分点を落とす。まず、失点が知識・読解・答案の"
            "どこで起きているかを、過去の答案で分けました。",
            ["<strong>日本史は、通史を因果でつなぐ。</strong>出来事を年代で覚えるのではなく、"
             "背景→出来事→影響の順に並べ直し、論述では問いの条件（時期・地域・主体）を"
             "最初に書き出すようにしました。",
             "<strong>数学は、答案の型を固定する。</strong>条件の書き出し→方針の一言→計算→検算、"
             "の4行を毎回書く。方針が立たない問題は、5分で切り上げて解説に戻り、"
             "同じ型を翌日に1問だけ解き直しました。",
             "<strong>過去問は、年度別ではなく分野別に並べる。</strong>過去問を単元と設問形式で"
             "横に並べ、繰り返し出ている型から先に固めました。"],
            "週1回90分の授業で、日本史の論述1題と数学の記述1題を交互に扱い、"
            "それ以外の日は1日1題の演習と、答案写真の添削を続ける形です。"
            "週の面談で、次の7日で解く問題と「終わりの条件」を決めていました。")

        medical = case(
            "medical-math-english", "医学部受験対策",
            "医学部受験のために、数学と英語を指導",
            "医学部受験を目指す生徒に、数学と英語を教えた事例です。",
            "目的：医学部受験への対策。指導科目：数学・英語。",
            "医学部受験の指導事例です。医学部合格の実績として掲載しているものではありません。",
            '<a href="/study-guides/english-reading-diagnosis/">英語の例題と詳しい解説</a>'
            '<a href="/university-exam/">数学・英語の大学受験指導</a>',
            "理科に時間を取られ、数学と英語の演習が細切れになる型です。"
            "数学は大問の最後まで届かず、英語は長文で時間が足りない。"
            "どちらも「演習量が足りない」と片づけられがちですが、実際は1回の演習で"
            "何を確認するかが決まっていないことが原因でした。",
            ["<strong>数学は、完答より部分点の設計から。</strong>小問のつながりを読み、"
             "取れる小問を先に確実に取る順番を決めました。捨てる設問を事前に決めておくことで、"
             "試験中の判断を減らしています。",
             "<strong>英語は、設問を先に読み、根拠の段落を探す。</strong>全文を訳してから"
             "解くのをやめ、設問の順に根拠を拾う読み方へ変えました。和訳・記述は、"
             "採点者が見る要素（主語・時制・語法）を先に確認します。",
             "<strong>1週間の科目配分を固定する。</strong>理科の演習を削らずに数学・英語を"
             "確保するため、曜日ごとに科目を固定しました。"],
            "週1回90分の授業で、数学と英語を隔週ではなく毎回半分ずつ扱い、"
            "残りの日は理科と数学・英語を曜日で分ける形です。答案は写真で提出し、"
            "授業までに添削の指摘を返していました。")

        futoko = case(
            "futoko-foreign-language-university", "不登校からの大学合格",
            "不登校から、関西の外国語大学に合格",
            "不登校の状態から、関西の外国語大学に合格した指導事例があります。",
            "確認できている結果：関西の外国語大学への合格。",
            "氏名・学校名・個人の詳しい経歴は掲載していません。個別の結果であり、"
            "同じ結果や期間を保証するものではありません。",
            '<a href="/study-coaching/">学習管理・コーチングの進め方</a>'
            '<a href="/online-tutoring/">オンライン受講の方法</a>',
            "勉強を再開すること自体が目的になり、入試の日付から逆算できていない型です。"
            "体調に波があり、予定どおりに進まない日が前提になります。"
            "まず、受験方式・必要な科目・出願資格を先に確認し、そこから逆算して"
            "「最低限これだけは進める」という線を引きました。",
            ["<strong>1日の量を小さく決め、できた日を数える。</strong>最初から長時間を"
             "目標にせず、短い日・通常の日・休む日の3段階で計画を組みました。",
             "<strong>出願資格と科目を先に確定する。</strong>卒業見込み・高卒認定・"
             "調査書の扱いを学校と確認し、受験する方式を絞ってから学習の中身を決めました。",
             "<strong>外国語大学の形式に合わせる。</strong>英語中心の配点と、リスニング・"
             "面接の有無を確認し、過去問で時間配分を固めました。"],
            "通話が難しい時期は、答案の写真と文章のやり取りだけで進め、"
            "調子が戻った週にビデオ通話の授業へ切り替える形です。"
            "週の面談では、できた日を数え、翌週の量を増やすか据え置くかを決めていました。",
            '<p class="s64-note">この事例は、合格が確認できている唯一の事例です。'
            "指導期間・点数の変化・併願校は、本人と保護者の同意がないため公表していません。</p>")

        read_section = (
            '<section id="s64-cases-read" class="s64-cases-read">'
            "<h2>このページの読み方：何を載せ、何を載せていないか</h2>"
            + island("確認できた事実だけを載せ、点数や期間など未確認の数字は載せていません。")
            + "<p>塾の事例ページは、成果を大きく見せようとすると、確認していない点数や"
            "期間を書き足したくなります。黒田塾では、本人と保護者の同意が取れた範囲、"
            "かつ事実として確認できた範囲だけを載せています。その代わり、"
            "「どんな課題から、何を見直し、どう進めたか」を具体的に書いています。</p>"
            + table("載せていること・載せていないこと",
                    ["項目", "このページ", "理由"],
                    [["指導した科目・対象", "載せている", "何を教えたかの事実"],
                     ["課題の型と見直した点", "載せている", "同じ状況の人が参考にできる"],
                     ["合格が確認できた事例", "1件（関西の外国語大学）", "確認できた範囲だけ"],
                     ["年度別の人数・合格率", "載せていない", "一人ずつ確認できる形で集計していない"],
                     ["指導期間・点数の変化", "載せていない", "本人・保護者の同意と確認が必要"],
                     ["生徒・保護者の口コミ", "載せていない", "引用の許可を得た声のみ掲載する方針"]],
                    [26, 34, 40])
            + "</section>")

        mid = (
            read_section + todai + medical + futoko +
            '<section id="s64-results">'
            "<h2>合格実績の言い方｜確認できている範囲と、公表していない理由</h2>"
            + island("累計50人以上を指導し、東大・早慶・明治・法政・医学部・難関中学などへの指導があります。")
            + "<p>黒田塾では、合格実績を「累計50人以上の指導」と、"
            "「東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・医学部・難関中学・"
            "外国語大学などへの合格指導」という形でお伝えしています。</p>"
            "<p>年度別・大学別の人数や合格率は公表していません。理由は2つあります。"
            "1つは、在籍した期間と合格した年度を一人ずつ突き合わせて集計した資料を"
            "持っていないこと。もう1つは、人数が少ないため、年度と大学を組み合わせると"
            "個人が特定されやすいことです。確認できていない数字を推測で補うより、"
            "確認できた範囲をそのまま書くほうが、塾を選ぶ判断に使えると考えています。</p>"
            + table("実績の言い方と、その根拠",
                    ["言い方", "根拠", "注意"],
                    [["累計50人以上を指導", "本人の指導記録", "実人数。在籍期間は異なる"],
                     ["東大・早慶・明治・法政・医学部・難関中学・外国語大学などへ合格指導",
                      "確認できた合格の報告", "年度・人数は非公表"],
                     ["不登校から関西の外国語大学へ合格", "確認できた1件", "個別の結果。同じ結果は保証しない"]],
                    [38, 30, 32])
            + '<p class="s64-note">合格を保証するものではありません。'
            "成績や合否は、それまでの学習量・体調・出願状況によって変わります。</p>"
            "</section>"
            '<section id="s64-patterns">'
            "<h2>相談の型別に、どこから手をつけるか</h2>"
            + island("伸びない・続かない・書けない・通えない・宿題が多い、の5つに分けて進めます。")
            + "<p>事例は一例ですが、相談の入口は大きく5つに分かれます。"
            "どれも、最初に「どこで止まっているか」を分けるところから始めます。</p>"
            + table("よくある相談と、最初に確認すること",
                    ["相談の型", "最初に確認すること", "最初の7日でやること"],
                    [["通っても伸びない", "授業で分かったか、家で再現できたか", "同じ型の問題を1問だけ自力で解く"],
                     ["計画が続かない", "1日の量と、終わりの条件が決まっているか", "短い日・通常の日の2段階で組む"],
                     ["記述で点が取れない", "条件の拾い方と、根拠の位置", "答案1通を、条件と根拠に分けて書き直す"],
                     ["学校に行きにくい", "使える時間帯と、体調の波", "できた日を数える。量は増やさない"],
                     ["塾の宿題が回らない", "宿題の優先順位と量", "やる問題を3割に絞り、終わりの条件を決める"]],
                    [26, 38, 36])
            + "</section>"
            '<section id="s64-method">'
            "<h2>事例を支えている、指導の4ステップ</h2>"
            + island("診断→週の計画→1対1の授業と添削→週次・月次の修正、の4段階です。")
            + four_steps()
            + "<h3>1週間の学習サイクル（例）</h3>"
            + week_table("面談＋授業（週1回）の場合の、1週間の型")
            + "<h3>塾の形態別に、何が違うか</h3>"
            + compare_table()
            + "</section>"
            '<section id="s64-cases-faq">'
            "<h2>指導事例について、よくある質問</h2>"
            + island("事例は講師による紹介で、口コミの引用ではありません。")
            + '<details class="answer-box"><summary>掲載されている事例は、本当にあった指導ですか？</summary>'
            "<p>はい。黒田清友が実際に担当した指導の中から、個人が特定されない形で書いています。"
            "生徒・保護者の発言を引用したものではなく、講師による事例紹介です。</p></details>"
            '<details class="answer-box"><summary>同じ状況なら、同じ結果になりますか？</summary>'
            "<p>保証はできません。事例は個別の結果で、指導期間・開始時の状況・使える時間が違えば"
            "結果も変わります。相談では、現在地から次の一手を決めるところまでをお伝えします。</p></details>"
            '<details class="answer-box"><summary>合格実績の人数や合格率は、なぜ出していないのですか？</summary>'
            "<p>年度別・大学別の人数を一人ずつ確認して集計した資料がないことと、"
            "人数が少ないため個人が特定されやすいことが理由です。確認できた範囲だけを載せています。</p></details>"
            '<details class="answer-box"><summary>事例に近い状況でも、相談だけできますか？</summary>'
            "<p>できます。入塾は任意で、相談だけで終えてもかまいません。"
            "無理な勧誘はしません。</p></details>"
            "</section>"
            '<div class="case-cta"><h2>現在の状況をそのまま相談できます</h2>'
            "<p>志望校・学年・困っている科目・現在使っている教材が分かれば、"
            "授業が必要か、学習管理を中心にするかも含めて整理します。"
            "相談だけでも歓迎で、入塾は任意です。</p>"
            '<a class="btn btn-line" data-line-cta="cases-line-2" href="https://lin.ee/VKV65IQ" '
            'rel="noopener" target="_blank">無料相談を申し込む</a></div>'
            '<p class="editorial-note">このページは講師による事例紹介で、生徒・保護者の発言の引用ではありません。'
            "指導期間、点数の変化、詳しい指導経過など、公表していない情報を補って成果を誇張することはしていません。</p>"
            "</div>")

        html = html[:start] + mid + html[end:]
        # 要点を更新
        html = replace_once(
            html,
            "<li>掲載しているのは3件の指導事例（東大文科一類の日本史・数学、医学部受験の数学・英語、"
            "不登校からの外国語大学合格）</li>",
            "<li>3件の指導事例を、課題の型・見直したこと・週の進め方まで書いています"
            "（東大文科一類の日本史・数学、医学部受験の数学・英語、不登校からの外国語大学合格）</li>")
        return html

    apply(path, "s64-cases-read", fn, check)


# --------------------------------------------------------------------------- #
# 7. /hoshu/ と /learning-check/ の記事の中身
# --------------------------------------------------------------------------- #
def article_pages(check: bool) -> None:
    path = "hoshu/index.html"

    def fn_hoshu(html: str) -> str:
        block = (
            '<!-- s64:hoshu -->' + TRUST_CSS +
            '<section id="s64-hoshu-tsumazuki">'
            "<h2>補習でよくあるつまずきと、戻る単元の目安</h2>"
            + island("つまずきは学年ではなく単元で探し、自力で解ける所まで戻って積み直します。")
            + "<p>「どこから分からなくなったか」が分からないまま、今の学年の問題を解き続けると、"
            "分からない所が増えていきます。補習では、テストやワークの間違いから"
            "止まった単元を特定し、そこまで戻ります。目安として、よく止まる単元を整理します。</p>"
            + table("教科別・よく止まる単元と、戻る順番",
                    ["教科", "よく止まる単元", "戻る順番の例", "見分け方"],
                    [["算数・数学", "割合・比・一次方程式・関数",
                      "分数→割合→比／正負の数→文字式→一次方程式→関数",
                      "文章題で式が立てられないときは、割合か比に戻る"],
                     ["英語", "品詞・文型・時制",
                      "単語→品詞→文型→時制→関係詞",
                      "長文で主語と動詞が取れないときは、文型に戻る"],
                     ["国語", "指示語・段落の関係",
                      "語彙→指示語→段落の要点→記述",
                      "「どういうことか」で答えがずれるときは、指示語に戻る"],
                     ["理科", "計算・用語の意味",
                      "用語→公式の意味→計算→グラフ",
                      "公式は覚えているが使えないときは、公式の意味に戻る"]],
                    [16, 26, 34, 24])
            + "<p>戻る単元は、学年をまたぐことがあります。中学生でも小学5年の割合に戻る方が、"
            "結果として早く追いつける場合は少なくありません。</p>"
            "</section>"
            '<section id="s64-hoshu-text">'
            "<h2>学校の教材と、市販の教材。どちらを使うか</h2>"
            + island("学校の授業とテストにつなげるなら、教科書・ワーク・プリントを優先します。")
            + table("教材の選び方",
                    ["状況", "使う教材", "理由"],
                    [["定期テストに間に合わせたい", "学校のワーク・プリント", "出題範囲と形式が一致する"],
                     ["前の学年に戻ってやり直したい", "教科書＋薄い問題集", "説明が戻れて、量を絞れる"],
                     ["入試の形式に慣れたい", "過去問・入試問題集", "配点と時間配分を確かめられる"],
                     ["塾の宿題が多くて回らない", "塾の教材を優先し、量を絞る", "二重にやらずに済む"]],
                    [28, 34, 38])
            + "<p>黒田塾の補習では、学校の教材を優先します。市販の教材を買い足すのは、"
            "学校の教材では足りないと分かった単元だけです。</p>"
            "</section>"
            '<section id="s64-hoshu-tsuzuku">'
            "<h2>補習を続けるか、受験対策に移るかの判断</h2>"
            + island("学校のテストで再現できたら、次の段階へ移る合図です。")
            + table("移る合図と、まだ補習を続ける合図",
                    ["見るポイント", "受験対策に移る合図", "補習を続ける合図"],
                    [["学校のテスト", "同じ単元で8割を安定して取れる", "単元によって点のばらつきが大きい"],
                     ["自力の再現", "解説を閉じて、同じ型を解ける", "解説を見れば分かるが、1人では止まる"],
                     ["課題の量", "決めた量を、時間内に終えられる", "量を増やすと未完了が続く"],
                     ["志望校", "入試の形式と配点が決まっている", "進路の候補がまだ絞れていない"]],
                    [24, 38, 38])
            + "<p>移る時期は、学年ではなく、この4つの状態で決めます。"
            "補習と受験対策を同時に進めることもできます。"
            '<a href="/pricing/">料金とプラン</a>は、面談の有無と授業の回数で選べます。</p>'
            "</section>")
        marker = '<h2>塾を探し始めた方へ：あわせて読みたいガイド</h2>'
        return insert_before(html, marker, block)

    apply(path, "<!-- s64:hoshu -->", fn_hoshu, check)

    path = "learning-check/index.html"

    def fn_lc(html: str) -> str:
        block = (
            '<!-- s64:learning-check -->' + TRUST_CSS +
            '<section id="s64-lc-result">'
            "<h2>結果の3タイプと、最初の7日でやること</h2>"
            + island("結果は、止まっている場所を確かめるための手がかりです。合否の判定ではありません。")
            + "<p>学習チェックの結果は、大きく3つのタイプに分かれます。"
            "どのタイプでも、最初の7日は「増やす」より「絞る」ほうが進みます。</p>"
            + table("結果タイプ別・最初の7日",
                    ["タイプ", "よくある結果", "最初の7日", "避けたいこと"],
                    [["理解で止まっている", "解説は分かるが、自力で解けない",
                      "解説を閉じて同じ型を1問。できなければ前の単元へ戻る", "問題集を最初から解き直す"],
                     ["手順で止まっている", "方針は立つが、計算・記述で落とす",
                      "答案の型（条件→方針→計算→検算）を1枚書く", "速さだけを上げる"],
                     ["管理で止まっている", "計画が続かない・宿題が残る",
                      "1日の量と終わりの条件を決め、できた日を数える", "1日の量を増やす"]],
                    [18, 30, 32, 20])
            + "<h2>このチェックで分かること・分からないこと</h2>"
            + table("学習チェックの範囲",
                    ["項目", "分かること", "分からないこと"],
                    [["困りごとの整理", "どの場面で止まりやすいか", "学力の全体像"],
                     ["最初の一手", "まず試す確認方法と課題", "志望校との距離"],
                     ["教材の相性", "解説の読み方と合う教材の型", "合格可能性"]],
                    [24, 38, 38])
            + '<p class="s64-note">このチェックは、学力・合格可能性を判定するテストではありません。'
            "選択内容は端末内で処理し、保存・送信は行いません。</p>"
            + "<h2>結果を持って、相談する場合</h2>"
            + "<p>結果の画面は、そのままLINEに貼れます。学年・志望校・結果を送っていただければ、"
            "黒田が直接、次に優先する1つを返します。返信は原則24時間以内です。"
            "相談だけでも歓迎で、入塾は任意です。</p>"
            "</section>")
        marker = '<section class="r21-section" id="r21-related-entry">'
        if marker not in html:
            marker = '<h2>30分の無料相談で、まず整理する3つのこと</h2>'
        return insert_before(html, marker, block)

    apply(path, "s64:learning-check", fn_lc, check)



# --------------------------------------------------------------------------- #
# 8. カニバリ解消（専門対策ページのH1から「塾」を外す）
# --------------------------------------------------------------------------- #
def h1_fix(check: bool) -> None:
    fixes = [
        ("specialty/march/index.html",
         "<h1>MARCHの塾・専門対策。<br/>5大学の傾向に合わせ、併願まで設計する。</h1>",
         "<h1>MARCH専門対策。<br/>5大学の傾向に合わせ、併願まで設計する。</h1>"),
        ("specialty/kankandoritsu/index.html",
         "<h1>関関同立の塾・専門対策。<br/>4大学の配点と日程を並べ、第一志望から逆算する。</h1>",
         "<h1>関関同立の専門対策。<br/>4大学の配点と日程を並べ、第一志望から逆算する。</h1>"),
    ]
    for path, old, new in fixes:
        raw = read(path)
        if old in raw:
            if not check:
                write(path, raw.replace(old, new, 1))
            results.append(f"{'would fix' if check else 'fixed'} H1: {path}")
        elif new in raw:
            results.append(f"skip (already): H1 {path}")
        else:
            results.append(f"NO CHANGE: H1 {path}")


# --------------------------------------------------------------------------- #
# 9. サジェスト語をH2・FAQへ引き上げ
# --------------------------------------------------------------------------- #
def keyword_h2(check: bool) -> None:
    renames = [
        ("daigaku-juken/juku-hiyou/index.html",
         "文部科学省の調査値の読み方", "高3の塾代は、平均いくらか｜文部科学省の調査値の読み方",
         "s64:kw:juku-hiyou"),
        ("daigaku-juken/ronin/index.html",
         "費用の計算", "浪人の塾・予備校の費用は、いくらか",
         "s64:kw:ronin"),
        ("study-guides/juku-itsukara/index.html",
         "高1・高2で始める場合", "高1から塾はいつから？高1・高2で始める場合",
         "s64:kw:itsukara"),
        ("study-guides/juku-hiyo-souba/index.html",
         "まず、全国平均の数字を見る", "高校生の塾の費用相場は、いくらか",
         "s64:kw:souba"),
    ]
    for path, old, new, marker in renames:
        raw = read(path)
        if marker in raw:
            results.append(f"skip (already): {path} [{marker}]")
            continue
        if f"<h2>{old}</h2>" not in raw:
            results.append(f"NO CHANGE: {path} [H2 not found: {old}]")
            continue
        html = raw.replace(f"<h2>{old}</h2>", f"<h2>{new}</h2>", 1)
        html = html.replace(f'<a href="#sec-', f'<a href="#sec-')  # no-op
        # 目次ラベルも同期（完全一致のアンカーテキストのみ）
        html = html.replace(f">{old}</a>", f">{new}</a>", 2)
        html = html.replace("<!-- s64:kw -->", "")
        html = html.replace("<main", f"<!-- {marker} --><main", 1)
        if not check:
            write(path, html)
        results.append(f"{'would rename' if check else 'renamed'} H2: {path} [{old}] -> [{new}]")

    # /futoko/: 昼間・午前中
    path = "futoko/index.html"

    def fn_futoko(html: str) -> str:
        block = (
            '<!-- s64:kw:futoko-hiru -->' + TRUST_CSS +
            '<section id="s64-futoko-hiru">'
            "<h2>不登校の子は、昼間・午前中に勉強できるか</h2>"
            + island("生活リズムを戻すことと、昼間に学習の枠を置くことを分けて考えます。")
            + "<p>不登校の時期は、昼夜が逆転していたり、午前中だけ調子が悪かったりと、"
            "時間帯によって状態が変わることがあります。最初から「朝から勉強する」と決めず、"
            "いま起きられる時刻と、集中できた時間帯を1週間記録するところから始めます。</p>"
            + table("昼間・午前中に勉強を置くときの組み方",
                    ["時間帯", "向いていること", "避けたいこと"],
                    [["午前中", "暗記・計算など、短く区切れる作業", "長時間の連続した授業"],
                     ["午後", "読解・記述など、頭を使う作業", "予定を詰め込みすぎる"],
                     ["夕方〜夜", "復習・翌日の準備", "生活リズムをさらに後ろへずらす"]],
                    [22, 40, 38])
            + "<p>授業や面談の時間帯は、黒田と相談して決めます。平日の昼間や午前中を希望する場合も、"
            "まずは希望の時間帯を送ってください。空き状況を確認したうえで日時を決めます。"
            "特定の曜日・時間帯の枠を確約するものではありません。</p>"
            + '<p class="s64-note">学校の出席扱いや単位の条件は、学校と自治体が決めます。'
            "このページの内容は、学習の進め方についての一般的な整理です。</p>"
            "</section>")
        marker = '<h2>学年別の進め方</h2>'
        return insert_before(html, marker, block)

    apply(path, "s64:kw:futoko-hiru", fn_futoko, check)

    # /hattatsu/: 大学受験・配慮
    path = "hattatsu/index.html"

    def fn_hattatsu(html: str) -> str:
        block = (
            '<!-- s64:kw:hattatsu-daigaku -->' + TRUST_CSS +
            '<section id="s64-hattatsu-daigaku">'
            "<h2>発達障害のある子の大学受験｜方式の選び方と配慮の確認</h2>"
            + island("一般選抜と総合型の使い分け、配慮の申請時期を、出願の前から決めます。")
            + "<p>大学受験では、得意な科目で点を取りやすい方式を選べるかどうかが大きくなります。"
            "一般選抜は科目と配点が決まっているため、得意科目の比率が高い学部を選ぶ形があります。"
            "総合型選抜・学校推薦型選抜は、書類・小論文・面接が中心で、"
            "試験の時間や形式が一般選抜と異なります。どちらが合うかは、"
            "科目の得意不得意と、準備に使える時間で変わります。</p>"
            + table("受験方式ごとに、確認すること",
                    ["方式", "評価の中心", "子の状況に合わせて確認したいこと"],
                    [["一般選抜", "科目試験の得点", "得意科目の配点比率と、試験時間の延長の可否"],
                     ["総合型選抜", "書類・小論文・面接", "面接や発表の形式、準備期間の長さ"],
                     ["学校推薦型選抜", "評定と試験・書類", "評定の条件と、学校の推薦の可否"]],
                    [22, 30, 48])
            + "<p>受験上の配慮（試験時間の延長、別室での受験など）は、"
            "大学ごとに申請の方法と期限が決まっています。多くは出願の前後に申請し、"
            "医師の診断書や学校の意見書などの書類を求められます。"
            "制度の対象や必要書類は大学によって異なるため、志望校の入試要項で必ず確認してください。"
            "黒田塾は申請の代行はできませんが、申請の時期が学習計画と重ならないよう、"
            "出願までの予定に組み入れます。</p>"
            + '<p class="s64-note">黒田塾は医療・療育・診断の機関ではありません。'
            "配慮の可否を判断するものでもありません。制度の説明は一般的な範囲で、"
            "適用を保証するものではありません。</p>"
            "</section>")
        marker = '<h2>受験や定期テストへのつなぎ方</h2>'
        return insert_before(html, marker, block)

    apply(path, "s64:kw:hattatsu-daigaku", fn_hattatsu, check)


# --------------------------------------------------------------------------- #
# 10. 主要都道府県ページの固有化（大学の入試形式と併願の組み方）
# --------------------------------------------------------------------------- #
PREF = {
    "tokyo": ("東京都", [
        ("東京大学", "国立", "前期・後期。二次は記述中心", "前期日程に合わせて私立を組む"),
        ("東京都立大学", "公立", "共通テスト＋個別試験。前期・後期", "後期の有無を先に確認"),
        ("早稲田大学", "私立", "学部別の個別方式", "同一方式の複数受験の扱いを確認"),
        ("慶應義塾大学", "私立", "学部別。方式が大きく違う", "第一志望の方式を1つに決める"),
        ("明治大学", "私立", "個別方式と共通テスト利用", "共通テスト利用の出願条件を確認"),
    ]),
    "kanagawa": ("神奈川県", [
        ("横浜国立大学", "国立", "共通テスト＋個別試験（前期・後期）", "前期の日程と私立の併願を重ねる"),
        ("横浜市立大学", "公立", "共通テスト＋個別試験", "中期・後期の有無を確認"),
        ("神奈川県立保健福祉大学", "公立", "共通テスト＋個別試験", "募集人員の少なさを確認"),
        ("慶應義塾大学", "私立", "学部別の個別方式", "学部ごとの配点差を確認"),
        ("青山学院大学", "私立", "個別方式と共通テスト利用", "学部の方式を確認"),
    ]),
    "saitama-ken": ("埼玉県", [
        ("埼玉大学", "国立", "共通テスト＋個別試験（前期・後期）", "前期の日程を私立と重ねる"),
        ("埼玉県立大学", "公立", "共通テスト＋個別試験", "中期・後期の有無を確認"),
        ("獨協大学", "私立", "個別方式と共通テスト利用", "外国語系の配点を確認"),
        ("文教大学", "私立", "個別方式と共通テスト利用", "学部の方式を確認"),
        ("東洋大学", "私立", "個別方式と共通テスト利用", "複数受験の扱いを確認"),
    ]),
    "chiba-ken": ("千葉県", [
        ("千葉大学", "国立", "共通テスト＋個別試験（前期・後期）", "学部ごとの配点を確認"),
        ("千葉県立保健医療大学", "公立", "共通テスト＋個別試験", "募集人員と実習の条件を確認"),
        ("千葉工業大学", "私立", "個別方式と共通テスト利用", "数学・理科の配点を確認"),
        ("神田外語大学", "私立", "個別方式と共通テスト利用", "英語の配点と面接の有無を確認"),
    ]),
    "aichi": ("愛知県", [
        ("名古屋大学", "国立", "共通テスト＋個別試験（前期・後期）", "学部ごとの二次配点を確認"),
        ("名古屋工業大学", "国立", "共通テスト＋個別試験", "数学・理科の配点を確認"),
        ("名古屋市立大学", "公立", "共通テスト＋個別試験", "中期・後期の有無を確認"),
        ("南山大学", "私立", "個別方式と共通テスト利用", "外国語系の配点を確認"),
        ("名城大学", "私立", "個別方式と共通テスト利用", "学部ごとの方式を確認"),
    ]),
    "osaka-fu": ("大阪府", [
        ("大阪大学", "国立", "共通テスト＋個別試験（前期・後期）", "学部ごとの二次配点を確認"),
        ("大阪教育大学", "国立", "共通テスト＋個別試験", "実技・面接の有無を確認"),
        ("大阪公立大学", "公立", "共通テスト＋個別試験。前期・中期・後期", "中期の日程を私立と重ねる"),
        ("関西大学", "私立", "個別方式と共通テスト利用", "学部ごとの配点を確認"),
        ("近畿大学", "私立", "個別方式と共通テスト利用", "学部の多さから併願先を絞る"),
    ]),
    "kyoto": ("京都府", [
        ("京都大学", "国立", "共通テスト＋個別試験。二次は記述中心", "記述の配点と時間を先に確認"),
        ("京都教育大学", "国立", "共通テスト＋個別試験", "実技・面接の有無を確認"),
        ("京都工芸繊維大学", "国立", "共通テスト＋個別試験", "数学・理科の配点を確認"),
        ("京都府立医科大学", "公立", "共通テスト＋個別試験", "募集人員と二次配点を確認"),
        ("同志社大学", "私立", "学部別の個別方式", "学部ごとの方式を確認"),
        ("立命館大学", "私立", "方式ごとに配点が違う", "同一方式の複数受験の扱いを確認"),
    ]),
    "hyogo": ("兵庫県", [
        ("神戸大学", "国立", "共通テスト＋個別試験（前期・後期）", "学部ごとの二次配点を確認"),
        ("兵庫教育大学", "国立", "共通テスト＋個別試験", "面接・実技の有無を確認"),
        ("兵庫県立大学", "公立", "共通テスト＋個別試験", "学部・キャンパスごとの方式を確認"),
        ("関西学院大学", "私立", "個別方式と共通テスト利用", "学部ごとの方式を確認"),
        ("甲南大学", "私立", "個別方式と共通テスト利用", "理科系の配点を確認"),
    ]),
    "fukuoka": ("福岡県", [
        ("九州大学", "国立", "共通テスト＋個別試験（前期・後期）", "学部ごとの二次配点を確認"),
        ("九州工業大学", "国立", "共通テスト＋個別試験", "数学・理科の配点を確認"),
        ("福岡教育大学", "国立", "共通テスト＋個別試験", "面接・実技の有無を確認"),
        ("福岡県立大学", "公立", "共通テスト＋個別試験", "中期・後期の有無を確認"),
        ("西南学院大学", "私立", "個別方式と共通テスト利用", "外国語系の配点を確認"),
        ("福岡大学", "私立", "個別方式と共通テスト利用", "学部の多さから併願先を絞る"),
    ]),
    "hokkaido": ("北海道", [
        ("北海道大学", "国立", "共通テスト＋個別試験（前期・後期）", "学部ごとの個別試験の科目を確認"),
        ("北海道教育大学", "国立", "共通テスト＋個別試験", "課程とキャンパスを先に確認"),
        ("小樽商科大学", "国立", "共通テスト＋個別試験", "英語・数学の配点を確認"),
        ("札幌医科大学", "公立", "共通テスト＋個別試験", "二次配点の大きさを確認"),
        ("北海学園大学", "私立", "個別方式と共通テスト利用", "学部ごとの方式を確認"),
        ("北星学園大学", "私立", "個別方式と共通テスト利用", "英語・福祉系の配点を確認"),
    ]),
}


def pref_pages(check: bool) -> None:
    for slug, (name, univs) in PREF.items():
        path = f"specialty/{slug}/index.html"
        marker = f"s64:pref:{slug}"

        def fn(html: str, name=name, univs=univs) -> str:
            rows = [[u, kind, style, note] for u, kind, style, note in univs]
            block = (
                f"<!-- {marker} -->" + TRUST_CSS +
                '<section id="s64-pref-shikumi">'
                f"<h2>{name}の大学入試は、共通テストと個別試験をどう組み合わせるか</h2>"
                + island("国公立は共通テスト＋個別試験、私立は個別方式と共通テスト利用に分かれます。")
                + f"<p>{name}の志望校を決めるときは、大学名より先に「どの方式で受けるか」を分けます。"
                "国立は共通テストと個別試験（二次）の両方が必要で、前期・後期の日程があります。"
                "公立は共通テストと個別試験が中心で、中期・後期を置く大学もあります。"
                "私立は、大学独自の個別方式と、共通テストの結果を使う方式に分かれます。"
                "同じ大学でも学部ごとに配点が違うため、志望学部の募集要項で確認してください。</p>"
                + table(f"{name}で志望校になりやすい大学の、一般選抜の型",
                        ["大学", "設置区分", "一般選抜の型（目安）", "併願で見る点"],
                        rows, [30, 12, 32, 26])
                + "<p>併願を組むときは、次の順で決めます。①第一志望の方式と日程を確定する。"
                "②同じ方式で受けられる併願校を2〜3校置く。③共通テスト利用の出願条件"
                "（科目・配点・判定の型）を確認する。④受験料と入学手続の期限を一覧にする。"
                "この順番なら、出願の直前に科目の追加が必要になることを避けられます。</p>"
                + '<p class="s64-note">方式・科目・配点・日程は年度で変わります。'
                "必ず志望学部の最新の募集要項と、大学が公表する過去問で確認してください。"
                "合格を保証するものではありません。</p>"
                "</section>")
            marker_html = '<section id="s64-pref-shikumi">'
            if marker_html in html:
                return html
            needle = "<h2>対策の進め方</h2>"
            return insert_before(html, needle, block)

        apply(path, marker, fn, check)


# --------------------------------------------------------------------------- #
# 11. /for-parents/ の入口に、不登校・発達特性のカードを追加
# --------------------------------------------------------------------------- #
def parents_cards(check: bool) -> None:
    path = "for-parents/index.html"

    def fn(html: str) -> str:
        old = ('<div class="r21-card"><h3>中学受験の宿題が残る</h3><p>課題量と止まる箇所を分け、'
               '今の塾との併用を相談できます。</p><a href="/junior-homework-support/">宿題・算数の指導例を見る</a></div></div></section>')
        new = ('<!-- s64:parents-cards --><div class="r21-card"><h3>中学受験の宿題が残る</h3><p>課題量と止まる箇所を分け、'
               '今の塾との併用を相談できます。</p><a href="/junior-homework-support/">宿題・算数の指導例を見る</a></div>'
               '<div class="r21-card"><h3>学校に行きにくい時期がある</h3>'
               '<p>通塾せず、通話が難しい時期は文章だけで。出席・単位の確認先も分けます。</p>'
               '<a href="/futoko/">不登校の子のオンライン個別指導を見る</a></div>'
               '<div class="r21-card"><h3>集中や読み書きに偏りがある</h3>'
               '<p>1問を小さく分け、課題と指摘は文章で残します。診断・療育は行いません。</p>'
               '<a href="/hattatsu/">発達障害・グレーゾーンの学習支援を見る</a></div></div>'
               '<p><a href="/contact/">相談の入口（LINE・相談文・30分の流れ）を見る</a></p></section>')
        return replace_once(html, old, new)

    apply(path, "s64:parents-cards", fn, check)



# --------------------------------------------------------------------------- #
# 12. 料金・特商法・塾ページにも安心材料を明記
# --------------------------------------------------------------------------- #
def trust_pages(check: bool) -> None:
    specs = [
        ("pricing/index.html", "s64:trust:pricing",
         "料金と契約の前に、確かめておけること",
         "料金は表示のとおりで、入会金はありません。契約の条件は、入る前に文書で確認できます。",
         "<h2>月額料金と、月4セットで受けられる内容</h2>"),
        ("legal/index.html", "s64:trust:legal",
         "契約前に、書面で確認できること",
         "販売条件に加えて、契約前に確認できることをまとめました。",
         "<h2>指導・添削・相談（役務）の販売条件</h2>"),
        ("juku/index.html", "s64:trust:juku",
         "入塾を決める前に、確かめておけること",
         "相談だけで終えてもかまいません。契約の条件は、入る前に文書で確認できます。",
         "<h2>入塾前に、30分の無料受験戦略診断を使えます</h2>"),
    ]
    for path, marker, h2, island_text, needle in specs:
        def fn(html: str, marker=marker, h2=h2, island_text=island_text, needle=needle) -> str:
            block = (f"<!-- {marker} -->" + TRUST_CSS +
                     f'<section id="{marker.split(":")[-1]}-trust">'
                     f"<h2>{h2}</h2>" + island(island_text) + TRUST_LIST + "</section>")
            if needle not in html:
                raise SystemExit(f"trust needle not found: {path}")
            return insert_before(html, needle, block)
        apply(path, f"<!-- {marker} -->", fn, check)


# --------------------------------------------------------------------------- #
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    check = args.check

    strip_prefill_tags(check)
    relabel_form_cta(check)
    contact_top(check)
    home_cvr(check)
    method_pages(check)
    nav_links(check)
    cases_expand(check)
    article_pages(check)
    h1_fix(check)
    keyword_h2(check)
    pref_pages(check)
    parents_cards(check)
    trust_pages(check)

    for r in results:
        print(r)
    bad = [r for r in results if r.startswith(("NO CHANGE", "s48 JS: NO"))]
    print(f"\n{len(results)} steps, {len(bad)} warnings")
    return 1 if bad and not check else 0


if __name__ == "__main__":
    raise SystemExit(main())
