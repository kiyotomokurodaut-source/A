"""r104: 東大クラスタ相互リンク完成。冪等。
目標KW #37 東大英語 時間配分（実測7.5位・最優先） / #42 東大 リスニング 対策
点検で欠落を確認した接続のみ補完し、7ページ相互リンクを全接続にする。
各節は H2直下結論文の Answer Island 形式。料金・実績・未検証数値の新規主張なし。
"""
import pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "public"
EA = '<a href="/study-guides/todai-english-time-allocation/">東大英語の時間配分</a>'
LI = '<a href="/study-guides/todai-listening/">東大リスニング対策</a>'
MR = '<a href="/study-guides/todai-math-review/">東大数学の見直し方</a>'
KO = '<a href="/specialty/todai-kokugo/">東大文系×国語対策</a>'
ES = '<a href="/study-guides/todai-english-strategy/">東大英語の対策戦略</a>'
SP = '<a href="/study-guides/todai-study-plan/">東大受験の勉強計画</a>'
TAIL = '進め方に不安がある場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
SECTIONS = {
    "study-guides/todai-english-time-allocation": (
        '<section class="r104-section"><h2>英語の時間配分は、数学と国語の見直し時間まで含めて決める</h2>'
        '<p>東大英語の時間配分は英語単独で決めず、数学・国語で確保する見直し時間と並べて決めると、全体の失点が減ります。</p>'
        f'<p>数学は「{MR}」、国語は「{KO}」で見直しの置き方を確認し、英語の上限時刻と合わせて最終調整してください。{TAIL}'
    ),
    "study-guides/todai-listening": (
        '<section class="r104-section"><h2>リスニング対策は、数学・国語・全体計画と切り離さない</h2>'
        '<p>リスニングは英語内部の配点対策にとどめず、他科目の見直し時間と全体計画の中に置くと、直前期でも崩れません。</p>'
        f'<p>数学は「{MR}」、国語は「{KO}」、全体の配分は「{SP}」で確認し、リスニングの練習枠を固定してください。{TAIL}'
    ),
    "study-guides/todai-math-review": (
        '<section class="r104-section"><h2>数学の見直しは、英語と国語の時間配分とセットで決める</h2>'
        '<p>数学の見直し時間を先に固定すると、英語と国語の上限時刻も決めやすくなり、科目間の取り合いがなくなります。</p>'
        f'<p>英語は「{EA}」と「{LI}」と「{ES}」、国語は「{KO}」で配分を確認し、見直し時間を含めた全体像を揃えてください。{TAIL}'
    ),
    "specialty/todai-kokugo": (
        '<section class="r104-section"><h2>国語対策は、英語・数学の配分と全体計画に接続する</h2>'
        '<p>東大文系の国語は記述の型だけで決まらず、英語・数学に残す時間との兼ね合いで得点の安定度が変わります。</p>'
        f'<p>英語は「{EA}」と「{LI}」と「{ES}」、数学は「{MR}」、全体計画は「{SP}」で確認し、国語に充てる時間を先に決めてください。{TAIL}'
    ),
    "specialty/todai-bunkei": (
        '<section class="r104-section"><h2>東大文系対策は、英語の配分と全体計画から逆算する</h2>'
        '<p>東大文系は科目ごとの対策を積む前に、英語の時間配分と年間の勉強計画を先に固定すると、直前期の迷いが減ります。</p>'
        f'<p>英語は「{EA}」と「{LI}」、計画は「{SP}」で確認し、文系全体の配分を揃えてください。{TAIL}'
    ),
    "study-guides/todai-english-strategy": (
        '<section class="r104-section"><h2>英語戦略は、数学と国語の対策に接続して完成する</h2>'
        '<p>英語の戦略だけを磨いても、数学と国語の見直し・記述対策が遅れれば文系全体の合計点は安定しません。</p>'
        f'<p>数学は「{MR}」、国語は「{KO}」で対策の置き方を確認し、英語戦略と並べて進めてください。{TAIL}'
    ),
    "study-guides/todai-study-plan": (
        '<section class="r104-section"><h2>勉強計画には、リスニングと国語の枠を最初から入れる</h2>'
        '<p>後回しにされやすいリスニングと国語の枠を計画の最初に入れておくと、直前期に新しい対策を積み増さずに済みます。</p>'
        f'<p>リスニングは「{LI}」、国語は「{KO}」で進め方を確認し、週の計画に固定枠として入れてください。{TAIL}'
    ),
}
for rel, html in SECTIONS.items():
    f = P / rel / "index.html"
    if not f.exists():
        print("missing", rel); continue
    s = f.read_text()
    if "r104-section" in s:
        print("skip (already)", rel); continue
    i = s.find('<section id="faq"')
    if i < 0:
        print("no anchor", rel); continue
    f.write_text(s[:i] + html + s[i:])
    print("added r104 section", rel)
