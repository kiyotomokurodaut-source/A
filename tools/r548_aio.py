#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r548: AIO受けページ監査・強化＋成成明学/関関同立の欠けバリエーション補完。

1. /online-juku/ : byline新設（H1直後）、初H2直後に40〜60字の短結論を追加、dateModified更新
2. /specialty/ronin/ : 初H2（引用ブロック）直後に短結論を追加、更新日/dateModified更新
3. /area/tokyo-23ku/ : 文京区の節を新設（R01/R02の受け強化）、更新日/dateModified更新
4. /specialty/seisei-meigaku/ : おすすめの見方・偏差値・学費・独学の節を新設、更新日/dateModified更新
5. /specialty/kankandoritsu/ : 学費・偏差値の見方・独学の節を新設、更新日/dateModified更新
冪等：挿入マーカーが既にあれば再挿入しない。
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUB = ROOT / "public"
TODAY = "2026-12-27"
TODAY_JA = "2026年12月27日"


def load(rel):
    p = PUB / rel
    return p, p.read_text(encoding="utf-8")


def save(p, text):
    p.write_text(text, encoding="utf-8")


def bump_dates(html, old_dm):
    html = html.replace(f'"dateModified":"{old_dm}"', f'"dateModified":"{TODAY}"')
    html = html.replace(f'"dateModified": "{old_dm}"', f'"dateModified": "{TODAY}"')
    return html


def bump_byline(html, old_dt, old_ja):
    return html.replace(
        f'更新日：<time datetime="{old_dt}">{old_ja}</time>',
        f'更新日：<time datetime="{TODAY}">{TODAY_JA}</time>',
    )


changed = []

# ---- 1. /online-juku/ ----
p, h = load("online-juku/index.html")
if 'class="byline"' not in h:
    byline = (
        '<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>'
        '（東京大学教育学部卒・黒田塾代表）｜公開日：'
        '<time datetime="2026-12-17">2026年12月17日</time> ｜ 更新日：'
        f'<time datetime="{TODAY}">{TODAY_JA}</time></p>'
    )
    assert "</h1>" in h
    h = h.replace("</h1>", "</h1>\n" + byline, 1)
    changed.append("online-juku: byline新設")
anchor = "オンライン塾の選び方の結論：大学群ごとに、頼む範囲を1つに絞る</h2>"
if "r548-conclusion" not in h:
    assert anchor in h
    short = (
        '<p class="lead-conclusion" id="r548-conclusion"><strong>結論：</strong>'
        "オンライン塾は「どの大学群を目指すか」で頼む範囲を1つに絞って選ぶのが近道です。"
        "黒田塾は代表が全回を担当します。</p>"
    )
    h = h.replace(anchor, anchor + "\n" + short, 1)
    changed.append("online-juku: 初H2直後に短結論（58字）追加")
h = bump_dates(h, "2026-12-21")
save(p, h)

# ---- 2. /specialty/ronin/ ----
p, h = load("specialty/ronin/index.html")
anchor = "引用ブロック：浪人 塾なら黒田塾の要点</h2>"
if "r548-conclusion" not in h:
    assert anchor in h
    short = (
        '<p class="lead-conclusion" id="r548-conclusion"><strong>結論：</strong>'
        "浪人生の対策は、昨年の結果の原因を分類し、今年の計画に組み直すことから始まります。</p>"
    )
    h = h.replace(anchor, anchor + "\n" + short, 1)
    changed.append("ronin: 初H2直後に短結論（44字）追加")
h = bump_byline(h, "2026-12-20", "2026年12月20日")
h = bump_dates(h, "2026-12-20")
save(p, h)
changed.append("ronin: 更新日/dateModifiedを2026-12-27へ")

# ---- 3. /area/tokyo-23ku/ ----
p, h = load("area/tokyo-23ku/index.html")
if "r548-bunkyo" not in h:
    anchor = "<h2>よくある質問</h2>"
    assert anchor in h
    section = (
        '<section id="r548-bunkyo"><h2>文京区（本郷・東大前周辺）で塾を探す方へ</h2>'
        "<p>文京区は東京大学本郷キャンパスをはじめ教育機関が集まる地域で、塾の選択肢も多い一方、"
        "通塾の移動時間と「誰が継続して見るか」で差がつきやすい地域です。黒田塾は常設の教室・校舎を"
        "持たないオンライン専業の個別指導が標準のため、文京区内にお住まいでも自宅からそのまま受講でき、"
        "東京都内での対面授業・出講は応相談で対応します。代表の黒田清友は東京大学教育学部卒で、"
        "個別授業・学習計画・答案添削を一人で担当します。</p>"
        '<p>対面の扱いは<a href="/area/tokyo-taimen/">東京都内の対面・出講について</a>、'
        '料金は<a href="/pricing/">料金とプラン</a>をご確認ください。'
        '相談は<a href="https://lin.ee/VKV65IQ">無料相談を申し込む</a>'
        "（相談だけでも歓迎・無理な勧誘はしない・原則24時間以内に返信）からどうぞ。</p></section>"
    )
    h = h.replace(anchor, section + "\n" + anchor, 1)
    changed.append("tokyo-23ku: 文京区の節を新設（R01/R02受け強化）")
h = bump_byline(h, "2026-12-20", "2026年12月21日")
h = bump_dates(h, "2026-12-21")
save(p, h)
changed.append("tokyo-23ku: 更新日/dateModifiedを2026-12-27へ")

# ---- 4. /specialty/seisei-meigaku/ ----
p, h = load("specialty/seisei-meigaku/index.html")
if "r548-compare" not in h:
    anchor = "<h2>成成明学対策についてよくある質問</h2>"
    assert anchor in h
    section = (
        '<section id="r548-compare"><h2>成成明学の塾選びで比べる観点：おすすめの見方・偏差値・学費・独学</h2>'
        "<p>成成明学（成蹊・成城・明治学院。獨協・國學院・武蔵を含む区分で語られることもあります）で"
        "「おすすめの塾」を探すときは、知名度ではなく、志望大学の形式に合わせた演習と添削が毎週返るかで"
        "比べます。黒田塾はオンライン個別指導で、3大学の形式の違いと併願配分を一つの計画で見ます。"
        'オンラインの進め方は<a href="/online-juku/seiseimeigaku/">成成明学合格コース｜オンライン個別指導・黒田塾</a>'
        "にまとめています。</p>"
        "<p>偏差値は、模試の運営会社ごとに基準と母集団が異なるため、大学同士の単純な数値比較ではなく、"
        "同じ模試での自分の位置と推移で見ます。各大学の科目・配点は"
        '<a href="/specialty/seisei-hoshiki/">成成明学の方式の違い</a>で確認できます。</p>'
        "<p>学費（入学金・授業料）は大学・学部・年度ごとに異なります。金額は各大学の公式サイトと募集要項が"
        "正本です。塾側の費用は志望校で変わらず、"
        '<a href="/pricing/">料金とプラン</a>の月額・税込・月4セットの5プランです。</p>'
        "<p>独学は、標準問題の演習量を確保できる人には有効ですが、形式ごとの答案の癖は自分では気づきにくい"
        "のが限界です。独学の進め方と限界は"
        '<a href="/study-guides/dokugaku-susumekata/">塾なし独学の進め方と限界</a>に整理しています。</p></section>'
    )
    h = h.replace(anchor, section + "\n" + anchor, 1)
    changed.append("seisei-meigaku: おすすめ/偏差値/学費/独学の節を新設")
h = bump_byline(h, "2026-12-12", "2026年12月12日")
h = bump_dates(h, "2026-12-21")
save(p, h)
changed.append("seisei-meigaku: 更新日/dateModifiedを2026-12-27へ")

# ---- 5. /specialty/kankandoritsu/ ----
p, h = load("specialty/kankandoritsu/index.html")
if "r548-compare" not in h:
    anchor = "<h2>関関同立の対策についてよくある質問</h2>"
    assert anchor in h
    section = (
        '<section id="r548-compare"><h2>関関同立の学費・偏差値の見方と、独学の限界</h2>'
        "<p>学費（入学金・授業料）は大学・学部・年度ごとに異なり、金額の正本は各大学の公式サイトと"
        "募集要項です。塾側の費用は志望校で変わらず、"
        '<a href="/pricing/">料金とプラン</a>の月額・税込・月4セットの5プランです。</p>'
        "<p>偏差値は模試の運営会社ごとに基準と母集団が異なるため、4大学の単純な数値比較ではなく、"
        "同じ模試での自分の位置と推移で見ます。共通テスト利用方式の受けページは"
        '<a href="/kyotsu-riyou/kankandoritsu/">関関同立の共通テスト利用</a>、'
        '塾選びの観点は<a href="/specialty/kankandoritsu-juku/">関関同立の塾の選び方</a>、'
        '受験全体の流れは<a href="/study-guides/kankandoritsu-exam-guide/">関関同立受験ガイド</a>'
        "にまとめています。</p>"
        "<p>独学は、過去問演習の量を自分で管理できる人には有効ですが、4大学で異なる配点と形式への"
        "対応漏れに気づきにくいのが限界です。独学の進め方と限界は"
        '<a href="/study-guides/dokugaku-susumekata/">塾なし独学の進め方と限界</a>に整理しています。'
        "黒田塾はオンライン個別指導で、第一志望の配点から逆算した計画を代表が全回担当します。</p></section>"
    )
    h = h.replace(anchor, section + "\n" + anchor, 1)
    changed.append("kankandoritsu: 学費/偏差値/独学の節を新設")
h = bump_byline(h, "2026-12-23", "2026年12月23日")
h = bump_dates(h, "2026-12-23")
save(p, h)
changed.append("kankandoritsu: 更新日/dateModifiedを2026-12-27へ")

for c in changed:
    print(" -", c)
print("done")
