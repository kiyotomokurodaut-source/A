#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r77: head pillars Answer Island + pricing/online intent sections.
Targets: intents #12 Todai juku, #14 Sokei juku, #74 online juku, #75/#82/#99 pricing.
Novelty: procedure concretization. No unverified scores/lines. Prices follow /pricing/ canon.
"""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
PUB = ROOT / "public"
def add(path, block, label):
    p = PUB / path; t = p.read_text(encoding="utf-8")
    if "r77-" in t: raise SystemExit(f"[NG] {label}: already r77")
    if t.count("</main>") != 1: raise SystemExit(f"[NG] {label}: main count")
    p.write_text(t.replace("</main>", block + "</main>", 1), encoding="utf-8"); print(label, "ok")

add("todai-juku/index.html",
 '<section id="r77-todai-erabikata"><h2>東大受験の塾は、過去問の添削と週ごとの計画を同じ担当が見られるかで選ぶ</h2>'
 "<p>東大受験で塾を選ぶときの結論は、授業の本数ではなく、二次試験の記述答案への添削と、週ごとの学習計画の点検を同じ担当が一貫して担えるかで判断することです。東大は共通テストと二次試験の両方で失点の内訳が科目ごとに異なるため、計画と添削が別々だと直し方が分散しやすくなります。</p>"
 '<p>確認の手順は、①体験時に過去問の答案を1枚見てもらい、直し方の説明を受けられるか、②計画を立てるだけでなく週単位で進み具合を点検する仕組みがあるか、③英語の時間配分やリスニングなど科目別の弱点を同じ担当が把握するか、の3点です。対策の入口は<a href="/study-guides/todai-english-time-allocation/">東大英語の時間配分ガイド</a>と<a href="/study-guides/todai-listening/">東大リスニング対策ガイド</a>もあわせて確認してください。試験の形式と配点は東京大学の公表資料と募集要項が正本です。</p></section>',
 "todai")

add("specialty/sokei-juku/index.html",
 '<section id="r77-sokei-links"><h2>早慶受験の塾は、早稲田と慶應の出題の違いを分けて計画できるかで選ぶ</h2>'
 "<p>早慶を目指す場合の結論は、早稲田大学と慶應義塾大学をひとまとめにせず、学部ごとの出題形式に合わせて過去問の使い方と添削の観点を分けて計画できる塾を選ぶことです。同じ早慶でも学部によって英語・小論文・記述の比重が異なるため、志望学部を先に確定してから逆算する進め方が必要です。</p>"
 '<p>学部別の入口は<a href="/specialty/waseda/">早稲田大学の専門対策ページ</a>と<a href="/specialty/keio-shoronbun/">慶應義塾大学×小論文のページ</a>、英語の底上げは<a href="/specialty/waseda-eigo/">早稲田大学×英語のページ</a>から確認できます。各学部の形式と日程は各大学の募集要項が正本です。</p></section>',
 "sokei")

add("online-tutoring/index.html",
 '<section id="r77-online-erabikata"><h2>大学受験のオンライン塾は、授業の見やすさではなく計画の点検と添削で選ぶ</h2>'
 "<p>オンライン塾を選ぶときの結論は、映像や通話の便利さではなく、週ごとの計画を点検してもらえるか、記述や小論文の添削を受けられるか、質問への返答がいつ返るかが明示されているかで判断することです。近くに塾がない地方在住の場合も、通学時間を演習に回せる反面、計画の点検がないと独学と変わらなくなります。</p>"
 "<p>比べる項目は、①担当が変わらないか、②宿題と復習の点検方法、③月額以外の費用の有無、の3点に絞ると判断しやすくなります。黒田塾は代表が一人で担当し、継続受講は月額24,000円からで入塾金はありません。料金の正本は<a href=\"/pricing/\">料金ページ</a>です。</p></section>",
 "online")

add("pricing/index.html",
 '<section id="r77-pricing-mikata"><h2>塾の料金は、月額だけでなく単発で頼める範囲まで含めて比べる</h2>'
 "<p>大学受験の塾料金を比べるときの結論は、月額の金額だけでなく、入塾金や季節講習などの追加費用の有無と、継続せずに単発で頼めるメニューがあるかを合わせて確認することです。費用が不安な場合は、いきなり継続受講を決めず、単発の相談や添削から始める方法もあります。</p>"
 "<p>黒田塾の継続受講は月額24,000円からで入塾金はありません。単発では、添削は1答案3,000円、スポット相談は60分12,000円、教材のみの購入は1科目20,000円からで、いずれも単独で頼めます。金額の正本はこの料金ページと<a href=\"/faq/\">よくある質問ページ</a>です。</p></section>",
 "pricing")
print("r77 done")
