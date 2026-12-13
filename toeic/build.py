#!/usr/bin/env python3
"""神単TOEIC：src/*.txt を検査して words.json を作り、index.html を組み立てる。

アプリ本体は ../eitango/index.html（神単3000）と共通。ここでは文言・ステージ・
保存先の名前だけを差し替える。差し替え元が見つからないときは止まるので、
神単3000 側の画面を変えたらこのスクリプトも合わせて直す。
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent
TEMPLATE = ROOT.parent / "eitango" / "index.html"
sys.path.insert(0, str(TEMPLATE.parent))
from build import compile_words, write_words, publish  # noqa: E402

NAME = "神単TOEIC"
TITLE = "神単TOEIC｜800点から満点へ、コアイメージで覚えるTOEIC英単語"
DESC = ("TOEIC 800点から990点を目指す人の英単語アプリ。単語を聞いて四択で答え、コアイメージから広がる意味と"
        "ビジネス例文で覚える。頻出ビジネス語、TOEIC特有の多義語、満点を阻む難語・熟語まで4ステージ。無料・登録不要。")
OG_DESC = "聞いて、選んで、核から覚える。TOEIC 800点から満点までの英単語を、コアイメージとビジネス例文で。無料・登録不要。"
URL = "https://kurodaschool.jp/toeic/"

HEAD = f"""<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="website">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="黒田塾（大学受験・オンライン）">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{OG_DESC}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="神単TOEIC：聞いて、選んで、核から覚えるTOEIC英単語アプリ">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{OG_DESC}">
<meta name="twitter:image" content="{URL}og.png">
<meta name="theme-color" content="#0b4f8a">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="{NAME}">
<meta name="claude:search" content="TOEIC 800点から満点を目指す英単語アプリ。英単語が読み上げられ、日本語の意味を四択で答えると、正誤の後にコアイメージ、そこから広がる意味、タップで発音されるビジネス例文が出る。頻出ビジネス語、TOEIC特有の多義語、990点向けの難語・熟語を4ステージで、忘れかけた頃に出し直す復習機能で覚える単語帳。">
"""

STAGES = """const STAGES = [
  {n:1, t:'Stage 1 800点', d:'ビジネス頻出語を取りこぼさない'},
  {n:2, t:'Stage 2 900点', d:'Part 7の長文で差がつく語'},
  {n:3, t:'Stage 3 多義語', d:'TOEIC特有の意味で狙われる語'},
  {n:4, t:'Stage 4 990点', d:'満点を阻む難語・熟語'}
];"""

DEMO = """<div class="demo" aria-hidden="true">
        <span class="tag">名詞・動詞</span>
        <div class="w">issue</div>
        <div class="core">中から外へ出ていくもの</div>
        <ul class="tree"><li>問題・論点</li><li>（雑誌などの）号</li><li>〜を発行する</li><li>〜を支給する</li></ul>
      </div>"""


def sub_once(s, pattern, repl, flags=re.S):
    out, n = re.subn(pattern, lambda m: repl, s, count=1, flags=flags)
    if n != 1:
        sys.exit(f"テンプレートに見つからない: {pattern[:50]}")
    return out


def render(total):
    s = TEMPLATE.read_text(encoding="utf-8")
    s = sub_once(s, r"<title>.*?<meta name=\"claude:search\"[^>]*>\n", HEAD)
    s = sub_once(s, r"<h1>.*?</h1>", f"<h1>{NAME}<small>800点から満点へのTOEIC英単語</small></h1>")
    s = sub_once(s, r"<p>単語が読み上げられたら.*?</p>",
                 "<p>単語が読み上げられたら意味を4つから選ぶ。答えの後に「コアイメージ」と、そこから広がる意味、"
                 f"ビジネス例文が出ます。800点から満点まで、4ステージ<span id=\"total\">{total}</span>語。</p>")
    s = sub_once(s, r"<div class=\"demo\" aria-hidden=\"true\">.*?</ul>\s*</div>", DEMO)
    s = sub_once(s, r"const STAGES = \[.*?\];", STAGES)
    if s.count("'kami3000.'") != 2:
        sys.exit("保存キーの置き換え先が2か所ではない")
    s = s.replace("'kami3000.'", "'toeic990.'")
    if "kami3000" in s or "早慶" in s or "共通テスト" in s:
        sys.exit("神単3000の文言が残っている")
    (ROOT / "index.html").write_text(s, encoding="utf-8")


if __name__ == "__main__":
    rows = compile_words(ROOT)
    write_words(ROOT, rows)
    render(len(rows))
    publish(ROOT, "toeic", [("index.html", "index.html"), ("words.json", "words.json"), ("promo/og.png", "og.png")])
