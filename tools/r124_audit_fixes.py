"""r124: 50項目超の再監査（2026-12-05）で見つけた弱点の修正。冪等。

対象:
1. /university-exam/ と /junior-high-exam/: 可視FAQはあるが FAQPage JSON-LD がない
   → 可視Q&Aから FAQPage ノードを生成し @graph へ追加（可視変更なし）
2. /specialty/march/: ロングテール「MARCH 塾 オンライン」「MARCH 塾 個別指導」の
   受けとして FAQ +2問（可視＋スキーマ同期）
3. /online-tutoring/: title に「大学受験」を含め KW#6/#56（大学受験 塾 オンライン等）へ整合
4. 不登校クラスタ残り: /specialty/futoukou-tsushin/ へ定時制・体調/特性の波の2節、
   /specialty/tsushin-kou/ へ体調の波とレポート/スクーリングの1節（医療表現は扱わない）
5. 公的出典リンク拡充: suisen / sogogata / hyotei-heikin / futoukou-tsushin へ
   「公的情報の確認先」節（文部科学省・大学入試センター・日本学生支援機構）
6. /contact/: 電話相談の導線（tel:リンク）を追加（番号は /pricing/ で公開済みのもの）
7. /shindan/: 残っていた素の /contact/ リンクへ source=line-shindan を付与
   （計測台帳 第9節の決定スコープ。既存の r27/r28diag は存置）
8. /referral/ の被リンク補完: /about/ と /for-parents/ へ紹介プログラムの節を追加
9. 帰国生クラスタの被リンク補完: /juku/ へ帰国生・海外在住の節を追加

料金・実績の新規主張なし（料金は /pricing/ 正本の範囲、実績は申告済み範囲のみ）。
制度の扱いは募集要項・学校・公的機関での確認を前提と明記する。
"""
import html as htmllib
import json
import pathlib
import re

P = pathlib.Path(__file__).resolve().parent.parent / "public"
TODAY = "2026-12-05"
TODAY_JA = "2026年12月5日"
TAIL = "進め方に不安がある場合は、相談だけでも歓迎です。無理な勧誘はしません。"


def bump(raw: str) -> str:
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                 f'<meta content="{TODAY}" name="last-modified"/>', raw)
    raw = re.sub(r'"dateModified":\s*"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{TODAY}"', raw)
    raw = re.sub(r'(更新日：\s*)<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JA}</time>', raw)
    raw = re.sub(r'(更新日：)\d{4}年\d{1,2}月\d{1,2}日', rf'\g<1>{TODAY_JA}', raw)
    return raw


def load(rel):
    f = P / rel / "index.html"
    return f, f.read_text(encoding="utf-8")


def save(f, raw, label):
    f.write_text(raw, encoding="utf-8")
    print(f"saved {label}")


def clean_text(s: str) -> str:
    s = re.sub(r"<[^>]+>", "", s)
    return htmllib.unescape(s).strip()


# ------------------------------------------------------------------ 1. FAQ schema
def add_faq_schema(rel, url, section_anchor, mode):
    f, raw = load(rel)
    if '"FAQPage"' in raw:
        print(f"{rel}: FAQPage already present, skip")
        return
    i = raw.find(section_anchor)
    if i < 0:
        print(f"{rel}: !! section anchor not found")
        return
    j = raw.find("</section>", i)
    seg = raw[i:j]
    qa = []
    if mode == "details":
        for m in re.finditer(r"<summary>(.*?)</summary><p>(.*?)</p>", seg, re.S):
            qa.append((clean_text(m.group(1)), clean_text(m.group(2))))
    else:  # h3
        for m in re.finditer(r"<h3>(.*?)</h3><p>(.*?)</p>", seg, re.S):
            qa.append((clean_text(m.group(1)), clean_text(m.group(2))))
    if not qa:
        print(f"{rel}: !! no Q&A extracted")
        return
    node = {"@type": "FAQPage", "@id": f"https://kurodaschool.jp{url}#faq",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}}
                           for q, a in qa]}
    done = False
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S):
        block = m.group(1)
        try:
            data = json.loads(block)
        except Exception:
            continue
        if not isinstance(data, dict) or "@graph" not in data:
            continue
        if json.dumps(data, ensure_ascii=False, separators=(",", ":")) != block:
            print(f"{rel}: !! serialization not faithful, skip")
            return
        data["@graph"].append(node)
        new_block = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        raw = raw[:m.start(1)] + new_block + raw[m.end(1):]
        done = True
        break
    if not done:
        print(f"{rel}: !! no @graph block found")
        return
    save(f, bump(raw), f"{rel} (FAQPage schema +{len(qa)}q)")


# ------------------------------------------------------------------ 2. march FAQ
def append_faq(raw, qa_pairs):
    """r123と同方式: FAQPageスキーマへ追加し、可視FAQへも同じ体裁で追加。冪等。"""
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S):
        block = m.group(1)
        if '"FAQPage"' not in block:
            continue
        data = json.loads(block)
        if json.dumps(data, ensure_ascii=False, separators=(",", ":")) != block:
            print("  !! serialization not faithful, skip")
            return raw
        nodes = data.get("@graph", [data]) if isinstance(data, dict) else []
        faq_node = next((n for n in nodes if isinstance(n, dict) and n.get("@type") == "FAQPage"), None)
        if faq_node is None:
            print("  !! FAQPage node not found")
            return raw
        existing = {q.get("name") for q in faq_node.get("mainEntity", [])}
        added = [(q, a) for q, a in qa_pairs if q not in existing]
        if not added:
            print("  faq: already present, skip")
            return raw
        for q, a in added:
            faq_node.setdefault("mainEntity", []).append(
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": a}})
        new_block = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        raw = raw[:m.start(1)] + new_block + raw[m.end(1):]
        i = raw.find('<section id="faq">')
        j = raw.find("</section>", i)
        seg = raw[i:j]
        if "<details" in seg:
            ins = "".join(f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
                          for q, a in added)
        else:
            ins = "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in added)
        raw = raw[:j] + ins + raw[j:]
        print(f"  faq: +{len(added)} questions")
        return raw
    print("  !! no FAQPage script found")
    return raw


def do_march():
    f, raw = load("specialty/march")
    raw = append_faq(raw, [
        ("MARCH対策はオンラインでも受けられますか？",
         "受けられます。黒田塾はオンライン専業で、授業はビデオ通話、答案は撮影して共有し、指摘は文章で残します。MARCH各大学の過去問対策も対面と同じ内容で、全国どこからでも受けられます。通学に時間を使わない分、学校や部活と両立しやすい形です。"),
        ("MARCHの個別指導では、どんな進め方をしますか？",
         "志望大学・学部の出題傾向に合わせて、過去問の答案を添削しながら弱点を科目横断で組み直します。授業の内容だけでなく、次回までに自習で進める範囲も同じ担当が計画し、面談で確認します。英語・数学・国語・社会に加え、小論文が必要な学部・方式にも対応します。"),
    ])
    save(f, bump(raw), "specialty/march")


# ------------------------------------------------------------------ 3. title
def replace_title(raw, old, new):
    out = raw.replace(f"<title>{htmllib.escape(old, quote=False)}</title>", f"<title>{new}</title>")
    out = out.replace(f"<title>{old}</title>", f"<title>{new}</title>")
    for q in (old, htmllib.escape(old)):
        out = out.replace(f'content="{q}"', f'content="{new}"')
        out = out.replace(f'"name":"{q}"', f'"name":"{new}"').replace(f'"name": "{q}"', f'"name": "{new}"')
        out = out.replace(f'"headline":"{q}"', f'"headline":"{new}"').replace(f'"headline": "{q}"', f'"headline": "{new}"')
    return out


def do_online_tutoring():
    f, raw = load("online-tutoring")
    old = "オンライン個別指導｜黒田塾（90分授業・月額30,000円〜）"
    new = "大学受験のオンライン個別指導塾｜月額30,000円〜・90分授業｜黒田塾"
    assert 12 <= len(new) <= 40, len(new)
    if f"<title>{new}</title>" in raw:
        print("online-tutoring: title already updated, skip")
        return
    raw = replace_title(raw, old, new)
    assert f"<title>{new}</title>" in raw, "title replace failed"
    save(f, bump(raw), "online-tutoring (title)")


# ------------------------------------------------------------------ sections
def insert_before_faq(raw, section_html, marker):
    if marker in raw:
        print(f"  section [{marker}]: already present, skip")
        return raw
    i = raw.find('<section id="faq">')
    if i < 0:
        print("  !! faq anchor not found")
        return raw
    print(f"  section [{marker}]: added")
    return raw[:i] + section_html + raw[i:]


SOURCES_UL = ('<ul><li><a href="https://www.mext.go.jp/" rel="noopener" target="_blank">文部科学省</a>'
              '（大学入学者選抜・学校制度の情報）</li>'
              '<li><a href="https://www.dnc.ac.jp/" rel="noopener" target="_blank">大学入試センター</a>'
              '（大学入学共通テストの実施情報）</li>'
              '<li><a href="https://www.jasso.go.jp/" rel="noopener" target="_blank">日本学生支援機構</a>'
              '（奨学金の情報）</li></ul>')


def sources_section(lead):
    return (f'<section class="r124-section"><h2>公的情報の確認先</h2><p>{lead}</p>{SOURCES_UL}</section>')


def do_futoukou():
    f, raw = load("specialty/futoukou-tsushin")
    sec_a = ('<section class="r124-section"><h2>定時制高校から大学受験を目指す場合</h2>'
             '<p>定時制高校からでも大学受験は目指せます。先に決めるのは、在籍校で卒業までにかかる年数と単位の取り方で、そこから受験までの計画を逆算することです。</p>'
             '<p>定時制は、夜間・昼間などの時間帯、3年で卒業できる三修制の有無、単位の認定の仕方が学校ごとに異なります。制度の確認は在籍校への確認が前提です。学習面では、学校の授業進度と受験範囲がずれやすいため、現在の学習位置を測ってから範囲を配分し直す進め方が向いています。仕組みの整理は'
             '<a href="/terms/teijisei-koko/">定時制高校の用語解説</a>、通信制との違いは'
             f'<a href="/specialty/tsushin-kou/">通信制高校からの大学受験</a>のページにまとめています。{TAIL}</p></section>')
    sec_b = ('<section class="r124-section"><h2>体調や特性に波がある場合の、学習の進め方</h2>'
             '<p>起立性調節障害や発達障害、HSPなど、体調や特性に波がある場合でも、学習の量と時間帯の置き方で調整できる部分があります。診断や治療は医療機関の領域なので、この節では勉強の進め方だけを扱います。</p>'
             '<p>具体的には、調子の出やすい時間帯に合わせて学習の山を置くこと、量は「良い日」ではなく「崩れやすい日でも続く量」から決めること、止まった週は計画を詰め直さず現在地から組み直すことが、続けやすさにつながります。学校や医療機関と相談しながら進めることが前提で、黒田塾はオンライン専業のため、通塾の移動そのものに体力を使わずに済みます。通信制高校での進め方は'
             '<a href="/specialty/tsushin-kou/">通信制高校からの大学受験</a>、オンラインの進め方は'
             f'<a href="/online-tutoring/">オンライン個別指導</a>のページも参考にしてください。{TAIL}</p></section>')
    raw = insert_before_faq(raw, sec_a, "定時制高校から大学受験を目指す場合")
    raw = insert_before_faq(raw, sec_b, "体調や特性に波がある場合の、学習の進め方")
    raw = insert_before_faq(raw, sources_section(
        "学校の制度や支援の仕組みは、公的機関の情報で確認するのが前提です。学習計画を立てる前に、次の確認先を押さえてください。"),
        "公的情報の確認先")
    save(f, bump(raw), "specialty/futoukou-tsushin")


def do_tsushin():
    f, raw = load("specialty/tsushin-kou")
    sec = ('<section class="r124-section"><h2>体調に波がある場合の、レポートとスクーリングの進め方</h2>'
           '<p>通信制高校では、体調の波がレポートの締切と重なると計画全体が崩れやすくなります。締切から逆算し、調子の悪い週でも破綻しない余白を持たせて配分することが結論です。</p>'
           '<p>レポートは締切の週にまとめて取り組むのではなく、提出期限から逆算して週単位に割り、進み具合を面談で確認します。スクーリングの日程も先に押さえ、その前後の週は受験勉強の量を落とす設計にします。体調や特性に配慮した学習の組み立て方は、'
           f'<a href="/specialty/futoukou-tsushin/">不登校・通信制からの大学受験</a>のページでも整理しています。{TAIL}</p></section>')
    raw = insert_before_faq(raw, sec, "体調に波がある場合の、レポートとスクーリングの進め方")
    save(f, bump(raw), "specialty/tsushin-kou")


def do_sources(rel, lead):
    f, raw = load(rel)
    raw = insert_before_faq(raw, sources_section(lead), "公的情報の確認先")
    save(f, bump(raw), rel)


# ------------------------------------------------------------------ 6. contact tel
def do_contact():
    f, raw = load("contact")
    marker = "電話で聞きたい場合"
    if marker in raw:
        print("contact: tel section already present, skip")
        return
    anchor = '<section class="r21-section" id="r21-related-entry">'
    i = raw.find(anchor)
    if i < 0:
        print("contact: !! anchor not found")
        return
    sec = ('<section class="r124-section"><h2>電話で聞きたい場合</h2>'
           '<p>電話で直接聞きたい方は、<a href="tel:09084732403">090-8473-2403</a>へおかけください。'
           '授業中で出られないときは、公式LINEまたはこのページの相談文からお送りください。LINEには原則24時間以内に返信します。</p></section>')
    raw = raw[:i] + sec + raw[i:]
    save(f, bump(raw), "contact (tel)")


# ------------------------------------------------------------------ 7. shindan source
def do_shindan():
    f, raw = load("shindan")
    n = raw.count('href="/contact/"')
    if n == 0:
        print("shindan: no plain /contact/ links, skip")
        return
    raw = raw.replace('href="/contact/"', 'href="/contact/?source=line-shindan"')
    save(f, bump(raw), f"shindan (source=line-shindan x{n})")


# ------------------------------------------------------------------ 8/9. referral & kikoku links
def do_about():
    f, raw = load("about")
    marker = "知り合いへの紹介について"
    if marker in raw:
        print("about: referral section already present, skip")
        return
    anchor = '<section><h2>料金と相談窓口</h2>'
    i = raw.find(anchor)
    if i < 0:
        print("about: !! anchor not found")
        return
    sec = ('<section class="r124-section"><h2>知り合いへの紹介について</h2>'
           '<p>黒田塾には、受講生や相談をした方から知り合いを紹介いただく制度があります。紹介を受けた方は無料相談と学習診断を受けられ、紹介した方にも特典を用意しています。特典の条件や対象外のケースは、'
           '<a href="/referral/">紹介プログラム</a>のページにまとめています。</p></section>')
    raw = raw[:i] + sec + raw[i:]
    save(f, bump(raw), "about (referral section)")


def do_for_parents():
    f, raw = load("for-parents")
    sec = ('<section class="r124-section"><h2>お知り合いへの紹介について</h2>'
           '<p>周りに塾を探しているご家庭があれば、黒田塾の紹介プログラムをご案内いただけます。紹介を受けた方は無料相談から始められ、紹介した方にも特典があります。条件は'
           f'<a href="/referral/">紹介プログラム</a>のページで確認してください。{TAIL}</p></section>')
    raw = insert_before_faq(raw, sec, "お知り合いへの紹介について")
    save(f, bump(raw), "for-parents (referral section)")


def do_juku():
    f, raw = load("juku")
    sec = ('<section class="r124-section"><h2>帰国生・海外在住の方へ</h2>'
           '<p>帰国生入試や、海外に住んだままの大学受験は、出願の仕組みと時差のある学習計画を先に整理することが結論です。</p>'
           '<p>帰国生入試は大学ごとに対象や書類が異なり、募集要項での確認が前提です。黒田塾はオンライン専業のため、海外在住のまま授業と面談を受けられます。詳しくは'
           '<a href="/specialty/kikokusei/">帰国生の対策</a>と'
           f'<a href="/specialty/kaigai/">海外在住の大学受験対策</a>のページにまとめています。{TAIL}</p></section>')
    raw = insert_before_faq(raw, sec, "帰国生・海外在住の方へ")
    save(f, bump(raw), "juku (kikokusei section)")


# ------------------------------------------------------ 追加対応: 不登校・発達障害の学習支援アピール（2026-12-05 本人指示）
# 表現は学習支援・個別指導の範囲のみ。医療・診断・療育の専門性、効果保証は書かない。
def do_top_support():
    f = P / "index.html"
    raw = f.read_text(encoding="utf-8")
    marker = "不登校・発達障害のある生徒の学習支援にも対応しています"
    if marker in raw:
        print("top: support section already present, skip")
        return
    anchor = '<section class="section final-cta" id="contact">'
    i = raw.find(anchor)
    if i < 0:
        print("top: !! anchor not found")
        return
    sec = ('<section class="section wrap r124-section"><h2>不登校・発達障害のある生徒の学習支援にも対応しています</h2>'
           '<p>黒田塾は、不登校の生徒や発達障害のある生徒の学習支援にも対応しています。オンライン専業で通塾の移動がなく、特性や体調に合わせて課題の量とペースを設計する個別指導です。</p>'
           '<p>支援の内容は学習の範囲です。現在の学習位置から計画を組み、授業と答案の添削、保護者との面談での状況共有までを同じ担当が行います。診断や療育は行いません。進め方の詳細は'
           '<a href="/specialty/futoukou-tsushin/">不登校・通信制からの大学受験</a>と'
           '<a href="/specialty/tsushin-kou/">通信制高校からの大学受験</a>のページにまとめています。</p>'
           '<p><a class="btn btn-line" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a></p>'
           f'<p>{TAIL}</p></section>')
    raw = raw[:i] + sec + raw[i:]
    save(f, bump(raw), "top (support section)")


def do_about_support():
    f, raw = load("about")
    marker = "不登校・発達障害のある生徒への学習支援"
    if marker in raw:
        print("about: support section already present, skip")
        return
    anchor = '<section><h2>料金と相談窓口</h2>'
    i = raw.find(anchor)
    if i < 0:
        print("about: !! anchor not found")
        return
    sec = ('<section class="r124-section"><h2>不登校・発達障害のある生徒への学習支援</h2>'
           '<p>黒田塾は、不登校の生徒と発達障害のある生徒への学習支援も行っています。オンラインの個別指導で、特性や体調に合わせて課題の量とペースを設計し、保護者と面談で学習状況を共有しながら進めます。</p>'
           '<p>支援は学習支援・個別指導の範囲です。診断や療育は行いませんが、学校や医療機関と併用する形でも利用できます。進め方は'
           '<a href="/specialty/futoukou-tsushin/">不登校・通信制からの大学受験</a>のページにまとめています。</p></section>')
    raw = raw[:i] + sec + raw[i:]
    save(f, bump(raw), "about (support section)")


def do_futoukou_support():
    f, raw = load("specialty/futoukou-tsushin")
    old = "不登校・通信制からの大学受験｜東大卒のオンライン個別指導"
    new = "不登校・通信制からの大学受験｜発達障害の学習支援にも対応｜黒田塾"
    assert 12 <= len(new) <= 40, len(new)
    if f"<title>{new}</title>" not in raw:
        raw = replace_title(raw, old, new)
        assert f"<title>{new}</title>" in raw, "futoukou title replace failed"
        print("  futoukou title updated")
    raw = append_faq(raw, [
        ("発達障害のある生徒でも、学習支援を受けられますか？",
         "受けられます。黒田塾の支援は学習の範囲で、特性に合わせて課題の量・進めるペース・説明の仕方を個別に設計します。診断や療育は行いませんが、保護者と面談で学習状況を共有しながら、無理のない計画で進めます。学校や医療機関と併用する形でも利用できます。"),
        ("不登校の期間が長く、勉強が大きく遅れています。どこから始めますか？",
         "現在の学習位置を確認することから始めます。学年ではなく、いま解ける範囲から計画を組み、量は続く範囲に絞ります。出席状況や遅れの大きさで断ることはありません。まず無料相談で状況を聞かせてください。"),
    ])
    save(f, bump(raw), "specialty/futoukou-tsushin (support)")


def do_tsushin_support():
    f, raw = load("specialty/tsushin-kou")
    raw = append_faq(raw, [
        ("発達障害があり、レポートの管理が苦手です。支援はありますか？",
         "レポートや提出物は、締切から逆算して週単位に割り、面談で進み具合を確認する形で支援します。特性に合わせて量と順番を調整する、学習面の支援です。診断や療育は行いません。"),
    ])
    save(f, bump(raw), "specialty/tsushin-kou (support faq)")


def do_pricing_support():
    f, raw = load("pricing")
    marker = "不登校・発達障害のある生徒の料金について"
    if marker in raw:
        print("pricing: support section already present, skip")
        return
    anchor = '<section id="questions">'
    i = raw.find(anchor)
    if i < 0:
        print("pricing: !! anchor not found")
        return
    sec = ('<section class="r124-section"><h2>不登校・発達障害のある生徒の料金について</h2>'
           '<p>不登校・発達障害のある生徒も、同じ月額プランで受けられます。面談のみは月額24,000円、授業のみ（週1回）は月額30,000円、面談＋授業は週1回54,990円からです（税込・月4セット）。特性に合わせたペース設計や、保護者との面談での状況共有もプランの範囲で行い、支援のための追加料金はかかりません。支援の内容は'
           '<a href="/specialty/futoukou-tsushin/">不登校・通信制からの大学受験</a>のページにまとめています。</p></section>')
    raw = raw[:i] + sec + raw[i:]
    save(f, bump(raw), "pricing (support section)")


def do_contact_support():
    f, raw = load("contact")
    marker = "不登校・発達障害のある生徒の学習相談"
    if marker in raw:
        print("contact: support section already present, skip")
        return
    anchor = '<section class="r21-section" id="r21-related-entry">'
    i = raw.find(anchor)
    if i < 0:
        print("contact: !! anchor not found")
        return
    sec = ('<section class="r124-section"><h2>不登校・発達障害のある生徒の学習相談</h2>'
           '<p>不登校や発達障害のある生徒の学習相談も受け付けています。いまの状況を送っていただければ、学習の進め方を整理します。支援は学習の範囲で、診断や療育は行いません。内容は'
           '<a href="/specialty/futoukou-tsushin/">不登校・通信制からの大学受験</a>のページにまとめています。相談だけでも歓迎です。</p></section>')
    raw = raw[:i] + sec + raw[i:]
    save(f, bump(raw), "contact (support section)")


if __name__ == "__main__":
    add_faq_schema("university-exam", "/university-exam/", '<section id="faq">', "details")
    add_faq_schema("junior-high-exam", "/junior-high-exam/", '<section id="r80-jhe-faq">', "h3")
    do_march()
    do_online_tutoring()
    do_futoukou()
    do_tsushin()
    do_sources("specialty/suisen",
               "推薦の出願条件や選考方法は、最終的には大学の募集要項で確認してください。制度全体の確認には、次の公的機関の情報が使えます。")
    do_sources("specialty/sogogata",
               "総合型選抜の扱いは大学・学部で大きく異なります。最終確認は各大学の募集要項が前提で、制度の確認には次の公的情報が使えます。")
    do_sources("study-guides/hyotei-heikin",
               "評定平均の計算や扱いは、学校の評価と大学の募集要項で確認するのが前提です。制度の確認先として、次の公的情報を挙げておきます。")
    do_contact()
    do_shindan()
    do_about()
    do_for_parents()
    do_juku()
    do_top_support()
    do_about_support()
    do_futoukou_support()
    do_tsushin_support()
    do_pricing_support()
    do_contact_support()
    print("r124 fixes done")
