#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第69弾-4b: `/terms/`（受験用語辞典）への文脈リンクを主要ページから張り、発見性を上げる。

    python3 tools/s69_terms_links.py            # 実行（冪等）
    python3 tools/s69_terms_links.py --check    # 書かずに適用状況だけ確認（未適用があれば exit 1）

なぜやるか（2026-12-08 の実測）:
- /terms/ 配下72ページの被リンクは各5〜10本あるが、そのほぼ全部が /terms/ の索引と兄弟用語からのもの。
  サイト全体で /terms/ へ張られているリンクは24本しかなく、ガイド・ハブからは事実上つながっていない。
  GSCで /terms/ の37ページが「クロール済み・インデックス未登録」だったのは、この孤立した構造が理由と考えられる。
- 用語の意味を本文で1回だけ参照する形にして、読み手がその場で定義を確認できるようにする。
  リンクは「この記事を読む人が、次に意味を確かめたい語」に限る。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

ANCHOR_D117 = '<p class="d117-sources">'
ANCHOR_NAV = '<nav aria-label="関連ページ"'

# source, 段落html（/terms/ へのリンクを1本以上）
LINKS: list[tuple[str, str]] = [
    ("study-guides/shibou-riyusho",
     "志望理由書は、出願書類の一部として出願要件や様式の条件とセットで扱われます。"
     "出願書類全体の構成は"
     '<a href="/terms/shutsugan-shorui/">受験用語辞典の「出願書類一式」</a>'
     "で確認できます。"),
    ("study-guides/hyotei-heikin",
     "評定は、観点別評価を総合して決まり、指導要録に記録されます。"
     "評定が決まる仕組みは"
     '<a href="/terms/kanten-betsu-hyoka/">観点別評価</a>と'
     '<a href="/terms/shido-yoroku/">指導要録</a>'
     "で確認できます。"),
    ("study-guides/kounai-senko",
     "校内選考で推薦者が決まったあとは、大学の出願手続きに移ります。"
     "推薦の方式ごとの違いは"
     '<a href="/terms/shiteiko-suisen/">指定校推薦</a>と'
     '<a href="/terms/kobosei-suisen/">公募制推薦</a>'
     "の定義で整理できます。"),
    ("specialty/suisen",
     "推薦・総合型の対策に入る前に、方式の名前と要件をそろえておくと迷いません。"
     "用語の意味は"
     '<a href="/terms/gakko-suisen-gata/">学校推薦型選抜</a>・'
     '<a href="/terms/kobosei-suisen/">公募制推薦</a>・'
     '<a href="/terms/shutsugan-yoken/">出願要件</a>'
     "で確認できます。"),
    ("specialty/sogogata",
     "総合型選抜で使われる評価の言葉は、要項ごとに定義が違います。"
     "用語の意味は"
     '<a href="/terms/sogogata-senbatsu/">総合型選抜</a>と'
     '<a href="/terms/tamenteki-hyoka/">多面的・総合的評価</a>'
     "で確認できます。"),
    ("study-guides/mensetsu-taisaku",
     "面接の準備では、口頭試問やグループディスカッションとの違いを先に押さえます。"
     "それぞれの定義は"
     '<a href="/terms/koto-shimon/">口頭試問</a>・'
     '<a href="/terms/group-discussion/">グループディスカッション</a>・'
     '<a href="/terms/mensetsu-card/">面接カード</a>'
     "で確認できます。"),
    ("study-guides/shoronbun-kakikata",
     "小論文は、出願後にテーマが示される課題小論文として出る場合もあります。"
     "形式の違いは"
     '<a href="/terms/shoronbun/">小論文</a>と'
     '<a href="/terms/kadai-shoronbun/">課題小論文</a>'
     "の定義で整理できます。"),
    ("specialty/tsushin-kou",
     "通信制・定時制から大学受験を考える場合、卒業資格の取り方が先に来ます。"
     "制度の言葉は"
     '<a href="/terms/tsushinsei-koko/">通信制高校</a>・'
     '<a href="/terms/tanisei/">単位制</a>・'
     '<a href="/terms/schooling/">スクーリング</a>'
     "で確認できます。"),
    ("study-guides/kyotsu-riyo-nyushi",
     "共通テスト利用の方式を読むときは、得点の使い方が方式ごとに違う点に注意します。"
     "用語の意味は"
     '<a href="/terms/kyotsu-riyo/">共通テスト利用入試</a>・'
     '<a href="/terms/nijidankai-senbatsu/">二段階選抜</a>・'
     '<a href="/terms/keisha-haiten/">傾斜配点</a>'
     "で確認できます。"),
    ("study-guides/heiganko-kimekata",
     "併願を組むときは、合格後の手続きと繰り上げの扱いまで決めておきます。"
     "用語の意味は"
     '<a href="/terms/heigan/">併願</a>・'
     '<a href="/terms/hoketsu-gokaku/">補欠合格</a>・'
     '<a href="/terms/nyuugaku-tetsuzuki/">入学手続</a>'
     "で確認できます。"),
    ("study-guides/gokaku-happyo-tetsuzuki",
     "合格発表のあとは、正規合格・補欠・繰り上げで手続きの期限が変わります。"
     "それぞれの意味は"
     '<a href="/terms/seiki-gokaku/">正規合格</a>・'
     '<a href="/terms/kuriage-gokaku/">繰り上げ合格</a>'
     "で確認できます。"),
    ("specialty/kaigai",
     "海外在住・帰国生の出願では、日本の高校とは書類の揃え方が変わります。"
     "用語の意味は"
     '<a href="/terms/kikokusei-nyushi/">帰国生入試</a>と'
     '<a href="/terms/seiseki-shomeisho/">成績証明書</a>'
     "で確認できます。"),
    ("study-guides/koubo-suisen-taisaku",
     "公募制推薦では、活動実績をどう書くかが書類の中心になります。"
     "用語の意味は"
     '<a href="/terms/kobosei-suisen/">公募制推薦</a>と'
     '<a href="/terms/katsudo-jisseki/">活動実績</a>'
     "で確認できます。"),
    ("study-guides/sogogata-jisseki-nai",
     "活動が少ない場合でも、探究学習やポートフォリオの記録は書類の材料になります。"
     "用語の意味は"
     '<a href="/terms/portfolio/">ポートフォリオ</a>と'
     '<a href="/terms/tankyu-gakushu/">探究学習</a>'
     "で確認できます。"),
    ("study-guides/shiteikou-hyotei-tarinai",
     "指定校の基準に届かない場合、公募制や総合型へ切り替える判断が要ります。"
     "方式の違いは"
     '<a href="/terms/shiteiko-suisen/">指定校推薦</a>と'
     '<a href="/terms/kobosei-suisen/">公募制推薦</a>'
     "で確認できます。"),
    ("study-guides/chugaku-koritsu-ikkan",
     "公立中高一貫の適性検査は、私立の教科入試とは別の形式です。"
     "検査の位置づけは"
     '<a href="/terms/tekisei-kensa/">適性検査</a>'
     "の定義で確認できます。"),
    ("study-guides/naishin-keisan",
     "中学の内申点と、高校の評定平均は別の言葉です。"
     "違いは"
     '<a href="/terms/naishin-ten/">内申点</a>と'
     '<a href="/terms/hyotei-heikin/">評定平均</a>'
     "の定義で確認できます。"),
    ("study-guides/futoko-daigaku-juken",
     "不登校から大学受験を目指す場合、高卒認定という選択肢もあります。"
     "制度の意味は"
     '<a href="/terms/kosotsu-nintei/">高卒認定</a>と'
     '<a href="/terms/futoko/">不登校</a>'
     "で確認できます。"),
    ("university-exam",
     "入試の方式名と手続きの言葉は、年度ごとの要項で定義が変わります。"
     "基本の意味は"
     '<a href="/terms/kyotsu-riyo/">共通テスト利用入試</a>・'
     '<a href="/terms/heigan/">併願</a>・'
     '<a href="/terms/nyuugaku-tetsuzuki/">入学手続</a>'
     "で確認できます。"),
    ("study-guides/kounin-daigaku-juken",
     "推薦で出願する場合、校内選考と出願要件のどちらを先に満たすかで準備の順番が変わります。"
     "用語の意味は"
     '<a href="/terms/kounai-senko/">校内選考</a>と'
     '<a href="/terms/shutsugan-yoken/">出願要件</a>'
     "で確認できます。"),
]


def page_path(url: str) -> Path:
    return PUBLIC / url.strip("/") / "index.html"


def insert_paragraph(html: str, mark: str, paragraph: str) -> str:
    start = html.find("<main")
    end = html.find("</main>", start)
    if start < 0 or end < 0:
        raise SystemExit("main が見つからないページがある")
    body = html[start:end]
    for anchor in (ANCHOR_D117, ANCHOR_NAV):
        i = body.find(anchor)
        if i >= 0:
            at = start + i
            return html[:at] + mark + paragraph + html[at:]
    return html[:end] + mark + paragraph + html[end:]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    todo = 0
    terms_before = 0
    for src, text in LINKS:
        p = page_path(src)
        if not p.is_file():
            print(f" ! リンク元がない: /{src}/", file=sys.stderr)
            return 1
        h = p.read_text(encoding="utf-8")
        if '<!-- s69:terms-link -->' in h:
            continue
        todo += 1
        if args.check:
            continue
        new = insert_paragraph(h, "<!-- s69:terms-link -->", f"<p>{text}</p>")
        p.write_text(new, encoding="utf-8")

    # 実測: /terms/ への外部からの被リンク数
    total = 0
    for f in PUBLIC.rglob("*.html"):
        rel = str(f.relative_to(PUBLIC))
        if rel.startswith("terms/"):
            continue
        h = f.read_text(encoding="utf-8")
        total += h.count('href="/terms/') - h.count('href="/terms/"')
    print(f"/terms/ への文脈リンク: 対象 {len(LINKS)}本 / 今回 {todo} / サイト全体の /terms/ 被リンク {total}")
    if args.check:
        return 0 if todo == 0 else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
