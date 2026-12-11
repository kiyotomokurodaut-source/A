#!/usr/bin/env python3
"""r220: クラスタ15 P2未着手 4件への専用節追加（冪等）。
- 勉強 飽きた 受験生 → /study-guides/yaruki-tatenaoshi/
- 受験生 燃え尽き → /study-guides/taicho-suimin-mental/
- 受験 やめたい 気持ち → /study-guides/juku-yametai/
- 模試 不安 緊張 → /study-guides/mock-exam-review/
医療・診断的な記述、新規の実績・統計・体験談は含まない。
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r220-section"
S1 = (
 '<section class="r220-section" id="r220-benkyo-akita"><h2>勉強に飽きたと感じるとき：飽きは「同じやり方の繰り返し」のサインとして、変えるのは量ではなく順番と形にする</h2>'
 '<p>受験勉強に飽きたと感じるのは、意志が弱いからではなく、同じ教材・同じ科目・同じ進め方を長く繰り返した結果として起こりやすい状態です。対処は勉強量を無理に増やすことではなく、まず「何に飽きているか」を分けることです。教材そのものに飽きた場合は同じ範囲を解き直しではなく説明する形に変える、科目の偏りに飽きた場合は1日の最初に取り組む科目の順番を入れ替える、成果が見えず飽きた場合は1週間単位で終えた範囲を一覧にして進んだ分を見える形に残す、というように、変える場所を1つに絞ってください。気分転換のための休みを先に予定へ入れておくことも、飽きを長引かせないための計画の一部です。飽きが続いて計画自体が止まっている場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S2 = (
 '<section class="r220-section" id="r220-nenetsuki"><h2>受験生の燃え尽きが心配なとき：回復を「気合い」で済ませず、睡眠と予定の詰め込みを先に見直す</h2>'
 '<p>それまで続けられていた勉強が急に手につかなくなったときは、燃え尽きと決めつけたり、逆に気合いで乗り切ろうとしたりせず、まず直近2週間の睡眠時間と予定の詰まり具合を確認してください。見直す順番は、夜更かしで削れている睡眠を戻すこと、1日の予定から「やらなくても合否に直結しない項目」を外して余白を作ること、回復した分をいきなり元の量に戻さず半分程度から再開すること、の3点です。食欲や睡眠の乱れ、気分の落ち込みが長く続く場合は、受験対策より先に医療機関や学校の相談窓口へ相談することを優先してください。このページは医療的な判断を行うものではありません。計画の組み直し方が分からない場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S3 = (
 '<section class="r220-section" id="r220-yametai-kimochi"><h2>受験や塾をやめたい気持ちになったとき：「やめる・続ける」の前に、何がつらいのかを3つに分けて言葉にする</h2>'
 '<p>受験や塾をやめたい気持ちが出てきたとき、その場で「やめる・続ける」を決める必要はありません。先に分けてほしいのは、つらさの中身です。勉強の進め方が合わず成果が見えないつらさ、塾の担当や進度など環境へのつらさ、志望校や進路そのものへの迷いからくるつらさでは、対処がまったく違います。進め方の問題なら計画と教材の見直し、環境の問題なら担当変更や塾の変更の検討、進路の迷いなら志望校を調べ直す時間が、それぞれ先に必要な対応です。気持ちを言葉にしないまま我慢を続けると、判断材料がないまま期限だけが近づきます。今の塾に直接言いにくい場合でも、第三者に状況を整理してもらう形で構いません。相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S4 = (
 '<section class="r220-section" id="r220-moshi-fuan"><h2>模試で不安や緊張が強いとき：当日の緊張対策より前に、「終わった後に何をするか」を先に決めておく</h2>'
 '<p>模試のたびに不安や緊張が強くなる場合は、当日の気持ちの持ちようだけで解決しようとせず、模試を「結果を見る行事」から「次に直す場所を1つ見つける行事」へ置き換えてください。事前に決めておくのは3点です。1つ目は、緊張で序盤に手が止まったときに最初に解く問題の種類を決めておくこと。2つ目は、時間配分の目安を問題用紙の端に書くなど、本番と同じ手順を模試で繰り返すこと。3つ目は、結果が返ってきたら合計点の前に科目別の落とし方を確認し、直す項目を1〜2個に絞ることです。不安の多くは「何が起きるか・終わった後に何をするか」が決まっていないことから来るため、手順を固定するほど模試は練習の場に戻ります。模試の使い方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
TARGETS = [
 ("public/study-guides/yaruki-tatenaoshi/index.html", [S1], '<section id="faq">'),
 ("public/study-guides/taicho-suimin-mental/index.html", [S2], '<section id="faq">'),
 ("public/study-guides/juku-yametai/index.html", [S3], '<section id="faq">'),
 ("public/study-guides/mock-exam-review/index.html", [S4], '<section id="faq">'),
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
