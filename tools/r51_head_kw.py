#!/usr/bin/env python3
"""r51: ヘッドKW受けページ強化バッチ（最強化バッチ 2026-11-30）。

- /specialty/sokei-juku/ に「早稲田と慶應の違い」「合格最低点の見方」を追加し FAQ+2。
- 大学別ハブ（早稲田・慶應・東大・京大・医学部・旧帝大・地方国公立）に
  「塾の選び方」節と FAQ を追加。
- 推薦系（suisen/sogogata）に役割明示の節と FAQ を追加。
- /online-tutoring/ の title を「大学受験のオンライン塾」に最適化し FAQ+1。
- /juku/ の専門対策リンクを補完。/university-exam/ に専門ハブ節と FAQ 節
  （FAQPage JSON-LD 含む）を新設。/specialty/kou1-kou2/ に FAQ+1。

FAQ は可視（details.answer-box）と FAQPage JSON-LD を必ず同期させる。
料金・実績は正本どおり。未検証の数値は書かない。
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"

LD_RE = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)


def load(rel: str) -> tuple[Path, str]:
    p = PUBLIC / rel / "index.html"
    return p, p.read_text(encoding="utf-8")


def save(p: Path, html: str) -> None:
    p.write_text(html, encoding="utf-8")


def once(html: str, old: str, new: str, label: str) -> str:
    n = html.count(old)
    assert n == 1, f"{label}: anchor count={n} for {old[:60]!r}"
    return html.replace(old, new, 1)


def graph(html: str) -> tuple[re.Match, dict]:
    m = LD_RE.search(html)
    assert m, "ld+json not found"
    return m, json.loads(m.group(1))


def put_graph(html: str, m: re.Match, data: dict) -> str:
    raw = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return html[: m.start(1)] + raw + html[m.end(1):]


def find_faqpage(html: str):
    """全 ld+json ブロックから FAQPage ノードを探す。(match, data, node) を返す。"""
    for m in LD_RE.finditer(html):
        try:
            data = json.loads(m.group(1))
        except json.JSONDecodeError:
            continue
        if not isinstance(data, dict):
            continue
        if data.get("@type") == "FAQPage":
            return m, data, data
        for node in data.get("@graph", []):
            if node.get("@type") == "FAQPage":
                return m, data, node
    return None, None, None


def add_faq(html: str, qa: list[tuple[str, str]], label: str) -> str:
    """可視 FAQ と JSON-LD FAQPage に同じ Q&A を末尾追加する。"""
    start = html.index('<section id="faq">')
    end = html.index("</section>", start)
    visible = "".join(
        f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
        for q, a in qa
    )
    html = html[:end] + visible + html[end:]
    m, data, node = find_faqpage(html)
    assert node is not None, f"{label}: FAQPage node missing"
    for q, a in qa:
        node["mainEntity"].append(
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
        )
    return put_graph(html, m, data)


def add_section_before_r27(html: str, section: str, label: str) -> str:
    anchor = "<!-- r27:cro-mid:start -->"
    return once(html, anchor, section + anchor, label)


def toc_add(html: str, entries: list[tuple[str, str]], label: str) -> str:
    """r7-toc の FAQ 項目の直前に目次項目を差し込む。"""
    toc_start = html.index('class="r7-toc"')
    toc_end = html.index("</nav>", toc_start)
    toc = html[toc_start:toc_end]
    faq_li = '<li><a href="#faq">'
    assert faq_li in toc, f"{label}: toc faq li not found"
    add = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in entries)
    toc = toc.replace(faq_li, add + faq_li, 1)
    return html[:toc_start] + toc + html[toc_end:]


def verify_faq_sync(rel: str) -> None:
    _, html = load(rel)
    start = html.index('<section id="faq">')
    end = html.index("</section>", start)
    sec = html[start:end]
    visible = [
        (re.sub(r"<[^>]+>", "", q).strip(), re.sub(r"<[^>]+>", "", a).strip())
        for q, a in re.findall(
            r"<summary>(.*?)</summary><p>(.*?)</p>", sec, re.S)
    ]
    _, _, node = find_faqpage(html)
    assert node is not None, f"{rel}: FAQPage missing at verify"
    ld = [(e["name"], e["acceptedAnswer"]["text"]) for e in node["mainEntity"]]
    assert visible == ld, f"{rel}: FAQ sync mismatch\n{visible}\nvs\n{ld}"
    print(f"  FAQ sync OK: {rel} ({len(ld)}問)")


# ---------------------------------------------------------------- sokei-juku
def sokei() -> None:
    rel = "specialty/sokei-juku"
    p, html = load(rel)
    diff = (
        '<section id="sokei-diff"><h2>早稲田と慶應は、対策の組み立てが違う</h2>'
        '<p>「早慶」という括りで塾を探す方は多いですが、実際の入試は大学ごと・学部ごとに別物です。'
        '対策でも塾選びでも、まず分けるべきは「早稲田の形式」と「慶應の形式」です。'
        '違いの大枠を押さえると、科目ごとの力の入れどころが見えてきます。</p>'
        '<div class="table-scroll"><table class="guide-table"><thead><tr><th>観点</th>'
        '<th>早稲田大学</th><th>慶應義塾大学</th></tr></thead><tbody>'
        '<tr><th>英語</th><td>学部ごとに形式が大きく違い、長文の量と速さへの対応が中心になる</td>'
        '<td>長文読解がほぼ全学部の土台。読み切る速度と正確さが先に立つ</td></tr>'
        '<tr><th>数学</th><td>文系学部で数学を選択できる場合があり、得点源として設計できる</td>'
        '<td>経済・商など、方式によって数学の比重が変わる。使う方式で位置づけが決まる</td></tr>'
        '<tr><th>国語</th><td>現代文・古文・漢文の範囲と、記述の有無が学部で違う</td>'
        '<td>一般選抜では、国語の代わりに小論文が課される学部が多い</td></tr>'
        '<tr><th>小論文・論述</th><td>一部の学部で、論述・小論文型の出題がある</td>'
        '<td>多くの学部で小論文が合否を分ける。対策の開始時期が結果に直結する</td></tr>'
        '<tr><th>共通テスト</th><td>利用できる方式のある学部では、得点の使い方が方式ごとに決まる</td>'
        '<td>一般選抜の中心は学部独自試験で、対策の軸は独自試験に置く</td></tr>'
        '</tbody></table></div>'
        '<h3>早稲田の科目別対策の要点</h3>'
        '<p>英語は、志望学部の形式（長文の分量・設問の型）を過去問で先に把握し、基礎固めと並行して形式別の演習に入ります。'
        '学部が変われば効く対策も変わるため、演習素材は志望学部に寄せます。</p>'
        '<p>数学で受験する場合は、標準問題を落とさない完成度が先です。解法の暗記ではなく、答案の書き方まで含めて添削で確認します。'
        '国語・社会は、現代文の記述がある学部では「書く量」が、その他の学部では知識の正確さが効きます。'
        '社会は、用語を正確に書けるところまで確認します。</p>'
        '<h3>慶應の科目別対策の要点</h3>'
        '<p>英語は、長文を最後まで読み切る訓練が全学部の土台です。速さと正確さのどちらで落としているかを、答案で分けて直します。</p>'
        '<p>小論文は、構成の型と発想の引き出しを短期では作れません。週1本のペースで書き、添削と書き直しを回すことが最優先です。'
        '数学・社会は、方式によって比重が変わるため、使う方式を固定してから配分を決めます。'
        '社会で論述が出る学部は、知識を文章で説明する訓練を加えます。</p></section>'
    )
    html = add_section_before_r27(html, diff, "sokei diff")
    score = (
        '<section id="passing-score"><h2>合格最低点の見方：公表値をどう使うか</h2>'
        '<p>合格最低点は、大学が公式に公表する入試結果の資料で確認するのが正本です。'
        '塾や予備校のサイトの転載は、年度や方式の取り違えが起きやすいため、最終確認は大学の公表資料で行ってください。</p>'
        '<p>見る際の注意は3つです。1つ目は、学部・方式ごとに値が違い、「早慶の合格最低点」という一つの数字はないこと。'
        '2つ目は、年度によって難易度とともに動くため、1年分だけで判断しないこと。'
        '3つ目は、公表値が素点そのままと限らず得点の調整が行われる場合があるため、'
        '「あと何点必要か」を素点の単純な差で読まないことです。</p>'
        '<p>黒田塾では、合格最低点を「目標の一点」としてではなく、科目ごとの失点配分を設計する材料として使います。'
        '過去問を解いた記録（科目別の得点・時間配分・失点の原因）と公表値を並べ、どの科目で何点を取りにいくかを決めます。'
        '見方の実務は、学習ガイドの<a href="/study-guides/sokei-passing-score/">早慶の合格最低点の見方</a>でも整理しています。</p></section>'
    )
    html = add_section_before_r27(html, score, "sokei score")
    html = toc_add(
        html,
        [("sokei-diff", "早稲田と慶應の違い"), ("passing-score", "合格最低点の見方")],
        "sokei toc",
    )
    html = add_faq(html, [
        ("早慶対策の塾は、どう選べばいいですか？",
         "見るべき点は3つです。1つ目は、志望学部・方式ごとの形式に合わせて演習を組めるか。"
         "2つ目は、小論文・論述・記述の添削が継続的に受けられるか。"
         "3つ目は、計画を作る人と添削する人が同じで、記録が文章で残るかです。"
         "大手予備校の授業で知識を入れ、個別指導で学部別の演習と添削を補う分担も可能です。"
         "黒田塾は代表が全回を直接担当し、面談のみのプランで予備校との併用もできます。"),
        ("合格最低点は、どこで確認できますか？",
         "大学が公式に公表する入試結果の資料が正本です。学部・方式・年度ごとに値が違い、"
         "得点調整が行われる場合もあるため、塾や予備校のサイトの転載だけで判断せず、公表資料で確認してください。"
         "目標設定では、最低点を一点の目標にするのではなく、科目ごとの失点配分を決める材料として使うのが安全です。"),
    ], "sokei faq")
    save(p, html)
    print("sokei-juku done")



CARDS_OPEN = '<div class="r9-card-grid">'
CARD = '<div class="r9-card"><h3>{t}</h3><p>{b}</p></div>'


def cards_section(sid: str, h2: str, intro: str,
                  cards: list[tuple[str, str]], outro: str = "") -> str:
    body = "".join(CARD.format(t=t, b=b) for t, b in cards)
    return (f'<section id="{sid}"><h2>{h2}</h2><p>{intro}</p>'
            f'{CARDS_OPEN}{body}</div>'
            + (f"<p>{outro}</p>" if outro else "") + "</section>")


def waseda() -> None:
    rel = "specialty/waseda"
    p, html = load(rel)
    sec = cards_section(
        "juku-conditions", "早稲田対策で、塾に求めるべき3つの条件",
        "早稲田の入試は学部ごとに形式が違うため、「早稲田に強い」という評判だけでは選べません。"
        "次の3点が具体的にどうなっているかで判断してください。",
        [("学部別の形式に対応しているか",
          "演習素材と時間配分の設計が、志望学部に寄せられるか。学部が違えば、効く対策も変わります。"),
         ("答案の添削が継続的に受けられるか",
          "記述・論述のある学部では、解いた答案への指摘と書き直しの循環が結果を分けます。"),
         ("計画を作る人と教える人が同じか",
          "担当が分かれると、模試の結果を計画に反映する速度が落ちます。記録が文章で残る体制かも確認してください。")],
        "黒田塾は、代表が計画から添削までを一人で担当します。"
        "学部ごとの進め方は、このページの「学部別の対策ページ」で確認してください。",
    )
    html = add_section_before_r27(html, sec, "waseda sec")
    html = add_faq(html, [
        ("早稲田対策は、いつから始めるべきですか？",
         "志望学部の形式を知る作業は、高2までに済ませるのが理想です。高3からでも、現在地と形式の差を測れば配分を組み直せます。"
         "始める時期よりも、演習が志望学部の形式に合っているかが結果を分けます。"),
    ], "waseda faq")
    save(p, html)
    print("waseda done")


def keio() -> None:
    rel = "specialty/keio"
    p, html = load(rel)
    sec = cards_section(
        "juku-conditions", "慶應対策で、塾に求めるべき3つの条件",
        "慶應の入試は、英語の長文と小論文という軸が学部を越えて共通します。"
        "「慶應に強い」という評判ではなく、次の3点が具体的にどうなっているかで判断してください。",
        [("小論文の添削を継続できるか",
          "慶應は多くの学部で小論文が合否を分けます。週1本書いて直す循環を、早い時期から回せる体制かが最重要です。"),
         ("英語の長文を読み切る訓練があるか",
          "長文読解は、ほぼ全学部の土台です。速さと正確さのどちらで落としているかを答案で分けて直せるかを見てください。"),
         ("学部・方式ごとに配分を設計できるか",
          "数学を使うか、社会で受けるかで配分が変わります。方式を固定したうえで計画を作れるかが条件です。")],
        "黒田塾は、代表が計画から小論文の添削までを一人で担当します。",
    )
    html = add_section_before_r27(html, sec, "keio sec")
    html = add_faq(html, [
        ("慶應対策は、いつから始めるべきですか？",
         "小論文の訓練に時間がかかるため、書く練習は高2から始めるのが理想です。高3からでも、英語の読み切りと小論文の型作りを並行すれば間に合う設計は可能です。"
         "開始時期より、添削を受けて書き直す循環が回っているかが結果を分けます。"),
    ], "keio faq")
    save(p, html)
    print("keio done")


def todai() -> None:
    rel = "todai-juku"
    p, html = load(rel)
    sec = cards_section(
        "juku-choice", "東大対策の塾を選ぶときの確認点",
        "東大の二次試験は記述中心で、対策の中心は「解いた答案をどう直すか」にあります。"
        "塾選びでは、次の3点を確認してください。",
        [("記述答案の添削量と残り方",
          "添削の頻度と、指摘が文章で残るか。口頭だけの指導では、同じ失点を繰り返します。"),
         ("科目横断の計画設計",
          "英語・数学・国語・社会の配分を、一つの計画で管理できるか。科目ごとの勉強の足し算では、全体の配分が崩れます。"),
         ("過去問の使い方",
          "年度ごとの記録と解き直しまで設計されているか。解いて終わりの演習では、失点の原因が残ります。")],
        "黒田塾は、東大教育学部卒の代表が計画・授業・添削の全回を担当します。",
    )
    html = add_section_before_r27(html, sec, "todai sec")
    html = add_faq(html, [
        ("東大対策の塾は、どう選べばいいですか？",
         "確認点は3つです。1つ目は、記述答案の添削が継続的に受けられ、指摘が文章で残るか。"
         "2つ目は、英語・数学・国語・社会の配分を一つの計画で管理できるか。"
         "3つ目は、過去問の記録と解き直しまで設計されているかです。"
         "黒田塾は代表が全回を直接担当し、大手予備校との併用を前提にした設計もできます。"),
    ], "todai faq")
    save(p, html)
    print("todai-juku done")


def kyodai() -> None:
    rel = "specialty/kyodai"
    p, html = load(rel)
    html = add_faq(html, [
        ("京大対策の塾は、どう選べばいいですか？",
         "前期日程のみ・記述中心という形式に合わせ、1つ目は記述答案の添削が継続的に受けられるか、"
         "2つ目は共通テストと二次の配分を学部ごとに設計できるか、"
         "3つ目は併願校（大阪大学・神戸大学・関関同立など）まで一つの計画に入るか、の3点で判断してください。"
         "黒田塾は代表が計画から添削までを一人で担当します。"),
    ], "kyodai faq")
    save(p, html)
    print("kyodai done")


def igakubu() -> None:
    rel = "specialty/igakubu-juku"
    p, html = load(rel)
    sec = (
        '<section id="role-split"><h2>医学部受験で、塾に頼る部分と頼らない部分</h2>'
        '<p>医学部受験は科目数が多く、すべてを一つの塾で賄う必要はありません。役割を分けると、費用も時間も無駄が減ります。</p>'
        '<div class="table-scroll"><table class="guide-table"><thead><tr><th>区分</th><th>内容</th>'
        '<th>向いている頼り方</th></tr></thead><tbody>'
        '<tr><th>演習量の確保（理科・数学）</th><td>問題量をこなす訓練</td>'
        '<td>学校・予備校の授業と問題集で賄い、計画だけを個別で管理する分担も可能です。黒田塾は、二次レベルの理科は指導対象外です</td></tr>'
        '<tr><th>英語・数学の答案添削</th><td>記述の減点箇所の特定と、書き方の修正</td>'
        '<td>個別指導で答案を見せる形が効きます</td></tr>'
        '<tr><th>面接・小論文</th><td>志望動機の言語化と模擬面接</td>'
        '<td>個別の添削・練習が中心です。単発のスポット相談（60分12,000円・税込）からでも始められます</td></tr>'
        '<tr><th>計画と進捗管理</th><td>科目横断の配分と、模試結果を受けた組み直し</td>'
        '<td>面談のみの学習管理プラン（月額24,000円・税込）で担う形があります</td></tr>'
        '</tbody></table></div></section>'
    )
    html = add_section_before_r27(html, sec, "igakubu sec")
    html = add_faq(html, [
        ("医学部対策の塾は、どう選べばいいですか？",
         "1つ目は、面接・小論文まで一つの計画に入るか。2つ目は、理科など自塾で扱わない科目の分担を正直に示しているか。"
         "3つ目は、出願校の方式と配点を確認したうえで計画を作るか、の3点で判断してください。"
         "黒田塾は二次レベルの理科は指導対象外で、学校・予備校との分担を前提に、英語・数学・国語・社会と面接・小論文、計画を担当します。"),
    ], "igakubu faq")
    save(p, html)
    print("igakubu-juku done")


def kyutei() -> None:
    rel = "specialty/kyutei-juku"
    p, html = load(rel)
    chips = "".join(
        f'<a href="{u}">{t}</a>' for u, t in [
            ("/todai-juku/", "東京大学"), ("/specialty/kyodai/", "京都大学"),
            ("/specialty/osaka/", "大阪大学"), ("/specialty/nagoya/", "名古屋大学"),
            ("/specialty/hokkaido/", "北海道大学"), ("/specialty/hitotsubashi/", "一橋大学"),
        ])
    sec = (
        '<section id="universities"><h2>旧帝大の大学別対策ページ</h2>'
        '<p>旧帝大は、大学ごとに二次試験の形が違います。大学別の進め方は、各ページで整理しています。'
        '東北大学・九州大学については、本ページの設計手順（配点の確認、記述添削、併願設計）で対応します。</p>'
        f'<nav aria-label="大学別の対策ページ" class="jump-links">{chips}</nav></section>'
    )
    html = add_section_before_r27(html, sec, "kyutei sec")
    save(p, html)
    print("kyutei-juku done")


def chihou() -> None:
    rel = "specialty/chihou-kokkouritsu-juku"
    p, html = load(rel)
    html = add_faq(html, [
        ("地方国公立の対策で、塾はどう選べばいいですか？",
         "1つ目は、地元の志望大学の方式・配点を確認したうえで計画を作れるか。"
         "2つ目は、共通テストと二次の配分を科目ごとに設計できるか。"
         "3つ目は、地元に専門の塾がなくても、オンラインで添削が継続できるか、の3点で判断してください。"
         "黒田塾はオンライン専業で、地域によって料金・内容は変わりません。"),
    ], "chihou faq")
    save(p, html)
    print("chihou-kokkouritsu-juku done")


def suisen() -> None:
    rel = "specialty/suisen"
    p, html = load(rel)
    sec = (
        '<section id="juku-meaning"><h2>学校推薦型選抜の対策で、塾を使う意味</h2>'
        '<p>推薦対策は「書類を直してもらう」だけではありません。評定の確保は学校の定期テスト対策とつながり、'
        '志望理由書・小論文・面接は、一般選抜の勉強と並行して進める設計が必要です。'
        '塾を使う意味は、この全体を一つの計画にまとめ、校内選考と出願の締切から逆算して進めることにあります。</p>'
        '<p>役割の分担として、指定校・公募の対策は本ページ、'
        '<a href="/specialty/sogogata/">総合型選抜</a>は総合型選抜のページ、'
        '公募推薦の書類の書き方に絞る場合は<a href="/specialty/kobo-suisen/">公募推薦</a>のページで整理しています。'
        '方式がまだ決まっていない場合は、先に方式の違いから確認してください。</p></section>'
    )
    html = add_section_before_r27(html, sec, "suisen sec")
    html = add_faq(html, [
        ("推薦対策の塾は、どう選べばいいですか？",
         "1つ目は、評定対策（定期テスト）と書類・面接対策を一つの計画で見られるか。"
         "2つ目は、志望理由書・小論文の添削が継続的に受けられるか。"
         "3つ目は、校内選考・出願の締切から逆算した計画を作れるか、の3点で判断してください。"
         "黒田塾は、単発添削（1答案3,000円・税込）から始められます。"),
    ], "suisen faq")
    save(p, html)
    print("suisen done")


def sogogata() -> None:
    rel = "specialty/sogogata"
    p, html = load(rel)
    sec = (
        '<section id="juku-choice"><h2>総合型選抜の塾の選び方</h2>'
        '<p>総合型選抜は、大学・学部ごとに選考の形が違うため、「総合型に強い」という評判だけでは選べません。'
        '見るべき点は、1つ目に志望校の募集要項に沿って書類の軸を設計できるか、'
        '2つ目に志望理由書・小論文の添削が継続的に受けられるか、'
        '3つ目に一般選抜との両立を含めた計画を作れるか、の3点です。</p>'
        '<p>黒田塾は、代表が一人で軸作りから添削までを担当します。'
        '書類1本の単発添削（1答案3,000円・税込）から試せます。</p></section>'
    )
    html = add_section_before_r27(html, sec, "sogogata sec")
    html = add_faq(html, [
        ("総合型選抜の塾は、いつから通うべきですか？",
         "書類の軸作りと活動の整理に時間がかかるため、高2のうちに相談を始めるのが理想です。"
         "高3からでも、志望校の要項を確認し、書類・小論文・面接の配分を決めれば設計は可能です。"
         "一般選抜との両立を含めて計画してください。"),
    ], "sogogata faq")
    save(p, html)
    print("sogogata done")


def online_tutoring() -> None:
    rel = "online-tutoring"
    p, html = load(rel)
    old_t = "オンライン個別指導｜黒田塾（90分授業・月額30,000円〜）"
    new_t = "大学受験のオンライン塾｜個別指導の黒田塾（90分授業・月額30,000円〜）"
    n = html.count(old_t)
    assert n >= 3, f"online title occurrences={n}"
    html = html.replace(old_t, new_t)
    html = add_faq(html, [
        ("オンラインの塾と、通塾型の個別指導はどう違いますか？",
         "違いは、移動時間が不要なことと、計画・添削の記録が文章で残りやすいことです。"
         "一方で、対面の緊張感や自習室の環境は、オンラインにはありません。"
         "黒田塾はオンライン専業で、授業はビデオ通話、答案は撮影して共有し、指摘は文章で残します。"
         "生活リズムに合わせて選んでください。"),
    ], "online faq")
    save(p, html)
    print("online-tutoring done (title replaced x%d)" % n)


def kou1kou2() -> None:
    rel = "specialty/kou1-kou2"
    p, html = load(rel)
    html = add_faq(html, [
        ("高1・高2で塾に通うと、推薦入試に有利ですか？",
         "評定平均は高1からの定期テストで積み上がるため、推薦の選択肢を残す意味では、早い時期の学習管理が効きます。"
         "ただし推薦だけに絞るのではなく、一般選抜でも戦える基礎を並行して作る設計が安全です。"
         "黒田塾は、定期テスト対策と受験の基礎を一つの計画で進めます。"),
    ], "kou1kou2 faq")
    save(p, html)
    print("kou1-kou2 done")


def juku_links() -> None:
    rel = "juku"
    p, html = load(rel)
    anchor = "志望校に合わせた専門対策ページ</h2>"
    i = html.index(anchor) + len(anchor)
    j = html.index("</p>", i)
    add = (
        '<p>志望校の群ごとの対策は、<a href="/todai-juku/">東大受験</a>・'
        '<a href="/specialty/sokei-juku/">早慶</a>・'
        '<a href="/specialty/kyutei-juku/">旧帝大</a>・'
        '<a href="/specialty/chihou-kokkouritsu-juku/">地方国公立</a>・'
        '<a href="/specialty/igakubu-juku/">医学部</a>のページで、'
        '推薦系は<a href="/specialty/suisen/">学校推薦型選抜</a>・'
        '<a href="/specialty/kobo-suisen/">公募推薦</a>のページで整理しています。</p>'
    )
    html = html[: j + 4] + add + html[j + 4:]
    save(p, html)
    print("juku links done")


def university_exam() -> None:
    rel = "university-exam"
    p, html = load(rel)
    chips = "".join(
        f'<a href="{u}">{t}</a>' for u, t in [
            ("/todai-juku/", "東大受験"), ("/specialty/sokei-juku/", "早慶"),
            ("/specialty/waseda/", "早稲田大学"), ("/specialty/keio/", "慶應義塾大学"),
            ("/specialty/march/", "MARCH"), ("/specialty/kyutei-juku/", "旧帝大"),
            ("/specialty/chihou-kokkouritsu-juku/", "地方国公立"),
            ("/specialty/igakubu-juku/", "医学部"),
            ("/specialty/suisen/", "学校推薦型選抜"), ("/specialty/sogogata/", "総合型選抜"),
            ("/specialty/kyotsu-test/", "共通テスト"),
        ])
    hub = (
        '<section id="specialty-hubs"><h2>志望校に合わせた専門対策</h2>'
        '<p>大学受験の対策は、志望校の群によって進め方が変わります。'
        '東大・早慶・MARCH・旧帝大・地方国公立・医学部と、推薦系（学校推薦型・総合型）について、'
        'それぞれ専門のページで、形式の特徴と計画の立て方を整理しています。</p>'
        f'<nav aria-label="専門対策ページ" class="jump-links">{chips}</nav></section>'
    )
    html = add_section_before_r27(html, hub, "ue hub")
    qa = [
        ("大学受験の塾は、いつから通うべきですか？",
         "志望校の形式を知り、科目ごとの配分を決める作業は、高2までに始めるのが理想です。"
         "高3からでも、現在地と志望校の差を測れば配分を組み直せます。"
         "時期よりも、計画・授業・添削が同じ担当者でつながっているかが結果を分けます。"),
        ("個別指導と集団授業の塾は、どう使い分けますか？",
         "知識のインプットは学校や集団授業でも賄えますが、答案の添削、計画の組み直し、科目横断の配分は、個別の方が調整しやすい部分です。"
         "併用する場合は、役割を分けて二重の負担にしないことが大切です。"
         "黒田塾は面談のみの学習管理プラン（月額24,000円・税込）で、他塾との併用もできます。"),
        ("オンラインの個別指導でも、大学受験の対策はできますか？",
         "できます。授業はビデオ通話、答案は撮影して共有し、指摘は文章で残します。"
         "黒田塾はオンライン専業で、地域によって料金・内容は変わりません。"
         "教室の自習室など対面の環境が必要な場合は、その点だけ別に確保してください。"),
    ]
    faq_sec = (
        '<section id="faq"><h2>大学受験の塾についてよくある質問</h2>'
        + "".join(
            f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
            for q, a in qa)
        + "</section>"
    )
    html = add_section_before_r27(html, faq_sec, "ue faqsec")
    m, data = graph(html)
    _, _, existing = find_faqpage(html)
    assert existing is None, "university-exam already has FAQPage"
    data["@graph"].append({
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa
        ],
    })
    html = put_graph(html, m, data)
    save(p, html)
    print("university-exam done")


def main() -> int:
    sokei(); waseda(); keio(); todai(); kyodai(); igakubu(); kyutei()
    chihou(); suisen(); sogogata(); online_tutoring(); kou1kou2()
    juku_links(); university_exam()
    for rel in ["specialty/sokei-juku", "specialty/waseda", "specialty/keio",
                "todai-juku", "specialty/kyodai", "specialty/igakubu-juku",
                "specialty/chihou-kokkouritsu-juku", "specialty/suisen",
                "specialty/sogogata", "online-tutoring", "specialty/kou1-kou2",
                "university-exam"]:
        verify_faq_sync(rel)
    print("ALL DONE")
    return 0


def main_rest() -> int:
    online_tutoring(); kou1kou2(); juku_links(); university_exam()
    for rel in ["specialty/sokei-juku", "specialty/waseda", "specialty/keio",
                "todai-juku", "specialty/kyodai", "specialty/igakubu-juku",
                "specialty/chihou-kokkouritsu-juku", "specialty/suisen",
                "specialty/sogogata", "online-tutoring", "specialty/kou1-kou2",
                "university-exam"]:
        verify_faq_sync(rel)
    print("ALL DONE (rest)")
    return 0


if __name__ == "__main__" and "--all" in sys.argv:
    raise SystemExit(main())
if __name__ == "__main__" and "--rest" in sys.argv:
    raise SystemExit(main_rest())
