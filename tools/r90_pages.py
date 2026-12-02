#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r90（2026-12-02）: 旧帝大のうち大学別ページがなかった3大学の「〇〇大 塾」入口と、
本文が薄かった上智・成成明学ページの強化。

  /specialty/tohoku-dai/   東北大学対策の塾
  /specialty/kyushu-dai/   九州大学対策の塾
  /specialty/hokudai/      北海道大学対策の塾

上智・成成明学には、入試方式・大学ごとの確認手順と併願の組み方の節を足す。
旧帝大の大学別リンク（北海道大学が県ページを指していた）を直し、
フッター・専門対策トップ・地方/県ページから3大学へつなぐ。
数値・合格者数・口コミは書かない。冪等。

    python3 tools/r90_pages.py               # ページ生成＋本文追加＋リンク
    python3 tools/r90_pages.py --links-only  # 後処理の後に本文追加とリンクだけ再適用
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import r48_specialty as S  # noqa: E402

TODAY = "2026-12-02"
TODAY_JP = "2026年12月2日"
S.TODAY = TODAY
S.TODAY_JP = TODAY_JP
S.TM.TODAY = TODAY
PUBLIC = ROOT / "public"

TRIAL = "体験授業は1時間3,000円、30分の無料相談もあります"
SCOPE = ("黒田塾の担当科目は英語・数学（文系）・国語・社会・小論文・面接です。理科と、"
         "数学Ⅲを含む理系の二次試験レベルの数学は指導対象外のため、理系で受ける場合は"
         "英語・共通テストの国語と社会・学習計画を担当し、理科と数学は学校や予備校と分担します。")


def univ(slug, name, short, city, feature_title, feature_body, exam_paras, rows, faq_special,
         region_link, extra_need):
    return {
        "slug": slug,
        "name": name,
        "crumb": f"{name}対策の塾",
        "title": f"{name}対策の塾｜文系の記述と共通テストを設計｜黒田塾",
        "desc": (
            f"{name}を目指す受験生向けのオンライン個別指導です。共通テストと個別試験の配分、"
            "文系科目の記述答案の添削、併願の組み方までを、東大教育学部卒の代表が一人で担当します。"
            "理系受験は英語と計画を担当する分担型です。"
        ),
        "h1": f"{name}の対策は、共通テストと二次の配分から設計する",
        "intro": (
            f"{name}（{city}）を目指す受験生に向けたページです。旧帝大の一つである{short}の一般選抜は、"
            "共通テストと個別試験の両方で合計点を作る試験です。どちらに何点を置くかは学部ごとに違うため、"
            "最初に志望学部の配点を確かめ、そこから週の計画を組み立てます。黒田塾は教室を持たない"
            "オンライン専業の個別指導で、東京大学教育学部卒の代表・黒田清友が授業・学習計画・"
            "答案添削を全回担当します。住んでいる地域に関係なく受講できます。"
        ),
        "summary": [
            "最初に志望学部の募集要項で、共通テストと個別試験の配点の比を確かめる",
            feature_title,
            "文系科目の記述答案は、第三者の添削で設問とのずれを直す",
            "継続受講は月額24,000円（税込）から、入塾金なし。" + TRIAL,
        ],
        "needs": [
            (
                "共通テストと個別試験の配分を決めないまま勉強を進めてしまう",
                f"{short}は学部によって共通テストと個別試験の比重が違います。配点を確かめないまま"
                "全科目を同じように進めると、秋以降に配分の組み替えが必要になります。最新年度の"
                "募集要項で志望学部の配点を確認し、科目ごとの目標点を先に決めます。",
            ),
            (feature_title, feature_body),
            extra_need,
        ],
        "exam_title": f"{name}の科目と配点：要項で確認する順番",
        "exam_paras": exam_paras,
        "exam_table": {
            "caption": f"{name}の対策で確認することと、黒田塾の担当",
            "head": ["項目", "確認すること", "黒田塾の担当"],
            "rows": rows,
        },
        "method_lead": (
            f"黒田塾の{short}対策は、志望学部の配点表と現在の模試・答案を並べるところから始めます。"
            "共通テストで確保したい点と、個別試験で取りたい点を科目ごとに分け、週単位の計画に"
            "落とします。記述の答案は撮影して共有してもらい、指摘は文章で残します。" + SCOPE
        ),
        "flow": [
            ("診断", "配点表と模試・答案から、科目ごとの目標点を決める", "優先する科目が決まる"),
            ("設計", "共通テストと個別試験、併願校の日程を一つの計画にする", "過去問に触れる時期が決まる"),
            ("演習と添削", "記述の答案添削と共通テストの演習を回す", "答案の型が安定する"),
            ("仕上げ", "過去問での時間配分と、出願校の最終判断", "本番の再現性が上がる"),
        ],
        "cautions": [
            "理科と、数学Ⅲを含む理系の二次試験レベルの数学は指導対象外です。理系で受ける場合の分担は無料相談で整理します。",
            "試験科目・配点・日程は年度ごとに変わります。このページは確認の手順を示すもので、大学の募集要項が正本です。",
            "合格実績の人数はこのページには載せていません。合格実績の大学名は講師紹介をご覧ください。",
        ],
        "faqs": [
            faq_special,
            (
                f"{short}の理系学部を受ける場合も頼めますか？",
                "頼めます。ただし理科と理系の二次試験レベルの数学は指導対象外のため、英語・"
                "共通テストの国語と社会・学習計画を担当し、理科と数学は学校や予備校と分担します。",
            ),
            (
                "地元以外に住んでいても受講できますか？",
                "できます。黒田塾は教室を持たないオンライン専業の塾で、全国どこからでも同じ授業と"
                "添削を受けられます。答案は撮影して共有し、面談はビデオ通話かテキストで行います。",
            ),
            (
                "料金はいくらですか？",
                "継続受講は月額・税込・月4セットで、" + S.PLANS + "の5プランです。入塾金はなく、"
                "体験授業は1時間3,000円です。",
            ),
        ],
        "related": [
            ("/specialty/kyutei-juku/", "旧帝大対策の塾"),
            ("/specialty/kyutei/", "旧帝大の大学ごとの確認手順"),
            region_link,
            ("/specialty/kyotsu-test/", "共通テスト対策"),
            ("/specialty/nijishiken/", "国公立二次試験の対策"),
            ("/pricing/", "料金プラン"),
        ],
        "author": "default",
    }


TOHOKU = univ(
    "tohoku-dai", "東北大学", "東北大", "宮城県仙台市",
    "一般選抜だけでなく、総合型選抜（AO入試）も選択肢に入る",
    "東北大学は総合型選抜（AO入試）に力を入れている大学として知られ、一般選抜とあわせて"
    "受験を考える人もいます。総合型選抜には共通テストを課す方式もあるため、出願を考える場合は"
    "早い時期に要項を確かめ、一般選抜の準備と並行できるかを計画の段階で判断します。",
    [
        "確認は大学の公式サイトで公表される募集要項が正本です。順番は、①志望学部と入試区分"
        "（一般選抜か総合型選抜か）、②共通テストで課される教科・科目と配点、③個別試験の科目と配点、"
        "④出願書類や面接など学力試験以外の評価の有無、の順です。",
        "総合型選抜を考える場合も、一般選抜の準備を止めない計画にしておくと、結果がどちらでも"
        "次の手が打てます。",
    ],
    [
        ["入試区分", "一般選抜か、総合型選抜（AO入試）も使うか", "出願時期と並行の可否を計画に入れる"],
        ["共通テスト", "志望学部で課される科目と配点", "目標点を決め、演習と復習を計画に入れる"],
        ["個別試験（文系科目）", "英語・数学・国語・社会の出題形式", "記述答案の添削と時間配分"],
        ["書類・面接", "総合型選抜で求められる書類と面接", "志望理由の言語化と面接練習"],
    ],
    ("東北大学の総合型選抜（AO入試）の対策もできますか？",
     "志望理由書などの書類と面接の準備、共通テストを課す方式の学力面の計画を担当できます。"
     "一般選抜の準備と並行できるかを、要項を確かめたうえで一緒に判断します。"),
    ("/specialty/tohoku-chiho/", "東北地方の塾（オンライン）"),
    ("首都圏の私大との併願をどう組むか",
     "東北大学を第一志望にしつつ、早慶・MARCHなど首都圏の私大を併願する組み合わせはよくあります。"
     "私大は大学ごとに形式が違うため、共通テスト・個別試験・私大の過去問に触れる時期を"
     "一つの計画にまとめておくことが大切です。"),
)

KYUSHU = univ(
    "kyushu-dai", "九州大学", "九大", "福岡県福岡市",
    "九州の国公立と私大、関西・首都圏の私大まで併願の幅が広い",
    "九州大学を目指す受験生の併願先は、九州の国公立や私大から、関西・首都圏の私大まで幅があります。"
    "併願校によって必要な科目と形式が変わるため、九大の配点を軸にしつつ、併願校の過去問に"
    "触れる時期を早めに決めておきます。",
    [
        "確認は大学の公式サイトで公表される募集要項が正本です。順番は、①志望学部と入試区分、"
        "②共通テストで課される教科・科目と配点、③個別試験の科目と配点、④面接や小論文など"
        "学力試験以外の評価の有無、の順です。",
        "個別試験の過去問は、形式と時間配分を確かめるために使います。年度ごとの変更点は大学の"
        "発表で確かめてから、演習に使う年度を選びます。",
    ],
    [
        ["入試区分", "一般選抜（前期・後期）と、ほかの選抜の有無", "出願の組み合わせを計画に入れる"],
        ["共通テスト", "志望学部で課される科目と配点", "目標点を決め、演習と復習を計画に入れる"],
        ["個別試験（文系科目）", "英語・数学・国語・社会の出題形式", "記述答案の添削と時間配分"],
        ["併願校", "九州・関西・首都圏の私大の形式", "過去問に触れる時期を決める"],
    ],
    ("九州大学の文系学部の二次試験だけを頼めますか？",
     "頼めます。英語・数学（文系）・国語・社会の記述答案の添削と、共通テストとの配分を含めた"
     "計画を担当します。共通テスト対策を学校や予備校で進めている場合は、その分を計画に組み込みます。"),
    ("/specialty/kyushu-okinawa/", "九州・沖縄の塾（オンライン）"),
    ("通塾の往復で、平日の学習時間が削られる",
     "大学受験に特化した塾は福岡市などの都市部に集まりやすく、住んでいる地域によっては"
     "通塾の往復だけで平日の時間が大きく削られます。オンラインなら、その時間を演習と復習に回せます。"),
)

HOKUDAI = univ(
    "hokudai", "北海道大学", "北大", "北海道札幌市",
    "総合入試と学部別入試のどちらで受けるかを決める",
    "北海道大学の一般選抜には、文系・理系の区分で入学して1年次の後に学部を選ぶ「総合入試」と、"
    "入学時に学部が決まる「学部別入試」があります。どちらで受けるかで、配点も出願の考え方も"
    "変わります。行きたい学部がどこまで決まっているかと、配点の両方から早めに決めます。",
    [
        "確認は大学の公式サイトで公表される募集要項が正本です。順番は、①総合入試か学部別入試か、"
        "②共通テストで課される教科・科目と配点、③個別試験の科目と配点、④面接など学力試験以外の"
        "評価の有無、の順です。",
        "総合入試で入学した場合は、入学後の成績などで学部が決まります。入試の段階では、"
        "受ける区分の配点に合わせて準備を進めます。",
    ],
    [
        ["入試区分", "総合入試（文系・理系）か学部別入試か", "志望学部の決まり具合と配点から判断する"],
        ["共通テスト", "受ける区分で課される科目と配点", "目標点を決め、演習と復習を計画に入れる"],
        ["個別試験（文系科目）", "英語・数学・国語・社会の出題形式", "記述答案の添削と時間配分"],
        ["併願校", "道内の国公立・私大、道外の私大の形式", "過去問に触れる時期を決める"],
    ],
    ("総合入試と学部別入試、どちらで受けるか相談できますか？",
     "できます。行きたい学部がどこまで決まっているかと、それぞれの区分の配点、今の科目ごとの"
     "得点を並べて、どちらの区分で準備するかを一緒に整理します。"),
    ("/specialty/hokkaido/", "北海道の塾（オンライン）"),
    ("冬の移動と長い通塾時間で、学習時間が削られる",
     "北海道は都市間の距離が長く、冬は移動にかかる時間も読みにくくなります。大学受験向けの塾が"
     "近くにない地域も多く、オンラインなら住んでいる場所に関係なく同じ授業と添削を受けられます。"),
)

NEW_PAGES = [TOHOKU, KYUSHU, HOKUDAI]

# --------------------------------------------------------------------------- #
# 上智・成成明学：本文の追加
# --------------------------------------------------------------------------- #
SOPHIA_ADD = (
    '<section id="r90-hoshiki"><h2>上智大学の一般選抜：方式ごとに確かめること</h2>'
    "<p>上智大学の一般選抜は、主にTEAPスコア利用方式（全学統一日程入試）、学部学科試験・"
    "共通テスト併用方式、共通テスト利用方式の3つに分かれます。同じ学科でも方式によって必要な科目と"
    "準備の重心が変わるため、方式を決めてから週の計画を組みます。方式の名前・科目・配点は年度ごとに"
    "変わることがあるため、必ず最新年度の募集要項で確かめてください。</p>"
    '<table class="guide-table"><caption>上智大学の一般選抜で、方式ごとに確かめること</caption>'
    "<thead><tr><th>方式</th><th>確かめること</th><th>準備の重心</th></tr></thead><tbody>"
    "<tr><td>TEAPスコア利用方式（全学統一日程入試）</td><td>英語外部試験のスコアの扱いと、大学独自試験の科目</td>"
    "<td>外部試験の受験時期と、独自試験の演習の両立</td></tr>"
    "<tr><td>学部学科試験・共通テスト併用方式</td><td>共通テストの科目と配点、学部学科試験の内容</td>"
    "<td>共通テストの得点と、学部学科試験の記述・論述</td></tr>"
    "<tr><td>共通テスト利用方式</td><td>課される教科・科目と配点</td><td>共通テストの全科目の得点</td></tr>"
    "</tbody></table>"
    "<p>英語外部試験の受験は申し込みから結果が出るまで時間がかかるため、使う場合は高2から高3の"
    "早い時期に受験時期を決めておくと、計画が崩れにくくなります。</p></section>"
    '<section id="r90-heigan"><h2>上智と併願されやすい大学と、計画のまとめ方</h2>'
    "<p>上智を志望する受験生は、早稲田・慶應、ICU、MARCHなどを併願することが多く、"
    "英語の比重が高い大学どうしでも形式はそれぞれ違います。第一志望の上智の方式を軸に、"
    "併願校の過去問に触れる時期を先に決めておきます。大学ごとの進め方は"
    '<a href="/specialty/sokei-juku/">早慶対策の塾</a>・<a href="/specialty/icu/">ICUの専門対策</a>・'
    '<a href="/specialty/march/">MARCH対策の塾</a>にまとめています。</p></section>'
)

SEISEI_ADD = (
    '<section id="r90-daigaku"><h2>成蹊・成城・明治学院の基本と、確かめる順番</h2>'
    "<p>成成明学は、成蹊大学・成城大学・明治学院大学の3校をまとめた呼び方です。いずれも東京都内に"
    "キャンパスを持つ私立大学ですが、学部の構成も入試の形式も大学ごとに違います。過去問と募集要項は"
    "大学ごとに確かめてください。</p>"
    '<table class="guide-table"><caption>成成明学の3大学の所在地と主な学部</caption>'
    "<thead><tr><th>大学</th><th>主なキャンパス</th><th>主な学部</th></tr></thead><tbody>"
    "<tr><td>成蹊大学</td><td>東京都武蔵野市</td><td>経済・経営・法・文・理工</td></tr>"
    "<tr><td>成城大学</td><td>東京都世田谷区</td><td>経済・文芸・法・社会イノベーション</td></tr>"
    "<tr><td>明治学院大学</td><td>東京都港区・神奈川県横浜市</td><td>文・経済・社会・法・国際・心理など</td></tr>"
    "</tbody></table>"
    "<p>確かめる順番は、①志望学部の一般選抜の方式（全学部統一型か学部個別型か、共通テスト利用か）、"
    "②科目と配点、③過去問での出題形式と時間配分、の順です。方式によって必要な科目が変わることが"
    "あるため、併願する大学の方式とそろえられるかも合わせて見ます。</p></section>"
    '<section id="r90-heigan"><h2>成成明学と併願されやすい大学と、計画のまとめ方</h2>'
    "<p>成成明学を受ける人は、上にMARCH、同じ層に学習院大学や獨協・國學院・武蔵などの大学、"
    "安全校に日東駒専を組み合わせることがよくあります。大学ごとに形式が違うため、"
    "標準問題の精度を上げる演習を軸にしつつ、各大学の過去問に触れる時期を先に決めておきます。"
    '大学群ごとの進め方は<a href="/specialty/march/">MARCH対策の塾</a>・'
    '<a href="/specialty/gakushuin/">学習院大学対策の塾</a>・'
    '<a href="/specialty/nitto-komasen/">日東駒専対策の塾</a>にまとめています。</p></section>'
)

ADDS = [
    ("sophia", SOPHIA_ADD, [("r90-hoshiki", "方式ごとの確認"), ("r90-heigan", "併願の組み方")]),
    ("seisei-meigaku", SEISEI_ADD, [("r90-daigaku", "3大学の基本"), ("r90-heigan", "併願の組み方")]),
]


def bump(s: str) -> str:
    s = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
               f'<meta content="{TODAY}" name="last-modified"/>', s)
    return re.sub(r'"dateModified": ?"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{TODAY}"', s)


def add_body() -> None:
    for slug, block, toc in ADDS:
        f = PUBLIC / "specialty" / slug / "index.html"
        s = f.read_text(encoding="utf-8")
        if 'id="r90-heigan"' in s:
            continue
        i = s.find('<section id="combine">')
        if i < 0:
            i = s.find('<section id="pricing-note">')
        assert i > 0, slug
        s = s[:i] + block + s[i:]
        lis = "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t in toc)
        s = s.replace('<li><a href="#method">', lis + '<li><a href="#method">', 1)
        f.write_text(bump(s), encoding="utf-8")
        print("body added", slug)


NEW_LINKS = [("/specialty/tohoku-dai/", "東北大学対策の塾"),
             ("/specialty/kyushu-dai/", "九州大学対策の塾"),
             ("/specialty/hokudai/", "北海道大学対策の塾")]


def para(cls: str, lead: str) -> str:
    return (f'<p class="{cls}">{lead}'
            + "・".join(f'<a href="{h}">{t}</a>' for h, t in NEW_LINKS) + "にまとめています。</p>")


def links() -> None:
    # フッター：医学部の後ろに3大学
    anchor = '<a href="/specialty/igakubu-juku/">医学部対策の塾</a><a href="/study-guides/juku-heiyou-norikae/">'
    add = "".join(f'<a href="{h}">{t}</a>' for h, t in NEW_LINKS)
    n = 0
    for f in PUBLIC.rglob("index.html"):
        s = f.read_text(encoding="utf-8")
        if anchor not in s or 'href="/specialty/hokudai/">北海道大学対策の塾</a><a href="/study-guides/juku' in s:
            continue
        f.write_text(s.replace(anchor, anchor.replace('<a href="/study-guides', add + '<a href="/study-guides'), 1),
                     encoding="utf-8")
        n += 1
    print("footer:", n)

    # 旧帝大対策の塾：大学別リンクを直す
    f = PUBLIC / "specialty" / "kyutei-juku" / "index.html"
    s = f.read_text(encoding="utf-8")
    old_p = "東北大学・九州大学については、本ページの設計手順（配点の確認、記述添削、併願設計）で対応します。"
    if old_p in s:
        s = s.replace(old_p, "", 1)
        s = s.replace('<a href="/specialty/hokkaido/">北海道大学</a>',
                      '<a href="/specialty/hokudai/">北海道大学</a><a href="/specialty/tohoku-dai/">東北大学</a>'
                      '<a href="/specialty/kyushu-dai/">九州大学</a>', 1)
        f.write_text(bump(s), encoding="utf-8")
        print("kyutei-juku fixed")

    # 旧帝大の確認手順・専門対策トップ・地方/県ページ
    targets = [
        ("specialty/kyutei", '<section id="pricing-note">', "大学別の進め方は、"),
        ("specialty", "<h2>志望校別の専門対策ページ</h2>", "旧帝大のうち東北大学・九州大学・北海道大学の対策は、"),
        ("specialty/tohoku-chiho", '<section id="pricing-note">', "東北大学を目指す場合の進め方は、"),
        ("specialty/kyushu-okinawa", '<section id="pricing-note">', "九州大学を目指す場合の進め方は、"),
        ("specialty/hokkaido", '<section id="pricing-note">', "北海道大学を目指す場合の進め方は、"),
        ("specialty/miyagi", '<section id="pricing-note">', "東北大学を目指す場合の進め方は、"),
        ("specialty/fukuoka", '<section id="pricing-note">', "九州大学を目指す場合の進め方は、"),
    ]
    for rel, marker, lead in targets:
        f = PUBLIC / rel / "index.html"
        if not f.exists():
            print("missing", rel)
            continue
        s = f.read_text(encoding="utf-8")
        if "r90-univ" in s:
            continue
        i = s.find(marker)
        if i < 0:
            print("marker missing", rel)
            continue
        p = para("r90-univ", lead)
        if marker.startswith("<h2>"):
            i += len(marker)
        s = s[:i] + p + s[i:]
        f.write_text(s, encoding="utf-8")
        print("univ link", rel)


JUKU_GUIDES = [
    ("/study-guides/juku-sagashikata/", "塾の探し方と決め方"),
    ("/study-guides/juku-nani-kara/", "塾で受験勉強を始めるなら何から"),
    ("/study-guides/juku-heiyou-norikae/", "今の塾と併用するか乗り換えるか"),
    ("/study-guides/hoshu-juku/", "補習塾とは（進学塾との違い）"),
    ("/study-guides/coaching-juku-erabikata/", "受験コーチング塾の選び方"),
    ("/study-guides/daigaku-12gatsu-kara/", "大学受験を12月から始める場合"),
]

# (リンク元, リンク先, 文)
TOPIC_LINKS = [
    ("specialty/igakubu-juku", "/study-guides/igakubu-mensetsu/", "医学部面接の対策"),
    ("specialty/igakubu-buntan", "/study-guides/igakubu-mensetsu/", "医学部面接の対策"),
    ("specialty/tokyo-kagaku", "/study-guides/igakubu-mensetsu/", "医学部面接の対策"),
    ("specialty/march", "/study-guides/march-bunkei-math/", "MARCH文系数学の対策"),
    ("specialty/keio", "/study-guides/keio-sho-a/", "慶應商学部A方式の対策"),
    ("specialty/keio-shogaku", "/study-guides/keio-sho-a/", "慶應商学部A方式の対策"),
    ("specialty/chihou-kokkouritsu-juku", "/study-guides/chihou-kokkouritsu-border/", "地方国公立の共通テストは何割必要か"),
    ("specialty/kokkouritsu", "/study-guides/chihou-kokkouritsu-border/", "地方国公立の共通テストは何割必要か"),
]


def guide_links() -> None:
    for rel in ("juku", "nantonaku", "chiho-juku", "hoshu"):
        f = PUBLIC / rel / "index.html"
        s = f.read_text(encoding="utf-8")
        if "r90-juku-guides" in s:
            continue
        items = [(h, t) for h, t in JUKU_GUIDES if f'href="{h}"' not in s]
        if not items:
            continue
        block = ('<section class="r90-juku-guides" id="r90-juku-guides"><h2>塾を探し始めた方へ：あわせて読みたいガイド</h2>'
                 "<p>塾選びで迷ったときに、判断の順番を整理したガイドです。</p>"
                 '<nav aria-label="塾選びのガイド" class="jump-links">'
                 + "".join(f'<a href="{h}">{t}</a>' for h, t in items) + "</nav></section>")
        i = s.find('<div class="case-cta">')
        if i < 0:
            i = s.find("</main>")
        f.write_text(s[:i] + block + s[i:], encoding="utf-8")
        print("juku guides", rel, len(items))
    for rel, href, text in TOPIC_LINKS:
        f = PUBLIC / rel / "index.html"
        if not f.exists():
            print("missing", rel)
            continue
        s = f.read_text(encoding="utf-8")
        if f'href="{href}"' in s:
            continue
        i = s.find('<section id="pricing-note">')
        if i < 0:
            print("marker missing", rel)
            continue
        p = f'<p class="r90-topic">あわせて読みたい：「<a href="{href}">{text}</a>」</p>'
        f.write_text(s[:i] + p + s[i:], encoding="utf-8")
        print("topic link", rel)
    # トップの大学群ナビに旧帝3校
    f = PUBLIC / "index.html"
    s = f.read_text(encoding="utf-8")
    anchor = '<a class="r89-home" href="/specialty/igakubu-juku/">'
    if "r90-home" not in s and anchor in s:
        add = "".join(f'<a class="r89-home r90-home" href="{h}"><span>{t.replace("大学対策の塾", "大")}</span>{t}（オンライン個別指導）'
                      '<span aria-hidden="true">↗</span></a>' for h, t in NEW_LINKS)
        s = s.replace(anchor, add + anchor, 1)
        f.write_text(s, encoding="utf-8")
        print("home univ links")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--links-only", action="store_true")
    args = ap.parse_args()
    for p in NEW_PAGES:
        w = sum(2 if ord(c) > 0x2E80 else 1 for c in p["title"])
        assert w <= 66 and len(p["title"]) <= 40, (p["slug"], w)
    if not args.links_only:
        for p in NEW_PAGES:
            path = PUBLIC / "specialty" / p["slug"] / "index.html"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(S.build_page(p), encoding="utf-8")
            print("wrote", path.relative_to(ROOT))
    add_body()
    links()
    guide_links()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
