#!/usr/bin/env python3
"""r243: 新規記事 /study-guides/kyotsu-taicho-furyo/ を、直近の同型記事
（kyotsu-2027-last-month-subjects）を雛形に生成する。
使う事実はサイト掲載済みの検証済み事項のみ：本試験 2027年1月16日（土）・17日（日）、
追試験・再試験 1月23日（土）・24日（日）、Web出願、詳細は大学入試センター令和9年度案内。
料金は /pricing/ 正本（面談のみ月額24,000円〜・税込）どおり。"""
import pathlib, re, urllib.parse, json
ROOT = pathlib.Path(__file__).resolve().parent.parent
TPL = ROOT / "public/study-guides/kyotsu-2027-last-month-subjects/index.html"
OUTDIR = ROOT / "public/study-guides/kyotsu-taicho-furyo"
OLD_SLUG = "kyotsu-2027-last-month-subjects"
NEW_SLUG = "kyotsu-taicho-furyo"
OLD_TITLE = "共通テスト2027まで残り1か月｜科目別の直前対策と優先順位｜黒田塾"
NEW_TITLE = "共通テスト直前に体調を崩したら｜追試験の仕組みと無理をしない判断｜黒田塾"
OLD_DESC = "2027年1月16日・17日の共通テストまで残り1か月。確定している日程・時間割と2026年度の平均点から、科目別の優先順位と残り4週間の組み立て方を整理します。"
NEW_DESC = "共通テスト本番（2027年1月16日・17日）直前に体調を崩したときの判断の進め方と、追試験・再試験（1月23日・24日）の仕組み、回復までの勉強の切り替え方を整理します。"
OLD_SHORT = "共通テスト2027まで残り1か月・科目別の直前対策"
NEW_SHORT = "共通テスト直前の体調不良と追試験"
OLD_CRUMB = "共通テスト2027・残り1か月の科目別対策"
OLD_KW = "共通テスト 2027 直前, 共通テスト あと1ヶ月, 共通テスト 2027 日程, 共通テスト 科目別 対策"
NEW_KW = "共通テスト 体調不良, 共通テスト 追試験, 共通テスト 風邪 欠席, 共通テスト 直前 体調"

html = TPL.read_text(encoding="utf-8")

def rep(old, new, min_count=1):
    global html
    c = html.count(old)
    assert c >= min_count, f"not found ({c}): {old[:60]}"
    html = html.replace(old, new)

# --- trust box を雛形から抽出して新本文に再利用 ---
m = re.search(r'<div class="summary-box d118-trust">.*?</ul></div>', html, re.S)
assert m, "trust box not found"
TRUST = m.group(0)

# --- 全体置換 ---
rep(OLD_SLUG, NEW_SLUG, 5)
rep(OLD_TITLE, NEW_TITLE, 3)
rep(OLD_DESC, NEW_DESC, 3)
rep("2026-12-12", "2026-12-13", 3)
rep(OLD_CRUMB, NEW_SHORT, 2)
rep(OLD_SHORT, NEW_SHORT, 2)
rep(urllib.parse.quote(OLD_SHORT), urllib.parse.quote(NEW_SHORT), 1)
rep(OLD_KW, NEW_KW, 1)

# --- FAQ（JSON-LDと可視セクションで同一文字列を両方置換）---
FAQ_PAIRS = [
 ("残り1か月で、新しい参考書や問題集を買うべきですか？",
  "共通テスト直前に熱が出たら、無理をしてでも受けるべきですか？"),
 ("原則として買いません。この時期の新しい教材は、解き直しの時間を奪うだけです。例外は、選択科目（数学Ⅱ・B・Cの選択3項目など）で演習量そのものが不足している場合だけで、その場合も薄い問題集を1冊に絞ってください。",
  "まず医療機関に相談し、医師の判断を仰いでください。共通テストには追試験・再試験（2027年1月23日・24日）が用意されているため、「本試験しか受けられない」と思い込んで無理を重ねる必要はありません。受診と並行して、手続きの詳細を大学入試センターの令和9年度の案内で確認し、必要なら学校にも早めに相談してください。"),
 ("科目の優先順位は、苦手な順ですか？得意な順ですか？",
  "追試験・再試験を受けると、不利になりますか？"),
 ("どちらでもありません。「志望校での配点×あと1か月で動かせる幅」で決めます。苦手でも配点が小さく、伸び幅が読みにくい科目は後回しです。逆に、得意科目でも配点が大きければ、取りこぼし防止のために時間を割く価値があります。",
  "追試験・再試験は大学入試センターが用意している正式な制度です。ただし、出願先の大学が追試験の成績をどう扱うかは大学ごとに異なるため、志望校の募集要項で必ず確認してください。本試験を受けるか追試験に切り替えるかは、その確認と体調の回復見込みをあわせて判断します。"),
 ("共通テストが終わった後の切り替えは、いつから考えますか？",
  "体調を崩して数日勉強できなかった分は、どう取り戻しますか？"),
 ("自己採点が終わった日からです。国公立の二次試験・私立の一般選抜は共通テスト直後から始まります。直前期に二次の過去問へ大きく時間を使う必要はありませんが、出願先と日程だけは共通テスト前に確定しておいてください。",
  "取り戻そうとして詰め込むのは逆効果です。回復後は新しい問題に手を広げず、解いたことのある問題の解き直しと、科目ごとの解く順番・時間配分の確認に絞ってください。残り日数から逆算して「やること」を減らす方が、本番の得点は安定します。"),
]
for old, new in FAQ_PAIRS:
    rep(old, new, 2)

# --- 本文（h1〜sec-5末尾）を差し替え ---
BODY = f'''<h1>共通テスト直前に体調を崩したら：受ける・休むの判断と、追試験までの進め方</h1>
<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="2026-12-13">2026年12月13日</time> ｜ 更新日：<time datetime="2026-12-13">2026年12月13日</time></p>
<p class="intro">2027年度（令和9年度）の大学入学共通テスト本試験は、2027年1月16日（土）・17日（日）です。直前の時期に熱や体調不良が出ると、「無理をしてでも受けるべきか」で迷い、焦って勉強を詰め込みがちです。この記事では、判断を分ける順番と、追試験・再試験（1月23日・24日）の仕組み、回復までの勉強の切り替え方を整理します。体調の判断そのものは医療機関に相談してください。この記事は、その相談と並行して「受験の進め方」を決めるための材料です。</p><div class="summary-box"><strong>この記事の要点</strong><ul><li>本試験は2027年1月16日（土）・17日（日）。追試験・再試験は1月23日（土）・24日（日）で、本試験の1週間後に用意されている</li><li>判断の順番は「受診して回復の見込みを聞く」→「追試験の手続きと志望校の扱いを確認する」→「受ける・切り替えるを決める」</li><li>休んだ日数を取り戻そうと詰め込まない。回復後は解き直しと確認に絞り、「やること」を減らす方が得点は安定する</li><li>どちらの場合も、勉強は新しい範囲ではなく、これまで解いた問題の確認が中心になる</li></ul></div>
<nav aria-label="この記事の目次" class="toc"><strong>この記事で分かること</strong><ol><li><a href="#sec-1">判断を分ける順番：回復の見込み・手続き・志望校の扱い</a></li><li><a href="#sec-2">追試験・再試験の仕組み（2027年度）</a></li><li><a href="#sec-3">本試験を受ける場合：当日までの整え方</a></li><li><a href="#sec-4">追試験に切り替える場合：1週間の使い方</a></li><li><a href="#sec-5">参考（一次情報・出典）</a></li></ol></nav>
<section id="sec-1">{TRUST}<h2>判断を分ける順番：回復の見込み・手続き・志望校の扱い</h2><p>体調を崩した直後は、「受けるか休むか」をその場で決めようとして焦りがちです。判断は次の3つに分けると進められます。</p><ol><li>回復の見込み：まず医療機関を受診し、本試験までの日数でどの程度回復しそうかを医師に聞く。自己判断で「熱が下がったから大丈夫」と決めない</li><li>手続きの確認：追試験・再試験の対象や手続きを、大学入試センターの令和9年度の案内で確認する。必要なら学校にも早めに相談する</li><li>志望校の扱いの確認：出願先の大学が追試験の成績をどう扱うかを、募集要項で確認する</li></ol><p>この3つがそろってから「本試験を受ける」「追試験に切り替える」を決めると、決めた後に迷い直すことが減ります。逆に、体調が悪いまま情報収集を一人で抱えると、判断も回復も遅れます。手続きの確認は、保護者や学校に分担してもらって構いません。</p></section>
<section id="sec-2"><h2>追試験・再試験の仕組み（2027年度）</h2><p>2027年度の大学入学共通テストは、本試験が2027年1月16日（土）・17日（日）、追試験・再試験が1月23日（土）・24日（日）に実施されます。追試験・再試験は、病気などで本試験を受けられなかった場合などに用意されている正式な制度です。出願はWeb出願で、日程・時間割や手続きの詳細は大学入試センターの令和9年度の案内で確認してください。</p><p>大切なのは、「本試験を受けられなければ終わり」ではないことです。追試験までは本試験の1週間後まで時間があり、その分、回復を優先する判断が取りやすくなります。一方で、追試験の成績の扱いは大学ごとに異なるため、志望校の募集要項の確認は欠かせません。本試験の日程と時間割の全体像は、<a href="/study-guides/kyotsu-2027-yoso/">共通テスト2027の難易度予想</a>にまとめています。</p></section>
<section id="sec-3"><h2>本試験を受ける場合：当日までの整え方</h2><p>医師の判断で本試験を受けられる見込みが立った場合は、当日までの過ごし方を「回復を妨げない範囲」に組み替えます。</p><ul><li>勉強は確認だけに絞る：新しい問題集や新しい範囲は開かず、解いたことのある問題の解き直しと、科目ごとの解く順番・時間配分の確認だけにする</li><li>睡眠と食事は「いつも通り」を最優先にする：回復途中で夜更かしの追い込みをすると、当日に崩れます</li><li>当日の動きを先に固定する：持ち物・会場・移動経路は前日までに用意し、当日は判断することを減らす。前日・当日の進め方は<a href="/study-guides/kyotsu-zenjitsu-tojitsu/">共通テスト前日・当日の過ごし方</a>にまとめています</li></ul><p>体調管理の土台（睡眠リズムの整え方や、直前期に変えてはいけないこと）は、<a href="/study-guides/taicho-suimin-mental/">受験期の体調管理・睡眠・本番メンタル</a>で扱っています。</p></section>
<section id="sec-4"><h2>追試験に切り替える場合：1週間の使い方</h2><p>追試験に切り替えると決めたら、本試験までの日数は「回復に使う期間」と割り切ります。焦って本試験組と同じ演習量をこなそうとしないでください。</p><ul><li>回復するまでは勉強量を落とす：無理に机に向かうより、睡眠を確保する方が追試験当日の得点に効きます</li><li>回復後は解き直し中心に戻す：新しい範囲ではなく、間違えた問題の解き直しと、科目ごとの上限時刻の確認に絞る</li><li>通し演習は回復後に1回だけ：本番の2日間の時間割どおりに解く予行は、体調が戻ってから1回で十分です</li><li>直前1週間の組み立ては本試験組と同じ型でよい：<a href="/study-guides/kyotsu-test-last-week/">共通テスト直前1週間の過ごし方</a>の最終確認リストを、追試験の日程に読み替えて使ってください</li></ul><p>「1週間遅れる」ことは、回復に使えば不利とは限りません。体調が戻った状態で受けられる分、本試験を無理に受けて崩れるより、得点が安定するケースもあります。</p></section>
<section id="sec-5"><h2>参考（一次情報・出典）</h2><p>日程と制度は、次の公表資料で確認できます。</p><ul><li>大学入試センター「令和9年度大学入学者選抜に係る大学入学共通テスト実施要項」（日程・追試験・再試験）</li><li>各大学の募集要項（追試験の成績の扱い）</li></ul></section>
'''
start = html.index("<h1>")
end = html.index("<!-- r28:anx:start -->")
html = html[:start] + BODY + html[end:]

# --- kuroda-way の導入文を差し替え ---
rep("で迷っている場合、黒田塾では次の3段階で進めます。",
    "で迷っている場合、黒田塾では次の3段階で進めます。", 1)
m = re.search(r'(<section id="kuroda-way">.*?<p>)「[^」]*」', html, re.S)
assert m, "kuroda-way intro not found"
html = html[:m.start()] + m.group(1) + f"「{NEW_SHORT}」" + html[m.end():]

# --- 関連ガイド（r31）差し替え ---
NEW_REL = '''<ul class="r31-related-list">
<li><a href="/study-guides/kyotsu-test-last-week/">共通テスト直前1週間の過ごし方：最終確認リスト</a><span class="r31-theme">（共通テスト）</span></li><li><a href="/study-guides/kyotsu-zenjitsu-tojitsu/">共通テスト前日・当日の過ごし方</a><span class="r31-theme">（共通テスト）</span></li><li><a href="/study-guides/taicho-suimin-mental/">受験期の体調管理・睡眠・本番メンタル</a><span class="r31-theme">（共通テスト）</span></li><li><a href="/study-guides/kyotsu-2027-yoso/">共通テスト2027の難易度予想：日程・科目と科目別の狙い目</a><span class="r31-theme">（共通テスト）</span></li>
</ul>'''
html, n = re.subn(r'<ul class="r31-related-list">.*?</ul>', NEW_REL, html, count=1, flags=re.S)
assert n == 1, "r31 list not replaced"

# --- related-specialty のリンク差し替え ---
NEW_NAV = '''<nav class="jump-links"><a href="/study-guides/kyotsu-test-last-week/">共通テスト直前1週間の過ごし方</a><a href="/study-guides/kyotsu-zenjitsu-tojitsu/">共通テスト前日・当日の過ごし方</a><a href="/study-guides/taicho-suimin-mental/">受験期の体調管理・睡眠・本番メンタル</a><a href="/study-guides/kyotsu-2027-yoso/">共通テスト2027の難易度予想</a><a href="/specialty/kyotsu-test/">共通テスト専門対策（科目別の得点設計）</a></nav>'''
m = re.search(r'(<section id="related-specialty">.*?)<nav class="jump-links">.*?</nav>', html, re.S)
assert m, "related-specialty nav not found"
html = html[:m.start()] + m.group(1) + NEW_NAV + html[m.end():]

# --- cta-box 差し替え ---
rep("<h2>残り1か月の優先順位を、科目ごとの数字で決める</h2>",
    "<h2>直前期の判断を、残り日数と体調に合わせて決める</h2>", 1)
rep("<p>残り1か月の優先順位は、志望校の配点と現在の得点分布が分かれば、科目ごとに数字で決められます。黒田塾の無料相談（45分）では、模試や過去問の答案をもとに、科目ごとの目標点と「やめる作業」を一緒に整理します。返信は原則24時間以内で、無理な勧誘はしません。</p>",
    "<p>体調を崩した直前期は、「受ける・休む」の判断と残りの勉強の絞り込みを、残り日数と回復の見込みから一緒に決める必要があります。黒田塾の無料相談（45分）では、現在の体調と日程をもとに、本試験までの過ごし方と、追試験に切り替える場合の計画を一緒に整理します。返信は原則24時間以内で、無理な勧誘はしません。</p>", 1)

# --- 末尾の関連ページナビ差し替え ---
m = re.search(r'<nav aria-label="関連ページ" class="jump-links">.*?</nav>', html, re.S)
assert m, "bottom nav not found"
NEW_BOTTOM = ('<nav aria-label="関連ページ" class="jump-links"><a href="/study-guides/">学習ガイド一覧</a>'
 '<a href="/study-guides/kyotsu-test-last-week/">共通テスト直前1週間の過ごし方</a>'
 '<a href="/study-guides/kyotsu-zenjitsu-tojitsu/">共通テスト前日・当日の過ごし方</a>'
 '<a href="/study-guides/taicho-suimin-mental/">受験期の体調管理・睡眠・本番メンタル</a>'
 '<a href="/study-guides/kyotsu-2027-yoso/">共通テスト2027の難易度予想</a>'
 '<a href="/specialty/kyotsu-test/">共通テスト専門対策（科目別の得点設計）</a><a href="/pricing/">料金・プラン</a></nav>')
html = html[:m.start()] + NEW_BOTTOM + html[m.end():]

OUTDIR.mkdir(parents=True, exist_ok=True)
(OUTDIR / "index.html").write_text(html, encoding="utf-8")
print("written:", OUTDIR / "index.html", len(html))
