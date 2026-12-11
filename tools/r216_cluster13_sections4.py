#!/usr/bin/env python3
"""r216: クラスタ13 P2未着手 4件への専用節追加（冪等）。
- 英語 長文 速読 → /subject/eigo-choubun/
- 英語 音読 効果 → /english-support/
- 数学 計算ミス 減らす → /math-support/
- 現代文 キーワード 語彙 → /subject/gendaibun/
特定の市販書名の新規推薦、実績・統計・体験談は含まない。
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r216-section"

S1 = (
 '<section class="r216-section" id="r216-eigo-sokudoku"><h2>英語長文の速読の進め方：速く読む練習の前に、精読で「戻らずに読める文」を増やす</h2>'
 '<p>長文を速く読めない原因の多くは、読む速度そのものではなく、途中で文の構造を取り直したり、単語の意味を思い出したりして何度も戻ることにあります。速読の練習は、まず1文を戻らずに意味が取れる精読の土台を作り、そのうえで段落ごとに「何の話か」を1行で言える状態で読み進める形にしてください。時間を計る演習は、同じ長文を精読で確認した後に置くと、速さと正確さを分けて測れます。知らない単語で止まる回数が多い場合は速さの問題ではなく語彙の問題なので、先に単語の復習へ戻ります。速さの壁が精読・語彙・時間配分のどれにあるか分からない場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S2 = (
 '<section class="r216-section" id="r216-eigo-ondoku"><h2>英語の音読の効果とやり方：意味のまとまりごとに声に出し、読めた文だけを繰り返す</h2>'
 '<p>音読の効果は、声に出すこと自体ではなく、文の構造を目で追う速度と意味を取る速度をそろえることにあります。やり方は、まず精読で意味と構造を確認した文だけを対象にし、意味のまとまりごとに区切って声に出します。意味が取れていない文を速く音読しても、止まる場所は直りません。1回目はゆっくり正確に、2回目以降は同じ文を戻らずに読める速さへ少しずつ上げ、詰まった文は印を付けて精読へ戻してください。長文全体を毎日音読する必要はなく、詰まった段落に絞る方が続けやすく、長文を読む練習と両立します。自分の詰まり方が分からない場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S3 = (
 '<section class="r216-section" id="r216-sugaku-keisan-miss"><h2>数学の計算ミスを減らす方法：ミスの種類を記録し、直す手順を1種類ずつに絞る</h2>'
 '<p>計算ミスは「注意力」の問題としてまとめず、種類に分けて記録してください。符号の写し間違い、約分・通分の手順の飛ばし、式変形の途中の行の省略、問題文の数値の読み違いでは、直し方がそれぞれ違います。演習のたびにミスをこの種類でメモし、最も多い1種類だけを次の演習の確認手順に加える（例：符号は変形のたびに指で追う、数値は代入前に問題文と見比べる）進め方が、確認作業を増やしすぎずにミスを減らす方法です。解き直しでは答えだけでなく、ミスした行の直前から自分で書き直せるかを確認します。ミスの種類が自分では分けられない場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S4 = (
 '<section class="r216-section" id="r216-gendaibun-goi"><h2>現代文のキーワードと語彙の増やし方：本文で出会った語を、言い換えとセットで覚える</h2>'
 '<p>現代文の語彙は、単語帳だけで増やそうとせず、評論で出会ったキーワードを「本文での言い換え」とセットで記録する形が定着しやすいです。評論では同じ概念が別の言葉で言い換えられて繰り返されるため、語の意味だけでなく、著者がどの言葉と結び付けて使っているかまで残すと、次の文章でも拾えるようになります。小説では心情を表す語と行動の描写の結び付きをメモします。覚える量は1文章につき数語に絞り、復習では意味を思い出すだけでなく、本文のどの文で使われていたかまで戻ってください。語彙不足か読み方の手順の問題か分からない場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
TARGETS = [
 ("public/subject/eigo-choubun/index.html", [S1], '<section id="faq">'),
 ("public/english-support/index.html", [S2], '<section class="r114-faq" id="faq">'),
 ("public/math-support/index.html", [S3], '<section class="r114-faq" id="faq">'),
 ("public/subject/gendaibun/index.html", [S4], '<section id="faq">'),
]
def main():
    check = "--check" in sys.argv
    changed = 0
    for rel, sections, anchor in TARGETS:
        p = ROOT / rel
        html = p.read_text(encoding="utf-8")
        if MARK in html:
            continue
        if html.count(anchor) != 1:
            raise SystemExit(f"anchor count != 1 in {rel}: {html.count(anchor)}")
        if check:
            print(f"pending: {rel}"); changed += 1; continue
        p.write_text(html.replace(anchor, "".join(sections) + anchor, 1), encoding="utf-8")
        print(f"updated: {rel}"); changed += 1
    print(f"changes: {changed}")
if __name__ == "__main__":
    main()
