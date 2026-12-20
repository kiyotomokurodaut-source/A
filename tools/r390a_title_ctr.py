#!/usr/bin/env python3
"""r390 wave A: rewrite remaining 43 '〜に強い(塾|黒田塾|個別指導塾)' titles.

Candidates: r388 inventory remainder (6) + '〜に強い黒田塾' 37 counted in
r388, minus 1 already changed, plus /university-exam/ = 43 measured in
wt-r389 (a5fce62b9). Types follow r388/r389: 参考書/過去問/判断/データ/対策,
matched to body. No unverified fees/results/numbers; no employer names.
Medical page keeps '二次試験の理科は除く' wording in title and body.
"""
import os, re

ROOT = os.path.join(os.path.dirname(__file__), "..", "public")

TITLES = {
 # 参考書型 (学部×科目・科目ガイド。学部×科目は進め方節を追加)
 "/specialty/komazawa-keiei-eigo/": ("参考書", "駒澤経営学部英語の参考書ルート｜基礎と形式別演習の順番｜黒田塾"),
 "/specialty/meiji-gakuin-kokusai-eigo/": ("参考書", "明治学院国際学部英語の参考書ルート｜読解演習の順番｜黒田塾"),
 "/specialty/senshu-keizai-sugaku/": ("参考書", "専修経済学部数学の参考書ルート｜基礎から標準問題の順番｜黒田塾"),
 "/specialty/teikyo-keizai-eigo/": ("参考書", "帝京経済学部英語の参考書ルート｜語彙・文法と長文の順番｜黒田塾"),
 "/specialty/toyo-kokusai-eigo/": ("参考書", "東洋国際学部英語の参考書ルート｜基礎固めと長文の順番｜黒田塾"),
 "/study-guides/march-bunkei-math/": ("参考書", "MARCH文系数学の参考書ルート｜範囲確認と標準問題の順番｜黒田塾"),
 # 過去問型
 "/specialty/nijishiken/": ("過去問", "二次試験・記述の過去問対策｜答案添削で部分点を積む｜黒田塾"),
 "/study-guides/kankandoritsu-eigo/": ("過去問", "関関同立英語の過去問対策｜4大学の形式差と時間配分｜黒田塾"),
 # データ型 (地方・ハブ・公立学部・仕組みの数値/構成が主題)
 "/specialty/chubu-chiho/": ("データ", "中部地方の大学受験データ｜9県の志望校とオンライン受講｜黒田塾"),
 "/specialty/kanto-chiho/": ("データ", "関東地方の大学受験データ｜1都6県の志望校とオンライン｜黒田塾"),
 "/specialty/kinki-chiho/": ("データ", "近畿地方の大学受験データ｜2府5県の志望校とオンライン｜黒田塾"),
 "/specialty/kyushu-okinawa/": ("データ", "九州・沖縄の大学受験データ｜8県の志望校とオンライン｜黒田塾"),
 "/specialty/tohoku-chiho/": ("データ", "東北地方の大学受験データ｜6県の志望校とオンライン｜黒田塾"),
 "/specialty/": ("データ", "大学別専門対策データ｜東大・早慶・MARCHの配点と形式｜黒田塾"),
 "/specialty/sapporo-shiritsu-daigaku-kango/": ("データ", "札幌市立大学看護学部 配点データ｜方式と科目配分の確認｜黒田塾"),
 "/study-coaching/": ("データ", "学習管理・受験コーチングのデータ｜面談と計画確認の仕組み｜黒田塾"),
 # 判断型 (地域の塾選び・属性の選択・分担)
 "/specialty/bunkyo/": ("判断", "文京区の大学受験 塾の判断｜通塾とオンラインの比べ方｜黒田塾"),
 "/specialty/chiyoda/": ("判断", "千代田区の大学受験 塾の判断｜優先順位を固定する選び方｜黒田塾"),
 "/specialty/edogawabashi/": ("判断", "江戸川橋の大学受験 塾の判断｜有楽町線沿線とオンライン｜黒田塾"),
 "/specialty/gokokuji/": ("判断", "護国寺の大学受験 塾の判断｜文京区とオンラインの比べ方｜黒田塾"),
 "/specialty/hongo-sanchome/": ("判断", "本郷三丁目の大学受験 塾の判断｜通学動線とオンライン｜黒田塾"),
 "/specialty/iidabashi/": ("判断", "飯田橋の大学受験 塾の判断｜乗換時間とオンライン受講｜黒田塾"),
 "/specialty/kasuga/": ("判断", "春日駅周辺の大学受験 塾の判断｜三田線沿線とオンライン｜黒田塾"),
 "/specialty/korakuen/": ("判断", "後楽園の大学受験 塾の判断｜通学動線とオンライン受講｜黒田塾"),
 "/specialty/myogadani/": ("判断", "茗荷谷の大学受験 塾の判断｜学校生活とオンライン受講｜黒田塾"),
 "/specialty/ochanomizu-eki/": ("判断", "御茶ノ水の大学受験 塾の判断｜予備校街とオンラインの比較｜黒田塾"),
 "/specialty/shinjuku/": ("判断", "新宿区の大学受験 塾の判断｜学習リズムとオンライン受講｜黒田塾"),
 "/specialty/todaimae/": ("判断", "東大前の大学受験 塾の判断｜南北線沿線とオンライン受講｜黒田塾"),
 "/specialty/bukatsu-intai/": ("判断", "部活引退後の大学受験の判断｜残り時間で科目を絞る順番｜黒田塾"),
 "/specialty/kaigai/": ("判断", "海外在住の大学受験の判断｜時差と帰国生・一般の使い分け｜黒田塾"),
 "/specialty/kamen-ronin/": ("判断", "仮面浪人の判断｜在籍と受験を両立する学習管理｜黒田塾"),
 "/specialty/kikokusei/": ("判断", "帰国生の大学受験の判断｜帰国生入試と一般選抜の選び方｜黒田塾"),
 "/specialty/takuro/": ("判断", "宅浪の判断｜予備校なしの一年を崩さない学習管理｜黒田塾"),
 "/specialty/tenjuku/": ("判断", "転塾の判断｜合わない理由の分け方と移行の設計｜黒田塾"),
 "/specialty/igakubu-buntan/": ("判断", "医学部受験 分担の判断｜文系科目と面接、二次理科は除く｜黒田塾"),
 "/university-exam/": ("判断", "大学受験対策の判断｜塾選びと科目配分の決め方｜黒田塾"),
 # 対策型 (属性・科目の進め方が主題)
 "/math-support/": ("対策", "数学対策｜解説は分かるのに解けない人の方針の作り方｜黒田塾"),
 "/specialty/chukou-ikkan/": ("対策", "中高一貫校生の大学受験対策｜学校の進度を受験に接続｜黒田塾"),
 "/specialty/futoukou-hokenshitsu/": ("対策", "不登校・保健室登校からの大学受験対策｜体調前提の計画｜黒田塾"),
 "/specialty/kou1-kou2/": ("対策", "高1・高2の大学受験対策｜基礎固めと評定・推薦の両立｜黒田塾"),
 "/specialty/saijuken/": ("対策", "再受験・社会人の大学受験対策｜働きながら進める順番｜黒田塾"),
 "/study-guides/jishu-kanri/": ("対策", "自習管理の対策｜計画・記録・面談で計画倒れを止める｜黒田塾"),
 "/study-guides/mensetsu-taisaku/": ("対策", "大学受験の面接対策｜志望理由の組み立てと練習法｜黒田塾"),
}

H1_SYNC = {
 "/math-support/": ("数学に強い黒田塾。", "数学対策。"),
 "/specialty/": ("東大・早慶・MARCHに強い黒田塾の専門対策。", "東大・早慶・MARCHの専門対策。"),
 "/specialty/takuro/": ("宅浪に強い黒田塾。", "宅浪の判断。"),
 "/specialty/tenjuku/": ("転塾に強い黒田塾。", "転塾の判断。"),
}

SUBJECT_ROUTE = {
 "英語": "単語・文法の土台を先に固め、短い文章の精読から長文の時間内演習へ進める順番が基本です。単語帳や文法書を増やす前に、いま使っている1冊を最後まで回し、間違えた問題は「単語が分からなかったのか、文の構造が取れなかったのか、時間配分で落としたのか」に分けて記録します。",
 "数学": "教科書の例題レベルを自力で再現できる状態を先に作り、標準問題の演習、最後に時間を測った形式別演習へ進める順番が基本です。解けなかった問題は「公式・解法を知らなかったのか、計算で落としたのか、方針の選択を誤ったのか」に分けて記録し、同じ分野の問題で解き直します。",
}

def route_section(new_title):
    head = new_title.split("の参考書ルート")[0]
    subj = next(k for k in SUBJECT_ROUTE if head.endswith(k))
    return (
        '<section id="sankosho-route"><h2>%sの参考書の進め方</h2>'
        "<p>%s</p>"
        "<p>具体的な書名は、現在の答案の状態と志望大学・学部・方式の形式で変わるため、"
        "このページでは一律に指定しません。いま使っている教材と直近の答案を持ってきていただければ、"
        "無料面談で「続ける教材・替える教材・やめる教材」を分けて整理します。"
        "教材を増やすこと自体が目的にならないよう、1冊ごとの終了条件を先に決めるのが黒田塾の進め方です。</p>"
        "</section>\n" % (head, SUBJECT_ROUTE[subj])
    )

def main():
    assert len(TITLES) == 43, len(TITLES)
    new_titles = [t for _, t in TITLES.values()]
    assert len(set(new_titles)) == 43
    for t in new_titles:
        assert 12 <= len(t) <= 42, (len(t), t)
    existing = {}
    for dp, _, fn in os.walk(ROOT):
        if "index.html" in fn:
            rel = os.path.relpath(dp, ROOT)
            url = "/" if rel == "." else "/" + rel.replace(os.sep, "/") + "/"
            s = open(os.path.join(dp, "index.html"), encoding="utf-8").read()
            m = re.search(r"<title>(.*?)</title>", s, re.S)
            if m:
                existing[url] = m.group(1).strip()
    others = {t for u, t in existing.items() if u not in TITLES}
    clash = [t for t in new_titles if t in others]
    assert not clash, clash
    from collections import Counter
    print(Counter(typ for typ, _ in TITLES.values()))
    for url, (typ, new) in TITLES.items():
        path = os.path.join(ROOT, url.strip("/"), "index.html")
        s = open(path, encoding="utf-8").read()
        old = existing[url]
        if old == new:
            print(url, "already done")
            continue
        assert "に強い" in old, (url, old)
        n = s.count(old)
        s = s.replace(old, new)  # title/og/twitter/JSON-LD/citation sync
        old_head = old.split("｜")[0]
        new_head = new.split("｜")[0]
        s = s.replace(old_head + "の要点", new_head + "の要点")
        s = s.replace(old_head + "と合わせて確認する", new_head + "と合わせて確認する")
        if url in H1_SYNC:
            a, b = H1_SYNC[url]
            assert a in s, url
            s = s.replace(a, b)
        if typ == "参考書" and url.startswith("/specialty/"):
            s = s.replace("の塾なら黒田塾。", "の参考書ルートと対策なら黒田塾。")
            if 'id="sankosho-route"' not in s:
                sec = route_section(new)
                for anchor in ('<section id="pricing-note">', '<section id="faq">'):
                    if anchor in s:
                        s = s.replace(anchor, sec + anchor, 1)
                        break
                else:
                    raise SystemExit("no anchor: " + url)
        if url == "/university-exam/":
            s = s.replace("大学受験に強い黒田塾。", "大学受験対策の判断と個別指導なら黒田塾。")
        # H1 must not keep the old same-type phrasing
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
        assert h1 and "に強い" not in re.sub(r"<[^>]+>", "", h1.group(1)), url
        s = re.sub(r'(<meta content=")2026-12-\d\d(" name="last-modified"/>)',
                   r'\g<1>2026-12-21\g<2>', s)
        s = re.sub(r'(<meta content=")2026-12-\d\d(" property="article:modified_time"/>)',
                   r'\g<1>2026-12-21\g<2>', s)
        s = re.sub(r'("dateModified":")2026-12-\d\d(")',
                   r'\g<1>2026-12-21\g<2>', s)
        open(path, "w", encoding="utf-8").write(s)
        print(url, typ, "replaced", n, "|", old, "->", new)

if __name__ == "__main__":
    main()
