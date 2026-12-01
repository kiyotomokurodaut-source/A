#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r78: intents #66 shibou tensaku links, #87 naishin cluster, #88 koukou maniawanai, #51 kyotsu self-scoring.
Novelty: procedure concretization. No unverified scores/lines. Prices follow /pricing/ canon.
"""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
PUB = ROOT / "public"
def add(path, block, label):
    p = PUB / path; t = p.read_text(encoding="utf-8")
    if "r78-" in t: raise SystemExit(f"[NG] {label}: already r78")
    if t.count("</main>") != 1: raise SystemExit(f"[NG] {label}: main count")
    p.write_text(t.replace("</main>", block + "</main>", 1), encoding="utf-8"); print(label, "ok")

add("study-guides/shibou-riyusho-tensaku/index.html",
 '<section id="r78-tensaku-junban"><h2>志望理由書の添削は、書き方を確認してから例文で型を固め、最後に第三者の目で直す順番で受ける</h2>'
 "<p>志望理由書の添削を頼むときの結論は、いきなり完成文を直してもらうのではなく、書き方の型を確認し、例文で構成を固めてから、第三者の目で表現と論理の飛躍を点検する順番で進めることです。この順番なら、直された箇所を次の大学の書類にも移せます。</p>"
 '<p>進め方は、<a href="/study-guides/shibou-riyusho/">志望理由書の書き方ガイド</a>で構成を確認し、<a href="/study-guides/shibou-riyusho-reibun/">例文のページ</a>で型を比べたうえで添削を受けてください。推薦全体の入口は<a href="/specialty/suisen/">学校推薦型選抜のページ</a>と<a href="/specialty/sogogata/">総合型選抜のページ</a>です。単発添削は1答案3,000円で、料金の正本は<a href="/pricing/">料金ページ</a>です。出願条件と日程は各大学の募集要項が正本です。</p></section>',
 "tensaku")

add("study-guides/naishin-tarinai/index.html",
 '<section id="r78-naishin-cluster"><h2>内申が足りないと感じたら、計算の確認、上げ方の優先順位、副教科の点検をこの順番で進める</h2>'
 "<p>高校受験で内申が足りない場合の結論は、まず自分の内申の計算方法を学校の案内で確認し、次に残りの定期テストで上げやすい科目を決め、最後に副教科・実技科目の提出物と授業態度の点検まで含めて計画することです。主要教科だけに絞ると、上げられる余地を見落とします。</p>"
 '<p>関連する確認は、<a href="/study-guides/naishin-keisan/">内申の計算方法のガイド</a>と<a href="/study-guides/naishin-agekata/">内申の上げ方のガイド</a>をあわせて読むと一連の流れが分かります。計算方法と基準は都道府県と学校の案内が正本です。</p></section>',
 "naishin")

add("study-guides/koukou-maniawanai/index.html",
 '<section id="r78-koukou-fuyu"><h2>中3で間に合わないと感じたら、冬期講習を増やす前に既習範囲の失点を科目ごとに回収する</h2>'
 "<p>高校受験まで残りが少ない中3の結論は、新しい講習や教材を増やすことではなく、既に習った範囲で落としている問題を科目ごとに分類し、解き直しで回収できるものから先に固めることです。12月は範囲を広げる時期ではなく、取れる問題を確実に取る時期です。</p>"
 '<p>冬の進め方は<a href="/study-guides/touki-koshu-yarubeki/">冬期講習の判断ガイド</a>と<a href="/study-guides/koukou-juken-online-juku/">高校受験のオンライン塾ガイド</a>もあわせて確認してください。入試の日程と方式は都道府県と各学校の案内が正本です。</p></section>',
 "koukou")

add("study-guides/kyotsu-self-scoring/index.html",
 '<section id="r78-jiko-hantei"><h2>共通テストの自己採点後は、合計点だけで決めず科目ごとの配点換算と出願先の方式を確認してから決める</h2>'
 "<p>共通テスト後の出願判断の結論は、自己採点の合計点だけで出願先を決めず、志望大学の配点換算で科目ごとの得点を置き換え、出願方式と日程を確認したうえで、強気・標準・安全の3区分で出願先を並べ直すことです。換算の仕方は大学ごとに異なります。</p>"
 '<p>切り替えの進め方は<a href="/study-guides/kyotsu-after-switch/">共通テスト後の切り替えガイド</a>と<a href="/study-guides/shutsugan-tetsuzuki/">出願手続きのガイド</a>で確認できます。配点・方式・日程は各大学の募集要項と大学入試センターの公表資料が正本です。個別の合格ラインは断定しません。</p></section>',
 "selfscoring")
print("r78 done")
