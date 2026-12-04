#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r70: H2 conclusion sections for hyotei-heikin / kounai-senko / suisen-fugoukaku / shibou-riyusho + CTA cards."""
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
            f'<p class="r70-line-msg">送信される文面：「{msg}」</p>'
            f'<a class="btn btn-line" href="{oa(msg)}" target="_blank" rel="noopener">無料相談を申し込む</a>'
            f'<p>{FIVE}</p></div></section>')
def add_block(path, block, label):
    p=PUB/path; t=p.read_text(encoding="utf-8")
    if block[:60] in t: raise SystemExit(f"[NG] {label}: already present")
    t=once(t,"</main>",block+"</main>",label); p.write_text(t,encoding="utf-8"); print(label,"ok")

sec1=('<section id="r70-hyotei-ketsuron"><h2>評定平均が足りない場合は、推薦を諦める前に出願できる方式を確認する</h2>'
"<p>評定平均が志望校の目安に足りない場合は、推薦そのものを諦めるのではなく、評定を条件にしない方式や、評定以外の要素で評価される方式が残っていないかを確認することが結論です。</p>"
"<p>確認の順序は、①自分の評定平均を学校の計算方法で正確に出す、②志望校の募集要項で方式ごとの出願条件を確認する、③評定を上げる余地がある科目と時期を学校の進路指導で確認する、の3点です。評定平均の基準値や計算方法は高校・大学・方式で異なるため、個別の数値は募集要項と学校の案内が正本です。</p></section>")
add_block("study-guides/hyotei-heikin/index.html", sec1, "hyotei-sec")

sec2=('<section id="r70-kounai-ketsuron"><h2>校内選考の基準は学校ごとに異なり、通らなかった場合の切り替えまで先に決めておく</h2>'
"<p>指定校推薦の校内選考は、基準も時期も高校ごとに異なるため、校内の案内で確認し、通らなかった場合にどの方式へ切り替えるかまで先に決めておくことが結論です。</p>"
"<p>進め方は、①学校が示す選考基準と申込時期を確認する、②評定以外の要素（欠席・資格・活動など）がどう扱われるかを進路指導で確認する、③結果が出る前に一般選抜や他の推薦方式の準備を止めない、の3点です。校内選考の個別の基準値は学校ごとに非公開の部分もあるため、本ページでは一律の数値は示しません。</p></section>")
add_block("study-guides/kounai-senko/index.html", sec2, "kounai-sec")

sec3=('<section id="r70-suisen-fugoukaku-ketsuron"><h2>推薦で不合格になった後は、残りの方式の確認と一般選抜の再開を同日に始める</h2>'
"<p>推薦で不合格になった場合は、結果を引きずるのではなく、その日に残りの出願方式を確認し、推薦の準備で作った書類や面接の材料を一般選抜へ流用しながら学習を再開することが結論です。</p>"
"<p>順序は、①出願できる残りの方式と締切を募集要項で確認する、②志望理由書や活動の整理など流用できる材料を分ける、③一般選抜までの残り期間を科目ごとに配分し直す、の3点です。方式と日程は大学ごとに異なるため、募集要項が正本です。</p></section>")
add_block("study-guides/suisen-fugoukaku/index.html", sec3, "suisen-fugoukaku-sec")

sec4=('<section id="r70-shibou-riyusho-ketsuron"><h2>志望理由書は「書きたいこと」を並べず、大学で学ぶ理由の順番で書き、NG表現を最後に点検する</h2>'
"<p>志望理由書は、書きたいことを並べるのではなく、なぜその大学・学部で学ぶのかが伝わる順番（きっかけ→学びたい内容→大学でなければならない理由→将来の方向）で組み立て、書き上げた後にNG表現を点検することが結論です。</p>"
"<p>点検する点は、①どの大学にも当てはまる一般論だけになっていないか、②実績や資格など検証できる事実と異なる内容を書いていないか、③文字数や形式の条件を募集要項どおり満たしているか、の3点です。添削を希望する場合は単発添削（1答案3,000円、料金は /pricing/ が正本）でも相談できます。</p></section>")
add_block("study-guides/shibou-riyusho/index.html", sec4, "shibou-riyusho-sec")

add_block("study-guides/hyotei-heikin/index.html", cta_section("r70-cta-hyotei","無料相談を希望します。評定平均と推薦の出願方式について、現在の評定状況を送るので相談したいです。"), "hyotei-cta")
add_block("study-guides/kounai-senko/index.html", cta_section("r70-cta-kounai","無料相談を希望します。指定校推薦の校内選考について、現在の状況を送るので相談したいです。"), "kounai-cta")
add_block("study-guides/suisen-fugoukaku/index.html", cta_section("r70-cta-suisen-fugoukaku","無料相談を希望します。推薦の結果を受けた今後の出願と学習計画について、現在の状況を送るので相談したいです。"), "suisen-fugoukaku-cta")
print("r70 done")
