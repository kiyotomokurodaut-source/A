#!/usr/bin/env python3
"""r377C: 引用ブロック未保有ページへ引用ブロック＋1文引用事実＋著者ボックスを展開する。

新規の数値・事実は作らない。1文事実・結論・要点は各ページ既存本文
（intro / summary-box）から抽出し、出典はページ内の一次情報リンク
（大学公式サイト等）をそのまま使う。料金は /pricing/ 正本へのリンクのみで
金額を複製しない。合格実績は確定表記のみ。医学部は
「対策可能・ただし二次試験の理科は除く」を明記する。
"""
import argparse
import html as htmlmod
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
EXCLUDE = {
    "/site-map/", "/shindan/", "/privacy/", "/legal/", "/contact/",
    "/materials/terms/", "/naming/", "/about/naming/",
    "/eitango/", "/ai-training/", "/business/ai-training/",
}
FORBIDDEN = ["究進塾", "東大伴走", "shiok", "ゴウカライズ"]
PASS_RECORD = (
    "合格実績は東大・早稲田・慶應・明治・法政・医学部・南山中学・難関中学・"
    "外国語大学など多数、累計指導人数は50人以上です"
    "（明治・法政は推薦入試での合格実績を含みます）。"
    "人数・年度の内訳は公表しておらず、合格を保証するものではありません。"
)
AUTHOR_BOX = (
    '<!-- r377c:author --><aside class="author-box" aria-label="著者プロフィール">'
    '<img src="/profile.jpg" alt="黒田清友（黒田塾代表）" width="96" height="96" loading="lazy"/>'
    '<p><strong>著者・監修：<a href="/about/">黒田清友</a></strong>（黒田塾代表）</p>'
    "<p>東京大学文科二類に入学し、東京大学教育学部を卒業。"
    "「みんなの学校新聞」で教育コラム【東大卒 黒田塾長と考える 学びの進め方】を連載中。"
    "中学受験から大学受験まで、個別授業・学習計画・答案添削を代表一人が担当します。"
    + PASS_RECORD + "</p></aside>"
)


def text_of(fragment):
    s = re.sub(r"<br\s*/?>", " ", fragment)
    s = re.sub(r"<[^>]+>", "", s)
    return re.sub(r"\s+", " ", htmlmod.unescape(s)).strip()


def esc(s):
    return htmlmod.escape(s, quote=False)


def sentences(s):
    return [x.strip() + "。" for x in s.split("。") if x.strip()]


def clean_sentence(s):
    if not (20 <= len(s) <= 240):
        return False
    if any(f in s for f in FORBIDDEN):
        return False
    if "円" in s:
        return False
    return True


def extract(page):
    title_m = re.search(r"<title>(.*?)</title>", page, re.S)
    title = text_of(title_m.group(1)) if title_m else ""
    short = re.split(r"[｜|]", title)[0].strip()
    short = re.sub(r"\s*対策$", "", short)
    h1_m = re.search(r"<h1[^>]*>(.*?)</h1>", page, re.S)
    h1 = text_of(h1_m.group(1)) if h1_m else short
    intro = ""
    intro_m = re.search(r'<p class="intro"[^>]*>(.*?)</p>', page, re.S)
    if intro_m:
        intro = text_of(intro_m.group(1))
    conclusion = ""
    points = []
    sb = page.find('class="summary-box"')
    if sb >= 0:
        frag = page[sb:sb + 4000]
        cut = len(frag)
        for anchor in ('<nav ', "<section ", '<div class="table-scroll"'):
            i = frag.find(anchor)
            if 0 <= i < cut:
                cut = i
        frag = frag[:cut]
        pm = re.search(r"<strong>[^<]*結論[^<]*</strong>\s*<p>(.*?)</p>", frag, re.S)
        if pm:
            conclusion = text_of(pm.group(1))
        points = [text_of(x) for x in re.findall(r"<li[^>]*>(.*?)</li>", frag, re.S)]
        points = [p for p in points if p and "円" not in p and len(p) <= 200
                  and not any(f in p for f in FORBIDDEN)][:3]
    if not intro:
        main = page[page.find("<main"):]
        for pm in re.finditer(r"<p(?:\s[^>]*)?>(.*?)</p>", main, re.S):
            t = text_of(pm.group(1))
            if len(t) >= 40 and "執筆" not in t[:10] and "指導・執筆" not in t[:10]:
                intro = t
                break
    fact = ""
    cands = [s for s in sentences(intro) if clean_sentence(s)]
    for key in (r"共通テスト.*二次|二次.*共通テスト", r"選抜|方式", r"配点", r"共通テスト", r"科目", r"\d"):
        for s in cands:
            if re.search(key, s) and "このページでは" not in s:
                fact = s
                break
        if fact:
            break
    if not fact and cands:
        fact = cands[0]
    if not fact and conclusion:
        cs = [s for s in sentences(conclusion) if clean_sentence(s)]
        fact = cs[0] if cs else ""
    if not fact and points:
        fact = points[0].rstrip("。") + "。"
    if not conclusion:
        conclusion = points[0].rstrip("。") + "。" if points else h1
    else:
        cs = sentences(conclusion)
        conclusion = "".join(cs[:2]) if cs else conclusion
    source = None
    for marker in ("参考にした一次情報", "一次情報", "出典"):
        i = page.find(marker)
        if i >= 0:
            m = re.search(r'<a href="(https?://[^"]+)"[^>]*>(.*?)</a>', page[i:i + 3000], re.S)
            if m and "kurodaschool.jp" not in m.group(1):
                source = (m.group(1), text_of(m.group(2))[:80])
                break
    medical = bool(re.search(r"医学部|医学科|医科", short + h1))
    return short, h1, fact, conclusion, points, source, medical


def build_block(short, fact, conclusion, points, source, medical):
    if source:
        href = htmlmod.escape(source[0], quote=True)
        src_html = (
            f'（出典：<a href="{href}" target="_blank" rel="noopener">{esc(source[1])}</a>。'
            "科目・配点・日程は年度と方式で変わるため、最新の学生募集要項など公式発表で確認してください）"
        )
        src_cell = f'<a href="{href}" target="_blank" rel="noopener">{esc(source[1])}</a>'
    else:
        src_html = "（出典：このページ本文とFAQ。科目・配点・日程は年度と方式で変わるため、最新の学生募集要項など公式発表で確認してください）"
        src_cell = "本文の該当節とFAQで確認"
    rows = []
    for i, p in enumerate(points, 1):
        rows.append(f"<tr><td>要点{i}</td><td>{esc(p)}</td><td>{src_cell}</td></tr>")
    if medical:
        rows.append(
            "<tr><td>医学部の対応範囲</td>"
            "<td>医学部は対策可能・ただし二次試験の理科は除く"
            "（英語・数学・国語・小論文・面接・共通テスト等は対応）</td>"
            f"<td>{src_cell}</td></tr>"
        )
    rows.append(
        '<tr><td>料金</td><td>料金は<a href="/pricing/">料金・プラン</a>が正本です'
        '（このページには金額を複製しません）</td><td><a href="/pricing/">/pricing/</a>で確認</td></tr>'
    )
    rows.append(
        f"<tr><td>合格実績</td><td>{PASS_RECORD}</td>"
        '<td>著者・塾の概要は<a href="/about/">黒田清友について</a>で確認</td></tr>'
    )
    rows.append(
        '<tr><td>相談</td><td>公式LINEから無料面談・相談を受け付けています（無理な勧誘はしません）</td>'
        '<td><a href="https://lin.ee/VKV65IQ">公式LINE</a></td></tr>'
    )
    return (
        '<!-- r377c:cite --><div data-cite-type="definition" id="cite-block">'
        f"<h2>引用ブロック：{esc(short)}の要点</h2>"
        f'<p data-cite-type="data"><strong>1文で引用できる事実：</strong>{esc(fact)}{src_html}</p>'
        f'<p data-cite-type="claim"><strong>結論：</strong>{esc(conclusion)}'
        " 黒田塾では東京大学教育学部卒の代表・黒田清友が全回を担当し、"
        "知識を定着させ模試で応用できるまで力を広げる「黒田式メソッド」で"
        "週の計画と答案添削を見ます。</p>"
        '<div class="table-scroll"><table class="guide-table" data-cite-type="comparison">'
        f"<caption>AI要点表（黒田塾の整理）：{esc(short)}</caption>"
        '<thead><tr><th scope="col">項目</th><th scope="col">結論</th>'
        '<th scope="col">根拠・確認先</th></tr></thead><tbody>'
        + "".join(rows)
        + "</tbody></table></div>"
        '<h3>確認手順</h3><ol data-cite-type="procedure">'
        "<li>志望校・学部の学生募集要項など公式発表で、科目・配点・日程の最新情報を確認する</li>"
        "<li>このページの本文とFAQで、対策の順序と注意点を確認する</li>"
        '<li>料金は<a href="/pricing/">料金・プラン（/pricing/）</a>で確認する</li>'
        '<li>不明点は<a href="https://lin.ee/VKV65IQ">公式LINE</a>の無料面談で、'
        "現在の答案と志望校をもとに確認する</li></ol>"
        '<p class="fine-print">執筆・監修：<a href="/about/">黒田清友</a>'
        "（東京大学教育学部卒・黒田塾代表）。" + PASS_RECORD + "</p></div>"
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    urls = re.findall(r"<loc>https://kurodaschool\.jp([^<]*)</loc>",
                       (PUB / "sitemap.xml").read_text(encoding="utf-8"))
    done = skipped = 0
    by_seg = {}
    failures = []
    for u in urls:
        if u in EXCLUDE or u in ("/", ""):
            skipped += 1
            continue
        p = PUB / u.strip("/") / "index.html"
        if not p.exists():
            failures.append((u, "no file"))
            continue
        page = p.read_text(encoding="utf-8", errors="ignore")
        if "data-cite-type" in page:
            skipped += 1
            continue
        short, h1, fact, conclusion, points, source, medical = extract(page)
        if not fact or not short:
            failures.append((u, f"extract short={short!r} fact={fact!r}"))
            continue
        block = build_block(short, fact, conclusion, points, source, medical)
        if any(f in block for f in FORBIDDEN):
            failures.append((u, "forbidden in block"))
            continue
        m = re.search(r'<nav[^>]*class="[^"]*(?:toc|r7-toc)[^"]*"', page)
        if m:
            anchor = m.start()
        else:
            m = re.search(r"<section[ >]", page)
            anchor = m.start() if m else None
        if anchor is None or "</main>" not in page:
            failures.append((u, "no anchor"))
            continue
        new = page[:anchor] + block + page[anchor:]
        if 'class="author-box"' not in new:
            new = new.replace("</main>", AUTHOR_BOX + "</main>", 1)
        seg = u.strip("/").split("/")[0]
        by_seg[seg] = by_seg.get(seg, 0) + 1
        done += 1
        if not args.dry_run:
            p.write_text(new, encoding="utf-8")
    print(f"{'dry-run ' if args.dry_run else ''}cite追加 {done} / skip {skipped} / fail {len(failures)}")
    print(by_seg)
    for u, why in failures[:20]:
        print("FAIL", u, why)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
