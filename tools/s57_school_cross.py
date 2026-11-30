#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第57弾: 志望校×科目のクロスページを `/school/` 配下に6本新設し、ハブを広げる。

    python3 tools/s57_school_cross.py            # 生成＋導線
    python3 tools/s57_school_cross.py --check    # 生成せず、仕様だけ確認

作るページ:
    /school/（ハブ・第52弾の「志望校別の数学」を「志望校×科目」に広げる）
    /school/kyodai-eigo/ ・kyodai-sugaku/ ・kyodai-kokugo/
    /school/hitotsubashi-eigo/ ・hitotsubashi-sugaku/ ・keio-eigo/

作り直すページ:
    * /school/ の4本（数学）は、パンくずの親を「志望校別の科目対策」にそろえる
    * /daigaku-juken/ は記事一覧の「志望校別」を10本に広げる

導線:
    * /site-map/ に「志望校×科目」の節（`s57:school-cross-site-map`）
    * /specialty/ の s52:school-link の案内を10本に合わせる
    * 大学・科目の既存ページから文脈リンク（`s57:xlink`）

何度実行しても同じ結果になる（マーカー間を差し替える）。ローカル完結（pushしない）。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import s49_common as S49  # noqa: E402
import s51_daigaku_a as DA  # noqa: E402
import s52_common as S52  # noqa: E402
import s52_school_a as S1  # noqa: E402
import s52_school_b as S2  # noqa: E402
import s57_common as S57  # noqa: E402
import s57_pages_a as A  # noqa: E402
import s57_pages_b as B  # noqa: E402

SCHOOL_BREADCRUMB = "志望校別の科目対策"

HUB = {
    "path": "/school/",
    "cluster": "daigaku",
    "pillar": True,
    "children": S57.SCHOOL_ALL,
    "index_block": S57.school_index_block(),
    "crumbs": [("大学受験", S57.DAIGAKU)],
    "crumb": SCHOOL_BREADCRUMB,
    "title": "志望校別の科目対策｜東大・京大・一橋・早慶の数学と英語｜黒田塾",
    "desc": ("志望校が決まったら、次は科目ごとの通し時間配分です。東大文系・早稲田・"
             "MARCH・医学部の数学、京大・一橋・慶應の英語と数学、京大国語を、"
             "大問の型・捨てる問題の線引き・過去問10年分の回し方から整理します。"),
    "h1": "志望校別の科目対策は、通しの時間配分と捨てる問題の線引きから決める",
    "conclusion": (
        "志望校が決まったら、次に決めるのは科目ごとの「通しの時間配分」です。"
        "①大問の数と分野の偏り②1問あたりの時間③記述で書かせる量の3つを"
        "過去問1年分から読み取り、配点の高い大問と、捨ててよい問題を決めます。"
        "科目をまたぐときは、配点比で1日の時間を割り、過去問は10年分を"
        "「型の記録→時間計測→本番順」の3周で回します。"),
    "intro": [
        "「志望校の対策は何から始めればいいですか」という相談の前に、決めること"
        "があります。同じ「京大の英語」でも、記述に時間を残す設計かどうかで"
        "得点は変わります。科目ごとに、時間の作り方が違うからです。",
        "このページでは、志望校×科目で対策が変わる理由、10本の記事の見取り図、"
        "過去問1年分から型を読む手順、科目をまたぐ時間の割り方、黒田塾で"
        "頼む場合の範囲と料金をまとめます。",
    ],
    "points": [
        "対策は教材より先に「大問の数・分野の偏り・時間・記述量」で決まる",
        "過去問1年分を開くと、1問あたりに使える時間と書く量が分かる",
        "大学ごとに軸が違う。京大は記述、一橋は英作文と数学必須、慶應は学部差",
        "科目をまたぐときは、配点比で1日の時間を割ってから中身を決める",
        "10本に共通するのは、失点の分類と答案の書き直し。どちらも1人でできる",
    ],
    "toc": [
        ("sec-1", "志望校×科目で変わる3つ（分野・時間・記述）"),
        ("sec-2", "10本の記事の見取り図"),
        ("sec-3", "過去問1年分から型を読む手順"),
        ("sec-4", "科目をまたぐ時間の割り方"),
        ("sec-5", "10本に共通する3つの作業"),
        ("sec-6", "黒田塾で志望校別の対策を頼む場合"),
        ("sec-7", "失敗しやすい3つのパターン"),
    ],
    "sections": (
        '<section id="sec-1"><h2>志望校×科目で変わる3つ（分野・時間・記述）</h2>'
        "<p>同じ科目でも、大学と学部によって問われ方が変わります。対策が変わるのは、"
        "次の3点です。</p>"
        + S57.tbl("志望校×科目で読み取る3点",
                  ["観点", "過去問で見る場所", "対策への効き方"],
                  [16, 42, 42],
                  [[S57.td("分野の偏り", True), "大問ごとの単元と、5年分の並び",
                    "優先する単元と、後回しにする単元が決まる"],
                   [S57.td("時間", True), "試験時間と大問数、小問の数",
                    "1問あたりの持ち時間と、捨てる大問が決まる"],
                   [S57.td("記述の量", True), "解答欄の大きさと、指定字数",
                    "書く時間の見積もりと、練習の回数が決まる"]])
        + "<p>この3点は、市販の問題集の表紙には書かれていません。過去問1年分と"
        "募集要項で確認してください。配点が公表されている場合は、配点も同じ表に"
        "書き足します。</p>"
        '<p>教材の選び方は<a href="/daigaku-juken/sankosho-route/">参考書ルートの'
        "組み方</a>で扱っています。まず型を読み、そのあとで教材を決める順番です。</p>"
        "</section>"

        '<section id="sec-2"><h2>10本の記事の見取り図</h2>'
        "<p>10本は、数学6本・英語3本・国語1本です。下の表は「最初に何をするか」の"
        "目安です。配点・出題範囲・試験時間は、各大学の募集要項で確認してください。</p>"
        + S57.tbl("志望校×科目の記事と、最初にやること",
                  ["大学・科目", "対策の軸", "最初にやること"],
                  [26, 34, 40],
                  [[S57.td("東大文系数学", True), "50年200問の分野の偏りと記述",
                    "分野の内訳を見て優先単元を決める"],
                   [S57.td("早稲田・MARCH", True), "学部ごとの方式差、併願の設計",
                    "数学を使う学部を1枚の表にする"],
                   [S57.td("医学部数学", True), "計算量と部分点。完答を狙わない",
                    "1問の目標点と解く順番を決める"],
                   [S57.td("京大英語", True), "和訳・説明・英作文の書く時間",
                    "大問カルテで字数を数える"],
                   [S57.td("京大数学", True), "完答より部分点の積み上げ",
                    "文系・理系の自分の過去問を10年分そろえる"],
                   [S57.td("京大国語", True), "字数指定のない記述を解答欄から設計する",
                    "設問を4タイプに分けてタグを付ける"],
                   [S57.td("一橋英語", True), "自由英作文の時間を先に確保",
                    "順番を3通り試して決める"],
                   [S57.td("一橋数学", True), "文系でも必須。部分点で積む",
                    "数学Ⅰ・Aの基本に戻る2か月を取る"],
                   [S57.td("慶應英語", True), "学部ごとに違う形式",
                    "学部カルテを1枚作る"]])
        + "<p>大学全体の配点・方式・学部別の傾向は"
        '<a href="/specialty/">大学受験の専門対策</a>にあります。このハブは'
        "科目を1つに絞り、通しで解くときの時間と記録を担当します。</p>"
        "</section>"

        '<section id="sec-3"><h2>過去問1年分から型を読む手順</h2>'
        "<p>対策の前に、志望校の過去問を1年分そろえてください。解く必要は"
        "ありません。次の順に、紙に書き出します。</p>"
        + S57.checklist([
            "大問の数を数え、単元かタイプを1つずつ書く",
            "試験時間を大問の数で割り、1問あたりの持ち時間を出す",
            "解答欄の大きさと、指定字数を確認する",
            "配点が公表されていれば、大問ごとの配点を書き足す",
            "1周したら、記録を見て「捨てる大問」を1つ決める",
        ], title="型を読む5ステップ")
        + "<p>たとえば4問で100分の試験なら、1問25分です。この数字が出ると、"
        "「解けない問題に25分を使う」のか「10分で見切る」のかが決められます。"
        "科目によって、見切りの基準は変えます。</p>"
        '<p>1問あたりの時間は、模試の結果ではなく過去問の実測で決めます。'
        '時間を計った記録の作り方は<a href="/study-guides/mock-exam-review/">'
        "模試の復習の方法</a>を参照してください。</p></section>"

        '<section id="sec-4"><h2>科目をまたぐ時間の割り方</h2>'
        "<h3>1日の時間は、何を基準に科目へ分ければよい？</h3>"
        "<p>科目をまたぐときは、配点比で1日の時間を割ってから中身を決めます。"
        "好きな科目から始めると、配点の低い科目に時間が寄ります。</p>"
        + S57.tbl("科目へ時間を割る3つの決め方",
                  ["決めること", "決め方", "例"],
                  [24, 42, 34],
                  [[S57.td("科目の比率", True), "募集要項の配点比で割る",
                    "3科目が同配点なら1:1:1"],
                   [S57.td("1日の単位", True), "90分を1単位にして、週の単位数で数える",
                    "週21単位なら7単位ずつ"],
                   [S57.td("直前期の寄せ", True), "第1志望の科目に+2単位だけ寄せる",
                    "残りは他科目の維持に使う"]])
        + "<p>比率が決まったら、各科目の中で「何をやるか」を決めます。"
        "その中身は、このハブの10本が科目ごとに扱っています。</p>"
        '<p>1年の計画への落とし込みは<a href="/daigaku-juken/keikaku/">大学受験の'
        "学習計画</a>、科目ごとの単元の順番は"
        '<a href="/subject/">科目別の勉強法</a>で扱っています。</p></section>'

        '<section id="sec-5"><h2>10本に共通する3つの作業</h2>'
        "<p>大学も科目も違いますが、成績が動く作業は同じです。次の3つを、"
        "毎週の学習に組み込みます。</p>"
        + S57.tbl("共通する3つの作業",
                  ["作業", "やり方", "週あたりの目安"],
                  [18, 52, 30],
                  [[S57.td("失点の分類", True),
                    "間違いを「知識・計算・読み違い・時間切れ」の4つに分ける",
                    "1回の演習ごとに5分"],
                   [S57.td("時間配分の記録", True), "大問ごとに開始と終了の時刻を書く",
                    "演習1回ごと"],
                   [S57.td("答案の書き直し", True), "間違えた問題だけ、翌日に何も見ずに書く",
                    "週2回×20分"]])
        + "<p>この3つは、塾に通っていなくてもできます。逆に、この3つをしないまま"
        "授業の回数だけを増やすと、同じ間違いが残ります。</p>"
        '<p>答案の添削は<a href="/daigaku-juken/tensaku/">答案添削の受け方</a>、'
        "過去問の年数は"
        '<a href="/plan/kakomon-nannen/">過去問は何年分やるか</a>で'
        "扱っています。</p></section>"

        '<section id="sec-6"><h2>黒田塾で志望校別の対策を頼む場合</h2>'
        "<p>黒田塾は教室を持たないオンライン専業の個別指導で、指導は代表の"
        "黒田清友（東京大学文科二類に現役合格、教育学部卒）が全回を担当します。"
        "志望校別の対策では、①過去問1年分の型の記録②科目ごとの時間配分の設計"
        "③答案の添削の3つを、必要な分だけ頼む形です。</p>"
        + S57.pricing_table("志望校別の対策での使いどころ")
        + "<p>単発の答案添削は1答案3,000円、スポット相談は60分12,000円です。"
        "12か月前払いの年間一括は2か月分無料、入塾金はいただいていません。"
        '料金の正本は<a href="/pricing/">料金とプラン</a>に載せています。</p>'
        "<p>対応科目は英語・数学（算数）・国語・社会・小論文・面接です。"
        "理科は中学受験・高校受験・共通テストのレベルまでで、大学二次試験の"
        "理科は範囲外です。詳しくは"
        '<a href="/faq/">よくある質問</a>で確認してください。</p></section>'

        '<section id="sec-7"><h2>失敗しやすい3つのパターン</h2>'
        "<p>志望校別の対策で、よく見る失敗は次の3つです。</p>"
        + S57.checklist([
            "型を読む前に教材を買う：分野の偏りを知らないまま、全範囲を均等にやる",
            "過去問を「実力試し」に使う：点数だけを見て、型の記録を残さない",
            "科目を均等にやる：配点が違っても、同じ時間を使う",
        ], title="やってしまいがちな3つ")
        + "<p>1つ目は、過去問1年分を10分眺めるだけで防げます。2つ目は、"
        "解いたあとに大問ごとの単元と時間を書けば防げます。3つ目は、配点比で"
        "週の単位数を割れば防げます。</p>"
        + S57.disclaimer(
            "各大学",
            "共通テストの得点と2次試験の配点は、別々に扱ってください。")
        + "</section>"
    ),
    "faq_heading": "志望校別の科目対策についてよくある質問",
    "qa": [
        ("志望校が決まっていない場合、どの記事から読めばよいですか？",
         "まず大学受験の塾と学習設計で、入試方式と使う科目を決めてください。"
         "科目が決まれば、読む記事は1つに絞られます。"),
        ("何科目を、どのくらいの比率で勉強すればよいですか？",
         "募集要項の配点比で割るのが基本です。3科目が同配点なら1:1:1で、"
         "90分を1単位にして週の単位数で数えると、崩れにくくなります。"),
        ("過去問は何年分やればよいですか？",
         "第1志望は5〜10年分、併願校は3年分が目安です。解くことより、"
         "大問ごとの単元と時間を記録することのほうが大事です。"),
        ("1科目だけ極端に苦手な場合は、どうすればよいですか？",
         "配点と、残り期間で戻せる範囲で決めます。戻せる範囲が2か月分なら、"
         "基本問題に絞って戻し、その間も他科目は維持してください。"),
        ("黒田塾では、志望校別の過去問を見てもらえますか？",
         "見てもらえます。答案を撮影して共有していただければ、方針・時間配分・"
         "記述の抜けを添削します。単発の添削は1答案3,000円（税込）です。"),
        ("合格できるかどうかは、判断してもらえますか？",
         "合格の可否は保証できません。現在地と志望校の配点を並べ、残り時間で"
         "埋まる差かどうかを一緒に確認する形になります。"),
    ],
    "related": [
        ("/daigaku-juken/", "大学受験の塾と学習設計"),
        ("/specialty/", "大学受験の専門対策（志望校別）"),
        ("/subject/", "科目別の勉強法（単元の優先順）"),
        ("/plan/kakomon-nannen/", "過去問は何年分やるか"),
        ("/study-guides/mock-exam-review/", "模試の復習の方法"),
        ("/data/todai-bunkei-math-50years/", "東大文系数学50年の出題データ"),
        ("/pricing/", "黒田塾の料金とプラン"),
    ],
    "summary": (
        "<p>志望校×科目の対策は、教材より先に「大問の数・分野の偏り・時間・"
        "記述量」を過去問から読み取ります。そのうえで、優先する単元と捨てる"
        "問題を決めてください。</p>"
        "<p>京大は記述の量、一橋は自由英作文と数学必須、慶應は学部ごとの形式差が"
        "軸になります。どの組み合わせでも、失点の分類と答案の書き直しが"
        "成績を動かします。</p>"),
    "cta_heading": "過去問1年分を、型の記録に変える",
    "mid_heading": "型が読めると、捨てる問題が決まる",
    "prefill_ask": "志望校別の科目対策を相談したいです。志望校と科目、学年を送ります。",
}

PAGES = [A.KYODAI_EIGO, A.KYODAI_SUGAKU, A.KYODAI_KOKUGO,
         B.HITOTSU_EIGO, B.HITOTSU_SUGAKU, B.KEIO_EIGO]

MAP_START = "<!-- s57:school-cross-site-map:start -->"
MAP_END = "<!-- s57:school-cross-site-map:end -->"


def site_map_section() -> str:
    rows = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in S57.SCHOOL_ALL)
    return (MAP_START
            + "<section><h2>志望校×科目の対策（通しの時間配分・捨てる問題・過去問10年）</h2><ul>"
            '<li><a href="/school/">志望校×科目の記事一覧（ハブ）</a></li>'
            + rows
            + "</ul></section>" + MAP_END)


def wire_site_map() -> list[str]:
    p = PUBLIC / "site-map" / "index.html"
    raw = p.read_text(encoding="utf-8")
    block = site_map_section()
    if MAP_START in raw:
        head, rest = raw.split(MAP_START, 1)
        _, tail = rest.split(MAP_END, 1)
        raw = head + block + tail
    else:
        anchor = "<!-- s55:subject-site-map:end -->"
        if anchor not in raw:
            raise SystemExit("site-map: s55 marker not found")
        raw = raw.replace(anchor, anchor + block, 1)
    p.write_text(raw, encoding="utf-8")
    return ["site-map: 志望校×科目の節を追加"]


def wire_specialty() -> list[str]:
    p = PUBLIC / "specialty" / "index.html"
    raw = p.read_text(encoding="utf-8")
    start, end = "<!-- s52:school-link:start -->", "<!-- s52:school-link:end -->"
    if start not in raw:
        raise SystemExit("specialty: s52 school-link not found")
    head, rest = raw.split(start, 1)
    _, tail = rest.split(end, 1)
    block = (start
             + '<p class="s49-guides-note">科目を1つに絞った志望校別の対策'
             "（東大文系・早稲田・MARCH・医学部の数学、京大の英語・数学・国語、"
             "一橋の英語・数学、慶應の英語）は"
             '<a href="/school/">志望校×科目の対策</a>にまとめています。'
             "大学全体の配点・方式は、このページの一覧から選んでください。</p>"
             + end)
    p.write_text(head + block + tail, encoding="utf-8")
    return ["specialty: 志望校×科目への案内を10本に更新"]


def regenerate_school_math_pages() -> list[str]:
    """第52弾の数学4本を、パンくずの親だけ「志望校別の科目対策」にそろえて再生成。"""
    notes = []
    for spec in (S1.TODAI, S1.WASEDA, S2.MARCH, S2.IGAKUBU):
        crumbs = [(name, url) if url != "/school/" else (SCHOOL_BREADCRUMB, url)
                  for name, url in spec["crumbs"]]
        new = dict(spec)
        new["crumbs"] = crumbs
        html = S49.render(new)
        path = PUBLIC / new["path"].strip("/") / "index.html"
        if path.read_text(encoding="utf-8") != html:
            path.write_text(html, encoding="utf-8")
            notes.append(f"再生成: {new['path']}（パンくずの親）")
    return notes


def daigaku_index_block() -> str:
    rows = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in S52.DAIGAKU_CHILDREN)
    old = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in S52.DAIGAKU_EXISTING)
    school = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in S57.SCHOOL_ALL)
    return (
        '<section id="articles" class="s49-articles">'
        "<h2>大学受験の記事一覧（塾・受験の進め方）</h2>"
        "<p>このページは大学受験の全体の設計です。科目・時期・塾の形態など、"
        "課題が決まっている場合は該当する記事に進んでください。</p>"
        f'<ul class="s49-article-list">{rows}</ul>'
        "<h3>志望校×科目の対策（通しの時間配分）</h3>"
        f'<ul class="s49-article-list">{school}</ul>'
        "<p>志望校が決まっている場合の科目別の対策は、出題の型と通しの時間配分から"
        '逆算します。10本の記事は<a href="/school/">志望校×科目の一覧</a>に'
        "まとめています。</p>"
        "<h3>あわせて読みたい（既存のページ）</h3>"
        f'<ul class="s49-article-list">{old}</ul>'
        "<p>共通テスト・小論文・総合型選抜・塾の費用・予備校の開始時期は、"
        "このピラー配下の記事で扱っています。志望校別の配点と対策は"
        '<a href="/specialty/">大学受験の専門対策</a>にそろっています。</p>'
        "</section>")


def regenerate_daigaku_pillar() -> list[str]:
    spec = dict(DA.DAIGAKU_PILLAR_SPEC)
    spec["children"] = S52.DAIGAKU_CHILDREN
    spec["index_block"] = daigaku_index_block()
    html = S49.render(spec)
    path = PUBLIC / "daigaku-juken" / "index.html"
    if path.read_text(encoding="utf-8") != html:
        path.write_text(html, encoding="utf-8")
        return ["再生成: /daigaku-juken/（志望校×科目の10本に）"]
    return []


# 既存ページ → 新ページ（文脈リンク）。各ページのFAQ直前に1ブロックだけ置く。
XLINKS = {
    "/specialty/kyodai/": (
        "<p>科目ごとの通し時間配分は"
        '<a href="/school/kyodai-eigo/">京大英語</a>・'
        '<a href="/school/kyodai-sugaku/">京大数学</a>・'
        '<a href="/school/kyodai-kokugo/">京大国語</a>で、'
        "大問カルテの作り方から扱っています。</p>"),
    "/specialty/hitotsubashi/": (
        "<p>科目を1つに絞った通しの時間配分は"
        '<a href="/school/hitotsubashi-eigo/">一橋英語</a>と'
        '<a href="/school/hitotsubashi-sugaku/">一橋数学</a>に'
        "まとめています。数学の戻り方は、こちらの専門対策からも確認できます。</p>"),
    "/specialty/keio/": (
        "<p>学部ごとに違う英語の形式と時間配分は"
        '<a href="/school/keio-eigo/">慶應英語の時間配分</a>で、'
        "学部カルテの作り方から扱っています。</p>"),
    "/subject/eigo-choubun/": (
        "<p>大学ごとの通しの時間配分は"
        '<a href="/school/kyodai-eigo/">京大英語</a>・'
        '<a href="/school/hitotsubashi-eigo/">一橋英語</a>・'
        '<a href="/school/keio-eigo/">慶應英語</a>にあります。</p>'),
    "/subject/eisakubun/": (
        "<p>自由英作文の時間の確保のしかたは"
        '<a href="/school/hitotsubashi-eigo/">一橋英語の時間配分</a>で'
        "扱っています。</p>"),
    "/subject/gendaibun/": (
        "<p>記述の字数から要素数を決める手順は"
        '<a href="/school/kyodai-kokugo/">京大国語の時間配分</a>に'
        "まとめています。</p>"),
    "/subject/kobun/": (
        "<p>古文を含めた通しの時間配分は"
        '<a href="/school/kyodai-kokugo/">京大国語の時間配分</a>で'
        "扱っています。</p>"),
    "/subject/math-1a/": (
        "<p>文系でも数学が必須の大学の対策は"
        '<a href="/school/hitotsubashi-sugaku/">一橋数学の時間配分</a>に'
        "まとめています。</p>"),
    "/subject/math-2b/": (
        "<p>記述式の大学で部分点を積む答案の作り方は"
        '<a href="/school/kyodai-sugaku/">京大数学の時間配分</a>で'
        "扱っています。</p>"),
    "/study-guides/todai-english-time-allocation/": (
        "<p>他大学の通しの時間配分は"
        '<a href="/school/kyodai-eigo/">京大英語</a>・'
        '<a href="/school/hitotsubashi-eigo/">一橋英語</a>・'
        '<a href="/school/keio-eigo/">慶應英語</a>にあります。'
        '記録の形式は同じものを使えます。</p>'),
}


def wire_xlinks() -> list[str]:
    notes = []
    for url, block in XLINKS.items():
        p = PUBLIC / url.strip("/") / "index.html"
        if not p.is_file():
            raise SystemExit(f"{url}: page not found")
        raw = p.read_text(encoding="utf-8")
        if "s57:xlink" in raw:
            continue
        anchor = next((a for a in ('<section id="faq">',
                                   "<h2>よくある質問</h2>",
                                   '<!-- r31:hub-guides:start -->',
                                   '<!-- r31:related-guides:start -->',
                                   'id="r13-related"') if a in raw), None)
        if anchor is None:
            raise SystemExit(f"{url}: anchor not found")
        raw = raw.replace(anchor, f"<!-- s57:xlink -->{block}" + anchor, 1)
        p.write_text(raw, encoding="utf-8")
        notes.append(f"xlink: {url}")
    return notes


def _norm(spec: dict) -> dict:
    if isinstance(spec.get("sections"), (tuple, list)):
        spec["sections"] = "".join(spec["sections"])
    spec.setdefault("faq_heading", f"{spec['crumb']}についてよくある質問")
    return spec


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    specs = [HUB] + PAGES
    for spec in specs:
        _norm(spec)
        S49.check_spec(spec)

    if args.check:
        print(f"s57: 仕様 {len(specs)}件 OK")
        for spec in specs:
            path = PUBLIC / spec["path"].strip("/") / "index.html"
            print(("ある" if path.exists() else "ない"), spec["path"])
        return 0

    report = []
    for spec in specs:
        html = S49.render(spec)
        dirpath = PUBLIC / spec["path"].strip("/")
        dirpath.mkdir(parents=True, exist_ok=True)
        (dirpath / "index.html").write_text(html, encoding="utf-8")
        problems = S49.audit(spec, html)
        chars = len(S49.body_text(html))
        links = len(S49.internal_links(html))
        report.append((spec["path"], chars, links, problems))
        print(f"{spec['path']:<34} 本文{chars:>5}字 FAQ{len(spec['qa']):>2} "
              f"リンク{links:>2}本  " + ("PASS" if not problems else " / ".join(problems)))

    notes = (regenerate_school_math_pages() + regenerate_daigaku_pillar()
             + wire_site_map() + wire_specialty() + wire_xlinks())
    for note in notes:
        print("配線:", note)

    bad = [r for r in report if r[3]]
    total = sum(r[1] for r in report)
    print(f"s57: {len(report)}ページ生成・本文合計{total:,}字・問題 {len(bad)}件")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
