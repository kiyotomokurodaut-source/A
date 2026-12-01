#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r80（2026-12-02）: ヘッド系・なんとなく層・地方層・中学受験保護者層の節追加。

対象:
 1. /junior-high-exam/ … 台帳#2「塾 とりあえず 中学受験」の結論節＋保護者向けFAQ5問
    （可視セクションとFAQPage JSON-LDを同一文面で追加）
 2. /study-guides/juku-toriaezu/ … 台帳#1 学年別の入口結論節
 3. /study-guides/chihou-online-strategy/ … 「近くに塾がない・田舎で塾が少ない」結論節
 4. /specialty/（ハブ） … 「対策塾」の選び方結論節
 5. /specialty/march/ … 対策を始める時期（学年別）の結論節
 6. /specialty/sokei-juku/ … 対策を始める時期（学年別）の結論節
新規性: 手順の具体化（1・2・3・4）／時間軸情報（5・6）。
未検証の数値・成果の約束は書かない。料金は /pricing/ 正本の範囲のみ。
冪等ではない（r80- マーカーで二重実行を検出して停止）。
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
PUB = ROOT / "public"


def add(path, block, label):
    p = PUB / path
    t = p.read_text(encoding="utf-8")
    if "r80-" in t:
        raise SystemExit(f"[NG] {label}: already r80")
    if t.count("</main>") != 1:
        raise SystemExit(f"[NG] {label}: main count")
    p.write_text(t.replace("</main>", block + "</main>", 1), encoding="utf-8")
    print(label, "ok")


# ---------------------------------------------------------------- 1. 中学受験ハブ
JHE_FAQ = [
    ("中学受験の塾は、いつから探し始めるのがよいですか？",
     "決まった時期はありません。小3・小4から始める場合は土台作りに時間をかけられ、小5以降から始める場合は範囲を絞って進める設計になります。学年ごとの進め方の違いは、このページの「塾を始める時期」の節で整理しています。"),
    ("費用は、月謝以外に何がかかりますか？",
     "塾によって、教材費・季節講習費・模試の受験料などが月謝とは別にかかります。比べるときは月謝の金額だけでなく、年間でかかる総額の内訳を確認してください。黒田塾は入塾金はなく、継続受講は月額のみです。金額の正本は料金ページです。"),
    ("集団塾に通っていますが、ついていけていないようです。どうすればいいですか？",
     "まず、止まっているのが特定の単元か、宿題と復習の回り方かを切り分けてください。単元の穴は戻って扱い、回り方は週の組み立てを直すことで対応が分かれます。集団塾を辞める前に、フォローを週1〜2回で組み立てる方法もあります。"),
    ("補習塾と、中学受験の塾は何が違いますか？",
     "補習塾は学校の授業に戻れる状態を作ることが目的で、中学受験の塾は受験に向けたカリキュラムを進めることが目的です。中学受験を目指す場合でも、計算や文章題の土台が止まっていると受験のカリキュラムに付いていけないため、先に土台を戻す段階が要ることがあります。違いの整理は補習塾のガイドでまとめています。"),
    ("中学受験をするか決めていない段階でも、相談できますか？",
     "できます。決めていない段階では、受験の準備そのものより、学校の勉強と計算・読解の土台がどこまで身についているかを先に確認します。黒田塾の無料相談は相談だけでも歓迎で、無理な勧誘はしません。公式LINEには原則24時間以内に返信します。"),
]


def junior_high_exam():
    p = PUB / "junior-high-exam/index.html"
    t = p.read_text(encoding="utf-8")
    if "r80-" in t:
        raise SystemExit("[NG] jhe: already r80")
    if t.count("</main>") != 1 or t.count("</head>") != 1:
        raise SystemExit("[NG] jhe: main/head count")
    faq_items = "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in JHE_FAQ)
    block = (
        '<section id="r80-jhe-mada"><h2>中学受験をするか決めていない段階では、まず土台の確認から始める</h2>'
        "<p>中学受験をするか決めていない段階での結論は、塾のカリキュラムに入るかどうかを先に決めるのではなく、"
        "学校の勉強が身についているか、計算と読解の土台がどこまでできているかを先に確認することです。"
        "土台の状態が分かれば、受験に進む場合の始め方も、進まない場合の学校の勉強の支え方も決められます。</p>"
        '<p>大学受験・高校受験で「とりあえず塾」を探し始めた方向けの確認項目は'
        '<a href="/study-guides/juku-toriaezu/">塾をとりあえず探し始めた方へのガイド</a>にまとめています。</p></section>'
        f'<section id="r80-jhe-faq"><h2>中学受験の塾探しで、保護者からよくある質問</h2>{faq_items}</section>'
    )
    t = t.replace("</main>", block + "</main>", 1)
    ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "@id": "https://kurodaschool.jp/junior-high-exam/#r80faq",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in JHE_FAQ
        ],
    }
    script = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>"
    t = t.replace("</head>", script + "</head>", 1)
    p.write_text(t, encoding="utf-8")
    print("junior-high-exam ok")


junior_high_exam()


# ---------------------------------------------------------------- 2. とりあえず（学年別入口）
add("study-guides/juku-toriaezu/index.html",
 '<section id="r80-toriaezu-gakunen"><h2>「とりあえず塾」は、学年ごとに最初の一歩が違う</h2>'
 "<p>とりあえず塾を探し始めた段階の結論は、学年によって最初にやることが違うという点です。"
 "高1・高2は学校の定期テストと基礎の穴を先に確認し、高3は志望校と残り期間から科目を絞り、"
 "中学生は内申と学校の授業の定着、小学生の保護者は計算と読解の土台を先に見る、という順番で始めると迷いが減ります。</p>"
 '<p>高1・高2の進め方は<a href="/specialty/kou1-kou2/">高1・高2の専門対策ページ</a>、'
 '高校受験は<a href="/study-guides/koukou-juken-online-juku/">高校受験のオンライン塾ガイド</a>、'
 '中学受験は<a href="/junior-high-exam/">中学受験の案内ページ</a>で確認できます。'
 '自分の状態を先に整理したい場合は<a href="/shindan/">簡易AI診断</a>も使えます。</p></section>',
 "toriaezu")

# ---------------------------------------------------------------- 3. 地方・近くに塾がない
add("study-guides/chihou-online-strategy/index.html",
 '<section id="r80-chihou-juku-nai"><h2>近くに塾がない場合、選択肢は「通える範囲」から「オンラインで受けられる範囲」に広がる</h2>'
 "<p>近くに塾がない・田舎で塾が少ない場合の結論は、通学できる範囲だけで探すのをやめ、オンラインで受けられる指導まで含めて比べることです。"
 "志望校が難関大学でなくても、定期テスト対策や学校の授業の立て直し（補習）もオンラインで扱えます。"
 "地元の学校の進度に合わせた計画と、週ごとの点検があるかどうかが選ぶ基準になります。</p>"
 '<p>オンライン塾の選び方は<a href="/online-tutoring/">オンライン個別指導のページ</a>、'
 '学校の授業の立て直しは<a href="/study-guides/hoshu-juku/">補習塾のガイド</a>、'
 '地方国公立を目指す場合は<a href="/specialty/chihou-kokkouritsu-juku/">地方国公立の専門対策ページ</a>もあわせて確認してください。</p></section>',
 "chihou")


# ---------------------------------------------------------------- 4. 専門対策ハブ（対策塾）
add("specialty/index.html",
 '<section id="r80-specialty-erabikata"><h2>対策塾は、志望校の出題に合わせて計画と添削を組み替えられるかで選ぶ</h2>'
 "<p>志望校の対策を掲げる塾を選ぶときの結論は、看板の大学名ではなく、その大学・学部の出題形式に合わせて"
 "過去問の使い方と添削の観点を組み替え、週の計画まで同じ担当が見られるかで判断することです。"
 "出題が大学ごとに違う以上、対策の中身も大学ごとに違わなければ、専門対策とは言えません。</p>"
 '<p>黒田塾の専門対策は、<a href="/todai-juku/">東大受験の対策ページ</a>、'
 '<a href="/specialty/sokei-juku/">早慶受験の対策ページ</a>、'
 '<a href="/specialty/march/">MARCH受験の対策ページ</a>から、志望校ごとに確認できます。</p></section>',
 "specialty-hub")

# ---------------------------------------------------------------- 5. MARCH（時期・時間軸）
add("specialty/march/index.html",
 '<section id="r80-march-jiki"><h2>MARCH対策は、いつ始めても同じではなく、学年ごとにやることが違う</h2>'
 "<p>MARCH対策を始める時期の結論は、始める学年によって最初の一手が違うという点です。"
 "高1・高2は英語と学校の定期テストの土台を先に固め、高3の春は志望学部の出題形式の確認と過去問の開始時期を決め、"
 "高3の秋以降は併願5大学の過去問を同じ計画で回す段階に入ります。時期の判断は、模試の判定ではなく現在地の科目別の状態から行います。</p>"
 '<p>高1・高2の進め方は<a href="/specialty/kou1-kou2/">高1・高2の専門対策ページ</a>、'
 '英語の底上げは<a href="/specialty/march-eigo/">MARCH×英語のページ</a>で確認できます。</p></section>',
 "march")

# ---------------------------------------------------------------- 6. 早慶（時期・時間軸）
add("specialty/sokei-juku/index.html",
 '<section id="r80-sokei-jiki"><h2>早慶対策は、学部を決める時期が計画の分かれ目になる</h2>'
 "<p>早慶対策を始める時期の結論は、対策の開始そのものより、志望学部と受験方式をいつ決めるかが計画を分けるという点です。"
 "高1・高2は英語を中心に土台を作り、高3の春には学部ごとの出題形式を確認して過去問の使い方を決め、"
 "小論文や論述が要る学部は答案の添削を早めに始める必要があります。学部未定のまま進めると、対策が総花的になりやすくなります。</p>"
 '<p>学部別の入口は<a href="/specialty/waseda/">早稲田大学の専門対策ページ</a>と'
 '<a href="/specialty/keio/">慶應義塾大学の専門対策ページ</a>、'
 '高1・高2の進め方は<a href="/specialty/kou1-kou2/">高1・高2の専門対策ページ</a>で確認できます。</p></section>',
 "sokei")
print("r80 sections done")
