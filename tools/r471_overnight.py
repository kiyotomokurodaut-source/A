#!/usr/bin/env python3
"""r471 (overnight 2026-12-25 cycle 6): ハブ双方向リンク＋旧帝大英語/数学FAQ＋共通テスト弱ガイド補完。冪等。

案1: /specialty/kyotsu-test/ と /specialty/kyutei/ に相互リンク節を新設。
案2: kyutei-eigo / kyutei-sugaku のFAQに過去問の使い方Q&A各1件（可視＋JSON-LD一致）。未検証の数値は書かない。
案3: kyotsu-after-march(8) / kyotsu-tokuten-ichiran(8) / kyotsu-joho-data(8) / kyotsu-joho-programming(8)
     へ強い関連ページ3件からリンク節を新設。
"""
import json as _json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

FAQS = [
    {
        "file": "specialty/kyutei-eigo/index.html",
        "h2": '<section id="faq"><h2>よくある質問</h2>',
        "first_q": "旧帝大 英語 塾に強い塾はどこですか？",
        "q": "旧帝大の英語の過去問は、いつから何年分を解くべきですか？",
        "a": ("目安として、基礎固めが終わった段階から志望校の過去問に入り、直前期までに複数年分を時間を計って解く進め方が基本です。"
              "ただし必要な年数や開始時期は、現在の得点と志望校までの差で変わります。"
              "解いた後は、訳せなかった文や書けなかった英作文をそのままにせず、答案を添削してもらって弱点を特定してから次の年度に進む方が、年数をこなすだけより効果的です。"
              "出題形式と配点は大学・学部で異なるため、募集要項と過去問で志望校の形式を確認してください。"),
    },
    {
        "file": "specialty/kyutei-sugaku/index.html",
        "h2": '<section id="faq"><h2>よくある質問</h2>',
        "first_q": "旧帝大 数学 塾に強い塾はどこですか？",
        "q": "旧帝大の数学の過去問で、解けない問題に出会ったときはどうすればいいですか？",
        "a": ("まず制限時間内では、解ける問題と部分点を取れる問題を優先し、解けない問題に固執しないことが大切です。"
              "復習では、解説を読む前に自分がどこまで方針を立てられたかを確認し、方針が立たなかったのか、計算や場合分けで崩れたのかを切り分けてください。"
              "切り分けができれば、次に補うべき単元や書き方が明確になります。"
              "答案は途中式まで含めて添削を受けることで、部分点の取り方も含めて改善できます。"),
    },
]


def add_faq(spec):
    p = PUB / spec["file"]
    s = p.read_text(encoding="utf-8")
    changed = 0
    if f'<summary>{spec["q"]}</summary>' not in s:
        assert spec["h2"] in s, f'{spec["file"]}: faq h2 anchor not found'
        details = f'<details class="answer-box"><summary>{spec["q"]}</summary><p>{spec["a"]}</p></details>'
        s = s.replace(spec["h2"], spec["h2"] + details, 1)
        changed += 1
        print(f'{spec["file"]}: inserted visible FAQ')
    if f'"name":"{spec["q"]}"' not in s:
        first = f'"name":"{spec["first_q"]}"'
        assert first in s, f'{spec["file"]}: JSON-LD first question not found'
        entry = ('{"@type":"Question","name":' + _json.dumps(spec["q"], ensure_ascii=False) +
                 ',"acceptedAnswer":{"@type":"Answer","text":' + _json.dumps(spec["a"], ensure_ascii=False) + '}},')
        s = s.replace('{"@type":"Question",' + first, entry + '{"@type":"Question",' + first, 1)
        changed += 1
        print(f'{spec["file"]}: inserted JSON-LD FAQ')
    if changed:
        p.write_text(s, encoding="utf-8")
    return changed


SECTIONS = [
    {
        "file": "specialty/kyotsu-test/index.html",
        "sec_id": "r471-kyotsu-to-kyutei",
        "section": """
<section id="r471-kyotsu-to-kyutei"><h2>旧帝大志望の方へ：共通テストの先にある二次試験対策</h2>
<p>旧帝大では共通テストの得点だけでなく、二次試験の記述力が合否を分けます。共通テスト対策と並行して、二次試験の科目別対策と各校の合格最低点の見方も早めに確認してください。</p>
<ul>
<li><a href="/specialty/kyutei/">旧帝大対策の全体像</a>｜7校の特徴と対策の進め方</li>
<li><a href="/specialty/kyutei/#r469-kyutei-analysis-links">旧帝大7校の合格最低点の見方（公式公表値）</a>｜自己採点とあわせて読む各校の分析</li>
<li><a href="/specialty/kyutei-eigo/">旧帝大の英語対策</a>｜共通テストの読解から二次試験の記述・英作文へ</li>
<li><a href="/specialty/kyutei-kokugo/">旧帝大の国語対策</a>｜二次国語の記述の書き方</li>
<li><a href="/specialty/kyutei-sugaku/">旧帝大の数学対策</a>｜方針の立て方と部分点の取り方</li>
<li><a href="/specialty/kyutei-shoronbun/">旧帝大の小論文対策</a>｜後期日程などで課される資料論述への備え</li>
</ul>
""" + CTA.format(lead="旧帝大志望で、共通テストと二次の配分に迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接計画を見ます。") + """
</section>
""",
    },
    {
        "file": "specialty/kyutei/index.html",
        "sec_id": "r471-kyutei-to-kyotsu",
        "section": """
<section id="r471-kyutei-to-kyotsu"><h2>旧帝大志望の共通テスト対策：科目別の進め方</h2>
<p>旧帝大の一次試験である共通テストは、二次試験への足切りと配点の両面で重要です。科目ごとの対策ガイドで、時間配分と得点の取り方を確認してください。</p>
<ul>
<li><a href="/specialty/kyotsu-test/">共通テスト対策の全体像</a>｜時間配分と科目別対策の考え方</li>
<li><a href="/study-guides/kyotsu-eigo/">共通テスト英語の対策</a>｜リーディングとリスニングの進め方</li>
<li><a href="/study-guides/kyotsu-kokugo/">共通テスト国語の対策</a>｜時間配分と選択肢の切り方</li>
<li><a href="/study-guides/kyotsu-math-1a/">共通テスト数学ⅠAの対策</a>｜誘導に乗る解き方と時間配分</li>
<li><a href="/study-guides/kyotsu-math-2bc/">共通テスト数学ⅡBCの対策</a>｜選択問題の選び方と進め方</li>
</ul>
""" + CTA.format(lead="旧帝大志望で、共通テストの科目配分に迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接計画を見ます。") + """
</section>
""",
    },
    {
        "file": "study-guides/kyotsu-self-scoring/index.html",
        "sec_id": "r471-scoring-next-links",
        "section": """
<section id="r471-scoring-next-links"><h2>自己採点のあとに確認したい、得点の見方と3月までの動き</h2>
<p>自己採点が終わったら、得点調整の仕組みと、国公立の後期日程まで含めた3月までの動き方もあわせて確認してください。</p>
<ul>
<li><a href="/study-guides/kyotsu-tokuten-ichiran/">共通テストの得点調整とは：一覧で分かる仕組み</a>｜科目間の有利・不利を調整する制度の読み方</li>
<li><a href="/study-guides/kyotsu-after-march/">共通テスト後の3月までの過ごし方</a>｜後期日程や追加合格まで含めた最後の動き方</li>
</ul>
""" + CTA.format(lead="自己採点の結果を見て、出願と今後の動き方に迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接状況を聞いて一緒に整理します。") + """
</section>
""",
    },
    {
        "file": "study-guides/kyotsu-after-switch/index.html",
        "sec_id": "r471-after-switch-links",
        "section": """
<section id="r471-after-switch-links"><h2>共通テスト後の切り替えで、最後まで残る選択肢</h2>
<p>二次試験への切り替えと並行して、早慶など私立の結果を受けた動き方と、3月まで続く国公立の後期日程の選択肢も確認しておくと、最後まで判断を誤りません。</p>
<ul>
<li><a href="/study-guides/kyotsu-after-sokei/">共通テスト後の早慶受験への切り替え方</a>｜私立の入試に向けた調整の進め方</li>
<li><a href="/study-guides/kyotsu-after-march/">共通テスト後の3月までの過ごし方</a>｜後期日程や追加合格まで含めた最後の動き方</li>
</ul>
""" + CTA.format(lead="共通テスト後の切り替え方に迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接状況を聞いて一緒に整理します。") + """
</section>
""",
    },
    {
        "file": "specialty/kyotsu-test/index.html",
        "sec_id": "r471-kyotsu-joho-links",
        "section": """
<section id="r471-kyotsu-joho-links"><h2>情報Iの対策：データ活用とプログラミングの読み方</h2>
<p>共通テストの情報Iは、分野ごとの出題の特徴を知っておくと対策の配分を決めやすくなります。データの活用とプログラミングの2分野は、専用のガイドで進め方を確認してください。</p>
<ul>
<li><a href="/study-guides/kyotsu-joho-data/">共通テスト情報I：データの活用の対策</a>｜統計の読み取りと計算の進め方</li>
<li><a href="/study-guides/kyotsu-joho-programming/">共通テスト情報I：プログラミングの対策</a>｜疑似言語の読み方と処理の追い方</li>
</ul>
""" + CTA.format(lead="情報Iにどれくらい時間を割くべきか迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接計画を見ます。") + """
</section>
""",
    },
]


def add_section(rel, sec_id, section):
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    if sec_id in s:
        print(f"{rel}: already present, skip")
        return 0
    anchor = '<section id="faq">'
    assert s.count(anchor) == 1, f"{rel}: faq anchor count = {s.count(anchor)}"
    s = s.replace(anchor, section.lstrip("\n") + anchor, 1)
    p.write_text(s, encoding="utf-8")
    print(f"{rel}: inserted {sec_id}")
    return 1


if __name__ == "__main__":
    total = 0
    for spec in FAQS:
        total += add_faq(spec)
    for g in SECTIONS:
        total += add_section(g["file"], g["sec_id"], g["section"])
    print("total changes:", total)
