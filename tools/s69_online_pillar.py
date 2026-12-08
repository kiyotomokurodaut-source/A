#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第69弾-1: 「塾 オンライン／オンライン塾」の主戦場を /online-tutoring/ に定め、権威と内部リンクを1点に集める。

    python3 tools/s69_online_pillar.py            # 実行（冪等）
    python3 tools/s69_online_pillar.py --check    # 書かずに適用状況だけ確認（未適用があれば exit 1）

なぜ /online-tutoring/ を主戦場にするか（2026-12-08 の調査）:
- `title` が「オンライン塾なら黒田塾｜大学受験のオンライン個別指導」で、すでに主語がオンライン塾。
  `H1` も「オンライン個別指導塾・家庭教師」。r148で「オンライン塾の単一ハブ」と決めた経緯がある。
- 一方で、同一クエリを狙うページが複数ある（棲み分けが必要）:
  * `/area/` … title「大学受験のオンライン塾なら黒田塾｜全国47都道府県対応」。主戦場と語順まで近い。
    これは「対応エリア（地域）」の意図に限定し、title/description を地域語へ寄せる。
  * `/chiho-juku/`（近くに塾がない）・`/daigaku-juken/online/`・`/chugaku-juken/online/`・
    `/koko-juken/online/`・`/hikaku/*`・`/study-guides/online-*` は、それぞれ別の意図
    （地方／大学受験の週の型／中学受験／高校受験／比較・料金）のスポークとして残す。
- 主戦場の本文は、比較検討中の読み手が最後に探す3点（型の比較・月額の外の費用・機材）が
  薄かったので、そこを既存の公開事実だけで厚くする。映像授業型は「一般的な形態の説明」に留め、
  特定サービスの評価・架空の口コミ・合格実績は書かない。
- 内部リンクは、47都道府県ページの「オンライン受講の進め方」と主要ハブから、
  「オンライン塾の受講案内」のアンカーで1点に集める（site-wideのナビは変えない）。

書き換えるのは /online-tutoring/（本文3節＋FAQ4問＋目次）と /area/（title・description）、
および47都道府県ページ・主要ハブへの文脈リンク1段落。title・H1・料金の数値は既存のまま。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

PILLAR = PUBLIC / "online-tutoring" / "index.html"
MARK_TYPES = "<!-- s69:types:start -->"
MARK_COST = "<!-- s69:cost:start -->"
MARK_KIT = "<!-- s69:kit:start -->"
MARK_FAQ = "<!-- s69:faq:start -->"
MARK_LINK = "<!-- s69:pillar-link -->"
MARK_TOC = 'href="#s69-online-types"'  # 本文の id ではなく目次リンクの有無で判定（本文の id と衝突しないように）

TYPES = MARK_TYPES + """<section id="s69-online-types"><h2>オンライン塾は3つの型に分けて比べる｜映像授業・ライブ個別・添削中心</h2><p>「オンライン塾」とひとくちに言っても、授業の形は3つに分かれます。①録画した映像授業を見る型、②ビデオ通話で講師と1対1で受ける型、③問題を解いて送り、添削と解説を受け取る型です。月額の比較より先に、自分のつまずきがどこにあるかで型を選ぶと、判断がぶれません。</p><div class="table-scroll"><table class="guide-table"><caption>オンライン塾の3つの型（一般的な形態の説明で、特定の塾・サービスの評価ではありません）</caption><colgroup><col style="width:14%"/><col style="width:26%"/><col style="width:32%"/><col style="width:28%"/></colgroup><thead><tr><th>比べる軸</th><th>映像授業型</th><th>ライブ個別型（黒田塾）</th><th>添削・アプリ型</th></tr></thead><tbody><tr><td>授業の形式</td><td>録画講義を自分のペースで見る</td><td>ビデオ通話の1対1。1回90分</td><td>問題を解いて送り、添削と解説が返る</td></tr><tr><td>計画と進捗の点検</td><td>視聴履歴は残るが、週の計画を組み直す相手は決まっていないことが多い</td><td>週1回30分の面談で、計画を毎週組み直す</td><td>記録は残るが、計画の修正は自分で行うことが多い</td></tr><tr><td>答案添削</td><td>授業の外では別料金のことが多い</td><td>授業と授業外の両方で見る。面談＋授業（週1回）は月4通、週2・3回は回数無制限</td><td>添削そのものが中心のサービス</td></tr><tr><td>質問の返り方</td><td>掲示板・チャットが中心で、返信まで時間がかかることがある</td><td>授業中はその場で。授業外はLINEで随時、返信は原則24時間以内</td><td>アプリ内の解説の閲覧が中心になることが多い</td></tr><tr><td>向くケース</td><td>基礎を一通り通したい。見る時間を自分で決めたい</td><td>計画と添削を一人にまとめて任せたい</td><td>演習量を増やし、答案だけ見てほしい</td></tr><tr><td>注意点</td><td>見ただけで「分かったつもり」になりやすい</td><td>通話の時間を確保する必要がある（テキストのみでも可）</td><td>間違えた理由の修正が後回しになりやすい</td></tr></tbody></table></div><p>黒田塾は②のライブ個別型で、映像授業は提供していません。①の映像授業だけで計画が止まりやすい場合は、面談で週の計画を組み直す使い方ができます。どの型が合うかは、現在の答案と1週間に使える時間を確認して決めます。</p></section>"""

COST = MARK_COST + """<section id="s69-online-cost"><h2>月額に含まれるものと、別にかかる費用</h2><p>オンライン塾を比べるときは、月額の数字だけでなく、月額の外に何がかかるかを並べます。黒田塾は入会金がなく、費用は月額（税込・月4セット）と、必要なときだけ使う単発メニューで決まります。</p><div class="table-scroll"><table class="guide-table"><caption>月額に含まれるもの・別にかかるもの（2026年12月時点）</caption><colgroup><col style="width:26%"/><col style="width:74%"/></colgroup><thead><tr><th>項目</th><th>黒田塾での扱い</th></tr></thead><tbody><tr><td>入会金</td><td>なし</td></tr><tr><td>月額に含まれるもの（面談を含むプラン）</td><td>週1回30分の面談、学習計画の設計と週次の更新、90分の個別授業、LINEでの質問対応、オーダーメイド教材の作成費、答案添削（週1回プランは月4通まで／週2・3回プランは回数無制限）</td></tr><tr><td>月額に含まれないもの</td><td>市販教材の購入費（実費）。必要な教材は学習状況を見て相談します</td></tr><tr><td>別料金の単発メニュー</td><td>単発添削1答案3,000円／スポット相談60分12,000円／体験授業60分3,000円／科目別PDF教材（買い切り）</td></tr><tr><td>商品代金以外にかかるもの</td><td>銀行振込手数料・通信費（特定商取引法に基づく表記に記載）</td></tr></tbody></table></div><p>「授業のみ（週1回）」は定期面談を含まないため、教材・授業外の質問対応・答案添削の範囲は契約前に確認します。金額の正本は<a href="/pricing/">料金・プラン</a>のページです。</p></section>"""

KIT = MARK_KIT + """<section id="s69-online-kit"><h2>受講に使う機材｜パソコン・タブレット・スマホで足りるか</h2><p>新しい機材を買う前に、手元の端末で教材と答案を共有できるかを確かめてください。必要なのは、通信環境・画面・静かに話せる場所・カメラで映せる教材の4つで、特別な機材は要りません。</p><div class="table-scroll"><table class="guide-table"><caption>端末ごとの向き・不向き</caption><colgroup><col style="width:18%"/><col style="width:44%"/><col style="width:38%"/></colgroup><thead><tr><th>端末</th><th>向く場面</th><th>注意点</th></tr></thead><tbody><tr><td>パソコン</td><td>画面共有で教材と答案を同時に開きやすい。90分の授業に向く</td><td>カメラは外付けでもよい。通知や起動音は切っておく</td></tr><tr><td>タブレット</td><td>教材の表示と手元の撮影を1台で行いやすい</td><td>キーボードがあると、板書メモが速い</td></tr><tr><td>スマートフォン</td><td>30分の面談や、テキスト中心の相談</td><td>手元を映すと細部が見えにくい。長時間の授業には向かない</td></tr></tbody></table></div><p>映すのは教材と答案の手元が中心です。生活空間全体を共有する必要はありません。カメラで映す範囲と方法、通信が不安定なときの連絡手段は、受講前の相談で決めます。</p></section>"""

FAQ_ITEMS = [
    (
        "オンライン塾と、映像授業の塾はどう違いますか？",
        "映像授業は、録画された講義を自分のペースで見る形式で、見る時間を自分で決められる反面、週の計画を組み直す相手がいません。黒田塾はビデオ通話の1対1で、週1回30分の面談で計画を組み直し、答案を添削して返します。講義を見るだけでは止まりやすい人が、計画と添削を任せたい場合に向いています。",
    ),
    (
        "パソコンがなくても、スマートフォンだけで受講できますか？",
        "30分の面談やテキスト中心の相談は、スマートフォンでも行えます。90分の授業では、教材と答案の細部を確認するため、タブレットかパソコンのほうが進めやすいです。新しい機材を買う前に、手元の端末でどこまで共有できるかを、無料相談で確かめてください。",
    ),
    (
        "入会金や教材費など、月額のほかに費用はかかりますか？",
        "入会金はありません。月額に含まれるのは、授業・面談・学習計画の更新・LINEの質問対応・オーダーメイド教材の作成費・答案添削（プランにより月4通まで、または回数無制限）です。市販教材の購入費は実費で、単発添削（1答案3,000円）やスポット相談（60分12,000円）は月額とは別のメニューです。",
    ),
    (
        "オンライン塾は、何年生から利用できますか？",
        "中学受験・高校受験・大学受験に対応しており、小学生（小学4年生から）の中学受験対策から、高校生・浪人の大学受験まで相談できます。学年だけでプランを決めるのではなく、現在の答案と1週間に使える時間を確認して、必要な回数を提案します。",
    ),
]

TOC_ITEMS = (
    '<li><a href="#s69-online-types">オンライン塾は3つの型に分けて比べる</a></li>'
    '<li><a href="#s69-online-cost">月額に含まれるものと、別にかかる費用</a></li>'
    '<li><a href="#s69-online-kit">受講に使う機材（パソコン・タブレット・スマホ）</a></li>'
)

PREF_NAMES = {
    "hokkaido": "北海道", "aomori": "青森県", "iwate": "岩手県", "miyagi": "宮城県",
    "akita": "秋田県", "yamagata": "山形県", "fukushima": "福島県", "ibaraki": "茨城県",
    "tochigi": "栃木県", "gunma": "群馬県", "saitama": "埼玉県", "chiba": "千葉県",
    "tokyo": "東京都", "kanagawa": "神奈川県", "niigata": "新潟県", "toyama": "富山県",
    "ishikawa": "石川県", "fukui": "福井県", "yamanashi": "山梨県", "nagano": "長野県",
    "gifu": "岐阜県", "shizuoka": "静岡県", "aichi": "愛知県", "mie": "三重県",
    "shiga": "滋賀県", "kyoto": "京都府", "osaka": "大阪府", "hyogo": "兵庫県",
    "nara": "奈良県", "wakayama": "和歌山県", "tottori": "鳥取県", "shimane": "島根県",
    "okayama": "岡山県", "hiroshima": "広島県", "yamaguchi": "山口県",
    "tokushima": "徳島県", "kagawa": "香川県", "ehime": "愛媛県", "kochi": "高知県",
    "fukuoka": "福岡県", "saga": "佐賀県", "nagasaki": "長崎県", "kumamoto": "熊本県",
    "oita": "大分県", "miyazaki": "宮崎県", "kagoshima": "鹿児島県", "okinawa": "沖縄県",
}

# 主要ハブ: (ページ, 挿入する一文 or None=定型)
HUBS = {
    "juku": "オンライン専業の黒田塾が、通塾型の個別指導・学生家庭教師とどこが違うかは、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>にまとめています。",
    "hikaku": "オンライン塾を形態から比べる場合は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>で授業の形式・料金・添削の範囲を並べて確認できます。",
    "hikaku/online-demerit": "デメリットを踏まえて、それでも合うかを判断する材料は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>（週の型・料金・必要な機材）にまとめています。",
    "hikaku/yasui-online": "費用を抑える順番を決めたあと、実際に何が月額に含まれるかは、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>で確認できます。",
    "hikaku/online-ryoukin": "総額の内訳を出したうえで、月額に含まれる範囲は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>にまとめています。",
    "chiho-juku": "近くに塾がない地域から受講する場合の進め方も、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>（全国47都道府県対応）で確認できます。",
    "area": "受講の進め方・料金・必要な機材は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>で確認できます。",
    "daigaku-juken": "大学受験をオンラインで完結させる進め方は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>にまとめています。",
    "daigaku-juken/online": "週の型と面談の組み方は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>（90分授業・月4セット）で確認できます。",
    "chugaku-juken": "中学受験をオンラインで進める場合の授業と面談は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>で確認できます。",
    "chugaku-juken/online": "中学受験のオンライン受講の条件（機材・面談・料金）は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>で確認できます。",
    "koko-juken/online": "高校受験のオンライン受講の対応科目と料金は、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>で確認できます。",
    "study-guides/online-vs-taimen": "比較の6軸を、実際の受講条件に当てはめるなら、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>が使えます。",
    "study-guides/online-juku-demerit": "デメリットへの対策を、受講前の確認項目に落とすなら、<a href=\"/online-tutoring/\">オンライン塾の受講案内</a>が使えます。",
}

AREA_TITLE = "対応エリア｜全国47都道府県から受講できるオンライン個別指導"
AREA_DESC = (
    "黒田塾は教室を持たないオンライン専業で、全国47都道府県から同じ料金・同じ内容で受講できます。"
    "都道府県別のページから、地域の受験環境・志望校別の対策・45分の無料相談を確認できます。"
)


def replace_title_everywhere(h: str, old: str, new: str) -> str:
    """<title>/og:title/twitter:title/og:image:alt/twitter:image:alt/JSON-LD name を揃える。"""
    h = h.replace(f"<title>{old}</title>", f"<title>{new}</title>")
    h = h.replace(f'content="{old}" property="og:title"', f'content="{new}" property="og:title"')
    h = h.replace(f'content="{old}" name="twitter:title"', f'content="{new}" name="twitter:title"')
    h = h.replace(f'content="{old}" property="og:image:alt"', f'content="{new}" property="og:image:alt"')
    h = h.replace(f'content="{old}" name="twitter:image:alt"', f'content="{new}" name="twitter:image:alt"')
    h = h.replace(f'"name":"{old}"', f'"name":"{new}"')
    return h


def replace_desc_everywhere(h: str, old: str, new: str) -> str:
    h = h.replace(f'content="{old}" name="description"', f'content="{new}" name="description"')
    h = h.replace(f'content="{old}" property="og:description"', f'content="{new}" property="og:description"')
    h = h.replace(f'content="{old}" name="twitter:description"', f'content="{new}" name="twitter:description"')
    h = h.replace(f'"description":"{old}"', f'"description":"{new}"')
    return h


def patch_pillar(check: bool, report: list[str]) -> None:
    h = PILLAR.read_text(encoding="utf-8")
    orig = h

    # 1. 本文3節（比較の直後・英語例題の前）
    if MARK_TYPES not in h:
        anchor = '<section id="content-10">'
        if anchor not in h:
            raise SystemExit("online-tutoring: content-10 が見つからない")
        h = h.replace(anchor, TYPES + COST + KIT + anchor, 1)
        report.append("/online-tutoring/: 型の比較・費用の内訳・機材の3節を追加")

    # 2. 目次
    if MARK_TOC not in h:
        anchor = '<li><a href="#content-9">'
        i = h.find(anchor)
        if i < 0:
            raise SystemExit("online-tutoring: 目次の content-9 が見つからない")
        j = h.find("</li>", i) + len("</li>")
        h = h[:j] + TOC_ITEMS + h[j:]
        report.append("/online-tutoring/: 目次に3項目を追加")

    # 3. FAQ（本文）
    if MARK_FAQ not in h:
        anchor = '<a href="/chiho-juku/">近くに塾がない方へ</a>'
        if anchor not in h:
            raise SystemExit("online-tutoring: FAQ の直後の目印が見つからない")
        items = "".join(
            f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
            for q, a in FAQ_ITEMS
        )
        h = h.replace(anchor, f"{MARK_FAQ}{items}\n{anchor}", 1)
        report.append(f"/online-tutoring/: FAQ {len(FAQ_ITEMS)}問を追加（本文）")

    # 4. FAQPage JSON-LD
    if "s69-faq-json" not in h:
        def add_ld(match: re.Match[str]) -> str:
            raw = match.group(1)
            data = json.loads(raw)
            nodes = data.get("@graph", [data])
            for node in nodes:
                if node.get("@type") == "FAQPage":
                    have = {q.get("name") for q in node.get("mainEntity", [])}
                    for q, a in FAQ_ITEMS:
                        if q not in have:
                            node.setdefault("mainEntity", []).append(
                                {"@type": "Question", "name": q,
                                 "acceptedAnswer": {"@type": "Answer", "text": a}}
                            )
            out = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
            return f'<script type="application/ld+json">{out}</script><!-- s69-faq-json -->'

        new = re.sub(r'<script type="application/ld\+json">(.*?)</script>',
                     lambda m: add_ld(m) if "FAQPage" in m.group(1) else m.group(0),
                     h, count=0)
        if new == h:
            raise SystemExit("online-tutoring: FAQPage JSON-LD が見つからない")
        h = new
        report.append("/online-tutoring/: FAQPage 構造化データを本文と同期")

    # 5. 更新日
    h = h.replace('更新日：<time datetime="2026-12-01">2026年12月1日</time>',
                  '更新日：<time datetime="2026-12-08">2026年12月8日</time>')
    h = h.replace('"dateModified":"2026-12-01"', '"dateModified":"2026-12-08"')
    h = h.replace('content="2026-12-01" name="last-modified"', 'content="2026-12-08" name="last-modified"')

    if h != orig:
        if not check:
            PILLAR.write_text(h, encoding="utf-8")
    else:
        report.append("/online-tutoring/: 変更なし（適用済み）")


def patch_area(check: bool, report: list[str]) -> None:
    p = PUBLIC / "area" / "index.html"
    h = p.read_text(encoding="utf-8")
    orig = h
    old_title = "大学受験のオンライン塾なら黒田塾｜全国47都道府県対応"
    old_desc = ("黒田塾の対応エリアは全国47都道府県です。オンライン個別指導のため通塾不要で、"
                "東大教育学部卒の代表が全回担当します。地域ページから志望校別の対策と45分の無料相談を確認できます。")
    if old_title in h:
        h = replace_title_everywhere(h, old_title, AREA_TITLE)
        report.append("/area/: title を地域ハブの意図へ（主戦場との共食いを解消）")
    if old_desc in h:
        h = replace_desc_everywhere(h, old_desc, AREA_DESC)
    if h != orig and not check:
        p.write_text(h, encoding="utf-8")


def insert_link(path: Path, sentence: str, check: bool, report: list[str]) -> None:
    h = path.read_text(encoding="utf-8")
    if MARK_LINK in h:
        return
    para = f"{MARK_LINK}<p>{sentence}</p>"
    # 1) section#access の末尾（47都道府県ページ）
    m = re.search(r'<section id="access">.*?</section>', h, re.S)
    if m:
        h = h[:m.end() - len("</section>")] + para + h[m.end() - len("</section>"):]
    # 2) FAQ の直前
    elif '<section id="faq">' in h:
        h = h.replace('<section id="faq">', para + '<section id="faq">', 1)
    # 3) main の末尾
    elif "</main>" in h:
        h = h.replace("</main>", para + "</main>", 1)
    else:
        raise SystemExit(f"{path}: 挿入位置が見つからない")
    if not check:
        path.write_text(h, encoding="utf-8")
    report.append(f"{'/'+path.parent.name+'/' if path.parent.parent==PUBLIC else str(path.relative_to(PUBLIC))}: 主戦場への文脈リンク")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    report: list[str] = []

    patch_pillar(args.check, report)
    patch_area(args.check, report)

    for slug, name in PREF_NAMES.items():
        p = PUBLIC / "specialty" / slug / "index.html"
        if not p.is_file():
            print(f"skip: {p} が無い", file=sys.stderr)
            continue
        sentence = (
            f"{name}から受講する場合の授業・面談・料金は、"
            f'<a href="/online-tutoring/">オンライン塾の受講案内（全国47都道府県対応）</a>で確認できます。'
        )
        insert_link(p, sentence, args.check, report)

    for slug, sentence in HUBS.items():
        p = PUBLIC / slug / "index.html"
        if not p.is_file():
            print(f"skip: {p} が無い", file=sys.stderr)
            continue
        insert_link(p, sentence, args.check, report)

    # 検証
    h = PILLAR.read_text(encoding="utf-8")
    missing = [m for m in (MARK_TYPES, MARK_COST, MARK_KIT, MARK_FAQ, "s69-faq-json") if m not in h]
    linked = sum(
        1 for p in list((PUBLIC / "specialty").glob("*/index.html")) + [PUBLIC / s / "index.html" for s in HUBS]
        if p.is_file() and MARK_LINK in p.read_text(encoding="utf-8")
    )
    print(f"/online-tutoring/: 未適用 {len(missing)} / 内部リンク設置 {linked}ページ")
    for line in report:
        if not line.startswith("/online-tutoring/: 変更なし"):
            print(" -", line)
    if args.check:
        ok = not missing and linked >= 47
        return 0 if ok else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
