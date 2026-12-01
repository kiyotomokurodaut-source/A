#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r72: H2 conclusion sections for suisen / dokugaku / ima-kara-maniau / daigaku-12gatsu + CTA cards."""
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
            f'<p class="r72-line-msg">送信される文面：「{msg}」</p>'
            f'<a class="btn btn-line" href="{oa(msg)}" target="_blank" rel="noopener">無料相談を申し込む</a>'
            f'<p>{FIVE}</p></div></section>')
def add_block(path, block, label):
    p=PUB/path; t=p.read_text(encoding="utf-8")
    if block[:60] in t: raise SystemExit(f"[NG] {label}: already present")
    t=once(t,"</main>",block+"</main>",label); p.write_text(t,encoding="utf-8"); print(label,"ok")

sec1=('<section id="r72-suisen-ketsuron"><h2>学校推薦型選抜の塾は、校内選考・評定・小論文や面接を同じ担当が一貫して見られるかで選ぶ</h2>'
"<p>学校推薦型選抜で塾を選ぶ場合は、評定対策、校内選考の準備、小論文・面接対策を別々に進めるのではなく、出願までの流れを同じ担当が一貫して見られるかが結論です。方式ごとに必要な準備が異なり、順番を誤ると間に合わなくなるためです。</p>"
"<p>確認の順序は、①志望校の募集要項で出願条件・選抜方法・日程を確認する、②学校の案内で校内選考の進め方を確認する、③評定・書類・小論文や面接の準備を逆算で配分する、の3点です。条件と日程は大学・高校ごとに異なるため、募集要項と学校の案内が正本です。</p></section>")
add_block("specialty/suisen/index.html", sec1, "suisen-sec")

sec2=('<section id="r72-dokugaku-ketsuron"><h2>独学で続けるか塾を使うかは、計画の点検と添削を受けられるかで判断する</h2>'
"<p>大学受験や共通テスト対策を独学で続けるか塾を使うかは、教材の量ではなく、週ごとの計画がずれていないかを点検する仕組みと、記述や小論文など自分では採点できない答案への添削があるかが結論です。この2点が回っている間は独学でも進められます。</p>"
"<p>判断の手順は、①1週間単位で計画と実施のずれを記録する、②模試や過去問で同じ失点が繰り返されていないか確認する、③ずれや同じ失点が続く科目だけ外部の点検や添削を使う、の3点です。試験の形式・日程は大学入試センター等の公表資料が正本です。</p></section>")
add_block("study-guides/dokugaku-susumekata/index.html", sec2, "dokugaku-sec")

sec3=('<section id="r72-ima-kara-ketsuron"><h2>今から始めて間に合うかは、偏差値ではなく科目ごとの基礎の抜けの量で判断する</h2>'
"<p>受験勉強を今から始めて間に合うかは、現在の偏差値の数字だけでは決まらず、志望校の出題範囲に対して科目ごとに基礎の抜けがどれだけ残っているかで判断することが結論です。抜けが特定の単元に集中していれば、順番を決めて埋める計画が立てられます。</p>"
"<p>進め方は、①科目ごとに教科書レベルの基礎が止まる単元を洗い出す、②志望校の出題傾向に合わせて優先順位を付ける、③週単位で進み具合を点検し計画を直す、の3点です。個別大学の合格ライン等の数値は書かず、募集要項と各大学の公表情報で確認してください。</p></section>")
add_block("study-guides/ima-kara-maniau/index.html", sec3, "ima-kara-sec")

sec4=('<section id="r72-12gatsu-ketsuron"><h2>大学受験を12月から始める場合は、新しい教材を増やさず失点の回収に絞る</h2>'
"<p>12月から大学受験の対策を始める・立て直す場合は、新しい教材や範囲を増やすのではなく、これまでの模試や過去問で繰り返した失点を分類し、回収できるものから順に直すことが結論です。残り期間では、広げる勉強より取りこぼしを減らす勉強の方が得点に結びつきやすいためです。</p>"
"<p>手順は、①科目ごとに失点を知識不足・読み違い・時間配分に分ける、②共通テストと二次試験のどちらで使うかを分けて優先順位を付ける、③週ごとに直した失点が減ったか演習で確認する、の3点です。日程・形式は大学入試センターと各大学の公表資料が正本です。面談のみの継続受講は月額24,000円からで、料金は /pricing/ が正本です。</p></section>")
add_block("study-guides/daigaku-12gatsu-kara/index.html", sec4, "12gatsu-sec")

add_block("study-guides/dokugaku-susumekata/index.html", cta_section("r72-cta-dokugaku","無料相談を希望します。独学で進めるか塾を使うかについて、現在の勉強の進み具合と志望校を送るので相談したいです。"), "dokugaku-cta")
add_block("study-guides/ima-kara-maniau/index.html", cta_section("r72-cta-ima-kara","無料相談を希望します。今から受験勉強を始めて間に合うかについて、学年と現在の状況を送るので相談したいです。"), "ima-kara-cta")
add_block("study-guides/daigaku-12gatsu-kara/index.html", cta_section("r72-cta-12gatsu","無料相談を希望します。12月からの大学受験対策の優先順位について、現在の得点と志望校を送るので相談したいです。"), "12gatsu-cta")
print("r72 done")
