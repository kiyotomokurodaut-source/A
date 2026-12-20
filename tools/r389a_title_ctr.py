#!/usr/bin/env python3
"""r389 wave A: rewrite next 40 '〜に強い塾' titles into the r388 4 types.

Source candidates: seo-sprint/r388-inventory-2026-12-21.md '残り46本'
(body-inbound order). This wave takes the first 40; remaining 6 of that
list plus the 37 '〜に強い黒田塾' titles stay for later waves.
Types matched to body: 大学別英語・学部×科目 -> 参考書 (adds a
'参考書の進め方' section, no book titles invented), 大学別推薦・総合型
-> 判断, 公立大学・学部 -> データ (配点記述あり), 私立単独 -> 対策.
No unverified fees/results; no employer names.
"""
import os, re

ROOT = os.path.join(os.path.dirname(__file__), "..", "public")

TITLES = {
 # 参考書型 (大学別英語・学部×科目。本文へ参考書の進め方節を追加)
 "/specialty/meiji-gakuin-eigo/": ("参考書", "明治学院英語の参考書ルート｜単語・文法から長文の順番｜黒田塾"),
 "/specialty/kokugakuin-eigo/": ("参考書", "國學院英語の参考書ルート｜基礎固めから読解演習の順番｜黒田塾"),
 "/specialty/senshu-eigo/": ("参考書", "専修英語の参考書ルート｜文法の穴潰しと長文の順番｜黒田塾"),
 "/specialty/komazawa-eigo/": ("参考書", "駒澤英語の参考書ルート｜語彙・文法と形式別演習の順番｜黒田塾"),
 "/specialty/seijo-eigo/": ("参考書", "成城英語の参考書ルート｜精読から時間内演習の順番｜黒田塾"),
 "/specialty/seikei-eigo/": ("参考書", "成蹊英語の参考書ルート｜土台作りと答案確認の順番｜黒田塾"),
 "/specialty/toyo-eigo/": ("参考書", "東洋英語の参考書ルート｜単語帳の回し方と長文の順番｜黒田塾"),
 "/specialty/dokkyo-eigo/": ("参考書", "獨協英語の参考書ルート｜文法理解から読解の順番｜黒田塾"),
 "/specialty/musashi-eigo/": ("参考書", "武蔵英語の参考書ルート｜基礎の精度と演習量の順番｜黒田塾"),
 "/specialty/nihon-eigo/": ("参考書", "日大英語の参考書ルート｜学部形式に合わせる順番｜黒田塾"),
 "/specialty/kokushikan-eigo/": ("参考書", "国士舘英語の参考書ルート｜基礎固めと長文演習の順番｜黒田塾"),
 "/specialty/teikyo-eigo/": ("参考書", "帝京英語の参考書ルート｜単語・文法の定着と読解の順番｜黒田塾"),
 "/specialty/daito-bunka-bungaku-kokugo/": ("参考書", "大東文化文学部国語の参考書ルート｜現代文と古文の順番｜黒田塾"),
 "/specialty/seikei-keizai-eigo/": ("参考書", "成蹊経済学部英語の参考書ルート｜基礎と形式別演習の順番｜黒田塾"),
 "/specialty/tokai-daigaku-ko-sugaku/": ("参考書", "東海工学部数学の参考書ルート｜教科書から標準問題の順番｜黒田塾"),
 "/specialty/kokugakuin-bungaku-kokugo/": ("参考書", "國學院文学部国語の参考書ルート｜読解と古典の順番｜黒田塾"),
 "/specialty/nihon-hogaku-eigo/": ("参考書", "日大法学部英語の参考書ルート｜語彙・文法と長文の順番｜黒田塾"),
 # 判断型 (大学別推薦・総合型。方式・出願条件の確認が主題)
 "/specialty/gakushuin-suisen/": ("判断", "学習院 推薦・総合型の出願判断｜学部ごとの方式確認｜黒田塾"),
 "/specialty/dokkyo-suisen/": ("判断", "獨協 推薦・総合型の出願判断｜出願条件と書類の順番｜黒田塾"),
 "/specialty/icu-suisen/": ("判断", "ICU 推薦・総合型の出願判断｜方式と選考方法の確認｜黒田塾"),
 "/specialty/komazawa-suisen/": ("判断", "駒澤 推薦・総合型の出願判断｜評定と書類準備の順番｜黒田塾"),
 "/specialty/senshu-suisen/": ("判断", "専修 推薦・総合型の出願判断｜方式確認と一般との両立｜黒田塾"),
 "/specialty/toyo-suisen/": ("判断", "東洋 推薦・総合型の出願判断｜出願条件の見落とし防止｜黒田塾"),
 "/specialty/meiji-gakuin-suisen/": ("判断", "明治学院 推薦・総合型の出願判断｜方式と評定の確認｜黒田塾"),
 "/specialty/seijo-suisen/": ("判断", "成城 推薦・総合型の出願判断｜書類・面接準備の順番｜黒田塾"),
 "/specialty/seikei-suisen/": ("判断", "成蹊 推薦・総合型の出願判断｜方式選びと対策の順番｜黒田塾"),
 "/specialty/konan-suisen/": ("判断", "甲南 推薦・総合型の出願判断｜条件確認と書類の順番｜黒田塾"),
 "/specialty/ryukoku-suisen/": ("判断", "龍谷 推薦・総合型の出願判断｜方式と選考の確認順序｜黒田塾"),
 # データ型 (公立大学・学部。共通テストと個別試験の配点記述あり)
 "/specialty/shizuoka-bunka-geijutsu-daigaku/": ("データ", "静岡文化芸術大学 配点データ｜共通テストと個別試験｜黒田塾"),
 "/specialty/fukuoka-joshi-daigaku-kokusai-bunri/": ("データ", "福岡女子大学国際文理学部 配点データ｜科目と配分｜黒田塾"),
 "/specialty/kanagawa-kenritsu-hoken-fukushi-daigaku/": ("データ", "神奈川県立保健福祉大学 配点データ｜科目配分の見方｜黒田塾"),
 "/specialty/kenritsu-hiroshima-daigaku-chiiki-sosei/": ("データ", "県立広島大学地域創生学部 配点データ｜科目と配分｜黒田塾"),
 "/specialty/kokusai-kyoyo-daigaku-kokusai-kyoyo/": ("データ", "国際教養大学国際教養学部 配点データ｜科目と配分｜黒田塾"),
 "/specialty/nagasaki-kenritsu-daigaku-keiei/": ("データ", "長崎県立大学経営学部 配点データ｜共通テストと個別試験｜黒田塾"),
 "/specialty/niigata-kenritsu-daigaku-kokusai-chiiki/": ("データ", "新潟県立大学国際地域学部 配点データ｜科目と配分｜黒田塾"),
 "/specialty/kobe-shi-gaikokugo-daigaku-gaikokugo/": ("データ", "神戸市外国語大学外国語学部 配点データ｜科目と配分｜黒田塾"),
 # 対策型 (私立大学・学部単独)
 "/specialty/ferris-joshi-gakuin-daigaku/": ("対策", "フェリス女学院大学対策｜科目別の進め方と学部構成｜黒田塾"),
 "/specialty/joshi-eiyo-daigaku-eiyo/": ("対策", "女子栄養大学栄養学部対策｜科目別の進め方と配点｜黒田塾"),
 "/specialty/tokyo-kasei-daigaku-eiyo/": ("対策", "東京家政大学栄養学部対策｜学部構成と科目別の順番｜黒田塾"),
 "/specialty/toyo-eiwa-jogakuin-daigaku/": ("対策", "東洋英和女学院大学対策｜学部選びと科目別の順番｜黒田塾"),
}

SUBJECT_ROUTE = {
 "英語": "単語・文法の土台を先に固め、短い文章の精読から長文の時間内演習へ進める順番が基本です。単語帳や文法書を増やす前に、いま使っている1冊を最後まで回し、間違えた問題は「単語が分からなかったのか、文の構造が取れなかったのか、時間配分で落としたのか」に分けて記録します。",
 "数学": "教科書の例題レベルを自力で再現できる状態を先に作り、標準問題の演習、最後に時間を測った形式別演習へ進める順番が基本です。解けなかった問題は「公式・解法を知らなかったのか、計算で落としたのか、方針の選択を誤ったのか」に分けて記録し、同じ分野の問題で解き直します。",
 "国語": "現代文の読解（段落ごとの要旨と選択肢の根拠の確認）を軸に、古文・漢文の基礎（単語・文法・句法）を並行して固め、最後に志望校の形式に合わせた時間内演習へ進める順番が基本です。選択肢を消した理由を本文の根拠で説明できるかを終了条件にします。",
}

def route_section(new_title):
    head = new_title.split("の参考書ルート")[0]  # e.g. 明治学院英語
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
    assert len(TITLES) == 40, len(TITLES)
    new_titles = [t for _, t in TITLES.values()]
    assert len(set(new_titles)) == 40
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
    for url, (typ, new) in TITLES.items():
        path = os.path.join(ROOT, url.strip("/"), "index.html")
        s = open(path, encoding="utf-8").read()
        old = existing[url]
        if old == new:
            # idempotent rerun: still sync all date fields
            s2 = s.replace('<meta content="2026-12-20" name="last-modified"/>',
                           '<meta content="2026-12-21" name="last-modified"/>')
            s2 = s2.replace('<meta content="2026-12-20" property="article:modified_time"/>',
                            '<meta content="2026-12-21" property="article:modified_time"/>')
            s2 = s2.replace('"dateModified":"2026-12-20"', '"dateModified":"2026-12-21"')
            if s2 != s:
                open(path, "w", encoding="utf-8").write(s2)
                print(url, "date sync")
            continue
        assert "に強い塾" in old, (url, old)
        n = s.count(old)
        s = s.replace(old, new)  # title/og/twitter/JSON-LD/citation sync
        old_head = old.split("｜")[0]
        new_head = new.split("｜")[0]
        s = s.replace(old_head + "の要点", new_head + "の要点")
        s = s.replace(old_head + "と合わせて確認する", new_head + "と合わせて確認する")
        if typ == "参考書":
            # align meta/og description lead with the route intent
            s = s.replace("の塾なら黒田塾。", "の参考書ルートと対策なら黒田塾。")
            if 'id="sankosho-route"' not in s:
                sec = route_section(new)
                for anchor in ('<section id="pricing-note">', '<section id="faq">'):
                    if anchor in s:
                        s = s.replace(anchor, sec + anchor, 1)
                        break
                else:
                    raise SystemExit("no anchor: " + url)
        s = s.replace('<meta content="2026-12-20" name="last-modified"/>',
                      '<meta content="2026-12-21" name="last-modified"/>')
        s = s.replace('<meta content="2026-12-20" property="article:modified_time"/>',
                      '<meta content="2026-12-21" property="article:modified_time"/>')
        s = s.replace('"dateModified":"2026-12-20"', '"dateModified":"2026-12-21"')
        open(path, "w", encoding="utf-8").write(s)
        print(url, typ, "replaced", n, "|", old, "->", new)

if __name__ == "__main__":
    main()
