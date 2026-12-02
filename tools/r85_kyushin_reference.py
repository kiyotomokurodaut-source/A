#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r85: 究進塾の構造分析（~/workspace/seo-sprint/competitor-kyushinjuku-2026-12-02.md）からの転用。
転用した構造：(1) コースページ内の「○○が合わなかった方へ」乗り換え訴求節
             (2) ページ固有FAQの追加（FAQPage JSON-LD同期）
             (3) 悩み系ガイドからピラーへの流入リンク
対象は表示ゼロの3ピラー（早慶・京大・関関同立）と、悩み系ガイド2本。
新規性タイプ：状況別分岐（検索者の状況の言語化）。
実績の新規主張はしない（ピラーごとの合格実績は謳わない）。料金は /pricing/ 正本どおり。
title/description は変更しない（CTR A/B計画と競合させない）。
"""
import html as htmlmod
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
PUB = ROOT / "public"

LINE_LINE = "まずは無料相談で、相談だけでも歓迎します（無理な勧誘はしません。原則24時間以内に返信します）。"
PRICE_LINE = "料金は継続受講5プラン（面談＋授業・週1回は月額54,990円など）で、入塾金はいただいていません。金額と内容は<a href=\"/pricing/\">料金ページ</a>が正本です。"

def load(path):
    p = PUB / path
    return p, p.read_text(encoding="utf-8")

def save(p, t, label):
    p.write_text(t, encoding="utf-8")
    print(label, "ok")

def append_before_main(path, block, label):
    p, t = load(path)
    marker = block.split('"')[1]
    if marker in t:
        raise SystemExit(f"[NG] {label}: already present")
    if t.count("</main>") != 1:
        raise SystemExit(f"[NG] {label}: main count")
    save(p, t.replace("</main>", block + "</main>", 1), label)

def add_faq(path, q_html, a_html, label):
    p, t = load(path)
    if "r85-faq" in t:
        raise SystemExit(f"[NG] {label}: already r85 faq")
    m = re.search(r'<section id="faq">.*?</section>', t, re.S)
    if not m:
        raise SystemExit(f"[NG] {label}: no faq section")
    new_qa = ('<details class="answer-box" data-r85-faq="1"><summary>' + q_html + "</summary>"
              "<p>" + a_html + "</p></details>")
    seg = m.group(0)
    t = t.replace(seg, seg[:-len("</section>")] + new_qa + "</section>", 1)
    # FAQPage JSON-LD を可視Q&Aで再構築（r83と同方式）
    faq_seg = re.search(r'<section id="faq">(.*?)</section>', t, re.S).group(1)
    def text_of(fr):
        x = re.sub(r"<br\s*/?>", " ", fr)
        x = re.sub(r"<[^>]+>", "", x)
        return re.sub(r"\s+", " ", htmlmod.unescape(x)).strip()
    qa = [{"@type": "Question", "name": text_of(q),
           "acceptedAnswer": {"@type": "Answer", "text": text_of(a)}}
          for q, a in re.findall(r'<details class="answer-box"[^>]*><summary>(.*?)</summary>(.*?)</details>', faq_seg, re.S)]
    print(label, "visible FAQ:", len(qa))
    found = False
    for sm in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        if '"FAQPage"' not in sm.group(1):
            continue
        data = json.loads(sm.group(1))
        nodes = data.get("@graph", [data])
        for node in nodes:
            if node.get("@type") == "FAQPage":
                node["mainEntity"] = qa
                found = True
        if found:
            new_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
            t = t.replace(sm.group(1), new_json, 1)
            break
    if not found:
        raise SystemExit(f"[NG] {label}: FAQPage node not found")
    save(p, t, label + " faq+ld")

# ---- 1. 乗り換え訴求節（3ピラー） ----
append_before_main("specialty/sokei-juku/index.html",
 '<section id="r85-sokei-norikae"><h2>大手予備校や映像授業で、早慶対策が伸び悩んでいる方へ</h2>'
 "<p>早慶対策が伸び悩む原因は、努力量ではなく配分のずれにあることが少なくありません。早稲田と慶應は、同じ大学の中でも学部が変われば英語の形式も小論文の扱いも変わります。ところが集団講座は「早慶レベル」という一括りのカリキュラムで進むため、志望学部の形式に合わない演習に時間を使い続けてしまう構造があります。映像授業も、視聴して理解したつもりでも、答案の添削と「今週はどの学部形式に時間を割くか」の判断は自分に残ります。</p>"
 "<p>黒田塾では、志望学部と入試方式を先に確定させ、その形式に合わせて過去問の答案の添削と週単位の配分を組み替えます。担当は、東京大学教育学部卒の代表・黒田清友が最初から最後まで一人で務めます。大手予備校に通いながらの併用も可能です。映像授業との付き合い方は<a href=\"/study-guides/eizo-jugyo-tsukiaikata/\">映像授業の活用ガイド</a>、集団の進度についていけない場合の立て直しは<a href=\"/study-guides/juku-tsuiteikenai/\">塾についていけない場合のガイド</a>も確認できます。" + PRICE_LINE + LINE_LINE + "</p></section>",
 "sokei norikae")

append_before_main("specialty/kyodai/index.html",
 '<section id="r85-kyodai-norikae"><h2>集団指導や映像授業で、京大の記述対策に不安がある方へ</h2>'
 "<p>京大の個別学力検査は記述・論述が中心で、書いた答案の精度がそのまま得点になります。「解説を読んで分かる」ことと「制限時間内に、根拠を書いて答案を完成できる」ことは別の力です。映像授業や参考書中心の学習では、インプットは進んでも、自分の答案を第三者に直される往復が起きにくく、記述の穴に気づく機会が遅れます。集団指導でも、添削が任意提出の形だと、忙しい時期ほど答案を出す本数が減っていきます。</p>"
 "<p>黒田塾では、志望学部の配点から共通テストと二次試験の配分を決め、答案の添削と週単位の計画を同じ担当者で往復させます。担当は、東京大学教育学部卒の代表・黒田清友が最初から最後まで一人で務めます。京大の出題の特徴は<a href=\"/study-guides/kyodai-tokushoku/\">京大の特色ガイド</a>、映像授業で補いにくい部分は<a href=\"/study-guides/eizo-jugyo-tsukiaikata/\">映像授業の活用ガイド</a>も確認できます。" + PRICE_LINE + LINE_LINE + "</p></section>",
 "kyodai norikae")

append_before_main("specialty/kankandoritsu/index.html",
 '<section id="r85-kankandoritsu-norikae"><h2>集団塾で関関同立対策が伸び悩んでいる方へ</h2>'
 "<p>関関同立対策が伸び悩む原因の一つは、4大学の形式の違いが一括りにされることです。関西大学・関西学院大学・同志社大学・立命館大学は、英語の形式も配点も大学ごとに異なりますが、集団塾の講座は「関関同立レベル」でまとめられやすく、第一志望の形式への配分がずれたまま演習が進みます。関西以外にお住まいの場合は、関関同立に絞った講座自体が近くにないこともあります。</p>"
 "<p>黒田塾では、第一志望の大学の形式を起点に計画を組み、残り3大学は差分だけを上乗せします。指導はオンラインで全国対応し、担当は東京大学教育学部卒の代表・黒田清友が最初から最後まで一人で務めます。集団の進度についていけない場合の立て直しは<a href=\"/study-guides/juku-tsuiteikenai/\">塾についていけない場合のガイド</a>、関東の私大との併願は<a href=\"/specialty/march/\">MARCH対策の塾</a>も確認できます。" + PRICE_LINE + LINE_LINE + "</p></section>",
 "kankandoritsu norikae")

# ---- 2. FAQ追加（3ピラー、各1問） ----
add_faq("specialty/sokei-juku/index.html",
 "集団塾の早慶対策講座についていけません。何から見直せばよいですか？",
 "まず、つまずきを「志望学部の形式とのずれ」「基礎の穴」「演習の配分」の3つに分けて確認してください。講座の進度に追いつくこと自体を目的にすると、志望学部で実際に出る形式の演習が後回しになります。志望学部の過去問で失点している箇所を特定し、そこから逆算して講座の使い方と自習の配分を組み替えるのが順序です。黒田塾では大手予備校との併用も可能で、講座は土台として使い、形式別の演習と答案の確認を上乗せする分け方ができます。",
 "sokei")

add_faq("specialty/kyodai/index.html",
 "映像授業と参考書で勉強してきました。記述対策が足りているか、どう判断できますか？",
 "判断の基準は、志望学部の過去問を制限時間どおりに解き、根拠まで書いた答案を完成できるかです。解説を読んで理解できることと、時間内に答案を書けることは別の力で、後者は書いた答案を添削で直す往復がないと身につきにくい部分です。まずは1年分を時間を計って書き、書けなかった箇所が「知らない」「気づかない」「表現できない」のどれに当たるかを確認してください。黒田塾では、その答案の確認から配分を組み立てます。",
 "kyodai")

add_faq("specialty/kankandoritsu/index.html",
 "集団塾に通っていますが、関関同立の対策が手薄だと感じます。併用できますか？",
 "できます。集団塾のカリキュラムは基礎の土台として使い、第一志望の大学の形式に合わせた演習と答案の確認を黒田塾で上乗せする分け方が可能です。4大学すべてを同じ進め方で対策すると配分がずれるため、第一志望の形式を起点に、残りの大学は差分だけを補います。併用する場合は、塾の講座と重複する演習を減らし、週の学習量が過剰にならないよう計画の段階で調整します。",
 "kankandoritsu")

# ---- 3. 悩み系ガイドからピラーへの流入リンク ----
PILLARS = ('<a href="/todai-juku/">東大対策の塾</a>、<a href="/specialty/kyodai/">京大対策の塾</a>、'
           '<a href="/specialty/sokei-juku/">早慶対策の塾</a>、<a href="/specialty/march/">MARCH対策の塾</a>、'
           '<a href="/specialty/kankandoritsu/">関関同立対策の塾</a>')

append_before_main("study-guides/juku-tsuiteikenai/index.html",
 '<section id="r85-tsuiteikenai-pillars"><h2>志望校のグループが決まっている場合は、大学群別の対策ページで配分を確認する</h2>'
 "<p>ついていけない原因が、自分の理解不足ではなく「志望校の形式と、今の学習の配分がずれていること」にある場合は、塾の使い方の見直しとあわせて、志望校群ごとの形式と配分を確認してください。黒田塾は大学群別の対策ページを用意しています：" + PILLARS + "。どのページも、担当は東京大学教育学部卒の代表・黒田清友が一人で務めます。" + LINE_LINE + "</p></section>",
 "tsuiteikenai pillars")

append_before_main("study-guides/eizo-jugyo-tsukiaikata/index.html",
 '<section id="r85-eizo-pillars"><h2>映像授業で補いにくい添削と計画は、志望校群別のページで確認する</h2>'
 "<p>映像授業で補いにくいのは、答案の添削と、週単位で「どの形式に時間を割くか」の配分の判断です。この2つは志望校のグループによって形が変わるため、大学群別の対策ページで、形式に合わせた添削と計画の置き方を確認してください：" + PILLARS + "。どのページも、担当は東京大学教育学部卒の代表・黒田清友が一人で務めます。" + LINE_LINE + "</p></section>",
 "eizo pillars")

print("r85 done")
