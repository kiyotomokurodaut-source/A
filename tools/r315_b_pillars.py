#!/usr/bin/env python3
"""r315 stage B': 第79弾（c65c5ffef）を取り込んだ新ベースへの r314 再適用＋手順書 v1.0 反映。

- ピラー3本: 指定タイトルへの統一（東大・MARCH）、パンくずを /online-juku/ 経由に、
  第79弾の先頭H2を手順書指定文言へ改名、指定H2節（任せる範囲/選び方/併願）を追加、
  指定FAQを追加（東大は「東大文科の数学は何割必要ですか？」を定性回答で追加）、
  Course ノード追加、大学群クラスタ相互リンク追加。
- トップ: H1末尾に「東大・早慶・MARCH」追加、カードのアンカーを指定文言に。
- /online-tutoring/: 指定タイトル・H1、「5つの基準」節の新設、アンカー変更。
- /daigaku-juken/online/: アンカー変更＋ジャンプリンク追加。
- 東大ガイド群: ピラーへの集約リンク（未リンク分のみ）。
- /about/・/juku/ のクラスタ一覧: P1-03 アンカー文言に変更。
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
TODAY = "2026-12-17"


def fail(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    raise SystemExit(1)


def load(p):
    return Path(p).read_text(encoding="utf-8")


def save(p, text):
    Path(p).write_text(text, encoding="utf-8")


def rep_all(text, old, new, label, min_count=1):
    n = text.count(old)
    if n < min_count:
        fail(f"{label}: expected >= {min_count}, found {n}: {old[:60]!r}")
    print(f"  {label}: {n} occurrence(s)")
    return text.replace(old, new)


def rep_one(text, old, new, label):
    if text.count(old) != 1:
        fail(f"{label}: expected exactly 1, found {text.count(old)}: {old[:60]!r}")
    print(f"  {label}: 1 occurrence")
    return text.replace(old, new)


def graph_edit(html, edit_fn, label):
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    if not m:
        fail(f"{label}: no ld+json block")
    data = json.loads(m.group(1))
    nodes = data.get("@graph")
    if nodes is None:
        fail(f"{label}: no @graph")
    edit_fn(nodes)
    new_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return html[: m.start(1)] + new_json + html[m.end(1):]


def add_faq(html, qa_pairs, label):
    def edit(nodes):
        for node in nodes:
            if node.get("@type") == "FAQPage":
                for q, a in qa_pairs:
                    node["mainEntity"].append({
                        "@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    })
                return
        fail(f"{label}: no FAQPage node")
    html = graph_edit(html, edit, label)
    details = "".join(
        f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
        for q, a in qa_pairs)
    faq_start = html.find('<section id="faq">')
    if faq_start < 0:
        fail(f"{label}: no faq section")
    end = html.find('</section>', faq_start)
    seg = html[faq_start:end]
    last = seg.rfind('</details>')
    if last < 0:
        fail(f"{label}: no details in faq section")
    insert_at = faq_start + last + len('</details>')
    return html[:insert_at] + details + html[insert_at:]


def add_course(html, name, desc, label):
    def edit(nodes):
        if any(n.get("@type") == "Course" for n in nodes):
            fail(f"{label}: Course already exists")
        nodes.append({
            "@type": "Course", "name": name, "description": desc,
            "provider": {"@id": "https://kurodaschool.jp/#organization"},
        })
    return graph_edit(html, edit, label)


def add_toc_items(html, items, label):
    for frag, text in items:
        needle = '<li><a href="#faq">'
        if needle not in html:
            fail(f"{label}: toc faq item not found")
        html = html.replace(needle, f'<li><a href="{frag}">{text}</a></li>' + needle, 1)
    return html


def insert_after_toc(html, section_html, label, march=False):
    if march:
        pat = r'<nav aria-label="このページの目次" class="toc">.*?</nav>'
    else:
        pat = r'<nav aria-label="目次" class="r7-toc">.*?</nav>'
    m = re.search(pat, html, re.S)
    if not m:
        # aria-label が「このページの目次」の場合も許容
        m = re.search(r'<nav aria-label="このページの目次" class="r7-toc">.*?</nav>', html, re.S)
    if not m:
        fail(f"{label}: toc nav not found")
    return html[: m.end()] + section_html + html[m.end():]


def set_breadcrumb(html, mid_name, mid_url, last_name, label):
    def edit(nodes):
        for node in nodes:
            if node.get("@type") == "BreadcrumbList":
                items = node["itemListElement"]
                if len(items) == 2:
                    items.insert(1, {"@type": "ListItem", "position": 2,
                                     "name": mid_name, "item": mid_url})
                    items[2]["position"] = 3
                    items[2]["name"] = last_name
                elif len(items) == 3:
                    items[1]["name"] = mid_name
                    items[1]["item"] = mid_url
                    items[2]["name"] = last_name
                else:
                    fail(f"{label}: breadcrumb has {len(items)} items")
                return
        fail(f"{label}: no BreadcrumbList")
    return graph_edit(html, edit, label)


PRICING = (
    "継続受講は月額・税込・月4セットで、面談のみ24,000円、授業のみ（週1回）30,000円、"
    "面談＋授業は週1回54,990円・週2回79,990円・週3回104,990円の5プランです。"
    "入塾金はいただいていません。志望校によって料金が変わることはありません。"
)

# ================================================================ todai pillar
print("== todai pillar ==")
p = PUBLIC / "online-juku/todai/index.html"
html = load(p)
html = rep_all(html, "オンライン塾で東大を目指す｜東大卒が答案と週次計画を見る｜黒田塾",
               "オンライン塾で東大を目指す｜東大卒が答案と週次計画を直接見る｜黒田塾", "todai title")
if "<h1>オンライン塾で東大を目指す。東大卒の代表が、答案と週次計画を直接見る。</h1>" not in html:
    fail("todai: specified H1 not present")
print("  todai h1: already specified")
html = rep_one(html,
               '<li><a href="/">黒田塾</a></li><li aria-current="page">東大対策の個別指導塾</li>',
               '<li><a href="/">黒田塾</a></li><li><a href="/online-juku/">オンライン塾</a></li>'
               '<li aria-current="page">東大対策のオンライン塾</li>', "todai breadcrumb visible")
html = set_breadcrumb(html, "オンライン塾", "https://kurodaschool.jp/online-juku/",
                      "東大対策のオンライン塾", "todai")
html = rep_all(html, "オンライン塾で東大を目指すとき、どこがいいかを決める",
               "オンライン塾で東大を目指すとは、どういうことか", "todai h2 intro rename")
html = rep_all(html, "オンライン塾で東大を受ける場合の費用",
               "東大受験にオンライン塾を使う場合の費用", "todai h2 cost rename")
TODAI_SECTIONS = (
    '<section id="online-todai-role"><h2>東大のオンライン個別指導で、何を任せるか</h2>'
    '<p class="s58-island">任せる範囲は、週次計画・答案添削・進捗の検知の3つに分けると決めやすくなります。</p>'
    '<p>1つ目は週次計画です。科目ごとの配分と、過去問をどの順番で解くかを週ごとに決めます。2つ目は答案添削です。東大形式の記述答案を採点の観点で直し、次に書く1枚で再現できる形にします。3つ目は進捗の検知で、計画と実行のずれを面談で早めに戻します。知識のインプットは学校や映像教材に任せ、個別指導はこの3点に絞る分担も可能です（面談のみのプラン）。</p></section>'
    '<section id="online-todai-erabikata"><h2>東大に強いオンライン塾の選び方</h2>'
    '<p class="s58-island">合格者数の広告より、毎週の添削と計画がどう回るかで選んでください。</p>'
    '<p>見る点は3つです。東大の出題形式に沿った記述添削が毎週あるか。計画を作る人と添削する人が同じで、記録が文章で残るか。料金と条件が公開されていて、途中で担当が替わらないか。黒田塾は代表が全回を担当し、東大文系数学50年分の出題データも<a href="/data/todai-bunkei-math-50years/">公開データ</a>として出しています。指導の考え方は、答案と計画の実物で確かめるのが確実です。</p></section>'
    '<section id="online-todai-heigan"><h2>早慶・MARCHとの併願をどう組むか</h2>'
    '<p class="s58-island">東大志望の併願は、土台を共通にして、仕上げの配分だけを大学群ごとに分けます。</p>'
    '<p>英語・数学・国語の土台は東大の二次対策と共通にし、秋以降の過去問演習の配分を志望順に分けます。早慶は学部ごとに形式が大きく違い、MARCHは方式の数が多いため、併願校の形式確認を後回しにすると直前に崩れます。具体的な組み方は<a href="/online-juku/sokei/">オンライン塾 早慶</a>と<a href="/online-juku/march/">オンライン塾 MARCH</a>のページで大学群ごとに整理しています。</p></section>'
)
html = insert_after_toc(html, TODAI_SECTIONS, "todai")
html = add_toc_items(html, [
    ("#online-todai-role", "オンライン個別指導で任せる範囲"),
    ("#online-todai-erabikata", "東大に強いオンライン塾の選び方"),
    ("#online-todai-heigan", "早慶・MARCHとの併願"),
], "todai")
html = add_faq(html, [
    ("東大受験に対応したオンライン塾はありますか？",
     "黒田塾は東大受験に対応したオンライン塾です。東京大学文科二類に現役合格し、東京大学教育学部を卒業した代表・黒田清友が、英語・数学・国語・社会の週次計画と答案添削を全回直接担当します。合格実績には東京大学も含まれますが、合格を保証するものではありません。"),
    ("オンライン塾で東大を目指す場合、費用はどれくらいですか？",
     PRICING + "単発の答案添削は1答案3,000円（税込）です。"),
    ("東大文科の数学は何割必要ですか？",
     "何割必要かは、年度と科類で変わります。合格者最低点は年度ごとに変動し、共通テストの段階選抜や科目ごとの傾斜配点でも変わるため、このページでは特定の数値を出しません。目安を作るときは、志望科類の最新年度の公式発表と、自分の過去問演習の得点率を並べて確認してください。黒田塾の面談では、その確認の仕方から一緒に整理します。"),
], "todai")
html = add_course(html, "東大対策のオンライン個別指導",
                  "東京大学を目指す受験生向けに、週次計画の作成と記述答案の添削をオンラインで提供する個別指導です。東大教育学部卒の代表が全回を担当します。",
                  "todai")
nav = ('<nav aria-label="大学群別のオンライン塾" class="r15-related">'
       '<a href="/online-juku/sokei/">オンライン塾 早慶</a>'
       '<a href="/online-juku/march/">オンライン塾 MARCH</a>'
       '<a href="/online-juku/">オンライン塾の大学群別対策</a></nav>')
html = rep_one(html, '<section id="faq">', nav + '<section id="faq">', "todai cluster nav")
save(p, html)
print("todai pillar done")

# ================================================================ sokei pillar
print("== sokei pillar ==")
p = PUBLIC / "online-juku/sokei/index.html"
html = load(p)
if "オンライン塾で早慶を目指す｜早慶合格実績・東大卒が全回担当｜黒田塾" not in html:
    fail("sokei: specified title not present")
if "<h1>オンライン塾で早慶を目指す。学部ごとの配点から、頼む範囲を1つに絞る。</h1>" not in html:
    fail("sokei: specified H1 not present")
print("  sokei title/h1: already specified")
html = rep_one(html,
               '<li><a href="/specialty/">専門対策</a></li><li aria-current="page">早慶対策の塾</li>',
               '<li><a href="/online-juku/">オンライン塾</a></li><li aria-current="page">早慶対策のオンライン塾</li>',
               "sokei breadcrumb visible")
html = set_breadcrumb(html, "オンライン塾", "https://kurodaschool.jp/online-juku/",
                      "早慶対策のオンライン塾", "sokei")
html = rep_all(html, "オンライン塾で早慶を目指すとき、どこがいいかを決める",
               "オンライン塾で早慶を目指すとは、どういうことか", "sokei h2 intro rename")
html = rep_all(html, "オンライン塾で早慶を受ける場合の費用",
               "早慶受験にオンライン塾を使う場合の費用", "sokei h2 cost rename")
SOKEI_SECTIONS = (
    '<section id="online-sokei-role"><h2>早慶のオンライン個別指導で、何を任せるか</h2>'
    '<p class="s58-island">任せる範囲は、方式の確定・学部別の演習配分・小論文と論述の添削の3つが中心です。</p>'
    '<p>早慶は方式（一般選抜・共通テスト利用・学校推薦型）まで含めて先に決めないと配分が定まりません。黒田塾では、志望学部と方式の確定、過去問演習の配分、慶應の小論文や早稲田の論述の添削を、同じ担当者が週次計画の中で扱います。知識のインプットは予備校や映像教材に任せ、個別指導は「形式への対応と答案」に絞る分担も可能です。</p></section>'
    '<section id="online-sokei-erabikata"><h2>早慶に強いオンライン塾の選び方</h2>'
    '<p class="s58-island">合格者数の広告より、志望学部の形式に合わせた演習と添削が毎週あるかで選んでください。</p>'
    '<p>見る点は3つです。学部・方式ごとの形式に合わせて演習を組めるか。小論文・論述・記述の添削が継続的に受けられるか。計画を作る人と添削する人が同じで、記録が文章で残るか。黒田塾は代表が全回を直接担当し、早稲田大学・慶應義塾大学の両方に合格実績があります。</p></section>'
    '<section id="online-sokei-heigan"><h2>東大・MARCHとの併願をどう組むか</h2>'
    '<p class="s58-island">併願は「英語など共通する土台でつながる組み合わせ」に寄せ、仕上げの配分だけを大学ごとに分けます。</p>'
    '<p>東大志望の場合は二次試験の記述が土台になり、早慶の仕上げは形式への慣れが中心になります。MARCHを併願に加える場合は方式の数が増えるため、日程と形式の重なりを先に表にしてください。大学群ごとの組み方は<a href="/online-juku/todai/">オンライン塾 東大</a>と<a href="/online-juku/march/">オンライン塾 MARCH</a>のページで整理しています。</p></section>'
)
html = insert_after_toc(html, SOKEI_SECTIONS, "sokei")
html = add_toc_items(html, [
    ("#online-sokei-role", "オンライン個別指導で任せる範囲"),
    ("#online-sokei-erabikata", "早慶に強いオンライン塾の選び方"),
    ("#online-sokei-heigan", "東大・MARCHとの併願"),
], "sokei")
html = add_faq(html, [
    ("早慶対策に対応したオンライン塾はありますか？",
     "黒田塾は早慶対策に対応したオンライン塾です。東大教育学部卒の代表・黒田清友が全回を担当し、早稲田・慶應の学部と方式ごとの違いに合わせて計画と答案添削を設計します。合格実績には早稲田大学・慶應義塾大学の両方があります。"),
], "sokei")
html = add_course(html, "早慶対策のオンライン個別指導",
                  "早稲田大学・慶應義塾大学を目指す受験生向けに、学部と方式ごとの計画と答案添削をオンラインで提供する個別指導です。東大教育学部卒の代表が全回を担当します。",
                  "sokei")
nav = ('<nav aria-label="大学群別のオンライン塾" class="r15-related">'
       '<a href="/online-juku/todai/">オンライン塾 東大</a>'
       '<a href="/online-juku/march/">オンライン塾 MARCH</a>'
       '<a href="/online-juku/">オンライン塾の大学群別対策</a></nav>')
html = rep_one(html, '<section id="faq">', nav + '<section id="faq">', "sokei cluster nav")
save(p, html)
print("sokei pillar done")

# ================================================================ march pillar
print("== march pillar ==")
p = PUBLIC / "online-juku/march/index.html"
html = load(p)
html = rep_all(html, "オンライン塾でMARCHを目指す｜5大学の配点で頼む範囲を決める｜黒田塾",
               "オンライン塾でMARCH（マーチ）を目指す｜5大学の配点から頼む範囲を決める｜黒田塾", "march title")
html = rep_one(html,
               "<h1>オンライン塾でMARCH（マーチ）を目指す。5大学の形式差から、頼む範囲を決める。</h1>",
               "<h1>オンライン塾でMARCHを目指す。5大学の形式差から、頼む範囲を決める。</h1>", "march h1")
html = rep_one(html,
               '<li><a href="/specialty/">専門対策</a></li><li aria-current="page">MARCH受験の塾</li>',
               '<li><a href="/online-juku/">オンライン塾</a></li><li aria-current="page">MARCH対策のオンライン塾</li>',
               "march breadcrumb visible")
html = set_breadcrumb(html, "オンライン塾", "https://kurodaschool.jp/online-juku/",
                      "MARCH対策のオンライン塾", "march")
html = rep_all(html, "オンライン塾でMARCHを目指すとき、どこがいいかを決める",
               "オンライン塾でMARCHを目指すとは、どういうことか", "march h2 intro rename")
html = rep_all(html, "オンライン塾でMARCHを受ける場合の費用",
               "MARCH受験にオンライン塾を使う場合の費用", "march h2 cost rename")
MARCH_SECTIONS = (
    '<section id="online-march-role"><h2>MARCHのオンライン個別指導で、何を任せるか</h2>'
    '<p class="s58-island">任せる範囲は、方式の確定・大学別の演習配分・進捗の検知の3つが中心です。</p>'
    '<p>MARCH（マーチ）は方式の数が多いぶん、「どの方式で受けるか」を先に確定しないと計画が組み立てられません。黒田塾では、志望大学と方式の確定、過去問演習の配分、計画と実行のずれの検知を、同じ担当者が週次計画の中で扱います。土台のインプットは学校や映像教材に任せ、個別指導は「方式への対応と答案」に絞る分担も可能です。</p></section>'
    '<section id="online-march-erabikata"><h2>MARCHに強いオンライン塾の選び方</h2>'
    '<p class="s58-island">合格者数の広告より、MARCH（マーチ）の大学・方式ごとに計画を組み替えられるかで選んでください。</p>'
    '<p>見る点は3つです。学部別入試と共通テスト利用の併願まで同じ精度で扱えるか。答案の添削が毎週あるか。計画を作る人と添削する人が同じで、記録が文章で残るか。黒田塾は代表が全回を直接担当し、合格実績には明治大学・法政大学などがあります。</p></section>'
    '<section id="online-march-heigan"><h2>東大・早慶との併願をどう組むか</h2>'
    '<p class="s58-island">併願は、共通する土台を先に固め、大学別の仕上げを後半に分けるのが基本です。</p>'
    '<p>東大・早慶を第一志望にする場合も、MARCH（マーチ）の方式確認は早めに済ませてください。試験日が重ならないか、学部ごとの科目が土台とつながるかを表にすると、直前の配分で崩れません。大学群ごとの組み方は<a href="/online-juku/todai/">オンライン塾 東大</a>と<a href="/online-juku/sokei/">オンライン塾 早慶</a>のページで整理しています。</p></section>'
)
html = insert_after_toc(html, MARCH_SECTIONS, "march", march=True)
html = add_toc_items(html, [
    ("#online-march-role", "オンライン個別指導で任せる範囲"),
    ("#online-march-erabikata", "MARCHに強いオンライン塾の選び方"),
    ("#online-march-heigan", "東大・早慶との併願"),
], "march")
html = add_faq(html, [
    ("MARCH対策に対応したオンライン塾はありますか？",
     "黒田塾はMARCH対策に対応したオンライン塾です。明治・青山学院・立教・中央・法政の5大学について、学部と方式ごとの違いに合わせて計画と答案添削を設計します。東大教育学部卒の代表・黒田清友が全回を担当し、合格実績には明治大学・法政大学などがあります。"),
], "march")
html = add_course(html, "MARCH対策のオンライン個別指導",
                  "MARCH（マーチ）の5大学を目指す受験生向けに、学部と方式ごとの計画と答案添削をオンラインで提供する個別指導です。東大教育学部卒の代表が全回を担当します。",
                  "march")
nav = ('<nav aria-label="大学群別のオンライン塾" class="r15-related">'
       '<a href="/online-juku/todai/">オンライン塾 東大</a>'
       '<a href="/online-juku/sokei/">オンライン塾 早慶</a>'
       '<a href="/online-juku/">オンライン塾の大学群別対策</a></nav>')
html = rep_one(html, '<section id="faq">', nav + '<section id="faq">', "march cluster nav")
main_text = re.sub(r'<[^>]+>', '', html[html.find('<main'):html.find('</main>')])
print(f"  march body マーチ count: {main_text.count('マーチ')}")
if main_text.count('マーチ') < 3:
    fail("march: マーチ body count < 3")
save(p, html)
print("march pillar done")
print("stage B' pillars done")

# ================================================================ top page
print("== top page ==")
p = PUBLIC / "index.html"
html = load(p)
if "東大・早慶・MARCH対策のオンライン塾｜東大卒が全回担当｜黒田塾" not in html:
    fail("top: specified title not present")
print("  top title: already specified")
html = rep_one(html,
               '大学受験のオンライン塾。</span></h1>',
               '大学受験のオンライン塾。東大・早慶・MARCH</span></h1>', "top h1")
html = rep_one(html,
               '<a href="/online-juku/todai/"><span>東大</span>東大対策の塾（オンライン個別指導）<span aria-hidden="true">↗</span></a>',
               '<a href="/online-juku/todai/">オンライン塾 東大<span aria-hidden="true">↗</span></a>', "top anchor todai")
html = rep_one(html,
               '<a href="/online-juku/sokei/"><span>早慶</span>早慶対策の塾（オンライン個別指導）<span aria-hidden="true">↗</span></a>',
               '<a href="/online-juku/sokei/">オンライン塾 早慶<span aria-hidden="true">↗</span></a>', "top anchor sokei")
html = rep_one(html,
               '<a href="/online-juku/march/"><span>MARCH</span>MARCH塾（オンライン個別指導）<span aria-hidden="true">↗</span></a>',
               '<a href="/online-juku/march/">オンライン塾 MARCH<span aria-hidden="true">↗</span></a>', "top anchor march")
save(p, html)
print("top page done")

# ================================================================ online-tutoring
print("== online-tutoring ==")
p = PUBLIC / "online-tutoring/index.html"
html = load(p)
html = rep_all(html, "オンライン塾の選び方と料金｜東大卒が全回担当・全国対応｜黒田塾",
               "オンライン塾の選び方と料金｜東大卒が全回担当・入塾金なし｜黒田塾", "online-tutoring title")
html = rep_one(html,
               "<h1>東大卒講師のオンライン塾（個別指導・家庭教師）。小中高の授業と自習を一つの計画に。</h1>",
               "<h1>オンライン塾を選ぶ前に見る5つの基準と、黒田塾の料金。</h1>", "online-tutoring h1")
first_sec_end = html.find('</section>')
if first_sec_end < 0:
    fail("online-tutoring: no section")
insert_at = first_sec_end + len('</section>')
CRITERIA = (
    '<section id="erabikata-5"><h2>オンライン塾を選ぶ前に見る5つの基準</h2>'
    '<p class="s58-island">オンライン塾は、担当・計画・添削・料金・条件の5点で比べると、広告の印象に引っ張られずに選べます。</p>'
    '<h3>基準1：誰が教えるか（担当が固定か）</h3>'
    '<p>担当が学期ごとに替わる塾では、答案の癖や計画の引き継ぎが毎回やり直しになります。誰が全回を担当し、交代があるのかを先に確認してください。黒田塾は代表・黒田清友が全回を担当し、講師の交代はありません。</p>'
    '<h3>基準2：計画の個別性（週次計画を一人ひとりに作るか）</h3>'
    '<p>一律のカリキュラムを配信するだけの塾では、学校の進度や現在の答案に合いません。週の計画を誰が・どの頻度で点検するかが、オンラインでは特に効きます。黒田塾は面談で週次計画を決め、実行とのずれを翌週に戻します。</p>'
    '<h3>基準3：添削・面談の有無（答案を見てもらえるか）</h3>'
    '<p>授業だけの塾では、書いた答案が合っているかを自分で判断することになります。記述・論述がある受験では、添削の有無が直結します。黒田塾は答案添削を指導の中心に置き、単発添削（1答案3,000円・税込）だけの利用もできます。</p>'
    '<h3>基準4：料金の透明性（月額・入塾金・追加費用が公開されているか）</h3>'
    f'<p>黒田塾の料金は{PRICING}詳細は<a href="/pricing/">料金ページ</a>が正本です。比べる場合は、1回の長さ・月の回数・添削の範囲をそろえてください。</p>'
    '<h3>基準5：解約・振替の条件（合わないときに動けるか）</h3>'
    '<p>合わないと分かったときに止められない契約は避けてください。解約の手続きと振替の扱いが、契約前に文章で確認できるかを見ます。黒田塾の条件は<a href="/legal/">特定商取引法に基づく表記</a>と料金ページに公開しています。</p>'
    '<p>大学群別の対策は、<a href="/online-juku/todai/">オンライン塾 東大</a>、<a href="/online-juku/sokei/">オンライン塾 早慶</a>、<a href="/online-juku/march/">オンライン塾 MARCH</a>の各ページで整理しています。</p></section>'
)
html = html[:insert_at] + CRITERIA + html[insert_at:]
m = re.search(r'(<nav aria-label="このページの目次" class="r7-toc">.*?<li><a href="#[^"]+">[^<]+</a></li>)', html, re.S)
if not m:
    fail("online-tutoring: toc first item not found")
html = html[: m.end()] + '<li><a href="#erabikata-5">選ぶ前に見る5つの基準</a></li>' + html[m.end():]
html = rep_one(html, '<a href="/online-juku/todai/">東大対策の塾</a>',
               '<a href="/online-juku/todai/">オンライン塾 東大</a>', "ot anchor todai")
html = rep_one(html, '<a href="/online-juku/sokei/">早慶対策の塾</a>',
               '<a href="/online-juku/sokei/">オンライン塾 早慶</a>', "ot anchor sokei")
html = rep_one(html, '<a href="/online-juku/march/">MARCH塾</a>',
               '<a href="/online-juku/march/">オンライン塾 MARCH</a>', "ot anchor march")
save(p, html)
print("online-tutoring done")

# ================================================================ daigaku-juken/online
print("== daigaku-juken/online ==")
p = PUBLIC / "daigaku-juken/online/index.html"
html = load(p)
html = rep_one(html, '<a href="/online-juku/todai/">東大受験</a>',
               '<a href="/online-juku/todai/">オンライン塾 東大</a>', "dj anchor todai")
jump = '<a href="/faq/">よくある質問</a></nav>'
if html.count(jump) != 1:
    fail(f"daigaku online jump-links tail count = {html.count(jump)}")
html = html.replace(jump,
                    '<a href="/faq/">よくある質問</a>'
                    '<a href="/online-juku/todai/">オンライン塾 東大</a>'
                    '<a href="/online-juku/sokei/">オンライン塾 早慶</a>'
                    '<a href="/online-juku/march/">オンライン塾 MARCH</a></nav>')
save(p, html)
print("daigaku-juken/online done")

# ================================================================ P1-03 クラスタ一覧（/about/・/juku/）
print("== P1-03 cluster list anchors ==")
for rel in ("about/index.html", "juku/index.html"):
    p = PUBLIC / rel
    html = load(p)
    html = rep_one(html, '<a href="/online-juku/todai/">東大対策の塾</a>',
                   '<a href="/online-juku/todai/">オンライン塾 東大（東大対策）</a>', f"{rel} todai")
    html = rep_one(html, '<a href="/online-juku/sokei/">早慶の塾</a>',
                   '<a href="/online-juku/sokei/">オンライン塾 早慶（学部別の配点）</a>', f"{rel} sokei")
    html = rep_one(html, '<a href="/online-juku/march/">MARCH塾（GMARCH）</a>',
                   '<a href="/online-juku/march/">オンライン塾 MARCH（5大学の配点）</a>', f"{rel} march")
    save(p, html)
print("cluster list anchors done")

# ================================================================ 集約リンク（東大ガイド群）
print("== aggregation: todai guides ==")
targets = sorted((PUBLIC / "study-guides").glob("todai-*/index.html")) + [
    PUBLIC / "school/todai-bunkei-sugaku/index.html",
    PUBLIC / "data/todai-bunkei-math-50years/index.html",
    PUBLIC / "specialty/todai-bunkei/index.html",
    PUBLIC / "specialty/todai-kokugo/index.html",
]
added, skipped = 0, 0
for path in targets:
    if not path.is_file():
        print(f"  missing: {path}")
        continue
    text = load(path)
    if "/online-juku/todai/" in text:
        skipped += 1
        continue
    nav_m = re.search(r'<nav[^>]*class="r15-related"[^>]*>', text)
    if nav_m:
        end = text.find('</nav>', nav_m.start())
        text = text[:end] + '<a href="/online-juku/todai/">東大対策のオンライン塾</a>' + text[end:]
    else:
        idx = text.find('</main>')
        if idx < 0:
            print(f"  no insertion point: {path}")
            continue
        text = text[:idx] + ('<nav aria-label="東大対策のオンライン塾" class="r15-related">'
                             '<a href="/online-juku/todai/">東大対策のオンライン塾</a></nav>') + text[idx:]
    save(path, text)
    added += 1
print(f"aggregation: added {added}, already-linked {skipped}")
print("stage B' done")
