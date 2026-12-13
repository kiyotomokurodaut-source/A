#!/usr/bin/env python3
"""r251: 大学群ごとの対策総論記事7本を新規追加する。
下書き（~/workspace/seo-sprint/group-guides-2026-12-13/*.md）を
r249 と同じ雛形方式でHTML化し、関連記事から内部リンクを張る。冪等。
出典メモは公開文に含めない。FAQは雛形のFAQ欄（JSON-LD＋表示部）に差し込む。
"""
import pathlib, re, urllib.parse, html as htmllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path.home() / "workspace/seo-sprint/group-guides-2026-12-13"
TPL_PATH = ROOT / "public/study-guides/kyotsu-2027-last-month-subjects/index.html"

OLD_SLUG = "kyotsu-2027-last-month-subjects"
OLD_TITLE = "共通テスト2027まで残り1か月｜科目別の直前対策と優先順位｜黒田塾"
OLD_DESC = "2027年1月16日・17日の共通テストまで残り1か月。確定している日程・時間割と2026年度の平均点から、科目別の優先順位と残り4週間の組み立て方を整理します。"
OLD_SHORT = "共通テスト2027まで残り1か月・科目別の直前対策"
OLD_CRUMB = "共通テスト2027・残り1か月の科目別対策"
OLD_KW = "共通テスト 2027 直前, 共通テスト あと1ヶ月, 共通テスト 2027 日程, 共通テスト 科目別 対策"

TPL_FAQ = [
 ("残り1か月で、新しい参考書や問題集を買うべきですか？",
  "原則として買いません。この時期の新しい教材は、解き直しの時間を奪うだけです。例外は、選択科目（数学Ⅱ・B・Cの選択3項目など）で演習量そのものが不足している場合だけで、その場合も薄い問題集を1冊に絞ってください。"),
 ("科目の優先順位は、苦手な順ですか？得意な順ですか？",
  "どちらでもありません。「志望校での配点×あと1か月で動かせる幅」で決めます。苦手でも配点が小さく、伸び幅が読みにくい科目は後回しです。逆に、得意科目でも配点が大きければ、取りこぼし防止のために時間を割く価値があります。"),
 ("共通テストが終わった後の切り替えは、いつから考えますか？",
  "自己採点が終わった日からです。国公立の二次試験・私立の一般選抜は共通テスト直後から始まります。直前期に二次の過去問へ大きく時間を使う必要はありませんが、出願先と日程だけは共通テスト前に確定しておいてください。"),
]

KURODA_H_OLD = "<h2>残り1か月の優先順位を、科目ごとの数字で決める</h2>"
KURODA_P_OLD = "<p>残り1か月の優先順位は、志望校の配点と現在の得点分布が分かれば、科目ごとに数字で決められます。黒田塾の無料相談（45分）では、模試や過去問の答案をもとに、科目ごとの目標点と「やめる作業」を一緒に整理します。返信は原則24時間以内で、無理な勧誘はしません。</p>"

TPL_HTML = TPL_PATH.read_text(encoding="utf-8")
_m = re.search(r'<div class="summary-box d118-trust">.*?</ul></div>', TPL_HTML, re.S)
assert _m, "trust box not found in template"
TRUST = _m.group(0)

BYLINE = ('<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜'
          '公開日：<time datetime="2026-12-13">2026年12月13日</time> ｜ 更新日：<time datetime="2026-12-13">2026年12月13日</time></p>')


def build_article(spec):
    html = TPL_HTML

    def rep(old, new, min_count=1):
        nonlocal html
        c = html.count(old)
        assert c >= min_count, f"[{spec['slug']}] not found ({c}): {old[:60]}"
        html = html.replace(old, new)
        print(f"  [{spec['slug']}] replaced x{c}: {old[:40]}")

    rep(OLD_SLUG, spec["slug"], 5)
    rep(OLD_TITLE, spec["title"], 3)
    rep(OLD_DESC, spec["desc"], 3)
    rep(OLD_CRUMB, spec["short"], 1)
    rep(OLD_SHORT, spec["short"], 2)
    rep(urllib.parse.quote(OLD_SHORT), urllib.parse.quote(spec["short"]), 1)
    rep(OLD_KW, spec["kw"], 1)

    assert len(spec["faq"]) == 3, f"[{spec['slug']}] faq must be 3, got {len(spec['faq'])}"
    for (oq, oa), (nq, na) in zip(TPL_FAQ, spec["faq"]):
        rep(oq, nq, 2)
        rep(oa, na, 2)

    body = spec["body"].replace("{TRUST}", TRUST)
    start = html.index("<h1>")
    end = html.index("<!-- r28:anx:start -->")
    html = html[:start] + body + html[end:]

    m = re.search(r'(<section id="kuroda-way">.*?<p>)「[^」]*」', html, re.S)
    assert m, f"[{spec['slug']}] kuroda-way intro not found"
    html = html[:m.start()] + m.group(1) + f"「{spec['short']}」" + html[m.end():]

    rel_items = "".join(
        f'<li><a href="/study-guides/{s}/">{t}</a><span class="r31-theme">（{th}）</span></li>'
        for s, t, th in spec["related"])
    new_rel = '<ul class="r31-related-list">\n' + rel_items + '\n</ul>'
    html, n = re.subn(r'<ul class="r31-related-list">.*?</ul>', new_rel, html, count=1, flags=re.S)
    assert n == 1, f"[{spec['slug']}] r31 list not replaced"

    nav_links = "".join(f'<a href="/study-guides/{s}/">{t}</a>' for s, t, th in spec["related"])
    new_nav = ('<nav class="jump-links">' + nav_links +
               '<a href="/specialty/kyotsu-test/">共通テスト専門対策（科目別の得点設計）</a></nav>')
    m = re.search(r'(<section id="related-specialty">.*?)<nav class="jump-links">.*?</nav>', html, re.S)
    assert m, f"[{spec['slug']}] related-specialty nav not found"
    html = html[:m.start()] + m.group(1) + new_nav + html[m.end():]

    rep(KURODA_H_OLD, spec["kuroda_h"], 1)
    rep(KURODA_P_OLD, spec["kuroda_p"], 1)

    m = re.search(r'<nav aria-label="関連ページ" class="jump-links">.*?</nav>', html, re.S)
    assert m, f"[{spec['slug']}] bottom nav not found"
    new_bottom = ('<nav aria-label="関連ページ" class="jump-links"><a href="/study-guides/">学習ガイド一覧</a>'
                  + nav_links +
                  '<a href="/specialty/kyotsu-test/">共通テスト専門対策（科目別の得点設計）</a><a href="/pricing/">料金・プラン</a></nav>')
    html = html[:m.start()] + new_bottom + html[m.end():]

    outdir = ROOT / f"public/study-guides/{spec['slug']}"
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "index.html").write_text(html, encoding="utf-8")
    print(f"written: {outdir / 'index.html'} ({len(html)} chars)")


# ---------- markdown -> HTML ----------
def inline(t):
    t = htmllib.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2">\1</a>', t)
    return t


def md_to_html(md):
    lines = md.split("\n")
    out, i = [], 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("### "):
            out.append(f"<h3>{inline(ln[4:].strip())}</h3>")
            i += 1
            continue
        if ln.startswith("## "):
            out.append(f"<h2>{inline(ln[3:].strip())}</h2>")
            i += 1
            continue
        if ln.startswith("|") and i + 1 < len(lines) and re.match(r'^\|[\s:\-|]+\|$', lines[i + 1].strip()):
            header = [c.strip() for c in ln.strip().strip("|").split("|")]
            rows, j = [], i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                rows.append([c.strip() for c in lines[j].strip().strip("|").split("|")])
                j += 1
            th = "".join(f"<th>{inline(c)}</th>" for c in header)
            trs = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(f'<table class="data-table"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>')
            i = j
            continue
        if re.match(r'^\s*[-・] ', ln):
            items = []
            while i < len(lines) and re.match(r'^\s*[-・] ', lines[i]):
                items.append(f"<li>{inline(re.sub(r'^\\s*[-・] ', '', lines[i]).strip())}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        if re.match(r'^\d+\. ', ln):
            items = []
            while i < len(lines) and re.match(r'^\d+\. ', lines[i]):
                items.append(f"<li>{inline(re.sub(r'^\\d+\\. ', '', lines[i]).strip())}</li>")
                i += 1
            out.append("<ol>" + "".join(items) + "</ol>")
            continue
        # paragraph: gather until blank line or block start
        buf = [ln.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", "|")) \
                and not re.match(r'^\s*[-・] ', lines[i]) and not re.match(r'^\d+\. ', lines[i]):
            buf.append(lines[i].strip())
            i += 1
        out.append(f"<p>{inline(''.join(buf))}</p>")
    return "\n".join(out)


def _field(text, label):
    m = re.search(label + r'(?:（[^）]*）)?[:：]\s*(.+)', text)
    if m:
        return m.group(1).strip()
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        if re.match(r'^#{1,3}\s*' + label, ln.strip()):
            for j in range(i + 1, len(lines)):
                if lines[j].strip():
                    return lines[j].strip()
    raise ValueError(f"field not found: {label}")


def parse_draft(path):
    text = path.read_text(encoding="utf-8")
    title = _field(text, "タイトル案")
    desc = _field(text, "メタ説明文案").replace("（120字以内）", "").strip()
    # body region: after first '---' separator
    parts = text.split("\n---\n", 1)
    rest = parts[1] if len(parts) > 1 else text
    # cut source memo
    rest = re.split(r'\n## 出典メモ', rest)[0]
    rest = re.split(r'\n## 参照', rest)[0]
    # split FAQ
    faq = []
    body_md = rest
    fm = re.search(r'\n## よくある質問\s*\n', rest)
    if fm:
        before = rest[:fm.start()]
        faq_sec = rest[fm.end():]
        # anything after FAQ that is a new ## section (closing etc.) goes back to body
        tail = ""
        tm = re.search(r'\n## (?!出典)', faq_sec)
        if tm:
            tail = faq_sec[tm.start():]
            faq_sec = faq_sec[:tm.start()]
        # pattern A: ### Q headings
        qa = re.findall(r'###\s*Q\d*\.?\s*(.+?)\n+(.*?)(?=\n###\s*Q|\Z)', faq_sec, re.S)
        if not qa:
            # pattern B: **Q...** lines followed by A.
            qa = re.findall(r'\*\*Q\d*\.?\s*(.+?)\*\*\s*\nA\.\s*(.*?)(?=\n\*\*Q|\Z)', faq_sec, re.S)
        for q, a in qa:
            q = re.sub(r'\s+', ' ', q).strip().rstrip('。') + '？' if not re.search(r'[？?]$', q.strip()) else q.strip()
            a = re.sub(r'\s+', ' ', a).strip()
            faq.append((q, a))
        body_md = before + ("\n" + tail if tail else "")
    return title, desc, body_md.strip(), faq


META = {
 "sokei-exam-guide": dict(
   short="早慶受験対策の全体像",
   kw="早慶 対策, 早稲田 慶應 入試方式, 早慶 過去問, 早慶 併願",
   kuroda_h="<h2>早慶対策は、志望学部の方式に合わせて設計する</h2>",
   kuroda_p="<p>早稲田と慶應は、同じ「早慶」でも科目も方式も別物です。黒田塾の無料相談（45分）では、志望学部ごとの方式と現在の成績をもとに、科目ごとの優先順位と過去問の進め方を一緒に整理します。返信は原則24時間以内で、無理な勧誘はしません。</p>",
   related=[("waseda-seikei", "早稲田政治経済学部の対策", "学部別の対策"),
            ("keio-law", "慶應法学部の対策", "学部別の対策"),
            ("march-exam-subjects", "MARCHの受験科目と対策", "併願先の確認")]),
 "march-exam-guide": dict(
   short="MARCH受験対策の全体像",
   kw="MARCH 対策, MARCH 全学部日程, MARCH 共通テスト利用, MARCH 併願",
   kuroda_h="<h2>MARCH対策は、方式の組み合わせで設計する</h2>",
   kuroda_p="<p>MARCHは大学ごとに方式が違い、全学部日程・個別日程・共通テスト利用の組み合わせで合否の確率は大きく変わります。黒田塾の無料相談（45分）では、志望学部と模試の成績をもとに、出願の組み合わせと科目の優先順位を一緒に整理します。返信は原則24時間以内で、無理な勧誘はしません。</p>",
   related=[("march-exam-subjects", "MARCHの受験科目と対策", "科目の確認"),
            ("march-passing-score", "MARCHの合格点の考え方", "目標点の設定"),
            ("march-bunkei-math", "MARCH文系数学の対策", "数学選択の検討")]),
 "seiseimeigaku-exam-guide": dict(
   short="成蹊・成城・明治学院の受験対策",
   kw="成蹊 対策, 成城 対策, 明治学院 対策, 成成明学 入試",
   kuroda_h="<h2>成成明学対策は、3大学の方式の違いから決める</h2>",
   kuroda_p="<p>成蹊・成城・明治学院は、同じ大学群でも科目数も方式も異なります。黒田塾の無料相談（45分）では、志望大学と現在の成績をもとに、受ける方式と科目の優先順位を一緒に整理します。返信は原則24時間以内で、無理な勧誘はしません。</p>",
   related=[("march-exam-subjects", "MARCHの受験科目と対策", "併願先の確認"),
            ("eigo-gaibu-kentei-nyushi", "英語外部検定を使う入試", "英検の活用"),
            ("heiganko-kimekata", "併願校の決め方", "併願設計")]),
 "nittokomasen-exam-guide": dict(
   short="日東駒専の受験対策",
   kw="日東駒専 対策, 日本大学 東洋大学 駒澤 専修 入試, 日東駒専 併願",
   kuroda_h="<h2>日東駒専対策は、方式の多さを使い分ける</h2>",
   kuroda_p="<p>日東駒専は学部数も方式も多く、方式の選び方で対策の負担が大きく変わります。黒田塾の無料相談（45分）では、志望学部と現在の成績をもとに、受ける方式と基礎固めの順序を一緒に整理します。返信は原則24時間以内で、無理な勧誘はしません。</p>",
   related=[("march-exam-subjects", "MARCHの受験科目と対策", "併願先の確認"),
            ("heiganko-kimekata", "併願校の決め方", "併願設計"),
            ("seiseimeigaku-exam-guide", "成蹊・成城・明治学院の受験対策", "併願先の確認")]),
 "kankandoritsu-exam-guide": dict(
   short="関関同立受験対策の全体像",
   kw="関関同立 対策, 関関同立 入試方式, 関関同立 学習計画, 関西 私立大学 受験",
   kuroda_h="<h2>関関同立対策は、4大学の設計の違いから組み立てる</h2>",
   kuroda_p="<p>関関同立は大学ごとに日程も配点も設計が異なり、組み立て方で対策の効率が変わります。黒田塾の無料相談（45分）では、志望大学と現在の成績をもとに、出願の組み合わせと月別の学習計画を一緒に整理します。オンラインのため、関東から関西の大学を目指す場合も同じ進め方です。返信は原則24時間以内で、無理な勧誘はしません。</p>",
   related=[("kankandoritsu-exam-subjects", "関関同立の受験科目", "科目の確認"),
            ("kankandoritsu-eigo", "関関同立の英語対策", "英語の対策"),
            ("kankandoritsu-heigan", "関関同立の併願設計", "併願の組み立て")]),
 "chihou-kokuritsu-exam-guide": dict(
   short="地方国立大学の受験対策",
   kw="地方国立大学 対策, 地方国立 共通テスト 二次 配点, 国立大学 5教科 対策",
   kuroda_h="<h2>地方国立対策は、学部の配点を先に読む</h2>",
   kuroda_p="<p>地方国立大学は、大学名ではなく学部ごとの配点で対策の形が決まります。黒田塾の無料相談（45分）では、志望学部の配点と模試の成績をもとに、共通テストと二次の学習配分を一緒に整理します。返信は原則24時間以内で、無理な勧誘はしません。</p>",
   related=[("hokudai-border", "北海道大学の共通テストボーダー", "旧帝大の目安"),
            ("kyushu-border", "九州大学の共通テストボーダー", "旧帝大の目安"),
            ("tohoku-border", "東北大学の共通テストボーダー", "旧帝大の目安")]),
 "igakubu-exam-guide": dict(
   short="医学部受験対策の総整理",
   kw="医学部 対策, 医学部 国公立 私立 違い, 医学部 共通テスト, 医学部 面接 小論文",
   kuroda_h="<h2>医学部対策は、国公立か私立かで設計が変わる</h2>",
   kuroda_p="<p>医学部は、国公立と私立で科目の負担も費用も大きく異なり、設計を誤ると学習量が破綻します。黒田塾の無料相談（45分）では、志望校の方式と現在の成績をもとに、科目ごとの優先順位と計画の組み立て方を一緒に整理します。返信は原則24時間以内で、無理な勧誘はしません。</p>",
   related=[("igakubu-mensetsu", "医学部の面接対策", "面接の備え"),
            ("igakubu-ashikiri", "医学部の足切りの仕組み", "出願判断"),
            ("nijishiken-math-data-kyuteidai", "二次試験の数学対策", "記述の対策")]),
}

for slug, meta in META.items():
    title, desc, body_md, faq = parse_draft(SRC / f"{slug}.md")
    assert len(faq) == 3, f"{slug}: faq parsed {len(faq)}"
    full_title = title if title.endswith("｜黒田塾") else title + "｜黒田塾"
    body_html = f"<h1>{htmllib.escape(title)}</h1>\n{BYLINE}\n{{TRUST}}\n" + md_to_html(body_md)
    spec = dict(slug=slug, title=full_title, desc=desc, faq=faq, body=body_html, **meta)
    print(f"== {slug}: title={full_title[:40]} body_md={len(body_md)} chars")
    build_article(spec)

# ---------- internal links from existing articles ----------
LINK_SOURCES = {
 "sokei-exam-guide": [("waseda-seikei", "早慶受験対策の全体像｜早稲田と慶應の方式の違いから", "総論"),
                      ("keio-law", "早慶受験対策の全体像｜早稲田と慶應の方式の違いから", "総論")],
 "march-exam-guide": [("march-exam-subjects", "MARCH受験対策の全体像｜5大学の方式と併願設計", "総論"),
                      ("march-passing-score", "MARCH受験対策の全体像｜5大学の方式と併願設計", "総論")],
 "seiseimeigaku-exam-guide": [("heiganko-kimekata", "成蹊・成城・明治学院の受験対策", "大学群の対策")],
 "nittokomasen-exam-guide": [("heiganko-kimekata", "日東駒専の受験対策", "大学群の対策")],
 "kankandoritsu-exam-guide": [("kankandoritsu-exam-subjects", "関関同立受験対策の全体像｜4大学の設計と学習計画", "総論")],
 "chihou-kokuritsu-exam-guide": [("hokudai-border", "地方国立大学の受験対策｜配点の読み方と5教科の設計", "対策の総論")],
 "igakubu-exam-guide": [("igakubu-mensetsu", "医学部受験対策の総整理｜国公立と私立の違いから", "総論")],
}
for new_slug, sources in LINK_SOURCES.items():
    for src_slug, label, theme in sources:
        p = ROOT / f"public/study-guides/{src_slug}/index.html"
        h = p.read_text(encoding="utf-8")
        if f"/study-guides/{new_slug}/" in h:
            print(f"{src_slug}: link to {new_slug} already present, skipped")
            continue
        item = (f'<li><a href="/study-guides/{new_slug}/">{label}</a>'
                f'<span class="r31-theme">（{theme}）</span></li>')
        h2, n = re.subn(r'(<ul class="r31-related-list">)', r'\1' + item, h, count=1)
        assert n == 1, f"r31 list not found in {src_slug}"
        p.write_text(h2, encoding="utf-8")
        print(f"{src_slug}: internal link to {new_slug} added")
print("r251 done")
