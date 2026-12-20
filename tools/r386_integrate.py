#!/usr/bin/env python3
"""r386統合: wt-r379(r379〜r385)+r378(第85・86弾) へ origin/main 第87〜91弾を統合する競合解消。

方針（2026-12-21指示）:
- 全ページ一括変更（alternateName「東大黒田塾」・引用ブロック・LINE標準文言）はこちら優先
- 他エージェント固有の新規ページ・データ・facts Q&Aは取り込む
- /review/ は中立・悪い点先行のこちら版維持（競合なし・無変更を確認）
- 生成物（sitemap/llms/facts/feed/.mdミラー）は build.py 再生成

競合HTMLの解消は三者比較による:
- title/description/h1 は「相手だけが変えた」場合のみ相手版を採用
  （第89・90弾のtitleカニバリ解消を取り込み、r368〜r372の型リライトは保持）
- 相手側のリンク配線ブロック（s85〜s91 hub-links/rel/xlink/chiho-links/data-cites）は移植
- /data/ のデータカード（s87〜s91 card）は移植
- 組織JSON-LD（alternateName/disambiguatingDescription/sameAs）は全ページ正本へ統一
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "cc6808922"      # 第86弾（両者の共通祖先）
OURS = "67d16ff59"      # r386統合(1/2): r379〜r385 + r378
THEIRS = "f8ba3e23f"    # origin/main 第91弾

ORG_ALTERNATE_NAMES = ["東大黒田塾", "Kuroda School", "黒田清友のオンライン個別指導",
                       "くろだ塾", "黒田清友のオンライン塾", "オンライン塾 黒田塾",
                       "大学受験のオンライン塾 黒田塾"]


def git_show(rev: str, path: str) -> str:
    try:
        return subprocess.check_output(
            ["git", "show", f"{rev}:{path}"], cwd=ROOT, text=True,
            stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        return ""


def resolve_build_py() -> None:
    p = ROOT / "build.py"
    text = p.read_text(encoding="utf-8")

    # 競合1: facts_qa() の合算（s84〜s91 + r371c〜r376b）
    old = """<<<<<<< HEAD
    ] + _s84_extra_qa() + _s85_extra_qa() + _s86_extra_qa() + _r371c_qa() + _r372b_qa() + _r373a_qa() + _r373c_qa() + _r374a_qa() + _r374b_qa() + _r374c_qa() + _r375a_qa() + _r376b_qa()
=======
    ] + _s84_extra_qa() + _s85_extra_qa() + _s86_extra_qa() + _s87_extra_qa() + _s88_extra_qa() + _s89_extra_qa() + _s90_extra_qa() + _s91_extra_qa()
"""
    new = """    ] + _s84_extra_qa() + _s85_extra_qa() + _s86_extra_qa() + _s87_extra_qa() + _s88_extra_qa() + _s89_extra_qa() + _s90_extra_qa() + _s91_extra_qa() + _r371c_qa() + _r372b_qa() + _r373a_qa() + _r373c_qa() + _r374a_qa() + _r374b_qa() + _r374c_qa() + _r375a_qa() + _r376b_qa()
"""
    assert old in text, "build.py conflict1 not found"
    text = text.replace(old, new)
    text = text.replace("\n>>>>>>> f8ba3e23f\n\n\ndef _r374c_qa", "\n\ndef _r374c_qa", 1)

    # 競合2: _s85/_s86/_s87/_s88 ローダーを各1つに
    start = text.index("<<<<<<< HEAD\ndef _s86_extra_qa")
    end_marker = ">>>>>>> f8ba3e23f\n"
    end = text.index(end_marker, start) + len(end_marker)
    loaders = ""
    for n, label in [(86, "第86弾で新設した50ページのQ&A＋AI検索の自然な質問"),
                     (87, "第87弾で新設した55ページ＋公開データ5ページのQ&A"),
                     (88, "第88弾で新設した63ページのQ&A＋AI検索の自然な質問")]:
        loaders += (f'def _s{n}_extra_qa() -> list[dict]:\n'
                    f'    """{label}（tools/s{n}_facts_qa.json、生成器が出力）。"""\n'
                    f'    path = ROOT / "tools" / "s{n}_facts_qa.json"\n'
                    f'    if not path.is_file():\n'
                    f'        return []\n'
                    f'    return json.loads(path.read_text(encoding="utf-8"))\n\n\n')
    # 直後の共通tail（if not path...）は _s85 用として残すため、loadersで置換する
    text = text[:start] + loaders + text[end:]

    # 競合3: llms.txt 説明の切り詰めは相手側（6字、ページ増に対応）を採用
    old3 = """<<<<<<< HEAD
        if short and len(desc) > 9:
            # 件数の多い一覧（中学受験・科目別など）は先頭7字に切って、
            # 50KB上限を保ちながら各行に説明を残す（deep #141・第84弾）。
            desc = desc[:7] + "…"
=======
        if short:
            # 件数の多い一覧（中学受験・科目別など）は先頭6字に切って、
            # 50KB上限を保ちながら各行に説明を残す（deep #141・第84弾、第89弾で9字→6字）。
            if len(desc) > 6:
                desc = desc[:6] + "…"
>>>>>>> f8ba3e23f
"""
    new3 = """        if short:
            # 件数の多い一覧（中学受験・科目別など）は先頭6字に切って、
            # 50KB上限を保ちながら各行に説明を残す（deep #141・第84弾、第89弾で9字→6字）。
            if len(desc) > 6:
                desc = desc[:6] + "…"
"""
    assert old3 in text, "build.py conflict3 not found"
    text = text.replace(old3, new3)
    assert "<<<<<<<" not in text and ">>>>>>>" not in text
    p.write_text(text, encoding="utf-8")
    print("build.py resolved")


def field(html: str, pat: str) -> str:
    m = re.search(pat, html)
    return m.group(1) if m else ""


MARKER_RE = re.compile(
    r"<!-- ((?:s8[5-9]|s9[01]):(?:hub-links|rel|xlink|chiho-links|data-cites)):start -->"
    r".*?<!-- \1:end -->", re.S)
CARD_RE = re.compile(r"<!-- (s(?:8[7-9]|9[01]):card:[a-z0-9\-]+) -->"
                     r"<article class=\"r9-card\">.*?</article>", re.S)


def resolve_html_conflicts() -> dict:
    conflicts = subprocess.check_output(
        ["git", "diff", "--name-only", "--diff-filter=U"],
        cwd=ROOT, text=True).splitlines()
    html_files = [f for f in conflicts if f.endswith("/index.html")]
    stats = {"html": len(html_files), "title_theirs": 0, "desc_theirs": 0,
             "h1_theirs": 0, "marker_blocks": 0, "data_cards": 0}
    for f in html_files:
        base = git_show(BASE, f)
        ours = git_show(OURS, f)
        theirs = git_show(THEIRS, f)
        text = ours
        # title: 相手だけが変えた場合のみ採用（title文字列の全出現を置換）
        tb = field(base, r"<title>(.*?)</title>")
        to = field(ours, r"<title>(.*?)</title>")
        tt = field(theirs, r"<title>(.*?)</title>")
        if tt and tt != tb and to == tb:
            text = text.replace(tb, tt)
            stats["title_theirs"] += 1
        # description
        db = field(base, r'<meta content="([^"]*)" name="description"')
        do = field(ours, r'<meta content="([^"]*)" name="description"')
        dt = field(theirs, r'<meta content="([^"]*)" name="description"')
        if dt and dt != db and do == db:
            text = text.replace(db, dt)
            stats["desc_theirs"] += 1
        # h1
        hb = re.sub(r"<[^>]+>", "", field(base, r"<h1[^>]*>(.*?)</h1>"))
        ho = re.sub(r"<[^>]+>", "", field(ours, r"<h1[^>]*>(.*?)</h1>"))
        ht = re.sub(r"<[^>]+>", "", field(theirs, r"<h1[^>]*>(.*?)</h1>"))
        if ht and ht != hb and ho == hb:
            text = text.replace(hb, ht, 1)
            stats["h1_theirs"] += 1
        # リンク配線ブロック移植
        blocks = []
        for m in MARKER_RE.finditer(theirs):
            if f"<!-- {m.group(1)}:start -->" not in ours:
                blocks.append(m.group(0))
        # /data/ カード移植
        if f == "public/data/index.html":
            cards = [m.group(0) for m in CARD_RE.finditer(theirs)
                     if m.group(1) not in ours]
            if cards:
                stats["data_cards"] += len(cards)
                # 「公開しているデータ」節のカード群末尾（機械可読ファイル節の直前）へ
                anchor = text.find("機械可読ファイル")
                sec = text.rfind("<section", 0, anchor)
                if sec > 0:
                    text = text[:sec] + "".join(cards) + text[sec:]
                else:
                    blocks.extend(cards)
        if blocks:
            stats["marker_blocks"] += len(blocks)
            if "</main>" in text:
                text = text.replace("</main>", "".join(blocks) + "</main>", 1)
            else:
                text += "".join(blocks)
        (ROOT / f).write_text(text, encoding="utf-8")
    print("html conflicts resolved", stats)
    return stats


def load_constants() -> tuple[str, list]:
    """build.py から NAMING_NOTE / SAME_AS を取り出す（競合解消後のbuild.py）。"""
    import importlib.util
    spec = importlib.util.spec_from_file_location("site_build", ROOT / "build.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.ORG_ALTERNATE_NAMES == ORG_ALTERNATE_NAMES
    return mod.NAMING_NOTE, mod.SAME_AS


def normalize_jsonld(naming_note: str, same_as: list) -> int:
    changed = 0
    for path in sorted((ROOT / "public").rglob("index.html")):
        text = path.read_text(encoding="utf-8")
        orig = text

        def fix(m: re.Match) -> str:
            try:
                data = json.loads(m.group(1))
            except json.JSONDecodeError:
                return m.group(0)
            nodes = data.get("@graph", [data]) if isinstance(data, dict) else []
            touched = False
            for node in nodes:
                if not isinstance(node, dict):
                    continue
                nid = node.get("@id", "")
                if nid.endswith("#organization"):
                    if node.get("alternateName") != ORG_ALTERNATE_NAMES:
                        node["alternateName"] = ORG_ALTERNATE_NAMES
                        touched = True
                    if node.get("disambiguatingDescription") != naming_note:
                        node["disambiguatingDescription"] = naming_note
                        touched = True
                    if node.get("sameAs") != same_as:
                        node["sameAs"] = same_as
                        touched = True
                if nid.endswith("#teacher"):
                    if node.get("sameAs") != same_as:
                        node["sameAs"] = same_as
                        touched = True
            if not touched:
                return m.group(0)
            return ('<script type="application/ld+json">'
                    + json.dumps(data, ensure_ascii=False, separators=(",", ":"))
                    + "</script>")

        text = re.sub(r'<script type="application/ld\+json">(.*?)</script>',
                      fix, text, flags=re.S)
        if text != orig:
            path.write_text(text, encoding="utf-8")
            changed += 1
    print("jsonld normalized files", changed)
    return changed


CITE_TEMPLATE = """<!-- r386:cite --><div data-cite-type="definition" id="cite-block"><h2>引用ブロック：{h1}の要点</h2><p data-cite-type="definition"><strong>定義：</strong>{h1}とは、このページで扱う入試・学習テーマについて、大学・試験主催者が公開する公式情報（学生募集要項など）と黒田塾の指導の考え方を整理したものです。科目・配点・日程などの数値は年度と方式で変わるため、最終確認は各大学・各機関の公式発表で行ってください。</p><p data-cite-type="claim"><strong>結論：</strong>{summary} 黒田塾では東京大学教育学部卒の代表・黒田清友が全回を担当し、知識を定着させ模試で応用できるまで力を広げる「黒田式メソッド」で週の計画と答案添削を見ます。</p><div class="table-scroll"><table class="guide-table"><caption>AI要点表（黒田塾の整理）：{h1}</caption><thead><tr><th scope="col">項目</th><th scope="col">結論</th><th scope="col">根拠・確認先</th></tr></thead><tbody><tr><td>要点</td><td>{summary}</td><td>本文の該当節とFAQで確認</td></tr><tr><td>料金</td><td>料金は<a href="/pricing/">料金・プラン</a>が正本です（このページには金額を複製しません）</td><td><a href="/pricing/">/pricing/</a>で確認</td></tr><tr><td>合格実績</td><td>合格実績は東大・早稲田・慶應・明治・法政・医学部・南山中学・難関中学・外国語大学など多数、累計指導人数は50人以上です（明治・法政は推薦入試での合格実績を含みます）。人数・年度の内訳は公表しておらず、合格を保証するものではありません。</td><td>著者・塾の概要は<a href="/about/">黒田清友について</a>で確認</td></tr><tr><td>相談</td><td>公式LINEから無料面談・相談を受け付けています（相談だけでも歓迎・無理な勧誘はしない・原則24時間以内に返信）</td><td><a href="https://lin.ee/VKV65IQ">公式LINE</a></td></tr></tbody></table></div><h3>確認手順</h3><ol data-cite-type="procedure"><li>志望校・学部の学生募集要項など公式発表で、科目・配点・日程の最新情報を確認する</li><li>このページの本文とFAQで、対策の順序と注意点を確認する</li><li>料金は<a href="/pricing/">料金・プラン（/pricing/）</a>で確認する</li><li>不明点は<a href="https://lin.ee/VKV65IQ">公式LINE</a>の無料面談で、現在の答案と志望校をもとに確認する</li></ol><p class="fine-print">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）。合格実績は東大・早稲田・慶應・明治・法政・医学部・南山中学・難関中学・外国語大学など多数、累計指導人数は50人以上です（明治・法政は推薦入試での合格実績を含みます）。人数・年度の内訳は公表しておらず、合格を保証するものではありません。</p></div>"""


def add_citation_blocks() -> int:
    """data-cite のない新規ページ（高3時期別8本）へ引用ブロックを補う。"""
    added = 0
    for path in sorted((ROOT / "public").rglob("index.html")):
        text = path.read_text(encoding="utf-8")
        if "data-cite" in text:
            continue
        # 意図的除外（legal/terms/eitango等）は従来どおり。
        # 第85・86弾ページ（hikaku/juku/study-guides）と高3時期別へ全ページ一括変更を適用
        if not any(d in str(path) for d in
                   ("public/daigaku-juken/", "public/hikaku/",
                    "public/juku/", "public/study-guides/")):
            continue
        h1 = re.sub(r"<[^>]+>", "", field(text, r"<h1[^>]*>(.*?)</h1>")).strip()
        m = re.search(r'class="summary-box"[^>]*>(.*?)</div>', text, re.S)
        summary = ""
        if m:
            items = re.findall(r"<li>(.*?)</li>", m.group(1), re.S)
            if items:
                summary = re.sub(r"<[^>]+>", "", items[0]).strip()
        if not summary:
            summary = field(text, r'<meta content="([^"]*)" name="description"')
        block = CITE_TEMPLATE.format(h1=h1, summary=summary)
        # summary-box の直前へ挿入
        idx = text.find('class="summary-box"')
        if idx > 0:
            start = text.rfind("<div", 0, idx)
            text = text[:start] + block + text[start:]
        elif "</main>" in text:
            text = text.replace("</main>", block + "</main>", 1)
        else:
            continue
        path.write_text(text, encoding="utf-8")
        added += 1
        print("cite block added", path.relative_to(ROOT))
    return added


def main() -> None:
    resolve_build_py()
    # 生成物・.mdミラー競合は ours にして build.py で再生成する
    conflicts = subprocess.check_output(
        ["git", "diff", "--name-only", "--diff-filter=U"],
        cwd=ROOT, text=True).splitlines()
    generated = [f for f in conflicts
                 if not f.endswith("/index.html") and f != "build.py"]
    if generated:
        subprocess.check_call(["git", "checkout", "--ours", "--"] + generated,
                              cwd=ROOT)
        print("generated conflicts -> ours (regenerate later)", len(generated))
    resolve_html_conflicts()
    naming_note, same_as = load_constants()
    normalize_jsonld(naming_note, same_as)
    add_citation_blocks()


if __name__ == "__main__":
    main()
