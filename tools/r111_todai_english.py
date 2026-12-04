#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r111（2026-12-04）: 東大英語のハブ記事（/study-guides/todai-english-strategy/）を組み直す。

本人の依頼「東大英語について、今のままでは弱すぎる。読んで有用な記事になるよう組み直して」に対応。
参考に挙がった外部記事は論点の網羅の確認にだけ使い、文章・表・例はすべて黒田塾の言葉で書く。

  - 試験形式（120分・120点、聞き取り30分）は東京大学の告知で確認したものだけを書く。
    大問ごとの配点は公表されていないので書かない。
  - 大問ごとの解き方、解く順番の原則、時期別の勉強法、黒田塾の授業での進め方を足す。
  - 既存の「失点の分け方」「1週間の復習ループ」の節は残す。
数値の実績・統計・架空の事例は書かない。

    python3 tools/r111_todai_english.py          # 冪等
    python3 tools/r111_todai_english.py --check
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
F = ROOT / "public" / "study-guides" / "todai-english-strategy" / "index.html"
TODAY = "2026-12-04"
TODAY_JA = "2026年12月4日"

OLD_TITLE = "東大英語対策の全体像｜要約・英作文・リスニング・時間配分｜黒田塾"
TITLE = "東大英語の対策｜大問別の解き方・解く順番・時期別の勉強法｜黒田塾"
OLD_DESC = ("東大英語対策を、読解・要約・英作文・リスニング・時間配分の5領域に分けて診断。"
            "過去問を解くだけで終わらず、失点原因から次の1週間の課題へ戻す具体的な学習ループを解説します。")
DESC = ("東大英語（120分・120点、うち聞き取り30分）の対策を大問ごとに整理。要約・自由英作文・"
        "和文英訳・リスニング・誤り指摘・和訳・長文の解き方、序盤で崩れない解く順番、"
        "高2から直前期までの勉強法をまとめます。")
OLD_H1 = "東大英語対策を、設問別ではなく失点原因から組み直す"
H1 = "東大英語の対策：大問ごとの解き方・解く順番・時期別の勉強法"

G_SUM = '<a href="/study-guides/todai-english-summary/">東大英語の要約対策</a>'
G_WRI = '<a href="/study-guides/todai-english-writing/">東大英語の自由英作文</a>'
G_LIS = '<a href="/study-guides/todai-listening/">東大英語のリスニング対策</a>'
G_TIME = '<a href="/study-guides/todai-english-time-allocation/">東大英語の時間配分</a>'
G_REV = '<a href="/study-guides/todai-english-review/">東大英語の復習法</a>'
SRC = ('<a href="https://www.u-tokyo.ac.jp/content/400227961.pdf" target="_blank" rel="noopener">'
       '東京大学「令和7（2025）年度入学者選抜（一般選抜）における出題教科・科目等について」</a>')

INTRO = (
    '<p class="intro">東大英語は試験時間120分・配点120点で、そのうち約30分は試験の途中で放送される'
    '聞き取り（リスニング）です。要約、読解、自由英作文、和文英訳、リスニング、誤り指摘、英文和訳、'
    '長文読解と、性質の違う作業が5つの大問に詰め込まれています。対策は「大問ごとに何を練習するか」と'
    '「120分の中でどの順に解くか」を分けて考えると、伸ばす場所がはっきりします。この記事では、'
    '大問ごとの解き方、序盤で崩れない解く順番、高2から直前期までの進め方、過去問を次の1週間に'
    'つなげる復習を、黒田塾で東大英語の答案を見てきた経験から整理します。</p>'
)

SUMMARY = (
    '<div class="summary-box"><strong>この記事の要点</strong><ul>'
    '<li>東大英語は120分・120点。聞き取り約30分が途中に入るので、解く順番は放送の開始から逆算して決める</li>'
    '<li>大問ごとに練習の中身が違う。要約は「削る」、英作文は「日本語で骨組み」、誤り指摘は「文法の型」、和訳は「構造が見える日本語」</li>'
    '<li>重い問題を最初に置かない。見直しで点が伸びる要約と英作文は、最後にも回さない</li>'
    '<li>過去問1回を、次の1週間の課題に変える</li>'
    '</ul></div>'
)

TOC = (
    '<nav class="toc" aria-label="このページの目次"><strong>このページで分かること</strong><ol>'
    '<li><a href="#exam-format">東大英語の試験形式</a></li>'
    '<li><a href="#by-question">大問ごとの解き方</a></li>'
    '<li><a href="#order">解く順番の決め方</a></li>'
    '<li><a href="#roadmap">時期別の勉強法</a></li>'
    '<li><a href="#diagnosis">失点を「止まった作業」で分ける</a></li>'
    '<li><a href="#loop">1週間の復習ループ</a></li>'
    '<li><a href="#kuroda-lesson">黒田塾の授業でやること</a></li>'
    '</ol></nav>'
)

ROWS = [
    ("第1問(A)", "英文の内容を日本語で要約する（字数の指定あり）", "主張と例を分けて、削る", G_SUM),
    ("第1問(B)", "抜けた文や段落を補う、語句を並べ替えるなどの読解", "段落の役割と前後のつながり", "下の解き方"),
    ("第2問(A)", "与えられた問いについて、英語で自分の考えを書く（語数の指定あり）", "日本語で骨組みを作ってから書く", G_WRI),
    ("第2問(B)", "日本語の文章の一部を英語に直す", "直訳しにくい日本語を言い換える", G_WRI),
    ("第3問", "放送を聞いて、選択肢から答えを選ぶ（マーク式）", "先読みと、聞けなかった原因の分類", G_LIS),
    ("第4問(A)", "英文の中から誤りを含む箇所を選ぶ", "文法・語法の型で判断する", "下の解き方"),
    ("第4問(B)", "英文の下線部を日本語に訳す", "構造が伝わる日本語にする", "下の解き方"),
    ("第5問", "物語やエッセイなどの長い文章を読んで答える", "場面と人物の変化を追う、時間で切る", "下の解き方"),
]

FORMAT = (
    '<section id="exam-format"><h2>東大英語の試験形式：120分の中に性質の違う作業が並ぶ</h2>'
    f'<p>東京大学の告知では、二次試験の外国語（英語）は配点120点・試験時間120分で、そのうち30分は聞き取り試験、'
    f'一部の問題はマークシートで答えます（{SRC}）。文科・理科で同じです。大問ごとの配点は公表されていません。'
    '予備校などの推定配点もありますが、公式の数字ではないので、この記事では使いません。</p>'
    '<div class="table-scroll"><table class="guide-table"><caption>東大英語の大問と、練習の中心</caption>'
    '<thead><tr><th>大問</th><th>何をするか</th><th>練習の中心</th><th>詳しいガイド</th></tr></thead><tbody>'
    + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in ROWS)
    + '</tbody></table></div>'
    '<p>大問の並びと中身は、近年の過去問をもとにした整理です。形式は年度によって少しずつ変わります。'
    '要約の字数や英作文の語数は、受験する年の問題冊子の指示で必ず確かめてください。</p></section>'
)

BY_Q = (
    '<section id="by-question"><h2>大問ごとの解き方</h2>'
    '<p>同じ「英語」でも、大問ごとに求められる作業が違います。点が伸びない大問は、その作業の練習が足りていないことがほとんどです。</p>'
    '<h3>第1問(A) 要約：先に「言いたいこと」を一文で決めてから削る</h3>'
    '<p>要約で多い失点は、本文の順番どおりに要素を並べていき、字数が足りなくなることです。まず本文全体の主張を自分の日本語で一文にし、'
    'その主張を支える理由を一つか二つ足す形で組み立てます。具体例、言い換え、紹介されているだけの反対意見は、主張を支えるのに欠かせない場合を除いて落とします。'
    f'下書きは字数を気にせずに書き、二回目で削ると、言葉選びで止まりません。詳しくは{G_SUM}で扱います。</p>'
    '<h3>第1問(B) 読解：段落ごとに「役割」を書き込む</h3>'
    '<p>抜けている文や段落を補う問題は、内容より「つながり」で決まることが多い問題です。各段落の余白に「主張」「例」「反論」「まとめ」のような役割を一語で書き、'
    '指示語や接続語が前の何を受けているかを確かめると、選択肢を消せます。途中で決めつけず、本文を最後まで読んでから設問に当たるほうが判断を誤りにくくなります。</p>'
    '<h3>第2問(A) 自由英作文：日本語で骨組みを作り、確実に書ける英語で書く</h3>'
    '<p>内容が薄い答案の多くは、書きながら考えています。書く前に、立場・理由・具体例を日本語でメモし、理由は一つに絞って具体的にします。'
    '使うのは、確実に正しく書ける構文と語彙です。難しい表現で誤るより、平易な英語で筋が通っているほうが点を失いません。'
    f'書き終えたら語数を数え、指定の範囲に収まっているかを確かめます。答案例は{G_WRI}にあります。</p>'
    '<h3>第2問(B) 和文英訳：英語にしやすい日本語に直してから訳す</h3>'
    '<p>日本語を一語ずつ英語に置き換えようとすると止まります。主語のない文には主語を補い、比喩や言い回しは意味の分かる平らな日本語に言い換えてから訳します。'
    '知らない単語が出たら、知っている語で同じ意味を言える形を探すのが基本です。</p>'
    '<h3>第3問 リスニング：放送前に設問を読み、聞けなかった原因を分ける</h3>'
    '<p>聞き取りは放送の時刻が決まっているので、その数分前に筆記を切り上げ、設問と選択肢に目を通しておきます。選択肢どうしで違う部分に印を付けると、聞く場所が絞れます。'
    '演習のあとは、「音が聞き取れなかった」「聞こえたが意味が取れなかった」「意味は取れたが覚えていられなかった」「選択肢の言い換えに気づかなかった」のどれかに分け、'
    f'原因ごとに練習を変えます。練習の方法は{G_LIS}にまとめています。</p>'
    '<h3>第4問(A) 誤り指摘：文法の型で消し、迷ったら時間で切る</h3>'
    '<p>文全体の意味より先に、主語と動詞の一致、時制、関係詞、前置詞、語法など、型で判断できる箇所から確かめます。'
    '迷う問題に時間をかけ過ぎると後半が崩れるので、何分たったら次へ進むかを先に決めておきます。間違えた問題は、どの型の知識が足りなかったかを記録すると、文法の復習範囲が絞れます。</p>'
    '<h3>第4問(B) 英文和訳：構造が採点者に見える日本語にする</h3>'
    '<p>和訳では、自然な日本語より先に、どこが主語でどこが修飾なのかが伝わることが大切です。修飾の関係を正しく訳し分けたうえで、語順を日本語らしく整えます。'
    '訳語に迷う語は、文脈に合う意味を選んだと分かる言葉にします。</p>'
    '<h3>第5問 長文読解：設問を先に見て、場面と人物を追う</h3>'
    '<p>物語やエッセイが多く、文章が長い大問です。読む前に設問に目を通し、どんな場面や人物が問われるかをつかんでおきます。'
    '登場人物の気持ちが変わる場所や、筆者の見方が変わる場所に印を付けながら読むと、選択肢を本文に戻って確かめる時間が減ります。</p>'
    '</section>'
)

ORDER = (
    '<section id="order"><h2>解く順番と時間配分：重い問題を最初に置かず、要約と英作文を最後に回さない</h2>'
    '<p>東大英語は、解く順番で点が変わる試験です。同じ実力でも、序盤で一つの大問に時間を吸われると、'
    'リスニングの前に焦り、後半の長文で崩れます。まず、黒田塾で基本にしている順番と時間の目安を示します。'
    '表は、放送が試験開始からおよそ45分後に始まる前提で作っています。放送の時刻は受験する年の案内で確かめてください。</p>'
    '<div class="table-scroll"><table class="guide-table"><caption>基本の解く順番と時間の目安（120分）</caption>'
    '<thead><tr><th>時刻</th><th>解くもの</th><th>ねらい</th></tr></thead><tbody>'
    '<tr><td>0〜2分</td><td>全体を見渡し、第2問のお題だけ先に読む</td><td>英作文の中身を、ほかの問題を解きながら頭の片隅で考え始める</td></tr>'
    '<tr><td>2〜11分</td><td>第4問(B) 英文和訳</td><td>手を動かせば進む問題で始め、英文を読む頭を温める</td></tr>'
    '<tr><td>11〜23分</td><td>第2問 英作文（A・B）</td><td>冒頭から考えておいた骨組みで、一気に書く</td></tr>'
    '<tr><td>23〜36分</td><td>第1問(A) 要約</td><td>頭が温まった中盤に置き、書き直す時間も残す</td></tr>'
    '<tr><td>36〜40分</td><td>第4問(A) 誤り指摘</td><td>途中まででよい。残りは最後に戻る</td></tr>'
    '<tr><td>40〜45分</td><td>第3問の設問と選択肢を読む</td><td>放送前に、聞く場所を決めておく</td></tr>'
    '<tr><td>45〜75分</td><td>第3問 リスニング</td><td>放送に合わせて解く</td></tr>'
    '<tr><td>75〜100分</td><td>第5問 長文読解</td><td>設問を先に見て、場面と人物をつかんでから読む</td></tr>'
    '<tr><td>100〜118分</td><td>第1問(B) 読解</td><td>残りの時間をすべて使い、本文を通して読んでから設問に当たる</td></tr>'
    '<tr><td>118〜120分</td><td>マークと解答欄の確認</td><td>第4問(A)の残りがあれば、ここで埋める</td></tr>'
    '</tbody></table></div>'
    '<h3>なぜこの順番なのか</h3>'
    '<p>試験の始まりは、早く答えを出したい気持ちが強く、もっともらしい選択肢やひっかけに飛びつきやすい時間帯です。'
    'そこで、判断が重い問題や、一つの読み違いで大きく減点される問題を最初に置きません。'
    'また、最初に解いた問題の手応えが悪いと、その焦りが最後まで残ります。難しい問題が出やすい大問や、所要時間が読みにくい大問を後半に回すのはそのためです。'
    '一方で、要約と英作文は、書き直しで点が伸びる問題です。最後に回すと、時間が足りなくなったときに見直しの機会ごと失うので、余裕のある中盤までに終えておきます。</p>'
    '<h3>放送前の5分と、後半の2つの大問のコツ</h3>'
    '<ul>'
    '<li><strong>リスニングの先読み：</strong>選択肢どうしで共通する言葉と、違う言葉を分けて印を付けます。数字を問う設問は、選択肢の数字を頭に入れておきます。'
    '放送前に5分取れそうにないときは、第4問(A)を飛ばして先読みを優先します。</li>'
    '<li><strong>第5問：</strong>本文より先に、内容と合う選択肢を選ぶ設問に目を通し、話題と登場人物をつかんでから読みます。</li>'
    '<li><strong>第1問(B)：</strong>空所の前後だけを読んで埋めようとせず、本文を最後まで読んでから設問に当たります。全体の流れが分かってから選ぶほうが、誤りが減ります。</li>'
    '</ul>'
    '<h3>自分に合わせて入れ替えるとき</h3>'
    '<ul>'
    '<li><strong>文法が得意な人：</strong>第4問(A)を和訳の次に置き、満点を狙って取り切る順番もあります。</li>'
    '<li><strong>要約に時間がかかる人：</strong>要約の上限を決めておき、超えたら下書きを残して次へ進みます。要約から逃げて最後に回すのではなく、上限で区切ります。</li>'
    '<li><strong>読むのが速い人：</strong>第1問(B)を放送の前に解き、放送の後を第5問と見直しに使う形も試せます。</li>'
    '</ul>'
    '<h3>やめたほうがよい解き方</h3>'
    '<ul>'
    '<li><strong>要約から解き始める：</strong>文章によって所要時間が大きく振れ、序盤の焦りで主張を取り違えやすくなります。</li>'
    '<li><strong>要約と英作文を最後に回す：</strong>見直しの時間が残らず、書き直せば取れた点を落とします。</li>'
    '<li><strong>毎回、思いつきで順番を変える：</strong>記録を比べられず、どこで時間を使ったのかが分からないままになります。順番は決めて固定し、変えるときは記録を見てから変えます。</li>'
    '</ul>'
    f'<p>時刻ごとの配分の作り方と、超過した大問の直し方は{G_TIME}で詳しく扱います。</p>'
    '</section>'
)

ROADMAP = (
    '<section id="roadmap"><h2>時期別の勉強法：高2から直前期まで</h2>'
    '<div class="table-scroll"><table class="guide-table"><caption>東大英語の時期別の進め方（目安）</caption>'
    '<thead><tr><th>時期</th><th>中心にすること</th><th>過去問の使い方</th></tr></thead><tbody>'
    '<tr><td>高2〜高3の春</td><td>単語・文法・構文を固める。短い英文の要約と和訳を毎週少しずつ</td><td>大問を一つずつ、時間を測らずに解いて形式に慣れる</td></tr>'
    '<tr><td>高3の夏</td><td>自由英作文を毎週書いて直す。リスニングを毎日短く</td><td>大問ごとに時間を測る。120分通しは月に数回から</td></tr>'
    '<tr><td>高3の秋</td><td>弱い大問を一つ決めて、集中して直す</td><td>120分通しで解き、解く順番と切り上げる時刻を固める</td></tr>'
    '<tr><td>直前期（12月〜2月）</td><td>新しい教材は増やさず、間違えた問題を解き直す</td><td>本番と同じ時刻・順番で通し演習。共通テストの後に再開する</td></tr>'
    '</tbody></table></div>'
    '<p>共通テストの英語は東大英語と形式が大きく違います。共通テストの対策に集中する時期も、週に一度は東大英語の大問を一つ解いて、記述の感覚を切らさないようにします。</p>'
    '</section>'
)

KURODA = (
    '<section id="kuroda-lesson"><h2>黒田塾の東大英語の授業でやること</h2>'
    '<p>黒田塾はオンラインの個別指導です。東大英語は、次のように進めます。</p><ul>'
    '<li>答案を撮影して共有してもらい、要約・英作文・和訳は書き直した答案まで見ます。</li>'
    '<li>要約は、削る前の日本語のメモも見せてもらい、主張のつかみ方と削り方のどちらでつまずいたかを分けます。</li>'
    '<li>リスニングは、聞けなかった箇所を音声と台本で照らし合わせ、上の四つの原因のどれに当たるかを一緒に決めます。</li>'
    '<li>120分通しの過去問は、大問ごとに解き始めた時刻を記録してもらい、解く順番と切り上げる時刻を週ごとに直します。</li>'
    '<li>週1回30分の面談で、次の1週間の課題を一つに絞ります。</li>'
    '</ul>'
    '<p>体験授業は1時間3,000円です。答案や模試の結果をLINEで送ってもらえれば、どこから直すかを先にお伝えします。</p>'
    '</section>'
)

NEW_FAQ = [
    ("東大英語の試験時間と配点は？",
     "東京大学の告知では、二次試験の英語は試験時間120分・配点120点で、そのうち30分が聞き取り試験です。"
     "文科・理科で同じです。大問ごとの配点は公表されていません。"),
    ("東大英語の対策は、何から始めればよいですか？",
     "単語・文法・構文を固めたうえで、要約と自由英作文を早めに始めます。どちらも短期間では伸びにくく、"
     "書いて直す回数が必要だからです。過去問は、はじめは大問一つずつ時間を測らずに解き、形式に慣れてから120分通しに進みます。"),
    ("要約問題から解き始めてもよいですか？",
     "要約は文章によって所要時間が大きく振れ、序盤の焦りで主張を取り違えやすいので、すすめていません。"
     "ただし書き直しで点が伸びる問題なので、最後に回すのも避けます。和訳と英作文の後の中盤に置き、上限の時間を決めておくのが安全です。"),
    ("リスニングの対策は、いつから始めればよいですか？",
     "高3の夏までには毎日短く聞く習慣を作るのがおすすめです。演習のあとは、聞けなかった原因を"
     "「音」「意味」「記憶」「選択肢の言い換え」に分けて、原因ごとに練習を変えます。"),
]


def faq_section(s: str) -> tuple[int, int, list[tuple[str, str]]]:
    a = s.find('<section id="faq">')
    b = s.find("</section>", a) + len("</section>")
    pairs = re.findall(r"<h3>(.*?)</h3><p>(.*?)</p>", s[a:b], re.S)
    return a, b, pairs


def strip_tags(t: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", t))


def apply(s: str) -> str:
    new = s
    # 題名・説明・見出し
    new = new.replace(OLD_TITLE, TITLE).replace(OLD_DESC, DESC).replace(OLD_H1, H1)
    # 本文（intro から「文章科目」の節まで）を差し替え
    if 'id="exam-format"' not in new:
        a = new.find('<p class="intro">')
        b0 = new.find('<section id="reading-approach">')
        b = new.find("</section>", b0) + len("</section>")
        body = new[a:b]
        diag = body[body.find('<section id="diagnosis">'):body.find('<section id="priority">')]
        loop_end = diag.find('<section id="loop">')
        diagnosis = diag[:loop_end]
        loop = diag[loop_end:]
        diagnosis = diagnosis.replace(
            "<h2>まず「何点落としたか」より「どの作業で止まったか」を見る</h2>",
            "<h2>失点は「何点落としたか」より「どの作業で止まったか」で分ける</h2>"
            "<p>過去問の点数だけを見ても、次に何を練習するかは決まりません。まず「時間を足せば解けた問題」と"
            "「時間を足しても解けなかった問題」を分け、後者は次の表のどこで止まったかを確かめます。</p>",
        )
        new = new[:a] + INTRO + SUMMARY + TOC + FORMAT + BY_Q + ORDER + ROADMAP + diagnosis + loop + KURODA + new[b:]
    # 解く順番の節を最新の原稿にそろえる
    oa = new.find('<section id="order">')
    if oa != -1:
        ob = new.find("</section>", new.find('<h3>やめたほうがよい解き方</h3>', oa) if '<h3>やめたほうがよい解き方</h3>' in new[oa:oa+20000] else oa) + len("</section>")
        if new[oa:ob] != ORDER:
            new = new[:oa] + ORDER + new[ob:]
    # 英作文の助言（理由は一つに絞る）と失点表をそろえる
    new = new.replace("<td>日本語段階で理由が2つあるか</td>", "<td>日本語の段階で理由と具体例がそろっているか</td>")
    # 各論のリンクを広げる
    new = new.replace(
        '<p><a href="/study-guides/todai-english-summary/">要約対策</a> ／ <a href="/study-guides/todai-english-writing/">英作文対策</a> ／ <a href="/study-guides/todai-listening/">リスニング対策</a></p>',
        '<p><a href="/study-guides/todai-english-summary/">要約対策</a> ／ <a href="/study-guides/todai-english-writing/">英作文対策</a> ／ '
        '<a href="/study-guides/todai-listening/">リスニング対策</a> ／ <a href="/study-guides/todai-english-time-allocation/">時間配分</a> ／ '
        '<a href="/study-guides/todai-english-review/">復習法</a></p>',
    )
    # よくある質問（本文とJSON-LD）
    a, b, pairs = faq_section(new)
    names = {q for q, _ in NEW_FAQ}
    keep = [(q, ans) for q, ans in pairs if q not in names]
    allq = NEW_FAQ + keep
    if pairs and pairs != allq:
        sec = '<section id="faq"><h2>よくある質問</h2>' + "".join(f"<h3>{q}</h3><p>{ans}</p>" for q, ans in allq) + "</section>"
        new = new[:a] + sec + new[b:]
        m = re.search(r'<script type="application/ld\+json">(.*?)</script>', new, re.S)
        d = json.loads(m.group(1))
        for n in d["@graph"]:
            if n.get("@type") == "FAQPage":
                n["mainEntity"] = [{"@type": "Question", "name": q,
                                    "acceptedAnswer": {"@type": "Answer", "text": strip_tags(ans)}} for q, ans in allq]
        new = new[:m.start(1)] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + new[m.end(1):]
    if new != s:
        new = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                     f'<meta content="{TODAY}" name="last-modified"/>', new)
        new = re.sub(r'"dateModified":\s*"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{TODAY}"', new)
        new = re.sub(r'(更新日：\s*)<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                     rf'\g<1><time datetime="{TODAY}">{TODAY_JA}</time>', new)
    return new


def check(s: str) -> list[str]:
    err = []
    if f"<title>{TITLE}</title>" not in s:
        err.append("title")
    if f"<h1>{H1}</h1>" not in s:
        err.append("h1")
    for sid in ("exam-format", "by-question", "order", "roadmap", "diagnosis", "loop", "kuroda-lesson", "faq"):
        if f'id="{sid}"' not in s:
            err.append("missing " + sid)
    if 'id="reading-approach"' in s or 'id="priority"' in s:
        err.append("old sections remain")
    _, _, pairs = faq_section(s)
    m = re.search(r'"@type":"FAQPage".*?"mainEntity":(\[.*?\])\}', s)
    if len(pairs) != s.count('"@type":"Question"'):
        err.append("faq count mismatch")
    if not 60 <= len(DESC) <= 130:
        err.append(f"desc length {len(DESC)}")
    return err


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    s = F.read_text(encoding="utf-8")
    if args.check:
        e = check(s)
        print("r111 check:", "OK" if not e else e)
        return 1 if e else 0
    new = apply(s)
    if new != s:
        F.write_text(new, encoding="utf-8")
        print("r111: rebuilt todai-english-strategy")
    else:
        print("r111: no change")
    return 0


if __name__ == "__main__":
    sys.exit(main())
