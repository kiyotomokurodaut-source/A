#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r87（2026-12-02）: 本文が短かった補習（/hoshu/）と近くに塾がない方（/chiho-juku/）に
質問形式の節とFAQPageの質問を足す。5大学群の塾ページと塾の選び方ガイドを相互リンク。
実績・数値の新規記載はしない。冪等。"""
import json, re
from pathlib import Path

P = Path(__file__).resolve().parents[1] / "public"


def esc(t):
    return json.dumps(t, ensure_ascii=False)[1:-1]


def add_qa(rel, items, marker):
    f = P / rel / "index.html"; s = f.read_text()
    if marker in s:
        return
    html = "".join(
        f'<h2 id="{i}">{q}</h2><p class="answer-island"><strong>{a}</strong></p>' +
        "".join(f"<p>{x}</p>" for x in body)
        for i, q, a, body in items)
    k = s.find('<div class="case-cta">')
    assert k > 0, rel
    s = s[:k] + f"<!-- {marker} -->" + html + s[k:]
    m = re.search(r'"@type":"FAQPage".*?"mainEntity":\[', s, re.S)
    assert m, rel
    # mainEntity の閉じ括弧を探す
    depth, j = 1, m.end()
    while depth:
        c = s[j]
        if c == "[": depth += 1
        elif c == "]": depth -= 1
        j += 1
    add = "".join(',{"@type":"Question","name":"%s","acceptedAnswer":{"@type":"Answer","text":"%s"}}'
                  % (esc(q), esc(a)) for _, q, a, _ in items)
    s = s[:j - 1] + add + s[j - 1:]
    f.write_text(s); print("qa", rel, len(items))


add_qa("hoshu", [
    ("q-teiki", "定期テストの前だけ補習を受けることもできますか？",
     "できます。テスト範囲と日程が分かれば、残りの日数から何をどこまで仕上げるかを決めて進めます。",
     ["テスト範囲の中で、学校のワークやプリントの間違えた問題から先に解き直します。暗記で取れる範囲と、"
      "解き方を身につける範囲を分けて、日ごとの課題に落とします。テスト前だけ受ける場合の料金は、"
      '<a href="/pricing/">料金ページ</a>で確認できます。',
      '中学生の定期テストの進め方は<a href="/study-guides/koukou-teiki-test/">定期テスト対策のガイド</a>でも説明しています。']),
    ("q-koukousei", "高校生で授業についていけないときも補習できますか？",
     "できます。数学・英語・国語・社会は、つまずいた単元まで戻って、教科書と学校の教材で解き直します。",
     ["高校の授業は進むのが速く、一度止まると次の単元も分からなくなりがちです。先に止まっている単元を"
      "特定し、そこから学校の進度に追いつくまでの順番を決めます。理科は高校受験・共通テストのレベル"
      "までの対応です。"]),
    ("q-heiyou", "今通っている塾と併用できますか？",
     "できます。今の塾の宿題や学校の課題を優先して使い、分からないところの解き直しを担当します。",
     ["塾の授業で分からなかった問題を持ってきてもらい、どこで止まったかを確かめてから、同じ種類の問題を"
      "自力で解けるまで練習します。課題が多すぎて回らない場合は、優先順位を一緒に決めます。"]),
    ("q-erabikata", "補習塾を選ぶときは、何を確かめればよいですか？",
     "学校の教材を使うか、分かるところまで戻って教えるか、テストの日程から逆算するかの3つを確かめます。",
     ["受験塾の教材を補習に使うと、学校の授業とテストにつながりにくいことがあります。体験授業で、"
      "最近のテストの答案を見せて、どこから戻るかを具体的に説明してくれるかを見てください。"
      '選び方は<a href="/study-guides/hoshu-juku/">補習塾とは（進学塾との違い・選び方）</a>でも詳しく説明しています。']),
], "r87:hoshu")

add_qa("chiho-juku", [
    ("q-chugaku", "近くに中学受験の塾がなくても、中学受験はできますか？",
     "できます。算数を中心に、家庭学習の計画と解き直しをオンラインで支えられます。",
     ["中学受験は、受験する学校の候補と入試の形を先に確かめることから始めます。近くに中学受験の塾が"
      "なければ、市販の教材や通信教材を軸にして、分からない問題の解き直しと週ごとの計画を黒田塾が"
      '担当する形にできます。詳しくは<a href="/junior-high-exam/">中学受験の家庭教師・学習管理</a>で説明しています。']),
    ("q-koukou", "地方の高校受験にも対応していますか？",
     "対応しています。都道府県ごとに入試の仕組みが違うため、受験する県の入試の形と内申の扱いを確かめてから計画を立てます。",
     ["公立高校の入試は、県ごとに試験の形や内申点の扱いが違います。まず県の教育委員会が出す選抜要項で"
      '確かめ、定期テストと入試の両方に向けた計画にします。<a href="/study-guides/koukou-juken-online-juku/">'
      "高校受験のオンライン塾の選び方</a>もあわせて読めます。"]),
    ("q-joho", "地方だと受験の情報が少なくて不安です。どうすればよいですか？",
     "志望校の情報は、大学や学校の公式サイトと募集要項でほとんど確かめられます。確かめる順番を決めれば、住んでいる場所による差は小さくなります。",
     ["大切なのは、うわさや古い情報ではなく、受験する年度の募集要項で科目・配点・日程を確かめることです。"
      "無料相談では、志望校の候補を聞いたうえで、何をどこで確かめればよいかを一緒に整理します。"
      '地方の国公立大学の考え方は<a href="/study-guides/chihou-kokkouritsu-border/">地方国公立のボーダーの見方</a>で説明しています。']),
    ("q-erabikata", "地方からオンライン塾を選ぶときは、何を確かめればよいですか？",
     "同じ講師が続けて担当するか、答案を添削してもらえるか、学習計画まで見てもらえるかを確かめます。",
     ["オンライン塾は、毎回講師が変わるもの、映像授業が中心のもの、1人の講師が授業と計画を続けて担当する"
      "ものなど、形がさまざまです。近くに相談できる人が少ない地方では、状況を続けて知っている講師がいると"
      "計画を立て直しやすくなります。黒田塾では、授業・学習計画・答案添削を黒田清友が全回担当します。"]),
], "r87:chiho")

# 5大学群の塾ページ → 塾の選び方ガイド
PILLAR = {
    "todai-juku": ("todai-juku-choosing", "東大受験の塾の選び方"),
    "specialty/kyodai": ("kyodai-juku-choosing", "京大対策の塾の選び方"),
    "specialty/sokei-juku": ("sokei-juku-choosing", "早慶対策の塾の選び方"),
    "specialty/march": ("march-juku-choosing", "MARCH対策の塾の選び方"),
    "specialty/kankandoritsu": ("kankandoritsu-juku-choosing", "関関同立対策の塾の選び方"),
}
for rel, (slug, label) in PILLAR.items():
    f = P / rel / "index.html"; s = f.read_text()
    if 'class="r87-choose"' in s:
        continue
    k = s.find('<section id="faq"')
    assert k > 0, rel
    s = s[:k] + (f'<p class="r87-choose">ほかの塾と比べるときに確かめる項目は、'
                 f'<a href="/study-guides/{slug}/">{label}</a>にまとめています。</p>') + s[k:]
    f.write_text(s); print("pillar", rel)

# 塾の選び方ガイド同士を相互リンク
links = [("todai-juku-choosing", "東大"), ("kyodai-juku-choosing", "京大"),
         ("sokei-juku-choosing", "早慶"), ("march-juku-choosing", "MARCH"),
         ("kankandoritsu-juku-choosing", "関関同立")]
for slug, _ in links:
    f = P / "study-guides" / slug / "index.html"; s = f.read_text()
    if 'class="r87-choose-all"' in s:
        continue
    others = "・".join(f'<a href="/study-guides/{o}/">{n}</a>' for o, n in links if o != slug)
    k = s.find('<section id="faq"')
    assert k > 0, slug
    s = s[:k] + f'<p class="r87-choose-all">ほかの大学群の塾の選び方：{others}</p>' + s[k:]
    f.write_text(s); print("choose-all", slug)

# 新ガイドの更新日を公開日にそろえる（テンプレート由来の 2026-11-29 を置換）
for slug in ("sokei-juku-choosing", "march-juku-choosing", "kyodai-juku-choosing", "kankandoritsu-juku-choosing"):
    f = P / "study-guides" / slug / "index.html"; s = f.read_text()
    t = (s.replace('更新日：<time datetime="2026-11-29">2026年11月29日', '更新日：<time datetime="2026-12-02">2026年12月2日')
          .replace('"dateModified":"2026-11-29"', '"dateModified":"2026-12-02"')
          .replace('"dateModified": "2026-11-29"', '"dateModified": "2026-12-02"')
          .replace('<meta content="2026-11-29" name="last-modified"/>', '<meta content="2026-12-02" name="last-modified"/>'))
    if t != s: f.write_text(t); print("date", slug)
