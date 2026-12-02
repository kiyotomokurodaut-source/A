#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r89（2026-12-02）カバレッジ拡張：本人の追加指示（漠然系・大学群×塾・地域系で
黒田塾が検索に引っかかる状態を作る）に基づく棚卸し→不足分の実装。

棚卸し正本：~/workspace/seo-sprint/coverage-audit-2026-12-02.md
実施内容：
  1. 新規ピラー /specialty/tokyo-kagaku/（東京科学大＝旧・東工大の理工系）。
     r48_specialty.build_page で土台を生成し、結論節・時期節・乗り換え節を搭載。
     理科（物理・化学・生物）は指導対象外で、分担前提を明記する。
  2. 既存ピラーの強化：sophia / seisei-meigaku（結論節・乗り換え節・入塾金文言・
     FAQ+2で6問化）、hitotsubashi（結論節・乗り換え節・入塾金文言）。
  3. ハブ /specialty/ に東京科学大カードを追加。
  4. 導線：juku-toriaezu / chiho-juku / chihou-online-strategy にピラー導線節。
実績は本人申告の公開範囲のみ（累計指導50人以上／合格実績は東大・慶應・医学部・
難関中学など）。東京科学大・上智・成成明学・一橋の個別合格実績は謳わない。
数値（配点・合格最低点・足切り・偏差値）の具体値は書かない。料金は /pricing/ 正本。

    python3 tools/r89_coverage.py
"""
from __future__ import annotations

import html as htmlmod
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PUB = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

LINE_LINE = "まずは無料相談で、相談だけでも歓迎します（無理な勧誘はしません。原則24時間以内に返信します）。"
PRICE_LINE = "料金は継続受講5プラン（面談＋授業・週1回は月額54,990円・税込）で、入塾金はいただいていません。"
PLANS = (
    "面談のみ24,000円、授業のみ（週1回）30,000円、面談＋授業は週1回54,990円・"
    "週2回79,990円・週3回104,990円（いずれも月額・税込・月4セット）"
)
PROFILE_LINE = (
    "黒田塾は、東京大学教育学部卒の黒田清友が代表として一人で担当するオンライン個別指導です。"
    "累計指導人数は50人以上、合格実績は東大・慶應・医学部・難関中学などです。"
)


def load(path):
    p = PUB / path
    return p, p.read_text(encoding="utf-8")


def save(p, t, label):
    p.write_text(t, encoding="utf-8")
    print(label, "ok")


def insert_conclusion(path, block, label):
    p, t = load(path)
    if 'id="r89-' in t and label in t:
        raise SystemExit(f"[NG] {label}: already r89")
    anchor = '<nav aria-label="目次"'
    if t.count(anchor) != 1:
        raise SystemExit(f"[NG] {label}: TOC anchor count={t.count(anchor)}")
    save(p, t.replace(anchor, block + anchor, 1), label + " conclusion")


def append_before_main(path, block, label):
    p, t = load(path)
    marker = block.split('"')[1]
    if marker in t:
        raise SystemExit(f"[NG] {label}: already present ({marker})")
    if t.count("</main>") != 1:
        raise SystemExit(f"[NG] {label}: main count")
    save(p, t.replace("</main>", block + "</main>", 1), label)


def add_nyukokin(path, label):
    p, t = load(path)
    m = re.search(r'<section id="pricing-note">.*?</section>', t, re.S)
    if not m:
        raise SystemExit(f"[NG] {label}: no pricing-note")
    seg = m.group(0)
    if "入塾金はいただいていません" in seg:
        print(label, "nyukokin already present, skip")
        return
    if seg.count("変わることはありません。") != 1:
        raise SystemExit(f"[NG] {label}: pricing anchor count")
    new = seg.replace(
        "変わることはありません。",
        "変わることはありません。入塾金はいただいていません。",
        1,
    )
    save(p, t.replace(seg, new, 1), label + " nyukokin")


def add_faq(path, q_html, a_html, label):
    """r85と同方式：可視FAQへ追加し、FAQPage JSON-LDを可視Q&Aで再構築する。"""
    p, t = load(path)
    if q_html in t:
        raise SystemExit(f"[NG] {label}: faq already present")
    m = re.search(r'<section id="faq">.*?</section>', t, re.S)
    if not m:
        raise SystemExit(f"[NG] {label}: no faq section")
    new_qa = (
        '<details class="answer-box" data-r89-faq="1"><summary>' + q_html + "</summary>"
        "<p>" + a_html + "</p></details>"
    )
    seg = m.group(0)
    t = t.replace(seg, seg[: -len("</section>")] + new_qa + "</section>", 1)
    faq_seg = re.search(r'<section id="faq">(.*?)</section>', t, re.S).group(1)

    def text_of(fr):
        x = re.sub(r"<br\s*/?>", " ", fr)
        x = re.sub(r"<[^>]+>", "", x)
        return re.sub(r"\s+", " ", htmlmod.unescape(x)).strip()

    qa = [
        {
            "@type": "Question",
            "name": text_of(q),
            "acceptedAnswer": {"@type": "Answer", "text": text_of(a)},
        }
        for q, a in re.findall(
            r'<details class="answer-box"[^>]*><summary>(.*?)</summary>(.*?)</details>',
            faq_seg,
            re.S,
        )
    ]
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


def interlink(links_html):
    return (
        "<p>他の志望校グループの対策は、" + links_html +
        'もあわせて確認できます。全体像は<a href="/specialty/">専門対策のページ一覧</a>、'
        '入試用語の確認は<a href="/terms/">受験用語辞典</a>が使えます。</p>'
    )


OTHERS_STD = (
    '<a href="/todai-juku/">東大受験の塾</a>、<a href="/specialty/kyodai/">京都大学専門対策</a>、'
    '<a href="/specialty/sokei-juku/">早慶対策の塾</a>、<a href="/specialty/march/">MARCH専門対策</a>、'
    '<a href="/specialty/kankandoritsu/">関関同立の専門対策</a>'
)

# ===================================================================== #
# 1. 新規ピラー：東京科学大（/specialty/tokyo-kagaku/）
# ===================================================================== #
def build_tokyo_kagaku():
    import generate_todai_math_r30 as TM
    import r48_specialty as R48S

    R48S.TODAY = "2026-12-02"
    R48S.TODAY_JP = "2026年12月2日"
    TM.TODAY = "2026-12-02"

    page = {
        "slug": "tokyo-kagaku",
        "name": "東京科学大",
        "crumb": "東京科学大対策の塾",
        "title": "東京科学大対策の塾｜数学・英語と学習設計の個別指導｜黒田塾",
        "desc": (
            "東京科学大学（旧・東京工業大学の理工系）を目指す受験生向けに、数学と英語の対策と、"
            "理科との分担を含めた学習設計を個別指導で行います。学院・方式の確認手順と、"
            "東大教育学部卒の代表による答案添削の進め方を整理します。"
        ),
        "h1": "東京科学大対策は、数学と英語を固め、理科との分担から設計する",
        "intro": (
            "東京科学大学は、2024年10月に東京工業大学と東京医科歯科大学の統合で誕生した大学です。"
            "このページは理工系（旧・東京工業大学側）の対策を扱います。理工系の受験では理科の演習量が"
            "大きく、数学と英語の基礎の穴が残ったまま高3の演習期に入ることが、最も避けたい進み方です。"
            "黒田塾はオンライン専業の個別指導で、数学・英語の演習と添削、理科を含めた全体の学習計画を"
            "代表が一人で担当します。理科（物理・化学・生物）の指導は行わないため、理科は学校・予備校と"
            "分担する前提で設計します。"
        ),
        "summary": [
            "東京科学大（理工系）は、数学・英語・理科の配分設計が対策の中心",
            "黒田塾が担当するのは数学・英語と全体の学習計画。理科は学校・予備校と分担する",
            "大学名が変わったため、判断は現行の募集要項、過去問は旧・東工大の蓄積を使う",
            "料金は志望校で変わらない。継続受講は月額24,000円（税込）から、入塾金なし",
        ],
        "needs": [
            (
                "理科の演習量に追われ、数学と英語の穴が残る",
                "理工系の受験は理科の比重が大きく、理科の演習に時間を取られて、数学の計算や"
                "英語の読解の基礎の穴が残りやすい構造があります。数学は得点の中心であり、"
                "英語は共通テストと個別学力検査の両方で継続して効きます。理科の学習計画を"
                "先に固定し、数学と英語に毎週の固定枠を確保する順序が必要です。",
            ),
            (
                "数学の計算と記述の精度が仕上がらない",
                "数学は、解法を知っていることと、制限時間の中で計算を間違えず答案を書き切る"
                "ことは別の力です。計算ミスや論証の飛躍で落とす型は、答案を書いて添削を受ける"
                "往復でしか把握できません。落とし方を自分の型として早めに知ることが、"
                "演習量の配分を決める前提になります。",
            ),
            (
                "大学名が変わり、情報の探し方で迷う",
                "2024年10月の統合・改称により、東京科学大学の情報は旧・東京工業大学の名称の"
                "情報と混在しています。過去問や出題傾向は旧名称時代の蓄積が中心で、傾向の"
                "参考にはなりますが、出願・科目・日程の判断は、現行の東京科学大学の"
                "募集要項が正本です。情報の出どころと年度を分けて確認する習慣が必要です。",
            ),
        ],
        "exam_title": "学院と方式の確認手順：募集要項で見る順番",
        "exam_paras": [
            "確認は、東京科学大学の公式サイトで公表される募集要項が正本です。確認する順番は、"
            "①志望する学院・系の入試方式の一覧、②共通テストの利用科目、③個別学力検査の科目、"
            "④総合型選抜など他の方式の有無と出願条件、の順です。旧・東京工業大学の名称で出ている"
            "予備校のまとめは速報として使い、最終判断は必ず現行の要項で確認してください。",
            "過去問は、旧・東京工業大学時代のものが傾向と形式の参考になります。ただし科目の"
            "構成や出題の扱いは年度で変わるため、時間配分の練習に使う前に、現行の方式と"
            "同じ構成かどうかを確認します。",
        ],
        "exam_table": {
            "caption": "東京科学大の方式を決めるときの確認項目",
            "head": ["確認すること", "見る場所", "決めること"],
            "rows": [
                ["志望する学院・系", "募集要項・入試ガイド", "理科の選択科目と受験の組み立て"],
                ["共通テストの利用科目", "募集要項の方式別ページ", "共通テスト対策に割く量"],
                ["個別学力検査の科目", "募集要項の試験科目欄", "数学・英語の演習配分"],
                ["総合型選抜の有無と条件", "募集要項・入試ガイド", "一般選抜と併願するか"],
            ],
        },
        "method_lead": (
            "黒田塾の東京科学大対策は、数学と英語の演習・添削を軸に、理科は学校や予備校と"
            "分担する前提で、全体の週計画と進捗管理を設計します。理科の指導は行わない代わりに、"
            "理科に割く時間を含めた配分の設計と、数学・英語の答案の添削を、同じ担当者が"
            "一貫して見ます。大手予備校と併用する場合は、面談のみのプランで計画と添削だけを"
            "担当する形もできます。"
        ),
        "flow": [
            ("診断", "模試と答案から、数学・英語の失点構造と理科の学習状況を分ける", "科目ごとの優先順位が決まる"),
            ("設計", "学院・方式に合わせて、理科との時間配分と週計画を作る", "毎週の固定枠が決まる"),
            ("演習", "数学・英語の演習と答案の添削を回す", "計算と記述の型が安定する"),
            ("仕上げ", "過去問の時間配分と得点の記録を整える", "本番の再現性が上がる"),
        ],
        "cautions": [
            "このページは理工系（旧・東京工業大学側）の対策です。医歯学系（医学部・歯学部）については、医学部対策のページを確認してください。",
            "対応科目は英語・数学・国語・社会・小論文・面接です。物理・化学・生物など理科の指導は行わないため、理科は学校・予備校と分担する前提で相談してください。",
            "試験科目・方式・日程は年度ごとに変わります。このページの説明は確認の手順を示すもので、志望する学院の募集要項が正本です。合格最低点などの数値は大学の公表資料で確認してください。",
        ],
        "faqs": [
            (
                "東京科学大対策はいつから始めるべきですか？",
                "学院と方式の確認は高2までに済ませるのが理想です。数学と英語は積み上げに"
                "時間がかかるため、理科の演習量が増える高3の前に、計算と読解の土台を"
                "固めておくと配分が楽になります。高3からでも、現在地と形式の差を"
                "先に測れば組み直せます。",
            ),
            (
                "理科（物理・化学）は見てもらえますか？",
                "理科の指導は行っていません。黒田塾が担当するのは、数学・英語の演習と"
                "添削と、理科を含めた全体の学習計画・進捗管理です。理科は学校・予備校で学び、"
                "その学習時間を計画に組み込んだうえで、数学と英語を落とさない配分を設計します。",
            ),
            (
                "旧・東工大の過去問は対策に使えますか？",
                "傾向と形式の参考として使えます。東京科学大学は2024年10月に東京工業大学と"
                "東京医科歯科大学の統合で誕生した大学で、理工系の入試の蓄積は旧・東京工業大学の"
                "ものが中心です。ただし現行の科目構成と合っているかは、最新の募集要項で"
                "確認してから使います。",
            ),
            (
                "共通テストの対策はどう進めますか？",
                "共通テストは一次の関門であると同時に、科目ごとの基礎の抜けを示す材料です。"
                "数学・英語は二次試験と土台が重なるため、基礎の確認は二次対策と兼ねて進め、"
                "直前期に形式への慣れを仕上げます。利用科目と扱いは、志望する学院の"
                "募集要項で確認します。",
            ),
            (
                "大手予備校に通いながら利用できますか？",
                "できます。面談のみの学習管理プラン（月額24,000円・税込）で、予備校の理科の"
                "授業はそのままに、数学・英語の添削と全体の計画調整だけを追加する"
                "使い方ができます。",
            ),
            (
                "料金はいくらですか？",
                "継続受講は月額・税込・月4セットで、" + PLANS + "の5プランです。"
                "志望校によって料金が変わることはありません。入塾金はいただいていません。",
            ),
        ],
        "related": [
            ("/specialty/kyutei/", "旧帝大対策"),
            ("/specialty/kokkouritsu/", "国公立大学の対策"),
            ("/specialty/sugaku/", "数学の専門対策"),
            ("/specialty/eigo/", "英語の専門対策"),
            ("/specialty/igakubu-juku/", "医学部対策の塾"),
            ("/pricing/", "料金プラン"),
        ],
        "author": "default",
    }

    for label, text, lo, hi in (
        ("title", page["title"], 12, 40),
        ("desc", page["desc"], 60, 130),
    ):
        if not lo <= len(text) <= hi:
            raise SystemExit(f"[NG] tokyo-kagaku {label} {len(text)}: {text}")

    path = PUB / "specialty" / "tokyo-kagaku" / "index.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(R48S.build_page(page), encoding="utf-8")
    print("wrote", path.relative_to(ROOT))

    # 結論節（Answer Island）
    insert_conclusion(
        "specialty/tokyo-kagaku/index.html",
        '<section id="r89-tokyo-kagaku-conclusion"><h2>東京科学大受験の塾選びの結論：数学・英語の得点設計と、理科との分担を先に決められるかで選ぶ</h2>'
        "<p>結論として、東京科学大（理工系）の塾は、理科の演習量に埋もれがちな数学と英語について、失点の構造を分けて得点までの設計ができ、理科を含めた週全体の配分を決められるかで選ぶのが要点です。理科はどの受験生も時間を取られるため、差がつくのは、数学の完答力と英語の安定度を理科の計画と競合させずに維持できるかどうかです。</p>"
        "<p>" + PROFILE_LINE + "料金は継続受講5プラン（面談＋授業・週1回は月額54,990円など）で、入塾金はいただいていません。" + LINE_LINE + "</p>"
        + interlink(OTHERS_STD) + "</section>",
        "tokyo-kagaku",
    )

    # 時期節＋乗り換え節
    append_before_main(
        "specialty/tokyo-kagaku/index.html",
        '<section id="r89-tokyo-kagaku-timing"><h2>東京科学大対策を始める時期は、数学と英語の土台が固まる時期で決まる</h2>'
        "<p>東京科学大対策を始める時期の結論は、理科の演習が本格化する前に、数学の計算と英語の読解の土台を固め終える逆算で決めることです。高3の夏以降は理科と過去問に時間が移るため、数学・英語の基礎の穴は高2までに洗い出しておくのが安全です。</p>"
        "<p>高1・高2の段階では、志望する学院を決め切らなくても、数学の計算精度と英語の基礎を先に固めることが後の配分を楽にします。高3では、春に志望する学院と方式を確認して理科の選択科目を含めた配分を確定させ、夏までに科目ごとの演習を往復し、秋以降は過去問の答案を添削で直す往復に比重を移します。学院ごとの方式と日程は、東京科学大学の募集要項が正本です。</p></section>"
        '<section id="r89-tokyo-kagaku-norikae"><h2>大手予備校の理系カリキュラムで、数学と英語が伸び悩んでいる方へ</h2>'
        "<p>理系向けの集団カリキュラムでは、「自分の答案のどこで落としているか」までは扱いきれません。数学は解法の視聴だけでは計算と論証の精度が上がらず、英語は理系の受験生ほど後回しになりがちです。結果として、理科の演習量は増えても、数学・英語の失点が固定されたまま過去問の時期を迎えることがあります。</p>"
        "<p>黒田塾では、数学・英語の答案の添削と週単位の配分を同じ担当者が往復させ、理科は学校・予備校の学習を前提に全体計画へ組み込みます。担当は、東京大学教育学部卒の代表・黒田清友が最初から最後まで一人で務めます。集団の進度についていけない場合の立て直しは<a href=\"/study-guides/juku-tsuiteikenai/\">塾についていけない場合のガイド</a>も確認できます。" + PRICE_LINE + LINE_LINE + "</p></section>",
        "tokyo-kagaku timing+norikae",
    )


# ===================================================================== #
# 2. 既存ピラーの強化：上智・成成明学・一橋
# ===================================================================== #
def strengthen_sophia():
    insert_conclusion(
        "specialty/sophia/index.html",
        '<section id="r89-sophia-conclusion"><h2>上智受験の塾選びの結論：方式を先に決め、英語の失点構造から配分できるかで選ぶ</h2>'
        "<p>結論として、上智受験の塾は、TEAP利用型・一般選抜・共通テスト利用のどの方式を軸にするかを先に決め、英語の失点が語彙・文法なのか、読む速さなのか、設問の根拠の取り方なのかを分けて配分できるかで選ぶのが要点です。上智は英語の比重が高く、方式の選択がそのまま勉強の配分を決めます。</p>"
        "<p>" + PROFILE_LINE + "料金は継続受講5プラン（面談＋授業・週1回は月額54,990円など）で、入塾金はいただいていません。" + LINE_LINE + "</p>"
        + interlink(OTHERS_STD) + "</section>",
        "sophia",
    )
    add_nyukokin("specialty/sophia/index.html", "sophia")
    append_before_main(
        "specialty/sophia/index.html",
        '<section id="r89-sophia-norikae"><h2>大手予備校や映像授業で、上智対策が伸び悩んでいる方へ</h2>'
        "<p>上智の英語は、学部共通の土台に加えて、方式ごとの形式対応が必要です。集団講座では「私大英語」として一括りにされやすく、TEAP利用型の準備や学部ごとの形式への配分は、自分で判断する部分が残ります。映像授業も、視聴量と得点が結びついているかの確認は自分に残ります。</p>"
        "<p>黒田塾では、方式を先に確定させ、英語の失点構造に合わせて演習と添削の配分を組み替えます。担当は、東京大学教育学部卒の代表・黒田清友が最初から最後まで一人で務めます。映像授業との付き合い方は<a href=\"/study-guides/eizo-jugyo-tsukiaikata/\">映像授業の活用ガイド</a>も確認できます。" + PRICE_LINE + LINE_LINE + "</p></section>",
        "sophia norikae",
    )
    add_faq(
        "specialty/sophia/index.html",
        "上智対策はいつから始めるべきですか？",
        "方式の確認と英語の土台づくりは、高2までに始めるのが理想です。TEAP利用型を使う場合は受験機会の回数が限られるため、スコアを取る時期から逆算します。高3からでも、方式と現在地の差を先に測れば配分を組み直せます。",
        "sophia faq1",
    )
    add_faq(
        "specialty/sophia/index.html",
        "料金はいくらですか？",
        "継続受講は月額・税込・月4セットで、" + PLANS + "の5プランです。志望校によって料金が変わることはありません。入塾金はいただいていません。",
        "sophia faq2",
    )


def strengthen_seisei():
    insert_conclusion(
        "specialty/seisei-meigaku/index.html",
        '<section id="r89-seisei-conclusion"><h2>成成明学受験の塾選びの結論：3大学の形式の違いと併願配分を、一つの計画で見られるかで選ぶ</h2>'
        "<p>結論として、成成明学（成蹊・成城・明治学院）の塾は、3大学それぞれの英語の形式と配点の違いを分けつつ、MARCHとの併願を含めた全体の配分を一つの計画で管理できるかで選ぶのが要点です。基礎の精度で差がつく水準のため、形式ごとの演習量の配分ミスが、そのまま失点につながります。</p>"
        "<p>" + PROFILE_LINE + "料金は継続受講5プラン（面談＋授業・週1回は月額54,990円など）で、入塾金はいただいていません。" + LINE_LINE + "</p>"
        + interlink(OTHERS_STD) + "</section>",
        "seisei-meigaku",
    )
    add_nyukokin("specialty/seisei-meigaku/index.html", "seisei-meigaku")
    append_before_main(
        "specialty/seisei-meigaku/index.html",
        '<section id="r89-seisei-norikae"><h2>集団塾で成成明学対策が伸び悩んでいる方へ</h2>'
        "<p>成成明学は、集団塾では「MARCHの下位」として一括りにされがちですが、成蹊・成城・明治学院は英語の形式も配点もそれぞれ異なります。一括りの講座では第一志望の形式への配分がずれ、基礎の精度を上げる演習が不足したまま過去問の時期を迎えます。</p>"
        "<p>黒田塾では、第一志望の大学の形式を起点に計画を組み、残りの大学とMARCHの併願は差分だけを上乗せします。担当は、東京大学教育学部卒の代表・黒田清友が最初から最後まで一人で務めます。集団の進度についていけない場合の立て直しは<a href=\"/study-guides/juku-tsuiteikenai/\">塾についていけない場合のガイド</a>も確認できます。" + PRICE_LINE + LINE_LINE + "</p></section>",
        "seisei-meigaku norikae",
    )
    add_faq(
        "specialty/seisei-meigaku/index.html",
        "成成明学対策はいつから始めるべきですか？",
        "英語と第一志望科目の土台づくりは、高2までに始めるのが理想です。3大学の形式の確認は高3の春までに済ませ、夏までに基礎と形式別の演習を往復し、秋以降は過去問を大学ごとに回します。高3からでも、現在地と形式の差を先に測れば組み直せます。",
        "seisei-meigaku faq1",
    )
    add_faq(
        "specialty/seisei-meigaku/index.html",
        "料金はいくらですか？",
        "継続受講は月額・税込・月4セットで、" + PLANS + "の5プランです。志望校によって料金が変わることはありません。入塾金はいただいていません。",
        "seisei-meigaku faq2",
    )


def strengthen_hitotsubashi():
    insert_conclusion(
        "specialty/hitotsubashi/index.html",
        '<section id="r89-hitotsubashi-conclusion"><h2>一橋受験の塾選びの結論：配点表から逆算し、記述答案の添削を続けられるかで選ぶ</h2>'
        "<p>結論として、一橋受験の塾は、学部ごとの配点表を確認したうえで、国語・数学・英語・地歴の記述答案の添削と週単位の計画を、同じ担当者が一貫して見られるかで選ぶのが要点です。一橋の第2次試験は記述・論述が中心で、配点の比重は学部ごとに違うため、配分の設計なしに始めた演習は力の置き方を誤ります。</p>"
        "<p>" + PROFILE_LINE + "料金は継続受講5プラン（面談＋授業・週1回は月額54,990円など）で、入塾金はいただいていません。" + LINE_LINE + "</p>"
        + interlink(OTHERS_STD) + "</section>",
        "hitotsubashi",
    )
    add_nyukokin("specialty/hitotsubashi/index.html", "hitotsubashi")
    append_before_main(
        "specialty/hitotsubashi/index.html",
        '<section id="r89-hitotsubashi-norikae"><h2>大手予備校や映像授業で、一橋の記述対策に不安がある方へ</h2>'
        "<p>一橋の第2次試験は、国語の要約、数学の論証、英語の記述、地歴の論述と、書く比重が全科目に及びます。映像授業や参考書中心の学習では知識は増えても、自分の答案を第三者に直される往復が起きにくく、記述の穴に気づくのが遅れます。集団指導でも、添削が任意提出の形だと、忙しい時期ほど答案を出す本数が減っていきます。</p>"
        "<p>黒田塾では、配点表から科目配分を決め、答案の添削と週単位の計画を同じ担当者で往復させます。担当は、東京大学教育学部卒の代表・黒田清友が最初から最後まで一人で務めます。映像授業で補いにくい部分は<a href=\"/study-guides/eizo-jugyo-tsukiaikata/\">映像授業の活用ガイド</a>も確認できます。" + PRICE_LINE + LINE_LINE + "</p></section>",
        "hitotsubashi norikae",
    )


# ===================================================================== #
# 3. ハブ /specialty/ に東京科学大カード
# ===================================================================== #
def hub_card():
    p, t = load("specialty/index.html")
    href = "/specialty/tokyo-kagaku/"
    if f'href="{href}"' in t:
        print("hub card already present, skip")
        return
    anchor = '<section id="pages">'
    start = t.find(anchor)
    if start < 0:
        raise SystemExit("[NG] hub: section#pages not found")
    end = t.find("</div></section>", start)
    if end < 0:
        raise SystemExit("[NG] hub: grid end not found")
    card = (
        '<article class="r9-card"><h3><a href="/specialty/tokyo-kagaku/">東京科学大対策の塾</a></h3>'
        "<p>旧・東京工業大学の理工系を目指す対策。数学・英語の得点設計と、理科との分担を含めた学習計画を個別指導で組み立てます。</p></article>"
    )
    save(p, t[:end] + card + t[end:], "hub card")


# ===================================================================== #
# 4. 導線：漠然系・地域系からピラーへ
# ===================================================================== #
PILLAR_LINKS_LINE = (
    '国公立は<a href="/todai-juku/">東大対策の塾</a>・<a href="/specialty/kyodai/">京大対策の塾</a>・'
    '<a href="/specialty/hitotsubashi/">一橋大学専門対策</a>・<a href="/specialty/tokyo-kagaku/">東京科学大対策の塾</a>、'
    '私立は<a href="/specialty/sokei-juku/">早慶対策の塾</a>・<a href="/specialty/march/">MARCH対策の塾</a>・'
    '<a href="/specialty/sophia/">上智専門対策</a>・<a href="/specialty/seisei-meigaku/">成成明学専門対策</a>・'
    '<a href="/specialty/kankandoritsu/">関関同立の専門対策</a>、'
    '医学部は<a href="/specialty/igakubu-juku/">医学部対策の塾</a>'
)


def link_sections():
    append_before_main(
        "study-guides/juku-toriaezu/index.html",
        '<section id="r89-toriaezu-pillars"><h2>志望校の方向性が見えてきたら、大学群別の対策ページへ</h2>'
        "<p>「とりあえず」で比べ始めたあと、志望校の方向性が見えてきたら、大学群ごとに分かれた専門対策のページで、形式と配分の確認に進めます。黒田塾の専門対策はすべてオンラインで、住んでいる場所による条件の違いはありません。</p>"
        "<p>" + PILLAR_LINKS_LINE + 'を、それぞれ確認できます。全体の一覧は<a href="/specialty/">専門対策のページ一覧</a>です。</p></section>',
        "toriaezu pillars",
    )
    append_before_main(
        "chiho-juku/index.html",
        '<section id="r89-chiho-pillars"><h2>地方から目指す場合も、志望校別の対策は同じ条件で受けられます</h2>'
        "<p>黒田塾は教室を持たない完全オンラインのため、志望校別の専門対策は、住んでいる場所にかかわらず同じ内容・同じ料金で受けられます。地元に志望校向けの講座がない場合でも、計画と添削の条件は変わりません。</p>"
        "<p>志望校別では、" + PILLAR_LINKS_LINE + 'があります。お住まいの地域のページは<a href="/area/">地域別の案内</a>と<a href="/specialty/">専門対策の一覧</a>から確認できます。</p></section>',
        "chiho pillars",
    )
    append_before_main(
        "study-guides/chihou-online-strategy/index.html",
        '<section id="r89-chihou-pillars"><h2>志望校が決まってきたら、大学別の対策ページで形式を確認する</h2>'
        "<p>地方からの受験では、志望校の形式や方式の情報も地元で得にくくなります。志望校の方向性が見えてきたら、大学別の専門対策ページで、形式の確認手順と配分の考え方を先に押さえてください。2024年に東京工業大学から名称が変わった<a href=\"/specialty/tokyo-kagaku/\">東京科学大対策の塾</a>、<a href=\"/specialty/hitotsubashi/\">一橋大学専門対策</a>、<a href=\"/specialty/sophia/\">上智専門対策</a>、<a href=\"/specialty/seisei-meigaku/\">成成明学専門対策</a>、<a href=\"/specialty/igakubu-juku/\">医学部対策の塾</a>も、オンラインで同じ条件で確認できます。</p></section>",
        "chihou-strategy pillars",
    )


def main() -> int:
    build_tokyo_kagaku()
    strengthen_sophia()
    strengthen_seisei()
    strengthen_hitotsubashi()
    hub_card()
    link_sections()
    print("r89 done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
