#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r82: intents #24 igakubu cluster, #42/#44 kyotsu 1-month cluster, #56 futoukou maintenance.
Novelty: procedure concretization + cluster internal links. No unverified scores/lines.
Prices follow /pricing/ canon. Eligibility/dates follow official nyushi youkou."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
PUB = ROOT / "public"
def add(path, block, label):
    p = PUB / path; t = p.read_text(encoding="utf-8")
    if "r82-" in t: raise SystemExit(f"[NG] {label}: already r82")
    if t.count("</main>") != 1: raise SystemExit(f"[NG] {label}: main count")
    p.write_text(t.replace("</main>", block + "</main>", 1), encoding="utf-8"); print(label, "ok")

add("specialty/igakubu-juku/index.html",
 '<section id="r82-igakubu-cluster"><h2>医学部受験の塾は、理科の分担と面接・小論文の添削を分けて確認して選ぶ</h2>'
 "<p>医学部受験で塾を選ぶ場合の結論は、英語・数学の計画と添削を誰が見るか、理科は学校や他教材とどう分担するか、面接と小論文の練習をいつから始めるかを分けて確認することです。医学部は科目数と選考形式の負担が大きいため、一つの塾に全てを求めるのではなく、分担と進み具合の点検が一貫しているかを先に見てください。</p>"
 '<p>足切りの見方は<a href="/study-guides/igakubu-ashikiri/">医学部の足切りを確認するガイド</a>、面接の準備は<a href="/study-guides/igakubu-mensetsu/">医学部面接の対策ガイド</a>、理科との分担は<a href="/specialty/igakubu-buntan/">医学部の分担型対策ページ</a>で確認できます。小論文の書き方は<a href="/study-guides/shoronbun-kakikata/">小論文の書き方ガイド</a>もあわせて使えます。黒田塾の合格実績は本人申告の公開範囲（医学部を含む）にとどめ、個別大学の合格者数や合格ラインはここでは断定しません。出願条件と日程は各大学の募集要項が正本です。料金は<a href="/pricing/">料金ページ</a>が正本です（面談のみ月額24,000円〜、単発添削は1答案3,000円）。</p></section>',
 "igakubu")

add("study-guides/kyotsu-1month-left/index.html",
 '<section id="r82-kyotsu-1month-cluster"><h2>共通テストまであと1ヶ月でやることは、新しい教材を増やさず直前クラスタを順に使うこと</h2>'
 "<p>共通テストまであと1ヶ月の結論は、新しい教材や解法を増やすのではなく、残り期間を週単位に割り、演習で出た失点を科目ごとに回収することに絞ることです。直前期は「あと1ヶ月の計画」「直前1週間の過ごし方」「前日と当日の確認」を別の問題として順に整えると、当日の動きまで含めて準備できます。</p>"
 '<p>直前1週間の過ごし方は<a href="/study-guides/kyotsu-test-last-week/">共通テスト直前1週間のガイド</a>、総仕上げの進め方は<a href="/study-guides/kyotsu-test-final-stage/">共通テスト直前期のガイド</a>、前日と当日の確認は<a href="/study-guides/kyotsu-zenjitsu-tojitsu/">共通テスト前日・当日のガイド</a>で確認できます。時間配分は<a href="/study-guides/kyotsu-english-time/">共通テスト英語の時間配分</a>と<a href="/study-guides/kyotsu-math-time/">共通テスト数学の時間配分</a>をあわせて点検してください。試験の形式と日程は大学入試センターの公式案内が正本です。</p></section>',
 "kyotsu1month")

add("specialty/futoukou-tsushin/index.html",
 '<section id="r82-futoukou-maintenance"><h2>不登校・通信制高校からの大学受験は、出発点の確認と出願要件の確認を分けて進める</h2>'
 "<p>不登校や通信制高校から大学受験を目指す場合の結論は、今の学習の到達点を確認することと、志望校の出願要件を確認することを分けて進めることです。出席状況や単位の扱いは学校と大学で異なるため、学習計画を立てる前に、調査書や出願資格に関わる部分を学校の案内と各大学の募集要項で確認してください。そのうえで、不足している単元から順に埋める計画にすると、通常の受験生向けの計画をそのまま当てはめる無理が減ります。</p>"
 '<p>通信制高校からの進学の進め方は<a href="/specialty/tsushin-kou/">通信制高校からの大学受験ページ</a>、保健室登校など学校内での居場所がある場合は<a href="/specialty/futoukou-hokenshitsu/">不登校・保健室登校のページ</a>も確認できます。推薦を使う場合は<a href="/specialty/suisen/">学校推薦型選抜のページ</a>と評定の確認をあわせて進めてください。黒田塾はオンラインで全国対応し、代表が一人で担当します。料金は<a href="/pricing/">料金ページ</a>が正本です（面談のみ月額24,000円〜）。</p></section>',
 "futoukou")
print("r82 done")
