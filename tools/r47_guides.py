#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r47（2026-11-29）: 順位監査2026-11-29の残り改善候補を実施する。

    python3 tools/r47_guides.py            # 生成（既存ファイルは上書き）
    python3 tools/r47_guides.py --check    # 生成せず、題名・説明文・見出しだけ点検

追加する記事:

* /study-guides/kyotsu-math-time/  共通テスト数学の時間配分ハブ（目標KW #39。
  Ⅰ・A／Ⅱ・B・Cに分散した時間配分ページを総称KWで受ける入口。配分の数値は
  既存の kyotsu-math-1a / kyotsu-math-2bc の掲載値だけを使う）
* /study-guides/juku-toriaezu/      「塾 とりあえず」（目標KW #11。塾探しを
  始めた段階で決める順番と比較の確認項目）
* /study-guides/juku-nani-kara/     「塾 何から 始める」（目標KW #13。塾で
  受験勉強を始めるときの最初の手順）

組み立ては tools/kyotsu_r33.py と同じ型（テンプレートは kyotsu-6weeks-student、
「信頼と相談の型」・FAQ＋FAQPage JSON-LD・LINE CTA）。
生成後は tools/related_links_r31.py・tools/guides_itemlist_r31.py・
tools/ga4_r28.py・tools/line_cro_r28.py・tools/seo_deep_fix_r32.py・
tools/md_export_r26.py・build.py --check を通すこと。
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import site_entity_r24 as E  # noqa: E402

SITE = E.SITE
TEMPLATE = PUBLIC / "study-guides/kyotsu-6weeks-student/index.html"
TODAY = "2026-11-29"
OA_BASE = "https://line.me/R/oaMessage/%40670gzfpd/?"


def entity_nodes() -> dict[str, dict]:
    raw = (PUBLIC / "index.html").read_text(encoding="utf-8")
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S):
        data = json.loads(block)
        found = {}
        for node in data.get("@graph", []):
            if node.get("@type") in ("WebSite", "EducationalOrganization", "Person"):
                found[node["@type"]] = node
        if len(found) == 3:
            return found
    raise SystemExit("トップページから共通ノードを読めませんでした")


NODES = entity_nodes()

ARTICLES = [
    # =================================================================== #
    {
        "slug": "kyotsu-math-time",
        "short": "共通テスト数学の時間配分",
        "title": "共通テスト数学の時間配分｜ⅠA・ⅡBCの70分の使い方｜黒田塾",
        "description": (
            "共通テスト数学の時間配分を、数学Ⅰ・Aと数学Ⅱ・B・Cの両方について70分の配分の目安で"
            "整理します。科目ごとの詳しい配分表への入口と、2科目を通して解く練習の進め方、"
            "止まる判断の基準をまとめました。"
        ),
        "h1": "共通テスト数学の時間配分は、科目ごとに70分の配分を先に決める",
        "intro": (
            "共通テストの数学は、数学①（数学Ⅰ・数学A）と数学②（数学Ⅱ・数学B・数学C）の2科目とも"
            "70分・100点です。ただ、中身の構成は科目ごとに違うため、時間配分も科目ごとに決める必要があります。"
            "このページでは、両科目に共通する配分の原則と、科目ごとの配分の早見をまとめ、"
            "詳しい大問別の配分表がある各科目のページへ案内します。"
        ),
        "summary": [
            "数学①・数学②とも70分・100点。配分は科目ごとに分けて決める",
            "共通の原則は「見直しの時間を先に引く」「1問に3分以上止まらない」「大問の最後の設問は捨てる判断を持つ」",
            "数学Ⅰ・Aは第1問・第2問で60点前後。ここを固める配分にする",
            "数学Ⅱ・B・Cは選択3項目を最初の3分で決めることが配分の前提になる",
        ],
        "sections": [
            {
                "h2": "配分の原則は両科目で共通",
                "paras": [
                    "科目が違っても、時間配分で失敗する形は共通しています。1問に長く止まって後半の大問に"
                    "手がつかない、見直しの時間が残らず計算ミスを落とす、解く順番が毎回変わって"
                    "時間の感覚が育たない、の3つです。配分を先に決めるのは、この3つをまとめて防ぐためです。",
                ],
                "bullets": [
                    "見直しの時間を最初に引く。残り時間で大問ごとの配分を決める",
                    "1問に3分以上止まったら、いったん次へ進む。後で戻る前提で印をつける",
                    "大問の最後の設問は、時間がなければ捨てる。部分点は前の設問にある",
                    "配分は得意・不得意で入れ替えてよい。変えないのは合計70分と見直しの確保",
                ],
                "after": [
                    "この原則を土台に、科目ごとの構成に合わせて配分を置きます。次に科目別の早見を示します。",
                ],
            },
            {
                "h2": "数学Ⅰ・Aの配分早見（70分・4大問）",
                "paras": [
                    "数学Ⅰ・Aは70分・100点・4大問で、第1問30点・第2問30点・第3問20点・第4問20点が目安です"
                    "（小問別の配点は非公開のため、内訳は黒田塾の推定）。第1問と第2問で60点前後を占めるため、"
                    "配分は前半の大問を固める形にします。",
                ],
                "table": {
                    "caption": "数学Ⅰ・Aの配点の目安と目標時間（70分・配点は黒田塾の推定）",
                    "head": ["大問", "内容", "配点", "目標時間"],
                    "rows": [
                        ["第1問", "数と式・2次関数・図形と計量", "30点", "18分"],
                        ["第2問", "2次関数・データの分析", "30点", "24分"],
                        ["第3問", "図形の性質", "20点", "13分"],
                        ["第4問", "場合の数と確率", "20点", "10分"],
                        ["—", "見直し", "—", "5分"],
                    ],
                },
                "after": [
                    "解く順番の決め方、止まる判断、2026年度の結果から見える弱点は、"
                    "「数学Ⅰ・Aの時間配分」のページで大問ごとに整理しています。",
                ],
            },
            {
                "h2": "数学Ⅱ・B・Cの配分早見（70分・選択3項目）",
                "paras": [
                    "数学Ⅱ・B・Cは70分・100点で、必答の2大問に加えて、数列・統計的な推測・ベクトル・"
                    "平面上の曲線と複素数平面の4項目から3項目を選んで解答します。"
                    "配分の前提になるのは、解き始める前に選択を決めることです。",
                ],
                "table": {
                    "caption": "数学Ⅱ・B・Cの時間配分（70分）",
                    "head": ["順序", "内容", "時間"],
                    "rows": [
                        ["1", "選択3項目を決めてマークする", "3分"],
                        ["2", "必答1（三角関数など）", "11分"],
                        ["3", "必答2（指数・対数など）", "11分"],
                        ["4", "選択1（得意分野）", "14分"],
                        ["5", "選択2", "14分"],
                        ["6", "選択3（前半の小問だけでも取る）", "14分"],
                        ["—", "見直し", "3分"],
                    ],
                },
                "after": [
                    "選択項目ごとの性格と見極め方は、「数学Ⅱ・B・Cの配分と選択」のページで整理しています。"
                    "「3問とも完答」を狙う必要はなく、2問を完答し3問目の前半を取る形でも70点台に届きます。",
                ],
            },
            {
                "h2": "2科目を通して解く練習の進め方",
                "paras": [
                    "本番は数学①と数学②を同じ日に続けて解きます。科目ごとに配分を決めたら、"
                    "休みの日に本番と同じ順番・同じ時刻で2科目を通して解く練習を入れてください。"
                    "1科目だけの練習では分からない、集中力の切れ方と時間感覚のずれが見えます。",
                    "通しで解いた後は、科目ごとに「配分どおりに進めたか」「止まったのはどの大問か」を"
                    "記録します。点数よりも、配分からのずれの記録が次の配分の修正材料になります。",
                ],
                "cta": "模試の得点と志望校を送ってもらえれば、どちらの科目の配分から直すべきか一緒に決められます。",
            },
            {
                "h2": "時間が足りなくなる原因の切り分け",
                "paras": [
                    "「時間が足りない」は1つの原因ではありません。配分を変える前に、"
                    "どの原因で時間を使っているかを切り分けてください。原因が違えば、直す練習も変わります。",
                ],
                "table": {
                    "caption": "時間が足りなくなる原因と対処",
                    "head": ["原因", "よくある形", "対処"],
                    "rows": [
                        ["計算が遅い", "解法は分かるが計算で時間を使う", "計算だけの短時間練習を分けて行う"],
                        ["読み違い", "条件を見落として解き直しになる", "問題文の条件に線を引く習慣をつける"],
                        ["方針が立たない", "1問に長く止まる", "3分で次へ進む判断を練習に入れる"],
                        ["選択で迷う", "Ⅱ・B・Cで解きながら選ぶ", "解く前に3項目を決めてマークする"],
                    ],
                },
            },
            {
                "h2": "まとめ：配分は科目ごとに決め、通しで確かめる",
                "paras": [
                    "共通テスト数学の時間配分は、①原則（見直しを先に引く・止まる判断）を決める、"
                    "②科目ごとの配分表に落とす、③2科目を通して解いてずれを記録する、の順で固めます。"
                    "科目別の詳しい配分は、このページから各科目のページに進んでください。",
                ],
            },
        ],
        "faq": [
            ("共通テスト数学の時間配分は、科目ごとに違いますか？",
             "違います。数学①（Ⅰ・A）も数学②（Ⅱ・B・C）も70分・100点ですが、Ⅰ・Aは4大問の配分、"
             "Ⅱ・B・Cは必答2大問と選択3項目の配分が中心になります。このページに両方の早見を載せています。"),
            ("見直しの時間は何分残すべきですか？",
             "目安は数学Ⅰ・Aで5分、数学Ⅱ・B・Cで3分です。見直しでは新しい問題を解かず、"
             "計算の追跡と解答欄のずれの確認だけを行います。"),
            ("数学①と数学②、どちらから対策すべきですか？",
             "志望校の配点で決めます。両方とも配点が同じなら、模試で配分からのずれが大きい科目からです。"
             "得点の内訳が分からない場合は、まず1回分を通しで解いて記録を取るところから始めてください。"),
            ("時間配分は模試でどう練習しますか？",
             "模試のたびに、大問ごとの開始時刻と終了時刻を問題冊子に書き残してください。"
             "終わった後に配分表と並べると、止まった大問と原因が特定できます。点数だけでは配分は直せません。"),
        ],
        "related": [
            ("/study-guides/kyotsu-math-1a/", "数学Ⅰ・Aの時間配分"),
            ("/study-guides/kyotsu-math-2bc/", "数学Ⅱ・B・Cの配分と選択"),
            ("/study-guides/kyotsu-kakomon/", "共通テスト過去問の使い方"),
            ("/specialty/kyotsu-test/", "共通テスト対策"),
        ],
        "keywords": "共通テスト,数学,時間配分,数学ⅠA,数学ⅡBC,70分",
        "cta_title": "自分の配分を、模試の記録で確かめる",
        "cta_body": (
            "黒田塾の無料の受験戦略診断（30分・オンライン）では、模試の大問ごとの記録と志望校の配点から、"
            "科目ごとの時間配分の直し方を一緒に決めます。相談だけでも歓迎で、無理な勧誘はしません。"
            "公式LINEには原則24時間以内に返信します。"
        ),
        "cta_msg": "共通テスト数学の時間配分を相談したいです。学年・志望校・模試の得点を送ります。",
    },
    # =================================================================== #
    {
        "slug": "juku-toriaezu",
        "short": "塾をとりあえず探し始めた方へ",
        "title": "塾はとりあえず何をすればいい？探し始めの確認項目と順番｜黒田塾",
        "description": (
            "「とりあえず塾」と探し始めた段階で決めることは3つだけです。目的・科目・予算の順に"
            "確認する項目、形式の違い、相談や体験で見るべき点を整理します。決めきれないまま"
            "時間だけ過ぎる失敗の避け方もまとめました。"
        ),
        "h1": "「とりあえず塾」を探し始めたら、決めることは3つだけ",
        "intro": (
            "塾を探し始めたばかりで、相場も形式の違いも分からないのは普通のことです。"
            "その段階で志望校も科目も全部決める必要はありません。比較を始めるために必要なのは、"
            "目的・科目・予算の3つを大まかに置くことだけです。この記事では、探し始めの順番と、"
            "相談や体験の場で確認すべき項目を整理します。"
        ),
        "summary": [
            "最初に決めるのは目的・科目・予算の3つ。志望校の最終決定は後でよい",
            "形式は集団・個別・オンラインで向いている生徒が違う。授業の回数より「計画を誰が作るか」を見る",
            "相談・体験では、担当の交代・学習計画・答案添削・料金の総額の4点を確認する",
            "決めきれない期間が長引くこと自体が一番の損失。期限を決めて比較する",
        ],
        "sections": [
            {
                "h2": "最初に決める3つ：目的・科目・予算",
                "paras": [
                    "塾探しの情報は多すぎて、全部を比べようとすると決められなくなります。"
                    "最初に置くのは次の3つだけです。この3つが置ければ、候補を2〜3件に絞れます。",
                ],
                "table": {
                    "caption": "探し始めに決める3つ",
                    "head": ["決めること", "置き方の例", "なぜ先に決めるか"],
                    "rows": [
                        ["目的", "苦手科目を戻す／受験の計画を立てる／答案を添削してほしい", "目的で形式も料金も変わるため"],
                        ["科目", "まず英語だけ／数学だけ等、困っている1〜2科目", "全科目から始めると費用も時間も膨らむため"],
                        ["予算", "月額で払える上限を先に決める", "料金体系は塾ごとに違い、総額で比べる必要があるため"],
                    ],
                },
                "after": [
                    "志望校は、この段階では「候補がある」程度で構いません。志望校の最終決定と塾選びは、"
                    "順番が逆でも問題ありません。",
                ],
            },
            {
                "h2": "形式の違い：集団・個別・オンライン",
                "paras": [
                    "形式ごとに、向いている生徒と注意点が違います。知名度や友達の評判ではなく、"
                    "いまの困りごとに合うかで見てください。",
                ],
                "table": {
                    "caption": "塾の形式ごとの特徴",
                    "head": ["形式", "向いている場合", "注意点"],
                    "rows": [
                        ["集団授業", "周りと競いながら進めたい、カリキュラムに乗るのが合う", "進度が固定で、遅れの調整は自分で必要"],
                        ["個別指導（通塾）", "科目や単元を絞って戻したい、質問しながら進めたい", "担当講師が変わる場合がある。学習計画を誰が作るかは要確認"],
                        ["オンライン個別指導", "通塾の時間を確保しにくい、地方から受けたい", "自習の管理まで含むかで効果が変わる"],
                    ],
                },
            },
            {
                "h2": "相談・体験で確認する4点",
                "paras": [
                    "パンフレットや料金表だけでは分からないことは、相談や体験の場で直接聞いて構いません。"
                    "特に次の4点は、入ってからの満足度を左右します。",
                ],
                "bullets": [
                    "担当講師は途中で変わるか。変わる場合、引き継ぎはどう行われるか",
                    "授業以外の学習計画（何を・いつまでに自習するか）は誰が作り、誰が確認するか",
                    "答案の添削はあるか。ある場合、どの科目・どの頻度か",
                    "料金の総額。月額のほかに入塾金・教材費・季節講習がどうなるか",
                ],
                "cta": "黒田塾への相談では、この4点を最初に説明します。学年と困っている科目を送るだけでも大丈夫です。",
            },
            {
                "h2": "「とりあえず」で失敗しやすいパターン",
                "paras": [
                    "探し始めの段階で多い失敗は、塾の選び方そのものより「決め方」にあります。",
                ],
                "h3": [
                    ("知名度と近さだけで決める",
                     "通いやすさは大切ですが、目的と合っていなければ続きません。最初に置いた目的に照らして候補を見直してください。"),
                    ("授業を増やすだけで計画がない",
                     "授業を受けた分だけでは成績は動きません。自習で何をするかを決める仕組みがあるかを、必ず確認してください。"),
                    ("比べ続けて始められない",
                     "比較の材料は、相談や体験でしか得られないものもあります。候補を2〜3件に絞り、期限を決めて比べるほうが結果的に早くなります。"),
                ],
            },
            {
                "h2": "まだ決めなくていいこと",
                "paras": [
                    "逆に、探し始めの段階で決めなくていいこともあります。志望校の最終決定、受ける科目の全部、"
                    "長期の契約です。まず1科目・短い期間で始めて、計画の立て方と担当との相性を確認してから"
                    "広げる進め方でも遅くありません。",
                    "黒田塾にも、単発の添削（1答案3,000円）やスポット相談（60分12,000円）のように、"
                    "継続の前に試せる入口があります。継続受講は月額24,000円（税込）からで、入塾金はいただいていません。",
                ],
            },
            {
                "h2": "まとめ：3つ決めて、2〜3件を比べる",
                "paras": [
                    "探し始めの手順は、目的・科目・予算を置く、候補を2〜3件に絞る、相談で4点を確認する、"
                    "期限を決めて選ぶ、の順です。決まっていない部分があっても、相談の場で整理できます。"
                    "「まだ何も決まっていない」という状態そのままを送ってもらって大丈夫です。",
                ],
            },
        ],
        "faq": [
            ("塾に入るかどうか自体、まだ決めていません。相談してもいいですか？",
             "大丈夫です。黒田塾の無料相談は、相談だけでも歓迎で、無理な勧誘はしません。"
             "いまの成績と困っていることを聞いたうえで、塾が必要かどうかも含めて整理します。"),
            ("とりあえず1科目だけ始めるのはありですか？",
             "あります。困っている1科目から始めて、計画の立て方と進め方を確認してから広げるほうが、"
             "費用も時間も無駄になりません。全科目を同時に始める必要はありません。"),
            ("塾探しはいつから始めるべきですか？",
             "決まった時期はありません。定期テストや模試で困りごとが見えた時点が始めどきです。"
             "学年が上がってからでも、現在地の把握から始めれば計画は立てられます。"),
            ("オンラインの塾はどうやって選べばいいですか？",
             "授業の質だけでなく、自習の計画と進捗確認まで含むかを見てください。"
             "オンラインは通塾時間が不要な分、自習の管理の仕組みで差がつきます。"),
        ],
        "related": [
            ("/juku/", "個別指導塾の選び方"),
            ("/study-guides/juku-nani-kara/", "塾で受験勉強を始める手順"),
            ("/pricing/", "料金・プラン"),
            ("/university-exam/", "大学受験の個別指導"),
        ],
        "keywords": "塾 とりあえず,塾 探し方,塾 選び方,個別指導,オンライン塾",
        "cta_title": "決まっていない段階の相談で大丈夫です",
        "cta_body": (
            "黒田塾の無料相談では、学年・志望校の候補・困っている科目を送ってもらうだけで、"
            "目的の置き方から一緒に整理します。相談だけでも歓迎で、無理な勧誘はしません。"
            "公式LINEには原則24時間以内に返信します。"
        ),
        "cta_msg": "塾を探し始めたばかりで、何も決まっていません。学年と困っている科目を送るので、始め方を相談したいです。",
    },
    # =================================================================== #
    {
        "slug": "juku-nani-kara",
        "short": "塾で受験勉強を始める手順",
        "title": "塾で受験勉強を始めるなら何から？最初にやる5つの手順｜黒田塾",
        "description": (
            "塾で受験勉強を始めるときに、最初にやることを5つの手順で整理します。現在地の把握、"
            "志望校との差分の確認、科目の優先順位、最初の1ヶ月の計画、教材の揃え方まで、"
            "順番に解説します。"
        ),
        "h1": "塾で受験勉強を始めるなら、最初にやることは現在地の把握",
        "intro": (
            "塾に入ることが決まっても、「何から始めればいいか」で止まるケースは少なくありません。"
            "教材を買いそろえることでも、授業の回数を増やすことでもなく、最初にやるのは現在地の把握です。"
            "この記事では、始める前に済ませる5つの手順を順番に整理します。"
        ),
        "summary": [
            "手順は「現在地の把握→差分を出す→科目の優先順位→最初の1ヶ月の計画→教材は増やさない」の順",
            "現在地は、模試の点数だけでなく答案の中身（失点の内訳）で見る",
            "最初の1ヶ月は範囲を絞る。広く薄くより、1科目を戻し切るほうが次につながる",
            "教材は今あるものから使う。新しく買いそろえるのは計画が決まってから",
        ],
        "sections": [
            {
                "h2": "手順1：現在地を把握する",
                "paras": [
                    "最初にそろえるのは、直近の模試か定期テストの結果と、実際の答案です。"
                    "点数だけでは、何が原因で落としたかが分かりません。答案を見ると、知識がなかったのか、"
                    "知っている内容を問題に結びつけられなかったのか、時間が足りなかったのかが分かります。",
                    "科目ごとに失点を「知識・読み違い・時間・計算」の4つに分けておくと、"
                    "次の手順（差分と優先順位）が機械的に決まります。",
                ],
            },
            {
                "h2": "手順2：志望校との差分を出す",
                "paras": [
                    "次に、志望校の合格に必要な水準と現在地の差を、科目ごとに出します。"
                    "差分は感覚ではなく、模試の判定や過去問の得点で置きます。下の表は記入の型です。",
                ],
                "table": {
                    "caption": "差分の出し方（記入例の型）",
                    "head": ["科目", "現在地の材料", "見るポイント"],
                    "rows": [
                        ["英語", "模試の得点と答案", "語彙・文法の不足か、読む速さか、時間配分か"],
                        ["数学", "模試の得点と答案", "どの単元で止まるか、計算ミスはどこで出るか"],
                        ["国語・社会", "模試の得点と答案", "知識の穴か、記述の書き方か"],
                        ["全体", "志望校の配点", "配点の大きい科目から差分を埋める順番を決める"],
                    ],
                },
                "after": [
                    "差分が出ると、「全部が足りない」という状態から「この科目のこの単元から」という形に変わります。",
                ],
            },
            {
                "h2": "手順3：科目の優先順位を決める",
                "paras": [
                    "全科目を同時に始める必要はありません。優先順位は、志望校の配点の大きさと、"
                    "差分の埋めやすさで決めます。配点が大きく、短期間で戻せる単元がある科目が先です。",
                    "優先順位が決まれば、塾で扱う科目と自習で進める科目の分担も決まります。"
                    "塾の授業は「一人では戻しにくい部分」に寄せるのが基本です。",
                ],
                "cta": "優先順位は、模試の結果と志望校があれば一緒に決められます。答案の写真を送ってもらっても大丈夫です。",
            },
            {
                "h2": "手順4：最初の1ヶ月の計画を置く",
                "paras": [
                    "計画は、まず1ヶ月分だけを具体化します。1ヶ月先までを「週ごとに何を・どこまで」と置き、"
                    "週の終わりに進み具合を確認する形にします。半年先まで細かく決めても、"
                    "最初の1ヶ月で必ずずれるため、意味がありません。",
                    "最初の1ヶ月の目標は、範囲を広げることではなく、優先科目の1単元を戻し切ることです。"
                    "戻し切った経験があると、2ヶ月目以降の計画の精度が上がります。",
                ],
            },
            {
                "h2": "手順5：教材は増やさず、今あるものから使う",
                "paras": [
                    "始めるタイミングで教材を買いそろえる必要はありません。学校の教材と、"
                    "すでに持っている参考書・問題集で最初の1ヶ月は進められます。"
                    "新しい教材が必要になるのは、計画の中で「この単元の問題が足りない」と具体的に分かったときです。",
                    "黒田塾では、AIを活用して制作した19科目分の教材も用意していますが、"
                    "使うかどうかは計画と現在地を見てから決めます（教材のみの購入は1科目20,000円から）。",
                ],
            },
            {
                "h2": "まとめ：始める順番は「把握→差分→優先順位→1ヶ月→教材」",
                "paras": [
                    "塾で受験勉強を始めるときの順番は、現在地の把握、志望校との差分、科目の優先順位、"
                    "最初の1ヶ月の計画、教材の判断、です。この順番なら、授業の回数を決める前に"
                    "「何を・どの順で」が決まります。現在地の把握は一人では難しい部分なので、"
                    "模試の結果を持って相談してもらえれば、そこから一緒に始められます。",
                ],
            },
        ],
        "faq": [
            ("塾に入ったら、まず何をするのですか？",
             "最初に現在地の把握をします。直近の模試や定期テストの答案を見て、科目ごとに失点の内訳を出し、"
             "志望校との差分から優先順位を決めます。授業の回数を決めるのはその後です。"),
            ("教材は塾のものを買わないといけませんか？",
             "黒田塾では、学校の教材や手持ちの参考書から始める進め方を取っています。"
             "必要な場合だけ、計画に沿って追加します。教材のみの購入（1科目20,000円から）も選べます。"),
            ("何から始めるか分からないまま相談してもいいですか？",
             "大丈夫です。模試の結果や答案があれば、それをもとに現在地の把握から始めます。"
             "相談だけでも歓迎で、無理な勧誘はしません。"),
            ("始める時期が遅いと、もう間に合いませんか？",
             "時期だけで決まるものではありません。現在地と志望校の差分が分かれば、"
             "残りの期間で優先する範囲を絞る計画が立てられます。まず差分を出すことが先です。"),
        ],
        "related": [
            ("/study-guides/juku-toriaezu/", "塾をとりあえず探し始めた方へ"),
            ("/study-guides/weekly-study-plan/", "受験勉強の計画の立て方"),
            ("/juku/", "個別指導塾の選び方"),
            ("/shindan/", "簡易AI診断"),
        ],
        "keywords": "塾 何から始める,受験勉強 何から始める,塾 始め方,学習計画",
        "cta_title": "現在地の把握から、一緒に始める",
        "cta_body": (
            "黒田塾の無料の受験戦略診断（30分・オンライン）では、模試の結果と答案から現在地を把握し、"
            "志望校との差分と最初の1ヶ月の進め方を一緒に決めます。相談だけでも歓迎で、無理な勧誘はしません。"
            "公式LINEには原則24時間以内に返信します。"
        ),
        "cta_msg": "塾で受験勉強を始めたいのですが、何から始めればいいか分かりません。学年・志望校・模試の結果を送るので相談したいです。",
    },
]


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def display_width(text: str) -> int:
    return sum(2 if ord(c) > 0x2E7F else 1 for c in text)


def table_html(spec: dict) -> str:
    head = "".join(f'<th scope="col">{esc(h)}</th>' for h in spec["head"])
    body = "".join(
        "<tr>" + "".join(f"<td>{esc(c)}</td>" for c in row) + "</tr>"
        for row in spec["rows"]
    )
    return (
        '<div class="table-scroll"><table class="guide-table">'
        f"<caption>{esc(spec['caption'])}</caption>"
        f"<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>"
    )


def mid_cta_html(art: dict, lead: str) -> str:
    href = OA_BASE + quote(art["cta_msg"], safe="")
    return (
        f'<p class="r28-table-cta">{esc(lead)} '
        f'<a href="{href}" target="_blank" rel="noopener" '
        f'data-line-cta="mid-{art["slug"]}">LINEで相談する</a> '
        '<span class="r28-note">（無料・勧誘なし・返信は原則24時間以内）</span></p>'
    )


def article_body(art: dict) -> str:
    summary = "".join(f"<li>{esc(s)}</li>" for s in art["summary"])
    toc = []
    parts = []
    for i, sec in enumerate(art["sections"], start=1):
        sid = f"sec-{i}"
        toc.append(f'<li><a href="#{sid}">{esc(sec["h2"])}</a></li>')
        chunk = [f'<section id="{sid}"><h2>{esc(sec["h2"])}</h2>']
        for p in sec.get("paras", []):
            if p:
                chunk.append(f"<p>{esc(p)}</p>")
        for h3, p in sec.get("h3", []):
            chunk.append(f"<h3>{esc(h3)}</h3><p>{esc(p)}</p>")
        if sec.get("table"):
            chunk.append(table_html(sec["table"]))
        for p in sec.get("after", []):
            if p:
                chunk.append(f"<p>{esc(p)}</p>")
        if sec.get("bullets"):
            chunk.append(
                "<ul>" + "".join(f"<li>{esc(b)}</li>" for b in sec["bullets"]) + "</ul>"
            )
        if sec.get("cta"):
            chunk.append(mid_cta_html(art, sec["cta"]))
        chunk.append("</section>")
        parts.append("\n".join(chunk))

    faq_html = "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in art["faq"])
    related = "".join(
        f'<a href="{href}">{esc(label)}</a>' for href, label in art["related"]
    )
    return f"""<main class="detail" id="main-content"><nav aria-label="パンくずリスト"><ol class="breadcrumbs"><li><a href="/">黒田塾</a></li><li><a href="/study-guides/">学習ガイド</a></li><li aria-current="page">{esc(art['short'])}</li></ol></nav>
<h1>{esc(art['h1'])}</h1>
<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜公開日：<time datetime="{TODAY}">{TODAY[:4]}年{int(TODAY[5:7])}月{int(TODAY[8:10])}日</time> ｜ 更新日：<time datetime="{TODAY}">{TODAY[:4]}年{int(TODAY[5:7])}月{int(TODAY[8:10])}日</time></p>
<p class="intro">{esc(art['intro'])}</p><div class="summary-box"><strong>この記事の要点</strong><ul>{summary}</ul></div>
<nav aria-label="この記事の目次" class="toc"><strong>この記事で分かること</strong><ol>{''.join(toc)}</ol></nav>
{chr(10).join(parts)}
<section id="faq"><h2>よくある質問</h2>{faq_html}</section>
<section id="related-specialty"><h2>関連する学習ガイド</h2><p>この記事の内容とあわせて、次のガイドも参考にしてください。</p><nav class="jump-links">{related}</nav></section>
<section id="author-profile"><h2>この記事の著者</h2><p>黒田清友（東京大学教育学部卒、黒田塾代表）。東京大学文科二類に現役合格し、プロ講師として累計50人以上の生徒を指導してきました。合格実績は東京大学・慶應義塾大学・医学部・難関中学・外国語大学など多数です。教育メディア「<a href="https://np-schools.com/news/29554/" rel="noopener" target="_blank">みんなの学校新聞</a>」で学習コラムを連載しています。詳しい経歴は<a href="/about/">講師紹介</a>をご覧ください。</p></section>
<div class="cta-box"><h2>{esc(art['cta_title'])}</h2><p>{esc(art['cta_body'])}</p><a class="btn btn-line" data-line-cta="study-guides/{art['slug']}-line-2" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a><p><a href="/contact/">無料受験戦略診断の申し込み方法を見る</a></p></div>
<nav aria-label="関連ページ" class="jump-links"><a href="/study-guides/">学習ガイド一覧</a>{related}<a href="/pricing/">料金・プラン</a></nav>
<p class="editor-note"><a href="/about/#editorial-policy">教材の編集方針・誤りの連絡窓口</a></p></main>"""


def ld_json(art: dict) -> str:
    url = f"{SITE}/study-guides/{art['slug']}/"
    faq = [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in art["faq"]
    ]
    graph = [
        {
            "@type": "WebPage",
            "@id": f"{url}#webpage",
            "url": url,
            "name": art["title"],
            "description": art["description"],
            "inLanguage": "ja",
            "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".summary-box"]},
            "isPartOf": {"@id": f"{SITE}/#website"},
            "breadcrumb": {"@id": f"{url}#breadcrumb"},
            "mainEntity": {"@id": f"{url}#article"},
            "dateModified": TODAY,
        },
        {
            "@type": "Article",
            "image": f"{SITE}/og/study-guides.png",
            "@id": f"{url}#article",
            "headline": art["title"],
            "description": art["description"],
            "inLanguage": "ja",
            "mainEntityOfPage": {"@id": f"{url}#webpage"},
            "author": {"@id": f"{SITE}/#teacher"},
            "publisher": {"@id": f"{SITE}/#organization"},
            "isAccessibleForFree": True,
            "datePublished": TODAY,
            "dateModified": TODAY,
            "keywords": art["keywords"],
        },
        {
            "@type": "BreadcrumbList",
            "@id": f"{url}#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "黒田塾", "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": "学習ガイド", "item": f"{SITE}/study-guides/"},
                {"@type": "ListItem", "position": 3, "name": art["short"], "item": url},
            ],
        },
        {"@type": "FAQPage", "@id": f"{url}#faq", "mainEntity": faq},
        NODES["WebSite"],
        NODES["EducationalOrganization"],
        NODES["Person"],
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False, separators=(",", ":"))


def build_page(art: dict, template: str) -> str:
    old_title = re.search(r"<title>(.*?)</title>", template).group(1)
    old_desc = re.search(r'<meta content="([^"]*)" name="description"/>', template).group(1)
    old_url = SITE + "/study-guides/kyotsu-6weeks-student/"
    new_url = f"{SITE}/study-guides/{art['slug']}/"

    head = template[: template.find("<main")]
    head = head.replace(old_title, art["title"]).replace(old_desc, art["description"])
    head = head.replace(old_url, new_url)
    head = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                  f'<meta content="{TODAY}" name="last-modified"/>', head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  lambda m: f'<script type="application/ld+json">{ld_json(art)}</script>',
                  head, count=1, flags=re.S)

    footer = template[template.find("<footer>"):]
    cut = footer.find('<a class="r27-sticky"')
    if cut > 0:
        footer = footer[:cut]
    footer = footer.replace("</body></html>", "").rstrip()
    return head + article_body(art) + footer + "</body></html>\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    template = TEMPLATE.read_text(encoding="utf-8")
    problems = []
    for art in ARTICLES:
        t, d = len(art["title"]), len(art["description"])
        w = display_width(art["title"])
        if not 12 <= t <= 40:
            problems.append(f"{art['slug']}: title {t}字（build.py制限 12-40）")
        if w > 66:
            problems.append(f"{art['slug']}: title 表示幅 {w}（66超）")
        if not 60 <= d <= 130:
            problems.append(f"{art['slug']}: description {d}字（build.py制限 60-130）")
        h2s = [s["h2"] for s in art["sections"]]
        if len(h2s) != len(set(h2s)):
            problems.append(f"{art['slug']}: H2が重複")
        if len(h2s) < 5:
            problems.append(f"{art['slug']}: H2が{len(h2s)}個")
    if problems:
        print("\n".join(problems), file=sys.stderr)
        if args.check:
            return 1
    if args.check:
        print(f"{len(ARTICLES)}本の題名・説明文・見出しを点検（生成なし）")
        return 0

    for art in ARTICLES:
        out = PUBLIC / "study-guides" / art["slug"]
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(build_page(art, template), encoding="utf-8")
        print("wrote", out / "index.html")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
