#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第76弾(1): 47都道府県ページの固有化（テンプレ共通節の差し替え・短縮）。

    python3 tools/s76_pref_unique.py            # 適用（冪等）
    python3 tools/s76_pref_unique.py --check    # 書かずに未適用だけ確認
    python3 tools/s76_pref_unique.py --stats    # 46ページの類似度を表示

背景:
  第75弾で47都道府県ページに独自節を足したが、テンプレート共通部分（約4,700字）が
  大きく、本文の類似度は平均 0.82 前後で横ばいだった。第76弾では <main> を
  都道府県ごとのデータ（課題・受験環境・大学一覧・アクセス・FAQ）から組み直し、
  共通の定型節（対策カード・進め方の表・共通の料金節など）を短い県別の文へ
  置き換える。

データの線引き（第74・75弾と同じ）:
  * 使う事実は tools/prefecture_data_r24.py の公開情報（大学名・所在地・設置区分・
    確認したいこと）と、サイトの料金正本・公表済みの実績だけ。偏差値・合格者数・
    他塾の相場は書かない。
  * 料金は月額・税込・月4セットの5プラン（24,000/30,000/54,990/79,990/104,990円）。
  * 教室・校舎はない（オンライン専業）。オンライン集団・都内対面は応相談。
  * 外部の塾・関係先の名前は出さない。

冪等性: 各ページの <main> に `<!-- s76:pref:<slug> -->` を入れ、同じ入力からは
同じ HTML を生成する。既に同じ内容なら書き換えない。
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"
TODAY = "2026-12-17"
TODAY_JA = "2026年12月17日"

sys.path.insert(0, str(ROOT / "tools"))
import prefecture_data_r24 as D  # noqa: E402

# 大学の専門対策ページがある県（大学名 -> slug）
UNI_PAGE = {
    "北海道": ("hokudai", "北海道大学"),
    "宮城県": ("tohoku", "東北大学"),
    "茨城県": ("tsukuba", "筑波大学"),
    "千葉県": ("chiba", "千葉大学"),
    "神奈川県": ("yokohama-kokuritsu", "横浜国立大学"),
    "愛知県": ("nagoya", "名古屋大学"),
    "石川県": ("kanazawa-daigaku", "金沢大学"),
    "京都府": ("kyodai", "京都大学"),
    "大阪府": ("osaka", "大阪大学"),
    "兵庫県": ("kobe", "神戸大学"),
    "岡山県": ("okayama-daigaku", "岡山大学"),
    "広島県": ("hiroshima-daigaku", "広島大学"),
    "福岡県": ("kyushu", "九州大学"),
}

DEFINITION = "基礎を確実に定着させ、模試で応用できるまで力を広げる独自メソッド"

# 短いFAQ回答は第32弾（seo_deep_fix_r32.py）で補足済み。同じ拡張を再現する。
FAQ_EXPAND = {
    "はい。志望学部の過去問を見て、科目ごとの失点の段階を分けるところから始めます。理科は指導対象外です。":
        "はい。志望学部の過去問を見て、科目ごとの失点の段階を分けるところから始めます。大学二次試験レベルの理科は指導対象外です。",
    "はい。オンラインなので、県内どの地域からでも受講できます。":
        "はい。オンラインなので、県内どの地域からでも受講できます。教室への移動は不要で、通信環境があれば同じ授業を受けられます。",
    "理科は指導対象外です。学校・予備校と分担し、数学・英語・国語の答案確認と計画管理を担当します。":
        "大学二次試験レベルの理科は指導対象外です。学校・予備校と分担し、数学・英語・国語の答案確認と計画管理を担当します。",
    "はい。私立も入試形式と配点に合わせて対策を組みます。":
        "はい。私立も入試形式と配点に合わせて対策を組みます。併願校が多い場合は、共通する出題形式を先に固めます。",
    "はい。オンラインなので県内どこからでも受講できます。":
        "はい。オンラインなので県内どこからでも受講できます。教室への移動は不要で、通信環境があれば同じ授業と添削を受けられます。",
    "はい。高1・高2は基礎の順番を決めるところから始めます。":
        "はい。高1・高2は基礎の順番を決めるところから始めます。志望校が未定でも、教科ごとの優先順位を先に決められます。",
    "理科は指導対象外です。数学・英語の答案確認と計画管理を担当し、理科は学校・予備校と分担します。":
        "大学二次試験レベルの理科は指導対象外です。数学・英語の答案確認と計画管理を担当し、理科は学校・予備校と分担します。",
    "はい。学部ごとの形式と配点を確認したうえで対策を組みます。":
        "はい。学部ごとの形式と配点を確認したうえで対策を組みます。複数学部を併願する場合も、共通する科目から固めます。",
    "はい。志望学部の過去問を見て、科目配分を組みます。":
        "はい。志望学部の過去問を見て、科目配分を組みます。配点と時間配分から、優先する単元を決めます。",
    "はい。学部ごとの形式に合わせて対策を組みます。":
        "はい。学部ごとの形式に合わせて対策を組みます。私立専願でも、配点の高い科目から順に計画を組みます。",
    "はい。志望学部の過去問から、科目配分を組みます。":
        "はい。志望学部の過去問から、科目配分を組みます。出題形式と配点に合わせて、演習の順番まで決めます。",
    "はい。都内の私立も学部ごとの形式に合わせて対策を組みます。":
        "はい。都内の私立も学部ごとの形式に合わせて対策を組みます。併願校の日程も並べて、時期ごとの配分を決めます。",
}


def pick(slug: str, key: str, options: list[str]) -> str:
    h = hashlib.md5(f"{slug}|{key}".encode("utf-8")).hexdigest()
    return options[int(h, 16) % len(options)]


def name_of(slug: str) -> str:
    if slug in D.PREFECTURES:
        return D.PREFECTURES[slug]["name"]
    return "東京都"


def block_links(slug: str) -> str:
    block = next(b for b, slugs in D.BLOCKS if slug in slugs)
    others = [s for s in dict(D.BLOCKS)[block] if s != slug]
    links = "".join(f'<a href="/specialty/{s}/">{name_of(s)}</a>' for s in others)
    tail = pick(slug, "regtail", [
        f"{block}の他県からも探せるようにしています。どのページも指導内容と料金は同じです。",
        f"同じ{block}の都道府県ページです。料金・指導内容は地域で変わりません。",
        f"{block}の都道府県別ページ。どこから読んでも、案内しているのはオンライン受講です。",
        f"{block}内の他の都道府県に移っても、同じ内容・同じ料金で受講できます。",
        f"{block}の大学受験事情は、各都道府県のページから確認できます。",
    ])
    return (
        f'<section id="regions"><h2>{block}の都道府県ページ</h2>'
        f"<p>{tail}</p>"
        f'<nav aria-label="{block}の都道府県ページ" class="jump-links">{links}</nav>'
        f'<p><a href="/specialty/">大学受験の専門対策トップ</a>に全国47都道府県の一覧があります。</p>'
        f"</section>"
    )


def build_sections(slug: str, d: dict) -> str:
    from collections import Counter

    name = d["name"]
    capital = d["capital"]
    unis = d["unis"]
    counts = Counter(u[2] for u in unis)
    n_total = len(unis)
    kinds_text = "・".join(
        f"{k}{counts[k]}校" for k in ("国立", "公立", "私立") if counts.get(k, 0)
    )

    # ---------------- 導入 ----------------
    lead = pick(slug, "lead", [
        f"{name}の大学受験は、志望校の形式と答案の差を分けるところから始めます。",
        f"{name}で大学受験を目指すなら、先に確かめるのは志望校の入試形式と現在の答案の差です。",
        f"{name}の高校から志望校へ進むには、参考書の冊数より先に入試形式を確かめます。",
        f"{name}で大学受験を考えるとき、最初に押さえたいのは志望校の入試形式です。",
        f"{name}から受験する場合も、出発点は志望校の方式と答案の差を分けることです。",
        f"{name}の受験生も、まずは志望校の形式に合わせて優先順位を決めます。",
        f"{name}では、志望校の入試方式と現在の答案を並べるところが出発点になります。",
        f"{name}の受験でも、最初の一手は「どの方式で受けるか」を決めることです。",
        f"{name}から志望校を目指すなら、参考書を足す前に答案の差を確認します。",
        f"{name}の大学受験は、志望校の二次・個別の形式から逆算して組みます。",
    ])
    intro2 = pick(slug, "intro2", [
        f"黒田塾は{name}に校舎を持たないオンライン専用の個別指導で、{capital}はもちろん{name}のどの地域からでも受講できます。指導は東京大学教育学部卒の黒田清友が一人で担当します。",
        f"黒田塾に{name}の教室はなく、授業はオンラインです。{capital}をはじめ{name}の各地から同じ料金で受けられ、担当は東京大学文科二類出身・教育学部卒の黒田清友です。",
        f"教室を持たない黒田塾は、{name}の受験生もオンラインで受け入れています。{capital}からでも郊外からでも条件は同じで、教えるのは東京大学教育学部卒の黒田清友です。",
        f"黒田塾は{name}に教室を置かないオンライン個別指導です。{capital}の方はもちろん、{name}のどの市町村からでも画面越しに授業と面談を受けられます。",
        f"{name}から受講する場合も、黒田塾の授業・面談・添削はオンラインで完結します。指導は東京大学文科二類に入学し教育学部を卒業した黒田清友が担当します。",
        f"黒田塾はオンライン専用の個別指導で、{name}に校舎はありません。{capital}や{name}の各地から移動なしで同じ指導を受けられ、担当は東大教育学部卒の黒田清友です。",
        f"{name}の受験生も、教室に通わずに黒田塾で学べます。{capital}からでも県内の各地からでもオンラインで同じ授業を受け、担当は東京大学教育学部卒の黒田清友です。",
        f"黒田塾には{name}の校舎がない代わりに、オンラインで全回を一人の講師が担当します。{capital}の受験生も、東大文科二類出身・教育学部卒の黒田清友から直接学べます。",
        f"指導の舞台はオンラインです。{name}のご自宅から、東京大学文科二類に入学し教育学部を卒業した黒田清友の授業と面談を受けられます。",
    ])
    cta_lead = pick(slug, "ctalead", [
        f"{name}の志望校と答案から、科目ごとの課題と次に優先することを45分で整理します。",
        f"{name}の志望校・現在の答案・科目ごとの課題を並べ、次の一手を決めます。",
        f"{name}の受験で何から手を付けるかを、45分の無料相談で一緒に決めます。",
        f"{name}の志望校に足りない科目を、現在の答案から45分で特定します。",
        f"{name}の受験生向けに、45分で現在地と次の7日の計画を整理する無料相談です。",
        f"{name}の志望校と模試の結果を持ち寄り、優先順位を整理します（45分・無料）。",
        f"45分の無料相談で、{name}の志望校と答案の差を科目ごとに分けます。",
    ])

    # ---------------- 課題 ----------------
    issues_html = "".join(
        f"<h3>{i + 1}. {h}</h3><p>{t}</p>" for i, (h, t) in enumerate(d["issues"])
    )

    # ---------------- 受験環境 ----------------
    env_tail = pick(slug, "envtail", [
        f"このページの大学は{n_total}校（{kinds_text}）。{capital}までの距離と入試方式を並べて、志望校を2〜3校に絞ってから科目配分を決めます。",
        f"掲載する{n_total}校は{kinds_text}です。{name}の高校から通えるか、下宿が要るかで併願の組み方も変わります。",
        f"ここに挙げた{n_total}校は{kinds_text}。{capital}に大学が偏る地域でも、自宅から受けられる演習と添削の順番を先に決めておけば計画は崩れません。",
        f"{name}の大学は{n_total}校（{kinds_text}）を載せています。{capital}とそれ以外で移動時間が違うので、通学できる範囲を確かめてから志望校を決めます。",
        f"掲載{n_total}校の内訳は{kinds_text}。国公立と私立で必要な科目が違うため、{name}の進学先は方式とセットで比べます。",
        f"{kinds_text}、計{n_total}校を載せました。{name}の受験生は、{capital}までの通学時間と学部の配点を並べて志望校を選びます。",
        f"この一覧は{n_total}校（{kinds_text}）。{name}内の大学を第一志望にする場合も、共通テストと個別試験の重みは方式ごとに確かめます。",
    ])

    # ---------------- 大学一覧 ----------------
    uni_lead = pick(slug, "unilead", [
        f"{name}で名前が挙がりやすい大学を、名称・所在地・設置区分で並べました。",
        f"{name}の主な進学先を{n_total}校、公開情報でまとめました。",
        f"{name}の大学を{n_total}校、所在地と設置区分つきで一覧にしています。",
        f"公開情報をもとに、{name}で志望校になりやすい大学を挙げます。",
        f"{name}の大学を{n_total}校、学部を調べるときの入口として並べます。",
        f"{name}で進学先に挙がる{n_total}校と、確認しておきたい点です。",
        f"志望校を絞る材料として、{name}の大学を名称・所在地・設置区分で示します。",
    ])
    rows = "".join(
        f"<tr><td>{u[0]}</td><td>{u[1]}</td><td>{u[2]}</td><td>{u[3]}</td></tr>" for u in unis
    )
    uni_notes = "".join(
        f"<li><strong>{u[0]}</strong>（{u[1]}・{u[2]}）：{u[3]}。</li>" for u in unis
    )
    first = unis[0]
    uni_tail = pick(slug, "unitail", [
        f"内訳は{kinds_text}。{first[0]}を第一志望にするなら、募集要項で科目と配点を確かめ、共通テストと個別試験の時間配分を決めます。",
        f"{first[0]}の過去問で形式を確かめ、併願校は同じ方式で受けられる大学から選びます（{kinds_text}）。",
        f"第一志望を{first[0]}に置く場合も、私立を併願すると共通テスト利用の有無で必要科目が変わるので、方式を先に固定します（{kinds_text}）。",
        f"{first[0]}を軸にする場合も、答案の添削と週の計画は第一志望の形式に合わせて組みます（{kinds_text}）。",
        f"内訳は{kinds_text}。{first[0]}の募集要項を開き、科目・配点・日程の3点を最初に書き出します。",
        f"{kinds_text}の{n_total}校です。{first[0]}の入試形式から逆算して、共通テストと二次の学習時間を配分します。",
        f"まずは{first[0]}の募集要項で配点を確認します（{kinds_text}）。",
    ])
    uni_page_html = ""
    if name in UNI_PAGE:
        uslug, ulabel = UNI_PAGE[name]
        uni_page_html = (
            f'<p>{ulabel}の入試形式は<a href="/specialty/{uslug}/">{ulabel}の専門対策</a>で詳しく扱っています。</p>'
        )

    # ---------------- 難関大・医学部 ----------------
    nat = [u[0] for u in unis if u[2] == "国立"]
    pri = [u[0] for u in unis if u[2] == "私立"]
    pub = [u[0] for u in unis if u[2] == "公立"]
    med = [u[0] for u in unis if ("医学" in u[0] or "医科" in u[0] or "医学" in u[3])]
    if nat:
        hard = pick(slug, "hard", [
            f"{name}から東大・京大・早慶を狙うなら、共通テストと二次の配点を先に並べます。地元の国立（{'・'.join(nat)}）を軸にする場合も、私立を併願する場合も、記述答案を誰に確認してもらうかで仕上がりが変わります。",
            f"難関大を受ける場合でも、{name}の国立（{'・'.join(nat)}）の土台は共通です。共通テストの得点率と二次の記述配点を見て、足りない科目に時間を寄せます。",
            f"第一志望が東大・京大・早慶なら、{name}の国立（{'・'.join(nat)}）を併願に置くかも含めて出願表を作ります。前期と私立の日程が重なるときは、どちらを優先するかを先に決めます。",
        ])
    elif pri:
        hard = pick(slug, "hard", [
            f"{name}から難関大を狙うなら、共通テストと二次の配点を先に並べます。{name}内は私立（{'・'.join(pri)}）が中心なので、地元の併願校と難関大の個別方式を分けて計画します。",
            f"難関大を目指す場合も、{name}の私立（{'・'.join(pri)}）を併願にするなら、共通テスト利用の出願条件を先に確認します。",
        ])
    else:
        hard = pick(slug, "hard", [
            f"{name}から難関大を狙うなら、共通テストと二次の配点を先に並べます。{name}内の大学（{'・'.join(pub or [u[0] for u in unis])}）を併願に置く場合も、記述答案の確認が仕上がりを左右します。",
        ])

    if med:
        med_para = pick(slug, "med", [
            f"医学部・医療系は、このページに挙げた{'・'.join(med)}が{name}内の候補です。募集人員が少なく二次の配点も大きいため、共通テストの得点率と二次の科目を早めに確認し、県外の大学も併願表に入れます。",
            f"{name}で医学部・医療系を視野に入れるなら、{'・'.join(med)}の募集要項を先に開きます。実技・面接の有無、二次の科目と配点を確かめ、県外の医学部も併願に入れて共通テストと二次の時間を分けます。",
        ])
    else:
        med_para = pick(slug, "med", [
            f"このページに挙げた大学のなかには、医学部医学科を置く大学は含まれていません。医学部を第一志望にするなら、{name}内・近隣県の国公立と私立医学部を並べ、出願前に受験料・日程・入学手続の期限を一覧にします。",
            f"このページの{n_total}校に医学部医学科は含まれていません。医学部志望なら県内外の医学部を別に集め、募集人員・二次の科目・受験料を一覧にしてから共通テストの目標点を決めます。",
        ])

    method_fit = pick(slug, "fit", [
        f"黒田式メソッドは、{DEFINITION}です。{name}の受験生にも、用語や公式の理由を確かめる「理解」、説明を閉じて再現する「再現」、条件を変えた問題で使う「適用」の順で進めます。",
        f"{name}の対策でも、黒田式メソッド（{DEFINITION}）の3段階、理解→再現→適用は変えません。{first[0]}の過去問にも同じ順番で臨みます。",
        f"黒田式メソッドは{DEFINITION}。{first[0]}の対策でも、理由を確かめてから説明を閉じて再現し、条件の違う問題で使える状態まで進めます。",
        f"黒田塾が全教科で使う黒田式メソッドは、{DEFINITION}。{name}の受験でも、理解・再現・適用の3段階を{first[0]}の対策に当てはめます。",
        f"{name}の受験生が使う場面は3つ。理由を確かめる「理解」、自分の言葉で思い出す「再現」、条件を変えて使う「適用」で、黒田式メソッド（{DEFINITION}）の順番そのものです。",
        f"{first[0]}の記述対策でも、{name}の共通テスト対策でも、黒田式メソッドの順番は同じ。{DEFINITION}ことを目指し、理解→再現→適用で進めます。",
    ])

    # ---------------- 黒田塾の対策 ----------------
    m1 = pick(slug, "m1", [
        f"指導は、東京大学文科二類に入学し教育学部を卒業した黒田清友が全回を担当します。45分の無料相談で、{name}の志望校と答案から科目ごとの差を分けます。",
        f"黒田塾では、東京大学文科二類出身・教育学部卒の黒田清友が一人で全回を担当。無料相談では{name}の志望校と答案を並べ、課題と次の7日の予定を作ります。",
        f"{name}の受験生も、指導から計画の確認までを黒田清友が直接担当します。45分の無料相談で、志望校の形式と答案の差を科目ごとに分けます。",
        f"授業を担当するのは、東京大学文科二類に現役合格し教育学部を卒業した黒田清友です。{name}の受験生も、初回の無料相談から同じ担当が対応します。",
        f"黒田塾の講師は黒田清友一人。東大文科二類入学・教育学部卒で、{name}の志望校に合わせて指導から週の計画まで担当します。",
        f"{name}から受講する場合も、相談・授業・添削の担当は東京大学教育学部卒の黒田清友で固定です。まず45分の無料相談で論点を整理します。",
    ])
    m2 = pick(slug, "m2", [
        "授業は90分のオンライン個別指導が標準で、週1回の30分面談で計画を点検します。答案は撮影して共有し、直す点を文章で返します。集団授業と東京都内の対面は応相談です。",
        "1回90分の個別授業と週1回の30分面談が基本。答案は写真で送ってもらい、直す一点を文章で返します。オンライン集団・都内対面は応相談です。",
        "標準は90分の個別指導。週1回の面談で学習計画を確認し、答案は撮影して共有します。オンライン集団授業と東京都内での対面授業・出講も応相談で受け付けます。",
        "90分の個別授業では、解説より先に答案のどこでつまずいたかを確認します。週1回の面談で計画を更新し、答案は撮影して共有。集団・都内対面は応相談です。",
        "受講は90分の個別授業と週1回30分の面談が柱です。答案は写真で共有し、直す点を文章で返却。オンライン集団授業、東京都内の対面授業・出講は応相談。",
        "1回90分・オンライン個別指導。毎週30分の面談で週の計画を点検し、答案は撮って送ってもらいます。集団授業・都内での対面はご相談ください。",
        "授業は90分のオンライン個別指導、面談は週1回30分。答案添削と週の計画確認を組み合わせ、オンライン集団と都内対面は応相談で対応します。",
    ])
    m3 = pick(slug, "m3", [
        f"料金は月額・税込・月4セットで5プラン。面談のみ24,000円から面談＋授業・週3回104,990円まで、{name}でも他県でも同額で、入塾金はありません。",
        f"{name}から受講しても料金は同じです。月額・税込・月4セットの5プラン（24,000円〜104,990円）、単発添削1答案3,000円、スポット相談60分12,000円。入塾金なし。",
        "月額・税込・月4セットで、面談のみ24,000円、授業のみ30,000円、面談＋授業は54,990円・79,990円・104,990円。地域による差はなく、入塾金はかかりません。",
        f"費用は{name}でも一律。面談のみ月額24,000円、授業のみ（週1回）30,000円、面談＋授業は週1回54,990円・週2回79,990円・週3回104,990円です（税込・月4セット）。",
        "継続受講は月額・税込・月4セットの5プラン（24,000円〜104,990円）で、単発添削は1答案3,000円、スポット相談は60分12,000円。入塾金は要りません。",
        "料金の軸は月額5プラン。面談のみ24,000円、授業のみ30,000円、面談＋授業54,990円〜104,990円で、地域や志望校による上乗せはありません。",
        f"{name}の受験生も同じ料金表です。月額24,000円（面談のみ）から104,990円（面談＋授業・週3回）まで、税込・月4セット。入塾金・教材費の追加はありません。",
    ])

    # ---------------- オンライン受講 ----------------
    access2 = pick(slug, "access2", [
        "授業はビデオ通話で行い、答案の共有と計画の確認はテキストでも進められます。通話が難しい週も添削と計画の確認は続けられます。",
        f"用意するのはカメラ付きの端末と答案を撮る環境だけです。通話が難しければテキスト中心に切り替え、{name}の学校・部活に合わせて週の枠を決めます。",
        "答案は写真に撮って送り、返ってきた指摘を次の演習に使います。面談はビデオ通話が基本ですが、文字だけでも計画の確認はできます。",
        f"{name}の自宅で、授業・面談・答案添削をすべてオンラインで受けられます。通信環境と答案の共有方法だけ、受講前に確認します。",
        "受講に必要なのは、画面越しに話せる端末と答案を撮影できる環境です。{name}の学校行事や部活に合わせて、週の学習枠を決めます。",
    ])
    access3 = pick(slug, "access3", [
        '詳しくは<a href="/online-tutoring/">オンライン個別指導</a>・<a href="/pricing/">料金と受講形態</a>・<a href="/study-guides/chihou-online-strategy/">地方から東大・京大・早慶を目指す学習戦略</a>をご覧ください。',
        '受講形態は<a href="/online-tutoring/">オンライン個別指導</a>と<a href="/pricing/#formats">集団・対面（応相談）</a>、費用は<a href="/pricing/">料金</a>にまとめています。',
        'あわせて<a href="/study-guides/university-study-plan/">大学受験の勉強計画</a>と<a href="/study-guides/mock-exam-review/">模試の見直し方</a>も確認できます。',
        '授業の内容は<a href="/online-tutoring/">オンライン個別指導</a>、受講形態と料金は<a href="/pricing/">料金ページ</a>で確かめられます。',
        '地方からの難関大対策は<a href="/study-guides/chihou-online-strategy/">地方から東大・京大・早慶を目指す学習戦略</a>、料金は<a href="/pricing/">料金</a>をご覧ください。',
        '受講の入口は<a href="/contact/">無料相談</a>です。料金は<a href="/pricing/">料金</a>、指導の内容は<a href="/online-tutoring/">オンライン個別指導</a>にあります。',
    ])

    # ---------------- FAQ ----------------
    ans_school = pick(slug, "faqschool", [
        f"ありません。黒田塾は常設の教室を持たないオンライン専用の個別指導で、{name}はもちろん全国47都道府県から同じ料金・同じ内容で受講できます。指導はビデオ通話またはテキストです。",
        f"{name}に校舎はありません。黒田塾はオンライン専業なので、県内のどの地域からでも受講でき、料金と内容は47都道府県で共通です。",
        f"教室はありません。黒田塾は全国47都道府県をオンラインで対応する個別指導で、{name}からも他県からも条件は同じ。ビデオ通話かテキストで受けられます。",
        f"{name}に黒田塾の校舎は置いていません。授業はビデオ通話またはテキストで、全国どこからでも同じ料金・同じ内容で受けられます。",
        f"いいえ、{name}に教室はありません。黒田塾はオンライン専用の個別指導で、47都道府県すべて同じ条件です。",
        f"常設の教室は{name}にもありません。オンラインなので県内どこからでも受講でき、指導はビデオ通話かテキストで行います。",
    ])
    ans_price = pick(slug, "faqprice", [
        f"変わりません。{name}でも他県でも月額・税込・月4セットの5プラン（24,000円〜104,990円）で共通で、入塾金はありません。",
        f"{name}から受講しても同額です。面談のみ24,000円〜面談＋授業・週3回104,990円の5プラン（月額・税込・月4セット）で、地域による差はありません。",
        f"地域で変わることはありません。{name}でも月額・税込・月4セットの5プラン（面談のみ24,000円、授業のみ30,000円、面談＋授業54,990円・79,990円・104,990円）です。",
        f"同額です。{name}も他県も月額・税込・月4セットの5プランで、面談のみ24,000円から面談＋授業・週3回104,990円まで。入塾金はかかりません。",
        f"{name}での受講に地域差はありません。月額24,000円（面談のみ）〜104,990円（面談＋授業・週3回）の5プランで、単発添削1答案3,000円も共通です。",
        f"変わりません。{name}から受けても、料金は月額・税込・月4セットの5プラン（24,000円〜104,990円）で、他県と同じです。",
    ])
    faq_pairs = [(q, FAQ_EXPAND.get(a, a)) for q, a in d["faq"]] + [
        (f"黒田塾に{name}の教室はありますか？", ans_school),
        (f"{name}から受講しても料金は変わりませんか？", ans_price),
    ]
    faq_html = "".join(
        f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
        for q, a in faq_pairs
    )

    # ---------------- 中間 CTA（r27:cro-mid） ----------------
    oa = quote(f"{name}からオンライン受講を考えています。学年・志望校・今の模擬試験の結果を送ります。")
    mid_lead = pick(slug, "midlead", [
        f"黒田塾に{name}の校舎はありません。{capital}からでも{name}の各地からでも、料金と内容は同じです。",
        f"{name}に黒田塾の教室はありません。オンラインなので、{capital}以外の地域からも同じ条件です。",
        f"黒田塾は{name}に教室を置かず、授業はすべてオンライン。{name}のどの地域からでも条件は変わりません。",
        f"{name}からでも画面越しに同じ指導を受けられます。黒田塾に校舎はなく、{capital}も郊外も条件は同じです。",
        f"黒田塾はオンライン専業で、{name}に校舎はありません。{name}のどこからでも月額料金は同じです。",
        f"{name}の受験生もオンラインで受講できます。教室は持たず、{capital}も県内の他地域も同じ料金・同じ内容です。",
    ])
    mid_point2 = pick(slug, "midp2", [
        "東大教育学部卒の黒田が直接返信（原則24時間以内）",
        "指導は東大教育学部卒の黒田清友。返信は原則24時間以内（直接返信）",
        "東大卒の黒田が直接返信します（目安24時間以内）",
        "返信は東大教育学部卒の黒田が直接対応（原則24時間以内）",
        "東大文科二類出身・教育学部卒の黒田が直接返信（24時間以内が目安）",
        "講師の黒田清友（東大教育学部卒）が直接返信します（原則24時間以内）",
    ])
    mid_point3 = pick(slug, "midp3", [
        "学年・志望校・模試の結果を送るだけで、学習の優先順位を整理",
        f"{name}の志望校と模試の結果を送るだけで、次にやることを整理",
        "学年・志望校・いま困っていることを送るだけで相談が始まります",
        "志望校と模試の結果を送ると、優先順位の整理から始めます",
        f"{name}の受験の困りごとを送るだけで、次の一手を一緒に考えます",
        "送るのは学年・志望校・模試の結果だけで十分です",
    ])
    mid = (
        '<!-- r27:cro-mid:start -->'
        '<section aria-labelledby="r27-cta-title" class="r27-cta">'
        '<p class="r27-kicker">LINEで無料相談・登録1分</p>'
        f'<h2 class="r27-heading" id="r27-cta-title">{name}から、オンラインで受験対策を始める</h2>'
        f'<p class="r27-lead">{mid_lead}</p>'
        '<ul class="r27-points"><li>無理な勧誘はしません（相談だけでも歓迎）</li>'
        f'<li>{mid_point2}</li><li>{mid_point3}</li></ul>'
        '<div class="r27-actions">'
        f'<a class="r27-line" href="https://line.me/R/oaMessage/%40670gzfpd/?{oa}" target="_blank" '
        f'rel="noopener" data-line-cta="mid-specialty-{slug}" data-cta-variant="a">LINEで無料相談する（登録1分）</a>'
        f'<a class="r27-alt" href="/contact/?topic=specialty-{slug}&amp;source=r27#consultation-form" rel="nofollow">相談文を作ってLINEで送る（通話なし）</a>'
        '</div>'
        '<p class="r27-fact">無料・45分／オンライン（通話が苦手ならテキストのみでも可）／継続受講は月額24,000円〜（税込・月4セット）</p>'
        '</section><!-- r27:cro-mid:end -->'
    )

    cta_box = pick(slug, "ctabox", [
        f'<div class="cta-box"><h2>{name}での受験対策で、いま最優先の一手を決める。</h2>'
        f'<p>{name}の志望校と答案から、45分で現在地・科目配分・次の7日を整理します。</p>'
        f'<a class="btn btn-line" href="/contact/?topic=specialty-{slug}-strategy&amp;source=site#consultation-flow" rel="nofollow">無料の受験戦略診断へ</a></div>',
        f'<div class="cta-box"><h2>{name}の受験生へ：次の一手を45分で決める。</h2>'
        f'<p>志望校と現在の答案を見て、科目配分と次の7日を整理します（無料）。</p>'
        f'<a class="btn btn-line" href="/contact/?topic=specialty-{slug}-strategy&amp;source=site#consultation-flow" rel="nofollow">無料の受験戦略診断へ</a></div>',
        f'<div class="cta-box"><h2>{name}で、志望校に合わせた計画を相談する。</h2>'
        f'<p>45分の無料相談で、現在地・科目配分・次の7日を整理します。{name}の自宅から参加できます。</p>'
        f'<a class="btn btn-line" href="/contact/?topic=specialty-{slug}-strategy&amp;source=site#consultation-flow" rel="nofollow">無料の受験戦略診断へ</a></div>',
        f'<div class="cta-box"><h2>{name}の受験を、次の一手から動かす。</h2>'
        f'<p>志望校と答案を並べ、45分で科目ごとの優先順位を決めます。相談だけでも歓迎です。</p>'
        f'<a class="btn btn-line" href="/contact/?topic=specialty-{slug}-strategy&amp;source=site#consultation-flow" rel="nofollow">無料の受験戦略診断へ</a></div>',
        f'<div class="cta-box"><h2>{name}の志望校に向けて、45分の無料相談を。</h2>'
        f'<p>現在の答案と模試の結果から、科目配分と次の7日を整理します。</p>'
        f'<a class="btn btn-line" href="/contact/?topic=specialty-{slug}-strategy&amp;source=site#consultation-flow" rel="nofollow">無料の受験戦略診断へ</a></div>',
    ])

    extra_link = ""
    if slug == "aichi":
        extra_link = '<a href="/specialty/nagoya/">名古屋大学専門対策</a>'
    related = (
        '<nav aria-label="関連ページ" class="jump-links">'
        '<a href="/specialty/">大学受験の専門対策トップ</a>'
        + extra_link
        + '<a href="/online-tutoring/">オンライン個別指導</a>'
        '<a href="/university-exam/">大学受験の個別指導</a>'
        '<a href="/study-coaching/">学習管理・受験コーチング</a>'
        '<a href="/pricing/">料金</a>'
        '<a href="/study-guides/heiganko-kimekata/">併願校の決め方</a>'
        '<a href="/study-guides/akabon-kakomon-tsukaikata/">過去問集の使い方</a>'
        '</nav>'
    )

    parts = [
        f"<!-- s76:pref:{slug} --><!-- s64:pref:{slug} --><!-- s65:pref:{slug} -->",
        '<nav aria-label="パンくずリスト"><ol class="breadcrumbs">'
        '<li><a href="/">黒田塾</a></li><li><a href="/specialty/">専門対策</a></li>'
        f'<li aria-current="page">{name}の大学受験対策</li></ol></nav>',
        f"<h1>{name}の大学受験対策。<br/>{d['catch']}</h1>",
        f'<p class="intro">{lead}{d["env"][0]}</p>',
        f"<p>{intro2}</p>",
        "__BYLINE__",
        f'<div class="seo-cta"><strong>45分の無料「受験戦略診断」</strong><p>{cta_lead}</p>'
        f'<a class="btn btn-dark" href="/contact/?topic=specialty-{slug}-strategy&amp;source=site#consultation-flow" rel="nofollow">'
        f"受験戦略診断を申し込む</a></div>",
        '<nav aria-label="目次" class="r7-toc">'
        f"<strong>{name}の受験対策 目次</strong><ul>"
        '<li><a href="#issues">課題</a></li>'
        '<li><a href="#environment">受験環境</a></li>'
        '<li><a href="#universities">主な大学</a></li>'
        '<li><a href="#local">難関大・医学部</a></li>'
        '<li><a href="#method">黒田式</a></li>'
        '<li><a href="#access">オンライン</a></li>'
        '<li><a href="#faq">FAQ</a></li>'
        "</ul></nav>",
        f'<section id="issues"><h2>{name}で大学受験を進める受験生の課題</h2>{issues_html}</section>',
        f'<section id="environment"><h2>{name}の受験環境</h2>'
        f"<p>{d['env'][1]}</p><p>{env_tail}</p></section>",
        f'<section id="universities"><h2>{name}で志望校になりやすい大学</h2>'
        f"<p>{uni_lead}</p>"
        f'<div class="table-scroll"><table class="guide-table">'
        f"<caption>{name}で志望校になりやすい大学（公開情報）</caption>"
        '<thead><tr><th scope="col">大学</th><th scope="col">所在地</th><th scope="col">設置区分</th>'
        '<th scope="col">確認したいこと</th></tr></thead>'
        f"<tbody>{rows}</tbody></table></div>"
        f"<h3>{name}の大学を1校ずつ見るときのメモ</h3><ul>{uni_notes}</ul>"
        f"<p>{uni_tail}</p>{uni_page_html}</section>",
        f'<section id="local"><h2>{name}の高校から難関大・医学部を狙うときの考え方</h2>'
        f"<p>{hard}</p><p>{med_para}</p><p>{method_fit}</p></section>",
        f'<section id="method"><h2>{name}で黒田塾が行う対策</h2>'
        f"<p>{m1}</p><p>{m2}</p><p>{m3} "
        f'<a href="/pricing/">料金の詳細を見る</a></p></section>',
        f'<section id="access"><h2>{name}から受講するときの流れ</h2>'
        f"<p>{d['access']}</p><p>{access2}</p><p>{access3}</p>"
        f'<!-- s69:pillar-link --><p>{name}から受講する場合の授業・面談・料金は、'
        f'<a href="/online-tutoring/">オンライン塾の受講案内（全国47都道府県対応）</a>で確認できます。</p></section>',
        mid,
        f'<section id="faq"><h2>{name}の大学受験対策についてよくある質問</h2>{faq_html}</section>',
        cta_box,
        related,
        '<p class="editor-note"><a href="/about/#editorial-policy">教材の編集方針・誤りの連絡窓口</a></p>',
        block_links(slug),
    ]
    return "".join(parts)


BYLINE_TMPL = (
    '<p class="byline">指導・執筆：<a href="/about/">黒田清友</a>｜東京大学教育学部卒｜公開日：'
    '<time datetime="{pub_iso}">{pub_ja}</time> ｜ 更新日：'
    '<time datetime="{today_iso}">{today_ja}</time></p>'
)


def rebuild_faq_ld(raw: str, url: str, faq_pairs: list[tuple[str, str]]) -> str:
    """JSON-LD の FAQPage（@id=<url>#faq）の mainEntity を画面表示と揃える。"""
    open_tag = '<script type="application/ld+json">'
    close_tag = "</script>"
    out = []
    pos = 0
    while True:
        s = raw.find(open_tag, pos)
        if s < 0:
            out.append(raw[pos:])
            break
        e = raw.find(close_tag, s)
        if e < 0:
            out.append(raw[pos:])
            break
        body = raw[s + len(open_tag):e]
        try:
            data = json.loads(body)
        except Exception:
            out.append(raw[pos:e + len(close_tag)])
            pos = e + len(close_tag)
            continue
        nodes = data.get("@graph") if isinstance(data, dict) else None
        changed = False
        if isinstance(nodes, list):
            for node in nodes:
                if not isinstance(node, dict):
                    continue
                if node.get("@type") == "FAQPage" and str(node.get("@id", "")).startswith(url):
                    node["mainEntity"] = [
                        {
                            "@type": "Question",
                            "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a},
                        }
                        for q, a in faq_pairs
                    ]
                    changed = True
                if node.get("@type") in ("WebPage", "Service") and "dateModified" in node:
                    if node["dateModified"] != TODAY:
                        node["dateModified"] = TODAY
                        changed = True
        if changed:
            sep = (", ", ": ") if '": ' in body else (",", ":")
            body = json.dumps(data, ensure_ascii=False, separators=sep)
        out.append(raw[pos:s + len(open_tag)])
        out.append(body)
        out.append(close_tag)
        pos = e + len(close_tag)
    return "".join(out)


def faq_pairs_for(slug: str, d: dict) -> list[tuple[str, str]]:
    """build_sections が画面に出すFAQと同じ4問（JSON-LD用に再生成）。"""
    name = d["name"]
    html = build_sections(slug, d)
    pairs = re.findall(
        r'<details class="answer-box"><summary>(.*?)</summary><p>(.*?)</p></details>', html
    )
    return [(q, a) for q, a in pairs]


def process_page(slug: str, d: dict, check: bool) -> tuple[bool, str]:
    path = PUBLIC / "specialty" / slug / "index.html"
    raw = path.read_text(encoding="utf-8")
    url = f"{SITE}/specialty/{slug}/"

    m = re.search(r'公開日：<time datetime="(\d{4}-\d{2}-\d{2})">([^<]+)</time>', raw)
    if m:
        pub_iso, pub_ja = m.group(1), m.group(2)
    else:
        pub_iso, pub_ja = "2026-11-27", "2026年11月27日"

    body = build_sections(slug, d)
    body = body.replace("__BYLINE__", BYLINE_TMPL.format(
        pub_iso=pub_iso, pub_ja=pub_ja, today_iso=TODAY, today_ja=TODAY_JA))

    i = raw.find('<main class="detail" id="main-content">')
    j = raw.find("</main>", i)
    if i < 0 or j < 0:
        return False, f"{slug}: main not found"
    new_main = '<main class="detail" id="main-content">' + body + "</main>"
    new = raw[:i] + new_main + raw[j + len("</main>"):]

    new = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                 rf"\g<1>{TODAY}\g<2>", new)

    pairs = faq_pairs_for(slug, d)
    new = rebuild_faq_ld(new, url, pairs)

    changed = new != raw
    if changed and not check:
        path.write_text(new, encoding="utf-8")
    return changed, slug


def main_text(html: str) -> str:
    m = re.search(r"<main.*?</main>", html, re.S)
    t = m.group(0) if m else html
    t = re.sub(r"<style.*?</style>|<script.*?</script>", "", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def stats() -> None:
    slugs = list(D.PREFECTURES)
    texts = {s: main_text((PUBLIC / "specialty" / s / "index.html").read_text(encoding="utf-8")) for s in slugs}
    vals = []
    for i, a in enumerate(slugs):
        for b in slugs[i + 1:]:
            vals.append((difflib.SequenceMatcher(None, texts[a], texts[b]).ratio(), a, b))
    vals.sort(reverse=True)
    mean = sum(v[0] for v in vals) / len(vals)
    print(f"pages={len(slugs)} pairs={len(vals)} mean={mean:.3f} min={vals[-1][0]:.3f} max={vals[0][0]:.3f}")
    print("top5:", [(round(r, 3), a, b) for r, a, b in vals[:5]])
    lens = sorted(len(t) for t in texts.values())
    print("main text chars: min", lens[0], "median", lens[len(lens) // 2], "max", lens[-1])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--stats", action="store_true")
    args = ap.parse_args()
    if args.stats:
        stats()
        return 0
    changed = []
    for slug, d in D.PREFECTURES.items():
        ch, info = process_page(slug, d, args.check)
        if ch:
            changed.append(info)
    if args.check:
        print(f"check: {len(changed)} ファイルが未適用")
        for s in changed[:10]:
            print("  -", s)
        return 1 if changed else 0
    print(f"第76弾(都道府県固有化): {len(changed)} ファイルを更新")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
