#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r67: H2 conclusion sections for kyotsu-english-time / kakomon-start-timing / futoukou + CTA cards."""
import pathlib
from urllib.parse import quote
ROOT = pathlib.Path(__file__).resolve().parents[1]
PUB = ROOT / "public"
OA = "https://line.me/R/oaMessage/%40670gzfpd/?"
FIVE = "通話なしでOK／無理な勧誘なし／返信は原則24時間以内／送信文面は入力済みです／相談だけでもOKです。"
def oa(msg): return OA + quote(msg, safe="")
def once(t, old, new, label):
    n=t.count(old)
    if n!=1: raise SystemExit(f"[NG] {label}: anchor {n}")
    return t.replace(old,new,1)
def cta_section(sid, msg):
    return (f'<section id="{sid}"><div class="cta-box"><h2>LINEで相談する（文面は入力済みです）</h2>'
            f'<p>押すと、次の文面が入力された状態でLINEが開きます。内容を確認してから送信してください。</p>'
            f'<p class="r67-line-msg">送信される文面：「{msg}」</p>'
            f'<a class="btn btn-line" href="{oa(msg)}" target="_blank" rel="noopener">無料相談を申し込む</a>'
            f'<p>{FIVE}</p></div></section>')
def add_before_mainend(path, block, label):
    p=PUB/path; t=p.read_text(encoding="utf-8")
    sid=block.split('id="',1)[1].split('"',1)[0]
    if sid in t: raise SystemExit(f"[NG] {label}: already r67")
    t=once(t,"</main>",block+"</main>",label); p.write_text(t,encoding="utf-8"); print(label,"ok")
def add_block(path, block, label):
    p=PUB/path; t=p.read_text(encoding="utf-8")
    if block[:60] in t: raise SystemExit(f"[NG] {label}: already present")
    t=once(t,"</main>",block+"</main>",label); p.write_text(t,encoding="utf-8"); print(label,"ok")

sec1=('<section id="r67-kyotsu-eigo-ketsuron"><h2>共通テスト英語の時間配分は、リーディングとリスニングを分けて先に区切る</h2>'
"<p>共通テスト英語の時間配分は、解きながら調整するのではなく、リーディングとリスニングを分けて、開始前に大問ごとの区切りと見直しの時間を先に決めることが結論です。</p>"
"<p>進め方は、演習のたびに大問ごとの開始・終了時刻を記録し、時間切れになった大問だけを対象に、読む順番と1問にかける上限を見直します。配点や出題形式の詳細は大学入試センターの公表資料が正本であり、学校や模試の形式に合わせて区切りを調整します。区切りを守れなかった場合は、次の大問の開始時刻を優先し、未完の問題は印を付けて後回しにします。</p></section>")
add_block("study-guides/kyotsu-english-time/index.html", sec1, "kyotsu-eigo-sec")

sec2=('<section id="r67-kakomon-ketsuron"><h2>過去問は、基礎の確認が終わった科目から解き始める</h2>'
"<p>過去問を解き始める時期は、暦で一律に決めるのではなく、志望校の基礎範囲の確認が終わった科目から順に始めることが結論です。</p>"
"<p>判断の順序は、①志望校の出題範囲と形式を募集要項と大学の公表資料で確認する、②演習では本番と同じ時間で解き、開始・終了時刻と失点の理由を記録する、③解き直しでは知識不足か、時間配分か、読み取りかを分けて次の学習に戻す、の3点です。開始が遅れた科目は、年度数を増やす前に1年度分を解いて直すサイクルを優先します。</p></section>")
add_block("study-guides/kakomon-start-timing/index.html", sec2, "kakomon-sec")

sec3=('<section id="r67-futoukou-support"><h2>不登校・通信制高校からの大学受験は、出席状況ではなく現在の学習位置から計画する</h2>'
"<p>不登校や通信制高校からの大学受験は、出席状況で可能性を決めるのではなく、現在の学習位置と志望校の出願要件を確認してから計画を組むことが結論です。</p>"
"<p>確認の順序は、①志望校の募集要項で出願資格と選抜方法を確認する、②現在の学習位置を科目ごとに点検し、戻る単元を絞る、③学習の進め方と相談の頻度を無理のない形で決める、の3点です。要件や日程は大学・年度で異なるため、募集要項が正本です。黒田塾はオンライン専業で、代表の黒田清友が一人で担当します。</p></section>")
add_block("specialty/futoukou-tsushin/index.html", sec3, "futoukou-sec")

add_before_mainend("for-parents/index.html", cta_section("r67-cta-parents","無料相談を希望します。保護者として、お子さまの学年と志望校を送るので相談したいです。"), "parents-cta")
add_before_mainend("study-guides/kyotsu-english-time/index.html", cta_section("r67-cta-kyotsu-eigo","無料相談を希望します。共通テスト英語の時間配分について、現在の演習状況を送るので相談したいです。"), "kyotsu-eigo-cta")
add_before_mainend("specialty/futoukou-tsushin/index.html", cta_section("r67-cta-futoukou","無料相談を希望します。不登校・通信制高校からの大学受験について、現在の状況を送るので相談したいです。"), "futoukou-cta")
print("r67 done")
