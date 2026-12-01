#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r74: GSC実測優先クラスタ (a)東大英語時間配分 (b)記述 (c)E判定 (d)東大リスニング の強化。
表示実績: 東大英語時間配分ページ 28日1,016表示/7.37位/CTR2.36%、記述クエリ390表示0クリック、e判定44表示0クリック、東大リスニング複数クエリ表示あり0クリック。
新規数値・配点は書かない。"""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
PUB = ROOT / "public"
def add(path, block, label):
    p=PUB/path; t=p.read_text(encoding="utf-8")
    if "r74-" in t: raise SystemExit(f"[NG] {label}: already r74")
    if t.count("</main>")!=1: raise SystemExit(f"[NG] {label}: main count")
    p.write_text(t.replace("</main>", block+"</main>",1), encoding="utf-8"); print(label,"ok")

# (a) 東大英語 時間配分: 表記ゆれ3クエリを1節で受け、トップ3狙いの結論+演習手順
add("study-guides/todai-english-time-allocation/index.html",
 '<section id="r74-todai-time-hyoki"><h2>「東大英語 時間配分」「東大 英語 時間配分」「東大英語時間配分」で探す人へ：確認する順番は同じです</h2>'
 "<p>表記がどうであれ、東大英語の時間配分で確認する順番は同じです。まず120分全体の区切り（この記事の配分表）を確認し、次に自分の演習記録で最も時間を超過した大問を1つ特定し、その大問だけ配分を5分単位で調整して次の演習で検証する、という順番が結論です。</p>"
 "<p>配分表をそのまま本番に持ち込んでも、演習で再現できていなければ意味がありません。直近3回の演習について、大問ごとの開始時刻と終了時刻を並べ、超過が繰り返し起きている大問があるかを見てください。超過が1つの大問に集中している場合は解く順番か捨てる判断の問題、全体に広がっている場合は1問あたりの処理速度の問題として、直し方を分けます。形式や試験時間の最新情報は東京大学の公表資料が正本です。</p></section>",
 "todai-time")

# (b) 記述: 390表示0クリック対策。冒頭意図との一致を強める結論節+科目別添削へのハブリンク
add("study-guides/kijutsu-kakenai/index.html",
 '<section id="r74-kijutsu-hub"><h2>記述問題の対策は、科目共通の型を先に作り、科目別の添削で仕上げる</h2>'
 "<p>記述問題が書けない原因は、知識不足よりも、設問の条件を拾う順番と答案の構成の型が決まっていないことにあります。まずこの記事の3段階（条件を拾う・要素を並べる・文章にする）で科目共通の型を作り、そのうえで科目ごとの答案の作法を添削ガイドで確認する順番が結論です。</p>"
 '<p>科目別の進め方：<a href="/study-guides/eigo-kijutsu-tensaku/">英語の記述添削</a>／<a href="/study-guides/kokugo-kijutsu-tensaku/">国語の記述添削</a>／<a href="/study-guides/math-kijutsu-tensaku/">数学の記述添削</a>／<a href="/study-guides/chireki-ronjutsu-tensaku/">地歴の論述添削</a>。二次試験全体の記述対策は<a href="/specialty/nijishiken/">二次試験・記述の専門対策ページ</a>もあわせて確認してください。単発添削は1答案3,000円で、料金は<a href="/pricing/">料金ページ</a>が正本です。</p></section>',
 "kijutsu")

# (c) E判定: e判定表記ゆれ+0クリック対策の結論節
add("study-guides/mock-e-hantei-recovery/index.html",
 '<section id="r74-e-hantei-yomikata"><h2>模試で「e判定」「E判定」と出たときに、最初に確認するのは判定そのものではありません</h2>'
 "<p>模試でE判定（e判定）と表示されたときに最初に確認するのは、判定の文字ではなく、志望校の配点に占める科目ごとの失点の内訳です。合計点の距離が同じでも、配点の大きい科目の基礎で落としている場合と、応用問題だけで落としている場合では、残り期間でやることがまったく変わるためです。</p>"
 "<p>確認の順番は、①科目ごとに「基礎の抜け」「時間不足」「応用不足」のどれで落としたかを分ける、②配点の大きい科目の基礎の抜けから直す単元を科目ごとに1つ決める、③次の模試でその単元が取れたかだけをまず検証する、の3つです。判定基準や合格可能性の数値は模試実施団体の公表情報が正本であり、この記事では個別の数値は扱いません。</p></section>",
 "e-hantei")

# (d) 東大リスニング: 0クリック対策の結論節+時間配分ページへの相互リンク
add("study-guides/todai-listening/index.html",
 '<section id="r74-todai-listening-ketsuron"><h2>東大のリスニング対策は、聞く量を増やす前に「聞き取れなかった理由」を1回ごとに記録する</h2>'
 "<p>東大英語のリスニング対策は、素材の量を増やすことではなく、1回の演習ごとに聞き取れなかった箇所を「音が聞き取れない」「単語を知らない」「意味の処理が追いつかない」の3つに分類して記録することが結論です。分類ができれば、直す練習（音の確認・単語の補充・先読みとメモの型）が自動的に決まります。</p>"
 '<p>リスニングを含む東大英語全体の時間の使い方は<a href="/study-guides/todai-english-time-allocation/">東大英語の時間配分【配分表】</a>で確認してください。本番形式の演習では、リスニングの区切りを全体の配分の中に先に入れておくことが、後半の大問を圧迫しないための前提になります。形式の最新情報は東京大学の公表資料が正本です。</p></section>',
 "todai-listening")

# 内部リンク増強: 東大ピラーと二次ページから受けページへ
add("todai-juku/index.html",
 '<section id="r74-todai-links"><h2>東大英語の時間配分とリスニングは、専用ガイドで演習記録から直す</h2>'
 '<p>東大受験の英語対策では、<a href="/study-guides/todai-english-time-allocation/">東大英語の時間配分【配分表】</a>で120分の区切りを先に決め、<a href="/study-guides/todai-listening/">東大リスニング対策</a>で聞き取れなかった理由の分類から練習を組み立てます。どちらも演習の記録に基づいて直す順番を示したガイドです。</p></section>',
 "todai-juku-links")
add("specialty/nijishiken/index.html",
 '<section id="r74-niji-kijutsu"><h2>記述が書けない場合は、原因の切り分けから始める</h2>'
 '<p>二次試験の記述で手が止まる場合は、<a href="/study-guides/kijutsu-kakenai/">記述問題が書けない原因と対策</a>で「条件を拾う・要素を並べる・文章にする」の3段階に分けて原因を確認してください。科目別の添削ガイドへの入口も同記事にまとめています。</p></section>',
 "nijishiken-links")
print("r74 done")
