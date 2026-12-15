#!/usr/bin/env python3
"""r223: 大学別ページの title / meta description 強化（冪等）。
- title: 「に強い黒田塾」→「に強い塾・黒田塾」（「塾」を独立語として大学名側に寄せる）
- title先頭の略称を正式名称へ展開（対象slugのみ）
- description: 「東大卒」が無ければ東大卒の代表の担当を明記
- last-modified / dateModified / byline更新日 を 2026-12-12 に同期
HTML内の title 文字列・description 文字列は出現箇所すべて（og/twitter/JSON-LD含む）を置換する。
"""
import re, glob, sys, os

NEWDATE = "2026-12-12"
BASE = os.path.join(os.path.dirname(__file__), "..", "public")

UNIV = """aoyama-gakuin chuo chiba doshisha dokkyo gakushuin hitotsubashi hokudai hosei icu kansai keio kobe komazawa kwansei-gakuin kyodai kyodai-juku kyushu kyushu-dai meiji meiji-gakuin nagoya nihon nihon-joshi ochanomizu okayama-daigaku osaka osaka-kouritsu rikkyo ritsumeikan saitama seijo seikei senshu sophia tohoku tohoku-dai tokyo-gaigo tokyo-gakugei tokyo-joshi tokyo-kagaku tokyo-rika tokyo-toritsu toyo tsuda tsukuba waseda yokohama-kokuritsu hiroshima-daigaku kanazawa-daigaku march march-juku sokei-juku kyutei kyutei-juku kankandoritsu kankandoritsu-juku kokkouritsu igakubu-juku chihou-kokkouritsu-juku daitoa-teikoku nitto-komasen sankinkoryu seisei-meigaku kinoka-senko joshi todai-bunkei""".split()
FAC = """waseda-bungaku waseda-bunka-koso waseda-eigo waseda-hogaku waseda-kokusai-kyoyo waseda-kyoiku waseda-ningen-kagaku waseda-rikou waseda-seikei waseda-shakai-kagaku waseda-shogaku waseda-sports keio-bungaku keio-hogaku keio-igaku keio-kango keio-keizai keio-rikou keio-sfc keio-shogaku keio-shoronbun keio-yakugaku""".split()

# title先頭の略称→正式名称（slug: (旧先頭, 新先頭)）
LEAD = {
    "hokudai": ("北大に強い", "北海道大学に強い"),
    "hokudai-suisen": ("北大の推薦", "北海道大学の推薦"),
    "kyodai-juku": ("京大に強い", "京都大学に強い"),
    "keio": ("慶應に強い", "慶應義塾大学に強い"),
    "chiba-suisen": ("千葉大の推薦", "千葉大学の推薦"),
    "saitama-suisen": ("埼玉大の推薦", "埼玉大学の推薦"),
    "hitotsubashi-suisen": ("一橋大の推薦", "一橋大学の推薦"),
    "tohoku-suisen": ("東北大の推薦", "東北大学の推薦"),
    "yokohama-kokuritsu-suisen": ("横国大の推薦", "横浜国立大学の推薦"),
    "tokyo-gaigo-suisen": ("東京外大の推薦", "東京外国語大学の推薦"),
    "tokyo-gakugei-suisen": ("東京学芸の推薦", "東京学芸大学の推薦"),
    "tokyo-joshi-suisen": ("東京女子の推薦", "東京女子大学の推薦"),
    "tokyo-rika-suisen": ("東京理科の推薦", "東京理科大学の推薦"),
    "tokyo-toritsu-suisen": ("都立大の推薦", "東京都立大学の推薦"),
    "ochanomizu-suisen": ("お茶の水女子の推薦", "お茶の水女子大学の推薦"),
    "tsukuba-suisen": ("筑波大の推薦", "筑波大学の推薦"),
    "kobe-suisen": ("神戸の推薦", "神戸大学の推薦"),
    "kyoto-sangyo-suisen": ("京都産業の推薦", "京都産業大学の推薦"),
    "kindai-suisen": ("近畿の推薦", "近畿大学の推薦"),
    "tsuda-suisen": ("津田塾の推薦", "津田塾大学の推薦"),
    "nihon-joshi-suisen": ("日本女子の推薦", "日本女子大学の推薦"),
}

paths = [os.path.join(BASE, "specialty", s, "index.html") for s in UNIV + FAC]
paths += glob.glob(os.path.join(BASE, "specialty", "*-suisen", "index.html"))
paths.append(os.path.join(BASE, "todai-juku", "index.html"))
paths = sorted(set(paths))

changed = []
for p in paths:
    if not os.path.exists(p):
        print("MISSING", p); continue
    s = open(p, encoding="utf-8").read()
    orig = s
    slug = p.split(os.sep)[-2]
    mt = re.search(r"<title>(.*?)</title>", s, re.S)
    md = re.search(r'<meta content="([^"]*)" name="description"/>', s)
    if not mt or not md:
        print("SKIP no title/desc", p); continue
    old_t, old_d = mt.group(1), md.group(1)
    new_t = old_t.replace("に強い黒田塾", "に強い塾・黒田塾")
    if slug in LEAD:
        o, n = LEAD[slug]
        if new_t.startswith(o):
            new_t = n + new_t[len(o):]
    if slug == "todai-juku":
        if new_t.startswith("東大に強い"):
            new_t = "東京大学に強い" + new_t[len("東大に強い"):]
    new_d = old_d
    if "東大卒" not in new_d:
        if "入塾金なし・費用は月額のみ" in new_d:
            new_d = new_d.replace("入塾金なし・費用は月額のみ", "東大卒の代表が全回担当。入塾金なし・費用は月額のみ", 1)
        elif new_d.endswith("。"):
            new_d = new_d + "東大卒の代表が担当します。"
        else:
            new_d = new_d + "。東大卒の代表が担当します。"
    if new_t != old_t:
        s = s.replace(old_t, new_t)
    if new_d != old_d:
        s = s.replace(old_d, new_d)
    # 日付同期（変更があったページのみ）
    if s != orig:
        ml = re.search(r'<meta content="(\d{4}-\d{2}-\d{2})" name="last-modified"/>', s)
        if ml and ml.group(1) != NEWDATE:
            old_date = ml.group(1)
            y, m, d = NEWDATE.split("-")
            s = s.replace(f'<meta content="{old_date}" name="last-modified"/>',
                          f'<meta content="{NEWDATE}" name="last-modified"/>')
            s = s.replace(f'"dateModified":"{old_date}"', f'"dateModified":"{NEWDATE}"')
            s = s.replace(f'"dateModified": "{old_date}"', f'"dateModified": "{NEWDATE}"')
            oy, om, od = old_date.split("-")
            s = s.replace(f'更新日：<time datetime="{old_date}">{int(oy)}年{int(om)}月{int(od)}日</time>',
                          f'更新日：<time datetime="{NEWDATE}">{int(y)}年{int(m)}月{int(d)}日</time>')
    if s != orig:
        open(p, "w", encoding="utf-8").write(s)
        changed.append((p, old_t, new_t, old_d != new_d))

print(f"changed {len(changed)} / {len(paths)}")
for p, ot, nt, dc in changed:
    print(f"{p.split('public/')[-1]}: desc+={dc}\n  OLD: {ot}\n  NEW: {nt}")
