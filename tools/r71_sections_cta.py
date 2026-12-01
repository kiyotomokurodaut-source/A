#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r71: H2 conclusion sections for sogogata / shoronbun / kyotsu-test / hyotei-heikin + CTA cards."""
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
            f'<p class="r71-line-msg">送信される文面：「{msg}」</p>'
            f'<a class="btn btn-line" href="{oa(msg)}" target="_blank" rel="noopener">無料相談を申し込む</a>'
            f'<p>{FIVE}</p></div></section>')
def add_block(path, block, label):
    p=PUB/path; t=p.read_text(encoding="utf-8")
    if block[:60] in t: raise SystemExit(f"[NG] {label}: already present")
    t=once(t,"</main>",block+"</main>",label); p.write_text(t,encoding="utf-8"); print(label,"ok")

sec1=('<section id="r71-sogogata-ketsuron"><h2>総合型選抜の塾は、書類・小論文・面接を同じ担当が一貫して見られるかで選ぶ</h2>'
"<p>総合型選抜で塾を選ぶ場合は、書類作成、小論文、面接練習を別々に外注するのではなく、志望理由と活動の整理から一貫して同じ担当が見られるかが結論です。活動実績の見せ方だけを整えても、書類・小論文・面接で語る内容がずれると一貫性が崩れるためです。</p>"
"<p>確認の順序は、①志望校の募集要項で出願条件・選抜方法・日程を確認する、②自分の活動と学びたい内容をつなぐ材料を洗い出す、③書類・小論文・面接の準備を逆算で配分する、の3点です。選抜方法と日程は大学・学部ごとに異なるため、募集要項が正本です。</p></section>")
add_block("specialty/sogogata/index.html", sec1, "sogogata-sec")

sec2=('<section id="r71-shoronbun-ketsuron"><h2>小論文の添削は、直し方を次に書く一本へ移せる形で受ける</h2>'
"<p>小論文の添削で塾を選ぶ場合は、誤字や表現の修正だけでなく、構成のどこをなぜ直すのかが分かり、次の答案に自分で移せる形で返ってくるかが結論です。直された文を写すだけでは、初見の課題文に対応する力は付きません。</p>"
"<p>進め方は、①課題文の要約と自分の立場を分けて書く、②添削では構成・論拠・表現の順に直す箇所を分ける、③同じ型の別テーマで書き直して移せたか確認する、の3点です。単発添削（1答案3,000円、料金は /pricing/ が正本）でも相談できます。</p></section>")
add_block("specialty/shoronbun/index.html", sec2, "shoronbun-sec")

sec3=('<section id="r71-kyotsu-test-ketsuron"><h2>共通テスト対策の塾は、演習の量ではなく失点の分類と直しまで見られるかで選ぶ</h2>'
"<p>共通テスト対策で塾を選ぶ場合は、演習量の多さではなく、解いた後の失点を知識不足・読み違い・時間配分に分類し、次回の演習までに直す手順まで一緒に決められるかが結論です。共通テストは形式への慣れと時間配分の影響が大きいため、解きっぱなしでは点数が安定しません。</p>"
"<p>進め方は、①科目ごとに目標点と現在の得点の差を確認する、②過去問・予想問題の演習ごとに失点を分類する、③直前期は新しい教材を増やさず分類した弱点の回収に絞る、の3点です。試験の形式・日程は大学入試センターの公表資料が正本です。</p></section>")
add_block("specialty/kyotsu-test/index.html", sec3, "kyotsu-test-sec")

sec4=('<section id="r71-hyotei-keisan-ketsuron"><h2>評定平均の計算方法は学校の案内で確認し、上げ方は残りの定期テストの科目配分で決める</h2>'
"<p>評定平均は、対象となる学年・科目の評定を学校の計算方法で平均したものですが、対象範囲や換算の扱いは高校・出願方式で異なるため、自分の数値は学校の案内で確認することが結論です。上げ方も、全科目を均等に頑張るのではなく、残りの定期テストで評定を動かしやすい科目へ配分を寄せる方が現実的です。</p>"
"<p>手順は、①学校の案内で対象学年・科目と計算方法を確認する、②科目ごとに現在の評定と次のテストで届く範囲を分ける、③評定が上がっても出願条件に届かない場合は評定を条件にしない方式も並行して確認する、の3点です。個別の基準値は募集要項と学校の案内が正本です。</p></section>")
add_block("study-guides/hyotei-heikin/index.html", sec4, "hyotei-keisan-sec")

add_block("specialty/sogogata/index.html", cta_section("r71-cta-sogogata","無料相談を希望します。総合型選抜の書類・小論文・面接の準備について、志望校と現在の状況を送るので相談したいです。"), "sogogata-cta")
add_block("specialty/shoronbun/index.html", cta_section("r71-cta-shoronbun","無料相談を希望します。小論文の添削と対策について、志望校と現在の状況を送るので相談したいです。"), "shoronbun-cta")
add_block("specialty/kyotsu-test/index.html", cta_section("r71-cta-kyotsu-test","無料相談を希望します。共通テスト対策の進め方について、現在の得点と志望校を送るので相談したいです。"), "kyotsu-test-cta")
print("r71 done")
