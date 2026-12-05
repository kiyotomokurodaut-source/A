#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r129 (2026-12-06): trust & conversion overhaul.

Inserts a "who teaches / verified results" block and a
"how it proceeds (5 steps)" block immediately before the final
LINE CTA (r27:cro-mid) on the main pages, plus a compact version
on major specialty hubs. Idempotent: pages containing
id="r129-trust" are skipped.

Facts allowed (nothing beyond these):
- Representative Kuroda Kiyotomo (Univ. of Tokyo, Faculty of
  Education) teaches every student personally.
- 50+ students taught in total; results include Univ. of Tokyo,
  Keio, medical schools, competitive junior highs, foreign-
  language universities.
- Education column serialized in "Minna no Gakko Shimbun".
- No admission fee; prices exactly as /pricing/ (tax incl.,
  4 sets/month). Single correction 3,000 yen/answer, spot
  consultation 12,000 yen/60min, trial lesson 3,000 yen/1h.
- No new per-university result claims on university pages.
- Futoukou/developmental support stays within learning support
  ("we do not provide diagnosis or therapy").

    python3 tools/r129_trust_conversion.py
"""
from __future__ import annotations

from pathlib import Path

PUBLIC = Path(__file__).resolve().parents[1] / "public"
ANCHOR = "<!-- r27:cro-mid:start -->"

FACTS = """<h3>担当と実績：誰が教える塾か</h3>
<ul>
<li>代表・黒田清友（東京大学文科二類に現役合格、教育学部を卒業）が、相談から授業・答案の添削・面談まで一人で担当します。担当者が途中で変わることはありません。</li>
<li>累計指導人数は50人以上です。合格実績には、東京大学・慶應義塾大学・医学部・難関中学・外国語大学などがあります。</li>
<li>「みんなの学校新聞」で教育コラム【東大卒 黒田塾長と考える 学びの進め方】を連載しています。指導の考え方は、連載とこのサイトの学習ガイドで公開しています。</li>
<li>入塾金はありません。継続受講は、面談のみ月額24,000円、授業のみ（週1回）月額30,000円、面談＋授業は週1回54,990円・週2回79,990円・週3回104,990円（いずれも税込・月4セット）です。単発の添削（1答案3,000円）、スポット相談（60分12,000円）、体験授業（1時間3,000円）だけの利用もできます。</li>
</ul>
<p>合格者の人数や年次の内訳は公表していません。また、合格や成績の向上を保証する塾ではありません。実績は「誰が・どう教えるか」を判断する材料として公開しています。経歴と指導方針の詳細は<a href="/about/">講師紹介</a>にまとめています。</p>"""

FLOW = """<h3>進め方：相談から受講までの5つの段階</h3>
<ol>
<li><strong>無料相談（公式LINE・30分）</strong>：学年・志望校・最近の模試や答案の状況を送っていただくところから始まります。返信は代表・黒田が直接行い、原則24時間以内にお返しします。この段階で費用はかかりません。</li>
<li><strong>学習診断</strong>：送っていただいた答案・模試の結果から、失点を「知識の不足」「解法の選択ミス」「時間配分」に分け、今いちばん直すべき一点を特定します。診断の内容は、相談の中でそのままお伝えします。</li>
<li><strong>計画の作成</strong>：志望校の配点と試験までの残り期間から逆算し、週ごとに「どの教材を・どこまで進め・何で確認するか」を決めた計画を一人ひとりに作成します。学校や他の塾の課題がある場合は、その分量も計画に入れます。</li>
<li><strong>授業・面談（月4セット）</strong>：授業では答案の添削と解き直しを中心に進め、面談では計画の進み具合と次の週の配分を確認します。進み具合と計画の変更点は面談で共有し、保護者の方へも必要に応じてお伝えします。</li>
<li><strong>振り返りと計画の調整</strong>：模試や過去問演習の結果が出るたびに計画を見直します。伸びた部分は維持し、止まっている部分は教材や配分を組み直します。計画は一度作って終わりではなく、結果に合わせて更新し続けます。</li>
</ol>"""


def closing(topic: str) -> str:
    return (
        "<p>相談だけでも歓迎です。無理な勧誘はしません。入塾金はなく、費用は月額のみで始められます。"
        "担当と実績の詳細は<a href=\"/about/\">講師紹介</a>、料金の正本は<a href=\"/pricing/\">料金ページ</a>、"
        f"相談の進み方は<a href=\"/contact/?topic={topic}&amp;source=site#consultation-flow\">お問い合わせ</a>で確認できます。</p>"
    )


def topic_id(rel: str) -> str:
    if rel == "index.html":
        return "home"
    path = rel[: -len("/index.html")] if rel.endswith("/index.html") else rel
    return path.replace("/", "-")


def build_section(heading, lead, facts, flow, extra, topic):
    parts = [
        '<!-- r129:trust:start --><section class="section wrap r129-section" id="r129-trust">',
        f"<h2>{heading}</h2>",
        f"<p>{lead}</p>",
        facts,
        flow,
    ]
    if extra:
        parts.append(f"<p>{extra}</p>")
    parts.append(closing(topic))
    parts.append("</section><!-- r129:trust:end -->")
    return "".join(parts)


TIER2_HEADING = "黒田塾は、誰が・どう進める塾か"
TIER2_LEAD = "このページの対策も、代表・黒田清友が一人で担当し、相談→診断→計画→授業・面談→振り返りの流れで進めます。要点だけをここにまとめます。"
TIER2_FACTS = """<ul>
<li>代表・黒田清友（東京大学文科二類に現役合格、教育学部を卒業）が、相談から授業・答案の添削・面談まで一人で担当します。累計指導人数は50人以上で、合格実績には東京大学・慶應義塾大学・医学部・難関中学・外国語大学などがあります。</li>
<li>「みんなの学校新聞」で教育コラムを連載中です。入塾金はなく、継続受講は面談のみ月額24,000円から（税込・月4セット）。単発の添削（1答案3,000円）や体験授業（1時間3,000円）だけの利用もできます。合格や成績の向上を保証するものではありません。</li>
</ul>"""
TIER2_FLOW = """<p>進め方は、(1)公式LINEでの無料相談（30分・原則24時間以内に返信）、(2)答案・模試から失点の内訳を見る学習診断、(3)志望校の配点と残り期間から逆算する一人ひとりの計画作成、(4)授業・面談（月4セット）での添削と計画確認、(5)模試や過去問の結果ごとの振り返りと計画の調整、の5段階です。学校や他の塾の課題がある場合は、その分量も計画に入れます。</p>"""

TIER2_CANDIDATES = [
    "specialty/kyodai/index.html",
    "specialty/waseda/index.html",
    "specialty/keio/index.html",
    "specialty/meiji/index.html",
    "specialty/chuo/index.html",
    "specialty/hosei/index.html",
    "specialty/rikkyo/index.html",
    "specialty/aoyama-gakuin/index.html",
    "specialty/gakushuin/index.html",
    "specialty/doshisha/index.html",
    "specialty/ritsumeikan/index.html",
    "specialty/kansai/index.html",
    "specialty/kansai-gakuin/index.html",
    "specialty/sophia/index.html",
    "specialty/hitotsubashi/index.html",
    "specialty/kyutei/index.html",
    "specialty/igakubu/index.html",
    "specialty/suisen/index.html",
    "specialty/sogogata/index.html",
    "specialty/tsushin-kou/index.html",
    "specialty/eigo/index.html",
    "specialty/sugaku/index.html",
    "specialty/kou1-kou2/index.html",
    "specialty/ronin/index.html",
    "specialty/saijuken/index.html",
    "specialty/march-juku/index.html",
    "specialty/sokei/index.html",
    "specialty/todai-bunkei/index.html",
]

# (relative path, heading, lead, page-specific paragraph)
PRIMARY = [
    (
        "index.html",
        "黒田塾は、誰が・どう進める塾か",
        "黒田塾は、教材・授業・学習管理の入口が分かれているため、「結局、誰がどう進めてくれるのか」が見えにくい面があります。ここで、担当と実績、相談から受講までの進め方を一か所にまとめます。",
        "始める形は一つではありません。教材だけで進める方、授業と面談を継続する方、単発の添削やスポット相談だけを使う方がいます。どれが合うかは、無料相談と学習診断で現在地を確認してから決められます。最初から継続受講を前提にする必要はありません。",
    ),
    (
        "about/index.html",
        "実績と進め方を、ここで確認できます",
        "このページでは講師の経歴と指導方針を紹介しています。あわせて、相談を受けてから実際にどう進めるのかの流れも、ここにまとめます。",
        "指導事例や公開教材は、このページと学習ガイドで確認できます。「説明の仕方」が自分に合うかどうかは、公開している解説の文章で判断してください。合わないと感じた場合は、無理に相談を続ける必要はありません。",
    ),
    (
        "pricing/index.html",
        "料金の前に、担当と進め方を確認してください",
        "料金は、誰が・何を・どの頻度で担当するかとセットで見ないと比べられません。黒田塾の担当体制と、相談から受講までの進め方をここにまとめます。",
        "プラン選びで迷う場合は、面談のみ・授業のみ・面談＋授業のどれが必要かを、無料相談と学習診断で現在地から決められます。単発の添削やスポット相談から始めて、必要になってから継続受講に移ることもできます。料金はこのページが正本で、相談の場で金額が変わることはありません。",
    ),
    (
        "university-exam/index.html",
        "大学受験対策は、誰が・どう進めるかで選ぶ",
        "大学受験の塾選びでは、科目ごとの授業の質だけでなく、共通テストと二次試験を一つの計画で見てくれるか、担当が最後まで変わらないかが結果を左右します。黒田塾の体制と進め方をまとめます。",
        "黒田塾では、共通テストと二次試験の配分を一つの計画の中で管理します。模試の結果が出るたびに配分を見直し、科目ごとの優先順位を組み直します。学校や予備校の課題がある場合は、その分量も計画に入れて配分します。",
    ),
    (
        "junior-high-exam/index.html",
        "中学受験の伴走は、誰が・どう進めるかで選ぶ",
        "中学受験は、集団塾の授業と宿題を家庭でどう回すかが負担になりやすい受験です。黒田塾の担当体制と、相談から受講までの進め方をまとめます。",
        "黒田塾では、集団塾の宿題と復習を週の計画の中に組み込み、保護者の方がすべてを管理し続けなくてよい形を目指します。進み具合と計画の変更点は面談で保護者の方と共有し、次の週の配分を一緒に確認します。",
    ),
    (
        "online-tutoring/index.html",
        "オンライン個別指導は、誰が・どう進めるかで選ぶ",
        "オンラインの個別指導は、授業の時間だけでなく、授業と自習の切り分けと、授業の外での計画管理まで含めて設計されているかで効果が変わります。黒田塾の体制と進め方をまとめます。",
        "授業はビデオ通話で行い、答案は撮影して共有し、指摘は文章で残します。授業で扱うのは「その場で直すべき答案と解き方」に絞り、自習で進める範囲は計画に明記します。通学時間がかからない分、学校や部活の予定に合わせて週の計画を組めます。",
    ),
    (
        "todai-juku/index.html",
        "東大対策は、誰が・どう進めるかで選ぶ",
        "東大対策は科目数が多く、過去問の添削と週ごとの計画を同じ担当者が見るかどうかで、科目間の配分が決まります。黒田塾の体制と進め方をまとめます。",
        "黒田塾では、東大の過去問の答案添削と週の計画を同じ担当が見ます。科目ごとに勉強を足し算するのではなく、合計点から逆算して、伸ばす科目と維持する科目を配分します。大手予備校や学校との併用も前提にできます。",
    ),
    (
        "specialty/march/index.html",
        "MARCH対策は、誰が・どう進めるかで選ぶ",
        "MARCH対策は、第一志望だけでなく併願する大学まで含めて計画を管理できるかが要点です。黒田塾の担当体制と進め方をまとめます。",
        "黒田塾では、併願する大学の過去問の配分を一つの計画の中で管理します。第一志望は複数年分を通しで解いて解き直し、併願校は形式確認を中心にするなど、志望順位と残り期間で配分を変えます。大学ごとの出題形式に合わせた直し方まで、添削で示します。",
    ),
    (
        "specialty/sokei-juku/index.html",
        "早慶対策は、誰が・どう進めるかで選ぶ",
        "早慶対策は、早稲田と慶應で学部・方式ごとに出題形式が異なり、形式別に計画を分けられるかが要点です。黒田塾の担当体制と進め方をまとめます。",
        "黒田塾では、志望学部と受験方式を先に確定させ、方式ごとに過去問演習の対象と順番を組みます。早稲田と慶應を併願する場合も、共通する土台の訓練と学部別の形式対応を分けて、一つの計画で配分します。",
    ),
    (
        "specialty/kankandoritsu/index.html",
        "関関同立対策は、誰が・どう進めるかで選ぶ",
        "関関同立対策は、4大学で配点と出題形式が異なり、配点から科目の優先順位を並べ替えられるかが要点です。黒田塾の担当体制と進め方をまとめます。",
        "黒田塾では、志望する大学の配点の違いから科目配分を組み立てます。関西圏以外の地域からもオンラインで同じ内容を受けられ、推薦・総合型を併願する場合は、書類と面接の準備も同じ担当が続けます。",
    ),
    (
        "specialty/futoukou-tsushin/index.html",
        "不登校・通信制からの受験は、誰が・どう進めるかで選ぶ",
        "不登校・通信制高校からの大学受験は、出席状況ではなく現在の学習位置から、続けられる量で計画を組めるかが要点です。黒田塾の担当体制と進め方をまとめます。",
        "黒田塾の支援は学習の範囲です。現在の学習位置から、無理のない量とペースで計画を組み、体調や特性に合わせて調整します。進み具合は保護者の方との面談で共有します。診断や療育は行いません。",
    ),
    (
        "study-guides/juku-toriaezu/index.html",
        "「とりあえず」で比べるとき、黒田塾はこういう塾です",
        "塾を「とりあえず」で探し始めた段階では、比べる材料がそろっていないことが多いものです。比較の材料として、黒田塾の担当・実績・進め方をここにまとめます。",
        "志望校や目的がまだ決まっていなくても相談できます。その場合は、目的・科目・予算の3つを整理するところから始めます。他の塾と比較検討している段階でも構いません。比べたうえで合わなければ、それも一つの判断です。",
    ),
    (
        "contact/index.html",
        "相談の前に、担当と進め方を確認できます",
        "相談するかどうかを決める前に、誰が対応し、相談のあとどう進むのかを確認できます。黒田塾の担当体制と進め方をまとめます。",
        "相談でうかがうのは、学年・志望校・今の学習状況（答案や模試の結果があれば、その内容）です。相談のあとに受講を無理にお勧めすることはありません。単発の添削やスポット相談だけの利用もできます。",
    ),
]


def main() -> int:
    changed, skipped = [], []
    for rel, heading, lead, extra in PRIMARY:
        f = PUBLIC / rel
        t = f.read_text(encoding="utf-8")
        if 'id="r129-trust"' in t or ANCHOR not in t:
            skipped.append(rel)
            continue
        sec = build_section(heading, lead, FACTS, FLOW, extra, topic_id(rel))
        f.write_text(t.replace(ANCHOR, sec + ANCHOR, 1), encoding="utf-8")
        changed.append(rel)
    for rel in TIER2_CANDIDATES:
        f = PUBLIC / rel
        if not f.exists():
            continue
        t = f.read_text(encoding="utf-8")
        if 'id="r129-trust"' in t or ANCHOR not in t:
            skipped.append(rel)
            continue
        sec = build_section(TIER2_HEADING, TIER2_LEAD, TIER2_FACTS, TIER2_FLOW, None, topic_id(rel))
        f.write_text(t.replace(ANCHOR, sec + ANCHOR, 1), encoding="utf-8")
        changed.append(rel)
    print(f"changed={len(changed)}")
    for c in changed:
        print(" ", c)
    print(f"skipped={len(skipped)}")
    for s in skipped:
        print(" ", s)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
