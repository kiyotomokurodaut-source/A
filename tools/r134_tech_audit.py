#!/usr/bin/env python3
"""r134: 技術SEO監査（2026-12-06）に基づく改修。

1. index.html 付きURLの強制301正規化（_redirects）
2. robots.txt の Disallow: /contact/? を生成元（build.py）から除去
3. /business/ai-training/ → /ai-training/、apple-touch-icon-precomposed の301
   （",description" 不正URLはリポジトリ内を走査して原因の有無を報告）
4. カニバリゼーション解消（MARCH塾/対策の分離、慶應推薦ペアの分離、
   推薦ペア14組のタイトル分離、大学別「塾」リンクの付け替え）
5. 無料相談・無料面談・受験戦略診断の所要時間表記を45分に統一
   （有料プランの面談30分・スポット相談60分・体験授業は変更しない）

冪等：再実行しても追加変更は発生しない。
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"

log = []


def note(msg):
    log.append(msg)
    print(msg)


def sub_in_file(path: Path, old: str, new: str, min_count=1, label=""):
    text = path.read_text(encoding="utf-8")
    n = text.count(old)
    if n == 0:
        if new in text:
            return 0  # 適用済み（冪等）
        raise SystemExit(f"[r134] NOT FOUND in {path.relative_to(ROOT)}: {label or old[:60]!r}")
    if n < min_count:
        raise SystemExit(f"[r134] count {n} < {min_count} in {path}: {label or old[:60]!r}")
    path.write_text(text.replace(old, new), encoding="utf-8")
    return n


def title_of(html: str) -> str:
    m = re.search(r"<title>([^<]*)</title>", html)
    if not m:
        raise SystemExit("[r134] <title> not found")
    return m.group(1)


def swap_title(path: Path, new_title: str):
    """ページ内の旧タイトル文字列の全出現（title/og/twitter/JSON-LD等）を差し替える。"""
    html = path.read_text(encoding="utf-8")
    old_title = title_of(html)
    if old_title == new_title:
        return 0
    if not (12 <= len(new_title) <= 40):
        raise SystemExit(f"[r134] title length {len(new_title)} out of range: {new_title}")
    n = html.count(old_title)
    path.write_text(html.replace(old_title, new_title), encoding="utf-8")
    return n


# ---------------------------------------------------------------- 1 & 3: _redirects
def part_redirects():
    p = PUBLIC / "_redirects"
    text = p.read_text(encoding="utf-8")
    if "r134" in text:
        note("1/3. _redirects: already applied, skip")
        return
    block = """
# index.html 付きURLの正規化（r134・技術監査P1）。強制301でディレクトリURLへ寄せる。
/index.html                    /                        301!
/:a/index.html                 /:a/                     301!
/:a/:b/index.html              /:a/:b/                  301!
/:a/:b/:c/index.html           /:a/:b/:c/               301!

# 旧URL・旧アイコン名（r134・技術監査P2）
/business/ai-training/         /ai-training/            301
/business/ai-training          /ai-training/            301
/apple-touch-icon-precomposed.png  /apple-touch-icon.png  301
"""
    p.write_text(text.rstrip("\n") + "\n" + block, encoding="utf-8")
    note("1/3. _redirects: index.html強制301（深さ0〜3）＋ /business/ai-training/ ＋ apple-touch-icon-precomposed の301を追加")


# ---------------------------------------------------------------- 2: robots
def part_robots():
    # 生成元 build.py から除去
    bp = ROOT / "build.py"
    src = bp.read_text(encoding="utf-8")
    line = '        "Disallow: /contact/?",\n'
    if line in src:
        bp.write_text(src.replace(line, ""), encoding="utf-8")
        note("2. build.py write_robots から Disallow: /contact/? を除去")
    else:
        note("2. build.py: /contact/? 行なし（適用済み）")
    # 生成済み robots.txt も同期（build 実行で再生成されるが、単体でも整合させる）
    rp = PUBLIC / "robots.txt"
    rt = rp.read_text(encoding="utf-8")
    if "Disallow: /contact/?\n" in rt:
        rp.write_text(rt.replace("Disallow: /contact/?\n", ""), encoding="utf-8")
        note("2. public/robots.txt から Disallow: /contact/? を除去")
    # 他の Disallow が残っていることを確認
    rt2 = rp.read_text(encoding="utf-8")
    for keep in ("Disallow: /*?*print=", "Disallow: /*?*plan=", "Disallow: /*?*sheet="):
        assert keep in rt2, f"[r134] robots lost {keep}"
    note("2. robots.txt: 残りの Disallow（print/plan/sheet）は保持を確認")


# ---------------------------------------------------------------- 3: ",description" 走査
def part_comma_description():
    hits = []
    for f in ROOT.rglob("*"):
        if ".git" in f.parts or f.is_dir():
            continue
        if f == Path(__file__).resolve():
            continue  # スクリプト自身（文字列リテラルを含む）を除外
        if f.suffix not in (".html", ".md", ".txt", ".json", ".xml", ".py", ".js"):
            continue
        try:
            t = f.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        if ",description" in t:
            hits.append(str(f.relative_to(ROOT)))
    if hits:
        note(f"3. ',description' 生成箇所を検出: {hits}")
    else:
        note("3. ',description' はリポジトリ内に生成箇所なし（外部起因）")
    for slug in ("parents-koekake", "otona-eigo-manabinaoshi"):
        pg = PUBLIC / "study-guides" / slug / "index.html"
        note(f"3. /study-guides/{slug}/ 実在: {pg.is_file()}")


# ---------------------------------------------------------------- 4a: MARCH
def part_march():
    p = PUBLIC / "specialty" / "march" / "index.html"
    total = 0
    # meta description（head 3か所）: 塾訴求 → 対策訴求
    total += sub_in_file(p, "MARCHの塾なら黒田塾。", "MARCH専門対策。", 3, "march desc")
    # JSON-LD description（WebPage / Service の2か所）
    total += sub_in_file(p, "MARCH対策の塾なら黒田塾。", "MARCH専門対策。", 2, "march jsonld desc")
    # 要点ボックスの塾選びバレット
    total += sub_in_file(
        p,
        "MARCHの塾選びは、併願する5大学を一つの計画で配分できるかで決まる",
        "MARCH対策は、併願する5大学を一つの計画で配分できるかで決まる",
        1, "march summary bullet")
    # r83 結論節: 塾選びの結論 → 対策の結論
    total += sub_in_file(
        p,
        "MARCH受験の塾選びの結論：併願5大学を一つの計画で配分できるかで選ぶ",
        "MARCH受験の対策の結論：併願5大学を一つの計画で配分する",
        1, "march r83 h2")
    total += sub_in_file(
        p,
        "結論として、MARCH受験の塾は、明治・青山学院・立教・中央・法政の併願5大学を、第一志望を軸に一つの計画へ配分できるかで選ぶのが要点です。",
        "結論として、MARCH受験の対策は、明治・青山学院・立教・中央・法政の併願5大学を、第一志望を軸に一つの計画へ配分できるかが要点です。",
        1, "march r83 p1")
    # juku-choice 節: 全文を短い概要＋march-jukuへの集約案内に置換
    html = p.read_text(encoding="utf-8")
    pat = re.compile(r'<section id="juku-choice">.*?</section>', re.S)
    m = pat.search(html)
    if not m:
        raise SystemExit("[r134] juku-choice section not found")
    if "MARCH塾のページに集約しています" not in m.group(0):
        new_sec = (
            '<section id="juku-choice"><h2>MARCHの塾選びの確認点は、MARCH塾のページに集約しています</h2>'
            "<p>塾選びでは、学部・方式の確定を一緒にできるか、標準問題の取りこぼしを答案から分類できるか、"
            "併願全体の計画を1つにまとめられるか、の3点が確認点です。詳しい比べ方と費用・始める時期は"
            '<a href="/specialty/march-juku/">MARCH塾</a>に集約しています。'
            "このページでは、5大学の出題傾向と対策に絞ります。</p></section>"
        )
        p.write_text(html[:m.start()] + new_sec + html[m.end():], encoding="utf-8")
        total += 1
    # r73 節: 冒頭2段落（塾の選び方）を短い集約案内に置換し、大学別リンクの段落は残す
    html = p.read_text(encoding="utf-8")
    pat = re.compile(
        r'<section id="r73-march-erabikata">.*?(?=<p>黒田塾は代表1人が最初から最後まで担当し)', re.S)
    m = pat.search(html)
    if not m:
        raise SystemExit("[r134] r73 section head not found")
    if "のページに集約しています" not in m.group(0):
        new_head = (
            '<section id="r73-march-erabikata"><h2>MARCH対策で塾を使う場合の選び方</h2>'
            "<p>MARCH対策を塾に頼む場合の選び方（担当の一貫性、過去問の添削で大学ごとの形式に合わせた"
            "直し方まで示されるか、料金と指導形態が事前に明示されているか）は、"
            '<a href="/specialty/march-juku/">MARCH塾</a>のページに集約しています。'
            "このページでは、5大学の出題傾向と対策に絞ります。</p>"
        )
        p.write_text(html[:m.start()] + new_head + html[m.end():], encoding="utf-8")
        total += 1
    note(f"4a. /specialty/march/: 説明文・要点・結論節を対策意図へ、塾選び2節を集約案内へ置換（置換 {total} 件）")


# ---------------------------------------------------------------- 4b: 慶應推薦ペア
def part_keio():
    # 対策塾側
    p = PUBLIC / "specialty" / "keio-suisen" / "index.html"
    n = swap_title(p, "慶應の推薦・総合型対策塾｜FIT・AOの書類・面接対策｜黒田塾")
    sub_in_file(p, "慶應の推薦・総合型対策は、学部ごとの方式の個性から入る",
                "慶應の推薦・総合型対策塾は、学部ごとの方式の個性から入る", 1, "keio-suisen h1")
    sub_in_file(p, "方式の確認手順と書類・論述・面接の準備を整理した個別指導の案内です。",
                "黒田塾は、方式に合わせた書類・論述・面接対策を代表が一人で担当する個別指導です。", 1, "keio-suisen desc")
    html = p.read_text(encoding="utf-8")
    if "/suisen/keio/" not in html:
        note_html = ('<p class="s63-route">出願条件や入試方式そのものの解説は、'
                     '<a href="/suisen/keio/">慶應義塾大学の推薦・総合型選抜（入試解説）</a>に分けています。'
                     "このページは、書類・論述・面接の対策を個別指導で進める案内です。</p>")
        anchor = '<section id="faq">'
        assert anchor in html, "[r134] keio-suisen faq anchor missing"
        p.write_text(html.replace(anchor, note_html + anchor, 1), encoding="utf-8")
    note(f"4b. /specialty/keio-suisen/: タイトル差替 {n} か所＋H1・説明文・入試解説への相互リンク")
    # 入試解説側
    p = PUBLIC / "suisen" / "keio" / "index.html"
    n = swap_title(p, "慶應義塾大学の推薦・総合型選抜｜出願条件と入試方式の解説｜黒田塾")
    sub_in_file(p, "慶應義塾大学の推薦・総合型対策は、学部ごとに別の入試として組み立てる",
                "慶應義塾大学の推薦・総合型選抜は、学部ごとに別の入試として組み立てる", 1, "suisen keio h1")
    sub_in_file(p, "学部ごとの選考と出願時期、書類と面接の準備順を整理します。",
                "学部ごとの出願条件・選考・出願時期を整理した入試解説です。", 1, "suisen keio desc")
    html = p.read_text(encoding="utf-8")
    if "/specialty/keio-suisen/" not in html:
        note_html = ('<p class="s63-route">このページは出願条件と入試方式の解説です。'
                     "書類・論述・面接の対策を塾に頼む場合は、"
                     '<a href="/specialty/keio-suisen/">慶應の推薦・総合型対策塾</a>にまとめています。</p>')
        anchor = '<section id="faq">'
        assert anchor in html, "[r134] suisen/keio faq anchor missing"
        p.write_text(html.replace(anchor, note_html + anchor, 1), encoding="utf-8")
    note(f"4b. /suisen/keio/: タイトル差替 {n} か所＋H1・説明文・対策塾への相互リンク")


# ---------------------------------------------------------------- 4c: 推薦ペア（タイトル分離）
SUISEN_UNIVS = [
    "aoyama-gakuin", "chuo", "doshisha", "hosei", "kansai", "kwansei-gakuin",
    "meiji", "rikkyo", "ritsumeikan", "sophia", "tokyo-rika", "tsukuba", "waseda",
]


def part_suisen_pairs():
    done = []
    for u in SUISEN_UNIVS:
        # 塾側: 「推薦・総合型対策｜」→「推薦・総合型対策塾｜」
        p = PUBLIC / "specialty" / f"{u}-suisen" / "index.html"
        html = p.read_text(encoding="utf-8")
        old = title_of(html)
        if u == "kansai":
            new = "関西大学AO・推薦の対策塾｜学部別の書類・面接対策｜黒田塾"
        else:
            new = old.replace("推薦・総合型対策｜", "推薦・総合型対策塾｜", 1)
        if new != old:
            swap_title(p, new)
            done.append(f"塾:{u}")
        # 解説側: 「推薦・総合型対策｜」→「推薦・総合型選抜｜」
        p = PUBLIC / "suisen" / u / "index.html"
        html = p.read_text(encoding="utf-8")
        old = title_of(html)
        new = old.replace("推薦・総合型対策｜", "推薦・総合型選抜｜", 1)
        if new != old:
            swap_title(p, new)
            done.append(f"解説:{u}")
    note(f"4c. 推薦ペアのタイトル分離: {len(done)} ページ（{', '.join(done)}）")


# ---------------------------------------------------------------- 4d: 内部リンク付け替え
def part_internal_links():
    univ_pages = {
        "meiji": "明治大学", "rikkyo": "立教大学", "aoyama-gakuin": "青山学院大学",
        "chuo": "中央大学", "hosei": "法政大学",
    }
    total = 0
    # 各大学ページ末尾の r86 案内: アンカー「X大学の塾」→ march-juku への大学別意図の信号を弱め、
    # MARCH塾（大学群）の選び方へのリンクとして組み直す
    for slug, uname in univ_pages.items():
        p = PUBLIC / "specialty" / slug / "index.html"
        if not p.is_file():
            continue
        old = f'<a href="/specialty/march-juku/#{slug}-juku">{uname}の塾</a>'
        new = f'<a href="/specialty/march-juku/#{slug}-juku">MARCH塾の大学別の選び方</a>'
        html = p.read_text(encoding="utf-8")
        if old in html:
            p.write_text(html.replace(old, new), encoding="utf-8")
            total += 1
    # r73 節へのリンク（選び方の中身は march-juku へ集約）→ march-juku へ付け替え
    old_link = '<a href="/specialty/march/#r73-march-erabikata">MARCH対策ページの選び方の節</a>'
    new_link = '<a href="/specialty/march-juku/">MARCH塾の選び方の節</a>'
    for f in PUBLIC.rglob("index.html"):
        html = f.read_text(encoding="utf-8")
        if old_link in html:
            f.write_text(html.replace(old_link, new_link), encoding="utf-8")
            total += 1
    note(f"4d. 内部リンク付け替え: {total} 件（大学別「塾」アンカー組み直し＋r73節リンクの march-juku 化）")


# ---------------------------------------------------------------- 5: 無料相談 45分統一
FREE_PATTERNS = [
    ("無料相談（30分", "無料相談（45分"),
    ("30分の無料相談", "45分の無料相談"),
    ("無料・30分／オンライン", "無料・45分／オンライン"),
    ("30分の無料「受験戦略診断」", "45分の無料「受験戦略診断」"),
    ("約30分の無料面談", "約45分の無料面談"),
    ("30分の無料面談", "45分の無料面談"),
    ("受験戦略診断（30分", "受験戦略診断（45分"),
    ("受験戦略診断｜30分で", "受験戦略診断｜45分で"),
    ("30分で現在地・科目配分", "45分で現在地・科目配分"),
]
FREE_REGEX = [
    (re.compile(r"30分で、(志望校の方式|使える時間|英語・数学・小論文の配分|答案と週の予定|通話が苦手)"),
     r"45分で、\1"),
]


def part_free_minutes():
    grand = 0
    files_changed = 0
    for f in sorted(PUBLIC.rglob("index.html")):
        html = f.read_text(encoding="utf-8")
        orig = html
        for old, new in FREE_PATTERNS:
            c = html.count(old)
            if c:
                html = html.replace(old, new)
                grand += c
        for rx, rep in FREE_REGEX:
            html, c = rx.subn(rep, html)
            grand += c
        if html != orig:
            f.write_text(html, encoding="utf-8")
            files_changed += 1
    note(f"5. 無料相談・無料面談・受験戦略診断の30分→45分: {grand} か所 / {files_changed} ファイル")


def part_buildpy_facts():
    """build.py 内の facts/llms 生成用FAQ定数にも旧表記があるため生成元を直す。"""
    bp = ROOT / "build.py"
    src = bp.read_text(encoding="utf-8")
    old = "30分の無料相談（オンライン。通話が苦手な場合はテキストのみでも可）があります。"
    new = "45分の無料相談（オンライン。通話が苦手な場合はテキストのみでも可）があります。"
    if old in src:
        bp.write_text(src.replace(old, new), encoding="utf-8")
        note("5b. build.py のFAQ定数（facts/llms生成元）の30分→45分を修正")
    else:
        note("5b. build.py FAQ定数: 適用済み")


def main():
    part_redirects()
    part_robots()
    part_comma_description()
    part_march()
    part_keio()
    part_suisen_pairs()
    part_internal_links()
    part_free_minutes()
    part_buildpy_facts()
    note("r134 done")


if __name__ == "__main__":
    main()
