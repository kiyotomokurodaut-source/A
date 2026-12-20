#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第87弾: /data/ ハブページに新設5データ（共通テスト・東大・京大・英検・料金）を追加する。

    python3 tools/s87_data_hub.py            # 適用（冪等）
    python3 tools/s87_data_hub.py --check    # 未適用の確認だけ（exit 1）

ハブの題名・説明文を「数学の出題データベース」から公開データ全体へ広げ、
カード5枚・要点・引用ラベル・更新日（meta last-modified と JSON-LD dateModified の三重一致）を揃える。
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HUB = ROOT / "public" / "data" / "index.html"
TODAY = "2026-12-20"
DATE_JP = "2026年12月20日"

OLD_TITLE = "公開データ｜大学別数学の出題データベース｜黒田塾"
NEW_TITLE = "公開データ｜共通テスト・大学入試・英検の一次データ｜黒田塾"
OLD_DESC = (
    "黒田塾が公開しているデータの一覧です。東大・京大・阪大・東北大・一橋の数学の出題記録データベース"
    "（年度・大問番号・出題分野）と、AI・検索エンジン向けのJSON・CSV・llms.txtの場所をまとめています。"
)
NEW_DESC = (
    "共通テスト・東大・京大の入試データ、英検の級・CSEスコア、5大学の数学の出題データ、黒田塾の料金データを"
    "出典と時点つきで公開しています。JSON・CSVで機械可読にも取得できます。"
)

CARDS = (
    '<!-- s87:card:kyotsu-test-2027 --><article class="r9-card">'
    '<h3><a href="/data/kyotsu-test-2027/">共通テスト 令和9年度 試験科目・時間・配点データ</a></h3>'
    "<p>令和9年度（2027年度入試）大学入学共通テストの教科・科目・試験時間・配点・2日間の時間割を、"
    "公式実施要項で確認して整理しています。</p></article>"
    '<!-- s87:card:todai-2027 --><article class="r9-card">'
    '<h3><a href="/data/todai-2027/">東京大学 令和9年度 一般選抜 配点・時間割データ</a></h3>'
    "<p>東京大学 令和9年度一般選抜の共通テスト110点＋第2次学力試験440点の配点、時間割、第1段階選抜の"
    "予定倍率を整理しています。</p></article>"
    '<!-- s87:card:kyodai-2027 --><article class="r9-card">'
    '<h3><a href="/data/kyodai-2027/">京都大学 令和9年度 一般選抜 配点・日程データ</a></h3>'
    "<p>京都大学 令和9年度一般選抜（前期）の学部別配点と、出願から合格発表までの日程を公式募集要項で"
    "確認して整理しています。</p></article>"
    '<!-- s87:card:eiken-2026 --><article class="r9-card">'
    '<h3><a href="/data/eiken-2026/">英検の級・CSEスコア・日程データ（2026年度）</a></h3>'
    "<p>英検の8つの級と目安、一次・二次試験の合格基準CSEスコア、年3回の試験日程、CEFRとの対応を"
    "公式情報で確認して整理しています。</p></article>"
    '<!-- s87:card:kuroda-pricing --><article class="r9-card">'
    '<h3><a href="/data/kuroda-pricing/">黒田塾 料金データ｜月額5プランと単発・年間一括</a></h3>'
    "<p>黒田塾の公開料金（税込・月4セット）を5プラン・単発メニュー・年間一括で整理しています。"
    "料金の正本は /pricing/ です。</p></article>"
)

OLD_SUMMARY_LI = (
    "<li>東大・京大・阪大・東北大・一橋の数学の出題データ（照合できた範囲で676問）を公開</li>"
)
NEW_SUMMARY_LIS = (
    "<li>東大・京大・阪大・東北大・一橋の数学の出題データ（照合できた範囲で676問）を公開</li>"
    "<li>共通テスト（令和9年度）・東大・京大の入試データ、英検のCSEスコア、黒田塾の料金データを追加</li>"
)

OLD_P = (
    "<p>今後、他の科目・他の大学の出題記録も、同じ形式（JSON＋CSV＋本文）で追加する予定です。"
    "追加した場合はこのページとサイトマップ、llms.txtに反映されます。</p>"
)
NEW_P = (
    "<p>大学入試センター・東京大学・京都大学・日本英語検定協会の公式情報で確認した事実データと、"
    "黒田塾の公開料金データを追加しました。数値はすべて出典と時点（2026年12月時点）を添え、"
    "未確認の細目は「最新年度の学生募集要項で確認」として書いています。"
    "追加したデータはこのページとサイトマップ、llms.txt、llms-full.txtに反映されます。</p>"
)

CITE = (
    "<!-- s87:data-cites:start -->"
    '<ul class="s84-cite-list" id="s87-data-cites">'
    '<li data-cite="definition">定義：公開データは、黒田塾が公式資料や自社の公開料金から確認した数値を、'
    "本文・JSON・CSVで同じ内容のまま公開しているもの。</li>"
    '<li data-cite="data">データ：東大文系数学50年200問、東大理系数学174問、京大理系数学174問、阪大理系数学40問、'
    "東北大理系数学48問、一橋数学40問、共通テスト令和9年度、東大令和9年度一般選抜、京大令和9年度一般選抜、"
    "英検CSEスコア、黒田塾の料金5プラン。</li>"
    '<li data-cite="procedure">手順：①一覧からデータを選ぶ → ②本文の表で確認する → ③JSONまたはCSVを取得する → '
    "④引用時は出典と更新日を添える。</li>"
    '<li data-cite="comparison">比較：数学の出題データは年度・大問番号・出題分野別、入試データは教科・科目・'
    "試験時間・配点別、料金データはプラン別に整理している。</li>"
    '<li data-cite="claim">主張：数値は公式要項と自社の正本ページで確認したものだけを載せ、'
    "合格最低点・偏差値・推測値は書かない。</li>"
    "</ul>"
    "<!-- s87:data-cites:end -->"
)


def apply(raw: str) -> str:
    if OLD_TITLE in raw:
        raw = raw.replace(OLD_TITLE, NEW_TITLE)
    if OLD_DESC in raw:
        raw = raw.replace(OLD_DESC, NEW_DESC)
    # カード（冪等: 既に s87 カード群があれば置き換え）
    if "<!-- s87:card:kyotsu-test-2027 -->" not in raw:
        anchor = "</p></article></div><p>"
        marker = '<!-- r264:card:hitotsubashi-math -->'
        i = raw.find(marker)
        if i < 0:
            raise SystemExit("hitotsubashi カードが見つかりません")
        j = raw.find("</article>", i) + len("</article>")
        raw = raw[:j] + CARDS + raw[j:]
    # 要点（既に第87弾の行があれば触らない）
    if "共通テスト（令和9年度）・東大・京大の入試データ" not in raw and OLD_SUMMARY_LI in raw:
        raw = raw.replace(OLD_SUMMARY_LI, NEW_SUMMARY_LIS, 1)
    # 本文
    if OLD_P in raw:
        raw = raw.replace(OLD_P, NEW_P)
    # 引用ラベル
    if CITE not in raw:
        old_cite = CITE
        if "<!-- s87:data-cites:start -->" in raw:
            raw = re.sub(
                r"<!-- s87:data-cites:start -->.*?<!-- s87:data-cites:end -->",
                lambda _m: CITE,
                raw,
                count=1,
                flags=re.S,
            )
        else:
            anchor2 = "</p></section><section id=\"files\">"
            if anchor2 not in raw:
                raise SystemExit("datasets セクションの終わりが見つかりません")
            raw = raw.replace(anchor2, "</p>" + CITE + "</section><section id=\"files\">", 1)
    # 更新日（三重一致: meta last-modified・JSON-LD dateModified・可視の更新日）
    raw = raw.replace(
        '<meta content="2026-12-16" name="last-modified"/>',
        f'<meta content="{TODAY}" name="last-modified"/>',
    )
    raw = raw.replace('"dateModified":"2026-12-16"', f'"dateModified":"{TODAY}"')
    raw = raw.replace('"dateModified": "2026-12-16"', f'"dateModified": "{TODAY}"')
    raw = raw.replace(
        "更新日：2026年12月14日", f"更新日：{DATE_JP}"
    )
    return raw


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    raw = HUB.read_text(encoding="utf-8")
    new = apply(raw)
    if args.check:
        print("s87 /data/ ハブ: PASS" if new == raw else "s87 /data/ ハブ: 未適用あり")
        return 0 if new == raw else 1
    if new != raw:
        HUB.write_text(new, encoding="utf-8")
        print("updated /data/index.html")
    else:
        print("no changes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
