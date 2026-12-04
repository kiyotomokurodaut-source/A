#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r61 (2026-12-01): SEO抜本強化7h 第1ラン。
- /faq/ に6問追加 (82->88): keyword-combinations 次バッチFAQ判定分
- /specialty/eigo/ に節追加: 大学受験 英語 文法 苦手
- /specialty/sogogata/ に節追加: 総合型選抜 併願
- /study-guides/hyotei-heikin/ に節追加: 評定平均 3.5 指定校推薦
未検証の数値・基準は書かず、確認先と手順で書く。冪等ではない。
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]
PUB = ROOT / "public"

def once(t, old, new, label):
    n = t.count(old)
    if n != 1:
        raise SystemExit(f"[NG] {label}: anchor {n}")
    return t.replace(old, new, 1)

# ---------------- /faq/ +6 ----------------
p = PUB / "faq/index.html"
html = p.read_text(encoding="utf-8")
NEW = [
    ("中学受験で、小6の直前期はどう過ごせばよいですか？",
     "新しい単元を広げるより、志望校の過去問と、これまで間違えた問題の解き直しを優先します。生活リズムを入試当日の起床・開始時刻に寄せ、体調管理も計画に入れます。直前期の進め方や併願の組み立ての相談は、無料相談でもできます。相談だけでも歓迎で、無理な勧誘はしません。"),
    ("塾は、成績が悪いときこそ行かせるべきですか？",
     "成績が下がった理由によります。授業の前提が抜けている場合は個別に戻る支援が効きますが、家庭学習の回し方や量の合わなさが原因なら、塾を足す前に学習の型を直すほうが先です。直近の答案を並べて原因を分けることが、判断の材料になります。原因の切り分けは無料相談でも相談できます。"),
    ("子どもが友達と一緒の塾に通いたがります。どう考えればよいですか？",
     "友達がいることは通いやすさの利点になりますが、授業の進度・レベル・宿題の量が子どもに合っているかは別に確認が必要です。体験授業で本人の手の動きと理解の様子を見てから決めるのが安全です。合わなければ、友達とは別の形（個別指導や家庭学習の支援）も選択肢になります。"),
    ("一人で勉強できない子には、塾が必要ですか？",
     "必要なのは塾そのものより、計画を立てて進み具合を確認する仕組みです。週ごとにやることを決め、終わりを確認する相手がいると、一人で進めにくい子でも学習が回り始めます。黒田塾の面談のみプラン（月額24,000円・税込）は、その確認の仕組みだけを使う形です。詳しくは料金ページと無料相談で確認できます。"),
    ("高校受験で、欠席が多いと内申に影響しますか？",
     "調査書の扱いや欠席の記録方法は、都道府県と学校で異なります。具体的な影響は、在籍する中学校と志望校の募集要項で確認するのが正本です。欠席が続いている場合は、学習の遅れを戻す計画とあわせて、学校への相談を早めに行うことが大切です。不登校の場合の受験の進め方は、学習ガイドでも案内しています。"),
    ("大学受験で、塾に1科目だけ通うことはできますか？",
     "できます。苦手な1科目に絞って授業を受け、他の科目は学校や自分で進める組み立ては一般的です。黒田塾でも、科目を絞った計画の相談ができますし、まずは単発添削（1答案3,000円・税込）やスポット相談（60分12,000円・税込）で1科目の答案を見てもらう入口もあります。料金の正本は料金ページです。"),
]
anchor_q = "偏差値が40台でも、大学受験の相談はできますか？"
vis_idx = html.find(f"<summary>{anchor_q}</summary>", html.find("<body"))
assert vis_idx > 0
end_idx = html.find("</details>", vis_idx) + len("</details>")
block = "".join(f'<details class="r6-faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in NEW)
html = html[:end_idx] + block + html[end_idx:]
marker = f'"name":"{anchor_q}"'
mi = html.find(marker); assert mi > 0
close_idx = html.find("}}", mi) + 2
jb = "," + ",".join(json.dumps({"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}}, ensure_ascii=False, separators=(",",":")) for q, a in NEW)
html = html[:close_idx] + jb + html[close_idx:]
p.write_text(html, encoding="utf-8")
t = p.read_text(encoding="utf-8")
qs = re.findall(r'"@type":"Question","name":"(.*?)"', t)
vis = re.findall(r'<details class="r6-faq"><summary>(.*?)</summary><p>(.*?)</p></details>', t[t.find("<body"):], re.S)
assert len(qs) == 88 and len(vis) == 88, (len(qs), len(vis))
assert all(qs[i] == v[0] for i, v in enumerate(vis)), "faq order mismatch"
print("faq 88 verified")

# ---------------- specialty/eigo ----------------
p = PUB / "specialty/eigo/index.html"
t = p.read_text(encoding="utf-8")
sec = ('<section id="grammar-recovery"><h2>英語の文法が苦手な場合は、長文の前に戻る場所がある</h2>'
 "<p>長文が読めない原因が、単語でも速さでもなく文法の抜けにあることは少なくありません。文の構造が取れないまま長文の演習量を増やしても、失点の場所は変わりません。文法の苦手は、項目の名前を覚えていないことではなく、文の中でその働きを見分けられない状態として現れます。</p>"
 "<p>戻り方は、文法書を最初から通読することではありません。長文や和訳で止まった文を取り出し、その文で必要だった文法事項だけを戻ります。関係詞で止まったなら関係詞の節の切り方、完了形の判断で迷ったなら時制の見分け方という具合に、失点した文と文法事項を一組にして直すと、戻る量が絞れます。</p>"
 "<p>目安として、文法の戻りは「例文で確認する→短い文で自分で分ける→元の長文に戻す」の3段階で回します。戻った事項は、次に同じ構造の文が出たときに自力で切れるかで定着を判断します。文法の抜けが広い場合は、計画の中で文法の戻りを先に置き、長文演習と並走させる組み立てが向いています。</p></section>")
t = once(t, '<section id="pricing-note">', sec + '<section id="pricing-note">', "eigo sec")
p.write_text(t, encoding="utf-8"); print("eigo ok")

# ---------------- specialty/sogogata ----------------
p = PUB / "specialty/sogogata/index.html"
t = p.read_text(encoding="utf-8")
sec = ('<section id="heigan"><h2>総合型選抜は併願できるか：募集要項が正本です</h2>'
 "<p>総合型選抜で他の大学や他の方式と併願できるかは、大学・学部ごとに決められていて、一律ではありません。専願を条件にする大学もあれば、併願を認める大学もあります。出願の可否は、志望先の募集要項の出願資格と併願の扱いの欄が正本です。塾や情報サイトの一般論で判断せず、受ける大学ごとに確認してください。</p>"
 "<p>確認の順番は、①併願が認められるか、②認められる場合の手続きと期限（入学手続きの締切・辞退の扱い）、③一般選抜との日程の重なり、の3点です。特に、合格後の入学手続き締切が一般選抜の結果発表より前に来る場合は、費用と判断の期限を先に家族で共有しておく必要があります。</p>"
 "<p>併願の組み立ては、第一志望の対策の軸を崩さないことが前提です。書類と面接の準備が複数校に分散すると、どの大学にも一貫した軸が届かなくなることがあります。校数を増やす前に、各大学が求める人物像と自分の軸の重なりを確認し、準備の総量が回る範囲で組み立てます。</p></section>")
t = once(t, '<section id="pricing-note">', sec + '<section id="pricing-note">', "sogogata sec")
p.write_text(t, encoding="utf-8"); print("sogogata ok")

# ---------------- hyotei-heikin ----------------
p = PUB / "study-guides/hyotei-heikin/index.html"
t = p.read_text(encoding="utf-8")
sec = ('<section id="sec-7"><h2>評定平均が3.5前後：指定校推薦の基準の確かめ方</h2>'
 "<p>「評定平均3.5で指定校推薦は使えるか」という相談は多くあります。ただし、指定校推薦の基準は大学と高校の組み合わせごとに決まり、同じ大学でも学部や年度で変わります。3.5という数字だけで可否は決まらず、自分の高校にその大学の指定校枠があるか、その枠の基準評定がいくつかが正本の確認事項です。基準は高校の進路指導を通じて示されるため、まず学校で確認してください。</p>"
 "<p>確認するときは、①志望する大学・学部の指定校枠が自分の高校にあるか、②基準となる評定平均と対象期間（いつの成績までか）、③校内選考の時期と、他に求められる条件（欠席日数や資格など）の3点をセットで聞きます。基準に少し届かない場合でも、残りの定期テストで評定を上げる余地と、公募推薦や総合型選抜への切り替えの期限を並べて判断できます。</p>"
 "<p>評定平均は、1回のテストで大きくは動きません。だからこそ、基準の確認を早く済ませ、残りのテストでどの科目の評定を優先して上げるかを決めることが、3.5前後の受験生にとって最も効果の大きい動きになります。具体的な上げ方は、この記事の「評定平均の上げ方」の節の順番で進めてください。</p></section>")
t = once(t, '<section id="faq">', sec + '<section id="faq">', "hyotei sec")
t = once(t, '<li><a href="#faq">よくある質問</a></li>',
         '<li><a href="#sec-7">評定平均が3.5前後：指定校推薦の基準の確かめ方</a></li><li><a href="#faq">よくある質問</a></li>', "hyotei toc")
p.write_text(t, encoding="utf-8"); print("hyotei ok")
