#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r370c: specialty/study-guides 主要ページへ引用ブロック展開＋内部リンク密化。

- 引用ブロック: 既存19ページ（data-cite-type）と r366 の7ページを除く主要56ページ。
  定義文(definition)＋結論＋表(data)＋確認手順(procedure)＋比較(comparison)
  ＋料金・実績・LINE・著者(claim) の5種 data-cite-type を揃える。
  数値はページ既存の要点と確定事実のみ。料金は /pricing/ リンクのみ。
  医学部ページは二次試験の理科を除く旨を明記。
- 内部リンク: 本文(<main>内・nav除く)の関連リンクが10本未満の
  study-guides/specialty ページへ、関連テーマのリンクを追加して11本以上にする。
  アンカーはリンク先タイトル（検索クエリ一致型）。被リンクの少ないページを優先。
- 低被リンクページは各ハブ（study-guides/・specialty/）からもリンクする。
"""
from __future__ import annotations
import collections, html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
LINE = "https://lin.ee/VKV65IQ"
RESULTS = ("合格実績は東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・医学部・"
           "南山中学・難関中学・外国語大学などです（明治大学・法政大学は推薦入試での"
           "合格実績を含みます）。指導実績は累計50人以上です。")
AUTHOR = "執筆・指導は黒田清友（東京大学教育学部卒・黒田塾代表）です。"

SG = """hyotei-heikin c-hantei d-hantei mock-e-hantei-recovery hensachi-50-gyakuten
choosing-a-juku juku-toriaezu juku-itsukara-daigaku kobetsu-vs-shudan online-vs-taimen
sankosho-mondaisyu-susumekata kakomon-start-timing moshi-de-tsukaenai mock-exam-review
kyotsu-juku-hitsuyo kyotsu-eigo kyotsu-math-1a kyotsu-kokugo suisen-itsukara
shibou-riyusho shoronbun-kakikata mensetsu-taisaku futoko-daigaku-juken
tsushinsei-daigaku-juken igakubu-exam-guide igakubu-mensetsu todai-juku-choosing
sokei-juku-choosing march-juku-choosing kankandoritsu-juku-choosing
chugaku-juku-itsukara koukou-naishin teiki-test-juku otona-eigo-manabinaoshi
otona-sugaku-manabinaoshi eitango-teichaku bunkei-math-hani""".split()
SP = """march nitto-komasen seisei-meigaku sophia sankinkoryu kinoka-senko
todai kyodai waseda keio meiji hosei rikkyo chuo aoyama-gakuin doshisha
ritsumeikan kansai kwansei-gakuin tsushin-kou""".split()
CITE_PAGES = [f"/study-guides/{s}/" for s in SG] + [f"/specialty/{s}/" for s in SP]

def page_url(p: pathlib.Path) -> str:
    return "/" + str(p.relative_to(PUBLIC)).replace("index.html", "")

def strip_tags(s: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()

def title_of(t: str) -> str:
    m = re.search(r"<title>(.*?)</title>", t, re.S)
    return strip_tags(m.group(1)) if m else ""

def topic_of(t: str) -> str:
    topic = title_of(t).split("｜")[0].split("|")[0].strip()
    topic = re.sub(r"[・\-―—]?\s*黒田塾.*$", "", topic).strip(" ・-")
    return topic or "このテーマ"

def summary_bullets(t: str) -> list[str]:
    m = re.search(r'class="summary-box"[^>]*>(.*?)</div>', t, re.S)
    if not m:
        return []
    out = []
    for li in re.findall(r"<li>(.*?)</li>", m.group(1), re.S):
        txt = strip_tags(li)
        if txt and "円" not in txt and len(txt) <= 90:
            out.append(txt.rstrip("。"))
    return out[:3]

# カテゴリ別: (定義文, 表の行[(項目,内容,確認先)], 確認手順, 比較の観点)
def category(url: str, topic: str):
    s = url + topic
    if "igakubu" in s or "医学部" in s:
        return ("医学部受験の対策は、科目ごとの担当範囲と分担を先に決め、英語・数学・小論文・面接を"
                "計画に組み込む準備です。黒田塾は医学部対策に対応しますが、二次試験の理科は指導対象外です。",
                [("担当範囲", "英語・数学・国語・社会・小論文・面接と学習計画。二次試験の理科は除く", "志望大学の募集要項"),
                 ("分担", "二次試験の理科は学校・予備校・映像教材などと分担する前提で計画を組む", "現在の学習環境"),
                 ("方式確認", "共通テストと二次試験の比重、面接・小論文の有無は大学・方式で異なる", "各大学の募集要項")],
                ["志望大学・方式と科目・配点を募集要項で確認する",
                 "二次試験の理科を誰が担うか（分担先）を決める",
                 "英語・数学の答案と模試結果から失点の型を分ける",
                 "小論文・面接の準備開始時期を年間計画に入れる"],
                "医学部対策を比べるときは、教えられる科目の範囲（二次試験の理科を含むか）を先に分けることが大切です。")
    if any(k in s for k in ("suisen", "shibou", "hyotei", "推薦", "志望理由", "評定", "総合型")):
        return (f"{topic}は、出願資格・評定・書類・小論文・面接を方式ごとに確認して整える準備です。",
                [("方式", "指定校推薦・公募制推薦・総合型選抜で条件と併願可否が異なる", "志望校の募集要項"),
                 ("評定", "学校推薦型は評定平均の基準と対象期間の確認が前提になる", "在籍校・募集要項"),
                 ("書類", "志望理由書は志望学部の学びと自分の経験をつなげて書く", "学部の公式情報")],
                ["募集要項で方式名・出願資格・併願可否を確認する",
                 "評定平均の対象期間と校内選考の時期を在籍校で確かめる",
                 "志望理由書の材料（経験・問い・入学後の計画）を書き出す",
                 "小論文・面接の練習を書類作成と並行して始める"],
                "推薦対策を比べるときは、書類の添削だけでなく方式選びと評定の見通しまで一緒に見られるかが分かれ目です。")
    if "kyotsu" in s or "共通テスト" in s:
        return (f"{topic}は、共通テストの科目・配点・残り期間から、科目配分と演習の順番を決める対策です。",
                [("科目・配点", "利用科目と配点は大学・学部・方式で異なる", "志望校の募集要項"),
                 ("演習", "過去問・予想問題で時間配分と失点の型を記録する", "自分の答案・記録"),
                 ("二次との配分", "共通テスト対策と二次試験対策の比重を時期で切り替える", "年間計画")],
                ["志望校の利用科目・配点を募集要項で確認する",
                 "模試・過去問の得点を科目別に分け、伸ばす科目を決める",
                 "週単位で科目配分を決め、演習と復習を回す",
                 "直前期は新しい教材より失点の型の修正を優先する"],
                "共通テスト対策を比べるときは、科目配分の設計と答案の失点分析まで見られるかが分かれ目です。")
    if any(k in s for k in ("hantei", "hensachi", "moshi", "模試", "判定", "偏差値")):
        return (f"{topic}は、模試の判定や偏差値の文字ではなく、合格点までの不足分を科目・失点の型に分けて詰める考え方です。",
                [("不足分", "模試得点を志望校の配点に換算し、科目ごとの不足を分ける", "模試成績表・募集要項"),
                 ("失点の型", "知識不足・解き方・時間配分・ケアレスミスに分類する", "自分の答案"),
                 ("併願", "形式の共通化できる大学を並べ、リスクを分散する", "各大学の募集要項")],
                ["模試の科目別得点と志望校の配点を並べる",
                 "答案から失点の型を分類し、配点の大きい所から優先する",
                 "過去問演習で時間配分と捨てる基準を決める",
                 "併願校の形式・科目が第一志望と共通するか確認する"],
                "模試後の立て直しを比べるときは、判定の受け止め方だけでなく答案の型分けと計画修正まで伴走できるかが分かれ目です。")
    if any(k in s for k in ("kakomon", "akabon", "sankosho", "過去問", "参考書")):
        return (f"{topic}は、教材の量ではなく、志望校の形式に合わせて演習と復習の順番を決める進め方です。",
                [("形式確認", "大問構成・記述の有無・試験時間は大学・学部・方式で異なる", "公表問題・募集要項"),
                 ("復習", "解き直しは答えの暗記ではなく、失点の型の修正として行う", "自分の答案・記録"),
                 ("教材選び", "今の学力と志望校の形式に合うものを、終える条件を決めて使う", "学習計画")],
                ["志望校の公表問題で形式と範囲を確認する",
                 "今使っている教材の到達度を答案で確かめる",
                 "演習→採点→失点分類→解き直しの循環を週計画に入れる",
                 "新しい教材を増やす前に、既存教材の穴を潰す"],
                "教材・過去問の進め方を比べるときは、量の指示だけでなく答案を見て順番を組み替える指導があるかが分かれ目です。")
    if any(k in s for k in ("futoko", "tsushin", "不登校", "通信制")):
        return (f"{topic}は、出席や在籍の形にとらわれず、現在の学力と志望先の条件から学習の順番を組み直す支援です。",
                [("出願条件", "出願資格・調査書の扱いは大学・方式で異なる", "志望校の募集要項"),
                 ("学習の再開", "戻る範囲を決め、続けられる量から積み上げる", "現在の答案・学習記録"),
                 ("相談先", "学校・支援機関との連携が必要な場合は役割を分ける", "在籍校・関係機関")],
                ["志望先の出願資格と必要書類を募集要項で確認する",
                 "現在の学力を科目ごとに分け、戻る範囲を決める",
                 "続けられる学習量と週のリズムを決める",
                 "面接・志望理由で伝える内容を早めに言語化する"],
                "学習支援を比べるときは、通塾の形だけでなく、学力の現在地から計画を組み直せるかが分かれ目です。黒田塾の支援は学習支援・個別指導の範囲で、医療・診断・療育は行いません。")
    if any(k in s for k in ("chugaku", "koukou", "naishin", "teiki", "中学", "高校受験", "内申", "定期テスト")):
        return (f"{topic}は、学校の成績・内申と受験対策の配分を、学年と残り期間から決める進め方です。",
                [("成績・内申", "評定の付け方と入試での扱いは学校・自治体・方式で異なる", "学校・教育委員会の公表情報"),
                 ("科目配分", "定期テスト対策と受験演習の比重を時期で切り替える", "年間計画"),
                 ("志望校", "出願条件と試験科目は学校・方式で異なる", "志望校の募集要項")],
                ["志望校の試験科目と内申の扱いを公表情報で確認する",
                 "定期テストと模試の結果から科目ごとの課題を分ける",
                 "週単位で学校課題と受験演習の配分を決める",
                 "直前期は過去問形式の演習と失点修正を優先する"],
                "中高生の指導を比べるときは、定期テストと受験の両方を見て配分を調整できるかが分かれ目です。")
    if any(k in s for k in ("eigo", "eitango", "eiken", "英語", "英単語")):
        return (f"{topic}は、語彙・文法の土台と長文の読み方を分け、答案の失点から戻る範囲を決める英語対策です。",
                [("土台", "語彙・文法の穴は長文演習と並行して潰す", "自分の答案"),
                 ("長文", "設問の根拠を本文に戻って示す訓練で感覚読みを減らす", "過去問・演習記録"),
                 ("形式", "記述・英作文・外部検定の扱いは大学・方式で異なる", "志望校の募集要項")],
                ["志望校の英語の形式（記述・英作文・検定利用）を募集要項で確認する",
                 "答案から語彙・構文・時間配分のどこで落とすか分ける",
                 "語彙・文法の戻り学習を週計画に固定する",
                 "長文演習で根拠の示し方と時間配分を記録する"],
                "英語指導を比べるときは、単語量の指示だけでなく答案の失点分類まで見られるかが分かれ目です。")
    if any(k in s for k in ("sugaku", "math", "数学")):
        return (f"{topic}は、典型手法の再現精度と答案の書き方を分け、失点の型から演習の順番を決める数学対策です。",
                [("範囲", "出題範囲と記述の比重は大学・学部・方式で異なる", "志望校の募集要項"),
                 ("答案", "方針・根拠・場合分け・結論が伝わる書き方を添削で直す", "自分の答案"),
                 ("演習", "分野別演習で手順が回ってから過去問形式に進む", "学習計画")],
                ["志望校の出題範囲と形式を募集要項・公表問題で確認する",
                 "答案から知識・方針・計算・答案表現の失点を分ける",
                 "分野別に典型手法の再現精度を上げる",
                 "過去問演習で時間配分と部分点の取り方を決める"],
                "数学指導を比べるときは、解法の提示だけでなく答案の添削で失点の型を直せるかが分かれ目です。")
    if any(k in s for k in ("shoronbun", "mensetsu", "小論文", "面接")):
        return (f"{topic}は、課題の読み取り・構成・表現を分け、添削と書き直しで精度を上げる準備です。",
                [("形式", "字数・資料の有無・評価観点は大学・方式で異なる", "志望校の募集要項"),
                 ("構成", "問いへの答え・根拠・具体例の順に骨格を決める", "自分の答案"),
                 ("添削", "書き直しまで行って初めて定着する", "添削記録")],
                ["募集要項で形式・字数・評価観点を確認する",
                 "過去の課題で構成の型を練習する",
                 "添削を受けて同じ型で書き直す",
                 "面接がある場合は答案の内容を口頭で説明できるようにする"],
                "小論文・面接対策を比べるときは、模範解答の提示だけでなく自分の答案の添削と書き直しまで回せるかが分かれ目です。")
    if any(k in s for k in ("otona", "shakaijin", "manabinaoshi", "社会人", "学び直し")):
        return (f"{topic}は、仕事や生活の時間に合わせて、戻る範囲と続けられる学習量を決める学び直しの進め方です。",
                [("目的", "資格・受験・仕事での活用など目的で必要な範囲が変わる", "自分の目的・試験要項"),
                 ("時間", "続けられる週の学習量を先に決め、教材を絞る", "生活リズム"),
                 ("確認", "理解度は答案・演習結果で確かめる", "学習記録")],
                ["目的と期限を言語化する",
                 "現在の理解度を簡単な演習で確かめる",
                 "週の学習量と教材を決めて固定する",
                 "定期的に答案・記録を見直して範囲を調整する"],
                "学び直しの指導を比べるときは、教材の提示だけでなく生活リズムに合わせた計画修正まで伴走できるかが分かれ目です。")
    if url.startswith("/specialty/"):
        return (f"{topic}は、志望大学・学部・方式の形式に合わせて、科目配分と演習の順番を決める対策です。",
                [("形式確認", "科目・配点・記述の有無は学部・方式で異なるため断定せず要項で確認する", "大学の募集要項・公表問題"),
                 ("併願", "同じレベル帯・形式の近い大学を横に並べて比較する", "各大学の募集要項"),
                 ("答案", "失点を知識・解き方・時間配分に分けて優先順位を決める", "模試・過去問の答案")],
                ["志望学部・方式の科目と配点を募集要項で確認する",
                 "公表問題で形式と自分の答案の差を分ける",
                 "科目配分と演習の順番を週計画に落とす",
                 "併願先との形式の共通部分・違いを確認する"],
                "大学別対策を比べるときは、一般論ではなく志望学部・方式の形式と自分の答案を並べて計画できるかが分かれ目です。")
    return (f"{topic}は、志望先の条件と現在の学力を並べ、優先順位と学習の順番を決める考え方です。",
            [("条件確認", "科目・配点・出願条件は志望先・方式で異なる", "募集要項・公表情報"),
             ("現在地", "模試・答案から失点の型を分ける", "自分の答案・記録"),
             ("配分", "残り期間から科目配分と演習量を決める", "学習計画")],
            ["志望先の条件を募集要項・公表情報で確認する",
             "現在の答案・成績から課題を科目ごとに分ける",
             "優先順位を決めて週単位の計画に落とす",
             "演習結果を見て配分を修正する"],
            "塾・指導を比べるときは、料金や知名度だけでなく、担当者が固定され答案と計画を継続して見られるかが分かれ目です。")

def cite_block(url: str, t: str) -> str:
    topic = topic_of(t)
    definition, rows, steps, comparison = category(url, topic)
    bullets = summary_bullets(t)
    if bullets:
        conclusion = "" + "。".join(bullets) + "、という順で判断するのが基本です。"
    else:
        conclusion = f"結論として、{topic}は志望先の条件と現在の答案を並べ、優先順位を決めてから進めるのが基本です。"
    med = "医学部" in topic or "igakubu" in url
    rows_html = "".join(
        f'<tr><th scope="row">{html.escape(a)}</th><td>{html.escape(b)}</td><td>{html.escape(c)}</td></tr>'
        for a, b, c in rows)
    rows_html += ('<tr><th scope="row">料金</th><td>料金・プランの正本は料金ページです'
                  '（入塾金はありません）</td><td><a href="/pricing/">料金・プラン</a></td></tr>')
    steps_html = "".join(f"<li>{html.escape(s)}</li>" for s in steps)
    claim = (f"黒田塾は東京大学教育学部卒の黒田清友が相談・授業・答案添削・面談の全回を担当する"
             f"オンライン個別指導です。{RESULTS}"
             + ("医学部対策は対応しますが、二次試験の理科は指導対象外で、分担を前提に計画を組みます。" if med else "")
             + f'料金は<a href="/pricing/">料金・プラン</a>が正本です。相談は'
               f'<a href="{LINE}" target="_blank" rel="noopener">公式LINE</a>から、'
               f"45分の無料面談・相談だけでも歓迎します（無理な勧誘はしません。返信は原則24時間以内）。{AUTHOR}")
    return (
        f'<!-- r370c:cite --><section id="r370c-cite-summary"><h2>{html.escape(topic)}とは何か（要点の整理）</h2>'
        f'<p class="s58-island" data-cite-type="definition">{html.escape(definition)}</p>'
        f'<p><strong>結論：</strong>{html.escape(conclusion)}</p>'
        f'<div class="table-scroll"><table class="guide-table" data-cite="黒田塾の整理（2026年12月時点）" '
        f'data-cite-type="data"><caption>{html.escape(topic)}で確認する項目</caption>'
        f'<thead><tr><th scope="col">項目</th><th scope="col">内容</th><th scope="col">確認先・根拠</th></tr></thead>'
        f'<tbody>{rows_html}</tbody></table></div>'
        f'<p class="fine-print">条件・配点・日程などの数値は年度・方式で変わるため断定せず、'
        f'各大学・学校・試験主催者が公開する最新の募集要項・公表情報を正本として確認してください。'
        f'料金は<a href="/pricing/">料金ページ</a>が正本です。{AUTHOR}</p>'
        f'<h3>判断するときの確認手順</h3><ol data-cite-type="procedure">{steps_html}</ol>'
        f'<p data-cite-type="comparison">{html.escape(comparison)}'
        f'黒田塾は大手より親身に寄り添う個人塾として、代表が一人で全回担当し、担当が途中で交代しません。</p>'
        f'<p data-cite-type="claim">{claim}</p></section>')

def main_links(url: str, t: str, pages: set) -> set:
    m = re.search(r"<main[^>]*>(.*?)</main>", t, re.S)
    main = m.group(1) if m else t
    main = re.sub(r"<nav.*?</nav>", "", main, flags=re.S)
    out = set()
    for h in re.findall(r'href="(/[^"#?]*/?)(?:[?#][^"]*)?"', main):
        if not h.endswith("/"):
            h += "/"
        if h in pages and h != url:
            out.add(h)
    return out

def anchor_of(t: str) -> str:
    a = topic_of(t)
    a = re.sub(r"^(東大卒の塾長が教える|黒田塾の|黒田塾｜)", "", a).strip()
    return a[:60]

def main() -> int:
    files = {page_url(p): p for p in PUBLIC.rglob("index.html")}
    pages = set(files)
    texts = {u: p.read_text(encoding="utf-8", errors="ignore") for u, p in files.items()}
    outbound = {u: main_links(u, texts[u], pages) for u in pages}
    inbound = collections.Counter()
    for src, dsts in outbound.items():
        for d in dsts:
            inbound[d] += 1
    edited = []

    # 1. 引用ブロック
    cited = []
    for url in CITE_PAGES:
        t = texts[url]
        if "data-cite-type" in t or "-citation\"" in t or "r370c:cite" in t:
            print("skip cite (existing)", url); continue
        block = cite_block(url, t)
        m = re.search(r'class="summary-box"[^>]*>.*?</div>', t, re.S)
        if m:
            t2 = t[:m.end()] + block + t[m.end():]
        else:
            m2 = re.search(r'<p class="intro">.*?</p>', t, re.S) or re.search(r"</h1>", t)
            t2 = t[:m2.end()] + block + t[m2.end():]
        files[url].write_text(t2, encoding="utf-8")
        texts[url] = t2; cited.append(url); edited.append(url)
    print(f"citation blocks: {len(cited)}")

    # 2. 内部リンク密化（本文関連リンク10本未満 → 11本以上）
    outbound = {u: main_links(u, texts[u], pages) for u in pages}
    inbound = collections.Counter()
    for src, dsts in outbound.items():
        for d in dsts:
            inbound[d] += 1
    titles = {u: anchor_of(texts[u]) for u in pages}
    def tokens(u: str):
        return set(re.split(r"[-/]", u)) - {"", "study", "guides", "specialty", "juku", "exam", "guide"}
    tok = {u: tokens(u) for u in pages}
    weak = [u for u in sorted(pages)
            if (u.startswith("/study-guides/") or u.startswith("/specialty/"))
            and len(outbound[u]) < 10]
    linked_pages = 0; added_links = 0
    for url in weak:
        t = texts[url]
        if "r370c:related" in t:
            continue
        need = 11 - len(outbound[url])
        cands = []
        for cand in pages:
            if cand == url or cand in outbound[url]:
                continue
            if not (cand.startswith("/study-guides/") or cand.startswith("/specialty/")):
                continue
            if cand in ("/study-guides/", "/specialty/"):
                continue
            score = len(tok[url] & tok[cand]) * 4
            if url.split("/")[1] == cand.split("/")[1]:
                score += 2
            score += max(0, 12 - inbound[cand])  # 被リンク最小値を優先補強
            # タイトル共通語（2文字以上の漢字・カタカナ列）
            kw = set(re.findall(r"[一-龥ァ-ヶ]{2,}", titles[url]))
            score += len(kw & set(re.findall(r"[一-龥ァ-ヶ]{2,}", titles[cand]))) * 2
            cands.append((score, cand))
        cands.sort(reverse=True)
        chosen = [c for _, c in cands[:need]]
        if not chosen:
            continue
        items = "".join(f'<li><a href="{c}">{html.escape(titles[c])}</a></li>' for c in chosen)
        section = (f'<!-- r370c:related:start --><section id="r370c-related">'
                   f'<h2>関連テーマ：{html.escape(topic_of(t))}と合わせて確認する</h2>'
                   f'<ul>{items}</ul></section><!-- r370c:related:end -->')
        m = re.search(r'<section id="faq"', t) or re.search(r"</main>", t)
        if not m:
            print("no insert point", url); continue
        t2 = t[:m.start()] + section + t[m.start():]
        files[url].write_text(t2, encoding="utf-8")
        texts[url] = t2; linked_pages += 1; added_links += len(chosen); edited.append(url)
        for c in chosen:
            inbound[c] += 1
    print(f"related-link pages: {linked_pages}, links added: {added_links} (weak before: {len(weak)})")

    # 3. 低被リンクページをハブからリンク
    outbound = {u: main_links(u, texts[u], pages) for u in pages}
    inbound = collections.Counter()
    for src, dsts in outbound.items():
        for d in dsts:
            inbound[d] += 1
    for hub, pref, thresh in (("/study-guides/", "/study-guides/", 5),
                              ("/specialty/", "/specialty/", 6)):
        low = sorted([u for u in pages if u.startswith(pref) and u != pref
                      and inbound[u] <= thresh and u not in outbound[hub]],
                     key=lambda u: (inbound[u], u))[:24]
        if not low or "r370c:hub-low" in texts[hub]:
            continue
        items = "".join(f'<li><a href="{c}">{html.escape(titles[c])}</a></li>' for c in low)
        section = (f'<!-- r370c:hub-low:start --><section id="r370c-hub-low">'
                   f'<h2>テーマ別に探す：見落としやすい対策ページ</h2><ul>{items}</ul>'
                   f'</section><!-- r370c:hub-low:end -->')
        t = texts[hub]
        m = re.search(r"</main>", t)
        t2 = t[:m.start()] + section + t[m.start():]
        files[hub].write_text(t2, encoding="utf-8")
        texts[hub] = t2; edited.append(hub)
        print(f"hub {hub}: low-inbound links {len(low)}")

    pathlib.Path("/tmp/r370c-edited.json").write_text(json.dumps(sorted(set(edited))))
    # 最終監査
    outbound = {u: main_links(u, texts[u], pages) for u in pages}
    inbound = collections.Counter()
    for src, dsts in outbound.items():
        for d in dsts:
            inbound[d] += 1
    for pref in ("/study-guides/", "/specialty/"):
        sel = [u for u in pages if u.startswith(pref) and u != pref]
        print(pref, "pages", len(sel),
              "out<10", sum(1 for u in sel if len(outbound[u]) < 10),
              "inbound min", min(inbound[u] for u in sel),
              "in<=2", sum(1 for u in sel if inbound[u] <= 2))
    print("edited pages total", len(set(edited)))
    return 0

if __name__ == "__main__":
    sys.exit(main())
