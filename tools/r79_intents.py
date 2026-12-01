#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r79: intents #4 nantonaku, #76 tenjuku, #77 coaching cluster, #64 hyotei agekata link.
Novelty: procedure concretization. No unverified scores/lines. Prices follow /pricing/ canon.
"""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
PUB = ROOT / "public"
def add(path, block, label):
    p = PUB / path; t = p.read_text(encoding="utf-8")
    if "r79-" in t: raise SystemExit(f"[NG] {label}: already r79")
    if t.count("</main>") != 1: raise SystemExit(f"[NG] {label}: main count")
    p.write_text(t.replace("</main>", block + "</main>", 1), encoding="utf-8"); print(label, "ok")

add("nantonaku/index.html",
 '<section id="r79-nantonaku-tenken"><h2>塾に何となく通っていると感じたら、辞める・続ける・変えるを点検項目で分けて判断する</h2>'
 "<p>塾に何となく通い続けている場合の結論は、感覚で判断せず、直近の模試や定期テストで何が変わったか、宿題の量と直しが回っているか、担当に質問や相談ができているかの3点を先に点検し、その結果で続けるか、やり方を変えるか、転塾するかを決めることです。点検なしの継続も、点検なしの退塾も、どちらも判断材料が足りません。</p>"
 '<p>点検の進め方は<a href="/study-guides/juku-nantonaku/">塾に惰性で通う状態の見直しガイド</a>で確認でき、変える判断になった場合は<a href="/specialty/tenjuku/">転塾のページ</a>へ進んでください。自分の状態を先に整理したい場合は<a href="/shindan/">簡易AI診断</a>も使えます。</p></section>',
 "nantonaku")

add("specialty/tenjuku/index.html",
 '<section id="r79-tenjuku-genin"><h2>転塾は、成績が上がらない原因を授業・計画・添削の3つに分けてから決める</h2>'
 "<p>塾を変えたい場合の結論は、今の塾を辞める前に、成績が上がらない原因が授業の理解にあるのか、週の計画と自習の管理にあるのか、記述や過去問の添削が足りないのかを分けて確認することです。原因が違う塾へ移っても同じつまずきが残るため、移る先は原因に合う支援があるかで選んでください。</p>"
 '<p>通い方の点検は<a href="/nantonaku/">何となく通っている状態のページ</a>と<a href="/study-guides/juku-nantonaku/">惰性通塾の見直しガイド</a>から始められます。黒田塾は代表が一人で担当し、料金は<a href="/pricing/">料金ページ</a>が正本です（面談のみ月額24,000円〜）。</p></section>',
 "tenjuku")

add("study-guides/coaching-juku-erabikata/index.html",
 '<section id="r79-coaching-cluster"><h2>コーチング塾は、計画を立てるだけでなく週ごとの点検と直しまで同じ担当が見るかで選ぶ</h2>'
 "<p>学習管理型のコーチング塾を選ぶ場合の結論は、計画表を作って渡すだけの塾ではなく、週ごとに進み具合を点検し、できなかった分を次の週の計画へ入れ直す運用まで同じ担当が行う塾を選ぶことです。管理の中心は計画そのものではなく、崩れた計画を戻す仕組みにあります。</p>"
 '<p>自分で管理を試す手順は<a href="/study-guides/jishu-kanri/">自習管理のガイド</a>、黒田塾の学習コーチングの形は<a href="/study-coaching/">学習コーチングのページ</a>で確認できます。料金は<a href="/pricing/">料金ページ</a>が正本です。</p></section>',
 "coaching")

add("study-guides/hyotei-heikin/index.html",
 '<section id="r79-hyotei-teiki"><h2>評定平均を上げるには、定期テスト対策と受験勉強を分けて考えず、学校の範囲を先に固める</h2>'
 "<p>評定平均の上げ方の結論は、受験勉強と別に評定対策を増やすのではなく、定期テストの範囲を先に固め、その理解を土台に受験用の演習へ広げる順番で進めることです。評定は学校の成績で決まるため、定期テストと提出物の管理が土台になります。</p>"
 '<p>両立の進め方は<a href="/study-guides/teiki-test-juken-ryoritsu/">定期テストと受験勉強の両立ガイド</a>で確認できます。評定の計算方法と基準は学校の案内と各大学の募集要項が正本で、個別の基準値はここでは断定しません。</p></section>',
 "hyotei")
print("r79 done")
