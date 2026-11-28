#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r42（2026-11-29）第20弾: 英語の記述（自由英作文・和文英訳・英文和訳・要約）の添削ガイドを新設する。

    python3 tools/r42_pages.py            # 生成
    python3 tools/r42_pages.py --check    # 生成せずに前提だけ確認

作るページは1つ。

* /study-guides/eigo-kijutsu-tensaku/
  英語記述の添削ガイド。設問タイプ別（和文英訳・自由英作文・下線部和訳・要約）に
  「書く前に決めること」「減点ポイントと添削の観点」を表にし、文法ミス以外の減点
  （設問の論理・日本語の自然さ・語数/字数）を6つの型に分ける。自作例のビフォー
  アフター（自由英作文・和文英訳/英文和訳・要約）、答案の出し方5手順、
  返却後の音読と書き直しのサイクル、FAQ 6問＋FAQPage、LINE CTA。

第19弾の r41_pages.py と同じ作り（共通の WebSite / EducationalOrganization /
Person ノードはテンプレートの <head> から引き継ぎ、ページ固有の WebPage /
Article / FAQPage / BreadcrumbList だけを差し替える）。

事実は、公開済みの料金表（単発添削1答案3,000円・面談＋授業の添削回数・
スポット相談60分12,000円）と、サイト内で公開している指導の進め方の範囲だけを使う。
配点・採点基準・合格や得点の保証は書かない。例はすべて自作例と明記し、
英語例文の語数は本文で数えた値を使う（本文と表で数え方が揺れないよう、
下の定数から語数を計算して埋め込む）。

何度実行しても同じ結果になる。実行後に tools/line_cro_r28.py の apply_page を
新設ページにだけ当て、tools/related_links_r31.py・tools/guides_itemlist_r31.py・
build.py を通す。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import r37_pages as R  # noqa: E402  (第15弾の組み立て関数を再利用する)

SITE = R.SITE
TODAY = R.TODAY

U_TOKYO = "https://www.u-tokyo.ac.jp/ja/admissions/"
KYOTO_U = "https://www.kyoto-u.ac.jp/ja/admissions"


def oa(text: str) -> str:
    from urllib.parse import quote
    return R.OA + quote(text)


def tbl(head: list[str], widths: list[int], rows: list[list[str]],
        caption: str | None = None) -> str:
    """列幅を固定した guide-table。数値・短い列は nowrap で折り返さない。"""
    assert len(head) == len(widths), (head, widths)
    assert sum(widths) == 100, sum(widths)
    cols = "".join(f'<col style="width:{w}%"/>' for w in widths)
    cap = f"<caption>{caption}</caption>" if caption else ""
    th = "".join(f"<th>{h}</th>" for h in head)
    body = "".join("<tr>" + "".join(cells) + "</tr>" for cells in rows)
    return (f'<div class="table-scroll"><table class="guide-table">{cap}'
            f"<colgroup>{cols}</colgroup><thead><tr>{th}</tr></thead>"
            f"<tbody>{body}</tbody></table></div>")


def td(text: str, nowrap: bool = False) -> str:
    style = ' style="white-space:nowrap"' if nowrap else ""
    return f"<td{style}>{text}</td>"


def faq_html(qas: list[tuple[str, str]]) -> str:
    return "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in qas)


def wc(text: str) -> int:
    """空白で区切って数えた語数（本文で示す数字と同じ数え方）。"""
    return len(text.split())


def external_note() -> str:
    return (
        "<p>出題形式や語数・字数の指定は、各大学が公表する募集要項と、受験する年度の問題文で"
        "確認できます"
        f'（<a href="{U_TOKYO}" rel="noopener" target="_blank">東京大学 入学案内（公式）</a>・'
        f'<a href="{KYOTO_U}" rel="noopener" target="_blank">京都大学 入試・高大連携（公式）</a>）。'
        "当サイトでは、公開されている形式をもとに答案の作り方を整理しています。</p>"
    )


# =========================================================================== #
# 自作例（英語例文）— 語数はこの文字列から数えて本文・表に埋め込む
# =========================================================================== #
ESSAY_BEFORE = ("I think part-time jobs are good. Students can get money. "
                "Money is important. So they should work. "
                "But studying is also important.")
ESSAY_AFTER = ("I think high school students should be allowed to have part-time jobs. "
               "A part-time job teaches them how to manage money they have earned themselves, "
               "which is hard to learn in a classroom. "
               "For example, a student who works at a cafe learns to plan a weekly budget "
               "around a small wage. "
               "Schools should limit working hours so that study time is not reduced.")
SUMMARY_SOURCE = ("Many students believe that studying longer always leads to better results. "
                  "In fact, several surveys of high school students suggest that short, "
                  "focused sessions with breaks are more effective than long hours without rest.")
SUMMARY_AFTER = ("Short, focused study sessions with breaks are often more effective "
                 "for high school students than long hours of study without rest.")

ESSAY_B_WORDS = wc(ESSAY_BEFORE)
ESSAY_A_WORDS = wc(ESSAY_AFTER)
SUMMARY_SRC_WORDS = wc(SUMMARY_SOURCE)
SUMMARY_A_WORDS = wc(SUMMARY_AFTER)

PATH = "/study-guides/eigo-kijutsu-tensaku/"
TITLE = "英語記述の添削｜自由英作文・和文英訳・和訳・要約の直し方｜黒田塾"
DESC = (
    "自由英作文・和文英訳・英文和訳・要約で点が動かない原因を、設問タイプ別の減点ポイントと"
    "添削の観点で整理します。自作例のビフォーアフター、単発添削1答案3,000円の出し方、"
    "返却後の音読と書き直しのサイクルまでまとめました。"
)

QA = [
    ("英作文と和文英訳で、添削の観点は変わりますか？",
     "変わります。自由英作文は、設問への立場、理由と具体例の対応、語数の下限と上限を見ます。"
     "和文英訳は、和文の主語と時制を英語で再現できているか、日本語の語順のまま置き換えて"
     "いないかを見ます。下線部和訳と要約も別の型として扱いますが、上から順に確認する"
     "順番は変えません。"),
    ("語数が足りない答案でも、添削できますか？",
     "できます。語数が足りない答案は、要素が足りないのか、書ける表現が限られているのかで"
     "直し方が変わります。まず設問が求めている要素（立場・理由・例）を書き出し、足りない"
     "要素を1つ足す形で書き直します。語数の下限は、字数を埋める指示ではなく、要素をいくつ"
     "入れるかを決める指示として扱います。"),
    ("英語が苦手で、自由英作文の内容が思いつきません。",
     "内容は設問の条件から作れます。立場を一文で決め、思いつく理由を2つ書き、そのうち"
     "具体例を出せるほうを残します。英語は、確実に書ける文型で組みます。日本語で3行の"
     "メモが作れれば、そのメモから添削を始められます。白紙に近い答案でも、どこで止まったかは"
     "確認できます。"),
    ("単発添削は、どう申し込めばよいですか？",
     "1答案3,000円（税込）で、継続契約なしで申し込めます。問題文（または問題番号）と自分の"
     "答案を1組にし、撮影した画像かファイルで送ります。返却は申込み時に合意した期日までです。"
     "科目は英語・数学・国語・社会・小論文で、通話が難しい場合はテキストと画像だけで"
     "進められます。"),
    ("添削は、何通まで出せますか？",
     "単発添削は必要な分だけ出せます。継続受講では、面談＋授業（週1回）が月4通まで、"
     "週2回・週3回は回数無制限です。面談のみのプランは学習計画と進捗確認が中心で、"
     "答案添削は含みません。同じ答案の書き直しを続けて見てほしい場合は、継続受講の"
     "添削を使います。"),
    ("返却されたあとの音読は、なぜ必要ですか？",
     "目で追うだけだと、直された文が「読める文」で終わり、自分で書くときに戻りません。"
     "声に出すと語順とリズムが残り、次の答案で同じ形を再現しやすくなります。返却当日に"
     "直された文を3回読み、翌日に同じ設問を書き直す形が続けやすいと思います。"
     "指摘は1つに絞り、残りは次の答案で確認します。"),
]

# --- 1. 設問タイプ別に、書く前に決めること（4行） -------------------------- #
T1_ROWS = [
    [td("和文英訳", True),
     td("和文の主語・時制・修飾の係り方を確定し、英語で使う文型を1つ決める"),
     td("日本語を1語ずつ置き換え、不自然な英語や意味のずれが残る")],
    [td("自由英作文", True),
     td("立場を一文、理由を1つ以上、具体例を1つ。語数の配分（立場・理由・例・条件）"),
     td("立場が最後で変わる。理由が一般論で終わり、例が入らない")],
    [td("下線部和訳", True),
     td("文の骨格（主語・述語・修飾の切れ目）と、指示語・代名詞の指す内容"),
     td("返り読みのまま訳し、主語が消える。指示語をそのまま残す")],
    [td("要約", True),
     td("主張と具体例を分け、残す要素を2つか3つに決める。字数・語数の配分"),
     td("具体例だけが残り、主張が消える。字数・語数を超える")],
]
T1 = tbl(["設問タイプ", "書く前に決めること", "外したときに答案で起きること"],
         [18, 46, 36], T1_ROWS)

# --- 2. 設問タイプ別の減点ポイントと添削の観点（4行） ---------------------- #
T2_ROWS = [
    [td("和文英訳", True),
     td("主語と時制が和文に対応しているか。文型と語法。意味の通る英語か"),
     td("日本語の語順のまま置き換え、主語や時制がずれる"),
     td("1文ずつ、主語と時制を書き出してから訳し直す")],
    [td("自由英作文", True),
     td("設問の立場に答えているか。理由と具体例の対応。語数の下限と上限"),
     td("立場が曖昧なまま理由だけが並ぶ。語数が下限を割る"),
     td("立場1文・理由1文・例1文に分けて書き直す")],
    [td("下線部和訳", True),
     td("文の骨格が取れているか。語句の意味と訳出順。日本語として読めるか"),
     td("修飾の係り先を取り違え、主語と目的語が入れ替わる"),
     td("骨格だけの直訳を作り、そこから日本語に組み直す")],
    [td("要約", True),
     td("主張を残しているか。要素の数と字数。原文にない内容を足していないか"),
     td("具体例や数値を残し、主張が抜ける。字数を超える"),
     td("要素を2つに絞り、同じ原文から書き直す")],
]
T2 = tbl(["設問タイプ", "添削で見る点（上から順に）", "減点になりやすい書き方", "書き直しの単位"],
         [14, 36, 28, 22], T2_ROWS)

# --- 3. 文法ミス以外の減点（6つの型） ------------------------------------- #
T3_ROWS = [
    [td("設問の論理とずれる", True),
     td("賛否が途中で変わる。理由が主張を支えていない"),
     td("立場を一文に固定し、理由をその一文につなげる")],
    [td("直訳のままで不自然", True),
     td("和文英訳の英語や、英文和訳の日本語が、読んで意味の取れない形になる"),
     td("一度やさしい日本語（または英語）に置き換えてから、訳を作り直す")],
    [td("語数・字数の条件を外す", True),
     td("下限に届かない。上限を超える。指定語句を使っていない"),
     td("要素の数を決め直し、書き出す前に語数の配分をメモする")],
    [td("文法・語法のミス", True),
     td("時制・単複・冠詞・前置詞・語法が崩れる"),
     td("自分の誤りを3つに絞り、見直しでその3つだけ確認する")],
    [td("難しい表現を狙って崩れる", True),
     td("使いこなせない構文に手を出し、文の骨格が壊れる"),
     td("確実に書ける文型に戻し、同じ意味で書き直す")],
    [td("具体例だけで主張がない", True),
     td("要約で、例や数値は残るが、何を言いたいのかが消える"),
     td("主張を1文で先に書き、残す要素を決めてから削る")],
]
T3 = tbl(["減点の型", "答案で何が起きているか", "直し方"], [24, 38, 38], T3_ROWS)

# --- 4. 自作例①自由英作文（3行） ----------------------------------------- #
T4 = tbl(["直した点", "直す前の答案（自作例）", "直した後の答案（自作例）"], [20, 40, 40], [
    [td("理由を一文で支える", True),
     td("「Students can get money.」だけで、なぜ経験になるかがない"),
     td("「A part-time job teaches them how to manage money they have earned themselves,"
        " which is hard to learn in a classroom.」")],
    [td("例を1つ入れる", True),
     td("設問の「one example」に対応する文がない"),
     td("「For example, a student who works at a cafe learns to plan a weekly budget"
        " around a small wage.」")],
    [td("語数の下限に合わせる", True),
     td(f"{ESSAY_B_WORDS}語で、指定の60〜80語に届かない"),
     td(f"{ESSAY_A_WORDS}語。立場1文＋理由1文＋例1文＋条件1文で構成する")],
])

# --- 5. 自作例②和文英訳・英文和訳（3行） --------------------------------- #
T5 = tbl(["直した点", "直す前（自作例）", "直した後（自作例）"], [22, 39, 39], [
    [td("和文英訳：主語を補う", True),
     td("「雨のため、試合は中止になった。」→「Because of the rain, they canceled the game.」"),
     td("「The game was canceled because of the rain.」")],
    [td("和文英訳：時制を和文に合わせる", True),
     td("「彼は先週からずっと忙しい。」→「He is busy from last week.」"),
     td("「He has been busy since last week.」")],
    [td("英文和訳：日本語として読める形に戻す", True),
     td("「The idea that reading more makes us wiser is not always true.」→"
        "「より多く読むことが我々をより賢くするというアイデアは常に真実ではない。」"),
     td("「たくさん読めば賢くなれる、という考えが、いつも当てはまるわけではない。」")],
])

# --- 6. 自作例③要約（3行） ------------------------------------------------ #
T6 = tbl(["直した点", "直す前（自作例）", "直した後（自作例）"], [22, 39, 39], [
    [td("具体例を削って主張を残す", True),
     td(f"原文の2文をそのまま写し、{SUMMARY_SRC_WORDS}語で上限を超える"),
     td(f"「{SUMMARY_AFTER}」（{SUMMARY_A_WORDS}語）")],
    [td("調査の説明を落とす", True),
     td("「several surveys of high school students suggest」まで残してしまう"),
     td("調査の出典は要約では落とし、結論だけを残す")],
    [td("語数を条件に合わせる", True),
     td("原文のままで、指定の20〜25語を超える"),
     td(f"{SUMMARY_A_WORDS}語。削る順番は具体例→調査の説明→修飾語")],
])

# --- 7. 答案の出し方（5手順） -------------------------------------------- #
T7 = tbl(["手順", "やること", "そうする理由"], [20, 52, 28], [
    [td("1. 問題と答案をそろえる", True),
     td("問題文（または問題番号）と自分の答案を1組にする"), td("答案だけでは、設問の条件を確認できない")],
    [td("2. 語数・字数を書き写す", True),
     td("指定の語数・字数、使う語句、立場の条件をメモに写す"), td("条件の読み違いを、答案より先に発見できる")],
    [td("3. 迷った箇所を添える", True),
     td("どの理由を削ったか、どの表現で迷ったかを一言書く"), td("迷いと答案のずれが、直す段階を示す")],
    [td("4. 添削を受ける", True),
     td("設問タイプのどこで崩れたかと、次に直す一点を受け取る"), td("点数ではなく原因が分かると、類題で繰り返しにくい")],
    [td("5. 音読してから書き直す", True),
     td("直された文を声に出して読み、指摘1つだけ直した答案を再提出する"),
     td("同じ指摘が減ったかが、進んだかどうかの判定になる")],
])

# --- 8. 返却後の音読と書き直し（4行） ------------------------------------ #
T8 = tbl(["時期", "やること", "確認すること"], [16, 54, 30], [
    [td("返却当日", True), td("指摘を読み、直された文を声に出して3回読む"), td("語順とリズムが残るか")],
    [td("翌日", True), td("同じ設問を、時間を計って書き直す"), td("直す前の誤りが再発していないか")],
    [td("2〜3日後", True), td("同じ型の類題を1題、語数を計って書く"), td("語数と要素の数が合っているか")],
    [td("1週間後", True), td("書き直した答案と元の答案を音読して並べる"),
     td("自分の癖（直訳・語数不足）が見えるか")],
])

MAIN = """<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li><a href="/study-guides/">学習ガイド</a></li><li aria-current="page">英語記述の添削</li></ol></nav>
<h1>英語の記述答案の添削は、設問の型ごとに直す場所が違う</h1>
<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="2026-11-29">2026年11月29日</time> ｜ 更新日：<time datetime="2026-11-29">2026年11月29日</time></p>
<p class="intro">英語の記述は、単語と文法が分かっていても点が動かないことがあります。原因は英語力より前の段階にあることが多く、設問が何を求めているかを取り違えていたり、日本語の段階で要素を並べていなかったり、最後に語数と日本語の自然さを確認していなかったりします。自由英作文・和文英訳・英文和訳・要約は、同じ英語の記述でも直す場所が違います。この記事では、4つの設問タイプごとに書く前に決めること、減点ポイントと添削の観点、自作例のビフォーアフター、答案の出し方5手順、返却後の音読と書き直しのサイクルまでを整理します。</p>
<div class="summary-box"><strong>この記事の要点</strong><ul><li>英語の記述は、設問の型ごとに直す場所が違う</li><li>書く前に、設問の条件と日本語の構成を決める</li><li>減点は6つの型に分かれ、文法ミスだけではない</li><li>単発添削は1答案3,000円。音読と書き直しまでを1セットにする</li></ul></div>
<div class="seo-cta"><strong>30分の無料「英語答案診断」</strong><p>答案1通と志望校が決まっていれば、4つの型のどこで止まっているかを一緒に特定します。英作文がまだ書けていなくても、和文英訳の1文からで構いません。</p><a class="btn btn-dark" href="/contact/?topic=study-guides-eigo-kijutsu-tensaku&amp;source=site#consultation-flow">英語答案診断を申し込む</a></div>
<nav aria-label="この記事の目次" class="toc"><strong>この記事で分かること</strong><ol><li><a href="#sec-1">英語の記述で点が動かないとき、どこで止まっているか</a></li><li><a href="#sec-2">設問タイプ別に、書く前に決めること</a></li><li><a href="#sec-3">設問タイプ別の減点ポイントと、添削の観点</a></li><li><a href="#sec-4">文法ミス以外の減点は、6つの型に分かれる</a></li><li><a href="#sec-5">自作例：自由英作文を、論理と語数から直す</a></li><li><a href="#sec-6">自作例：和文英訳と英文和訳は、日本語から直す</a></li><li><a href="#sec-7">要約は、残す要素を先に決める</a></li><li><a href="#sec-8">答案の出し方5手順と、添削の回数・料金</a></li><li><a href="#sec-9">返却後の音読と、書き直しのサイクル</a></li><li><a href="#sec-10">よくある質問</a></li><li><a href="#sec-11">まとめ</a></li></ol></nav>
<section id="sec-1"><h2>英語の記述で点が動かないとき、どこで止まっているか</h2><p>英語の記述で点が動かない原因は、大きく3つの段階に分かれます。設問の条件を読む段階、書く前の設計の段階、英語に置き換える段階です。この3つを分けずに「もっと単語を」「もっと長文を」と量を増やしても、止まっている段階は変わりません。</p><p>設問の条件とは、何を書くのか、語数・字数はいくつか、立場や指定語句はあるか、という条件です。書く前の設計とは、和文英訳なら和文の主語と時制、自由英作文なら立場と理由、要約なら残す要素を決める作業です。英語への置き換えとは、文の骨格、時制、単複、冠詞、つなぎの語をそろえる作業です。</p><p>見分け方は簡単です。模範解答の英語を読んで「こう書けばよかった」と分かるのに、自分では書けないなら、止まっているのは設計か置き換えの段階です。設問が何を求めているか自体を取り違えているなら、読む段階です。どちらなのかで、練習の中身はまったく変わります。</p><p>自己添削でこの区別がつきにくいのは、自分が書いた英語には、書いたときの日本語の筋道が残っているからです。読み返しても自然に見えてしまいます。答案を第三者の目で見て、どの段階で崩れたかを分けるのが、添削の役割です。</p></section>
<section id="sec-2"><h2>設問タイプ別に、書く前に決めること</h2><p>英語の記述は、4つの設問タイプで求められるものが違います。どれも、書き始める前に決めておくことがあります。答案を書く前に、下の表の「書く前に決めること」を、答案用紙の外に書き出してください。</p>
__T1__
<p>4つのうち、いちばん見落とされるのが語数・字数の条件です。自由英作文の「60〜80語」は、60語を埋める指示ではなく、要素をいくつ入れるかを決める指示です。設問が「one reason and one example」と指定していれば、理由1つと例1つを、残りの語数で支えます。要素の数と語数の対応は、自分の答案で一度数えておくと、本番で数えずにそろえられます。</p><p>和文英訳では、和文を読みながら「主語は誰か」「時制はいつか」「どの語がどの語を修飾しているか」の3つに印を付けます。この3つが決まっていないまま英語にすると、文法が合っていても意味のずれた答案になります。要約では、主張と具体例を分けてから、残す要素を2つか3つに決めます。決めずに書き始めると、具体例だけが残ります。</p></section>
<section id="sec-3"><h2>設問タイプ別の減点ポイントと、添削の観点</h2><p>添削で返すのは点数ではありません。設問の要求と答案の対応、要素の過不足、語数、文の骨格のどこで崩れたかと、次に直す一点です。設問タイプが変わると、見る点の順番も変わります。</p>
__T2__
<p>配点や採点基準は大学・学部・年度で異なるため、添削では点数の断定はしません。同じ答案でも、志望校の出題形式によって重視される点は変わります。志望校の問題形式と答案を並べたうえで、次に直す一点を決めます。</p>
__EXT__
</section>
<section id="sec-4"><h2>文法ミス以外の減点は、6つの型に分かれる</h2><p>英語の記述の添削というと、文法の赤入れを想像するかもしれません。しかし点が動かない答案は、文法より前で崩れていることが多くあります。特に多いのが、設問の論理とずれる答案、直訳のままの日本語、語数の条件を外す答案の3つです。減点は、次の6つの型に分けられます。</p>
__T3__
<p>この6つのうち、文法・語法のミスは、自分でも気づきやすい型です。気づきにくいのは、設問の論理とずれる型と、直訳のままで不自然な型です。どちらも英文としては成立しているため、読み返しても誤りに見えません。設問の条件と答案を並べる、日本語として音読する、という2つの確認で見つかります。</p>
<h3>文法が合っていれば、減点されないのですか？</h3><p>文法が合っていても、設問に答えていなければ点は動きません。「賛成か反対か」と問われているのに、長所と短所を並べただけの答案は、文法が正しくても設問への答えがありません。逆に、文法に小さな誤りがあっても、立場と理由が明快で語数の条件を満たす答案のほうが、伝わる答案になります。直す順番は、設問の条件、論理、語数、文法、表現の順です。</p></section>
<section id="sec-5"><h2>自作例：自由英作文を、論理と語数から直す</h2><p>次は、直し方の手順を説明するための自作例です。実際の入試問題でも模範解答でもありません。設問は「Should high school students be allowed to have part-time jobs? Write 60–80 words, giving one reason and one example.」とします。</p><p>直す前の答案は「__ESSAY_BEFORE__」で、__ESSAY_B_WORDS__語です。文法の誤りはほとんどありませんが、理由が「お金」の一言で終わり、設問が求めている例が入っていません。語数も下限に届いていません。この答案は、文法を直しても点は動きません。</p>
__T4__
<p>直した後の答案は「__ESSAY_AFTER__」で、__ESSAY_A_WORDS__語です。立場1文、理由1文、例1文、条件1文という並びにすると、語数が自然に下限を超え、設問の「one reason and one example」も満たせます。直すときは、模範解答を写さず、自分の答案の骨格を残したまま、足りない要素を1つずつ足してください。この例は唯一の正解でも、大学が示す採点例でもありません。</p></section>
<section id="sec-6"><h2>自作例：和文英訳と英文和訳は、日本語から直す</h2><p>和文英訳と英文和訳は、英語力よりも日本語の扱いで差が出ます。和文英訳では、和文の主語と時制を確定してから英語にします。英文和訳では、英語の骨格を日本語の語順に組み直します。どちらも、直訳のまま置き換えると、読んで意味の取れない答案になります。次も自作例です。</p>
__T5__
<p>和文英訳で多いのは、和文にない主語を勝手に補う答案と、時制を和文と合わせない答案です。「中止になった」は、誰が中止したかを書く必要はありません。英語では受動態にして、主語を試合にします。時制は「先週からずっと」なら現在完了です。英文和訳では、英語の語順を残したまま日本語にするのではなく、日本語として自然な順序に組み直します。意味を変えずに読めるかを、音読で確かめてください。</p></section>
<section id="sec-7"><h2>要約は、残す要素を先に決める</h2><p>要約は、英語を書く力より、削る順番で差が出ます。原文の主張と具体例を分け、残す要素を2つか3つに決めてから書き始めます。語数・字数の条件が厳しい形式ほど、書きながら削ろうとすると崩れます。次も自作例です。</p>
__T6__
<p>削る順番は、具体例、調査や数値の説明、修飾語です。主張を表す文は、最後まで残します。要約では「短くまとめること自体」が求められるため、語数の管理は厳密に行います。原文にない内容を足していないかも、最後に確認してください。</p></section>
<section id="sec-8"><h2>答案の出し方5手順と、添削の回数・料金</h2><p>添削は答案1通から出せます。出す前にそろえておくものを決めておくと、返ってきた指摘が自分の答案のどこを指しているか分かりやすくなります。</p>
__T7__
<p>単発添削は1答案3,000円（税込）で、継続契約なしで利用できます。継続受講では、面談＋授業（週1回）が月4通まで、週2回・週3回は回数無制限です。面談のみのプランは学習計画と進捗確認が中心で、答案添削は含みません。</p><p>対象は英語の自由英作文・和文英訳・英文和訳・要約です。答案は撮影して送るか、ファイルとして共有し、返却は申込み時に合意した期日までです。高3の夏からは、単発添削で1通ずつ見ながら、9月以降は同じ型の答案を週1本のペースで書き直す形が組めます。共通テスト後は、記述に戻す時間を先に確保してください。料金の正本は<a href="/pricing/">料金・プラン</a>です。</p></section>
<section id="sec-9"><h2>返却後の音読と、書き直しのサイクル</h2><p>添削を受けた答案は、返却された日に読み終えてしまうと、次の類題で同じ失点が戻ります。音読で語順を残し、書き直しで再現する。この2つを1週間の中で回すと、指摘が自分の手順として残ります。</p>
__T8__
<p>このサイクルで大事なのは、指摘を1つに絞ることです。1通の答案に5つ指摘が返ってきたら、次の書き直しでは1つだけ直します。残りは次の答案で確認します。全部を一度に直そうとすると、どれも身につきません。音読は、直された文だけでなく、自分が書いた元の文にも行うと、直す前と後の差が耳で分かります。</p></section>
<section id="sec-10"><h2>よくある質問</h2>__FAQ__</section>
<section id="sec-11"><h2>まとめ</h2><ul><li>英語の記述は、設問の型ごとに直す場所が違う</li><li>設問の条件と日本語の構成を、書く前に決める</li><li>減点は6つの型に分かれ、文法ミスだけではない</li><li>単発添削は1答案3,000円。音読と書き直しまでを1セットにする</li></ul><p>まずは、いま書いた答案1通を、設問タイプと並べてみてください。設問の条件を外しているのか、理由と例が対応していないのか、語数の配分で崩れているのか。原因が分かれば、次に直す一点は決まります。記述全体の作り方は<a href="/study-guides/kijutsu-kakenai/">記述問題が書けない原因と対策</a>にまとめています。</p></section>
<section id="related-specialty"><h2>関連する専門対策ページ</h2><p>この記事の内容とあわせて、<a href="/specialty/eigo/">英語の専門対策</a>・<a href="/specialty/nijishiken/">二次試験・記述対策</a>・<a href="/specialty/kokkouritsu/">国公立大学の専門対策</a> で対策の進め方を整理しています。志望校に近いページからご覧ください。</p></section>
<section id="author-profile"><h2>この記事の著者</h2><p>黒田清友（東京大学教育学部卒・黒田塾代表）。東京大学文科二類に現役合格し、プロ講師として累計50人以上の生徒を指導してきました。教育メディア「<a href="https://np-schools.com/news/29554/" rel="noopener" target="_blank">みんなの学校新聞</a>」で学習コラムを連載しています。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>
__MID__
<div class="cta-box"><h2>英語の記述を、答案1通から見直す。</h2><p>30分の無料相談で、設問タイプの見分けから、音読と書き直しまでの順番を一緒に決めます。英作文・和文英訳・和訳・要約のどれでも構いません。</p><a class="btn btn-line" href="/contact/?topic=study-guides-eigo-kijutsu-tensaku&amp;source=site#consultation-flow">無料の英語答案診断へ</a><p><a href="/pricing/">単発添削（1答案3,000円）と継続受講の料金を見る</a></p></div>
<nav aria-label="関連ページ" class="jump-links"><a href="/study-guides/">学習ガイド一覧</a><a href="/study-guides/todai-english-writing/">東大英語の英作文</a><a href="/study-guides/todai-english-summary/">東大英語の要約対策</a><a href="/study-guides/kijutsu-kakenai/">記述問題が書けない原因と対策</a><a href="/specialty/eigo/">英語の専門対策</a><a href="/pricing/">料金・プラン</a></nav>
</main>"""

MID = (
    '<!-- r27:cro-mid:start --><section aria-labelledby="r27-cta-title" class="r27-cta">'
    '<p class="r27-kicker">LINEで無料相談・登録1分</p>'
    '<h2 class="r27-heading" id="r27-cta-title">英語の答案を、設問の型から見直す</h2>'
    '<p class="r27-lead">答案と志望校が決まっていれば、どの段階で止まっているかは分かります。</p>'
    '<ul class="r27-points"><li>無理な勧誘はしません（相談だけでも歓迎）</li>'
    '<li>東大教育学部卒の黒田が直接返信（原則24時間以内）</li>'
    '<li>答案は撮影でOK。通話が苦手ならテキストのみでも可</li></ul>'
    '<div class="r27-actions">'
    f'<a class="r27-line" href="{oa("英語の記述答案（自由英作文・和文英訳・和訳・要約）を添削してほしいです。学年・志望校・答案を送るので、どの段階で止まっているかを見てください。")}" target="_blank" rel="noopener" data-line-cta="mid-study-guides-eigo-kijutsu-tensaku" data-cta-variant="a">LINEで無料相談する（登録1分）</a>'
    '<a class="r27-alt" href="/contact/?topic=study-guides-eigo-kijutsu-tensaku&amp;source=r27#consultation-flow">フォームで相談する（通話なし）</a>'
    "</div>"
    '<p class="r27-fact">無料・30分／オンライン（通話が苦手ならテキストのみでも可）／単発添削は1答案3,000円（税込）</p>'
    "</section><!-- r27:cro-mid:end -->"
)


def main_html() -> str:
    return (MAIN
            .replace("__T1__", T1)
            .replace("__T2__", T2)
            .replace("__T3__", T3)
            .replace("__T4__", T4)
            .replace("__T5__", T5)
            .replace("__T6__", T6)
            .replace("__T7__", T7)
            .replace("__T8__", T8)
            .replace("__ESSAY_BEFORE__", ESSAY_BEFORE)
            .replace("__ESSAY_B_WORDS__", str(ESSAY_B_WORDS))
            .replace("__ESSAY_AFTER__", ESSAY_AFTER)
            .replace("__ESSAY_A_WORDS__", str(ESSAY_A_WORDS))
            .replace("__EXT__", external_note())
            .replace("__FAQ__", faq_html(QA))
            .replace("__MID__", MID))


def graph(base: list[dict]) -> list[dict]:
    new = []
    for n in base:
        t = n.get("@type")
        if t == "WebPage":
            new.append(R.speakable_webpage(
                R.node(base, "WebPage"), path=PATH, title=TITLE, desc=DESC,
                published=TODAY,
                extra={"mainEntity": {"@id": SITE + PATH + "#article"},
                       "author": {"@id": SITE + "/#teacher"},
                       "significantLink": SITE + PATH + "#faq"}))
        elif t == "Article":
            a = R.node(base, "Article")
            a.update({
                "@id": SITE + PATH + "#article",
                "headline": TITLE,
                "description": DESC,
                "datePublished": TODAY,
                "dateModified": TODAY,
                "image": SITE + "/og/study-guides.png",
                "mainEntityOfPage": {"@id": SITE + PATH + "#webpage"},
                "keywords": ("英語 記述 添削,英作文 添削 オンライン,自由英作文 添削,和文英訳 添削,"
                             "英文和訳 添削,要約 添削,答案 添削 個別"),
            })
            new.append(a)
        elif t == "BreadcrumbList":
            new.append(R.breadcrumb(R.node(base, "BreadcrumbList"), PATH, [
                ("黒田塾", SITE + "/"),
                ("学習ガイド", SITE + "/study-guides/"),
                ("英語記述の添削", SITE + PATH),
            ]))
        elif t == "FAQPage":
            new.append(R.faq(R.node(base, "FAQPage"), PATH, QA))
        else:
            new.append(n)
    return new


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    assert 12 <= len(TITLE) <= 40, len(TITLE)
    assert 60 <= len(DESC) <= 120, len(DESC)
    # 本文の「6つの型」「4つの型」「5手順」と表の行数の整合（第19弾の教訓）
    assert len(T1_ROWS) == 4 and len(T2_ROWS) == 4
    assert len(T3_ROWS) == 6, len(T3_ROWS)
    assert len(QA) == 6
    assert ESSAY_B_WORDS < 60 and 60 <= ESSAY_A_WORDS <= 80, (ESSAY_B_WORDS, ESSAY_A_WORDS)
    assert 20 <= SUMMARY_A_WORDS <= 25, SUMMARY_A_WORDS

    html = R.page(R.GUIDE_TEMPLATE,
                  title=TITLE, desc=DESC, path=PATH,
                  og_type="article", og_image=SITE + "/og/study-guides.png",
                  build_graph=graph, main_html=main_html(),
                  slug="study-guides-eigo-kijutsu-tensaku", published=TODAY,
                  cta_old="private-tutoring-fees", cta_new="eigo-kijutsu-tensaku")
    target = PUBLIC / PATH.strip("/") / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    if args.check:
        print(f"{target.relative_to(PUBLIC)}: {len(html)} chars (not written)")
    else:
        target.write_text(html, encoding="utf-8")
        print(f"wrote {target.relative_to(PUBLIC)} ({len(html)} chars)")
    print(f"  title {len(TITLE)} / desc {len(DESC)}")
    print(f"  essay {ESSAY_B_WORDS}->{ESSAY_A_WORDS} words / summary {SUMMARY_SRC_WORDS}->{SUMMARY_A_WORDS}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
