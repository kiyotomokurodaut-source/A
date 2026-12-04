"""r103: 共通テスト直前クラスタ相互リンク完成。冪等。
目標KW #39 共通テスト 数学 時間配分 / #38 共通テスト 英語 時間配分 / #44 共通テスト あと1ヶ月 やること
点検で欠落を確認した接続のみ補完する:
- kyotsu-math-time: 他4ページへのリンク全欠落 -> 結論節で4件接続
- kyotsu-zenjitsu-tojitsu: last-week のみ -> math/english/1month への3件追加
- kyotsu-test-last-week: 1month-left 欠落 -> 1件追加
- kyotsu-english-time: math-time 欠落 -> 1件追加（他3件は既存）
各節は H2直下結論文の Answer Island 形式。料金・実績・未検証数値の新規主張なし。
"""
import pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "public"
SECTIONS = {
    "study-guides/kyotsu-math-time": (
        '<section class="r103-section"><h2>数学の時間配分は、直前の残り期間とセットで決める</h2>'
        '<p>数学の時間配分は、大問ごとの上限を決めるだけでなく、本番までの残り期間で演習を何回回すかまで決めると本番で崩れません。</p>'
        '<p>残り期間の全体像は「<a href="/study-guides/kyotsu-1month-left/">共通テストまであと1か月でやること</a>」、'
        '英語との配分バランスは「<a href="/study-guides/kyotsu-english-time/">共通テスト英語の時間配分</a>」、'
        '直前1週間の過ごし方は「<a href="/study-guides/kyotsu-test-last-week/">共通テスト直前1週間の過ごし方</a>」、'
        '前日・当日は「<a href="/study-guides/kyotsu-zenjitsu-tojitsu/">共通テスト前日・当日の過ごし方</a>」で確認してください。'
        '配分が合っているか不安な場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
    ),
    "study-guides/kyotsu-zenjitsu-tojitsu": (
        '<section class="r103-section"><h2>前日・当日の不安は、時間配分の確認で先に潰す</h2>'
        '<p>前日・当日に新しいことを増やすより、科目ごとの時間配分を最終確認しておく方が、当日の失点を減らせます。</p>'
        '<p>英語は「<a href="/study-guides/kyotsu-english-time/">共通テスト英語の時間配分</a>」、'
        '数学は「<a href="/study-guides/kyotsu-math-time/">共通テスト数学の時間配分</a>」で上限時刻を再確認し、'
        '残り期間の優先順位は「<a href="/study-guides/kyotsu-1month-left/">共通テストまであと1か月でやること</a>」に戻って揃えてください。'
        '当日の進め方に不安がある場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
    ),
    "study-guides/kyotsu-english-time": (
        '<section class="r103-section"><h2>英語の時間配分は、数学の上限時刻と並べて決める</h2>'
        '<p>英語だけ速く終えても、数学で時間が足りなければ合計点は伸びません。両科目の上限時刻を並べて決めると当日の配分が安定します。</p>'
        '<p>数学は「<a href="/study-guides/kyotsu-math-time/">共通テスト数学の時間配分</a>」で大問ごとの上限を決め、'
        '英語の配分と並べて最終確認してください。'
        '配分の組み立てに不安がある場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
    ),
    "study-guides/kyotsu-test-last-week": (
        '<section class="r103-section"><h2>直前1週間の前に、あと1か月の優先順位へ戻る</h2>'
        '<p>直前1週間は新しい範囲を広げず、あと1か月で決めた優先順位のうち「本番で使う形」だけを残す期間です。</p>'
        '<p>優先順位の決め方は「<a href="/study-guides/kyotsu-1month-left/">共通テストまであと1か月でやること</a>」で確認し、'
        'そこから外れる演習は直前1週間では増やさないでください。'
        '残し方に迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
    ),
}
for rel, html in SECTIONS.items():
    f = P / rel / "index.html"
    if not f.exists():
        print("missing", rel); continue
    s = f.read_text()
    if "r103-section" in s:
        print("skip (already)", rel); continue
    i = s.find('<section id="faq"')
    if i < 0:
        print("no anchor", rel); continue
    f.write_text(s[:i] + html + s[i:])
    print("added r103 section", rel)
