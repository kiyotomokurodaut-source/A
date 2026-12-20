#!/usr/bin/env python3
"""r388 wave B: rewrite top-50 remaining '〜に強い塾' titles into 4 types.

Selection (no current GSC: API setup pending): group hubs + Waseda/Keio
faculties + group x subject pages, i.e. the highest body-inbound cluster
among the 96 remaining 'に強い塾' titles (audit 2026-12-21).
Types: 対策 / 参考書 / データ / 判断, matched to existing body content
(配点-rich pages -> データ, 方式/併願 choice pages -> 判断, group x subject
-> 参考書 with a new '参考書の進め方' section added so title matches body;
no book titles or unverified numbers are invented).
"""
import os, re, sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "public")

# url -> (type, new title)
TITLES = {
 # データ型 (配点・方式の本文が厚いページ)
 "/specialty/kankandoritsu/": ("データ", "関関同立 配点データ｜4大学の配点と日程を並べる｜黒田塾"),
 "/specialty/kyutei/": ("データ", "旧帝大 配点データ｜7大学の共通テストと二次配分｜黒田塾"),
 "/specialty/waseda-seikei/": ("データ", "早稲田政経 配点データ｜英語と選択科目の配分｜黒田塾"),
 "/specialty/waseda-ningen-kagaku/": ("データ", "早稲田人間科学部 配点データ｜国英型・数英型の分け方｜黒田塾"),
 "/specialty/keio-yakugaku/": ("データ", "慶應薬学部 配点データ｜化学150点と学科選択｜黒田塾"),
 "/specialty/keio-kango/": ("データ", "慶應看護医療学部 配点データ｜英語300点と小論文｜黒田塾"),
 "/specialty/keio-keizai/": ("データ", "慶應経済学部 配点データ｜方式と英語・第二科目の配分｜黒田塾"),
 "/specialty/waseda-rikou/": ("データ", "早稲田理工 配点データ｜3学部の科目配分と学系選択｜黒田塾"),
 "/specialty/kinoka-senko/": ("データ", "金岡千広 配点データ｜4大学の共通テストと二次配分｜黒田塾"),
 "/specialty/keio-rikou/": ("データ", "慶應理工学部 配点データ｜学門A〜Eと分野志向型｜黒田塾"),
 "/specialty/igakubu-kokkouritsu/": ("データ", "国公立医学部 配点データ｜共通テストと個別試験の配分｜黒田塾"),
 # 判断型 (方式・併願・出願の選択が主題のページ)
 "/specialty/seisei-meigaku/": ("判断", "成成明学獨國武 併願の判断｜方式と配点で第一志望を決める｜黒田塾"),
 "/specialty/nitto-komasen/": ("判断", "日東駒専 併願の判断｜4大学の方式差と基礎の精度｜黒田塾"),
 "/specialty/daitoa-teikoku/": ("判断", "大東亜帝国 併願の判断｜基礎を点に変える大学の選び方｜黒田塾"),
 "/specialty/sankinkoryu/": ("判断", "産近甲龍 併願の判断｜方式の選び方と標準問題の精度｜黒田塾"),
 "/specialty/kobo-suisen/": ("判断", "公募推薦 出願の判断｜評定と学力試験の両立条件｜黒田塾"),
 "/specialty/keio-shogaku/": ("判断", "慶應商学部 方式の判断｜A方式・B方式の科目配分｜黒田塾"),
 "/specialty/keio-sfc/": ("判断", "慶應SFC 方式の判断｜小論文と英語・数学の配分｜黒田塾"),
 "/specialty/igakubu-shiritsu/": ("判断", "私立医学部 併願の判断｜科目・形式・面接の個性で組む｜黒田塾"),
 "/specialty/kokugakuin/": ("判断", "國學院大學 学部の判断｜科目と形式の個性で選ぶ対策｜黒田塾"),
 "/specialty/todai-bunkei/": ("判断", "東大文系 科目配分の判断｜4科目の専門対策と個別指導｜黒田塾"),
 "/specialty/waseda-kyoiku/": ("判断", "早稲田教育学部 学科の判断｜学科別の形式と科目配分｜黒田塾"),
 # 対策型 (早慶学部)
 "/specialty/waseda-hogaku/": ("対策", "早稲田法学部対策｜長い文章の精読と国語・英語の安定｜黒田塾"),
 "/specialty/waseda-bungaku/": ("対策", "早稲田文学部対策｜国語の深い読解と英語との配分｜黒田塾"),
 "/specialty/keio-hogaku/": ("対策", "慶應法学部対策｜英語・地歴と論述力の仕上げ｜黒田塾"),
 "/specialty/keio-bungaku/": ("対策", "慶應文学部対策｜英語・地歴の土台に小論文を積む｜黒田塾"),
 "/specialty/waseda-shogaku/": ("対策", "早稲田商学部対策｜英語・国語と選択科目の配分｜黒田塾"),
 "/specialty/waseda-bunka-koso/": ("対策", "早稲田文化構想学部対策｜国語の読解・記述と英語の配分｜黒田塾"),
 "/specialty/waseda-kokusai-kyoyo/": ("対策", "早稲田国際教養学部対策｜英語で読み・考え・書く力｜黒田塾"),
 "/specialty/waseda-shakai-kagaku/": ("対策", "早稲田社会科学部対策｜英語・国語の読解と関心の接続｜黒田塾"),
 "/specialty/waseda-sports/": ("対策", "早稲田スポーツ科学部対策｜総合型と共通テストの両立｜黒田塾"),
 # 参考書型 (大学群×科目。本文へ参考書の進め方節を追加)
 "/specialty/seisei-meigaku-nihonshi/": ("参考書", "成成明学獨國武日本史の参考書ルート｜通史と用語の順番｜黒田塾"),
 "/specialty/seisei-meigaku-seikei/": ("参考書", "成成明学獨國武政治経済の参考書ルート｜用語と図表の順番｜黒田塾"),
 "/specialty/seisei-meigaku-sekaishi/": ("参考書", "成成明学獨國武世界史の参考書ルート｜通史と地域別の順番｜黒田塾"),
 "/specialty/seisei-meigaku-shoronbun/": ("参考書", "成成明学獨國武小論文の参考書ルート｜要約と構成の順番｜黒田塾"),
 "/specialty/seisei-meigaku-sugaku/": ("参考書", "成成明学獨國武数学の参考書ルート｜標準問題の精度の順番｜黒田塾"),
 "/specialty/nitto-komasen-eigo/": ("参考書", "日東駒専英語の参考書ルート｜単語・文法から長文の順番｜黒田塾"),
 "/specialty/nitto-komasen-kokugo/": ("参考書", "日東駒専国語の参考書ルート｜現代文と古文漢文の順番｜黒田塾"),
 "/specialty/nitto-komasen-nihonshi/": ("参考書", "日東駒専日本史の参考書ルート｜通史と一問一答の順番｜黒田塾"),
 "/specialty/nitto-komasen-seikei/": ("参考書", "日東駒専政治経済の参考書ルート｜用語と図表の順番｜黒田塾"),
 "/specialty/nitto-komasen-sekaishi/": ("参考書", "日東駒専世界史の参考書ルート｜通史と地図・史料の順番｜黒田塾"),
 "/specialty/nitto-komasen-shoronbun/": ("参考書", "日東駒専小論文の参考書ルート｜要約から答案作成の順番｜黒田塾"),
 "/specialty/nitto-komasen-sugaku/": ("参考書", "日東駒専数学の参考書ルート｜基礎から標準問題の順番｜黒田塾"),
 "/specialty/daitoa-teikoku-eigo/": ("参考書", "大東亜帝国英語の参考書ルート｜基礎固めから長文の順番｜黒田塾"),
 "/specialty/daitoa-teikoku-kokugo/": ("参考書", "大東亜帝国国語の参考書ルート｜読解の基礎から形式別の順番｜黒田塾"),
 "/specialty/daitoa-teikoku-nihonshi/": ("参考書", "大東亜帝国日本史の参考書ルート｜通史の基礎と用語の順番｜黒田塾"),
 "/specialty/daitoa-teikoku-seikei/": ("参考書", "大東亜帝国政治経済の参考書ルート｜用語の基礎と図表の順番｜黒田塾"),
 "/specialty/daitoa-teikoku-sekaishi/": ("参考書", "大東亜帝国世界史の参考書ルート｜通史の基礎と地域別の順番｜黒田塾"),
 "/specialty/daitoa-teikoku-shoronbun/": ("参考書", "大東亜帝国小論文の参考書ルート｜構成の型から添削の順番｜黒田塾"),
 "/specialty/daitoa-teikoku-sugaku/": ("参考書", "大東亜帝国数学の参考書ルート｜教科書レベルから標準の順番｜黒田塾"),
}

SUBJECT_ROUTE = {
 "eigo": ("英語", "単語・文法の土台を先に固め、短い文章の精読から長文の時間内演習へ進める順番が基本です。単語帳や文法書を増やす前に、いま使っている1冊を最後まで回し、間違えた問題は「単語が分からなかったのか、文の構造が取れなかったのか、時間配分で落としたのか」に分けて記録します。"),
 "sugaku": ("数学", "教科書の例題レベルを自力で再現できる状態を先に作り、標準問題の演習、最後に時間を測った形式別演習へ進める順番が基本です。解けなかった問題は「公式・解法を知らなかったのか、計算で落としたのか、方針の選択を誤ったのか」に分けて記録し、同じ分野の問題で解き直します。"),
 "kokugo": ("国語", "現代文の読解（段落ごとの要旨と選択肢の根拠の確認）を軸に、古文・漢文の基礎（単語・文法・句法）を並行して固め、最後に志望校の形式に合わせた時間内演習へ進める順番が基本です。選択肢を消した理由を本文の根拠で説明できるかを終了条件にします。"),
 "nihonshi": ("日本史", "通史の流れを一通りつかんでから、用語の一問一答で穴を潰し、史料問題や正誤問題の形式別演習へ進める順番が基本です。用語を単独で覚えるのではなく、時代・出来事・人物のつながりの中で説明できるかを終了条件にします。"),
 "sekaishi": ("世界史", "通史を地域ごとに整理してから、用語の確認、地図・史料を使った形式別演習へ進める順番が基本です。出来事を年号だけで覚えるのではなく、地域同士のつながりと因果で説明できるかを終了条件にします。"),
 "seikei": ("政治経済", "用語と制度の仕組みを先に固め、図表の読み取りと正誤問題の演習へ進める順番が基本です。用語の定義を自分の言葉で説明できること、似た制度同士の違いを表にできることを終了条件にします。"),
 "shoronbun": ("小論文", "課題文の要約から始め、主張と根拠を分けて構成を作る練習、最後に時間を測って答案を書き添削で直す順番が基本です。書く量を増やす前に、設問が何を問うているかを一文で言えることと、結論が途中でぶれていないことを終了条件にします。"),
}
GROUP_LABEL = {"seisei-meigaku": "成成明学獨國武", "nitto-komasen": "日東駒専", "daitoa-teikoku": "大東亜帝国"}

def route_section(url):
    slug = url.strip("/").split("/")[-1]
    for g, label in GROUP_LABEL.items():
        if slug.startswith(g + "-"):
            subj_key = slug[len(g) + 1:]
            subj, body = SUBJECT_ROUTE[subj_key]
            return (
                '<section id="sankosho-route"><h2>%s%sの参考書の進め方</h2>'
                "<p>%s</p>"
                "<p>具体的な書名は、現在の答案の状態と志望大学・学部・方式の形式で変わるため、"
                "このページでは一律に指定しません。いま使っている教材と直近の答案を持ってきていただければ、"
                "無料面談で「続ける教材・替える教材・やめる教材」を分けて整理します。"
                "教材を増やすこと自体が目的にならないよう、1冊ごとの終了条件を先に決めるのが黒田塾の進め方です。</p>"
                "</section>\n" % (label, subj, body)
            )
    raise ValueError(url)

def main():
    assert len(TITLES) == 50, len(TITLES)
    new_titles = [t for _, t in TITLES.values()]
    assert len(set(new_titles)) == 50
    for t in new_titles:
        assert 12 <= len(t) <= 42, (len(t), t)
    # uniqueness against every existing title outside the target set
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
            continue  # already applied (idempotent rerun)
        assert "に強い塾" in old, (url, old)
        n = s.count(old)
        s = s.replace(old, new)
        # citation-block heading carries the old head without the subtitle
        old_head = old.split("｜")[0]
        new_head = new.split("｜")[0]
        if old_head in s:
            s = s.replace(old_head + "の要点", new_head + "の要点")
        if typ == "参考書" and 'id="sankosho-route"' not in s:
            sec = route_section(url)
            for anchor in ('<section id="pricing-note">', '<section id="faq">'):
                if anchor in s:
                    s = s.replace(anchor, sec + anchor, 1)
                    break
            else:
                raise SystemExit("no anchor: " + url)
        s = s.replace('<meta content="2026-12-20" name="last-modified"/>',
                      '<meta content="2026-12-21" name="last-modified"/>')
        s = s.replace('"dateModified":"2026-12-20"', '"dateModified":"2026-12-21"')
        open(path, "w", encoding="utf-8").write(s)
        print(url, typ, "replaced", n, "|", old, "->", new)


# --- r388b cannibalization: role-clarification links (certain cases only) ---
# Pairs that compete for the same query but had no mutual link. No URL
# changes / no 301: allocation is expressed by title (done above) + links.
ROLE_LINKS = {
 "/specialty/igakubu-kokkouritsu/": (
   '<section id="r388b-role"><h2>このページと医学部のオンライン塾ページの役割分担</h2>'
   '<p>このページは国公立医学部の配点データ（共通テストと個別試験の配分）を確認するページです。'
   '塾の形態や指導の進め方から検討したい場合は、<a href="/online-juku/igakubu/">オンライン塾で医学部を目指す</a>をご覧ください。'
   'なお黒田塾の医学部対策は、二次試験の理科は除きます（英語・数学・国語・小論文・面接・共通テスト等は対応）。</p></section>\n'),
 "/online-juku/igakubu/": (
   '<section id="r388b-role"><h2>配点を確認したい場合の案内</h2>'
   '<p>このページはオンライン塾で医学部を目指す指導形態の案内です。'
   '国公立医学部の共通テストと個別試験の配分を確認したい場合は、<a href="/specialty/igakubu-kokkouritsu/">国公立医学部 配点データ</a>、'
   '私立医学部の併願の組み方を確認したい場合は、<a href="/specialty/igakubu-shiritsu/">私立医学部 併願の判断</a>をご覧ください。'
   '黒田塾の医学部対策は、二次試験の理科は除きます。</p></section>\n'),
 "/specialty/sankinkoryu/": (
   '<section id="r388b-role"><h2>科目別の対策ページへの案内</h2>'
   '<p>このページは産近甲龍の併願・方式の判断を扱います。科目ごとの対策は'
   '<a href="/sankinkoryu-taisaku/">産近甲龍の入試対策（科目別・大学別の入口）</a>から確認できます。</p></section>\n'),
}

def apply_role_links():
    for url, sec in ROLE_LINKS.items():
        path = os.path.join(ROOT, url.strip("/"), "index.html")
        s = open(path, encoding="utf-8").read()
        if 'id="r388b-role"' in s:
            continue
        anchor = '<section id="faq">'
        assert anchor in s, url
        s = s.replace(anchor, sec + anchor, 1)
        s = s.replace('<meta content="2026-12-20" name="last-modified"/>',
                      '<meta content="2026-12-21" name="last-modified"/>')
        s = s.replace('"dateModified":"2026-12-20"', '"dateModified":"2026-12-21"')
        open(path, "w", encoding="utf-8").write(s)
        print(url, "role link added")

if __name__ == "__main__":
    main()
    apply_role_links()
