#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r76: 検索意図100件台帳の優先度A未対応分 + 12月季節需要の強化。
対象: #25 英単語何を覚える(eitango-teichaku) / #7 塾探し方(juku-sagashikata) /
#21 地方国立(chihou-kokkouritsu-juku) / #57 通信制→推薦接続(tsushin-kou) /
季節需要 冬期講習いらない(touki-koshu-yarubeki)。
新規性: いずれも「手順の具体化」( #21は内部リンク構造の具体化、冬期講習は時間軸情報も併用)。
未検証の数値・合格ライン・必要評定の断定は書かない。料金は /pricing/ 正本どおり。
"""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
PUB = ROOT / "public"
def add(path, block, label):
    p = PUB / path; t = p.read_text(encoding="utf-8")
    if "r76-" in t: raise SystemExit(f"[NG] {label}: already r76")
    if t.count("</main>") != 1: raise SystemExit(f"[NG] {label}: main count")
    p.write_text(t.replace("</main>", block + "</main>", 1), encoding="utf-8"); print(label, "ok")

add("study-guides/eitango-teichaku/index.html",
 '<section id="r76-eitango-priority"><h2>英単語は「何を覚えればいいか」を、志望校の過去問から逆算して決める</h2>'
 "<p>英単語で覚えるべき範囲は、単語帳を最初から順に覚えるのではなく、共通テスト水準の基礎語を土台にし、志望校の過去問で繰り返し出る語を優先する、という順番で決めるのが結論です。単語帳は1冊でよく、優先順位の付け方を先に決めることで、覚える量そのものより「覚える順番」の迷いをなくせます。</p>"
 "<p>具体的な手順は、①手元の単語帳で基礎範囲の定着度を小テストで確認する、②志望校の過去問の長文を2〜3年分解き、意味が取れずに文意を落とした語だけを抜き出して自作リストにする、③単語帳の学習と自作リストの復習を同じ復習サイクルに乗せる、の3つです。志望校の出題形式と難度は年度で変わるため、最新情報は各大学の公表資料と募集要項が正本です。</p></section>",
 "eitango")

add("study-guides/juku-sagashikata/index.html",
 '<section id="r76-sagashikata-hikaku"><h2>塾が決められないときは、体験授業を「同じ条件」で比べて記録する</h2>'
 "<p>候補の塾が決められない場合は、パンフレットの印象ではなく、体験授業を同じ科目・同じ単元で受け、担当・宿題の量・質問への対応・料金の総額を1枚の記録に並べて比べることが結論です。比べる条件をそろえることで、「なんとなく良さそう」という判断から、自分の弱点に合うかどうかという判断に変えられます。</p>"
 "<p>記録する項目は、①誰が教えるか（担当が変わらないか）、②授業以外の時間に何をするか（宿題とその点検）、③月額以外の費用（教材費・季節講習・入塾金）の有無、④相談や振替への対応、の4点です。黒田塾は代表が一人で担当し、継続受講は月額24,000円からで入塾金はありません。料金の正本は<a href=\"/pricing/\">料金ページ</a>です。</p></section>",
 "sagashikata")

add("specialty/chihou-kokkouritsu-juku/index.html",
 '<section id="r76-chihou-links"><h2>地方で国立大学対策の塾が近くにない場合は、オンライン前提で計画と添削を見てもらう</h2>'
 "<p>地方在住で国立大学を目指す場合、近くの塾の有無ではなく、共通テストと二次試験の計画を同じ担当が見て、記述の添削まで受けられるかで選ぶことが結論です。通学時間が限られる地方では、移動に使っていた時間を演習と復習に回せるオンライン指導が、計画の継続という面で相性が良い場合があります。</p>"
 '<p>地域別の情報は都道府県ページ（<a href="/specialty/hokkaido/">北海道</a>／<a href="/specialty/aichi/">愛知県</a>／<a href="/specialty/fukuoka/">福岡県</a>／<a href="/specialty/hiroshima/">広島県</a>ほか）から、大学群全体の対策は<a href="/specialty/kokkouritsu/">国公立大学の専門対策ページ</a>から確認できます。出願の判断に必要な数値の見方は、各大学の募集要項と公表資料が正本です。</p></section>',
 "chihou")

add("specialty/tsushin-kou/index.html",
 '<section id="r76-tsushin-suisen"><h2>通信制高校から指定校推薦・総合型選抜を使う場合は、評定と活動の記録を早めにそろえる</h2>'
 "<p>通信制高校から大学受験をする場合、一般選抜だけでなく、学校推薦型選抜や総合型選抜も選択肢に入れて計画することが結論です。そのためには、レポートとスクーリングで積み上がる評定の記録と、活動や志望理由を言語化する準備を、受験学年になる前からそろえておく必要があります。</p>"
 '<p>方式ごとの条件と日程は大学ごとに異なり、募集要項が正本です。推薦全体の進め方は<a href="/specialty/suisen/">学校推薦型選抜の専門対策ページ</a>、書類と面接の準備は<a href="/specialty/sogogata/">総合型選抜の専門対策ページ</a>、評定の考え方は<a href="/study-guides/hyotei-heikin/">評定平均の上げ方ガイド</a>で確認してください。</p></section>',
 "tsushin")

add("study-guides/touki-koshu-yarubeki/index.html",
 '<section id="r76-touki-iranai"><h2>冬期講習は全員に必要なわけではなく、12月は「新しい講座」より既習範囲の回収が優先です</h2>'
 "<p>冬期講習を受けるかどうかは、講座の有無ではなく、12月時点で自分の失点がどこに残っているかで判断することが結論です。共通テスト本番が近い高3は、新しい範囲や新しい講座を増やすより、模試と過去問で落とした既習範囲を回収する時間に充てるほうが、残り期間の使い方として優先度が高くなります。</p>"
 "<p>一方で、特定の単元だけ授業で確認したい場合や、高1・高2で基礎の抜けを冬のうちに埋めたい場合は、冬期講習を部分的に使う意味があります。受ける場合は、講座の内容が自分の失点単元と一致しているか、受講後に復習する時間を確保できるかを先に確認してください。黒田塾の継続受講は月額24,000円からで、料金は<a href=\"/pricing/\">料金ページ</a>が正本です。</p></section>",
 "touki")
print("r76 done")
