#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r68: H2 conclusion sections for todai-listening / weekly-study-plan / kyotsu-1month-left / suisen + CTA cards."""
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
            f'<p class="r68-line-msg">送信される文面：「{msg}」</p>'
            f'<a class="btn btn-line" href="{oa(msg)}" target="_blank" rel="noopener">無料相談を申し込む</a>'
            f'<p>{FIVE}</p></div></section>')
def add_block(path, block, label):
    p=PUB/path; t=p.read_text(encoding="utf-8")
    if block[:60] in t: raise SystemExit(f"[NG] {label}: already present")
    t=once(t,"</main>",block+"</main>",label); p.write_text(t,encoding="utf-8"); print(label,"ok")

sec1=('<section id="r68-todai-listening-ketsuron"><h2>東大英語のリスニング対策は、聞き取りではなく書き取りで弱点を特定する</h2>'
"<p>東大英語のリスニング対策は、聞く回数を増やすのではなく、聞き取れなかった箇所を書き取りで特定し、音と文字のずれを潰していくことが結論です。</p>"
"<p>進め方は、①演習では本番と同じ条件で一度だけ聞き、選択肢の根拠をメモする、②復習では聞き取れなかった文を書き取り、原稿と照らして、単語を知らなかったのか、音のつながりで聞き落としたのか、意味の処理が追いつかなかったのかを分ける、③原因が同じ箇所だけを繰り返し聞く、の3点です。出題形式や配点の詳細は東京大学の公表資料と募集要項が正本です。</p></section>")
add_block("study-guides/todai-listening/index.html", sec1, "todai-listening-sec")

sec2=('<section id="r68-weekly-plan-ketsuron"><h2>受験勉強の計画は、週単位で「やる単元」と「直す単元」を分けて立てる</h2>'
"<p>受験勉強の計画の立て方は、1日の時間割を細かく決めるのではなく、週単位で新しく進める単元と、演習で崩れた単元を直す枠を分けて置くことが結論です。</p>"
"<p>立てる順序は、①志望校の出題範囲と本番までの週数を確認する、②科目ごとに今週進める単元を1つに絞る、③週の終わりに演習の失点を記録し、翌週の「直す単元」を先に決める、の3点です。計画が崩れた週は、遅れを取り戻そうとせず、直す単元を優先して週を組み直します。黒田塾では月額24,000円〜の面談のみプランでも計画の点検を相談できます（料金は /pricing/ が正本）。</p></section>")
add_block("study-guides/weekly-study-plan/index.html", sec2, "weekly-plan-sec")

sec3=('<section id="r68-kyotsu-1month-ketsuron"><h2>共通テストまであと1ヶ月でやることは、新しい範囲ではなく失点の回収に絞る</h2>'
"<p>共通テストまであと1ヶ月の時期にやることは、新しい参考書や範囲に手を広げるのではなく、演習で繰り返し出た失点を科目ごとに回収することに絞ることが結論です。</p>"
"<p>進め方は、①科目ごとに直近の演習の失点を、知識不足・時間配分・読み取りミスの3つに分ける、②残りの週ごとに直す対象を科目あたり1〜2項目に絞る、③本番と同じ時間割で通し演習を行い、開始・終了時刻と見直しの余りを記録する、の3点です。出題形式や日程の詳細は大学入試センターの公表資料が正本です。体調管理のため、直前期に睡眠時間を削る計画は立てないでください。</p></section>")
add_block("study-guides/kyotsu-1month-left/index.html", sec3, "kyotsu-1month-sec")

sec4=('<section id="r68-suisen-maniawanai"><h2>推薦対策が間に合わないと感じたら、出願方式の確認から始める</h2>'
"<p>学校推薦型選抜の対策が間に合わないと感じた場合は、焦って書類を仕上げるのではなく、まず出願方式・校内選考の有無・締切を募集要項と学校の進路指導で確認することが結論です。</p>"
"<p>確認の順序は、①志望校の募集要項で出願資格、専願か併願か、必要書類と締切を確認する、②校内選考がある場合は学校側の締切を先に押さえる、③志望理由書は構成を先に決め、単発添削（1答案3,000円、税込。/pricing/ が正本）など外部の添削は下書きができた段階で使う、の3点です。要件や数値基準は大学・高校で異なるため、募集要項と進路指導が正本であり、本ページでは個別の基準値は示しません。</p></section>")
add_block("specialty/suisen/index.html", sec4, "suisen-sec")

add_block("study-guides/todai-listening/index.html", cta_section("r68-cta-todai-listening","無料相談を希望します。東大英語のリスニング対策について、現在の演習状況を送るので相談したいです。"), "todai-listening-cta")
add_block("study-guides/weekly-study-plan/index.html", cta_section("r68-cta-weekly-plan","無料相談を希望します。受験勉強の計画の立て方について、現在の学習状況を送るので相談したいです。"), "weekly-plan-cta")
add_block("study-guides/kyotsu-1month-left/index.html", cta_section("r68-cta-kyotsu-1month","無料相談を希望します。共通テストまであと1ヶ月の進め方について、現在の演習状況を送るので相談したいです。"), "kyotsu-1month-cta")
print("r68 done")
