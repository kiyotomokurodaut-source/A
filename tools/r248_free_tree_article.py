#!/usr/bin/env python3
"""r248: (1) 無料教材ツリー（外部ページ）への導線を /materials/ と
/materials/roadmap/ に追加、(2) 新規記事 /study-guides/kyotsu-mark-sheet/ を
r243 と同じ手順（kyotsu-2027-last-month-subjects を雛形に生成）で追加、
(3) 孤立ページ対策として kyotsu-math-time / kyotsu-zenjitsu-tojitsu の
関連ガイドから内部リンクを追加する。いずれも冪等。

使う事実はサイト掲載済みの検証済み事項のみ：本試験 2027年1月16日（土）・
17日（日）。教材ツリーの件数 584 件は本日公開された当該ページの掲載数。
未検証の統計・効果・実績は書かない。"""
import pathlib, re, urllib.parse
ROOT = pathlib.Path(__file__).resolve().parent.parent
TREE_URL = "https://kuroda-free-tree.kghf5vw5p5.chatgpt.site/"

# ============================================================
# 1. /materials/ ハブへ専用節を追加
# ============================================================
p = ROOT / "public/materials/index.html"
h = p.read_text(encoding="utf-8")
if 'id="r248-free-tree-link"' not in h:
    anchor = '<section class="r226-section" id="r229-roadmap-link">'
    i = h.index(anchor)
    j = h.index('</section>', i) + len('</section>')
    section = ('<section class="r226-section" id="r248-free-tree-link">'
               '<h2>無料教材ツリー：584件の無料教材を教科・レベル別に探す</h2>'
               '<p>黒田塾の無料教材584件を、教科とレベル（復習・基礎・標準・発展・試験別）から探せる一覧ページも公開しています。'
               '中学の学び直しから共通テスト対策、二次試験の記述演習まで、教材はPDFで受け取れます。'
               'どの教材をどの順番で使うかは、上の<a href="/materials/roadmap/">無料教材ロードマップ</a>とあわせて確認してください。'
               f'<a href="{TREE_URL}" target="_blank" rel="noopener">無料教材ツリーを見る ↗</a></p></section>')
    h = h[:j] + section + h[j:]
    p.write_text(h, encoding="utf-8")
    print("materials: section added")
else:
    print("materials: already present, skipped")

# ============================================================
# 2. /materials/roadmap/ の「迷ったら」にツリーへのリンクを追加
# ============================================================
p = ROOT / "public/materials/roadmap/index.html"
h = p.read_text(encoding="utf-8")
if TREE_URL not in h:
    anchor = '<p>公式LINE：<a href="https://lin.ee/ZMVkeM9" target="_blank" rel="noopener">友だち追加はこちら</a>（アカウント @670gzfpd）</p></section>'
    assert anchor in h, "roadmap anchor not found"
    add = ('<p>公式LINE：<a href="https://lin.ee/ZMVkeM9" target="_blank" rel="noopener">友だち追加はこちら</a>（アカウント @670gzfpd）</p>'
           f'<p>教材を教科・レベルから直接探したい場合は、<a href="{TREE_URL}" target="_blank" rel="noopener">無料教材ツリー</a>で584件の無料教材を一覧できます。使う順番に迷う場合は、このロードマップのルートA〜Cに戻って確認してください。</p></section>')
    h = h.replace(anchor, add, 1)
    p.write_text(h, encoding="utf-8")
    print("roadmap: link added")
else:
    print("roadmap: already present, skipped")

# ============================================================
# 3. 新規記事 kyotsu-mark-sheet（r243_new_article.py と同じ型）
# ============================================================
TPL = ROOT / "public/study-guides/kyotsu-2027-last-month-subjects/index.html"
OUTDIR = ROOT / "public/study-guides/kyotsu-mark-sheet"
OLD_SLUG = "kyotsu-2027-last-month-subjects"
NEW_SLUG = "kyotsu-mark-sheet"
OLD_TITLE = "共通テスト2027まで残り1か月｜科目別の直前対策と優先順位｜黒田塾"
NEW_TITLE = "共通テストのマークミスを防ぐ｜塗り方・確認のタイミング・ずれたときの対処｜黒田塾"
OLD_DESC = "2027年1月16日・17日の共通テストまで残り1か月。確定している日程・時間割と2026年度の平均点から、科目別の優先順位と残り4週間の組み立て方を整理します。"
NEW_DESC = "共通テストのマークシートで起きる「ずらし」「塗り残し」「二重マーク」を防ぐために、塗る順番の決め方、大問ごとの番号照合、終了前の確認の進め方と、ずれていることに気づいたときの直し方を整理します。"
OLD_SHORT = "共通テスト2027まで残り1か月・科目別の直前対策"
NEW_SHORT = "共通テストのマークミス対策"
OLD_CRUMB = "共通テスト2027・残り1か月の科目別対策"
OLD_KW = "共通テスト 2027 直前, 共通テスト あと1ヶ月, 共通テスト 2027 日程, 共通テスト 科目別 対策"
NEW_KW = "共通テスト マークミス, 共通テスト マークシート ずれる, 共通テスト マーク 塗り方, 共通テスト 見直し"

html = TPL.read_text(encoding="utf-8")

def rep(old, new, min_count=1):
    global html
    c = html.count(old)
    assert c >= min_count, f"not found ({c}): {old[:60]}"
    html = html.replace(old, new)
    print(f"  replaced x{c}: {old[:40]}")

m = re.search(r'<div class="summary-box d118-trust">.*?</ul></div>', html, re.S)
assert m, "trust box not found"
TRUST = m.group(0)

rep(OLD_SLUG, NEW_SLUG, 5)
rep(OLD_TITLE, NEW_TITLE, 3)
rep(OLD_DESC, NEW_DESC, 3)
rep("2026-12-12", "2026-12-13", 2)
rep(OLD_CRUMB, NEW_SHORT, 1)
rep(OLD_SHORT, NEW_SHORT, 2)
rep(urllib.parse.quote(OLD_SHORT), urllib.parse.quote(NEW_SHORT), 1)
rep(OLD_KW, NEW_KW, 1)

FAQ_PAIRS = [
 ("残り1か月で、新しい参考書や問題集を買うべきですか？",
  "マークは1問ごとに塗るのと、大問ごとにまとめて塗るのと、どちらがよいですか？"),
 ("原則として買いません。この時期の新しい教材は、解き直しの時間を奪うだけです。例外は、選択科目（数学Ⅱ・B・Cの選択3項目など）で演習量そのものが不足している場合だけで、その場合も薄い問題集を1冊に絞ってください。",
  "どちらにも長所と短所があります。1問ごとに塗る方法は、ずれに気づきやすい反面、解くリズムが切り替わりやすくなります。大問ごとにまとめて塗る方法は効率がよい反面、ずれると影響する範囲が広がります。どちらを選んでも、「大問の区切りで、問題番号と解答欄の番号を照合する」ことを必ずセットにしてください。本番で初めて試すのではなく、過去問演習の段階で自分の型を固定しておくことが大切です。"),
 ("科目の優先順位は、苦手な順ですか？得意な順ですか？",
  "試験中にマークのずれに気づいたら、どう直せばよいですか？"),
 ("どちらでもありません。「志望校での配点×あと1か月で動かせる幅」で決めます。苦手でも配点が小さく、伸び幅が読みにくい科目は後回しです。逆に、得意科目でも配点が大きければ、取りこぼし防止のために時間を割く価値があります。",
  "まず、ずれが始まった位置を特定します。最後に照合した大問の区切りまで戻り、そこから先を1問ずつ確認してください。特定できた範囲だけを消して塗り直し、残りの問題は正確に続けます。全体を消して塗り直すと時間が足りなくなるため、直す範囲を絞ることが先です。解答用紙を破損・汚損した場合は、自分で判断せず、試験場の係員に申し出てください。"),
 ("共通テストが終わった後の切り替えは、いつから考えますか？",
  "マークシートの練習は、直前期に何をすればよいですか？"),
 ("自己採点が終わった日からです。国公立の二次試験・私立の一般選抜は共通テスト直後から始まります。直前期に二次の過去問へ大きく時間を使う必要はありませんが、出願先と日程だけは共通テスト前に確定しておいてください。",
  "新しい問題を増やす必要はありません。解いたことのある過去問や模試の演習で、本番と同じ手順（塗る順番・大問ごとの照合・終了前の確認）を通しで再現してください。手順が体に入っていれば、本番の緊張の中でも同じ動きができます。"),
]
for old, new in FAQ_PAIRS:
    rep(old, new, 2)

BODY = f'''<h1>共通テストのマークミスを防ぐ：塗り方・確認のタイミング・ずれたときの直し方</h1>
<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="2026-12-13">2026年12月13日</time> ｜ 更新日：<time datetime="2026-12-13">2026年12月13日</time></p>
<p class="intro">2027年度（令和9年度）の大学入学共通テスト本試験は、2027年1月16日（土）・17日（日）です。共通テストはマークシート方式のため、解く力とは別のところで点が動きます。問題は解けているのに、塗る位置が1つずれただけで、その先が連鎖して崩れることがあります。この記事では、マークミスの種類ごとに原因を分け、塗る順番の決め方、確認のタイミング、ずれていることに気づいたときの直し方を整理します。対策の中心は「本番で気をつける」ではなく、「手順を先に固定して、演習で再現しておく」ことです。</p><div class="summary-box"><strong>この記事の要点</strong><ul><li>マークミスは「ずらし」「塗り残し・薄い塗り」「二重マーク・消し残り」の3種類で、原因と対策が違う</li><li>塗る順番（1問ごと／大問ごと）はどちらでもよいが、大問の区切りで問題番号と解答欄の番号を照合することを必ずセットにする</li><li>確認のタイミングは「大問が終わるたび」と「終了前」に固定し、終了前の確認時間は時間配分の中に先に入れておく</li><li>ずれていることに気づいたら、直す範囲を「ずれ始めた位置から先」に絞る。全体を消して塗り直さない</li></ul></div>
<nav aria-label="この記事の目次" class="toc"><strong>この記事で分かること</strong><ol><li><a href="#sec-1">マークミスは3種類に分ける：ずらし・塗り残し・二重マーク</a></li><li><a href="#sec-2">塗る順番の型を決める：1問ごとと大問ごと、どちらにも照合をセットに</a></li><li><a href="#sec-3">確認のタイミングを固定する：大問の区切りと終了前</a></li><li><a href="#sec-4">ずれていることに気づいたときの直し方</a></li><li><a href="#sec-5">練習で再現する：演習と模試で本番の手順を通す</a></li></ol></nav>
<section id="sec-1">{TRUST}<h2>マークミスは3種類に分ける：ずらし・塗り残し・二重マーク</h2><p>「マークミス」とひとまとめにすると対策がぼやけます。実際には次の3種類があり、起きる場面も防ぎ方も異なります。</p><ol><li>ずらし：解いた問題の番号と、塗った解答欄の番号がずれる。1問飛ばした・見直しで戻ったときに起きやすく、気づかないとその先が連鎖して崩れる</li><li>塗り残し・薄い塗り：後で戻るつもりで空けておいた欄を塗り忘れる、薄く塗って読み取られにくくなる</li><li>二重マーク・消し残り：答えを変えたときに前のマークを消し切れず、2つ塗った状態になる</li></ol><p>このうち最も被害が大きいのは「ずらし」です。1問の失点で済まず、区切りに気づくまでの範囲全体に広がります。逆に言えば、ずらしを早期に検出できる仕組み（大問ごとの照合）を入れるだけで、マークミスの大半のリスクは下げられます。残りの2種類は、終了前の確認で拾う設計にします。</p></section>
<section id="sec-2"><h2>塗る順番の型を決める：1問ごとと大問ごと、どちらにも照合をセットに</h2><p>塗る順番には大きく2つの型があります。どちらが正解ということはなく、自分が演習で再現し続けられる型を選ぶことが先です。</p><ul><li>1問ごとに塗る型：解いた直後にその場で塗る。ずれが起きても1問単位で収まりやすい反面、解くことと塗ることの切り替えが多くなり、思考のリズムが切れやすい</li><li>大問ごとにまとめて塗る型：大問を解き終えてから、その大問の分をまとめて塗る。効率がよく、解く流れを保ちやすい反面、途中で1問飛ばすと範囲全体がずれやすい</li></ul><p>どちらの型でも共通して必要なのが、「大問の区切りで、問題冊子の最後の問題番号と、解答欄の最後に塗った番号が一致しているかを確認する」ことです。この照合を型の一部として固定すれば、ずらしは次の大問に持ち越されません。飛ばした問題がある場合は、その欄を空けたままにせず、問題冊子側にも印を付けて、戻る場所が分かるようにしておきます。</p></section>
<section id="sec-3"><h2>確認のタイミングを固定する：大問の区切りと終了前</h2><p>確認は「時間が余ったらやる」では間に合いません。タイミングを先に2つ固定します。</p><ul><li>大問が終わるたび：問題番号と解答欄の番号の照合（ずらしの検出）。あわせて、空けておいた欄が何問あるかを数える</li><li>終了前：塗り残し・薄い塗り・二重マークの確認。答えを変えた問題は、前のマークが消し切れているかを重点的に見る</li></ul><p>終了前の確認には時間が必要です。その時間を「余ったら使う」のではなく、科目ごとの時間配分の中に最初から組み込んでください。科目別の上限時刻の決め方は、<a href="/study-guides/kyotsu-math-time/">共通テスト数学の時間配分</a>で扱っている「大問ごとに上限時間を先に決める」考え方が、他科目でもそのまま使えます。当日の全体の動き（科目ごとに区切り、前の科目を引きずらない進め方）は、<a href="/study-guides/kyotsu-zenjitsu-tojitsu/">共通テスト前日・当日の過ごし方</a>にまとめています。</p></section>
<section id="sec-4"><h2>ずれていることに気づいたときの直し方</h2><p>試験中にずれに気づくと、焦って全体を消して塗り直したくなります。しかし、残り時間の中で全体を直すのは現実的ではありません。直し方は次の順番で進めます。</p><ol><li>ずれ始めた位置を特定する：最後に照合した大問の区切りまで戻り、そこから先を1問ずつ、問題冊子の答えと解答欄を見比べる</li><li>直す範囲を絞る：ずれが始まった位置から、気づいた位置までの範囲だけを消して塗り直す。それより前は触らない</li><li>残りの問題は正確に続ける：直し終えたら、残りの大問はいつも通りの型（区切りでの照合つき）に戻る</li></ol><p>なお、解答用紙を破ってしまった・汚してしまったといった場合は、自分で判断せず、試験場の係員に申し出てください。記入方法やトラブル時の扱いは、大学入試センターの受験上の注意でも案内されています。</p></section>
<section id="sec-5"><h2>練習で再現する：演習と模試で本番の手順を通す</h2><p>マークの手順は、本番の緊張の中では「意識して気をつける」だけでは保てません。演習の段階で体に入れておくことが対策になります。</p><ul><li>過去問演習では、解く練習と分離せず、本番と同じ型（塗る順番・大問ごとの照合・終了前の確認）で通す</li><li>模試の振り返りでは、得点だけでなく「照合をしたか」「終了前の確認時間が取れたか」も確認項目に入れる</li><li>直前期は新しい手順を試さない。型を変えるなら、本番までに演習で複数回再現してからにする</li></ul><p>過去問の使い方そのものは、<a href="/study-guides/kyotsu-kakomon/">共通テスト過去問の使い方</a>にまとめています。マークの手順は、その演習1回ごとに上乗せする確認作業として組み込んでください。</p><p>参考：記入方法・受験上の注意は、大学入試センターの令和9年度の案内で確認してください。</p></section>
'''
start = html.index("<h1>")
end = html.index("<!-- r28:anx:start -->")
html = html[:start] + BODY + html[end:]

m = re.search(r'(<section id="kuroda-way">.*?<p>)「[^」]*」', html, re.S)
assert m, "kuroda-way intro not found"
html = html[:m.start()] + m.group(1) + f"「{NEW_SHORT}」" + html[m.end():]

NEW_REL = '''<ul class="r31-related-list">
<li><a href="/study-guides/kyotsu-math-time/">共通テスト数学の時間配分</a><span class="r31-theme">（共通テスト）</span></li><li><a href="/study-guides/kyotsu-zenjitsu-tojitsu/">共通テスト前日・当日の過ごし方</a><span class="r31-theme">（共通テスト）</span></li><li><a href="/study-guides/kyotsu-kakomon/">共通テスト過去問の使い方</a><span class="r31-theme">（共通テスト）</span></li><li><a href="/study-guides/kyotsu-test-last-week/">共通テスト直前1週間の過ごし方：最終確認リスト</a><span class="r31-theme">（共通テスト）</span></li>
</ul>'''
html, n = re.subn(r'<ul class="r31-related-list">.*?</ul>', NEW_REL, html, count=1, flags=re.S)
assert n == 1, "r31 list not replaced"

NEW_NAV = '''<nav class="jump-links"><a href="/study-guides/kyotsu-math-time/">共通テスト数学の時間配分</a><a href="/study-guides/kyotsu-zenjitsu-tojitsu/">共通テスト前日・当日の過ごし方</a><a href="/study-guides/kyotsu-kakomon/">共通テスト過去問の使い方</a><a href="/study-guides/kyotsu-test-last-week/">共通テスト直前1週間の過ごし方</a><a href="/specialty/kyotsu-test/">共通テスト専門対策（科目別の得点設計）</a></nav>'''
m = re.search(r'(<section id="related-specialty">.*?)<nav class="jump-links">.*?</nav>', html, re.S)
assert m, "related-specialty nav not found"
html = html[:m.start()] + m.group(1) + NEW_NAV + html[m.end():]

rep("<h2>残り1か月の優先順位を、科目ごとの数字で決める</h2>",
    "<h2>マークの手順と時間配分を、自分の科目で確かめる</h2>", 1)
rep("<p>残り1か月の優先順位は、志望校の配点と現在の得点分布が分かれば、科目ごとに数字で決められます。黒田塾の無料相談（45分）では、模試や過去問の答案をもとに、科目ごとの目標点と「やめる作業」を一緒に整理します。返信は原則24時間以内で、無理な勧誘はしません。</p>",
    "<p>マークミス対策は、科目ごとの時間配分とセットで決まります。黒田塾の無料相談（45分）では、模試や過去問の演習記録をもとに、塗る順番・照合のタイミング・終了前の確認時間を一緒に整理します。返信は原則24時間以内で、無理な勧誘はしません。</p>", 1)

m = re.search(r'<nav aria-label="関連ページ" class="jump-links">.*?</nav>', html, re.S)
assert m, "bottom nav not found"
NEW_BOTTOM = ('<nav aria-label="関連ページ" class="jump-links"><a href="/study-guides/">学習ガイド一覧</a>'
 '<a href="/study-guides/kyotsu-math-time/">共通テスト数学の時間配分</a>'
 '<a href="/study-guides/kyotsu-zenjitsu-tojitsu/">共通テスト前日・当日の過ごし方</a>'
 '<a href="/study-guides/kyotsu-kakomon/">共通テスト過去問の使い方</a>'
 '<a href="/study-guides/kyotsu-test-last-week/">共通テスト直前1週間の過ごし方</a>'
 '<a href="/specialty/kyotsu-test/">共通テスト専門対策（科目別の得点設計）</a><a href="/pricing/">料金・プラン</a></nav>')
html = html[:m.start()] + NEW_BOTTOM + html[m.end():]

OUTDIR.mkdir(parents=True, exist_ok=True)
(OUTDIR / "index.html").write_text(html, encoding="utf-8")
print("written:", OUTDIR / "index.html", len(html))

# ============================================================
# 4. 孤立ページ対策：関連ガイド2ページから内部リンクを追加
# ============================================================
ITEM = ('<li><a href="/study-guides/kyotsu-mark-sheet/">共通テストのマークミスを防ぐ（塗り方・確認・ずれたときの対処）</a>'
        '<span class="r31-theme">（共通テスト）</span></li>')
for slug in ["kyotsu-math-time", "kyotsu-zenjitsu-tojitsu"]:
    p = ROOT / f"public/study-guides/{slug}/index.html"
    h = p.read_text(encoding="utf-8")
    if "/study-guides/kyotsu-mark-sheet/" in h:
        print(f"{slug}: link already present, skipped")
        continue
    h2, n = re.subn(r'(<ul class="r31-related-list">)', r'\1' + ITEM, h, count=1)
    assert n == 1, f"r31 list not found in {slug}"
    p.write_text(h2, encoding="utf-8")
    print(f"{slug}: internal link added")
