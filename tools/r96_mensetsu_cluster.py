#!/usr/bin/env python3
"""r96: 面接対策ガイドへ未着手P1クエリ2件（最近のニュース／併願質問）の節とFAQを追加する。冪等。"""
import json, re, sys
from pathlib import Path

P = Path(__file__).resolve().parent.parent / "public/study-guides/mensetsu-taisaku/index.html"
h = P.read_text(encoding="utf-8")
if "r96-news" in h:
    print("already applied"); sys.exit(0)

SEC_NEWS = '''<section id="r96-news"><h2>最近のニュースを聞かれたら、どう答えるか</h2><p>最近のニュースへの質問は、知識の量ではなく、志望分野への関心が日常とつながっているかを確認するものです。答えは「事実の要約→なぜ自分が関心を持ったか→大学で学びたいことへの接続」の順で組み立てると、短くても一貫します。</p><p>取り上げる題材は、志望学部・学科の学びに関係するものを1つ決めておきます。面接直前に慌てて探すのではなく、出願までの期間に、その話題の続報を追いながら「事実」と「自分の考え」を分けてメモしておくと、当日に言葉が詰まりにくくなります。事実の部分は出典を確認し、数字や固有名詞を曖昧なまま断言しないことも大切です。</p><p>意見を求められたら、賛否そのものよりも「どの点に注目し、何を確かめたいか」を述べる方が、入学後に学ぶ姿勢として伝わります。志望分野と直接つながらない話題を振られた場合は、無理に結びつけず、知っている範囲の事実と自分の受け止めを誠実に答えます。</p></section>'''
SEC_HEIGAN = '''<section id="r96-heigan"><h2>併願校を聞かれたら、どう答えるか</h2><p>併願について聞かれたら、隠したり取り繕ったりせず、事実を簡潔に答えるのが基本です。そのうえで、併願先を選んだ軸（学びたい内容や研究テーマの一貫性）を添えると、志望の軸がぶれていないことが伝わります。</p><p>答え方の要点は3つです。第一に、校名を聞かれたら事実どおりに答える（曖昧にごまかすと深掘りで矛盾が出ます）。第二に、この大学を志望する理由そのものは併願の有無と切り分けて、自分の言葉で言い切る。第三に、選抜区分によっては併願自体が認められない場合があるため、出願前に募集要項で併願の可否と入学手続きの条件を必ず確認しておく（指定校推薦など専願が条件の区分では、条件違反は合格取り消しにもつながります）。</p><p>「第一志望ですか」と重ねて聞かれた場合も、区分の条件と矛盾しない範囲で誠実に答えます。答えに迷うケースは、出願区分ごとに想定問答を用意しておくと当日に慌てません。</p></section>'''

anchor = '<section id="faq">'
assert anchor in h
h = h.replace(anchor, SEC_NEWS + SEC_HEIGAN + anchor, 1)

# TOC: add entries before the faq toc item
toc_anchor = '<li><a href="#faq">よくある質問</a></li>'
assert toc_anchor in h
h = h.replace(toc_anchor, '<li><a href="#r96-news">最近のニュースを聞かれたら、どう答えるか</a></li><li><a href="#r96-heigan">併願校を聞かれたら、どう答えるか</a></li>' + toc_anchor, 1)

FAQS = [
    ("最近のニュースについて聞かれたら、どう答えればいいですか？",
     "志望分野に関係する話題を1つ決め、「事実の要約→なぜ関心を持ったか→大学で学びたいことへの接続」の順で答えます。知識の量ではなく関心の一貫性が見られるため、事実と自分の考えを分けて準備しておくと安定します。"),
    ("併願校のことを面接で聞かれたら、正直に答えていいですか？",
     "はい。隠すと深掘りで矛盾が出るため、事実を簡潔に答え、併願先を選んだ軸（学びたい内容の一貫性）を添えるのが基本です。ただし選抜区分によっては併願が認められない場合があるため、募集要項で条件を必ず確認してください。"),
]
visible = "".join(
    f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQS)
last_faq_end = "相談だけでも歓迎です。</p></details>"
assert last_faq_end in h
h = h.replace(last_faq_end, last_faq_end + visible, 1)

# JSON-LD FAQPage: append to mainEntity of the FAQPage block for this page
def add_ld(html):
    pat = re.compile(r'(\{"@type": "Question", "name": "自分の志望理由が面接で通用するか分かりません。相談できますか？".*?\}\})(\])', re.S)
    m = pat.search(html)
    assert m, "ld faq anchor not found"
    add = "".join(
        ', {"@type": "Question", "name": %s, "acceptedAnswer": {"@type": "Answer", "text": %s}}'
        % (json.dumps(q, ensure_ascii=False), json.dumps(a, ensure_ascii=False))
        for q, a in FAQS)
    return html[:m.start()] + m.group(1) + add + m.group(2) + html[m.end():]
h = add_ld(h)

P.write_text(h, encoding="utf-8")
print("applied r96 sections + 2 FAQs")
