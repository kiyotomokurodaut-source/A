#!/usr/bin/env python3
"""r58: /faq/ に学習の進め方6問を追加（可視とFAQPage JSON-LDを完全同期）。"""
import json, pathlib, re

p = pathlib.Path("public/faq/index.html")
html = p.read_text(encoding="utf-8")

NEW = [
    ("共通テストまであと1ヶ月で、何を優先すればよいですか？",
     "新しい範囲を広げるより、解いた問題を取りこぼさない状態に近づけることを優先します。具体的には、過去問と模試の解き直しで失点の理由を分け、時間配分の練習と、科目ごとに絞った弱点の復習を組み合わせます。やることを増やすのではなく、残り期間で終えられる量に絞ることが大切です。学習ガイド「共通テストまであと1ヶ月の過ごし方」でも進め方を案内しています。残りの進め方に迷う場合は、無料相談で優先順位の整理から相談できます。"),
    ("過去問はいつから解き始めればよいですか？",
     "志望校の出題形式に慣れる目的の1年分は早めに解き、得点力を測る演習は基礎と頻出分野が一通り終わってから本格化させるのが目安です。開始が遅い場合も、年数を増やすより、解いた問題の解き直しと失点の記録を優先します。志望校と現在の進み具合によって配分は変わるため、学習ガイド「過去問はいつから始めるか」もあわせてご覧ください。個別の配分は無料相談でも相談できます。"),
    ("高校2年生はいつから塾を検討すればよいですか？",
     "決まった時期はありませんが、定期テストで同じ科目のつまずきが続く、受験までの計画を一人で立てられない、といった状態が見えたら早めの検討が向いています。高2のうちは全科目を塾に任せる必要はなく、苦手科目の立て直しや学習計画の確認だけの利用もできます。黒田塾では高1・高2向けの専門ページも用意しています。志望校が決まっていなくても相談できます。"),
    ("小論文の添削だけを単発で頼めますか？",
     "頼めます。単発添削は1答案3,000円（税込）で、継続受講を前提にしない単発の利用もできます。総合型選抜・学校推薦型選抜の志望理由書や小論文が対象です。答案の分量や提出形式は、申し込み時に確認します。継続的な対策を希望する場合は、小論文の専門ページで進め方を案内しています。"),
    ("共通テストの自己採点で出願先に迷ったとき、相談できますか？",
     "相談できます。自己採点の結果だけで決めず、志望校の募集要項と公表されている判定の見方を確認したうえで、出願先の候補を整理します。学習ガイド「共通テスト自己採点後の出願判断」でも確認の順序を案内しています。個別の状況はスポット相談（60分12,000円・税込）や無料相談で相談できます。"),
    ("模試でE判定でした。挽回の相談はできますか？",
     "相談できます。判定の文字だけで判断せず、答案と科目ごとの失点の内訳を見て、残り期間で直せる部分と直せない部分を分けることから始めます。学習ガイド「模試E判定からの巻き返し方」でも進め方を案内しています。回数を増やす前に、どこで止まっているかを確かめることが先です。相談だけでも歓迎で、無理な勧誘はしません。"),
]

# 1) visible: insert after the last details in #study section (浪人生…)
anchor_q = "浪人生でも対応できますか？"
# find visible occurrence (in body, after <body)
body_start = html.find("<body")
vis_idx = html.find(f"<summary>{anchor_q}</summary>", body_start)
assert vis_idx > 0
end_idx = html.find("</details>", vis_idx) + len("</details>")
visible_block = "".join(
    f'<details class="r6-faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in NEW
)
html = html[:end_idx] + visible_block + html[end_idx:]

# 2) JSON-LD: insert after the same question object in mainEntity
# The JSON is inside the first ld+json script; locate the question entry text pattern
pattern = '{"@type":"Question","name":"浪人生でも対応できますか？","acceptedAnswer":{"@type":"Answer","text":"対応しています。1日を埋める時間割ではなく、週ごとに成果を判定できる計画の立て方を案内しています。"}}'
assert pattern in html, "json anchor not found"
json_block = "," + ",".join(
    json.dumps({"@type": "Question", "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a}},
               ensure_ascii=False, separators=(",", ":"))
    for q, a in NEW
)
html = html.replace(pattern, pattern + json_block, 1)

p.write_text(html, encoding="utf-8")

# verify sync
text = p.read_text(encoding="utf-8")
qs = re.findall(r'"@type":"Question","name":"(.*?)"', text)
vis = re.findall(r'<details class="r6-faq"><summary>(.*?)</summary><p>(.*?)</p></details>', text[text.find("<body"):], re.S)
print("json questions:", len(qs))
print("visible faq:", len(vis))
# compare order/text
mismatch = []
for i, (vq, va) in enumerate(vis):
    if i >= len(qs) or qs[i] != vq:
        mismatch.append((i, vq))
print("order mismatches:", mismatch[:5])
# check answer text sync for new ones
for q, a in NEW:
    assert f"<summary>{q}</summary><p>{a}</p>" in text
    assert json.dumps(a, ensure_ascii=False) in text or a in text
print("new 6 verified in both visible and JSON-LD")
