#!/usr/bin/env python3
"""s83: P4-03 実測で不足した内部リンクの追加。

- ハブ /online-juku/ の被リンクが 3（閾値15未満・不合格）だったため、
  文脈の合う13ページから、それぞれの場所に合った文・アンカーで追加する
  （全ページ同一ブロックの貼り付けはしない）。
- 比較ページ /hikaku/erabikata-daigaku/ の被リンクが 2（記事ページ閾値3に
  対し警告）だったため、/online-tutoring/ の関連ページから1本追加する。
"""
import re, pathlib

PUB = pathlib.Path(__file__).resolve().parent.parent / "public"

def sub_once(s, old, new, label):
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"NG {label}: 置換対象が {n} 件（1件のはず）")
    return s.replace(old, new)

EDITS = [
    ("index.html",
     '<nav class="guide-links" aria-label="大学群別の対策塾"><a href="/online-juku/todai/">',
     '<nav class="guide-links" aria-label="大学群別の対策塾"><a href="/online-juku/">オンライン塾（大学群別の入口）<span aria-hidden="true">↗</span></a><a href="/online-juku/todai/">',
     "top: 大学群別ナビの先頭にハブ"),
    ("online-tutoring/index.html",
     '<nav aria-label="関連ページ" class="r15-related"><a href="/study-guides/online-tutoring-vs-agency/">個人契約と会社経由の違い</a>',
     '<nav aria-label="関連ページ" class="r15-related"><a href="/online-juku/">オンライン塾（東大・早慶・MARCH）</a><a href="/hikaku/erabikata-daigaku/">大学受験の塾の選び方</a><a href="/study-guides/online-tutoring-vs-agency/">個人契約と会社経由の違い</a>',
     "online-tutoring: 関連ページにハブと比較ページ"),
    ("daigaku-juken/online/index.html",
     '<a href="/juku/">塾を探している方へ</a><a href="/online-juku/todai/">オンライン塾 東大</a></nav></details></header>',
     '<a href="/juku/">塾を探している方へ</a><a href="/online-juku/">オンライン塾（大学群別）</a><a href="/online-juku/todai/">オンライン塾 東大</a></nav></details></header>',
     "daigaku-juken/online: メニューにハブ"),
    ("daigaku-juken/index.html",
     '<li><a href="/specialty/">大学受験の専門対策（志望校別）</a></li>',
     '<li><a href="/specialty/">大学受験の専門対策（志望校別）</a></li><li><a href="/online-juku/">大学群別のオンライン塾（東大・早慶・MARCH）</a></li>',
     "daigaku-juken: リストにハブ"),
    ("juku/index.html",
     '最初から最後まで担当します。</p><ul class="r31-cluster-list">',
     '最初から最後まで担当します。大学群別の入口は<a href="/online-juku/">オンライン塾（大学群別トップ）</a>にまとめています。</p><ul class="r31-cluster-list">',
     "juku: 大学群別セクションの導入文にハブ"),
    ("hikaku/erabikata-daigaku/index.html",
     '<li><a href="/online-juku/march/">オンライン塾 MARCH</a>：5大学の形式差と方式の多さに、計画をどう対応させるか。</li></ul></section>',
     '<li><a href="/online-juku/march/">オンライン塾 MARCH</a>：5大学の形式差と方式の多さに、計画をどう対応させるか。</li></ul><p>大学群ごとの対策の全体像は、<a href="/online-juku/">オンライン塾（大学群別トップ）</a>にまとめています。</p></section>',
     "hikaku: 大学群セクションの末尾にハブ"),
    ("data/todai-bunkei-math-50years/index.html",
     '<p class="s79-xlink">東大を目指す場合の塾の選び方は<a href="/online-juku/todai/">オンライン塾 東大</a>にまとめています。</p>',
     '<p class="s79-xlink">東大を目指す場合の塾の選び方は<a href="/online-juku/todai/">オンライン塾 東大</a>にまとめています。早慶・MARCHなど、他の大学群の対策は<a href="/online-juku/">大学群別のオンライン塾</a>にまとめています。</p>',
     "data50: 末尾の相互リンク文にハブ"),
    ("school/todai-bunkei-sugaku/index.html",
     '<p class="s79-xlink">東大を目指す場合の塾の選び方は<a href="/online-juku/todai/">オンライン塾 東大</a>にまとめています。</p>',
     '<p class="s79-xlink">東大を目指す場合の塾の選び方は<a href="/online-juku/todai/">オンライン塾 東大</a>にまとめています。志望校が早慶・MARCHの場合は、<a href="/online-juku/">オンライン塾（大学群別トップ）</a>から対策ページを選べます。</p>',
     "school-todai: 末尾の相互リンク文にハブ"),
    ("study-guides/juku-itsukara-daigaku/index.html",
     '<a href="/specialty/bukatsu-intai/">部活引退後の専門対策</a></nav>',
     '<a href="/specialty/bukatsu-intai/">部活引退後の専門対策</a><a href="/online-juku/">オンライン塾（東大・早慶・MARCHの大学群別対策）</a></nav>',
     "juku-itsukara: 関連ガイドにハブ"),
    ("for-parents/index.html",
     'を用意しています。<a href="/specialty/">大学受験の専門対策一覧</a>から、',
     'を用意しています。東大・早慶・MARCHを目指す場合は<a href="/online-juku/">大学群別のオンライン塾</a>が入口です。<a href="/specialty/">大学受験の専門対策一覧</a>から、',
     "for-parents: 専門対策セクションにハブ"),
    ("cases/index.html",
     '<p class="s58-island">累計50人以上を指導し、東大・早慶・明治・法政・南山中学・医学部などへの指導があります。</p>',
     '<p class="s58-island">累計50人以上を指導し、東大・早慶・明治・法政・南山中学・医学部などへの指導があります。大学群ごとの対策は<a href="/online-juku/">オンライン塾（大学群別トップ）</a>にまとめています。</p>',
     "cases: 合格実績セクションにハブ"),
    ("chiho-juku/index.html",
     '<p>近くに塾がない地域から受講する場合の進め方も、<a href="/online-tutoring/">オンライン塾の受講案内</a>（全国47都道府県対応）で確認できます。</p>',
     '<p>近くに塾がない地域から受講する場合の進め方も、<a href="/online-tutoring/">オンライン塾の受講案内</a>（全国47都道府県対応）で確認できます。志望校が東大・早慶・MARCHの場合は、<a href="/online-juku/">大学群別のオンライン塾</a>で対策の進め方を確認できます。</p>',
     "chiho-juku: 末尾の案内文にハブ"),
]

for rel, old, new, label in EDITS:
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    s = sub_once(s, old, new, label)
    p.write_text(s, encoding="utf-8")
    print("OK", label)

# specialty 一覧: 「検索語と読むページ」表の MARCH 行の直後にハブ行を追加
p = PUB / "specialty" / "index.html"
s = p.read_text(encoding="utf-8")
m = re.search(r"<tr><td><a href=\"/online-juku/march/\">.*?</tr>", s, re.S)
if not m:
    raise SystemExit("NG specialty: MARCH行が見つからない")
row = ('<tr><td><a href="/online-juku/">オンライン塾（大学群別）</a></td>'
       "<td>東大・早慶・MARCHの対策を、大学群ごとに整理した入口</td></tr>")
s = s[:m.end()] + row + s[m.end():]
p.write_text(s, encoding="utf-8")
print("OK specialty: 検索語表にハブ行")
