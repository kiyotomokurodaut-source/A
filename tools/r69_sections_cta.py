#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r69: H2 conclusion sections for kyotsu-math-time / mock-e-hantei / gap-year / kou1-kou2 + CTA cards."""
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
            f'<p class="r69-line-msg">送信される文面：「{msg}」</p>'
            f'<a class="btn btn-line" href="{oa(msg)}" target="_blank" rel="noopener">無料相談を申し込む</a>'
            f'<p>{FIVE}</p></div></section>')
def add_block(path, block, label):
    p=PUB/path; t=p.read_text(encoding="utf-8")
    if block[:60] in t: raise SystemExit(f"[NG] {label}: already present")
    t=once(t,"</main>",block+"</main>",label); p.write_text(t,encoding="utf-8"); print(label,"ok")

sec1=('<section id="r69-kyotsu-math-time-ketsuron"><h2>共通テスト数学の時間配分は、大問ごとに上限時間を先に決めてから解く</h2>'
"<p>共通テスト数学の時間配分は、解きながら調整するのではなく、大問ごとに使う上限時間を先に決め、上限を超えたら印を付けて次へ進むことが結論です。</p>"
"<p>決め方は、①通し演習で大問ごとの所要時間を記録する、②本番では得意な大問から上限時間を設定し、残り時間を最後の見直し用に残す、③演習のたびに上限を超えた大問だけ原因（計算・方針・読み取り）を分けて直す、の3点です。試験時間・出題形式の詳細は大学入試センターの公表資料が正本です。</p></section>")
add_block("study-guides/kyotsu-math-time/index.html", sec1, "kyotsu-math-time-sec")

sec2=('<section id="r69-mock-e-ketsuron"><h2>E判定からの挽回は、判定ではなく科目ごとの失点の内訳から計画する</h2>'
"<p>E判定からの挽回は、判定そのものに一喜一憂するのではなく、科目ごとの失点が知識不足か、時間配分か、基礎の抜けかを分けて、直す単元を絞ることが結論です。</p>"
"<p>進め方は、①直近の模試で科目ごとに失点の原因を3つに分ける、②志望校の出題範囲と照らして優先する単元を科目あたり1つに絞る、③次の模試までにその単元だけを演習で確認する、の3点です。判定の基準や合格可能性の数値は模試の運営会社ごとに異なるため、本ページでは個別の基準値は示しません。</p></section>")
add_block("study-guides/mock-e-hantei-recovery/index.html", sec2, "mock-e-sec")

sec3=('<section id="r69-gap-year-ketsuron"><h2>浪人でオンライン塾を選ぶ場合は、授業より週ごとの計画点検があるかで判断する</h2>'
"<p>浪人生がオンラインの塾を選ぶ場合は、授業の量ではなく、週ごとに計画と演習の崩れを点検し直せる仕組みがあるかで判断することが結論です。</p>"
"<p>確認する点は、①週単位で進める単元と直す単元を分けて計画できるか、②模試や過去問の失点を次の週の計画に反映できるか、③生活リズムが崩れた週に計画を組み直す相談ができるか、の3点です。黒田塾では月額24,000円〜の面談のみプランでも計画の点検を相談できます（料金は /pricing/ が正本）。</p></section>")
add_block("study-guides/gap-year-study-plan/index.html", sec3, "gap-year-sec")

sec4=('<section id="r69-kou2-juku-ketsuron"><h2>高2から塾を始める場合は、受験勉強の開始ではなく基礎の抜けの点検から始める</h2>'
"<p>高2で塾を始める場合は、いきなり受験用の演習に入るのではなく、英語と数学を中心に基礎の抜けを点検し、学校の進度と並行して直す単元を決めることが結論です。</p>"
"<p>進め方は、①英語は単語と文法、数学は既習単元の計算と基本問題で抜けを確認する、②学校の授業と重なる単元は学校優先で復習する、③高2の終わりまでに志望校の方向と受験科目を確認する、の3点です。開始時期の正解は一律ではなく、現在の学習位置によって異なります。</p></section>")
add_block("specialty/kou1-kou2/index.html", sec4, "kou1-kou2-sec")

add_block("study-guides/kyotsu-math-time/index.html", cta_section("r69-cta-kyotsu-math-time","無料相談を希望します。共通テスト数学の時間配分について、現在の演習状況を送るので相談したいです。"), "kyotsu-math-time-cta")
add_block("study-guides/mock-e-hantei-recovery/index.html", cta_section("r69-cta-mock-e","無料相談を希望します。模試のE判定からの挽回について、現在の成績状況を送るので相談したいです。"), "mock-e-cta")
add_block("study-guides/gap-year-study-plan/index.html", cta_section("r69-cta-gap-year","無料相談を希望します。浪人でのオンライン学習計画について、現在の学習状況を送るので相談したいです。"), "gap-year-cta")
print("r69 done")
