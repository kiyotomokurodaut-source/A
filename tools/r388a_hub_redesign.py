#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r388a ハブ再設計（ウェーブA）。

1. /specialty/ をリンク集積（本文776リンク）から4軸ハブへ再設計する。
   大学群／地域（/area/へ寄せる）／試験種別／状況別。本文リンク20〜40本、
   パンくず3階層＋BreadcrumbList、「第◯弾」見出しと駅名H3混入を解消。
2. 全ページの読者向け「第◯弾」表記（見出し・本文）を撤去する。
3. 大学群ハブ7本の骨格を点検し、不足する4本
   （関関同立・日東駒専・成成明学獨國武・旧帝大）に対象大学／科目／方式／
   併願の入口セクションを追加する。東大・早慶・MARCHは既存で充足を確認。
4. /specialty/ のリンク削減で被リンクが4未満に落ちるページへ、
   docs/internal-link-rules.md の優先順位で関連ページから1本ずつ補填する。

地域ページのURL移転（/specialty/<県>/ → /area/）は行わない。47都道府県＋
駅・市区町村ページの301一括移転は取りこぼし確認が別ウェーブ規模のため、
今回はリンク導線だけを /area/ に寄せる（診断の許容範囲）。
"""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-12-21"
SITE = "https://kurodaschool.jp"

# ---------------------------------------------------------------- specialty

SPECIALTY_MAIN = """<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li><a href="/daigaku-juken/">大学受験</a></li><li aria-current="page">大学受験の専門対策</li></ol></nav>
<h1>東大・早慶・MARCHに強い黒田塾の専門対策。志望校ごとに、出題傾向から逆算する。</h1>
<p class="intro">同じ「英語の勉強」でも、志望校が違えば、やるべきことは変わります。長文の分量、記述の有無、知識問題の深さ、時間配分の厳しさは、大学ごと、学部ごとにまったく異なるからです。黒田塾の専門対策は、志望校の出題傾向を起点に学習計画を組み立てる個別指導です。東京大学教育学部を卒業した黒田清友が、計画から答案添削までを直接担当します。</p>
<p class="byline">指導・執筆：<a href="/about/">黒田清友</a>｜東京大学教育学部卒｜公開日：<time datetime="2026-11-24">2026年11月24日</time> ｜ 更新日：<time datetime="2026-12-21">2026年12月21日</time></p>
<section id="cite-summary"><h2>大学別の専門対策とは何か（要点の整理）</h2><p class="s58-island summary-box" data-cite-type="definition">専門対策は、志望大学・学部の配点と形式から逆算する個別指導です。</p><p><strong>結論：</strong>同じ科目でも大学・学部ごとに配点・形式・時間配分が違うため、対策は志望校の出題傾向を起点に組み立てます。このページは専門対策全体の入口で、大学群・地域・試験種別・状況別の4つの軸から、自分の条件に合う対策ページへ進めます。大学別・学部別・科目別の細かいページは、各大学群ハブと各大学ページからたどれます。</p>
<div class="table-scroll"><table class="guide-table" data-cite="黒田塾の整理（2026年12月時点）" data-cite-type="data"><caption>専門対策ページの探し方（4つの軸）</caption><thead><tr><th scope="col">軸</th><th scope="col">こんな人向け</th><th scope="col">入口</th></tr></thead><tbody>
<tr><th scope="row">大学群</th><td>志望校の目安が決まっている</td><td>下の「大学群から探す」</td></tr>
<tr><th scope="row">地域</th><td>住んでいる場所から相談したい</td><td>下の「地域から探す」（対応エリアの正本は /area/）</td></tr>
<tr><th scope="row">試験種別</th><td>共通テスト・推薦・小論文など方式が決まっている</td><td>下の「試験種別から探す」</td></tr>
<tr><th scope="row">状況別</th><td>不登校・浪人・部活など事情に合わせて進めたい</td><td>下の「状況別に探す」</td></tr>
<tr><th scope="row">料金</th><td>志望校によって料金は変わらない。月額24,000円から、入塾金なし</td><td><a href="/pricing/">料金ページ</a></td></tr>
</tbody></table></div></section>
<section id="why"><h2>なぜ「専門対策」が必要か</h2>
<p>大学受験の勉強は、科目名が同じでも中身が同じではありません。英語ひとつ取っても、長文読解の分量、英作文の有無、文法・語彙の知識問題の深さ、リスニングの比重は大学ごとに違います。国語では現代文の記述量と古文・漢文の出題範囲が分かれ、社会では論述を求める大学と知識の正確さで差がつく大学があります。配点の比重が違えば、同じ1時間の使い道も変わります。</p>
<p>汎用的な勉強法は土台づくりには有効ですが、志望校が決まった段階では「その大学の形式で、制限時間内に、合格に必要な得点を取る」練習へ切り替える必要があります。専門対策とは、志望校の配点と形式から逆算して、科目ごとの到達目標、過去問演習の順番、答案の直し方を決めることです。黒田塾では、第一志望を軸に併願校の傾向の近さも見ながら、科目ごとに優先順位をつけて計画を組みます。</p>
<p>志望校がまだ固まっていない段階でも、専門対策の考え方は使えます。大学群ごとの出題の違いを知っておくと、高1・高2の基礎固めの順番を決めやすくなり、高3で過去問演習に入ったときの効率が変わります。逆に、形式を知らないまま基礎だけを積むと、直前期に「解き方の練習」が間に合わないことがあります。</p></section>
<section id="roles"><h2>黒田塾の専門対策は、3つを同じ担当者が見る</h2>
<p>黒田塾は大手より、親身に寄り添う個人塾です。面談・授業・答案添削を代表の黒田清友一人が担当するため、診断で見えた弱点がそのまま計画と添削に反映されます。担当が分かれている塾では起きやすい「面談で決めたことが授業に伝わらない」というずれがありません。</p>
<h3>傾向分析と現在地の診断</h3>
<p>志望校の配点・形式・時間配分を確認し、いまの答案と模試の結果から、科目ごとに「あと何を、どの順番で伸ばすか」を整理します。合格最低点などの公表値は、大学が公表している範囲で確認し、公表されていない数値は推測で扱いません。募集要項は年度で変わるため、出願方式や科目選択は最新の要項で確認する前提で計画を立てます。</p>
<h3>科目別の学習計画</h3>
<p>診断をもとに、週単位でやることを決めます。基礎固めの時期は参考書と演習の配分を、過去問演習の時期は解く年数と直しの順番を、科目ごとに分けます。学校の授業や大手予備校と併用する場合も、足りている部分と不足している部分を分けて、黒田塾で見る範囲を絞ることができます。</p>
<h3>過去問演習と答案添削</h3>
<p>記述・論述・小論文の答案は、採点基準に照らして「どこで点が落ちているか」が分かる形で返します。答えの正誤だけでなく、設問の読み取り、根拠の置き方、時間配分の判断まで含めて直すことで、同じ失点を繰り返さないようにします。添削はオンラインで完結し、答案は撮影して共有します。</p></section>
<section id="by-group"><h2>大学群から探す</h2>
<p>志望校の目安が決まっている場合は、大学群ハブから進むのが近道です。各ハブには、対象大学への入口、科目別の対策、推薦・共通テスト利用などの方式、併願の組み方がまとまっています。大学別・学部別の細かいページは、各ハブと各大学ページからたどれます。</p>
<ul>
<li><a href="/online-juku/todai/">オンライン塾で東大を目指す</a>：科類選びと併願、科目別の到達目標から決める</li>
<li><a href="/online-juku/sokei/">オンライン塾で早慶を目指す</a>：早稲田・慶應は学部ごとの配点と方式で分ける</li>
<li><a href="/online-juku/march/">オンライン塾でMARCHを目指す</a>：明治・青山学院・立教・中央・法政の形式差と併願設計</li>
<li><a href="/online-juku/kankandoritsu/">オンライン塾で関関同立を目指す</a>：関西・関西学院・同志社・立命館の方式と科目の共通化</li>
<li><a href="/online-juku/nittokomasen/">オンライン塾で日東駒専を目指す</a>：日本・東洋・駒澤・専修の学部ごとの方式確認から</li>
<li><a href="/online-juku/seiseimeigaku/">オンライン塾で成成明学獨國武を目指す</a>：成蹊・成城・明治学院・獨協・國學院・武蔵の対策</li>
<li><a href="/online-juku/kyutei/">オンライン塾で旧帝大を目指す</a>：北海道・東北・東京・名古屋・京都・大阪・九州の共通テストと二次試験</li>
<li><a href="/online-juku/igakubu/">オンライン塾で医学部を目指す</a>：医学部対策は可能ですが、二次試験の理科は除きます</li>
</ul></section>
<section id="by-area"><h2>地域から探す</h2>
<p>黒田塾は教室を持たない完全オンラインの個別指導で、全国47都道府県から受講できます。住んでいる地域から探したい場合は、対応エリアの正本ページに都道府県別・都市別の入口をまとめています。地域によって指導内容や料金が変わることはありません。</p>
<ul>
<li><a href="/area/">対応エリア（全国47都道府県）</a>：都道府県別・都市別のページ一覧はこちら</li>
<li><a href="/area/tokyo-23ku/">東京23区のオンライン塾</a></li>
<li><a href="/area/osaka/">大阪のオンライン塾</a></li>
<li><a href="/area/nagoya/">名古屋のオンライン塾</a></li>
<li><a href="/area/fukuoka/">福岡のオンライン塾</a></li>
</ul></section>
<section id="by-exam"><h2>試験種別から探す</h2>
<p>受ける方式が決まっている場合は、方式別のページから進めます。一般選抜の科目対策は大学群ハブ側に、共通テスト・推薦・小論文は方式側にまとめています。出願資格や提出書類は大学・年度で変わるため、各ページの確認手順に沿って最新の募集要項で確かめてください。</p>
<ul>
<li><a href="/specialty/kyotsu-test/">共通テスト専門対策</a>：科目選択と自己採点後の出願判断まで</li>
<li><a href="/suisen/">推薦・総合型選抜の対策</a>：出願資格・志望理由書・小論文・面接の確認手順</li>
<li><a href="/specialty/shoronbun/">小論文専門対策</a>：学部系統ごとの課題文の読み方と書き方</li>
<li><a href="/hikaku/erabikata-daigaku/">大学受験の塾の選び方</a>：大学群・方式に合う塾の比べ方</li>
</ul></section>
<section id="by-situation"><h2>状況別に探す</h2>
<p>勉強の進め方は、置かれた状況でも変わります。不登校・通信制からの受験、浪人・再受験、部活との両立など、事情に合わせた進め方のページを用意しています。黒田塾は不登校の生徒と発達障害のある生徒への学習支援も行っています（学習支援・個別指導の範囲で、医療・診断・療育の専門性を謳うものではありません）。</p>
<ul>
<li><a href="/online-juku/futoko/">不登校・通信制から大学受験を目指す</a></li>
<li><a href="/online-juku/ronin/">浪人生のオンライン塾</a></li>
<li><a href="/online-juku/bukatsu-online/">部活と両立するオンライン塾</a></li>
<li><a href="/online-juku/shakaijin/">社会人の学び直し・再受験</a></li>
<li><a href="/specialty/tenjuku/">転塾を考えている方へ</a></li>
<li><a href="/daigaku-juken/juku-nashi/">塾なしで大学受験を進める</a></li>
</ul></section>
<section id="results"><h2>合格実績と指導体制</h2>
<p>累計指導人数は50人以上で、合格実績は東大・早稲田・慶應・明治・法政・医学部・南山中学・難関中学・外国語大学など多数です（明治・法政は推薦入試での合格実績を含みます）。人数・年度の内訳は公表しておらず、合格を保証するものではありません。指導は東京大学文科二類に入学し教育学部を卒業した黒田清友が、面談・授業・答案添削の全回を担当します。</p></section>
<section id="pricing"><h2>料金について</h2>
<p>継続受講は5プランで、面談のみ月額24,000円、授業のみ週1回30,000円、面談＋授業は週1回54,990円・週2回79,990円・週3回104,990円です（いずれも税込・月4セット、入塾金なし）。志望校や地域によって料金は変わりません。単発の答案添削やスポット相談だけの利用もできます。詳しくは<a href="/pricing/">料金ページ</a>をご覧ください。</p></section>
<section id="faq"><h2>専門対策についてよくある質問</h2>
<details class="answer-box"><summary>志望校が複数ある場合も、専門対策はできますか？</summary><p>はい。第一志望を軸に、出題傾向が近い併願校を組み合わせる設計にします。傾向が大きく異なる大学同士の場合は、科目ごとに優先順位をつけ、過去問演習の配分を決めてから進めます。</p></details>
<details class="answer-box"><summary>大手予備校に通いながら利用できますか？</summary><p>はい。黒田塾には面談のみの学習管理プランがあり、現在の塾の授業はそのままに、志望校に向けた計画の調整と答案の確認だけを追加できます。診断の段階で、現在の塾で足りている部分と不足している部分を分けて整理します。</p></details>
<details class="answer-box"><summary>専門対策は高1・高2から始める意味がありますか？</summary><p>あります。早い時期は過去問を急ぐのではなく、志望校の出題形式を知ったうえで、英語・数学・国語の基礎をどの順番で固めるかを決めることが中心になります。形式を知っているかどうかで、高3での過去問演習の効率が変わります。</p></details>
<details class="answer-box"><summary>オンラインだけでも専門対策はできますか？</summary><p>はい。オンラインで全国から相談できます。答案の共有方法や通話環境は受講前に確認します。記述・論述の添削もオンラインで完結します。</p></details>
</section>
<div class="cta-box"><h2>志望校に向けた、いま最優先の一手を決める。</h2><p>45分の無料相談（オンライン）で、志望校、いまの成績、次の7日を整理します。相談だけでも歓迎で、無理な勧誘はしません。公式LINEには原則24時間以内に返信します。</p><a class="btn btn-line" data-line-cta="specialty-line" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a><p><a href="/contact/">45分の無料相談の申し込み方法を見る</a></p></div>
<p class="editor-note"><a href="/about/#editorial-policy">教材の編集方針・誤りの連絡窓口</a></p>
<aside class="author-box" aria-label="著者プロフィール"><img src="/profile.jpg" alt="黒田清友（黒田塾代表）" width="96" height="96" loading="lazy"/><p><strong>著者・監修：<a href="/about/">黒田清友</a></strong>（黒田塾代表）</p><p>東京大学文科二類に入学し、東京大学教育学部を卒業。「みんなの学校新聞」で教育コラム【東大卒 黒田塾長と考える 学びの進め方】を連載中。中学受験から大学受験まで、個別授業・学習計画・答案添削を代表一人が担当します。合格実績は東大・早稲田・慶應・明治・法政・医学部・南山中学・難関中学・外国語大学など多数、累計指導人数は50人以上です（明治・法政は推薦入試での合格実績を含みます）。人数・年度の内訳は公表しておらず、合格を保証するものではありません。</p></aside>
"""

GROUP_HUB_URLS = [
    "/online-juku/todai/", "/online-juku/sokei/", "/online-juku/march/",
    "/online-juku/kankandoritsu/", "/online-juku/nittokomasen/",
    "/online-juku/seiseimeigaku/", "/online-juku/kyutei/",
    "/online-juku/igakubu/",
]


def rewrite_specialty() -> None:
    path = PUBLIC / "specialty" / "index.html"
    h = path.read_text(encoding="utf-8")
    # author box / editor note tail を温存
    m = re.search(r'(<p class="editor-note">.*?</aside>)', h, re.S)
    tail = m.group(1) if m else ""
    start = h.index('<main class="detail"')
    end = h.index("</main>")
    h = h[:start] + SPECIALTY_MAIN + tail + "\n" + h[end:]
    # 日付更新
    h = h.replace('content="2026-12-20" name="last-modified"',
                  f'content="{TODAY}" name="last-modified"')
    h = h.replace('"dateModified":"2026-12-20"', f'"dateModified":"{TODAY}"')
    # BreadcrumbList を3階層へ、ItemList を本文掲載ハブへ
    ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
    data = json.loads(ld.group(1))
    for node in data["@graph"]:
        if node.get("@type") == "BreadcrumbList":
            node["itemListElement"] = [
                {"@type": "ListItem", "position": 1, "name": "黒田塾",
                 "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": "大学受験",
                 "item": f"{SITE}/daigaku-juken/"},
                {"@type": "ListItem", "position": 3, "name": "大学受験の専門対策",
                 "item": f"{SITE}/specialty/"},
            ]
        if node.get("@type") == "ItemList":
            node["name"] = "大学群別・専門対策ハブ一覧"
            node["numberOfItems"] = len(GROUP_HUB_URLS)
            node["itemListElement"] = [
                {"@type": "ListItem", "position": i + 1, "url": SITE + u}
                for i, u in enumerate(GROUP_HUB_URLS)
            ]
    h = h[:ld.start(1)] + json.dumps(data, ensure_ascii=False,
                                     separators=(",", ":")) + h[ld.end(1):]
    path.write_text(h, encoding="utf-8")
    main = h[h.index("<main"):h.index("</main>")]
    text = re.sub(r"<[^>]+>", "", main)
    print(f"specialty: main links={len(re.findall(chr(34)+'/', main))} "
          f"href total={main.count('href=')} text chars={len(re.sub(r'\\s','',text))}")


# ---------------------------------------------------------------- 第◯弾撤去

def strip_dai(html: str) -> str:
    # （12科目・第81弾追加）→（12科目）
    html = re.sub(r"・第\d+弾[^）]*）", "）", html)
    # （第81弾追加）（第86弾の学習ガイド）→ 削除
    html = re.sub(r"（第\d+弾[^）]*）", "", html)
    # 第91弾の追加ページ（…）→ 関連ページ（…）
    html = re.sub(r"第\d+弾の追加ページ", "関連ページ", html)
    # 第78弾で追加した14本 → 14本 / 第81弾で追加・強化した → 追加・強化した
    html = re.sub(r"第\d+弾で追加した", "", html)
    html = re.sub(r"第\d+弾で", "", html)
    html = re.sub(r"第\d+弾の", "", html)
    html = re.sub(r"第\d+弾", "", html)
    return html


def strip_dai_sitewide() -> int:
    changed = 0
    for p in PUBLIC.rglob("index.html"):
        h = p.read_text(encoding="utf-8")
        if not re.search(r"第\d+弾", h):
            continue
        new = strip_dai(h)
        if new != h:
            p.write_text(new, encoding="utf-8")
            changed += 1
    return changed


# ---------------------------------------------------------------- 大学群ハブ骨格

# 骨格 = 対象大学 / 科目別 / 方式（推薦・共通テスト利用） / 併願・他大学群
HUB_SKELETON = {
    "online-juku/kankandoritsu": (
        "関関同立",
        [("/specialty/kansai/", "関西大学の専門対策"),
         ("/specialty/kwansei-gakuin/", "関西学院大学の専門対策"),
         ("/specialty/doshisha/", "同志社大学の専門対策"),
         ("/specialty/ritsumeikan/", "立命館大学の専門対策")],
        [("/specialty/kankandoritsu-eigo/", "関関同立の英語対策"),
         ("/specialty/kankandoritsu-kokugo/", "関関同立の国語対策"),
         ("/specialty/kankandoritsu-sugaku/", "関関同立の数学対策"),
         ("/specialty/kankandoritsu-shoronbun/", "関関同立の小論文対策")],
        [("/suisen/kansai/", "関西大学の推薦・総合型対策"),
         ("/suisen/kwansei-gakuin/", "関西学院大学の推薦・総合型対策"),
         ("/suisen/doshisha/", "同志社大学の推薦・総合型対策"),
         ("/suisen/ritsumeikan/", "立命館大学の推薦・総合型対策")],
    ),
    "online-juku/nittokomasen": (
        "日東駒専",
        [("/specialty/nihon/", "日本大学の専門対策"),
         ("/specialty/toyo/", "東洋大学の専門対策"),
         ("/specialty/komazawa/", "駒澤大学の専門対策"),
         ("/specialty/senshu/", "専修大学の専門対策")],
        [("/specialty/nitto-komasen-eigo/", "日東駒専の英語対策"),
         ("/specialty/nitto-komasen-kokugo/", "日東駒専の国語対策"),
         ("/specialty/nitto-komasen-sugaku/", "日東駒専の数学対策"),
         ("/specialty/nitto-komasen-shoronbun/", "日東駒専の小論文対策")],
        [("/suisen/", "推薦・総合型選抜の対策ハブ"),
         ("/specialty/kyotsu-test/", "共通テスト専門対策")],
    ),
    "online-juku/seiseimeigaku": (
        "成成明学獨國武",
        [("/specialty/seikei/", "成蹊大学の専門対策"),
         ("/specialty/seijo/", "成城大学の専門対策"),
         ("/specialty/meiji-gakuin/", "明治学院大学の専門対策"),
         ("/specialty/dokkyo/", "獨協大学の専門対策"),
         ("/specialty/kokugakuin/", "國學院大學の専門対策"),
         ("/specialty/musashi/", "武蔵大学の専門対策")],
        [("/specialty/seisei-meigaku-eigo/", "成成明学獨國武の英語対策"),
         ("/specialty/seisei-meigaku-kokugo/", "成成明学獨國武の国語対策"),
         ("/specialty/seisei-meigaku-sugaku/", "成成明学獨國武の数学対策"),
         ("/specialty/seisei-meigaku-shoronbun/", "成成明学獨國武の小論文対策")],
        [("/suisen/", "推薦・総合型選抜の対策ハブ"),
         ("/specialty/kyotsu-test/", "共通テスト専門対策")],
    ),
    "online-juku/kyutei": (
        "旧帝大",
        [("/specialty/hokkaido/", "北海道大学の専門対策"),
         ("/specialty/tohoku/", "東北大学の専門対策"),
         ("/specialty/todai/", "東京大学の専門対策"),
         ("/specialty/nagoya/", "名古屋大学の専門対策"),
         ("/specialty/kyodai/", "京都大学の専門対策"),
         ("/specialty/osaka/", "大阪大学の専門対策"),
         ("/specialty/kyushu/", "九州大学の専門対策")],
        [("/specialty/kyutei-eigo/", "旧帝大の英語対策"),
         ("/specialty/kyutei-kokugo/", "旧帝大の国語対策"),
         ("/specialty/kyutei-sugaku/", "旧帝大の数学対策"),
         ("/specialty/kyutei-shoronbun/", "旧帝大の小論文対策")],
        [("/suisen/kyodai/", "京都大学の推薦・総合型対策"),
         ("/specialty/kyotsu-test/", "共通テスト専門対策")],
    ),
}


def hub_skeleton_section(name, unis, subjects, exams):
    def ul(items):
        return "<ul>" + "".join(
            f'<li><a href="{u}">{t}</a></li>' for u, t in items) + "</ul>"
    return (
        f'<!-- r388a:hub-skeleton --><section id="hub-skeleton">'
        f"<h2>{name}の対策ページの探し方（対象大学・科目・方式）</h2>"
        f"<p>{name}の対策は、大学群として共通する部分と、大学・学部ごとに違う"
        f"配点・形式の部分に分けて進めます。志望大学が決まっている場合は大学別の"
        f"ページへ、苦手科目がはっきりしている場合は科目別のページへ、推薦・"
        f"共通テスト利用を併用する場合は方式別のページへ進んでください。"
        f"出願方式・科目選択は年度で変わるため、最新の募集要項で確認する前提です。</p>"
        f"<h3>対象大学から探す</h3>{ul(unis)}"
        f"<h3>科目別に探す</h3>{ul(subjects)}"
        f"<h3>方式別に探す（推薦・共通テスト利用）</h3>{ul(exams)}"
        f"</section>\n"
    )


def bump_dates(html: str) -> str:
    html = re.sub(r'content="\d{4}-\d{2}-\d{2}" name="last-modified"',
                  f'content="{TODAY}" name="last-modified"', html)
    html = re.sub(r'"dateModified":"\d{4}-\d{2}-\d{2}"',
                  f'"dateModified":"{TODAY}"', html)
    html = re.sub(r'(更新日：<time datetime=")\d{4}-\d{2}-\d{2}(">)'
                  r'\d{4}年\d{1,2}月\d{1,2}日',
                  rf'\g<1>{TODAY}\g<2>2026年12月21日', html)
    return html


def apply_hub_skeletons() -> None:
    for slug, (name, unis, subjects, exams) in HUB_SKELETON.items():
        path = PUBLIC / slug / "index.html"
        h = path.read_text(encoding="utf-8")
        if "r388a:hub-skeleton" in h:
            print(f"{slug}: already applied")
            continue
        section = hub_skeleton_section(name, unis, subjects, exams)
        # FAQ セクションの直前に挿入（なければ cta-box の前）
        anchor = None
        for pat in (r'<section id="faq">', r'<div class="cta-box">'):
            m = re.search(pat, h)
            if m:
                anchor = m.start()
                break
        assert anchor is not None, slug
        h = bump_dates(h[:anchor] + section + h[anchor:])
        path.write_text(h, encoding="utf-8")
        main = h[h.index("<main"):h.index("</main>")]
        print(f"{slug}: skeleton added, main href={main.count('href=')}")


# ---------------------------------------------------------------- 被リンク補填

def page_url(p: Path) -> str:
    rel = p.parent.relative_to(PUBLIC)
    return "/" if str(rel) == "." else f"/{rel}/"


def load_pages() -> dict[str, str]:
    return {page_url(p): p.read_text(encoding="utf-8")
            for p in PUBLIC.rglob("index.html")}


def outbound(html: str) -> set[str]:
    out = set()
    for href in re.findall(r'href="(/[^"#?]*)', html):
        if "." in href.rsplit("/", 1)[-1]:
            continue
        out.add(href if href.endswith("/") else href + "/")
    return out


ANCHOR_TYPES = [
    "{title}の対策ページ",
    "{title}について詳しく見る",
    "あわせて読みたい：{title}",
]


def compensate_inbound(min_inbound: int = 4) -> list[tuple[str, str]]:
    pages = load_pages()
    inbound: Counter = Counter()
    out_map = {}
    for url, h in pages.items():
        out_map[url] = outbound(h)
        for t in out_map[url]:
            if t in pages and t != url:
                inbound[t] += 1
    weak = sorted(u for u in pages if u != "/" and inbound[u] < min_inbound)
    print(f"inbound<{min_inbound}: {len(weak)} pages")
    added = []
    for i, target in enumerate(weak):
        slug = target.strip("/").split("/")[-1]
        parent = "/" + "/".join(target.strip("/").split("/")[:-1]) + "/"
        base = slug.split("-")[0]
        suffix = slug.rsplit("-", 1)[-1]
        # 優先順位: 同一大学他科目 → 同一科目他大学 → 同方式 → 親ハブ
        def rank(u: str) -> int:
            s = u.strip("/").split("/")[-1]
            if u.startswith(parent) and s.startswith(base + "-"):
                return 0
            if u.startswith(parent) and s.endswith("-" + suffix):
                return 1
            if u.startswith(parent):
                return 2
            return 3
        donors = [u for u in pages
                  if u != target and target not in out_map[u]
                  and u != "/specialty/"]
        donors.sort(key=lambda u: (rank(u), -inbound[u], u))
        donor = donors[0]
        title_m = re.search(r"<title>([^<|]+)", pages[target])
        title = title_m.group(1).strip() if title_m else slug
        anchor = ANCHOR_TYPES[i % 3].format(title=title)
        link = f'<a href="{target}">{anchor}</a>'
        h = pages[donor]
        nav = re.search(r'(<nav aria-label="関連ページ"[^>]*>)(.*?)(</nav>)',
                        h, re.S)
        if nav:
            h = h[:nav.end(2)] + link + h[nav.end(2):]
        else:
            h = h.replace("</main>",
                          f'<nav aria-label="関連ページ" class="jump-links">'
                          f"{link}</nav></main>", 1)
        h = bump_dates(h)
        path = PUBLIC / donor.strip("/") / "index.html" \
            if donor != "/" else PUBLIC / "index.html"
        path.write_text(h, encoding="utf-8")
        pages[donor] = h
        out_map[donor].add(target)
        inbound[target] += 1
        added.append((donor, target))
        print(f"  {donor} -> {target} (rank {rank(donor)})")
    return added


if __name__ == "__main__":
    rewrite_specialty()
    n = strip_dai_sitewide()
    print(f"dai-bullet stripped in {n} files")
    apply_hub_skeletons()
    compensate_inbound()
