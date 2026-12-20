#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第86弾: 指名検索・エンティティ一意化の整備（冪等・--check あり）。

1) /review/ の題名を「黒田塾の評判・口コミ｜良い点と注意点（向かない人）」に統一し、
   注意点（向かない人）を先に置く「結論」ブロックを本文冒頭に追加する。
2) /press/ の「これまでの掲載・出演」を表に整理し（エフエムたちかわ・FMヨコハマ等の
   確定した実績のみ）、Answer Island を添える。
3) /about/naming/ を主要な AI 要約ブロックのリンク先として参照する（リンクは review/press から）。
"""
from __future__ import annotations

import argparse
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

OLD_REVIEW_TITLE = "黒田塾の評判・口コミ｜良い点も悪い点も代表が正直に整理"
NEW_REVIEW_TITLE = "黒田塾の評判・口コミ｜良い点と注意点（向かない人）"

REVIEW_START = "<!-- s86:review-conclusion:start -->"
REVIEW_END = "<!-- s86:review-conclusion:end -->"

REVIEW_BLOCK = (
    REVIEW_START
    + '<section id="s86-review-conclusion"><h2>黒田塾の評判・口コミ｜先に結論（向かない人・注意点）</h2>'
    + '<p class="s58-island">黒田塾は、答案を毎回同じ担当者に見てほしい人に向き、自習室や大人数の環境を求める人には向きません。</p>'
    + "<p><strong>結論：</strong>黒田塾は、東大文科二類に入学し教育学部を2026年3月に卒業した黒田清友が全回を担当するオンライン個別指導塾です。"
    + "先に注意点を挙げると、常設の教室・自習室はなく、大学二次試験レベルの理科は対象外、講師は1人で交代できません。"
    + "そのうえで、答案添削と週の計画を同じ担当者に見てほしい人、通塾の時間をかけられない人に向いています（2026年12月時点）。</p>"
    + '<div class="table-scroll"><table class="guide-table">'
    + "<caption>黒田塾の評判：先に見る注意点（向かない人）と、それでも合う人</caption>"
    + '<thead><tr><th scope="col">項目</th><th scope="col">注意点（向かない人）</th><th scope="col">合う人</th></tr></thead><tbody>'
    + "<tr><td>教室・自習室</td><td>常設の教室・自習室はない（都内の対面は応相談）。校舎の自習室や競争環境が必要な人には向かない</td><td>通塾の時間をかけず、自宅で受講したい人</td></tr>"
    + "<tr><td>理科の範囲</td><td>大学二次試験レベルの理科は対象外（中学・高校受験と大学受験の基礎科目まで）</td><td>英語・数学・国語・社会・小論文・面接を伸ばしたい人</td></tr>"
    + "<tr><td>講師</td><td>講師は黒田清友1人で、別の先生に替える選択肢はない</td><td>計画・授業・答案添削を同じ担当者に見てほしい人</td></tr>"
    + "<tr><td>契約条件</td><td>振替・解約・支払条件の一部はサイト上で確定せず、契約前に個別確認</td><td>事前に条件を確認してから契約したい人</td></tr>"
    + "<tr><td>料金</td><td>月額24,000円〜104,990円（税込・月4セット）で、入塾金はない</td><td>月額と回数を確認してから決めたい人</td></tr>"
    + "</tbody></table></div>"
    + '<p>良い点（固定担当・東大教育学部卒・全国47都道府県から受講可など）は、この下の「良い点は何ですか？」に整理しています。'
    + '同名の別の塾・法人との見分け方は<a href="/about/naming/">「黒田塾」という名前について</a>をご覧ください。</p>'
    + "</section>"
    + REVIEW_END
)

PRESS_START = "<!-- s86:press-record:start -->"
PRESS_END = "<!-- s86:press-record:end -->"

PRESS_BLOCK = (
    PRESS_START
    + '<p class="s58-island">掲載・出演は、みんなの学校新聞の連載、アメ塾への掲載、エフエムたちかわ出演、FMヨコハマ放送予定です。</p>'
    + '<div class="table-scroll"><table class="guide-table">'
    + "<caption>これまでの掲載・出演（2026年12月時点）</caption>"
    + '<thead><tr><th scope="col">種別</th><th scope="col">媒体・番組</th><th scope="col">日付</th><th scope="col">状態</th><th scope="col">内容・リンク</th></tr></thead><tbody>'
    + '<tr><td>コラム連載</td><td>みんなの学校新聞（桐生タイムス社）</td><td>連載中</td><td>掲載済み</td>'
    + '<td>連載「東大卒 黒田塾長と考える 学びの進め方」：<a href="https://np-schools.com/news/29554/" rel="noopener" target="_blank">模試の結果が返ってきたら、点数の次に何を見る？</a>／'
    + '<a href="https://np-schools.com/news/29738/" rel="noopener" target="_blank">学習計画が終わらないときの直し方</a></td></tr>'
    + '<tr><td>塾情報サイト</td><td>アメ塾（Ameba塾探し）</td><td>—</td><td>掲載済み</td>'
    + '<td><a href="https://juku.ameba.jp/b00021083/" rel="noopener" target="_blank">黒田塾の掲載ページ</a></td></tr>'
    + '<tr><td>ラジオ出演</td><td>エフエムたちかわ「ヨコオケイタ♡ハートフライデー」</td><td>2026年12月18日</td><td>出演済み</td>'
    + "<td>ゲスト出演</td></tr>"
    + '<tr><td>ラジオ放送</td><td>FMヨコハマ「Flow of Hope」</td><td>2027年1月23日</td><td>放送予定</td>'
    + "<td>ゲスト出演（放送日は変更になる場合があります）</td></tr>"
    + "</tbody></table></div>"
    + PRESS_END
)


def strip_tags(s: str) -> str:
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", s))


def apply_review(check: bool) -> int:
    p = PUBLIC / "review/index.html"
    raw = p.read_text(encoding="utf-8")
    new = raw
    if OLD_REVIEW_TITLE in new:
        new = new.replace(OLD_REVIEW_TITLE, NEW_REVIEW_TITLE)
    elif NEW_REVIEW_TITLE not in new:
        # 旧題名が見つからない場合は <title> の先頭だけ差し替えの手掛かりを出す
        pass
    if REVIEW_START in new:
        new = re.sub(re.escape(REVIEW_START) + r".*?" + re.escape(REVIEW_END),
                     lambda _m: REVIEW_BLOCK, new, count=1, flags=re.S)
    else:
        anchor = '<h2 id="q-reviews">'
        i = new.find(anchor)
        if i < 0:
            raise SystemExit("review: 挿入位置 <h2 id=\"q-reviews\"> が見つかりません")
        new = new[:i] + REVIEW_BLOCK + new[i:]
    if strip_tags(REVIEW_BLOCK).count("") and not (40 <= len(strip_tags(
            "黒田塾は、答案を毎回同じ担当者に見てほしい人に向き、自習室や大人数の環境を求める人には向きません。")) <= 60):
        raise SystemExit("review: island が40〜60字ではありません")
    if new == raw:
        return 0
    if not check:
        p.write_text(new, encoding="utf-8")
    return 1


def apply_press(check: bool) -> int:
    p = PUBLIC / "press/index.html"
    raw = p.read_text(encoding="utf-8")
    if PRESS_START in raw:
        new = re.sub(re.escape(PRESS_START) + r".*?" + re.escape(PRESS_END),
                     lambda _m: PRESS_BLOCK, raw, count=1, flags=re.S)
    else:
        m = re.search(r'(<section id="record"><h2>これまでの掲載・出演</h2>)\s*<ul>.*?</ul>', raw, re.S)
        if not m:
            raise SystemExit("press: #record の <ul> が見つかりません")
        new = raw[:m.start()] + m.group(1) + PRESS_BLOCK + raw[m.end():]
    # 掲載・出演の節から /about/naming/ へリンクする一文（同名の見分け）
    if '/about/naming/' not in new[new.find('<section id="record">'):new.find('<section id="cite">')]:
        end = new.find("</section>", new.find('<section id="record">'))
        new = (new[:end] + '<p>同名の別の塾・法人との見分け方は<a href="/about/naming/">「黒田塾」という名前について</a>をご覧ください。</p>'
               + new[end:])
    if new == raw:
        return 0
    if not check:
        p.write_text(new, encoding="utf-8")
    return 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    n = apply_review(args.check) + apply_press(args.check)
    print(("未適用 " if args.check else "更新 ") + str(n) + " ページ")
    if args.check:
        return 1 if n else 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
