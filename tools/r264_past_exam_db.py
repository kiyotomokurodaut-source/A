#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r264: 過去問DBの大学別データページ4件を /data/ に追加する。

    python3 tools/r264_past_exam_db.py   # 生成・適用（冪等）

対象: 京大理系（1998〜2026・174問）／阪大理系・東北大理系・一橋（照合済みの
2019〜2026年のみ集計。阪大40問・東北大48問・一橋40問）。

データの正本は ~/workspace/seo-sprint/past-exam-db/ の各 data-draft.csv
（電数図書館の分野別出題表を転記し、複数出典で照合したもの）。
本文の集計値（ランキング・年度別一覧）はCSVから計算して埋める。
大問別・期間別の表と本文は、同ディレクトリ articles/ の検証済み下書きを
転記した（数値は公開前にCSVと突き合わせて検証する運用）。

表記ルール:
* 京大は全174問が2出典以上で照合済みのため全期間を集計する。
* 阪大・東北大・一橋は、照合済みの2019〜2026年のみを主集計とし、
  1998〜2018年を含む全期間の集計は「単一出典に基づく集計・照合中」と
  明記した別節に分ける。data.csv / data.json の収録も照合済み範囲のみ。
* 問題文は転載しない（年度・大問番号・分野のメタデータと集計のみ）。
"""
from __future__ import annotations

import csv
import html
import io
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
DB_DIR = Path("/home/hatch/workspace/seo-sprint/past-exam-db")

SITE = "https://kurodaschool.jp"
TODAY = "2026-12-14"
TODAY_JA = "2026年12月14日"
H = html.escape

DOMAIN_ORDER = ["微積分", "立体の体積", "極限", "確率・場合の数", "整数", "図形と方程式",
                "ベクトル", "数列", "三角関数", "指数・対数", "複素数", "行列",
                "図形と計量", "関数・方程式", "論証", "データの分析"]


def load_rows(name: str) -> list[dict]:
    out = []
    with open(DB_DIR / name / "data-draft.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            out.append({
                "year": int(r["year"]), "q": int(r["question"]),
                "source_label": r["source_label"], "primary": r["primary"],
                "domains": r["domains"].split("|"),
                "sources": r["sources"].split("|"),
                "conflict": r["conflict"] == "1",
            })
    return out


def pct(n: int, t: int) -> str:
    return f"{n / t * 100:.1f}%"


def rank_table(rs: list[dict], recent: bool = False) -> str:
    t = len(rs)
    prim = Counter(r["primary"] for r in rs)
    tags = Counter(d for r in rs for d in r["domains"])
    rec = Counter(r["primary"] for r in rs if r["year"] >= 2017)
    head = ("<tr><th>順位</th><th>分野</th><th>主分野</th><th>割合</th><th>タグ込み</th>"
            + ("<th>直近10年</th>" if recent else "") + "</tr>")
    body = ""
    for i, (d, n) in enumerate(prim.most_common(), start=1):
        body += (f"<tr><td>{i}</td><td><strong>{H(d)}</strong></td><td>{n}</td>"
                 f"<td>{pct(n, t)}</td><td>{tags[d]}</td>"
                 + (f"<td>{rec[d]}</td>" if recent else "") + "</tr>")
    return (f'<div class="table-scroll"><table class="guide-table"><thead>{head}</thead>'
            f"<tbody>{body}</tbody></table></div>")


def years_table(rs: list[dict], nq: int) -> str:
    by: dict[int, dict[int, dict]] = {}
    for r in rs:
        by.setdefault(r["year"], {})[r["q"]] = r
    head = "".join(f"<th>第{q}問</th>" for q in range(1, nq + 1))
    rows = []
    for y in sorted(by, reverse=True):
        cells = []
        for q in range(1, nq + 1):
            r = by[y][q]
            sub = "／".join(r["domains"][1:])
            sub_html = f"<small>／{H(sub)}</small>" if sub else ""
            mark = (' <abbr title="出典間で分野の分類が分かれた問題'
                    '（主分野は電数図書館の分類のまま掲載）">※</abbr>') if r["conflict"] else ""
            cells.append(f"<td>{H(r['primary'])}{sub_html}{mark}</td>")
        rows.append(f'<tr id="y{y}"><th scope="row">{y}</th>' + "".join(cells) + "</tr>")
    return (f'<div class="table-scroll"><table class="guide-table db-years"><thead>'
            f"<tr><th>年度</th>{head}</tr></thead><tbody>{''.join(rows)}</tbody></table></div>")


def by_number_table(pairs: list[tuple[int, str, str]]) -> str:
    body = "".join(
        f"<tr><td>第{q}問</td><td>{H(a)}</td><td>{H(b)}</td></tr>" for q, a, b in pairs)
    return ('<div class="table-scroll"><table class="guide-table"><thead><tr><th>大問</th>'
            f"<th>最も多い主分野</th><th>次に多い主分野</th></tr></thead><tbody>{body}</tbody></table></div>")


def period_table(rows_: list[tuple[str, int, str]]) -> str:
    body = "".join(
        f"<tr><td>{H(a)}</td><td>{n}</td><td>{H(c)}</td></tr>" for a, n, c in rows_)
    return ('<div class="table-scroll"><table class="guide-table"><thead><tr><th>期間</th>'
            f"<th>問題数</th><th>上位の主分野</th></tr></thead><tbody>{body}</tbody></table></div>")


def full_rank_table(rows_: list[tuple[str, int, str]]) -> str:
    body = "".join(
        f"<tr><td>{H(a)}</td><td>{n}</td><td>{p}</td></tr>" for a, n, p in rows_)
    return ('<div class="table-scroll"><table class="guide-table"><thead><tr><th>主分野</th>'
            f"<th>問題数</th><th>割合</th></tr></thead><tbody>{body}</tbody></table></div>")


def scope_table(rows_: list[tuple[str, str]]) -> str:
    body = "".join(f"<tr><td>{H(a)}</td><td>{H(b)}</td></tr>" for a, b in rows_)
    return ('<div class="table-scroll"><table class="guide-table"><thead><tr><th>項目</th>'
            f"<th>内容</th></tr></thead><tbody>{body}</tbody></table></div>")


def cro_mid(slug: str) -> str:
    d = (PUB / "data" / "index.html").read_text(encoding="utf-8")
    a, b = "<!-- r27:cro-mid:start -->", "<!-- r27:cro-mid:end -->"
    blk = d[d.index(a):d.index(b) + len(b)]
    return blk.replace("mid-https:--kurodaschool.jp-data", f"mid-data-{slug}").replace(
        "topic=https:--kurodaschool.jp-data", f"topic=data-{slug}")


def payload(spec: dict, rs: list[dict]) -> dict:
    domains = [d for d in DOMAIN_ORDER if any(d in r["domains"] for r in rs)]
    return {
        "name": spec["name"], "url": spec["url"], "updated": TODAY,
        "license": "引用・再利用可（出典としてデータ名とURLを明記）",
        "coverage": spec["coverage"], "domains": domains,
        "sources": [{"id": i, "label": l, "url": u} for i, l, u in spec["sources"]],
        "notes": spec["notes"],
        "records": rs,
    }


def csv_text(rs: list[dict]) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["year", "question", "primary", "domains", "source_label", "sources", "conflict"])
    for r in rs:
        w.writerow([r["year"], r["q"], r["primary"], "|".join(r["domains"]),
                    r["source_label"], "|".join(r["sources"]), "1" if r["conflict"] else "0"])
    return buf.getvalue()


# --------------------------------------------------------------------------- #
# 出典（id, ラベル, URL）
# --------------------------------------------------------------------------- #
DENSU_KYOTO = ("densu", "電数図書館「京大理系数学 出題分野」", "https://www.densu.jp/table/ifrkyoto2.htm")
DENSU_OSAKA = ("densu", "電数図書館「阪大理系数学 出題分野」", "https://www.densu.jp/table/ifrosaka2.htm")
DENSU_TOHOKU = ("densu", "電数図書館「東北大理系数学 出題分野」", "https://densu.jp/table/ifrtohoku2.htm")
DENSU_HITO = ("densu", "電数図書館「一橋大文系数学 出題分野」", "https://www.densu.jp/table/ifrhitotsubashi1.htm")
KURALAB = ("kuralab", "KuraLab「東大・京大 数学の出題分野 年表」", "https://kuralab.fun")
GOKAKU = ("5ka9", "大学受験合格大作戦「京都大学 理系数学の傾向と対策」", "https://www.5ka9.com/2008/06/post-11.html")
DAIGAKU_KYOTO = ("daigakubetsu", "大学別数学研究室「京大理系数学の解答・解説」", "https://yuta-eng.com/kaisetsu/kyodai-rikei")
DAIGAKU_OSAKA = ("daigakubetsu", "大学別数学研究室「阪大理系数学の解答・解説」", "https://yuta-eng.com/kaisetsu/handai-rikei")
DAIGAKU_TOHOKU = ("daigakubetsu", "大学別数学研究室「東北大理系数学の解答・解説」", "https://yuta-eng.com/kaisetsu/tohoku-rikei")
DAIGAKU_HITO = ("daigakubetsu", "大学別数学研究室「一橋大数学 過去問解説」", "https://yuta-eng.com/kaisetsu/hitotsubashi")
KYOTO_INTENT = ("kyoto-intent", "京都大学 出題意図等（数学・理系）", "https://www.kyoto-u.ac.jp/sites/default/files/inline-files/admissionsundergradpast_eqR08_eqdocumentsR08_3_M04-c07252a84dded205bf1b783c16958a54.pdf")
KAWAI_KYOTO = ("kawaijuku", "河合塾 入試問題分析（京都大学・理系数学）", "https://kaisoku.kawai-juku.ac.jp/nyushi/honshi/26/k01-21c.pdf")
KAWAI_OSAKA = ("kawaijuku", "河合塾 入試問題分析（大阪大学・理系数学）", "https://kaisoku.kawai-juku.ac.jp/nyushi/honshi/26/ha1-21c.pdf")
KAWAI_TOHOKU = ("kawaijuku", "河合塾 入試問題分析（東北大学・理系数学）", "https://kaisoku.kawai-juku.ac.jp/nyushi/honshi/26/th1-21c.pdf")
KAWAI_HITO = ("kawaijuku", "河合塾 入試問題分析（一橋大学・数学）", "https://kaisoku.kawai-juku.ac.jp/nyushi/honshi/26/ht1-21c.pdf")
YOZEMI = ("yozemi", "代々木ゼミナール 解答速報 概評", "https://sokuho.yozemi.ac.jp")
CHANYARU_OSAKA = ("chanyaru", "株式会社ちゃんとやる「大阪大学 理系数学 対策資料」", "https://chanyaru.com/wp-content/uploads/2026/07/大阪大学-理系.pdf")
CHANYARU_TOHOKU = ("chanyaru", "株式会社ちゃんとやる「東北大学 理系数学 対策資料」", "https://chanyaru.com/wp-content/uploads/2026/07/東北大学-理系.pdf")
CHANYARU_HITO = ("chanyaru", "株式会社ちゃんとやる「一橋大学 対策資料」", "https://chanyaru.com/wp-content/uploads/2026/07/一橋大-対策.pdf")


def src_link(s: tuple[str, str, str]) -> str:
    return f'<a href="{s[2]}" rel="noopener" target="_blank">{H(s[1])}</a>'


# --------------------------------------------------------------------------- #
# 京大理系
# --------------------------------------------------------------------------- #
def kyoto_spec(rs: list[dict]) -> dict:
    slug = "kyoto-rikei-math"
    url = f"{SITE}/data/{slug}/"
    faq = [
        ("京都大学の理系数学で最も出題が多い分野は何ですか？",
         "微積分です。1998〜2026年の全174問のうち、主分野が微積分の問題は31問（17.8%）で、関係分野として微積分を含む問題まで広げると48問になります。次いで確率・場合の数23問、ベクトル19問です。"),
        ("第6問にはどんな問題が出ますか？",
         "確率・場合の数が29年中11年で主分野になっています。確率漸化式のように、数列と組み合わさる形も多く見られます。"),
        ("行列は対策が必要ですか？",
         "主分野が行列の問題は2003〜2011年の5問のみで、学習指導要領の変更後は出題されていません。現在の課程では優先度は低い分野です。"),
        ("このデータはどうやって作られていますか？",
         "問題文は使わず、大問ごとの出題分野だけを記録しています。基礎データは電数図書館の分野別出題表で、全問をKuraLabのデータと照合し、1999〜2018年は大学受験合格大作戦（5ka9.com）の出題表、2019年以降は大学別数学研究室や大学の出題意図、予備校の分析とも照合しました。出典間で分類が分かれた問題は書き換えず、※を付けて分かるようにしています。"),
        ("出典で分類が分かれるのはなぜですか？",
         "1つの問題に複数の分野が関わるためです。たとえば「軌跡を求めて面積を計算する」問題は、図形と方程式と見るか微積分と見るかで分類が分かれます。このページでは主分野を1つに決めて数え、関係する分野はタグとして別に記録しています。"),
    ]
    main = f'''<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li><a href="/data/">公開データ</a></li><li aria-current="page">京大理系数学の出題データ</li></ol></nav><h1>京大理系数学の出題データ。<br/>1998〜2026年・174問を分野別に並べる。</h1><p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="{TODAY}">{TODAY_JA}</time> ｜ 更新日：<time datetime="{TODAY}">{TODAY_JA}</time></p><p class="intro">1998〜2026年の京大理系数学174問（各年6問）を、年度・大問番号・出題分野で整理しました。主分野として数えると、多い順に微積分の31問（17.8%）、確率・場合の数の23問（13.2%）、ベクトルの19問（10.9%）です。第6問は確率・場合の数が29年中11年で主分野になっており、大問番号による偏りがはっきり出ています。全問について、複数の出典で大問ごとの分野分類を照合できました。</p><div class="summary-box"><strong>このページの要点</strong><ul><li>対象は1998年から2026年までの29年分、全174問です。全問について、複数の出典で大問ごとの分野分類を照合できました</li><li>主分野が最も多いのは微積分で31問（全体の17.8%）です。次いで確率・場合の数23問、ベクトル19問、図形と計量18問、整数16問と続きます</li><li>第6問は確率・場合の数が29年中11年で主分野になっており、大問番号による偏りがはっきり出ています</li><li>出典間で分野の分類が分かれた問題は174問中71問ありました。その問題には年度別一覧で※を付け、主分野は出典（電数図書館）の分類のまま掲載しています</li></ul></div><nav aria-label="目次" class="r7-toc"><strong>京大理系数学データの目次</strong><ul><li><a href="#scope">データの範囲と確かめ方</a></li><li><a href="#ranking">分野別の出題数</a></li><li><a href="#by-number">大問番号ごとの傾向</a></li><li><a href="#eras">年代別の上位分野</a></li><li><a href="#periods">期間別ランキング</a></li><li><a href="#years">年度別の一覧</a></li><li><a href="#download">データのダウンロードと引用</a></li><li><a href="#faq">よくある質問</a></li></ul></nav>
<section id="scope"><h2>データの範囲と確かめ方</h2><p>このページの数値は、問題文ではなく「どの大問が、どの分野から出題されたか」という記録だけを集計したものです。問題文そのものは掲載していません。</p>{scope_table([("対象", "京都大学 理系数学 1998〜2026年"), ("問題数", "174問（各年6問×29年）"), ("分類", "主分野1つと、関係する分野（タグ）を各問に記録"), ("照合", "全問を2つ以上の出典で照合（下記）"), ("集計の範囲", "照合できた全範囲（1998〜2026年）")])}<p>分野分類の照合には、次の出典を使いました。</p><ul><li>{src_link(DENSU_KYOTO)}の「大学入試数学データベース（分野別出題表）」を基礎データとしました</li><li>{src_link(KURALAB)}の分野別データと全年度で照合しました</li><li>1999〜2018年は、{src_link(GOKAKU)}の分野別出題表とも照合しました。同サイトの分類は河合塾・駿台・代ゼミ・Z会の入試分析と教学社の出題リストをもとに作られています。分類の体系が本データベースと異なるため、対応表を作って比較しています</li><li>2019〜2025年は{src_link(DAIGAKU_KYOTO)}の分類、2025〜2026年は{src_link(KYOTO_INTENT)}、2026年は{src_link(KAWAI_KYOTO)}と代々木ゼミナールの分析とも照合しました</li></ul><p>出典の間で分類が分かれた場合は、どちらかに寄せて書き換えることはせず、食い違いがあること自体を記録しています。年度別一覧の※がその印です。なお、2007〜2010年は基礎データ（電数図書館）に甲問題の収録がなく、乙問題のみの集計です。</p></section>
<section id="ranking"><h2>分野別の出題数（29年・174問）</h2><p>「主分野」はその分野を主分野として1問ずつ数えた数、「タグ込み」は副タグも含む数です（合計は174を超えます）。「直近10年」は2017〜2026年の60問です。</p>{rank_table(rs, recent=True)}<p>微積分は主分野の数でも、関係分野として含まれる数（タグ込み48問）でも最多です。図形と計量は主分野では18問ですが、タグ込みでは33問まで増え、ベクトルや三角関数と組み合わさって出ることが多い分野です。</p></section>
<section id="by-number"><h2>大問番号ごとの傾向</h2>{by_number_table([(1, "微積分（8年）", "ベクトル（5年）"), (2, "整数（6年）", "ベクトル・図形と計量（各4年）"), (3, "微積分（6年）", "ベクトル・関数・方程式（各5年）"), (4, "図形と計量（4年）", "論証・整数（各3年）"), (5, "微積分（8年）", "図形と計量（4年）"), (6, "確率・場合の数（11年）", "微積分・整数（各3年）")])}<p>第6問は確率・場合の数が29年中11年を占め、最終問題の定番になっています。第1問と第5問は微積分が最多です。</p></section>
{cro_mid(slug)}<section id="eras"><h2>年代別の上位分野</h2>{period_table([("1998〜2007年", 60, "微積分10、関数・方程式8、ベクトル7、複素数6"), ("2008〜2017年", 60, "微積分11、確率・場合の数10、論証7、図形と計量7"), ("2018〜2026年", 54, "微積分10、図形と計量8、確率・場合の数8、整数7")])}<p>どの年代でも微積分が最多です。行列は2003〜2011年に5問出題されましたが、課程の変更後は出題がありません。</p></section>
<section id="periods"><h2>期間別ランキング（標準区切り・全174問）</h2><p>他大学の集計と区切りをそろえた期間別ランキングです。京都大学は全174問が複数の出典で照合済みのため、この表も全問が照合済みの数値です（主分野は電数図書館の分類のまま集計し、出典間で分類が分かれた問題も書き換えていません）。</p>{period_table([("1998〜2007年", 60, "微積分10、関数・方程式8、ベクトル7、複素数6"), ("2008〜2016年", 54, "微積分10、確率・場合の数9、論証7、図形と計量6"), ("2017〜2026年", 60, "微積分11、図形と計量9、確率・場合の数9、整数7")])}<p>どの期間でも微積分が最多です。直近10年（2017〜2026年）だけを抜き出しても微積分11問（18.3%）が最多で、図形と計量と確率・場合の数が各9問で続きます。</p></section>
<section id="years"><h2>年度別の一覧（2026〜1998年）</h2><p>各行が1年分、6つのセルが第1問〜第6問です。小さい文字が関係する分野（副タグ）、※は出典間で分類が分かれた問題で、主分野は電数図書館の分類のまま載せています。</p>{years_table(rs, 6)}</section>
{download_section(slug, "黒田塾『京都大学 理系数学 出題データ（1998〜2026年）』", "")}
{faq_section(faq)}
{author_section()}
{bottom_nav(slug, [("/study-guides/kyodai-math/", "京大数学の対策")])}
</main>'''
    spec = spec_base(slug, url)
    spec.update({
        "title": "京大理系数学データ｜1998〜2026年174問の分野別一覧｜黒田塾",
        "desc": "1998〜2026年の京都大学・理系数学174問を、年度・大問番号・出題分野で整理したデータです。主分野は微積分31問（17.8%）、確率・場合の数23問、ベクトル19問の順で、全問を複数の出典で照合しています。",
        "name": "黒田塾『京都大学 理系数学 出題データ（1998〜2026年）』",
        "dataset_name": "京都大学 理系数学 出題データ（1998〜2026年）",
        "dataset_desc": "京都大学前期日程・理系数学の出題を、年度、大問番号、出題分野で整理したデータ。29年分・174問。全問を複数の出典で照合した。問題文は含まない。",
        "coverage": "京都大学 前期日程 理系数学 1998〜2026年 各年6問（2007〜2010年は乙問題のみ）",
        "temporal": "1998/2026",
        "keywords": ["京大理系数学", "京都大学", "過去問", "出題分野", "大学受験", "数学"],
        "sources": [DENSU_KYOTO, KURALAB, GOKAKU, DAIGAKU_KYOTO, KYOTO_INTENT, KAWAI_KYOTO, YOZEMI],
        "notes": ["問題文は含まない", "主分野・副タグは黒田塾の整理",
                  "conflict=true は出典間で分野が食い違った問題（電数図書館の分類のまま掲載）",
                  "2007〜2010年は乙問題のみ（甲問題は基礎資料に収録なし）"],
        "faq": faq, "main": main, "records": rs,
    })
    return spec


# --------------------------------------------------------------------------- #
# 共通セクション
# --------------------------------------------------------------------------- #
def spec_base(slug: str, url: str) -> dict:
    return {"slug": slug, "url": url}


def download_section(slug: str, name: str, note: str) -> str:
    snip = f'&lt;a href=&quot;{SITE}/data/{slug}/&quot;&gt;{H(name)}&lt;/a&gt;'
    return (f'<section id="download"><h2>データのダウンロードと引用</h2>'
            f'<p>同じデータを<a href="/data/{slug}/data.json">JSON</a>と'
            f'<a href="/data/{slug}/data.csv">CSV</a>で公開しています。各行に、資料の分野表記・主分野・副タグ・確認した資料・食い違いの有無が入っています。{note}</p>'
            f'<p>引用するときは「{H(name)}」とURLを添えてください。数値は更新されることがあります。リンクは連絡なしで自由に張れます。ウェブページで紹介する場合は、次のHTMLをコピーして使えます。</p>'
            f'<pre class="d123-snippet"><code>{snip}</code></pre>'
            f'<p>取材・寄稿のご依頼や、掲載用のプロフィールは<a href="/press/">取材・寄稿・引用のご案内</a>にまとめています。</p></section>')


def faq_section(faq: list[tuple[str, str]]) -> str:
    items = "".join(
        f'<details class="answer-box"><summary>{H(q)}</summary><p>{H(a)}</p></details>'
        for q, a in faq)
    return f'<section id="faq"><h2>よくある質問</h2>{items}</section>'


def author_section() -> str:
    return ('<section id="author-profile"><h2>このページの作成者</h2>'
            '<p>黒田清友（東京大学教育学部卒・黒田塾代表）。東京大学文科二類に現役合格し、教育学部を卒業。'
            '授業・学習計画・答案添削を一人で担当しています。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>')


def bottom_nav(slug: str, extra: list[tuple[str, str]]) -> str:
    links = [("/data/", "公開データの一覧"),
             ("/data/todai-rikei-math/", "東大理系数学の出題データ"),
             ("/study-guides/nijishiken-math-data-kyuteidai/", "旧帝大・一橋の理系数学データ（記事）")]
    links += extra
    links += [("/press/", "取材・寄稿・引用のご案内"), ("/contact/", "お問い合わせ")]
    nav = "".join(f'<a href="{u}">{H(t)}</a>' for u, t in links)
    return (f'<nav aria-label="関連ページ" class="jump-links">{nav}</nav>'
            '<p class="editor-note"><a href="/about/#editorial-policy">教材の編集方針・誤りの連絡窓口</a></p>'
            '<style>.d123-snippet{background:#f4f7fb;border:1px solid #d9e0ea;border-radius:8px;'
            'padding:12px 14px;overflow-x:auto;font-size:13px;line-height:1.7;white-space:pre-wrap;'
            'word-break:break-all;}</style>')


# --------------------------------------------------------------------------- #
# 阪大理系（主集計は照合済みの2019〜2026年・40問）
# --------------------------------------------------------------------------- #
def osaka_spec(all_rows: list[dict]) -> dict:
    slug = "osaka-rikei-math"
    url = f"{SITE}/data/{slug}/"
    name = "黒田塾『大阪大学 理系数学 出題データ（2019〜2026年）』"
    rs = [r for r in all_rows if r["year"] >= 2019]
    faq = [
        ("大阪大学の理系数学で最も出題が多い分野は何ですか？",
         "微積分です。照合できた2019〜2026年の40問のうち、主分野が微積分は12問（30.0%）で、関係分野として含む問題は18問あります。次いでベクトル7問、確率・場合の数5問です。"),
        ("なぜ2019年以降のデータしかないのですか？",
         "1998〜2018年は、分野分類を照合できる2つ目の公開出典が見つかっていないためです。確かめられていない分類を数値として出すことはしない方針で、確認できた範囲のみを集計しています。"),
        ("第5問にはどんな問題が出ますか？",
         "確率・場合の数が8年中4年で主分野になっています。確率漸化式の形で数列と組み合わさる年もあります。"),
        ("このデータはどうやって作られていますか？",
         "問題文は使わず、大問ごとの出題分野だけを記録しています。基礎データは電数図書館の分野別出題表で、大学別数学研究室、株式会社ちゃんとやるの対策資料、河合塾・代々木ゼミナールの分析と照合しました。出典間で分類が分かれた問題は書き換えず、※を付けて分かるようにしています。"),
    ]
    full = f'''<section id="full-period"><h2>全期間（1998〜2026年）の集計【単一出典に基づく集計・照合中】</h2><p>ここからは、1998〜2026年の全145問についての集計です。<strong>この節の数値は、上の節（2019〜2026年・40問の照合済み集計）とは確かさが違います。</strong>2019〜2026年の40問は複数の出典で照合できていますが、1998〜2018年の105問は電数図書館の単一出典に基づく集計で、現在も照合中です。主分野は電数図書館の分類のまま集計し、出典間で分類が分かれた問題（conflict）も、どちらかに寄せて書き換えてはいません。</p><h3>全期間の主分野ランキング（全145問）</h3>{full_rank_table([("微積分", 28, "19.3%"), ("図形と方程式", 17, "11.7%"), ("確率・場合の数", 16, "11.0%"), ("ベクトル", 15, "10.3%"), ("立体の体積", 13, "9.0%"), ("整数", 9, "6.2%"), ("複素数", 9, "6.2%"), ("関数・方程式", 9, "6.2%"), ("図形と計量", 8, "5.5%"), ("論証", 7, "4.8%"), ("数列", 5, "3.4%"), ("行列", 4, "2.8%"), ("極限", 3, "2.1%"), ("三角関数", 2, "1.4%")])}<p>全期間でも微積分が最多です。照合済みの2019〜2026年（微積分30.0%）ほどではありませんが、全期間でも約2割を占めます。立体の体積が13問（9.0%）と上位にあるのは大阪大学の特徴で、多くは2018年以前に出題されています。</p><h3>全期間の大問番号ごとの傾向（全145問）</h3>{by_number_table([(1, "微積分（11年）", "複素数（4年）"), (2, "微積分（6年）", "ベクトル（4年）"), (3, "ベクトル（5年）", "図形と方程式（4年）"), (4, "立体の体積（7年）", "微積分（5年）"), (5, "確率・場合の数（13年）", "図形と方程式（4年）")])}<p>第5問は29年中13年が確率・場合の数で、全期間で見ると第5問＝確率という傾向は直近8年（8年中4年）よりはっきりしています。</p><h3>期間別の上位分野（全行集計）</h3>{period_table([("1998〜2007年", 50, "微積分9、図形と方程式7、図形と計量5、立体の体積5"), ("2008〜2016年", 45, "確率・場合の数7、微積分6、立体の体積6、ベクトル5、関数・方程式5"), ("2017〜2026年", 50, "微積分13、ベクトル7、図形と方程式7、確率・場合の数6")])}<p>1998〜2007年と2008〜2016年の数値は単一出典（電数図書館）に基づく集計で照合中です。2017〜2026年は50問中40問が照合済みです。立体の体積は2008〜2016年までは各期間5〜6問ありましたが、2017〜2026年は2問まで減っています。</p></section>'''
    main = f'''<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li><a href="/data/">公開データ</a></li><li aria-current="page">阪大理系数学の出題データ</li></ol></nav><h1>阪大理系数学の出題データ。<br/>2019〜2026年・40問を分野別に並べる。</h1><p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="{TODAY}">{TODAY_JA}</time> ｜ 更新日：<time datetime="{TODAY}">{TODAY_JA}</time></p><p class="intro">2019〜2026年の大阪大学・理系数学40問（各年5問）を、年度・大問番号・出題分野で整理しました。集計は、複数の出典で分野分類を照合できた範囲に限っています。主分野として数えると、多い順に微積分の12問（30.0%）、ベクトルの7問（17.5%）、確率・場合の数の5問（12.5%）です。第5問は確率・場合の数が8年中4年で主分野になっています。</p><div class="summary-box"><strong>このページの要点</strong><ul><li>集計できたのは、複数の出典で分野分類を照合できた2019年から2026年までの8年分、全40問です。確認できた範囲のみを集計しています</li><li>主分野が最も多いのは微積分で12問（全体の30.0%）です。次いでベクトル7問、確率・場合の数5問、複素数と図形と方程式が各4問と続きます</li><li>第5問は確率・場合の数が8年中4年で主分野になっています</li><li>1998〜2018年については、照合できる公開出典が見つかっていないため、このページの数値には含めていません（全期間の集計は、単一出典に基づくものとして分けて末尾に載せています）</li></ul></div><nav aria-label="目次" class="r7-toc"><strong>阪大理系数学データの目次</strong><ul><li><a href="#scope">データの範囲と確かめ方</a></li><li><a href="#ranking">分野別の出題数</a></li><li><a href="#by-number">大問番号ごとの傾向</a></li><li><a href="#periods">期間別の上位分野</a></li><li><a href="#years">年度別の一覧</a></li><li><a href="#full-period">全期間の集計【単一出典・照合中】</a></li><li><a href="#download">データのダウンロードと引用</a></li><li><a href="#faq">よくある質問</a></li></ul></nav>
<section id="scope"><h2>データの範囲と確かめ方</h2><p>このページの数値は、問題文ではなく「どの大問が、どの分野から出題されたか」という記録だけを集計したものです。問題文そのものは掲載していません。</p>{scope_table([("対象", "大阪大学 理系数学 2019〜2026年"), ("問題数", "40問（各年5問×8年）"), ("分類", "主分野1つと、関係する分野（タグ）を各問に記録"), ("照合", "全問を2つ以上の出典で照合（下記）"), ("集計に含めない範囲", "1998〜2018年（単一出典のみで照合未了のため、数値は出しません）")])}<p>分野分類の照合には、次の出典を使いました。</p><ul><li>{src_link(DENSU_OSAKA)}の「大学入試数学データベース（分野別出題表）」を基礎データとしました</li><li>2019〜2025年は、{src_link(DAIGAKU_OSAKA)}の分類と照合しました</li><li>2019〜2026年は、{src_link(CHANYARU_OSAKA)}に載る大問ごとの分野表記とも照合しました</li><li>2026年は、{src_link(KAWAI_OSAKA)}と代々木ゼミナールの分析とも照合しました</li></ul><p>出典の間で分類が分かれた場合は、どちらかに寄せて書き換えることはせず、食い違いがあること自体を記録しています。年度別一覧の※がその印で、この範囲では40問中29問に何らかの食い違いがありました（多くは、関係分野として挙げるかどうかや、主分野の置き方の違いです）。</p><p>1998〜2018年については、電数図書館以外の公開された分野別データを探しましたが、年度別の分野表を持つ出典は見つかりませんでした。単一の出典だけでは分類の確かさを確認できないため、この範囲は集計から外しています。</p></section>
<section id="ranking"><h2>分野別の出題数（2019〜2026年・40問）</h2><p>「主分野」はその分野を主分野として1問ずつ数えた数、「タグ込み」は副タグも含む数です（合計は40を超えます）。</p>{rank_table(rs)}<p>微積分は主分野12問、タグ込みでは18問と、40問の半分近くに関わっています。極限は主分野では2問ですが、タグ込みでは7問あり、微積分と一体で出ることが多い分野です。</p></section>
<section id="by-number"><h2>大問番号ごとの傾向</h2>{by_number_table([(1, "微積分（5年）", "複素数・極限（各1年）"), (2, "ベクトル（3年）", "複素数（2年）"), (3, "図形と方程式・微積分・ベクトル（各2年）", "―"), (4, "微積分（3年）", "論証・整数・ベクトル・立体の体積（各1年）"), (5, "確率・場合の数（4年）", "図形と方程式（2年）")])}</section>
{cro_mid(slug)}<section id="periods"><h2>期間別の上位分野</h2>{period_table([("2019〜2022年", 20, "微積分6、図形と方程式4、複素数2、図形と計量2"), ("2023〜2026年", 20, "微積分6、ベクトル6、確率・場合の数4、複素数2")])}<p>後半の2023〜2026年はベクトルが増え、微積分と並んで最多になっています。</p></section>
<section id="years"><h2>年度別の一覧（2026〜2019年）</h2><p>各行が1年分、5つのセルが第1問〜第5問です。小さい文字が関係する分野（副タグ）、※は出典間で分類が分かれた問題で、主分野は電数図書館の分類のまま載せています。</p>{years_table(rs, 5)}<p>なお、2019年の第5問は、出典によって分類が大きく分かれた問題です。基礎データ（電数図書館）と大学別数学研究室は空間図形（図形と計量）としていますが、株式会社ちゃんとやるの資料は複素数平面としています。どちらかに決めず、両論がある問題として記録しています。</p></section>
{full}
{download_section(slug, name, "CSV・JSONに収録しているのは、複数出典で照合できた2019〜2026年の40問です。1998〜2018年分は単一出典のため収録していません。")}
{faq_section(faq)}
{author_section()}
{bottom_nav(slug, [("/specialty/osaka/", "大阪大学専門対策")])}
</main>'''
    spec = spec_base(slug, url)
    spec.update({
        "title": "阪大理系数学データ｜2019〜2026年40問の分野別一覧｜黒田塾",
        "desc": "2019〜2026年の大阪大学・理系数学40問を、年度・大問番号・出題分野で整理したデータです。複数出典で照合できた範囲のみを集計し、主分野は微積分12問（30.0%）、ベクトル7問、確率・場合の数5問の順です。",
        "name": name,
        "dataset_name": "大阪大学 理系数学 出題データ（2019〜2026年）",
        "dataset_desc": "大阪大学前期日程・理系数学の出題を、年度、大問番号、出題分野で整理したデータ。複数の出典で照合できた2019〜2026年・40問。問題文は含まない。",
        "coverage": "大阪大学 前期日程 理系数学 2019〜2026年 各年5問（複数出典で照合できた範囲）",
        "temporal": "2019/2026",
        "keywords": ["阪大理系数学", "大阪大学", "過去問", "出題分野", "大学受験", "数学"],
        "sources": [DENSU_OSAKA, DAIGAKU_OSAKA, CHANYARU_OSAKA, KAWAI_OSAKA, YOZEMI],
        "notes": ["問題文は含まない", "主分野・副タグは黒田塾の整理",
                  "conflict=true は出典間で分野が食い違った問題（電数図書館の分類のまま掲載）",
                  "収録は複数出典で照合できた2019〜2026年のみ。1998〜2018年は単一出典のため収録していない"],
        "faq": faq, "main": main, "records": rs,
    })
    return spec


# --------------------------------------------------------------------------- #
# 東北大理系（主集計は照合済みの2019〜2026年・48問）
# --------------------------------------------------------------------------- #
def tohoku_spec(all_rows: list[dict]) -> dict:
    slug = "tohoku-rikei-math"
    url = f"{SITE}/data/{slug}/"
    name = "黒田塾『東北大学 理系数学 出題データ（2019〜2026年）』"
    rs = [r for r in all_rows if r["year"] >= 2019]
    faq = [
        ("東北大学の理系数学で最も出題が多い分野は何ですか？",
         "微積分です。照合できた2019〜2026年の48問のうち、主分野が微積分は11問（22.9%）です。次いで確率・場合の数8問、図形と方程式7問で、1つの分野に大きく偏らない構成です。"),
        ("整数問題はあまり出ませんか？",
         "主分野が整数の問題は1問だけです。ただし、関係分野として整数を含む問題は6問あり、対数や確率の問題の中で整数の処理が求められる形が中心です。整数を独立した単元として後回しにすると、他の分野の問題で詰まることがあります。"),
        ("なぜ2019年以降のデータしかないのですか？",
         "1998〜2018年は、分野分類を照合できる2つ目の公開出典が見つかっていないためです。確かめられていない分類を数値として出すことはしない方針で、確認できた範囲のみを集計しています。"),
        ("このデータはどうやって作られていますか？",
         "問題文は使わず、大問ごとの出題分野だけを記録しています。基礎データは電数図書館の分野別出題表で、大学別数学研究室、株式会社ちゃんとやるの対策資料、河合塾の入試問題分析、代々木ゼミナールの概評と照合しました。出典間で分類が分かれた問題は書き換えず、※を付けて分かるようにしています。"),
    ]
    full = f'''<section id="full-period"><h2>全期間（1998〜2026年）の集計【単一出典に基づく集計・照合中】</h2><p>ここからは、1998〜2026年の全174問についての集計です。<strong>この節の数値は、上の節（2019〜2026年・48問の照合済み集計）とは確かさが違います。</strong>2019〜2026年の48問は複数の出典で照合できていますが、1998〜2018年の126問は電数図書館の単一出典に基づく集計で、現在も照合中です。主分野は電数図書館の分類のまま集計し、出典間で分類が分かれた問題（conflict）も、どちらかに寄せて書き換えてはいません。</p><h3>全期間の主分野ランキング（全174問）</h3>{full_rank_table([("微積分", 34, "19.5%"), ("確率・場合の数", 28, "16.1%"), ("図形と方程式", 19, "10.9%"), ("図形と計量", 14, "8.0%"), ("ベクトル", 13, "7.5%"), ("行列", 13, "7.5%"), ("複素数", 11, "6.3%"), ("関数・方程式", 10, "5.7%"), ("数列", 8, "4.6%"), ("極限", 7, "4.0%"), ("立体の体積", 6, "3.4%"), ("三角関数", 4, "2.3%"), ("整数", 3, "1.7%"), ("指数・対数", 2, "1.1%"), ("論証", 2, "1.1%")])}<p>全期間でも微積分が最多で、確率・場合の数が続きます。行列は13問（7.5%）ありますが、すべて学習指導要領の変更前にあたる時期の出題です。整数は照合済み範囲（2019〜2026年）と同じく、全期間でも主分野としては3問だけで、他の分野と組み合わさって出る形が中心という見立ては変わりません。</p><h3>全期間の大問番号ごとの傾向（全174問）</h3>{by_number_table([(1, "図形と方程式（8年）", "関数・方程式（6年）"), (2, "ベクトル・図形と方程式（各4年）", "―"), (3, "確率・場合の数（16年）", "微積分（3年）"), (4, "微積分・確率・場合の数（各6年）", "―"), (5, "複素数（8年）", "行列（5年）"), (6, "微積分（13年）", "数列（3年）")])}<p>全期間で見ると大問番号の型がはっきりします。第3問は29年中16年が確率・場合の数、第6問は13年が微積分です。照合済みの2019〜2026年だけでは第3問の分野が分散して見えましたが、古い年度まで広げると第3問＝確率という傾向が強く出ます（ただし1998〜2018年分は単一出典に基づく集計で照合中です）。</p><h3>期間別の上位分野（全行集計）</h3>{period_table([("1998〜2007年", 60, "微積分12、確率・場合の数8、図形と方程式6、行列6"), ("2008〜2016年", 54, "微積分10、確率・場合の数9、行列7、ベクトル5、図形と計量5、関数・方程式5"), ("2017〜2026年", 60, "微積分12、確率・場合の数11、図形と方程式9、図形と計量6")])}<p>1998〜2007年と2008〜2016年の数値は単一出典（電数図書館）に基づく集計で照合中です。2017〜2026年は60問中48問が照合済みです。行列は2017〜2026年には1問もなく、課程の変更とともに出題が消えたことが期間別でも確認できます。</p></section>'''
    main = f'''<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li><a href="/data/">公開データ</a></li><li aria-current="page">東北大理系数学の出題データ</li></ol></nav><h1>東北大理系数学の出題データ。<br/>2019〜2026年・48問を分野別に並べる。</h1><p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="{TODAY}">{TODAY_JA}</time> ｜ 更新日：<time datetime="{TODAY}">{TODAY_JA}</time></p><p class="intro">2019〜2026年の東北大学・理系数学48問（各年6問）を、年度・大問番号・出題分野で整理しました。集計は、複数の出典で分野分類を照合できた範囲に限っています。主分野として数えると、多い順に微積分の11問（22.9%）、確率・場合の数の8問（16.7%）、図形と方程式の7問（14.6%）です。整数は主分野としては1問だけですが、関係分野として含まれる問題は6問あり、他の分野と組み合わさって出る形が中心です。</p><div class="summary-box"><strong>このページの要点</strong><ul><li>集計できたのは、複数の出典で分野分類を照合できた2019年から2026年までの8年分、全48問です。確認できた範囲のみを集計しています</li><li>主分野が最も多いのは微積分で11問（全体の22.9%）です。次いで確率・場合の数8問、図形と方程式7問、図形と計量5問と続きます</li><li>整数は主分野としては1問だけですが、関係分野として含まれる問題は6問あり、他の分野と組み合わさって出る形が中心です</li><li>1998〜2018年については、照合できる公開出典が見つかっていないため、このページの数値には含めていません（全期間の集計は、単一出典に基づくものとして分けて末尾に載せています）</li></ul></div><nav aria-label="目次" class="r7-toc"><strong>東北大理系数学データの目次</strong><ul><li><a href="#scope">データの範囲と確かめ方</a></li><li><a href="#ranking">分野別の出題数</a></li><li><a href="#by-number">大問番号ごとの傾向</a></li><li><a href="#periods">期間別の上位分野</a></li><li><a href="#years">年度別の一覧</a></li><li><a href="#full-period">全期間の集計【単一出典・照合中】</a></li><li><a href="#download">データのダウンロードと引用</a></li><li><a href="#faq">よくある質問</a></li></ul></nav>
<section id="scope"><h2>データの範囲と確かめ方</h2><p>このページの数値は、問題文ではなく「どの大問が、どの分野から出題されたか」という記録だけを集計したものです。問題文そのものは掲載していません。</p>{scope_table([("対象", "東北大学 理系数学 2019〜2026年"), ("問題数", "48問（各年6問×8年）"), ("分類", "主分野1つと、関係する分野（タグ）を各問に記録"), ("照合", "全問を2つ以上の出典で照合（下記）"), ("集計に含めない範囲", "1998〜2018年（単一出典のみで照合未了のため、数値は出しません）")])}<p>分野分類の照合には、次の出典を使いました。</p><ul><li>{src_link(DENSU_TOHOKU)}の「大学入試数学データベース（分野別出題表）」を基礎データとしました</li><li>2019〜2026年は、{src_link(DAIGAKU_TOHOKU)}の分類と照合しました</li><li>2019〜2026年は、{src_link(CHANYARU_TOHOKU)}に載る大問ごとの分野表記とも照合しました</li><li>2025〜2026年は{src_link(KAWAI_TOHOKU)}、2026年は代々木ゼミナールの概評とも照合しました</li></ul><p>出典の間で分類が分かれた場合は、どちらかに寄せて書き換えることはせず、食い違いがあること自体を記録しています。年度別一覧の※がその印で、この範囲では48問中33問に何らかの食い違いがありました（多くは、関係分野として挙げるかどうかや、主分野の置き方の違いです）。</p><p>1998〜2018年については、電数図書館以外の公開された分野別データを探しましたが、年度別の分野表を持つ出典は見つかりませんでした。単一の出典だけでは分類の確かさを確認できないため、この範囲は集計から外しています。</p></section>
<section id="ranking"><h2>分野別の出題数（2019〜2026年・48問）</h2><p>「主分野」はその分野を主分野として1問ずつ数えた数、「タグ込み」は副タグも含む数です（合計は48を超えます）。</p>{rank_table(rs)}<p>特定の分野への偏りは比較的小さく、微積分・確率・図形の3系統が中心です。数列と整数は、主分野になることは少ないものの、確率漸化式や対数の問題の中で使われることが多い分野です。</p></section>
<section id="by-number"><h2>大問番号ごとの傾向</h2>{by_number_table([(1, "確率・場合の数（3年）", "微積分・図形と方程式（各2年）"), (2, "指数・対数（2年）", "図形と方程式・図形と計量・極限・数列・微積分・論証（各1年）"), (3, "極限・確率・場合の数・微積分（各2年）", "―"), (4, "確率・場合の数・図形と方程式（各2年）", "論証・複素数・図形と計量・微積分（各1年）"), (5, "微積分・複素数（各2年）", "極限・図形と計量・図形と方程式（各1年）"), (6, "微積分（3年）", "確率・場合の数・立体の体積・図形と計量・ベクトル（各1年）")])}<p>大問番号による固定の型は弱く、第2問・第3問は年によって分野が大きく入れ替わります。</p></section>
{cro_mid(slug)}<section id="periods"><h2>期間別の上位分野</h2>{period_table([("2019〜2022年", 24, "微積分5、確率・場合の数4、図形と方程式4、極限3"), ("2023〜2026年", 24, "微積分6、確率・場合の数4、図形と方程式3、図形と計量3")])}</section>
<section id="years"><h2>年度別の一覧（2026〜2019年）</h2><p>各行が1年分、6つのセルが第1問〜第6問です。小さい文字が関係する分野（副タグ）、※は出典間で分類が分かれた問題で、主分野は電数図書館の分類のまま載せています。</p>{years_table(rs, 6)}</section>
{full}
{download_section(slug, name, "CSV・JSONに収録しているのは、複数出典で照合できた2019〜2026年の48問です。1998〜2018年分は単一出典のため収録していません。")}
{faq_section(faq)}
{author_section()}
{bottom_nav(slug, [("/specialty/tohoku-dai/", "東北大学専門対策")])}
</main>'''
    spec = spec_base(slug, url)
    spec.update({
        "title": "東北大理系数学データ｜2019〜2026年48問の分野別一覧｜黒田塾",
        "desc": "2019〜2026年の東北大学・理系数学48問を、年度・大問番号・出題分野で整理したデータです。複数出典で照合できた範囲のみを集計し、主分野は微積分11問（22.9%）、確率・場合の数8問、図形と方程式7問の順です。",
        "name": name,
        "dataset_name": "東北大学 理系数学 出題データ（2019〜2026年）",
        "dataset_desc": "東北大学前期日程・理系数学の出題を、年度、大問番号、出題分野で整理したデータ。複数の出典で照合できた2019〜2026年・48問。問題文は含まない。",
        "coverage": "東北大学 前期日程 理系数学 2019〜2026年 各年6問（複数出典で照合できた範囲）",
        "temporal": "2019/2026",
        "keywords": ["東北大理系数学", "東北大学", "過去問", "出題分野", "大学受験", "数学"],
        "sources": [DENSU_TOHOKU, DAIGAKU_TOHOKU, CHANYARU_TOHOKU, KAWAI_TOHOKU, YOZEMI],
        "notes": ["問題文は含まない", "主分野・副タグは黒田塾の整理",
                  "conflict=true は出典間で分野が食い違った問題（電数図書館の分類のまま掲載）",
                  "収録は複数出典で照合できた2019〜2026年のみ。1998〜2018年は単一出典のため収録していない"],
        "faq": faq, "main": main, "records": rs,
    })
    return spec


# --------------------------------------------------------------------------- #
# 一橋（主集計は照合済みの2019〜2026年・40問）
# --------------------------------------------------------------------------- #
def hitotsubashi_spec(all_rows: list[dict]) -> dict:
    slug = "hitotsubashi-math"
    url = f"{SITE}/data/{slug}/"
    name = "黒田塾『一橋大学 数学 出題データ（2019〜2026年）』"
    rs = [r for r in all_rows if r["year"] >= 2019]
    faq = [
        ("一橋大学の数学で最も出題が多い分野は何ですか？",
         "微積分と確率・場合の数で、各8問（20.0%）です。次いで整数7問で、この3分野で40問中23問を占めます。"),
        ("第1問と第5問の分野は決まっているのですか？",
         "2019〜2026年の8年間では、第1問は7年が整数（残り1年は数列）、第5問は8年すべてが確率・場合の数でした。過去の傾向であり、今後も同じとは限りませんが、対策の優先順位を付ける材料にはなります。"),
        ("なぜ2019年以降のデータしかないのですか？",
         "1998〜2018年は、分野分類を大問ごとに照合できる2つ目の公開出典が見つかっていないためです。確かめられていない分類を数値として出すことはしない方針で、確認できた範囲のみを集計しています。"),
        ("このデータはどうやって作られていますか？",
         "問題文は使わず、大問ごとの出題分野だけを記録しています。基礎データは電数図書館の分野別出題表で、株式会社ちゃんとやるの対策資料、大学別数学研究室、河合塾の入試問題分析と照合しました。出典間で分類が分かれた問題は書き換えず、※を付けて分かるようにしています。"),
    ]
    full = f'''<section id="full-period"><h2>全期間（1998〜2026年）の集計【単一出典に基づく集計・照合中】</h2><p>ここからは、1998〜2026年の全147問についての集計です（2015・2016年は選択問題の関係で各6問のため、合計は147問です）。<strong>この節の数値は、上の節（2019〜2026年・40問の照合済み集計）とは確かさが違います。</strong>2019〜2026年の40問は複数の出典で照合できていますが、1998〜2018年の107問は電数図書館の単一出典に基づく集計で、現在も照合中です。主分野は電数図書館の分類のまま集計し、出典間で分類が分かれた問題（conflict）も、どちらかに寄せて書き換えてはいません。</p><h3>全期間の主分野ランキング（全147問）</h3>{full_rank_table([("確率・場合の数", 28, "19.0%"), ("微積分", 22, "15.0%"), ("整数", 20, "13.6%"), ("ベクトル", 16, "10.9%"), ("図形と方程式", 16, "10.9%"), ("図形と計量", 12, "8.2%"), ("関数・方程式", 10, "6.8%"), ("数列", 9, "6.1%"), ("複素数", 6, "4.1%"), ("三角関数", 4, "2.7%"), ("データの分析", 2, "1.4%"), ("指数・対数", 1, "0.7%"), ("論証", 1, "0.7%")])}<p>全期間では確率・場合の数が最多で、微積分、整数と続きます。照合済みの2019〜2026年（微積分・確率が各8問、整数7問）と順位は少し入れ替わりますが、確率・微積分・整数の3分野が中心という構図は全期間でも同じです。複素数は6問ありますが、すべて1999〜2004年の出題で、それ以降は主分野としては現れていません。</p><h3>全期間の大問番号ごとの傾向（全147問）</h3>{by_number_table([(1, "整数（20年）", "関数・方程式（5年）"), (2, "微積分（7年）", "図形と方程式（5年）"), (3, "ベクトル（8年）", "図形と方程式（7年）"), (4, "微積分（9年）", "ベクトル（6年）"), (5, "確率・場合の数（25年）", "ベクトル（1年）")])}<p>第1問＝整数、第5問＝確率という型は、全期間で見るとさらに強くなります。第1問は29年中20年が整数、第5問は29年中25年が確率・場合の数でした（残りの年は数列・ベクトル・図形と計量・微積分が各1年）。ただし1998〜2018年分は単一出典に基づく集計で照合中です。</p><h3>期間別の上位分野（全行集計）</h3>{period_table([("1998〜2007年", 50, "確率・場合の数10、ベクトル6、図形と方程式6、微積分6、複素数6"), ("2008〜2016年", 47, "確率・場合の数9、整数7、微積分6、ベクトル5、図形と方程式5、図形と計量5"), ("2017〜2026年", 50, "微積分10、確率・場合の数9、整数8、ベクトル5、図形と方程式5")])}<p>1998〜2007年と2008〜2016年の数値は単一出典（電数図書館）に基づく集計で照合中です。2017〜2026年は50問中40問が照合済みです。「データの分析」は2008〜2016年の期間に2問（2015・2016年の選択問題）だけ現れます。</p></section>'''
    main = f'''<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li><a href="/data/">公開データ</a></li><li aria-current="page">一橋大学 数学の出題データ</li></ol></nav><h1>一橋大学の数学の出題データ。<br/>2019〜2026年・40問を分野別に並べる。</h1><p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="{TODAY}">{TODAY_JA}</time> ｜ 更新日：<time datetime="{TODAY}">{TODAY_JA}</time></p><p class="intro">2019〜2026年の一橋大学の数学40問（各年5問）を、年度・大問番号・出題分野で整理しました。集計は、複数の出典で分野分類を照合できた範囲に限っています。主分野として数えると、微積分と確率・場合の数が各8問（20.0%）、整数が7問（17.5%）です。大問番号による偏りがはっきりしており、第1問は8年中7年が整数、第5問は8年すべてが確率・場合の数でした。</p><div class="summary-box"><strong>このページの要点</strong><ul><li>集計できたのは、複数の出典で分野分類を照合できた2019年から2026年までの8年分、全40問です。確認できた範囲のみを集計しています</li><li>主分野が最も多いのは微積分と確率・場合の数で、各8問（全体の20.0%）です。次いで整数7問と続きます</li><li>大問番号による偏りがはっきりしています。第1問は8年中7年が整数、第5問は8年すべてが確率・場合の数でした</li><li>1998〜2018年については、照合できる公開出典が見つかっていないため、このページの数値には含めていません（全期間の集計は、単一出典に基づくものとして分けて末尾に載せています）</li></ul></div><nav aria-label="目次" class="r7-toc"><strong>一橋大学 数学データの目次</strong><ul><li><a href="#scope">データの範囲と確かめ方</a></li><li><a href="#ranking">分野別の出題数</a></li><li><a href="#by-number">大問番号ごとの傾向</a></li><li><a href="#periods">期間別の上位分野</a></li><li><a href="#years">年度別の一覧</a></li><li><a href="#full-period">全期間の集計【単一出典・照合中】</a></li><li><a href="#download">データのダウンロードと引用</a></li><li><a href="#faq">よくある質問</a></li></ul></nav>
<section id="scope"><h2>データの範囲と確かめ方</h2><p>このページの数値は、問題文ではなく「どの大問が、どの分野から出題されたか」という記録だけを集計したものです。問題文そのものは掲載していません。</p>{scope_table([("対象", "一橋大学 数学 2019〜2026年"), ("問題数", "40問（各年5問×8年）"), ("分類", "主分野1つと、関係する分野（タグ）を各問に記録"), ("照合", "全問を2つ以上の出典で照合（下記）"), ("集計に含めない範囲", "1998〜2018年（単一出典のみで照合未了のため、数値は出しません）")])}<p>分野分類の照合には、次の出典を使いました。</p><ul><li>{src_link(DENSU_HITO)}の「大学入試数学データベース（分野別出題表）」を基礎データとしました</li><li>2019〜2026年は、{src_link(CHANYARU_HITO)}に載る大問ごとの分野表記と照合しました。これにより、2019〜2024年の30問が新たに照合できました</li><li>2025〜2026年は、{src_link(DAIGAKU_HITO)}の分類と{src_link(KAWAI_HITO)}とも照合しています</li></ul><p>出典の間で分類が分かれた場合は、どちらかに寄せて書き換えることはせず、食い違いがあること自体を記録しています。年度別一覧の※がその印で、この範囲では40問中13問に何らかの食い違いがありました。</p><p>1998〜2018年については、電数図書館以外の公開された分野別データを探しましたが、大問ごとの分野表を持つ出典は見つかりませんでした（分野別の集計値だけを公開した個人の分析はありましたが、大問単位の照合には使えませんでした）。単一の出典だけでは分類の確かさを確認できないため、この範囲は集計から外しています。</p></section>
<section id="ranking"><h2>分野別の出題数（2019〜2026年・40問）</h2><p>「主分野」はその分野を主分野として1問ずつ数えた数、「タグ込み」は副タグも含む数です（合計は40を超えます）。</p>{rank_table(rs)}<p>微積分・確率・場合の数・整数の3分野で40問中23問（57.5%）を占めます。数列は主分野では4問ですが、タグ込みでは8問あり、確率漸化式など他の分野と組み合わさって出ることが多い分野です。</p></section>
<section id="by-number"><h2>大問番号ごとの傾向</h2>{by_number_table([(1, "整数（7年）", "数列（1年）"), (2, "微積分（3年）", "図形と方程式・数列（各2年）"), (3, "微積分（3年）", "ベクトル・関数・方程式（各2年）"), (4, "微積分・図形と計量・ベクトル（各2年）", "図形と方程式・数列（各1年）"), (5, "確率・場合の数（8年）", "―")])}<p>第1問と第5問は分野がほぼ固定されています。第1問で整数でなかったのは2024年（数列）だけです。</p></section>
{cro_mid(slug)}<section id="periods"><h2>期間別の上位分野</h2>{period_table([("2019〜2022年", 20, "整数4、微積分4、確率・場合の数4、図形と方程式3"), ("2023〜2026年", 20, "微積分4、確率・場合の数4、整数3、ベクトル3、数列3")])}</section>
<section id="years"><h2>年度別の一覧（2026〜2019年）</h2><p>各行が1年分、5つのセルが第1問〜第5問です。小さい文字が関係する分野（副タグ）、※は出典間で分類が分かれた問題で、主分野は電数図書館の分類のまま載せています。</p>{years_table(rs, 5)}</section>
{full}
{download_section(slug, name, "CSV・JSONに収録しているのは、複数出典で照合できた2019〜2026年の40問です。1998〜2018年分は単一出典のため収録していません。")}
{faq_section(faq)}
{author_section()}
{bottom_nav(slug, [("/specialty/hitotsubashi/", "一橋大学専門対策")])}
</main>'''
    spec = spec_base(slug, url)
    spec.update({
        "title": "一橋大学数学データ｜2019〜2026年40問の分野別一覧｜黒田塾",
        "desc": "2019〜2026年の一橋大学の数学40問を、年度・大問番号・出題分野で整理したデータです。複数出典で照合できた範囲のみを集計し、第1問は8年中7年が整数、第5問は8年連続で確率・場合の数でした。",
        "name": name,
        "dataset_name": "一橋大学 数学 出題データ（2019〜2026年）",
        "dataset_desc": "一橋大学前期日程・数学の出題を、年度、大問番号、出題分野で整理したデータ。複数の出典で照合できた2019〜2026年・40問。問題文は含まない。",
        "coverage": "一橋大学 前期日程 数学 2019〜2026年 各年5問（複数出典で照合できた範囲）",
        "temporal": "2019/2026",
        "keywords": ["一橋大学", "数学", "過去問", "出題分野", "大学受験"],
        "sources": [DENSU_HITO, CHANYARU_HITO, DAIGAKU_HITO, KAWAI_HITO],
        "notes": ["問題文は含まない", "主分野・副タグは黒田塾の整理",
                  "conflict=true は出典間で分野が食い違った問題（電数図書館の分類のまま掲載）",
                  "収録は複数出典で照合できた2019〜2026年のみ。1998〜2018年は単一出典のため収録していない"],
        "faq": faq, "main": main, "records": rs,
    })
    return spec


# --------------------------------------------------------------------------- #
# ページ構築（d124 と同じく東大文系ページの head / 枠を雛形にする）
# --------------------------------------------------------------------------- #
pending = 0


def build_page(spec: dict) -> None:
    global pending
    slug, url = spec["slug"], spec["url"]
    out = PUB / "data" / slug / "index.html"
    if out.exists():
        print(f"skip (exists): {slug}")
    else:
        pending += 1
        src = (PUB / "data" / "todai-bunkei-math-50years" / "index.html").read_text(encoding="utf-8")
        head, rest = src.split("</head>", 1)
        old_title = re.search(r"<title>([^<]*)</title>", head).group(1)
        old_desc = re.search(r'<meta content="([^"]*)" name="description"/>', head).group(1)
        head = head.replace(old_title, H(spec["title"])).replace(old_desc, H(spec["desc"]))
        head = re.sub(r'content="[0-9-]+" name="last-modified"',
                      f'content="{TODAY}" name="last-modified"', head)
        m = re.search(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)
        data = json.loads(m.group(1))
        keep = [n for n in data["@graph"] if n.get("@id", "").startswith(f"{SITE}/#")]
        nodes = [
            {"@type": "Article", "@id": url + "#article", "url": url, "headline": spec["title"],
             "description": spec["desc"], "inLanguage": "ja", "datePublished": TODAY,
             "dateModified": TODAY, "author": {"@id": f"{SITE}/#teacher"},
             "publisher": {"@id": f"{SITE}/#organization"},
             "mainEntityOfPage": {"@id": url + "#webpage"},
             "image": f"{SITE}/og/todai-juku.png", "about": {"@id": url + "#dataset"}},
            {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": spec["title"],
             "description": spec["desc"], "inLanguage": "ja",
             "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".summary-box"]},
             "isPartOf": {"@id": f"{SITE}/#website"}, "author": {"@id": f"{SITE}/#teacher"},
             "breadcrumb": {"@id": url + "#breadcrumb"}, "datePublished": TODAY,
             "dateModified": TODAY, "significantLink": url + "#faq",
             "publishingPrinciples": f"{SITE}/about/#editorial-policy",
             "reviewedBy": {"@id": f"{SITE}/#teacher"}},
            {"@type": "Dataset", "@id": url + "#dataset", "name": spec["dataset_name"],
             "description": spec["dataset_desc"], "url": url,
             "temporalCoverage": spec["temporal"], "spatialCoverage": "日本", "inLanguage": "ja",
             "creator": {"@type": "Organization", "@id": f"{SITE}/#organization",
                         "name": "黒田塾", "url": f"{SITE}/"},
             "publisher": {"@type": "Organization", "@id": f"{SITE}/#organization",
                           "name": "黒田塾", "url": f"{SITE}/"},
             "isAccessibleForFree": True, "dateModified": TODAY,
             "keywords": spec["keywords"],
             "variableMeasured": ["出題分野", "大問番号", "年度"],
             "distribution": [
                 {"@type": "DataDownload", "encodingFormat": "application/json",
                  "contentUrl": url + "data.json"},
                 {"@type": "DataDownload", "encodingFormat": "text/csv",
                  "contentUrl": url + "data.csv"}],
             "license": f"{SITE}/data/#citation", "version": TODAY,
             "isBasedOn": [{"@type": "CreativeWork", "name": l, "url": u}
                           for _i, l, u in spec["sources"]]},
            {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in spec["faq"]]},
            {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "黒田塾", "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": "公開データ", "item": f"{SITE}/data/"},
                {"@type": "ListItem", "position": 3, "name": spec["dataset_name"], "item": url}]},
        ]
        data["@graph"] = nodes + keep
        head = head[:m.start(1)] + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + head[m.end(1):]
        head = head.replace("/data/todai-bunkei-math-50years/", f"/data/{slug}/")
        rest = rest.replace("data-todai-bunkei-math-50years", f"data-{slug}").replace(
            "todai-bunkei-math-50years", slug).replace(
            "data-todai-math-line-1", f"data-{slug}-line-1")
        i, j = rest.index("<main"), rest.index("</main>") + len("</main>")
        rest = rest[:i] + spec["main"] + rest[j:]
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(head + "</head>" + rest, encoding="utf-8")
        print(f"wrote: data/{slug}/index.html")
    (out.parent / "data.json").write_text(
        json.dumps(payload(spec, spec["records"]), ensure_ascii=False, indent=1), encoding="utf-8")
    (out.parent / "data.csv").write_text(csv_text(spec["records"]), encoding="utf-8")
    print(f"wrote: data/{slug}/data.json / data.csv ({len(spec['records'])} records)")


def edit(path: str, marker: str, old: str, new: str) -> None:
    global pending
    p = PUB / path
    s = p.read_text(encoding="utf-8")
    if marker in s:
        return
    if old not in s:
        raise SystemExit(f"anchor not found: {path}: {old[:70]}")
    pending += 1
    p.write_text(s.replace(old, new, 1), encoding="utf-8")
    print(f"edited: {path} ({marker})")


def edit_all(path: str, marker: str, old: str, new: str) -> None:
    global pending
    p = PUB / path
    s = p.read_text(encoding="utf-8")
    if marker in s or old not in s:
        return
    pending += 1
    p.write_text(s.replace(old, new), encoding="utf-8")
    print(f"edited(all): {path} ({marker})")


CARDS = [
    ("kyoto-rikei-math", "京大理系数学の出題データ",
     "1998〜2026年の174問を、年度・大問番号・出題分野で整理。全問を複数の出典で照合しています。"),
    ("osaka-rikei-math", "阪大理系数学の出題データ",
     "複数出典で照合できた2019〜2026年の40問を、年度・大問番号・出題分野で整理しています。"),
    ("tohoku-rikei-math", "東北大理系数学の出題データ",
     "複数出典で照合できた2019〜2026年の48問を、年度・大問番号・出題分野で整理しています。"),
    ("hitotsubashi-math", "一橋大学 数学の出題データ",
     "複数出典で照合できた2019〜2026年の40問を、年度・大問番号・出題分野で整理しています。"),
]


def hub_edits() -> None:
    # タイトル・説明の更新（東大文系だけの一覧ではなくなったため。全出現箇所を置換）
    edit_all("data/index.html", "r264:hub-title",
             "公開データ｜東大文系数学50年の出題記録と機械可読ファイル｜黒田塾",
             "公開データ｜大学別の数学 出題データベースと機械可読ファイル｜黒田塾")
    edit_all("data/index.html", "r264:hub-desc",
             "黒田塾が公開しているデータの一覧です。東大文系数学1977〜2026年の200問を整理した出題データベースと、AI・検索エンジン向けのJSON・CSV・llms.txtの場所をまとめています。",
             "黒田塾が公開しているデータの一覧です。東大・京大・阪大・東北大・一橋の数学の出題記録データベース（年度・大問番号・出題分野）と、AI・検索エンジン向けのJSON・CSV・llms.txtの場所をまとめています。")
    edit_all("data/index.html", "r264:hub-jsonld-date",
             'dateModified":"2026-11-30"', f'dateModified":"{TODAY}"')
    # 更新日
    edit("data/index.html", "r264:hub-byline",
         "公開日：2026年11月28日｜更新日：2026年11月28日",
         f"公開日：2026年11月28日｜更新日：{TODAY_JA}")
    edit("data/index.html", "r264:hub-lastmod",
         '<meta content="2026-11-30" name="last-modified"/>',
         f'<meta content="{TODAY}" name="last-modified"/>')
    # 要点の1行目
    edit("data/index.html", "r264:hub-summary",
         "<li>東大文系数学1977〜2026年の出題データ（50年・200問）を公開</li>",
         "<li>東大・京大・阪大・東北大・一橋の数学の出題データ（照合できた範囲で676問）を公開</li>")
    # カード追加（東大理系カードの後ろ）
    cards = "".join(
        f'<!-- r264:card:{slug} --><article class="r9-card"><h3><a href="/data/{slug}/">{label}</a></h3><p>{desc}</p></article>'
        for slug, label, desc in CARDS)
    edit("data/index.html", "r264:card:kyoto-rikei-math",
         "同じ期間の文系数学との比較表を掲載しています。</p></article></div>",
         "同じ期間の文系数学との比較表を掲載しています。</p></article>" + cards + "</div>")
    # FAQ の機械可読の答えを全DBに広げる（可視FAQとJSON-LDの両方）
    edit_all("data/index.html", "r264:hub-faq",
             "東大文系数学のデータはJSONとCSVで公開しています。",
             "各データベースはJSONとCSVで公開しています。")


def link_edits() -> None:
    global pending
    # 640問の集約記事（学習ガイド）から各DBへ
    guide = "study-guides/nijishiken-math-data-kyuteidai/index.html"
    add = "".join(f'<a href="/data/{slug}/">{label}</a>' for slug, label, _ in CARDS)
    edit(guide, "r264:guide-links",
         '<a href="/data/todai-bunkei-math-50years/">東大文系数学50年の出題データ</a>',
         '<a href="/data/todai-bunkei-math-50years/">東大文系数学50年の出題データ</a>' + add)
    # 大学別の専門対策ページから各DBへ
    for sp, slug, label in [
        ("specialty/kyodai/index.html", "kyoto-rikei-math", "京大理系数学の出題データ"),
        ("specialty/osaka/index.html", "osaka-rikei-math", "阪大理系数学の出題データ"),
        ("specialty/tohoku-dai/index.html", "tohoku-rikei-math", "東北大理系数学の出題データ"),
        ("specialty/hitotsubashi/index.html", "hitotsubashi-math", "一橋大学 数学の出題データ"),
    ]:
        p = PUB / sp
        s = p.read_text(encoding="utf-8")
        marker = f"r264:link:{slug}"
        if marker in s:
            continue
        nav_old = '<nav aria-label="関連ページ" class="jump-links">'
        if nav_old not in s:
            raise SystemExit(f"nav anchor not found: {sp}")
        pending += 1
        s = s.replace(nav_old, nav_old + f'<!-- {marker} --><a href="/data/{slug}/">{label}</a>', 1)
        p.write_text(s, encoding="utf-8")
        print(f"edited: {sp} ({marker})")


def main() -> int:
    specs = [
        kyoto_spec(load_rows("kyoto-rikei-math")),
        osaka_spec(load_rows("osaka-rikei-math")),
        tohoku_spec(load_rows("tohoku-rikei-math")),
        hitotsubashi_spec(load_rows("hitotsubashi-math")),
    ]
    for spec in specs:
        assert 12 <= len(spec["title"]) <= 40, (spec["slug"], len(spec["title"]), spec["title"])
        assert 60 <= len(spec["desc"]) <= 130, (spec["slug"], len(spec["desc"]), spec["desc"])
        build_page(spec)
    hub_edits()
    link_edits()
    print(f"r264 done, {pending} change(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
