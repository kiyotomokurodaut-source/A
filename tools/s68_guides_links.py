#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第68弾: r151の新規ガイド2本への内部リンク補強と、孤立気味の学習ガイドの被リンク底上げ。

    python3 tools/s68_guides_links.py            # 実行（冪等）
    python3 tools/s68_guides_links.py --check    # 書かずに適用状況だけ確認（未適用があれば exit 1）

なぜこの2本か（2026-12-08 03:00枠の調査）:
- `/study-guides/shuchu-sumaho-kankyo/`（集中・スマホ・環境）の被リンクは2本
  （`/study-guides/` と `/study-guides/seiseki-agaranai/` の記事末関連リンクのみ）。
  新規ページの発見性と評価を上げるには、本文からの文脈リンクが要る。
- `/study-guides/sankosho-mondaisyu-susumekata/`（参考書・問題集の進め方）は3本で、
  リンク元が `/study-guides/sogogata-jisseki-nai/`・`/study-guides/sokei-passing-score/` と
  テーマの遠い2本。参考書ルート・赤本・英単語・数学の自力演習から張るほうが妥当。

あわせて、aio #35（被リンク3本未満）4件・#75（学習ガイド被リンク5本未満）14本・
deep #120（本文内被リンク2本未満）を、テーマの近いページからの文脈リンクで解消する。
リンクは「読み手が次に必要とする1本」に限り、本文の主張を補う一文として置く。

線引き:
- `<title>`・H1・料金・合格実績・方針・日付は変えない（r148・r151〜153の再測期間のため）。
- 追加するのは本文中の1段落（`<!-- s68:xlink:* -->` 付き）だけ。アンカーは具体的な語にする。
- 存在しない事実・数値は書かない。書いているのは学習の進め方の一般論だけ。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

ANCHOR_D117 = '<p class="d117-sources">'
ANCHOR_NAV = '<nav aria-label="関連ページ"'

# key, リンク元, リンク先, 本文段落（リンク先のhrefを含む）
LINKS: list[tuple[str, str, str, str]] = [
    # ---- r151新規ガイド① 集中・スマホ・環境（被リンク2 → 9）-------------------
    (
        "shuchu-1",
        "/study-guides/benkyou-shuukan/",
        "/study-guides/shuchu-sumaho-kankyo/",
        "「今日はやる気が出ない」で止まるときは、気持ちを待たずに机の上とスマホの置き場所を"
        "先に決めると動き出せます。集中が切れる原因を環境から整理する手順は"
        '<a href="/study-guides/shuchu-sumaho-kankyo/">勉強に集中できない原因と対策</a>'
        "にまとめています。",
    ),
    (
        "shuchu-2",
        "/study-guides/jishu-kanri/",
        "/study-guides/shuchu-sumaho-kankyo/",
        "自習の管理では、何時間やったかより「集中が切れた回数」を記録すると、直す場所が見えます。"
        "切れた原因の分け方は"
        '<a href="/study-guides/shuchu-sumaho-kankyo/">勉強に集中できない原因と対策</a>'
        "で扱っています。",
    ),
    (
        "shuchu-3",
        "/study-guides/chuugakusei-yaruki/",
        "/study-guides/shuchu-sumaho-kankyo/",
        "中学生のやる気が出ない日は、生活リズムとスマホの使い方に原因が寄ることが多いです。"
        "机に向かう前の環境の整え方は"
        '<a href="/study-guides/shuchu-sumaho-kankyo/">勉強に集中できない原因と対策</a>'
        "にまとめています。",
    ),
    (
        "shuchu-4",
        "/study-guides/yaruki-tatenaoshi/",
        "/study-guides/shuchu-sumaho-kankyo/",
        "やる気を待つ前に、集中を妨げているものを一つ外すほうが早く動き出せます。"
        "スマホ・通知・場所の順での整理は"
        '<a href="/study-guides/shuchu-sumaho-kankyo/">勉強に集中できない原因と対策</a>'
        "で扱っています。",
    ),
    (
        "shuchu-5",
        "/study-guides/taicho-suimin-mental/",
        "/study-guides/shuchu-sumaho-kankyo/",
        "睡眠と生活リズムを整えても集中が続かないときは、日中のスマホの使い方と勉強の区切り方が"
        "影響していることがあります。"
        '<a href="/study-guides/shuchu-sumaho-kankyo/">勉強に集中できない原因と対策</a>'
        "で確かめてください。",
    ),
    (
        "shuchu-6",
        "/study-guides/juken-oya-dekirukoto/",
        "/study-guides/shuchu-sumaho-kankyo/",
        "親ができる環境づくりは、部屋を整えることより「集中が切れる原因を一緒に探す」ことです。"
        '<a href="/study-guides/shuchu-sumaho-kankyo/">勉強に集中できない原因と対策</a>'
        "を読むと、声のかけ方と合わせて具体的になります。",
    ),
    # ---- r151新規ガイド② 参考書・問題集の進め方（被リンク3 → 7）----------------
    (
        "sankosho-route",
        "/daigaku-juken/sankosho-route/",
        "/study-guides/sankosho-mondaisyu-susumekata/",
        "ルートを決めたあとに抜けやすいのが、1冊を仕上げきる前の買い足しです。"
        "1冊を繰り返して修了を判定する進め方は"
        '<a href="/study-guides/sankosho-mondaisyu-susumekata/">参考書と問題集の進め方</a>'
        "で扱っています。",
    ),
    (
        "sankosho-akabon",
        "/study-guides/akabon-kakomon-tsukaikata/",
        "/study-guides/sankosho-mondaisyu-susumekata/",
        "赤本に入る前に、教科書と問題集の1冊が仕上がっているかで復習の効率が変わります。"
        "仕上げの判定の目安は"
        '<a href="/study-guides/sankosho-mondaisyu-susumekata/">参考書と問題集の進め方</a>'
        "にまとめています。",
    ),
    (
        "sankosho-eitango",
        "/study-guides/eitango-teichaku/",
        "/study-guides/sankosho-mondaisyu-susumekata/",
        "英単語も同じで、教材を増やすより1冊の反復回数を決めるほうが定着します。"
        "問題集全体の進め方は"
        '<a href="/study-guides/sankosho-mondaisyu-susumekata/">参考書と問題集の進め方</a>'
        "で整理しています。",
    ),
    (
        "sankosho-math",
        "/study-guides/math-self-solve/",
        "/study-guides/sankosho-mondaisyu-susumekata/",
        "解説が分かるのに自力で解けないときは、問題集を替えるより「同じ問題を何周したか」が効きます。"
        "周回の記録と買い替えの判断は"
        '<a href="/study-guides/sankosho-mondaisyu-susumekata/">参考書と問題集の進め方</a>'
        "で扱っています。",
    ),
    (
        "sankosho-eizo",
        "/study-guides/eizo-jugyo-tsukiaikata/",
        "/study-guides/sankosho-mondaisyu-susumekata/",
        "映像授業で理解したあと、手を動かす問題集を1冊に決められるかで定着が変わります。"
        "教材の絞り方は"
        '<a href="/study-guides/sankosho-mondaisyu-susumekata/">参考書と問題集の進め方</a>'
        "にまとめています。",
    ),
    (
        "sankosho-kyotsu",
        "/study-guides/kyotsu-kakomon/",
        "/study-guides/sankosho-mondaisyu-susumekata/",
        "共通テストの過去問に入る前に、科目ごとの1冊を仕上げておくと演習の意味が出ます。"
        "教材の仕上げ方は"
        '<a href="/study-guides/sankosho-mondaisyu-susumekata/">参考書と問題集の進め方</a>'
        "で確認できます。",
    ),
    # ---- 独学は両方のガイドを1段落で（読み手の次の一手が2つに分かれるため）-----
    (
        "dokugaku-2",
        "/study-guides/dokugaku-susumekata/",
        "/study-guides/shuchu-sumaho-kankyo/ + /study-guides/sankosho-mondaisyu-susumekata/",
        "自宅で独学を進めるときは、教材を1冊に絞ることと、集中できる環境を先に作ることが両輪になります。"
        "1冊の仕上げ方は"
        '<a href="/study-guides/sankosho-mondaisyu-susumekata/">参考書と問題集の進め方</a>'
        "、集中の設計は"
        '<a href="/study-guides/shuchu-sumaho-kankyo/">勉強に集中できない原因と対策</a>'
        "で扱っています。",
    ),
    # ---- 被リンク5本未満の学習ガイド（aio #75・deep #120）----------------------
    (
        "chihou-kokkoritsu",
        "/specialty/chihou-kokkouritsu-juku/",
        "/study-guides/chihou-kokkouritsu-border/",
        "地方国公立は二次試験の配点比率によって、共通テストで必要な得点が変わります。"
        "教科ごとの目安の読み方は"
        '<a href="/study-guides/chihou-kokkouritsu-border/">地方国公立で必要な得点の目安</a>'
        "で確認してください。",
    ),
    (
        "chukou-ikkan-1",
        "/specialty/chukou-ikkan/",
        "/study-guides/chugaku-koritsu-ikkan/",
        "公立中高一貫の適性検査は、私立入試の教科の勉強の延長では届かない範囲が出ます。"
        "対策の組み立て方は"
        '<a href="/study-guides/chugaku-koritsu-ikkan/">公立中高一貫校の適性検査対策</a>'
        "で整理しています。",
    ),
    (
        "chukou-ikkan-2",
        "/chugaku-juken/tekisei-kensa/",
        "/study-guides/chugaku-koritsu-ikkan/",
        "適性検査の準備をいつ始めるかは、私立型の勉強をどこまで続けるかで変わります。"
        "公立中高一貫に絞る場合の対策は"
        '<a href="/study-guides/chugaku-koritsu-ikkan/">公立中高一貫校の適性検査対策</a>'
        "で扱っています。",
    ),
    (
        "juku-itsukara-daigaku",
        "/study-guides/juku-itsukara/",
        "/study-guides/juku-itsukara-daigaku/",
        "「いつから通うか」を学年だけで決めると、始める時期を外しやすいです。"
        "失点の種類から逆算する考え方は"
        '<a href="/study-guides/juku-itsukara-daigaku/">大学受験の塾はいつから通うべきか</a>'
        "で扱っています。",
    ),
    (
        "juku-nantonaku",
        "/study-guides/juku-awanai-sign/",
        "/study-guides/juku-nantonaku/",
        "合わないサインを見つけたら、次は続けるか辞めるかを決める番です。"
        "判断の材料は"
        '<a href="/study-guides/juku-nantonaku/">なんとなく通っている塾の点検</a>'
        "にまとめています。",
    ),
    (
        "kankandoritsu-1",
        "/specialty/kankandoritsu/",
        "/study-guides/kankandoritsu-eigo/",
        "関関同立の英語は4大学で形式が違うため、同じ勉強法では時間配分が合いません。"
        "大学ごとの差は"
        '<a href="/study-guides/kankandoritsu-eigo/">関関同立の英語の対策</a>'
        "で確認できます。",
    ),
    (
        "kankandoritsu-2",
        "/specialty/kankandoritsu-juku/",
        "/study-guides/kankandoritsu-eigo/",
        "塾を選ぶ前に、志望校の英語の形式と今の失点を突き合わせておくと判断が早くなります。"
        "4大学の形式の差は"
        '<a href="/study-guides/kankandoritsu-eigo/">関関同立の英語の対策</a>'
        "にまとめています。",
    ),
    (
        "kankandoritsu-3",
        "/study-guides/kankandoritsu-exam-subjects/",
        "/study-guides/kankandoritsu-eigo/",
        "科目と方式を確かめたら、次は英語の配分です。4大学で形式が違う点は"
        '<a href="/study-guides/kankandoritsu-eigo/">関関同立の英語の対策</a>'
        "で扱っています。",
    ),
    (
        "kankandoritsu-4",
        "/study-guides/kankandoritsu-juku-choosing/",
        "/study-guides/kankandoritsu-eigo/",
        "塾が4大学の形式の差を扱えるかを見る前に、自分がどの形式で点を取るかを決めておくと"
        "比較しやすくなります。"
        '<a href="/study-guides/kankandoritsu-eigo/">関関同立の英語の対策</a>'
        "で配分の決め方を確認してください。",
    ),
    (
        "keio-keizai-1",
        "/specialty/keio-keizai/",
        "/study-guides/keio-keizai-a/",
        "A方式とB方式のどちらで出るかで、英語・数学・小論文の配分が変わります。"
        "3科目の配分の決め方は"
        '<a href="/study-guides/keio-keizai-a/">慶應経済A方式の対策</a>'
        "で扱っています。",
    ),
    (
        "keio-keizai-2",
        "/specialty/keio-shoronbun/",
        "/study-guides/keio-keizai-a/",
        "小論文は配分を決めてから書き始めると安定します。慶應経済A方式での小論文の位置づけは"
        '<a href="/study-guides/keio-keizai-a/">慶應経済A方式の対策</a>'
        "で確認できます。",
    ),
    (
        "keio-law",
        "/specialty/keio-hogaku/",
        "/study-guides/keio-law/",
        "法学部は英語と地歴に論述を足した3本柱で組み立てます。科目ごとの配分は"
        '<a href="/study-guides/keio-law/">慶應法学部の対策</a>'
        "にまとめています。",
    ),
    (
        "keio-sho",
        "/study-guides/waseda-sho-math/",
        "/study-guides/keio-sho-a/",
        "商学部の数学は、私立文系でも差がつく科目です。慶應商学部A方式で数学をどう使うかは"
        '<a href="/study-guides/keio-sho-a/">慶應商学部A方式の対策</a>'
        "で確認できます。",
    ),
    (
        "koukou-chu1-chu2-1",
        "/study-guides/koukou-naishin/",
        "/study-guides/koukou-chu1-chu2/",
        "中1・中2のうちは当日点より内申の土台づくりが先に効きます。学年ごとの準備は"
        '<a href="/study-guides/koukou-chu1-chu2/">中1・中2の準備</a>'
        "で整理しています。",
    ),
    (
        "koukou-chu1-chu2-2",
        "/study-guides/naishin-agekata/",
        "/study-guides/koukou-chu1-chu2/",
        "内申を上げる順番を決める前に、中1・中2で何を積むかを押さえると遠回りが減ります。"
        '<a href="/study-guides/koukou-chu1-chu2/">中1・中2の準備</a>'
        "で学年ごとの優先を確認してください。",
    ),
    (
        "koukou-chu1-chu2-3",
        "/study-guides/koukou-chu3-aki/",
        "/study-guides/koukou-chu1-chu2/",
        "中3の秋に伸びないときは、中1・中2の積み残しが原因のことがあります。学年ごとの土台は"
        '<a href="/study-guides/koukou-chu1-chu2/">中1・中2の準備</a>'
        "にまとめています。",
    ),
    (
        "kyodai-tokushoku",
        "/specialty/kyodai-juku/",
        "/study-guides/kyodai-tokushoku/",
        "京大特色入試は学部ごとに選考が違うため、募集要項と書類から逆算して準備します。"
        "方式の違いは"
        '<a href="/study-guides/kyodai-tokushoku/">京大特色入試の対策</a>'
        "で扱っています。",
    ),
    (
        "kyotsu-juku-hitsuyo",
        "/study-guides/kyotsu-6weeks-student/",
        "/study-guides/kyotsu-juku-hitsuyo/",
        "残り6週間で塾を使うかどうかは、伸ばす科目と演習量で決まります。判断の材料は"
        '<a href="/study-guides/kyotsu-juku-hitsuyo/">共通テスト対策に塾は必要か</a>'
        "にまとめています。",
    ),
    (
        "online-demerit-1",
        "/study-guides/juku-ikenai-online/",
        "/study-guides/online-juku-demerit/",
        "理由を分けてオンラインで埋める前に、オンライン側の弱点も知っておくと選び間違えません。"
        '<a href="/study-guides/online-juku-demerit/">オンライン塾のデメリット</a>'
        "で4つ確認できます。",
    ),
    (
        "online-demerit-2",
        "/study-guides/online-vs-taimen/",
        "/study-guides/online-juku-demerit/",
        "向き不向きを比べたあとは、オンライン側の弱点をどこまで許容できるかで決まります。"
        '<a href="/study-guides/online-juku-demerit/">オンライン塾のデメリット</a>'
        "に4つまとめています。",
    ),
    (
        "online-demerit-3",
        "/online-tutoring/",
        "/study-guides/online-juku-demerit/",
        "オンライン個別指導を選ぶ前に、通信環境・質問のしやすさ・生活リズムの3点は確認してください。"
        "よくある弱点は"
        '<a href="/study-guides/online-juku-demerit/">オンライン塾のデメリット</a>'
        "で扱っています。",
    ),
]

MARK = "<!-- s68:xlink:{key} -->"


def page_path(rel: str) -> Path:
    return PUBLIC / (rel.lstrip("/") + "/index.html" if rel != "/" else "index.html")


def main_span(html: str) -> tuple[int, int]:
    start = html.find("<main")
    end = html.find("</main>", start)
    return start, end


def insert(html: str, mark: str, paragraph: str) -> str:
    """本文（main）内の決まった位置に段落を差し込む。"""
    start, end = main_span(html)
    if start < 0 or end < 0:
        raise SystemExit("main が見つからないページがある")
    body = html[start:end]
    for anchor in (ANCHOR_D117, ANCHOR_NAV):
        i = body.find(anchor)
        if i >= 0:
            at = start + i
            return html[:at] + mark + paragraph + html[at:]
    return html[:end] + mark + paragraph + html[end:]


def validate() -> None:
    seen = set()
    for key, src, dst, text in LINKS:
        if key in seen:
            raise SystemExit(f"key 重複: {key}")
        seen.add(key)
        if not page_path(src).is_file():
            raise SystemExit(f"リンク元がない: {src}")
        for target in re.findall(r'href="(/[^"]*)"', text):
            if not page_path(target).is_file():
                raise SystemExit(f"リンク先がない: {target} ({key})")
        if "こちら" in re.sub(r"<[^>]+>", "", text):
            raise SystemExit(f"汎用アンカーが入っている: {key}")
        if src.rstrip("/") in {t.rstrip("/") for t in re.findall(r'href="(/[^"]*)"', text)}:
            raise SystemExit(f"自己リンク: {key}")
        # 宣言したリンク先が段落に入っていること
        for d in dst.split(" + "):
            if f'href="{d}"' not in text:
                raise SystemExit(f"リンク先のhrefが本文にない: {key} {d}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="書かずに未適用だけ表示")
    args = ap.parse_args()
    validate()

    would = 0
    for key, src, dst, text in LINKS:
        path = page_path(src)
        html = path.read_text(encoding="utf-8")
        mark = MARK.format(key=key)
        if mark in html:
            print(f"  skip (already): {key} {src}")
            continue
        start, end = main_span(html)
        body = html[start:end]
        dup = [d for d in dst.split(" + ") if f'href="{d}"' in body]
        if dup:
            print(f"  skip (本文に既存リンク): {key} {src} -> {dup}")
            continue
        if args.check:
            print(f"  would apply: {key} {src} -> {dst}")
            would += 1
            continue
        path.write_text(insert(html, mark, f"<p>{text}</p>"), encoding="utf-8")
        print(f"  applied: {key} {src} -> {dst}")

    print(f"対象 {len(LINKS)}件 / 未適用 {would}")
    if args.check and would:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
