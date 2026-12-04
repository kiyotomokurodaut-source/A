#!/usr/bin/env python3
"""r57: 指定4KW群の1位狙い強化バッチ（2026-11-30 本人指示）。

対象KWと受けページ:
- 「東大受験 塾」「東大 塾」      -> /todai-juku/（GSC 6.7位）
- 「早慶受験 塾」「早慶 塾 対策」 -> /specialty/sokei-juku/
- 「MARCH 塾」「MARCH 対策 塾」   -> /specialty/march/（実測2位→1位狙い）
- 「塾 とりあえず」               -> /study-guides/juku-toriaezu/（公開直後）

2026-11-30 の live 検索実測に基づく差分対応:
- 東大: 1位群（コエテコ等の○選・専門塾公式）は「学年・学校タイプ別の選び方」
  「いつから」「塾なし可否」を冒頭で答えている。当ページには学年別表と
  そのFAQが無かったため追加。title に「塾」を明示。
- 早慶: 1位（予備校オンライン10選）は指導形式・料金・学部対応・学習管理の
  比較表で構成。当ページにタイプ別の比較表が無かったため、特定塾の料金・
  実績には触れない「タイプ別の確認点」表を追加。早稲田・慶應ページから
  sokei-juku へのリンクが0件だったため追加。
- MARCH: 「MARCH 塾」1位は MARCH合格塾（名称一致・現在募集停止）。
  title に「の塾」を加え、塾選びの確認点と偏差値の不安に答えるFAQを追加。
  「MARCH 対策 塾」は live 実測で当ページが1位のため、title冒頭は維持。
- とりあえず: 1位は地域塾ブログの随筆。当ページに状況別の分岐と
  見直し時期の目安が無かったため追加。/juku/ からリンクが0件だったため追加。

FAQ は可視と FAQPage JSON-LD を必ず同期させる。料金・実績は正本どおり。
未検証の数値（合格最低点・偏差値の目安・他塾の統計）は書かない。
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


def replace_all(html: str, old: str, new: str, label: str, min_count: int = 1) -> str:
    n = html.count(old)
    assert n >= min_count, f"{label}: count={n} < {min_count} for {old[:60]!r}"
    print(f"  {label}: {n}箇所を置換")
    return html.replace(old, new)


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
            if isinstance(node, dict) and node.get("@type") == "FAQPage":
                return m, data, node
    return None, None, None


def put_graph(html: str, m: re.Match, data: dict) -> str:
    raw = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return html[: m.start(1)] + raw + html[m.end(1):]


def ld_plain(text: str) -> str:
    """JSON-LD 用にタグを除いたプレーンテキストへ寄せる（可視側は <p> のみの前提）。"""
    return re.sub(r"<[^>]+>", "", text)


def add_faq_details(html: str, qa: list[tuple[str, str]], label: str) -> str:
    """<section id="faq"> の details.answer-box 形式ページ用: 可視+JSON-LD 同期追加。"""
    start = html.index('<section id="faq">')
    end = html.index("</section>", start)
    visible = "".join(
        f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
        for q, a in qa
    )
    html = html[:end] + visible + html[end:]
    m, data, node = find_faqpage(html)
    assert node is not None, f"{label}: FAQPage node not found"
    for q, a in qa:
        node.setdefault("mainEntity", []).append(
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": ld_plain(a)},
            }
        )
    return put_graph(html, m, data)


def add_faq_guide(html: str, qa: list[tuple[str, str]], label: str) -> str:
    """ガイド形式（h3+p）ページ用: 可視+JSON-LD 同期追加。"""
    start = html.index('<section id="faq">')
    end = html.index("</section>", start)
    visible = "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in qa)
    html = html[:end] + visible + html[end:]
    m, data, node = find_faqpage(html)
    assert node is not None, f"{label}: FAQPage node not found"
    for q, a in qa:
        node.setdefault("mainEntity", []).append(
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": ld_plain(a)},
            }
        )
    return put_graph(html, m, data)


# ---------------------------------------------------------------- todai-juku
def edit_todai() -> None:
    rel = "todai-juku"
    p, html = load(rel)
    print(f"[{rel}]")

    # title: 「塾」を明示（og/twitter/JSON-LD 内の同一文字列も一括で同期）
    html = replace_all(
        html,
        "東大受験の個別指導｜東大卒の代表が全回を直接担当｜黒田塾",
        "東大受験の塾・個別指導｜東大卒の代表が全回を直接担当｜黒田塾",
        "title",
    )

    # 学年・学校別の選び方（新節）を juku-choice 節の直前へ
    section = (
        '<section id="grade-choice"><h2>東大受験の塾は、学年と学校で選び方が変わる</h2>'
        "<p>東大受験の塾選びで先に決めるのは、塾の名前ではなく「いまの自分に足りない支援」です。"
        "学年と学校の進度によって、優先すべき対策と塾に求める役割は変わります。</p>"
        '<div class="table-scroll"><table class="guide-table"><thead><tr>'
        '<th scope="col">状況</th><th scope="col">優先すべき対策</th><th scope="col">塾に求める役割</th>'
        "</tr></thead><tbody>"
        "<tr><th scope=\"row\">中高一貫校の中学生〜高2</th>"
        "<td>学校の速い進度に合わせた先取りと、記述答案の土台づくり</td>"
        "<td>進度に合わせた計画と、添削が継続して受けられること</td></tr>"
        "<tr><th scope=\"row\">公立高校の高1・高2</th>"
        "<td>学校の進度と受験勉強の橋渡し。基礎の穴を残さないこと</td>"
        "<td>科目を横断した週計画と、穴の特定</td></tr>"
        "<tr><th scope=\"row\">高3・浪人生</th>"
        "<td>過去問演習と記述答案の仕上げ、科目配分の調整</td>"
        "<td>添削の量と記録が残ること、解き直しまで設計されていること</td></tr>"
        "<tr><th scope=\"row\">大手予備校・学校と併用する場合</th>"
        "<td>授業で扱わない学習計画と答案添削の補完</td>"
        "<td>既存の教材・予定と重ならない設計にできること</td></tr>"
        "</tbody></table></div>"
        "<p>黒田塾は、どの状況でも東京大学教育学部卒の代表が学習計画・授業・答案添削の全回を担当します。"
        "大学二次試験レベルの理科（物理・化学・生物・地学）は指導対象外のため、理系志望の方は数学・英語・国語と学習計画の範囲で併用してください。</p>"
        "</section>"
    )
    html = once(html, '<section id="juku-choice">', section + '<section id="juku-choice">', "grade-choice節")

    # 目次へ追加
    html = once(
        html,
        '<li><a href="#fit">大手塾との併用もできる</a></li>',
        '<li><a href="#fit">大手塾との併用もできる</a></li><li><a href="#grade-choice">学年・学校別の選び方</a></li>',
        "目次",
    )

    html = add_faq_details(
        html,
        [
            (
                "東大受験の塾は、いつから通うべきですか？",
                "決まった時期はありません。記述答案の添削と、科目を横断した計画が必要になった時点が目安です。"
                "高1・高2では基礎の穴と学校の進度との橋渡し、高3・浪人では過去問と答案の仕上げが中心になります。"
                "黒田塾は学年を問わず、無料相談で現在地と優先順位を整理するところから始められます。",
            ),
            (
                "東大は塾なし・独学でも合格できますか？",
                "独学で合格する人もいます。ただし東大の二次試験は記述中心で、自分の答案の不足は自分では見つけにくいのが実情です。"
                "独学で進める場合も、模試と過去問の答案を第三者に見てもらう機会は確保してください。"
                "黒田塾は単発添削（1答案3,000円）やスポット相談（60分12,000円）だけの利用もできます。",
            ),
            (
                "東大対策の料金はどれくらいですか？",
                "黒田塾は月額5プラン（税込・月4セット）で、面談のみ24,000円、授業のみ（週1回）30,000円、"
                "面談＋授業は週1回54,990円・週2回79,990円・週3回104,990円です。入塾金はいただいていません。"
                "志望する科類によって料金が変わることはありません。",
            ),
        ],
        "todai FAQ",
    )
    save(p, html)
    print("  完了")


# ---------------------------------------------------------------- sokei-juku
def edit_sokei() -> None:
    rel = "specialty/sokei-juku"
    p, html = load(rel)
    print(f"[{rel}]")

    html = replace_all(
        html,
        "早稲田・慶應を目指す受験生向けに、学部と方式ごとに異なる試験への対策を個別指導で設計します。",
        "早慶受験の塾・専門対策として、早稲田・慶應を目指す受験生向けに、学部と方式ごとに異なる試験への対策を個別指導で設計します。",
        "description",
    )

    section = (
        '<section id="juku-types"><h2>早慶対策の塾は、タイプごとに確認点が違う</h2>'
        "<p>早慶対策の塾は、指導の形式によって得意なことが分かれます。合格者数の多さだけで選ぶのではなく、"
        "自分の現在地と志望学部に合う形式かを確認してください。</p>"
        '<div class="table-scroll"><table class="guide-table"><thead><tr>'
        '<th scope="col">タイプ</th><th scope="col">指導の形</th><th scope="col">向いている人</th><th scope="col">確認したい点</th>'
        "</tr></thead><tbody>"
        "<tr><th scope=\"row\">大手予備校の早慶コース</th>"
        "<td>学部別の講座と、母集団の大きい模試</td>"
        "<td>講義で体系を押さえたい人</td>"
        "<td>個別の答案添削と週の計画まで含むか</td></tr>"
        "<tr><th scope=\"row\">早慶専門塾</th>"
        "<td>早慶の出題傾向に絞った指導</td>"
        "<td>志望校を早慶に絞っている人</td>"
        "<td>志望学部・方式ごとの対応に分かれているか</td></tr>"
        "<tr><th scope=\"row\">個別指導・学習管理型</th>"
        "<td>計画と答案を一人ひとりに合わせて設計</td>"
        "<td>現在地と志望校の差が大きい人、大手と併用したい人</td>"
        "<td>担当が固定か、添削の指摘が文章で残るか</td></tr>"
        "</tbody></table></div>"
        "<p>黒田塾は3つ目のタイプです。早稲田・慶應それぞれの学部と方式に合わせた設計は、"
        '<a href="/specialty/waseda/">早稲田大学の専門対策</a>と<a href="/specialty/keio/">慶應義塾大学の専門対策</a>'
        "のページで学部ごとに整理しています。</p>"
        "</section>"
    )
    html = once(html, '<section id="pricing-note">', section + '<section id="pricing-note">', "juku-types節")

    html = add_faq_details(
        html,
        [
            (
                "今の成績が早慶に届いていなくても、対策はできますか？",
                "できます。現在地と志望学部の差を、科目・単元ごとに分けて計画を作ります。"
                "届いていない理由が基礎の穴か、出題形式への不慣れかで打ち手が変わるため、模試と過去問の答案から優先順位を決めます。"
                "無料相談では、答案と模試の結果から最初に直すところを整理します。",
            ),
            (
                "早稲田と慶應、どちらか一方だけの対策もできますか？",
                "できます。志望学部を1つに絞った設計も、早稲田と慶應の併願を前提にした設計も可能です。"
                "方式によって必要な科目と配分が変わるため、募集要項で確認する順番に沿って方式を決めるところから始めます。",
            ),
        ],
        "sokei FAQ",
    )
    save(p, html)
    print("  完了")


# ---------------------------------------------------------------- march
def edit_march() -> None:
    rel = "specialty/march"
    p, html = load(rel)
    print(f"[{rel}]")

    html = replace_all(
        html,
        "MARCH専門対策｜明治・青学・立教・中央・法政の個別指導｜黒田塾",
        "MARCH専門対策の塾｜明治・青学・立教・中央・法政の個別指導｜黒田塾",
        "title",
    )
    html = replace_all(
        html,
        "MARCH（明治・青山学院・立教・中央・法政）は、大学・学部ごとに出題傾向が異なり、",
        "MARCH対策の塾・専門対策です。MARCH（明治・青山学院・立教・中央・法政）は、大学・学部ごとに出題傾向が異なり、",
        "description",
    )

    section = (
        '<section id="juku-choice"><h2>MARCHの塾を選ぶときに確認したい3点</h2>'
        "<p>MARCHの対策は、塾の名前や合格者数の多さよりも、次の3点が自分の状況に合っているかで選んでください。</p>"
        "<h3>1. 学部・方式の確定を一緒にできるか</h3>"
        "<p>MARCHは学部と入試方式によって科目と配点が変わります。対策の前に志望学部と方式を確定できる塾だと、"
        "勉強の配分がぶれません。</p>"
        "<h3>2. 標準問題の取りこぼしを、答案から分類できるか</h3>"
        "<p>合否を分けるのは難問ではなく、基礎から標準問題の取りこぼしです。偏差値の数字だけで現在地を判断せず、"
        "模試や過去問の答案を「知識の抜け」「ミス」「時間配分」に分けて見られるかを確認してください。"
        "今の偏差値がMARCHの目安に届いていない場合も、内訳が分かれば直す順番は決められます。</p>"
        "<h3>3. 併願全体の計画を1つにまとめられるか</h3>"
        "<p>MARCHは併願が多くなりやすく、大学ごとに計画が分かれると直前期に崩れます。5大学の併願を1つの計画で"
        "管理できるかも確認点です。</p>"
        "<p>黒田塾のMARCH専門対策は、この3点を代表が一人で担当します。学部・方式の確定から、答案の分類、"
        "併願設計までを同じ担当で進めます。</p>"
        "</section>"
    )
    html = once(html, '<section id="pricing-note">', section + '<section id="pricing-note">', "juku-choice節")
    html = once(
        html,
        '<li><a href="#pricing-note">料金について</a></li>',
        '<li><a href="#juku-choice">塾選びの確認点</a></li><li><a href="#pricing-note">料金について</a></li>',
        "目次",
    )

    html = add_faq_details(
        html,
        [
            (
                "MARCHの塾は、いつから通うべきですか？",
                "学年そのものより、学部・方式の確定と基礎の穴の修復に残せる期間で判断してください。"
                "高2までに始めると併願設計に余裕が出ます。高3からでも、答案の精度を上げることに絞れば計画は立てられます。"
                "無料相談では、現在の成績と志望校の候補から優先順位を整理します。",
            ),
            (
                "今の偏差値がMARCHに届いていなくても対策できますか？",
                "できます。偏差値は模試の母集団によって動く目安なので、黒田塾では模試・過去問の答案を取りこぼしの原因ごとに分類し、"
                "標準問題を落とさない順番から直します。届いていない科目ほど、偏差値の数字より答案の内訳の確認が先です。",
            ),
            (
                "MARCH対策の料金はどれくらいですか？",
                "黒田塾は月額5プラン（税込・月4セット）で、面談のみ24,000円、授業のみ（週1回）30,000円、"
                "面談＋授業は週1回54,990円・週2回79,990円・週3回104,990円です。入塾金はいただいていません。"
                "志望校によって料金が変わることはありません。",
            ),
        ],
        "march FAQ",
    )
    save(p, html)
    print("  完了")


# ---------------------------------------------------------------- juku-toriaezu
def edit_toriaezu() -> None:
    rel = "study-guides/juku-toriaezu"
    p, html = load(rel)
    print(f"[{rel}]")

    # 目次へ追加
    html = once(
        html,
        '<li><a href="#sec-1">最初に決める3つ：目的・科目・予算</a></li>',
        '<li><a href="#sec-1">最初に決める3つ：目的・科目・予算</a></li>'
        '<li><a href="#sec-situation">状況別：とりあえずの最初の一歩</a></li>',
        "目次",
    )

    # 状況別の分岐（新節）を sec-2 の直前へ
    section = (
        '<section id="sec-situation"><h2>状況別：とりあえずの最初の一歩</h2>'
        "<p>「とりあえず」で止まっている理由は人によって違います。状況ごとに、最初の一歩と、まだ決めなくていいことを分けます。</p>"
        "<h3>志望校がまだ決まっていない</h3>"
        "<p>志望校は決めなくて構いません。困っている科目と直近の定期テストの状況から始めます。目標は、勉強の進め方が"
        "回り始めてから置き直せます。</p>"
        "<h3>勉強習慣がついていない</h3>"
        "<p>授業の量を増やすより先に、週の計画と進捗を確認する仕組みを作ります。習慣がない状態で授業だけ増やすと、"
        "復習が追いつかずに続きません。</p>"
        "<h3>部活が忙しく、時間が取れない</h3>"
        "<p>使える時間に合わせて、1科目・短い単位から始めます。全科目を同時に始める必要はありません。"
        "引退の時期が見えたら、そこで配分を組み直します。</p>"
        "<h3>定期テストの点が下がってきた</h3>"
        "<p>学校の進度に沿った復習の立て直しが先です。テスト範囲の答案を見て、知識の抜けか、解き方の問題かを"
        "分けてから対策を決めます。</p>"
        "<h3>苦手な科目が1つだけある</h3>"
        "<p>その科目だけを個別に始める形が合います。他の科目まで広げず、1科目の進め方が安定してから判断してください。</p>"
        "</section>"
    )
    html = once(html, '<section id="sec-2">', section + '<section id="sec-2">', "sec-situation節")

    # sec-4 に見直し時期の h3 を追加
    html = once(
        html,
        "<h3>比べ続けて始められない</h3><p>比較の材料は、相談や体験でしか得られないものもあります。"
        "候補を2〜3件に絞り、期限を決めて比べるほうが結果的に早くなります。</p>",
        "<h3>比べ続けて始められない</h3><p>比較の材料は、相談や体験でしか得られないものもあります。"
        "候補を2〜3件に絞り、期限を決めて比べるほうが結果的に早くなります。</p>"
        "<h3>入ったあとの見直し時期を決めていない</h3>"
        "<p>「とりあえず入る」こと自体は悪くありません。失敗になるのは、見直す時期を決めないまま続けることです。"
        "入る前に、最初の定期テストの後か1ヶ月後を目安に、計画が回っているか・質問できる環境か・復習が続いているかを"
        "確認する日を決めてください。合っていなければ、形式や科目の組み直しを検討します。</p>",
        "sec-4 見直し時期",
    )

    html = add_faq_guide(
        html,
        [
            (
                "とりあえず塾に入って、様子を見るのはダメですか？",
                "ダメではありません。ただし、見直す時期を先に決めておくことが条件です。最初の定期テストの後か1ヶ月後を目安に、"
                "計画が回っているか、復習が続いているかを確認してください。合わなければ組み直す前提で始めると、費用と時間の無駄が減ります。",
            ),
            (
                "友達が通っている塾に、とりあえず入るのはどうですか？",
                "きっかけとしてはあり得ます。ただし、目的と科目が自分に合うかは別に確認してください。同じ塾でも、担当や形式によって"
                "合う・合わないが変わります。相談や体験で、自分の困りごとに合うかを見てから決めるのが安全です。",
            ),
        ],
        "toriaezu FAQ",
    )
    save(p, html)
    print("  完了")


# ---------------------------------------------------------------- 内部リンク
def edit_links() -> None:
    # /juku/ の undecided 節へ juku-toriaezu 導線を追加
    rel = "juku"
    p, html = load(rel)
    print(f"[{rel}]")
    html = once(
        html,
        '中学受験は<a href="/study-guides/junior-high-online-tutoring/">中学受験のオンライン個別指導</a>で確認項目を整理しています。</p>',
        '中学受験は<a href="/study-guides/junior-high-online-tutoring/">中学受験のオンライン個別指導</a>で確認項目を整理しています。'
        '大学受験で「とりあえず」から探し始める場合は、<a href="/study-guides/juku-toriaezu/">「とりあえず塾」を探し始めたときの確認項目と順番</a>もあわせてご覧ください。</p>',
        "juku -> toriaezu",
    )
    save(p, html)
    print("  完了")

    # 早稲田・慶應ページの「あわせて確認したい専門対策」へ sokei-juku を先頭追加
    for rel, other in [("specialty/waseda", "慶應"), ("specialty/keio", "早稲田")]:
        p, html = load(rel)
        print(f"[{rel}]")
        html = once(
            html,
            "志望校のグループや科目が近いページもあわせてご覧ください。",
            '志望校のグループや科目が近いページもあわせてご覧ください。'
            '<a href="/specialty/sokei-juku/">早慶対策の塾。早稲田と慶應を、学部と方式ごとに設計する。</a>・',
            f"{rel} -> sokei-juku",
        )
        save(p, html)
        print("  完了")


def main() -> None:
    edit_todai()
    edit_sokei()
    edit_march()
    edit_toriaezu()
    edit_links()
    print("r57: 全編集が完了しました")


if __name__ == "__main__":
    main()
