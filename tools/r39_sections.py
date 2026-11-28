#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r39（2026-11-29）第17弾: 既存ページの補強と、第16弾の目次残件の回収。

    python3 tools/r39_sections.py           # 適用
    python3 tools/r39_sections.py --check   # 変更の有無だけ確認

やること:

* 目次（r7-toc）の残件回収（第16弾の申し送り）
  - /specialty/shoronbun/   #single-menu・#grading-flow
  - /specialty/sogogata/    #single-menu
  - /specialty/suisen/      #single-menu
  - /specialty/kou1-kou2/   #early-start
* /for-parents/           週次の進捗共有（#progress-sharing）と年間の費用（#cost-plan）、FAQ 2問
* /specialty/kokkouritsu/ 二次の記述4科目の見方（#kijutsu-shitai）と目次・FAQ 1問
* /specialty/nijishiken/  同上（#kijutsu-shitai）と目次・FAQ 1問
* /study-guides/          新ガイドのカード
* /site-map/              新ガイドの項目

事実は公開済みの料金表（月額5プラン・年間一括は12か月を10か月分・単発添削1答案3,000円・
スポット相談60分12,000円・添削の回数・保護者面談の範囲）だけを使う。確認していない
割引・特典・日数は書かない。何度実行しても同じ結果になる。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import r38_sections as S  # noqa: E402  (第16弾のヘルパーを再利用する)

read = S.read
write = S.write
touch_dates = S.touch_dates
insert_before = S.insert_before
add_faq = S.add_faq
tbl = S.tbl
td = S.td

NEW_GUIDE = "/study-guides/chihou-online-strategy/"
NEW_LABEL = "地方から東大・京大・早慶を目指すオンライン学習戦略"

# --------------------------------------------------------------------------- #
# 目次（r7-toc）に第16弾の新セクションを追記する
# --------------------------------------------------------------------------- #
TOC_FIXES = [
    ("/specialty/shoronbun/", [
        ('<li><a href="#pricing-note">料金について</a></li>',
         '<li><a href="#pricing-note">料金について</a></li>'
         '<li><a href="#single-menu">単発添削・スポット相談</a></li>'
         '<li><a href="#grading-flow">添削の4段階</a></li>'),
    ]),
    ("/specialty/sogogata/", [
        ('<li><a href="#pricing-note">料金について</a></li>',
         '<li><a href="#pricing-note">料金について</a></li>'
         '<li><a href="#single-menu">単発添削・スポット相談</a></li>'),
    ]),
    ("/specialty/suisen/", [
        ('<li><a href="#pricing-note">料金について</a></li>',
         '<li><a href="#pricing-note">料金について</a></li>'
         '<li><a href="#single-menu">単発添削・スポット相談</a></li>'),
    ]),
    ("/specialty/kou1-kou2/", [
        ('<li><a href="#pricing-note">料金について</a></li>',
         '<li><a href="#early-start">高1後半〜高2末の組み方</a></li>'
         '<li><a href="#pricing-note">料金について</a></li>'),
    ]),
]

# --------------------------------------------------------------------------- #
# 共通の表
# --------------------------------------------------------------------------- #
PROGRESS_TABLE = tbl(
    ["確認したいこと", "いつ", "どこで分かるか"],
    [22, 18, 60],
    [
        [td("次に何をするか"), td("毎週", True),
         td("面談で決めた計画（教材・範囲・終了条件）。ご家庭と共有する形は相談のうえで決める")],
        [td("答案がどう変わったか"), td("添削の返却時", True),
         td("返却に「次に直す一点」を添える。書き直した答案で同じ指摘が減ったかを見る")],
        [td("計画が回っているか"), td("毎週の面談", True),
         td("予定と実際を比べ、終わらなかった理由を量・難度・時間に分ける")],
        [td("家庭での関わり方"), td("月1回", True),
         td("保護者面談。面談＋授業（週2回・週3回）に含む。週1回・面談のみでの扱いは契約前に確認する")],
    ],
)

COST_ROWS = [
    ("面談＋授業（週3回）", "104,990円", "1,259,880円", "1,049,900円"),
    ("面談＋授業（週2回）", "79,990円", "959,880円", "799,900円"),
    ("面談＋授業（週1回）", "54,990円", "659,880円", "549,900円"),
    ("授業のみ（週1回）", "30,000円", "360,000円", "300,000円"),
    ("面談のみ", "24,000円", "288,000円", "240,000円"),
]
COST_TABLE = tbl(
    ["プラン", "月額（税込）", "12か月（毎月払い）", "年間一括（10か月分）"],
    [26, 18, 28, 28],
    [[td(n), td(m, True), td(y, True), td(l, True)] for n, m, y, l in COST_ROWS],
    caption="公開している月額（税込・月4セット）を12か月分にした額。実施回数は日程により調整する",
)

KIJUTSU_TABLE = tbl(
    ["科目", "答案で見る点", "書き直しの単位"],
    [14, 50, 36],
    [
        [td("英語"), td("設問が求める要素（理由・要約・語数）が入っているか。和訳は文の骨格、"
                     "英作文は日本語の構成を先に決めてから英語に置き換えているか"),
         td("同じ1題を、要素を3つに絞って書き直す")],
        [td("国語"), td("本文の根拠と設問の要求が対応しているか。要素の過不足と、字数内の配分"),
         td("根拠の位置を指させるかを先に確認し、答案を書き直す")],
        [td("数学"), td("使う条件と最初の方針を書いているか。場合分けの抜け、論証の飛躍、"
                     "部分点になる途中過程"),
         td("方針だけを3行で書き直し、そのあと答案を通す")],
        [td("地歴"), td("問いの要求（原因・影響・比較）に沿って要素を選び、因果でつないでいるか。"
                     "用語の羅列で終わっていないか"),
         td("要素を並べ替えてから、制限字数で書き直す")],
    ],
)

# --------------------------------------------------------------------------- #
# /for-parents/
# --------------------------------------------------------------------------- #
FOR_PARENTS = (
    '<section id="progress-sharing"><h2>週次で、何が共有されるのか</h2>'
    "<p>オンラインの個別指導では、教室でお子さまの様子を見る機会が減ります。そのぶん、"
    "何を・いつ・どこで確認できるかを先に決めておくと、毎日の声かけに頼らずに済みます。"
    "黒田塾では、次の4つを確認の入口にしています。</p>"
    + PROGRESS_TABLE +
    "<p>計画と進み具合を、どの方法（テキスト・写真・通話）でどの頻度で共有するかは、"
    "面談で相談して決めます。答案の添削は、返却のときに「次に直す一点」を添えて返すため、"
    "お子さまの変化を保護者の方も追えます。面談＋授業（週2回・週3回）には保護者面談が"
    "月1回含まれます。週1回のプランと面談のみのプランでの扱いは、契約前に確認してください。</p>"
    "<p>地方から難関大を目指す場合の週の組み方と、情報・添削・過去問のペース管理の整え方は"
    f'「<a href="{NEW_GUIDE}">{NEW_LABEL}</a>」にまとめました。</p></section>'
    '<section id="cost-plan"><h2>費用の見通しを、年間で確認する</h2>'
    "<p>月額の数字だけで比べると、続けた場合の総額が見えにくくなります。12か月続けた場合と、"
    "年間一括（12か月分を10か月分の額で前払い）を使った場合を並べておくと、途中で回数を"
    "変えるかどうかの判断もしやすくなります。</p>"
    + COST_TABLE +
    "<p>いずれも税込・月4セット分です。年間一括の途中解約・休会の扱い、支払い方法は"
    "契約前に確認してください。市販教材の購入費は実費です。単発添削（1答案3,000円）と"
    "スポット相談（60分12,000円）は、継続契約なしで使えます。金額の正本は"
    '<a href="/pricing/">料金・プラン</a>です。</p></section>'
)

FOR_PARENTS_QA = [
    ("授業の進み具合は、どうやって確認できますか？",
     "面談で決めた計画と進み具合は、ご家庭と共有する形を相談のうえで決めます。答案の添削は"
     "返却時に「次に直す一点」を添えて返すため、お子さまの変化を保護者の方も追えます。"
     "面談＋授業（週2回・週3回）には保護者面談が月1回含まれます。週1回のプランと面談のみの"
     "プランでの扱いは、契約前に確認してください。"),
    ("年間の費用は、どのくらいになりますか？",
     "継続受講は月額・税込・月4セットで、面談のみ24,000円、授業のみ（週1回）30,000円、"
     "面談＋授業は週1回54,990円・週2回79,990円・週3回104,990円です。年間一括は12か月分を"
     "10か月分の額で前払いします（例：面談＋授業週1回は549,900円）。単発添削1答案3,000円、"
     "スポット相談60分12,000円を組み合わせることもできます。市販教材の購入費は実費です。"),
]

# --------------------------------------------------------------------------- #
# /specialty/kokkouritsu/ ・ /specialty/nijishiken/
# --------------------------------------------------------------------------- #
KOKKOURITSU = (
    '<section id="kijutsu-shitai"><h2>国公立二次の記述は、4科目を同じ順番で見る</h2>'
    "<p>国公立の二次試験は、多くの大学で記述・論述が中心です。学部によって英語・国語・数学・"
    "地歴の配分は変わりますが、答案を見る順番は共通にできます。設問の要求を読み、要素を拾い、"
    "並べ、字数に収める。この順番が崩れている答案は、表現を直しても点が動きません。"
    "添削では、どの段階で止まっているかを先に分けます。</p>"
    + KIJUTSU_TABLE +
    "<p>添削は、面談＋授業（週1回）で月4通まで、週2回・週3回は回数無制限です。1通だけ見たい"
    "場合は単発添削（1答案3,000円・税込）を使えます。記述の作り方そのものは"
    '<a href="/study-guides/kijutsu-kakenai/">記述問題が書けない原因と対策</a>、地方からの'
    "対策の組み方は"
    f'「<a href="{NEW_GUIDE}">{NEW_LABEL}</a>」にまとめました。</p></section>'
)

NIJISHIKEN = (
    '<section id="kijutsu-shitai"><h2>記述は、4科目を同じ順番で見る</h2>'
    "<p>二次試験の記述は、科目が変わっても答案の作り方は共通です。設問の要求を読み、要素を拾い、"
    "並べ、字数に収める。この順番のどこで崩れているかを分けないと、表現だけを直しても点は"
    "動きません。添削では、科目ごとの見る点を変えながら、直す順番は同じにそろえます。</p>"
    + KIJUTSU_TABLE +
    "<p>添削は、面談＋授業（週1回）で月4通まで、週2回・週3回は回数無制限です。1通だけ見たい"
    "場合は単発添削（1答案3,000円・税込）を使えます。科目は英語・数学・国語・社会・小論文です。"
    "答案の共有方法と返却の期日は、申込み時に決めます。"
    '<a href="/study-guides/kijutsu-kakenai/">記述問題が書けない原因と対策</a>もあわせて'
    "ご覧ください。</p></section>"
)

KOKKOURITSU_QA = [
    ("国公立二次の記述は、どの科目まで見てもらえますか？",
     "英語の英作文・要約・和訳、国語の現代文と古文・漢文の記述、数学の答案（方針・場合分け・"
     "論証）、地歴の論述を見ます。大学二次試験レベルの物理・化学・生物・地学は対象外です。"
     "添削は面談＋授業（週1回）で月4通まで、週2回・週3回は回数無制限、単発添削は1答案3,000円です。"),
]
NIJISHIKEN_QA = [
    ("記述の添削は、何科目まで見てもらえますか？",
     "英語・数学・国語・社会・小論文です。二次試験で使う科目のうち、大学二次試験レベルの"
     "物理・化学・生物・地学は対象外です。添削は面談＋授業（週1回）で月4通まで、週2回・週3回は"
     "回数無制限、単発添削は1答案3,000円です。科目数と頻度は、志望校の形式に合わせて診断で整理します。"),
]

# --------------------------------------------------------------------------- #
# /study-guides/ のカードと /site-map/
# --------------------------------------------------------------------------- #
CARD = (
    '<article class="r17-guide-card" data-r17-card data-category="support">'
    '<span class="r17-category">保護者・学習支援</span>'
    f'<h3><a href="{NEW_GUIDE}">{NEW_LABEL}</a></h3>'
    "<p>地方から東大・京大・早慶を目指すとき、差が出やすいのは受験情報・答案添削の機会・"
    "過去問演習のペース管理です。その差をオンラインでどう埋めるか、週次運用の例、"
    "保護者が進捗と費用を確かめる方法、国公立二次の記述添削の体制までを整理します。</p></article>"
)
CARD_ANCHOR = ('<article class="r17-guide-card" data-r17-card data-category="support">'
               '<span class="r17-category">保護者・学習支援</span>'
               '<h3><a href="/study-guides/parents-kyotsu-6-weeks/">')

SITEMAP_ITEM = (f'<li><a href="{NEW_GUIDE}">{NEW_LABEL}</a></li>')
SITEMAP_ANCHOR = '<li><a href="/study-guides/chugaku-juku-follow/">'

TOC_KIJUTSU = ('<li><a href="#pricing-note">料金について</a></li>',
               '<li><a href="#pricing-note">料金について</a></li>'
               '<li><a href="#kijutsu-shitai">二次の記述（4科目）</a></li>')


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    chk = args.check

    # --- 目次の残件（第16弾の申し送り）
    for path, fixes in TOC_FIXES:
        raw = read(path)
        original = raw
        for old, new in fixes:
            if new in raw:
                continue
            if old not in raw:
                raise SystemExit(f"{path}: 目次のアンカーが見つからない: {old}")
            raw = raw.replace(old, new, 1)
        if raw != original:
            raw = touch_dates(raw)
        write(path, raw, chk)

    # --- /for-parents/
    raw = read("/for-parents/")
    if 'id="progress-sharing"' not in raw:
        raw = insert_before(raw, "<!-- r27:cro-mid:start -->", FOR_PARENTS, "/for-parents/")
        raw = add_faq(raw, "/for-parents/", FOR_PARENTS_QA)
        raw = touch_dates(raw)
    write("/for-parents/", raw, chk)

    # --- /specialty/kokkouritsu/
    raw = read("/specialty/kokkouritsu/")
    if 'id="kijutsu-shitai"' not in raw:
        raw = insert_before(raw, "<!-- r27:cro-mid:start -->", KOKKOURITSU,
                            "/specialty/kokkouritsu/")
        raw = raw.replace(*TOC_KIJUTSU, 1)
        raw = add_faq(raw, "/specialty/kokkouritsu/", KOKKOURITSU_QA)
        raw = touch_dates(raw)
    write("/specialty/kokkouritsu/", raw, chk)

    # --- /specialty/nijishiken/
    raw = read("/specialty/nijishiken/")
    if 'id="kijutsu-shitai"' not in raw:
        raw = insert_before(raw, "<!-- r27:cro-mid:start -->", NIJISHIKEN,
                            "/specialty/nijishiken/")
        raw = raw.replace(*TOC_KIJUTSU, 1)
        raw = add_faq(raw, "/specialty/nijishiken/", NIJISHIKEN_QA)
        raw = touch_dates(raw)
    write("/specialty/nijishiken/", raw, chk)

    # --- /study-guides/ のカード
    raw = read("/study-guides/")
    if NEW_GUIDE not in raw:
        raw = insert_before(raw, CARD_ANCHOR, CARD, "/study-guides/")
        raw = touch_dates(raw)
    write("/study-guides/", raw, chk)

    # --- /site-map/
    raw = read("/site-map/")
    if NEW_GUIDE not in raw:
        raw = insert_before(raw, SITEMAP_ANCHOR, SITEMAP_ITEM, "/site-map/")
        raw = touch_dates(raw)
    write("/site-map/", raw, chk)

    # --- /specialty/nijishiken/ からも新ガイドへ（被リンクを確保する）
    raw = read("/specialty/nijishiken/")
    if NEW_GUIDE not in raw:
        anchor = ('<a href="/study-guides/kijutsu-kakenai/">記述問題が書けない原因と対策</a>'
                  "もあわせて" + "ご覧ください。</p></section>")
        if anchor not in raw:
            raise SystemExit("nijishiken: 記述セクションの末尾が見つからない")
        raw = raw.replace(
            anchor,
            "もあわせて" + "ご覧ください。</p>"
            + f'<p>地方からの対策の組み方は「<a href="{NEW_GUIDE}">{NEW_LABEL}</a>」に'
            + "まとめました。</p></section>",
            1,
        )
        raw = touch_dates(raw)
    write("/specialty/nijishiken/", raw, chk)

    # --- /area/ からも新ガイドへ（地方からの導線）
    raw = read("/area/")
    if NEW_GUIDE not in raw:
        anchor = "<h2>全国47都道府県の地域ページ</h2>"
        if anchor not in raw:
            raise SystemExit("area: 地域ページの見出しが見つからない")
        blurb = (
            "<p>地方から東大・京大・早慶を目指す場合に、都市部との差が出やすい受験情報・"
            "答案添削の機会・過去問演習のペース管理をどう埋めるかは、"
            f'「<a href="{NEW_GUIDE}">{NEW_LABEL}</a>」にまとめました。</p>'
        )
        raw = raw.replace(anchor, blurb + anchor, 1)
        raw = touch_dates(raw)
    write("/area/", raw, chk)

    if not (PUBLIC / NEW_GUIDE.strip("/") / "index.html").exists():
        print(f"note: {NEW_GUIDE} は未生成。先に tools/r39_pages.py を実行する", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
