#!/usr/bin/env python3
"""r59: /faq/ に学習の進め方6問を追加（可視とFAQPage JSON-LDを完全同期）。"""
import json, pathlib, re

p = pathlib.Path("public/faq/index.html")
html = p.read_text(encoding="utf-8")

NEW = [
    ("共通テスト英語は、時間配分をどう決めればよいですか？",
     "大問ごとに目安の時間を先に決め、制限時間内に解き切る練習を繰り返すことが基本です。解き終わらない場合は、読む速度の問題か、設問の処理で止まっているのかを模試の記録で切り分けます。学習ガイド「共通テスト英語の時間配分」でも進め方を案内しています。個別の配分は無料相談でも相談できます。"),
    ("共通テスト数学は、時間配分をどう練習すればよいですか？",
     "大問ごとに予定時間を決め、解いた直後に予定と実績の差と、その理由を記録して次回に直す進め方が向いています。学習ガイド「共通テスト数学の時間配分」でも記録の付け方を案内しています。時間をかければ解ける問題と、途中で止まる問題を分けて見ることが先です。相談だけでも歓迎で、無理な勧誘はしません。"),
    ("受験勉強の計画は、どう立てればよいですか？",
     "志望校の試験日から逆算し、月ごと・週ごとに終える範囲を決め、週の終わりに進み具合を確認して直す形が続けやすい進め方です。学習ガイド「週間計画の立て方」でも具体例を案内しています。計画が崩れたときは、量を増やすのではなく優先順位を組み替えます。個別の計画は無料相談でも相談できます。"),
    ("志望理由書は、どう書けばよいですか？",
     "志望する理由、大学で学びたいこと、将来の方向を、自分の経験とつなげて具体的に書くことが基本です。学習ガイド「志望理由書の書き方」でも構成を案内しています。大学・学部の募集要項で求められる内容や文字数が異なるため、要項の確認が先です。単発添削（1答案3,000円・税込）でも相談できます。"),
    ("高校受験のオンライン個別指導にも対応していますか？",
     "対応しています。黒田塾はオンライン専業で、中学受験・高校受験・大学受験の個別指導を行っています。常設の対面の教室はありません（東京都内での出講は応相談）。志望校や現在の学習状況に合わせて、授業と学習計画を組み立てます。詳しくは無料相談で相談できます。"),
    ("偏差値が40台でも、大学受験の相談はできますか？",
     "相談できます。偏差値の数字だけで判断せず、答案と科目ごとのつまずきの内訳を見て、残り期間で直せる部分から順に進めます。志望校が決まっていなくても相談できます。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。"),
]

anchor_q = "模試でE判定でした。挽回の相談はできますか？"
body_start = html.find("<body")
vis_idx = html.find(f"<summary>{anchor_q}</summary>", body_start)
assert vis_idx > 0, "visible anchor not found"
end_idx = html.find("</details>", vis_idx) + len("</details>")
visible_block = "".join(
    f'<details class="r6-faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in NEW
)
html = html[:end_idx] + visible_block + html[end_idx:]

# JSON-LD: find the E判定 question object by name and append after its closing
marker = '"name":"模試でE判定でした。挽回の相談はできますか？"'
mi = html.find(marker)
assert mi > 0, "json anchor not found"
# acceptedAnswer text ends with "}}" after marker
close_idx = html.find("}}", mi) + 2
json_block = "," + ",".join(
    json.dumps({"@type": "Question", "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a}},
               ensure_ascii=False, separators=(",", ":"))
    for q, a in NEW
)
html = html[:close_idx] + json_block + html[close_idx:]
p.write_text(html, encoding="utf-8")

text = p.read_text(encoding="utf-8")
qs = re.findall(r'"@type":"Question","name":"(.*?)"', text)
vis = re.findall(r'<details class="r6-faq"><summary>(.*?)</summary><p>(.*?)</p></details>', text[text.find("<body"):], re.S)
print("json questions:", len(qs))
print("visible faq:", len(vis))
mismatch = [(i, vq) for i, (vq, va) in enumerate(vis) if i >= len(qs) or qs[i] != vq]
print("order mismatches:", mismatch[:5])
for q, a in NEW:
    assert f"<summary>{q}</summary><p>{a}</p>" in text
    assert a in text
print("new 6 verified")
