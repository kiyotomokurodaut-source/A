#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第58弾: 大学別の推薦・総合型対策10ページと `/suisen/` ハブを生成し、導線を張る。

    python3 tools/s58_generate.py            # 生成＋導線
    python3 tools/s58_generate.py --check    # 生成せず、仕様だけ確認

作るページ:
    /suisen/（ハブ）
    /suisen/waseda/ ・keio/ ・sophia/ ・meiji/ ・aoyama-gakuin/
    /suisen/rikkyo/ ・chuo/ ・hosei/ ・tokyo-rika/ ・tsukuba/

導線:
    * /site-map/ に「大学別の推薦・総合型対策」の節（`s58:site-map`）
    * /specialty/suisen/ ・/specialty/sogogata/ に大学別10本の案内（`s58:pillar-link`）
    * /daigaku-juken/ の記事一覧に「推薦・総合型」の案内（`s58:daigaku-link`）
    * 各大学の /specialty/<univ>/ から、その大学の推薦ページへ（`s58:xlink`）

ローカル完結（git push しない）。何度実行しても同じ結果になる。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import s49_common as S49  # noqa: E402
import s58_common as S58  # noqa: E402
import s58_pages_a as A  # noqa: E402
import s58_pages_b as B  # noqa: E402
from s58_common import (  # noqa: E402
    DAIGAKU, SUISEN, SUISEN_PILLAR, SOGOGATA_PILLAR, UNIVS, UNIV_PATH,
    checklist, h2, island, tbl, td,
)

PAGES = A.PAGES + B.PAGES

HUB = {
    "path": SUISEN,
    "cluster": "suisen",
    "pillar": True,
    "children": [(UNIV_PATH[slug], f"{name}の推薦・総合型対策")
                 for slug, name, *_ in UNIVS],
    "index_block": S58.hub_index_block(),
    "crumbs": [("大学受験", DAIGAKU)],
    "crumb": "大学別の推薦・総合型対策",
    "title": "大学別の推薦・総合型対策｜10大学の方式と出願時期｜黒田塾",
    "desc": ("早稲田・慶應・上智・明治・青学・立教・中央・法政・理科大・筑波の"
             "推薦と総合型を、方式名・出願時期・選考要素で並べます。"
             "大学ごとに違う準備の順番を、東大教育学部卒が整理します。"),
    "h1": "大学別の推薦・総合型対策は、方式名と出願時期から読み分ける",
    "conclusion": (
        "推薦・総合型は、大学ごとに方式の名前も選考の組み合わせも違います。"
        "指定校推薦は学校の枠が入口、公募制推薦は大学が定めた出願資格、"
        "総合型選抜は書類と面接・小論文の組み合わせで、準備の順番が変わります。"
        "このハブでは10大学を、①方式名②出願時期③選考要素④併願の可否の4点で"
        "並べています。まず自分の大学のページを開き、要項で方式名を確認してから、"
        "書類と試験の準備に入ってください。"),
    "intro": [
        "「推薦で受けたい」と思ったときに、最初に決めるのは大学ではなく方式です。"
        "同じMARCHでも、上智は全学科の公募制推薦、立教は公募制推薦を置かず"
        "自由選抜入試、青学は学科を限定した自己推薦というように、入口が違います。",
        "このページでは、推薦の多い10大学を、方式名・出願時期・選考要素・"
        "併願の可否で並べます。それぞれのページで、書類と試験の準備の順番を"
        "扱っています。",
    ],
    "points": [
        "推薦は「指定校」「公募制推薦」「総合型」の3つに分かれ、準備の順番が違う",
        "出願は9月〜11月に集中する。法学部FITのように8月から始まる方式もある",
        "総合型は書類＋小論文・面接が基本。共通テストを課すかは大学・学部で違う",
        "併願の可否は方式ごとに違う。専願の方式は合格後の手続まで決めておく",
        "まず要項で方式名を確認し、次に書類、最後に2次選考の順で準備する",
    ],
    "toc": [
        ("sec-1", "推薦は3つの型に分かれる"),
        ("sec-2", "10大学の方式と出願時期を1枚で見る"),
        ("sec-3", "どの大学でも共通する準備の順番"),
        ("sec-4", "出願時期の早見表（8月〜11月）"),
        ("sec-5", "黒田塾で推薦・総合型の対策を頼む場合"),
        ("sec-6", "出願前に気づきたい3つの失敗"),
    ],
    "sections": (
        h2("sec-1", "推薦は3つの型に分かれる",
           "推薦は指定校推薦、公募制推薦、総合型選抜の3つに分かれ、準備の順番も評価の観点も変わります。")
        + "<p>大学の推薦は、大きく3つの型に分かれます。型が違うと、対策の順番も"
        "評価の観点も変わります。</p>"
        + tbl("推薦の3つの型",
              ["型", "入口", "対策の中心"],
              [24, 40, 36],
              [[td("指定校推薦", True), "本校に指定枠があり、学校長が推薦する",
                "校内選考と評定の維持"],
               [td("公募制推薦", True), "大学が定めた出願資格を満たして出願する",
                "評定・書類・面接（学科試問のある大学も）"],
               [td("総合型選抜", True), "書類と小論文・面接などで選考する",
                "書類の完成度と、2次選考の型"]])
        + "<p>同じ大学でも、学部によって型が違います。慶應は文学部と法学部が"
        "総合型、経済学部と商学部は指定校のみです。上智は全学科が公募制推薦で、"
        "総合型という名称の入試はありません。</p>"
        '<p>型ごとの準備は'
        '<a href="/specialty/suisen/">学校推薦型選抜の対策</a>と'
        '<a href="/specialty/sogogata/">総合型選抜の対策</a>で'
        "詳しく扱っています。</p>"
        "</section>"

        + h2("sec-2", "10大学の方式と出願時期を1枚で見る",
             "10大学を方式名・出願時期・選考要素で並べると、8月・9月・10月の準備の山が見えます。")
        + "<p>2027年度（令和9年度）の要項で確認できる範囲で、10大学の代表的な"
        "方式を並べます。日程と方式名は年度で変わるため、出願前に要項で確認してください。</p>"
        + tbl("10大学の推薦・総合型（2027年度の代表的な方式）",
              ["大学", "方式の例", "出願時期", "選考の中心"],
              [18, 34, 20, 28],
              [[td("早稲田", True), "地域探究・貢献入試ほか総合型9方式", "9月",
                "書類→筆記→共通テスト"],
               [td("慶應", True), "文学部自主応募制・法学部FIT・理工分野志向型・SFC/看護AO",
                "8月〜10月", "書類→面接・論述"],
               [td("上智", True), "推薦入学試験（公募制）", "11月", "書類→学科試問・面接"],
               [td("明治", True), "自己推薦特別入学試験（5学部）", "9月", "書類→小論文・口頭試問"],
               [td("青山学院", True), "自己推薦（5学科）・キリスト者推薦など", "9月〜10月",
                "書類→面接等"],
               [td("立教", True), "自由選抜入試・国際コース選抜・アスリート選抜", "9月〜10月",
                "書類→小論文・面接"],
               [td("中央", True), "自己推薦（文・国際経営）・高大接続型（理工3学部）", "9月",
                "書類→筆記・面接"],
               [td("法政", True), "総合型選抜（自己推薦入試）", "9月〜10月",
                "書類→面接（対象者のみ）"],
               [td("東京理科", True), "総合型（英語資格検定＋特定教科評価）", "10月下旬",
                "書類→小論文・口頭試問"],
               [td("筑波", True), "推薦入試（一般公募制）", "10月下旬〜11月上旬",
                "書類→小論文・面接"]])
        + "<p>こうして並べると、8月に始まる法学部FIT、9月に山がある早稲田・明治・"
        "中央、10月下旬から11月の理科大・上智・筑波と、3つの山に分かれます。"
        "併願する大学が決まったら、早いほうの締切から逆算してください。</p>"
        "<p>各大学の詳細は、下の記事一覧から開けます。このページは、"
        "10大学を横に並べて比べるためのハブです。</p>"
        "</section>"

        + h2("sec-3", "どの大学でも共通する準備の順番",
           "準備は、方式名の確認、書類、2次選考の順で進めると、締切に遅れず崩れることもありません。")
        + "<p>大学が変わっても、準備の順番はほぼ同じです。順番を入れ替えると、"
        "書類の締切に間に合わなくなります。</p>"
        + checklist([
            "要項で方式名と出願時期を確認し、1枚のカレンダーに書く",
            "出願資格（評定・英語スコア・履修科目）を満たすか確認する",
            "書類の材料（活動の記録）を、日付つきで書き出す",
            "書類の初稿を書き、添削を受ける（2〜3週間を見込む）",
            "2次選考の形式を確認し、過去問か想定問答で練習する",
            "合格発表から入学手続までの日数を確認する",
        ], title="共通する準備6ステップ")
        + "<h3>推薦の準備は、いつから始めればよい？</h3>"
        "<p>出願の半年前が目安です。9月出願なら3月、11月出願なら5月に始めると、"
        "書類の初稿を夏に書き、添削を受ける時間が残ります。評定は秋から動かないため、"
        "定期テストの計画と同時に立ててください。</p>"
        + "<p>この6ステップのうち、最初の2つを飛ばすと、書類を書いた後に"
        "出願資格不足が分かります。評定は秋から動かないため、確認は早いほど安全です。</p>"
        '<p>書類の書き方は<a href="/study-guides/shibou-riyusho/">'
        "志望理由書の書き方</a>、面接は"
        '<a href="/study-guides/mensetsu-taisaku/">面接対策</a>で扱っています。</p>'
        "</section>"

        + h2("sec-4", "出願時期の早見表（8月〜11月）",
           "8月は法学部FIT、9月は早稲田・明治・中央、10月下旬から11月に理科大・上智・筑波です。")
        + "<p>月ごとに、何が動くかをまとめます。自分の受ける大学がどの山に入るかを"
        "確認してください。</p>"
        + tbl("出願時期の早見表（2027年度）",
              ["時期", "動く大学・方式", "この時期にやること"],
              [16, 46, 38],
              [[td("8月", True), "慶應 法学部FIT入試（出願登録8月3日〜）",
                "書類の最終確認。模擬講義の対策"],
               [td("9月", True), "早稲田 地域探究・明治 理工・中央 文学部・法政・立教・青学",
                "書類の提出と、2次選考の練習"],
               [td("10月", True), "慶應 文学部自主応募制・東京理科 総合型・筑波 推薦",
                "書類の郵送と、口頭試問・面接の練習"],
               [td("11月", True), "上智 公募制推薦（11月1日〜5日）・筑波 試験",
                "学科試問と面接の最終調整"]])
        + "<h3>併願は、何校までできる？</h3>"
        "<p>公募制推薦や総合型は、他大学との併願を認める方式が多いものの、"
        "上限は方式ごとに違います。合格後の入学手続の期日が重なると、"
        "どちらかを選ぶことになるため、出願前に手続日の一覧を作ってください。</p>"
        + "<p>同じ月に複数の大学が重なる場合は、書類の締切が先に来る大学から"
        "仕上げます。書類は1本作れば、他の大学に転用できる部分があります。</p>"
        '<p>併願の組み方は'
        '<a href="/study-guides/suisen-juku-hikaku/">推薦に塾は必要か</a>の'
        "比較軸も参考にしてください。</p>"
        "</section>"

        + h2("sec-5", "黒田塾で推薦・総合型の対策を頼む場合",
           "黒田塾は書類の添削と面接練習を、評定を守るための計画とセットで担当します。単発でも頼めます。")
        + "<p>黒田塾は教室を持たないオンライン専業の個別指導で、指導は代表の"
        "黒田清友（東京大学文科二類に現役合格、教育学部卒）が全回を担当します。"
        "推薦対策では、①志望理由書・活動報告書の添削②小論文の型③面接の質疑練習を、"
        "大学と方式に合わせて組みます。</p>"
        + tbl("黒田塾の料金（税込・月4セット）",
              ["プラン", "月額", "推薦対策での使いどころ"],
              [30, 20, 50],
              [[td("面談のみ", True), td("24,000円"), "出願までの計画と週の配分"],
               [td("授業のみ（週1回）", True), td("30,000円"), "小論文か面接のどちらかに絞る"],
               [td("面談＋授業（週1回）", True), td("54,990円"), "書類の添削と面接練習を計画とセットで"],
               [td("面談＋授業（週2回）", True), td("79,990円"), "評定の維持と選考対策を並行"],
               [td("面談＋授業（週3回）", True), td("104,990円"), "直前期に小論文と面接を厚くする"]])
        + "<p>単発添削は1答案3,000円、スポット相談は60分12,000円です。"
        "入会金はなく、12か月前払いの年間一括は2か月分無料です。"
        '料金の詳細は<a href="/pricing/">料金とプラン</a>で確認できます。</p>'
        "<p>対応科目は英語・数学（算数）・国語・社会・小論文・面接です。理科は"
        "中学受験・高校受験・共通テストのレベルまでで、大学二次試験レベルの理科は"
        "範囲外です。理系の推薦は、数学と書類・面接を黒田塾が担当し、"
        "理科は学校・予備校と分担する形になります。</p>"
        "</section>"

        + h2("sec-6", "出願前に気づきたい3つの失敗",
           "推薦の失敗は、方式名の取り違え、書類の締切、専願の見落としの3つから起こります。")
        + checklist([
            "大学名だけで調べ、自分の学部の方式名を確認しない",
            "書類の添削に2〜3週間かかることを見込まず、締切の直前に書き始める",
            "専願の方式で、合格後の入学手続の期日を確認していない",
        ], title="出願前の3つ")
        + "<p>1つ目は、同じ大学でも学部で方式が違うことから起こります。"
        "2つ目は、初稿のあとに直す時間を残せば防げます。3つ目は、"
        "合格発表の日に手続の期日を確認しておけば防げます。</p>"
        "<p>推薦・総合型の制度そのものは、文部科学省の大学入学者選抜実施要項と、"
        "各国立大学の実施要領で確認できます。出願資格の詳細は、必ず各大学の"
        "募集要項が正本です。</p>"
        + '<p class="s58-sources">'
        f'<a href="https://www.mext.go.jp/a_menu/koutou/senbatsu/1346785.htm" '
        'target="_blank" rel="noopener">文部科学省 大学入学者選抜実施要項</a>'
        "</p>"
        "</section>"
    ),
    "faq_heading": "大学別の推薦・総合型対策についてよくある質問",
    "qa": [
        ("推薦と総合型は、どう違うのですか？",
         "推薦は学校長の推薦に基づく選抜（指定校推薦・公募制推薦）で、"
         "総合型選抜は出願資格を満たせば応募でき、書類と面接・小論文などで"
         "選考する方式です。大学によって呼び方が違うため、要項の方式名で確認します。"),
        ("推薦は、何校まで併願できますか？",
         "方式によります。指定校推薦は専願が基本で、合格したら入学する前提です。"
         "公募制推薦や総合型は他大学との併願が可能な方式が多いものの、"
         "合格後の入学手続の期日が重なると、どちらかを選ぶことになります。"),
        ("推薦の対策は、いつから始めればよいですか？",
         "出願の半年前が目安です。9月出願なら3月、11月出願なら5月になります。"
         "評定は秋から動かないため、定期テストの計画と同時に、書類の材料集めを"
         "始めてください。"),
        ("総合型で、大学入学共通テストは必要ですか？",
         "大学・方式によって違います。早稲田の地域探究・貢献入試は最終選考で"
         "共通テストを使い、上智の公募制推薦や筑波の推薦入試（心理学類を除く）は"
         "課しません。要項の選考方法で確認してください。"),
        ("10大学のなかで、出願がもっとも早いのはどこですか？",
         "慶應義塾大学の法学部FIT入試で、2027年度は8月3日から出願登録が始まりました。"
         "次に早いのが9月上旬の早稲田・明治・中央などです。"),
        ("黒田塾では、どの大学の推薦まで見てもらえますか？",
         "書類の添削と面接・小論文の対策は、このページで扱う10大学をはじめ、"
         "全国の大学で対応できます。理科の大学二次試験レベルは範囲外のため、"
         "理系は数学と書類・面接を担当します。"),
    ],
    "related": [
        (SUISEN_PILLAR, "学校推薦型選抜の対策（評定と選考の両立）"),
        (SOGOGATA_PILLAR, "総合型選抜の対策（軸作りから）"),
        ("/study-guides/suisen-itsukara/", "推薦・総合型の対策はいつから"),
        ("/study-guides/suisen-hyotei-heikin/", "評定平均の計算と上げ方"),
        ("/study-guides/shibou-riyusho/", "志望理由書の書き方"),
        ("/study-guides/mensetsu-taisaku/", "面接対策"),
        ("/specialty/march/", "MARCHの専門対策（5校の比較）"),
        ("/study-guides/", "学習ガイド一覧"),
    ],
    "summary": (
        "<p>推薦・総合型は、大学ごとに方式の名前も選考の組み合わせも違います。"
        "指定校推薦・公募制推薦・総合型の3つの型を押さえ、自分の学部の方式名を"
        "要項で確認するところから始めてください。</p>"
        "<p>出願は8月の法学部FITから始まり、9月・10月下旬〜11月の3つの山に分かれます。"
        "書類の初稿は締切の1か月前に書き、2次選考の形式に合わせた練習を"
        "最後の2週間に置くのが、崩れにくい順番です。</p>"),
    "cta_heading": "自分の大学の方式を決めて、書類から始める",
    "mid_heading": "方式名が分かると、準備の順番が決まる",
    "prefill_ask": ("大学別の推薦・総合型の対策を相談したいです。"
                    "志望大学と学部、受けたい方式、学年を送ります。"),
}

MAP_START = "<!-- s58:site-map:start -->"
MAP_END = "<!-- s58:site-map:end -->"


def site_map_section() -> str:
    rows = "".join(
        f'<li><a href="{UNIV_PATH[slug]}">{name}の推薦・総合型対策</a></li>'
        for slug, name, *_ in UNIVS)
    return (MAP_START
            + "<section><h2>大学別の推薦・総合型対策（10大学の方式と出願時期）</h2><ul>"
            f'<li><a href="{SUISEN}">大学別の推薦・総合型対策（ハブ）</a></li>'
            + rows
            + "</ul></section>" + MAP_END)


def upsert(path: Path, start: str, end: str, block: str, anchor: str) -> bool:
    raw = path.read_text(encoding="utf-8")
    if start in raw:
        head, rest = raw.split(start, 1)
        _, tail = rest.split(end, 1)
        new = head + block + tail
    else:
        if anchor not in raw:
            raise SystemExit(f"{path}: anchor not found: {anchor[:40]}")
        new = raw.replace(anchor, block + anchor, 1)
    if new == raw:
        return False
    path.write_text(new, encoding="utf-8")
    return True


def wire_site_map() -> list[str]:
    p = PUBLIC / "site-map" / "index.html"
    if upsert(p, MAP_START, MAP_END, site_map_section(), "</main>"):
        return ["site-map: 大学別の推薦・総合型の節を追加"]
    return []


def pillar_links() -> str:
    rows = "".join(
        f'<li><a href="{UNIV_PATH[slug]}">{name}の推薦・総合型対策</a></li>'
        for slug, name, *_ in UNIVS)
    return ("<!-- s58:pillar-link:start -->"
            '<div class="s49-articles"><h2>大学別の推薦・総合型対策（10大学）</h2>'
            "<p>大学ごとに方式名・出願時期・選考の組み合わせが違います。"
            "志望校が決まっている場合は、その大学のページで"
            "要項の読み方から確認してください。</p>"
            f'<ul class="s49-article-list">{rows}</ul>'
            f'<p>10大学の比較は<a href="{SUISEN}">大学別の推薦・総合型対策</a>に'
            "まとめています。</p></div>"
            "<!-- s58:pillar-link:end -->")


def wire_pillars() -> list[str]:
    notes = []
    block = pillar_links()
    for url in (SUISEN_PILLAR, SOGOGATA_PILLAR):
        p = PUBLIC / url.strip("/") / "index.html"
        if upsert(p, "<!-- s58:pillar-link:start -->",
                  "<!-- s58:pillar-link:end -->", block,
                  '<section id="faq">'):
            notes.append(f"pillar-link: {url}")
    return notes


def daigaku_block() -> str:
    return ("<!-- s58:daigaku-link:start -->"
            "<p>推薦・総合型の方式は大学ごとに違います。早稲田・慶應・上智・明治・"
            "青学・立教・中央・法政・東京理科・筑波の10大学の方式名と出願時期は"
            f'<a href="{SUISEN}">大学別の推薦・総合型対策</a>にまとめています。'
            "</p><!-- s58:daigaku-link:end -->")


def wire_daigaku() -> list[str]:
    p = PUBLIC / "daigaku-juken" / "index.html"
    raw = p.read_text(encoding="utf-8")
    block = daigaku_block()
    start, end = "<!-- s58:daigaku-link:start -->", "<!-- s58:daigaku-link:end -->"
    if start in raw:
        head, rest = raw.split(start, 1)
        _, tail = rest.split(end, 1)
        new = head + block + tail
    else:
        anchor = '<h3>あわせて読みたい（既存のページ）</h3>'
        if anchor not in raw:
            return []
        new = raw.replace(anchor, block + anchor, 1)
    if new == raw:
        return []
    p.write_text(new, encoding="utf-8")
    return ["daigaku-juken: 大学別の推薦・総合型への案内を追加"]


def univ_block(slug: str, name: str) -> str:
    others = [(s, n) for s, n, *_ in UNIVS if s != slug][:3]
    more = "・".join(f'<a href="{UNIV_PATH[s]}">{n}</a>' for s, n in others)
    return ("<!-- s58:xlink -->"
            f'<p class="s58-xlink">この大学の推薦・総合型の方式名と出願時期、'
            f'書類と面接の準備は<a href="{UNIV_PATH[slug]}">'
            f"{name}の推薦・総合型対策</a>にまとめています。"
            f"他の大学と比べる場合は{more}もあわせてご覧ください。</p>")


def wire_xlinks() -> list[str]:
    notes = []
    for slug, name, _short, spec_path in UNIVS:
        p = PUBLIC / spec_path.strip("/") / "index.html"
        if not p.is_file():
            raise SystemExit(f"{spec_path}: page not found")
        raw = p.read_text(encoding="utf-8")
        if "s58:xlink" in raw:
            continue
        anchor = '<section id="faq">'
        if anchor not in raw:
            raise SystemExit(f"{spec_path}: faq anchor not found")
        raw = raw.replace(anchor, univ_block(slug, name) + anchor, 1)
        p.write_text(raw, encoding="utf-8")
        notes.append(f"xlink: {spec_path}")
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
    if S58.ISLAND_ISSUES:
        for n, t in S58.ISLAND_ISSUES:
            print(f"Answer Island が40〜60字の外: {n}字 {t}", file=sys.stderr)
        return 1

    if args.check:
        print(f"s58: 仕様 {len(specs)}件 OK")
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
        print(f"{spec['path']:<30} 本文{chars:>5}字 FAQ{len(spec['qa']):>2} "
              f"リンク{links:>2}本  " + ("PASS" if not problems else " / ".join(problems)))

    notes = (wire_site_map() + wire_pillars() + wire_daigaku() + wire_xlinks())
    for note in notes:
        print("配線:", note)

    bad = [r for r in report if r[3]]
    total = sum(r[1] for r in report)
    print(f"s58: {len(report)}ページ生成・本文合計{total:,}字・問題 {len(bad)}件")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
