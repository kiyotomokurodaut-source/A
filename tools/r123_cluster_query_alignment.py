"""r123: 主要クラスタ5ページのクエリ対応徹底改造。冪等。
対象KW: 「MARCH 塾」「早慶 塾」「関関同立 塾」「東大受験 塾」「塾 とりあえず」
- title/H1/meta description へのクエリ語句の自然な組み込み（TITLE 12-40字・DESC 60-130字）
- .summary-box（Answer Island）が本文にない3ページへ新設
- /todai-juku/ へ検索意図に答える節を追加（本文の薄さ対策）
- FAQ追加（march/kankandoritsu +2問、juku-toriaezu +2問）と FAQPage JSON-LD の同期
- juku-toriaezu への被リンク補完（学習ガイド5ページに結論節を新設）
料金・実績の新規主張は正本の範囲内のみ（継続受講は月額24,000円〜・入塾金なし、
実績は指導50人以上・東大/慶應/医学部/難関中学などの範囲）。配点等は各ページ既存の記述を再利用。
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


def replace_title(raw: str, old: str, new: str) -> str:
    out = raw.replace(f"<title>{htmllib.escape(old, quote=False)}</title>", f"<title>{new}</title>")
    out = out.replace(f"<title>{old}</title>", f"<title>{new}</title>")
    for q in (old, htmllib.escape(old)):
        out = out.replace(f'content="{q}"', f'content="{new}"')
        out = out.replace(f'"name":"{q}"', f'"name":"{new}"').replace(f'"name": "{q}"', f'"name": "{new}"')
        out = out.replace(f'"headline":"{q}"', f'"headline":"{new}"').replace(f'"headline": "{q}"', f'"headline": "{new}"')
    return out


def replace_desc(raw: str, old: str, new: str) -> str:
    out = raw.replace(f'content="{old}"', f'content="{new}"')
    out = out.replace(f'"description":"{old}"', f'"description":"{new}"')
    return out


def replace_h1(raw: str, old: str, new: str) -> str:
    return raw.replace(f"<h1>{old}</h1>", f"<h1>{new}</h1>") \
              .replace(f"<h1 >{old}</h1>", f"<h1>{new}</h1>")


def append_faq(raw: str, qa_pairs, style: str) -> str:
    """可視FAQへ追加し、FAQPage JSON-LD の mainEntity へも同期する。冪等。"""
    # --- JSON-LD 同期 ---
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S):
        block = m.group(1)
        if '"FAQPage"' not in block:
            continue
        try:
            data = json.loads(block)
        except Exception:
            print("  !! JSON-LD parse failed, skip schema sync")
            return raw
        redump = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        if redump != block:
            print("  !! JSON-LD serialization not faithful, skip schema sync")
            return raw
        nodes = data.get("@graph", [data]) if isinstance(data, dict) else []
        faq_node = next((n for n in nodes if isinstance(n, dict) and n.get("@type") == "FAQPage"), None)
        if faq_node is None:
            print("  !! FAQPage node not found")
            return raw
        existing = {q.get("name") for q in faq_node.get("mainEntity", [])}
        added = []
        for q, a in qa_pairs:
            if q in existing:
                continue
            faq_node.setdefault("mainEntity", []).append(
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": a}})
            added.append((q, a))
        if not added:
            print("  faq schema: already present, skip")
            return raw
        new_block = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        raw = raw[:m.start(1)] + new_block + raw[m.end(1):]
        # --- 可視FAQへ追加 ---
        i = raw.find('<section id="faq">')
        if i < 0:
            print("  !! faq section not found")
            return raw
        j = raw.find("</section>", i)
        if style == "details":
            ins = "".join(
                f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
                for q, a in added)
        else:  # h3
            ins = "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in added)
        raw = raw[:j] + ins + raw[j:]
        print(f"  faq: +{len(added)} questions (visible + schema)")
        return raw
    print("  !! no FAQPage script found")
    return raw


def insert_summary_box(raw: str, items) -> str:
    body_at = raw.find("</head>")
    if 'class="summary-box"' in raw[body_at:]:
        print("  summary-box: already present, skip")
        return raw
    box = ('<div class="summary-box"><strong>このページの要点</strong><ul>'
           + "".join(f"<li>{t}</li>" for t in items) + "</ul></div>")
    i = raw.find('<div class="seo-cta">')
    if i < 0:
        print("  !! seo-cta anchor not found")
        return raw
    print("  summary-box: added")
    return raw[:i] + box + raw[i:]


def insert_section_before_faq(raw: str, section_html: str, marker: str) -> str:
    if marker in raw:
        print(f"  section {marker}: already present, skip")
        return raw
    i = raw.find('<section id="faq">')
    if i < 0:
        print("  !! faq anchor not found")
        return raw
    print(f"  section {marker}: added")
    return raw[:i] + section_html + raw[i:]


def load(rel):
    f = P / rel / "index.html"
    return f, f.read_text(encoding="utf-8")


def save(f, raw, label):
    f.write_text(raw, encoding="utf-8")
    print(f"saved {label}")


def check_len(kind, s, lo, hi):
    assert lo <= len(s) <= hi, f"{kind} length {len(s)} out of {lo}-{hi}: {s}"


# ---------------------------------------------------------------- march
def do_march():
    f, raw = load("specialty/march")
    old_t = "MARCH専門対策｜明治・青学・立教・中央・法政の個別指導｜黒田塾"
    new_t = "MARCH対策の塾｜明治・青学・立教・中央・法政の個別指導｜黒田塾"
    check_len("title", new_t, 12, 40)
    if f"<title>{old_t}</title>" in raw:
        raw = replace_title(raw, old_t, new_t)
        # JSON-LD WebPage name は title と別文だったため個別に合わせる
        raw = raw.replace("MARCH対策の塾｜明治・青学・立教・中央・法政の専門個別指導｜黒田塾", new_t)
        print("  title ->", new_t)
    raw = raw.replace("<h1>MARCH専門対策。<br/>5大学の傾向に合わせ、併願まで設計する。</h1>",
                      "<h1>MARCHの塾・専門対策。<br/>5大学の傾向に合わせ、併願まで設計する。</h1>")
    old_d = "MARCH（明治・青山学院・立教・中央・法政）は、大学・学部ごとに出題傾向が異なり、基礎から標準問題の取りこぼしが合否を分けます。5大学の併願設計から各校の過去問対策まで、東大卒講師が個別指導で専門対策を行います。"
    new_d = "MARCHの塾なら黒田塾。明治・青山学院・立教・中央・法政は大学・学部ごとに出題傾向が異なり、基礎から標準問題の取りこぼしが合否を分けます。5大学の併願設計から過去問対策まで、東大卒の代表が個別指導で専門対策を行います。"
    check_len("desc", new_d, 60, 130)
    if old_d in raw:
        raw = replace_desc(raw, old_d, new_d)
        print("  desc updated")
    raw = insert_summary_box(raw, [
        "MARCHの塾選びは、併願する5大学を一つの計画で配分できるかで決まる",
        "合否を分けるのは難問ではなく、基礎から標準問題の取りこぼし",
        "料金は志望校で変わらない。継続受講は月額24,000円（税込）から、入塾金なし",
        "計画から答案の確認まで、東大卒の代表が直接担当。オンラインで全国対応",
    ])
    raw = append_faq(raw, [
        ("MARCHの塾と予備校は、どう使い分ければいいですか？",
         "役割で分けます。予備校は講義で全体の流れをつかむ場、塾は自分の答案と計画を個別に見直す場として使うと、重なりが減ります。黒田塾では予備校との併用も前提にでき、週の計画の中で予備校の復習と過去問演習の配分を調整します。"),
        ("MARCH対策では、併願校の過去問も見てもらえますか？",
         "はい。MARCHは併願が多くなるため、第一志望だけでなく併願校の過去問も計画に入れます。大学ごとに形式が異なるため、共通する土台の訓練と、大学別の形式対応を分けて配分します。"),
    ], style="details")
    save(f, bump(raw), "march")


# ---------------------------------------------------------------- sokei
def do_sokei():
    f, raw = load("specialty/sokei-juku")
    old_t = "早慶対策の塾なら｜学部別・方式別に設計する個別指導｜黒田塾"
    new_t = "早慶受験の塾｜学部別・方式別に設計する個別指導｜黒田塾"
    check_len("title", new_t, 12, 40)
    if f"<title>{old_t}</title>" in raw:
        raw = replace_title(raw, old_t, new_t)
        print("  title ->", new_t)
    raw = replace_h1(raw, "早慶対策は、学部と方式ごとに設計する",
                     "早慶受験の塾。学部と方式ごとに設計する専門対策。")
    save(f, bump(raw), "sokei-juku")


# ---------------------------------------------------------------- kankandoritsu
def do_kankandoritsu():
    f, raw = load("specialty/kankandoritsu")
    old_t = "関関同立の専門対策｜4大学の配点と英語の形式から設計｜黒田塾"
    new_t = "関関同立の塾・専門対策｜4大学の配点と英語の形式から設計｜黒田塾"
    check_len("title", new_t, 12, 40)
    if f"<title>{old_t}</title>" in raw:
        raw = replace_title(raw, old_t, new_t)
        print("  title ->", new_t)
    raw = raw.replace("<h1>関関同立の専門対策。<br/>4大学の配点と日程を並べ、第一志望から逆算する。</h1>",
                      "<h1>関関同立の塾・専門対策。<br/>4大学の配点と日程を並べ、第一志望から逆算する。</h1>")
    old_d = "関関同立の2027年度一般選抜を、配点・日程・英語の条件で並べます。同志社は英語200点と法学部・経済学部の80点基準、立命館は320点、関学は600点、関大は450点。塾に頼む範囲は関関同立の塾で整理します。"
    new_d = "関関同立の塾なら黒田塾。同志社・立命館・関西学院・関西大学は、配点も日程も英語の条件も大学ごとに大きく異なります。4大学の配点と日程を並べて第一志望から逆算し、東大卒の代表が個別指導で専門対策を行います。"
    check_len("desc", new_d, 60, 130)
    if old_d in raw:
        raw = replace_desc(raw, old_d, new_d)
        print("  desc updated")
    raw = insert_summary_box(raw, [
        "関関同立の塾選びは、4大学の配点と日程を並べて第一志望から逆算できるかで決まる",
        "配点は文系3教科の総点で320点から600点まで開く。条件は募集要項で確認する",
        "料金は志望校で変わらない。継続受講は月額24,000円（税込）から、入塾金なし",
        "計画から答案の確認まで、東大卒の代表が直接担当。オンラインで関西圏・全国対応",
    ])
    raw = append_faq(raw, [
        ("関関同立の塾は、どう選べばいいですか？",
         "4大学の配点と日程を並べて、第一志望から逆算した計画を作れるかで選んでください。大学ごとに配点も英語の条件も異なるため、一つの大学の対策をそのまま他に当てはめる進め方では配分を誤ります。答案の添削を誰が見るかもあわせて確認してください。"),
        ("関関同立の塾は、いつから通うべきですか？",
         "始める時期に決まりはありません。ただし配点の高い科目の土台づくりには時間がかかるため、志望大学と配点が見えた段階で計画を立て始めるのが安全です。現在の成績と志望大学の配点を見て、開始時期は診断で整理します。"),
    ], style="details")
    save(f, bump(raw), "kankandoritsu")


# ---------------------------------------------------------------- todai
def do_todai():
    f, raw = load("todai-juku")
    raw = insert_summary_box(raw, [
        "東大受験の塾選びは、答案添削と学習計画を同じ担当者が見られるかで決まる",
        "共通テストと二次試験を一つの計画にまとめ、科目配分を先に決める",
        "担当は東京大学教育学部卒の代表が全回を直接担当する",
        "継続受講は月額24,000円（税込）から、入塾金なし",
    ])
    sec = ('<section class="r123-section"><h2>東大受験の塾を探し始めたら、最初に確認すること</h2>'
           '<p>東大受験の塾探しで先に決めるのは、授業の量ではなく、答案の添削と学習計画を誰がどう見るかです。東大は科目数が多く、共通テストと二次試験の配分も含めて計画を一つの流れにまとめないと、科目ごとの勉強が足し算のまま終わります。</p>'
           '<p>比べるときは、過去問の答案を誰が添削するか、その結果を次の週の計画へどう反映するか、担当が途中で替わらないか、の3点を確認してください。選び方の詳しい手順は<a href="/study-guides/todai-juku-choosing/">東大受験の塾の選び方</a>にまとめています。料金は志望校で変わらず、黒田塾の継続受講は月額24,000円（税込）からで、入塾金はありません。金額の内訳は<a href="/pricing/">料金ページ</a>が正本です。</p>'
           f'<p>{TAIL}</p></section>')
    raw = insert_section_before_faq(raw, sec, "r123-section")
    save(f, bump(raw), "todai-juku")


# ---------------------------------------------------------------- toriaezu
def do_toriaezu():
    f, raw = load("study-guides/juku-toriaezu")
    old_t = "塾はとりあえず何をすればいい？探し始めの確認項目と順番｜黒田塾"
    new_t = "とりあえず塾を探し始めたら｜決める3つと探し方の順番｜黒田塾"
    check_len("title", new_t, 12, 40)
    if f"<title>{old_t}</title>" in raw:
        raw = replace_title(raw, old_t, new_t)
        print("  title ->", new_t)
    raw = append_faq(raw, [
        ("塾の体験授業は、複数受けてもいいですか？",
         "問題ありません。むしろ、候補を2〜3件に絞ったうえで、それぞれ相談や体験を受けて比べるのが安全です。比べるときは、担当の交代の有無、学習計画の作り方、答案添削の有無、料金の総額の4点を同じ物差しで確認してください。"),
        ("塾を探し始めてから決めるまで、期間の目安はありますか？",
         "目安は2週間から1ヶ月です。決めきれない期間が長引くこと自体が損失になるため、先に期限を決めて、その中で目的・科目・予算の3つを置き、候補を比べて決めます。期限を過ぎても決まらない場合は、困っている1科目だけ先に始める方法もあります。"),
    ], style="h3")
    save(f, bump(raw), "juku-toriaezu")


# ---------------------------------------------------------------- siblings -> toriaezu
SIBLINGS = {
    "choosing-a-juku": "塾の選び方を比べる前に、探し始めの段階で決めることを整理しておくと、候補の比較がぶれません。",
    "juku-itsukara-daigaku": "始める時期を考える前に、探し始めの段階で置くべきものがあります。",
    "juku-itsukara": "いつから始めるかを決めるには、まず探し始めの3つが置けているかが先です。",
    "juku-nantonaku": "なんとなく探し始めた段階では、決めることを絞ることが先です。",
    "juku-hiyo-souba": "料金の相場を比べる前に、予算の置き方を含む探し始めの順番を決めておくと、比較がぶれません。",
}


def do_siblings():
    for slug, lead in SIBLINGS.items():
        f, raw = load(f"study-guides/{slug}")
        if "/study-guides/juku-toriaezu/" in raw:
            print(f"  {slug}: already links toriaezu, skip")
            continue
        sec = ('<section class="r123-section"><h2>まだ「とりあえず」の段階なら、探し始めの整理から</h2>'
               f'<p>{lead}塾探しを始めたばかりの段階では、志望校や科目を全部決める必要はなく、目的・科目・予算の3つを置くところから始められます。探し始めの順番と、相談や体験で確認する項目は「<a href="/study-guides/juku-toriaezu/">「とりあえず塾」を探し始めたら</a>」にまとめています。{TAIL}</p></section>')
        raw = insert_section_before_faq(raw, sec, "r123-section")
        save(f, bump(raw), slug)


if __name__ == "__main__":
    print("== march =="); do_march()
    print("== sokei =="); do_sokei()
    print("== kankandoritsu =="); do_kankandoritsu()
    print("== todai =="); do_todai()
    print("== toriaezu =="); do_toriaezu()
    print("== siblings =="); do_siblings()
    print("done")
