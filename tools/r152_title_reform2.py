#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r152（2026-12-07）: 題名改革の第2弾。r148（大学別ハブ63ページ）で未対応だった
ページ群へ、同じ型（○○に強い黒田塾／東大卒の塾長が教える）を広げる。

    python3 tools/r152_title_reform2.py           # 適用（何度実行しても同じ結果）
    python3 tools/r152_title_reform2.py --check   # 適用が残っていれば 1 を返す（書き込みなし）

根拠（本人指示 2026-12-07）:
- 「Googleで検索したときの見出しももっと惹きつけられるものに変える
  （合格実績多数、○○に強い、東大卒の塾長が教える、など）も続けて」

対象:
- 学習ガイドのハブと主要ガイド（東大・京大・早慶・MARCH系、塾選び・比較系、
  添削系、推薦系、学習計画系など商業・権威訴求が効くもの）
- /specialty/ の大学別以外のページ（不登校・通信制、推薦、共通テスト、科目別、
  学年別、対象者別）と、r134で題名変更されなかった大学別推薦ページ（*-suisen）
- その他の主要ページ（中学受験・高校受験・学習管理・不登校・発達障害などのハブ）

除外（効果測定中のため題名を変えない）:
- r148で題名変更し 2026-12-07 に公開した65ページ（大学別ハブ等。公開後〜2週間は再測期間）
- r133 CTR改善で題名変更し 2026-12-06 に公開した12ページ（CTR第1陣・判定は2026-12-12頃）
- r134で題名変更し 2026-12-06 に公開した29ページ（/contact/、推薦ペア28ページ）
- 学部別ページ（specialty/waseda-*・keio-*）は r148 の作法どおり対象外
- r151で新規作成した /study-guides/shuchu-sumaho-kankyo/ は新規のため対象外
- 都道府県・地方・駅エリアページは d114 で整えた「地域名＋オンライン塾」の
  ローカル検索型が意図的な設計のため題名は据え置く
- 目標KW #11「塾 とりあえず」で1位表示中の /study-guides/juku-toriaezu/ は
  順位維持のため据え置く。評定平均の2ページ（hyotei-heikin／suisen-hyotei-heikin）も
  既存の上位表示を守るため据え置く

実績表記の範囲（捏造禁止ルール）:
- 「合格実績多数」は r148 で使用済みの MARCH・東大・慶應と、全体実績として
  述べるページのみ。本ウェーブでは新規に使わない（対象ページは全て
  「○○に強い黒田塾」「東大卒の塾長が教える」型）。

公開はしない（未公開キュー。本人の指示でチャット側がまとめて公開する）。
"""
from __future__ import annotations

import argparse
import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import d114_fix as D  # noqa: E402

D.TODAY = "2026-12-07"
D.TODAY_JA = "2026年12月7日"

# ---------------------------------------------------------------------------
# 除外ページ（効果測定中・設計上の理由で据え置くもの）。対象に混入したら検証で弾く
# ---------------------------------------------------------------------------
EXCLUDED = {
    # r133 CTR第1陣（2026-12-06公開・CTR判定待ち）
    "study-guides/kanbun-kuho", "study-guides/keio-keizai-a",
    "study-guides/kijutsu-kakenai", "study-guides/kyotsu-2027-yoso",
    "study-guides/kyutei-towa", "study-guides/mock-e-hantei-recovery",
    "study-guides/todai-english-time-allocation",
    "terms/chosasho", "terms/heigan", "terms/koto-shimon",
    "terms/naishin-ten", "terms/sengan",
    # r134（2026-12-06公開）
    "contact",
    "specialty/aoyama-gakuin-suisen", "specialty/chuo-suisen",
    "specialty/doshisha-suisen", "specialty/hosei-suisen",
    "specialty/kansai-suisen", "specialty/keio-suisen",
    "specialty/kwansei-gakuin-suisen", "specialty/meiji-suisen",
    "specialty/rikkyo-suisen", "specialty/ritsumeikan-suisen",
    "specialty/sophia-suisen", "specialty/tokyo-rika-suisen",
    "specialty/tsukuba-suisen", "specialty/waseda-suisen",
    "suisen/aoyama-gakuin", "suisen/chuo", "suisen/doshisha", "suisen/hosei",
    "suisen/kansai", "suisen/keio", "suisen/kwansei-gakuin", "suisen/meiji",
    "suisen/rikkyo", "suisen/ritsumeikan", "suisen/sophia",
    "suisen/tokyo-rika", "suisen/tsukuba", "suisen/waseda",
    # 順位維持のため据え置く
    "study-guides/juku-toriaezu",
    "study-guides/hyotei-heikin", "study-guides/suisen-hyotei-heikin",
    # r151 新規ガイド
    "study-guides/shuchu-sumaho-kankyo",
    # d114 で題名を整えたばかりのもの（共食い回避の設計を崩さない）
    "study-guides/todai-bunkei-math-strategy", "study-guides/online-tutoring-fees",
}

# ---------------------------------------------------------------------------
# 題名: 主要ハブページ
# ---------------------------------------------------------------------------
TITLES_MAIN: dict[str, str] = {
    "study-guides": "東大卒の塾長が教える受験勉強ガイド｜英語・数学・計画",
    "specialty": "東大・早慶・MARCHに強い黒田塾｜大学別の専門対策",
    "suisen": "推薦・総合型選抜に強い黒田塾｜大学別の対策と個別指導",
    "school": "東大・京大・早慶の科目別対策｜東大卒の塾長が教える｜黒田塾",
    "subject": "東大卒の塾長が教える科目別の勉強法｜優先順と時間配分",
    "plan": "東大卒の塾長が教える学習計画の立て方｜計画表と模試復習",
    "chugaku-juken": "中学受験に強い黒田塾｜オンライン個別指導と週の設計",
    "junior-high-exam": "中学受験のオンライン家庭教師｜通塾と併用する個別指導｜黒田塾",
    "koko-juken": "高校受験に強い黒田塾｜オンライン学習管理と個別指導",
    "university-exam": "大学受験の個別指導なら黒田塾｜東大卒の塾長が全回担当",
    "study-coaching": "学習管理に強い黒田塾｜受験コーチングと個別指導",
    "futoko": "不登校の学習支援なら黒田塾｜オンライン個別指導",
    "hattatsu": "発達障害の学習支援なら黒田塾｜オンライン個別指導",
    "english-support": "英語に強い黒田塾｜長文が読めない方の個別指導・無料相談",
    "math-support": "数学に強い黒田塾｜解説は分かるのに解けない方の個別指導",
}

# ---------------------------------------------------------------------------
# 題名: /specialty/ の大学別以外（不登校・通信制、推薦、共通テスト、科目別、
# 学年別、対象者別）と、大学別の専門対策ページの残り
# ---------------------------------------------------------------------------
TITLES_SPECIALTY: dict[str, str] = {
    "specialty/futoukou-tsushin": "不登校・通信制に強い黒田塾｜大学受験の個別指導",
    "specialty/futoukou-hokenshitsu": "不登校・保健室登校に強い黒田塾｜体調に合わせた大学受験",
    "specialty/tsushin-kou": "通信制高校生に強い黒田塾｜大学受験とレポートの両立",
    "specialty/sogogata": "総合型選抜に強い黒田塾｜志望理由書・小論文・面接の添削",
    "specialty/suisen": "学校推薦型選抜に強い黒田塾｜指定校・公募の小論文と面接",
    "specialty/kobo-suisen": "公募推薦に強い黒田塾｜評定と学力試験の両立対策",
    "specialty/eigo": "大学受験英語の専門対策｜長文・文法・英作文を分けて指導｜黒田塾",
    "specialty/kokugo": "国語に強い黒田塾｜現代文・古文・漢文の専門対策",
    "specialty/sugaku": "文系数学の専門対策｜計算・方針・答案を分けて個別指導｜黒田塾",
    "specialty/shakai": "社会に強い黒田塾｜日本史・世界史・地理・政経の対策",
    "specialty/shoronbun": "小論文に強い黒田塾｜構成と添削の専門対策",
    "specialty/nijishiken": "記述・二次試験に強い黒田塾｜答案添削と個別指導",
    "specialty/kyotsu-test": "共通テストに強い黒田塾｜時間配分と科目別の対策",
    "specialty/march-eigo": "MARCH英語に強い黒田塾｜大学別の形式と長文対策",
    "specialty/kou1-kou2": "高1・高2に強い黒田塾｜基礎固めと先取りの個別指導",
    "specialty/kou3-schedule": "高3の1年間スケジュール｜東大卒の塾長が教える学習計画",
    "specialty/ronin": "浪人生に強い黒田塾｜答案分析から始める個別指導",
    "specialty/takuro": "宅浪に強い黒田塾｜予備校なしの学習管理と個別指導",
    "specialty/saijuken": "再受験・社会人に強い黒田塾｜働きながら進める個別指導",
    "specialty/kamen-ronin": "仮面浪人に強い黒田塾｜単位と両立する学習管理",
    "specialty/chukou-ikkan": "中高一貫校生に強い黒田塾｜大学受験の計画設計",
    "specialty/bukatsu-intai": "部活引退後に強い黒田塾｜遅れを取り戻す大学受験対策",
    "specialty/tenjuku": "転塾に強い黒田塾｜塾を変える判断と移行の設計",
    "specialty/kikokusei": "帰国生に強い黒田塾｜海外から受けられる大学受験対策",
    "specialty/kaigai": "海外在住に強い黒田塾｜時差に合わせた大学受験対策",
    "specialty/joshi": "女子大受験に強い黒田塾｜津田塾・東京女子・日本女子",
    "specialty/igakubu-buntan": "医学部受験に強い黒田塾｜文系科目と面接の分担対策",
    "specialty/kinoka-senko": "金岡千広に強い黒田塾｜4大学の個別指導・対策",
    "specialty/osaka-kouritsu": "大阪公立大学に強い黒田塾｜12学部の配点と対策",
    "specialty/saitama": "埼玉大学に強い黒田塾｜共通テストと二次の対策",
    "specialty/kyushu": "九州大学に強い黒田塾｜後期の小論文と配点対策",
    "specialty/tohoku": "東北大学に強い黒田塾｜文系4学部の2次対策",
    "specialty/todai-bunkei": "東大文系に強い黒田塾｜4科目の専門対策と個別指導",
    "specialty/todai-kokugo": "東大国語に強い黒田塾｜記述・古文漢文の個別指導",
}

# ---------------------------------------------------------------------------
# 題名: 大学別推薦ページ（*-suisen）のうち r134 で題名変更されなかったもの
# ---------------------------------------------------------------------------
TITLES_SUISEN: dict[str, str] = {
    "specialty/chiba-suisen": "千葉大の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/dokkyo-suisen": "獨協の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/gakushuin-suisen": "学習院の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/hitotsubashi-suisen": "一橋大の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/hokudai-suisen": "北大の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/icu-suisen": "ICUの推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/kindai-suisen": "近畿の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/kobe-suisen": "神戸の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/komazawa-suisen": "駒澤の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/konan-suisen": "甲南の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/kyoto-sangyo-suisen": "京都産業の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/meiji-gakuin-suisen": "明治学院の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/nihon-joshi-suisen": "日本女子の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/nihon-suisen": "日本大学の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/ochanomizu-suisen": "お茶の水女子の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/ryukoku-suisen": "龍谷の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/saitama-suisen": "埼玉大の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/seijo-suisen": "成城の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/seikei-suisen": "成蹊の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/senshu-suisen": "専修の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/tokyo-gaigo-suisen": "東京外大の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/tokyo-gakugei-suisen": "東京学芸の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/tokyo-joshi-suisen": "東京女子の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/tokyo-toritsu-suisen": "都立大の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/tohoku-suisen": "東北大の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/toyo-suisen": "東洋の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/tsuda-suisen": "津田塾の推薦・総合型に強い黒田塾｜方式確認と対策",
    "specialty/yokohama-kokuritsu-suisen": "横国大の推薦・総合型に強い黒田塾｜方式確認と対策",
}

# ---------------------------------------------------------------------------
# 題名: 学習ガイドの主要ページ（題名のみ変更し、説明文は据え置く）
# ---------------------------------------------------------------------------
TITLES_GUIDES: dict[str, str] = {
    # 東大系
    "study-guides/todai-english-strategy": "東大卒の塾長が教える東大英語の対策｜大問別の解き方と勉強法",
    "study-guides/todai-juku-choosing": "東大受験の塾の選び方｜東大卒の塾長が教える7つの基準｜黒田塾",
    "study-guides/todai-study-plan": "東大卒の塾長が教える東大受験の勉強計画｜学年別の優先順位",
    "study-guides/todai-english-review": "東大卒の塾長が教える東大英語の復習法｜読解・要約・英作文",
    "study-guides/todai-english-summary": "東大卒の塾長が教える東大英語の要約対策｜情報を削る順番",
    "study-guides/todai-english-writing": "東大卒の塾長が教える東大英語の自由英作文｜型と答案例",
    "study-guides/todai-listening": "東大卒の塾長が教える東大英語リスニング対策｜聞き直し復習法",
    "study-guides/todai-kakomon-review": "東大卒の塾長が教える東大過去問の復習法｜5段階の進め方",
    "study-guides/todai-math-review": "東大卒の塾長が教える東大数学の復習法｜白紙で再現する",
    # 京大系
    "study-guides/kyodai-english": "東大卒の塾長が教える京大英語の対策｜和訳と英作文の手順",
    "study-guides/kyodai-math": "東大卒の塾長が教える京大数学の対策｜記述答案の作り方",
    "study-guides/kyodai-kokugo": "東大卒の塾長が教える京大国語の対策｜記述答案の進め方",
    "study-guides/kyodai-juku-choosing": "京大対策の塾の選び方｜東大卒の塾長が教える判断基準｜黒田塾",
    "study-guides/kyodai-nijishiken-taisaku": "東大卒の塾長が教える京大二次試験の対策｜記述答案の直し方",
    "study-guides/kyodai-tokushoku": "京大特色入試の対策｜東大卒の塾長が教える書類の進め方",
    # 早慶・MARCH・関関同立系
    "study-guides/sokei-juku-choosing": "早慶対策の塾の選び方｜東大卒の塾長が教える判断基準｜黒田塾",
    "study-guides/waseda-seikei": "早稲田政経の入試対策｜数学必須と総合問題の備え方｜黒田塾",
    "study-guides/waseda-sho-math": "早稲田商学部の数学｜選ぶかどうかの判断基準と勉強の順番｜黒田塾",
    "study-guides/keio-law": "慶應法学部の入試対策｜英語・地歴・論述力の勉強法｜黒田塾",
    "study-guides/keio-sho-a": "慶應商学部A方式の対策｜数学と地歴の配分の決め方｜黒田塾",
    "study-guides/march-juku-choosing": "MARCH対策の塾の選び方｜東大卒の塾長が教える判断基準｜黒田塾",
    "study-guides/march-bunkei-math": "MARCH文系数学に強い黒田塾｜出題範囲と勉強の順番",
    "study-guides/kankandoritsu-juku-choosing": "関関同立対策の塾の選び方｜東大卒の塾長が教える判断基準｜黒田塾",
    "study-guides/kankandoritsu-eigo": "関関同立英語に強い黒田塾｜4大学の形式差と配分",
    # 塾選び・比較系
    "study-guides/choosing-a-juku": "塾の種類を比較｜集団・個別・家庭教師・学習管理の違いと判断基準",
    "study-guides/juku-sagashikata": "塾の探し方と決め方｜東大卒の塾長が教える絞り込み手順",
    "study-guides/juku-itsukara-daigaku": "大学受験の塾はいつから｜東大卒の塾長が教える学年別の目安",
    "study-guides/coaching-juku-erabikata": "受験コーチング塾の選び方｜東大卒の塾長が教える見極め方",
    "study-guides/yobiko-vs-kojinjuku": "大手予備校と個人塾の違い｜東大卒の塾長が教える選び方",
    "study-guides/kobetsu-vs-shudan": "個別指導と集団塾の違い｜東大卒の塾長が教える向き不向き",
    "study-guides/online-vs-taimen": "オンライン塾と対面の比較｜東大卒の塾長が教える6つの軸",
    "study-guides/online-juku-demerit": "オンライン塾のデメリット｜東大卒の塾長が教える向き不向き",
    "study-guides/jishu-kanri": "自習の管理に強い黒田塾｜計画・記録・面談の仕組み",
    "study-guides/private-tutoring-fees": "大学受験の個別指導の料金相場｜東大卒の塾長が教える比較法",
    # 推薦・小論文・面接系
    "study-guides/shibou-riyusho": "志望理由書の書き方｜東大卒の塾長が教える構成と添削",
    "study-guides/shibou-riyusho-tensaku": "志望理由書の添削なら黒田塾｜直す点と仕上がりまでの回数",
    "study-guides/shoronbun-kakikata": "小論文の書き方｜東大卒の塾長が教える4段階の進め方",
    "study-guides/mensetsu-taisaku": "面接対策に強い黒田塾｜質問への答え方と練習法",
    "study-guides/koubo-suisen-taisaku": "公募推薦の対策ガイド｜出願条件から書類・面接・小論文までの順番｜黒田塾",
    # 添削系
    "study-guides/eigo-kijutsu-tensaku": "英語記述の添削なら黒田塾｜英作文・和訳・要約の直し方",
    "study-guides/kokugo-kijutsu-tensaku": "国語の記述添削なら黒田塾｜現代文・古文・漢文の直し方",
    "study-guides/math-kijutsu-tensaku": "数学の記述添削なら黒田塾｜東大・京大・早慶の答案対策",
    "study-guides/chireki-ronjutsu-tensaku": "地歴論述の添削なら黒田塾｜点が止まる理由と直し方",
    # 学習計画・勉強法系
    "study-guides/university-study-plan": "東大卒の塾長が教える大学受験の勉強計画｜週間例と直し方",
    "study-guides/weekly-study-plan": "東大卒の塾長が教える学習計画表の作り方｜無料テンプレート",
    "study-guides/dokugaku-susumekata": "塾なし独学の進め方と限界｜東大卒の塾長が教える大学受験",
    "study-guides/gap-year-study-plan": "東大卒の塾長が教える浪人生の勉強計画｜合格点から逆算",
    "study-guides/mock-exam-review": "東大卒の塾長が教える模試の復習のやり方｜失点原因の整理",
    "study-guides/akabon-kakomon-tsukaikata": "東大卒の塾長が教える赤本の使い方｜年分と復習ノート",
    "study-guides/eitango-teichaku": "東大卒の塾長が教える英単語の覚え方｜定着する反復の設計",
    # 不登校・通信制・学び直し系
    "study-guides/futoko-daigaku-juken": "不登校からの大学受験｜東大卒の塾長が教える制度と出願",
    "study-guides/tsushinsei-daigaku-juken": "通信制高校からの大学受験｜東大卒の塾長が教える単位と出願",
    "study-guides/kounin-daigaku-juken": "高認からの大学受験｜東大卒の塾長が教える進め方",
    "study-guides/otona-eigo-manabinaoshi": "大人の英語学び直し｜東大卒の塾長が教える両立の進め方",
}

ALL_TITLES = {**TITLES_MAIN, **TITLES_SPECIALTY, **TITLES_SUISEN, **TITLES_GUIDES}

# ---------------------------------------------------------------------------
# meta description: 主要ハブと /specialty/ の対象ページのみ、
# 冒頭を「○○対策なら黒田塾」の塾訴求に寄せて書き換える（r148 の作法）。
# 学習ガイドは題名のみ（効果分離のため説明文は据え置く）。
# ---------------------------------------------------------------------------
DESCS: dict[str, str] = {
    "study-guides": "受験勉強ガイドなら黒田塾。東大卒の塾長が書いた英語・数学の例題、模試復習、週間計画、塾選びの無料ガイドを一覧化。登録不要で読め、今の悩みに合う練習と記録シートを探せます。",
    "specialty": "大学別の専門対策なら黒田塾。東大・早慶・MARCHから地方国公立まで、大学ごとの出題傾向と配点から逆算した計画と答案添削を、東大教育学部卒の代表が全回担当します。45分の無料相談あり。",
    "suisen": "推薦・総合型選抜の対策なら黒田塾。早稲田・慶應・上智・MARCHなど大学ごとに違う方式・出願時期・選考要素を整理し、志望理由書と面接の準備順序を東大教育学部卒の代表が個別に設計します。",
    "school": "志望校別の科目対策なら黒田塾。東大文系・早稲田・MARCH・医学部の数学、京大・一橋・慶應の英語と数学、京大国語を、大問の型と過去問の回し方から東大卒の塾長が整理します。",
    "subject": "科目別の勉強法なら黒田塾。頻出単元の優先順・1問あたりの時間配分・復習の手順を、東大卒の塾長が答案を見て決めている基準でまとめました。文系・理系の週配分と科目を絞る順番まで解説します。",
    "plan": "学習計画の立て方なら黒田塾。期間・単位・記録の3層で組み立てる手順、模試の復習の回し方、過去問を何年分やるかまで、東大卒の塾長が実際に使っている方法をまとめました。",
    "chugaku-juken": "中学受験対策なら黒田塾。塾の大小より授業・宿題・直しの3層と週の時間設計が要です。学年別の目安、塾4形態の比較、志望校別の進め方を東大教育学部卒の代表が整理します。入塾金なし・費用は月額のみ。",
    "junior-high-exam": "中学受験のオンライン家庭教師なら黒田塾。東大卒の代表が算数の例題と解説、塾の宿題の整理、保護者との分担まで担当します。オンライン受講の流れと料金、45分の無料相談まで案内します。",
    "koko-juken": "高校受験対策なら黒田塾。内申・当日点・制度の3層で設計し、学年別カレンダー、塾4形態の使い分け、定期テストと提出物の作り方まで東大教育学部卒の代表が整理します。入塾金なし・費用は月額のみ。",
    "study-coaching": "学習管理なら黒田塾。自習の計画と進捗を週次で確認する受験コーチングで、30分の面談を月4回、学習計画と復習ツールの設計、LINEでの質問対応を行います。月額24,000円（税込）から。",
    "english-support": "英語長文が読めない高校生・受験生へ。東大卒の塾長が構文・段落・設問の根拠を答案から確認する個別指導です。登録不要の例題と学習チェックで確かめ、45分の無料相談へ進めます。",
    "math-support": "数学の解説は分かるのに自分では解けない高校生・受験生へ。東大卒の塾長が条件の読み取りと方針の選び方を答案から確認する個別指導です。登録不要の例題と学習チェック、45分の無料相談を案内します。",
    "specialty/futoukou-tsushin": "不登校・通信制からの大学受験対策なら黒田塾。出席状況に合わせた学習設計と出願条件の確認から始め、生活リズムを崩さない計画と個別指導で東大卒講師が受験まで伴走します。発達障害の学習支援にも対応します。",
    "specialty/futoukou-hokenshitsu": "不登校・保健室登校からの大学受験対策なら黒田塾。出席・単位の確認、体調の波を前提にした計画、テキスト中心の進め方をまとめました。通塾不要の完全オンラインで、保護者の方からの相談にも対応します。",
    "specialty/tsushin-kou": "通信制高校生の大学受験対策なら黒田塾。レポート提出・スクーリング・単位認定試験と受験勉強を同じ年間カレンダーで設計します。通塾不要の完全オンラインで、出願資格の確認から答案添削まで担当します。",
    "specialty/sogogata": "総合型選抜の対策なら黒田塾。志望理由書・活動報告書・小論文・面接を、東大卒の代表が一人で添削と設計を担当します。単発添削1答案3,000円、スポット相談60分12,000円、LINE無料相談から。",
    "specialty/suisen": "学校推薦型選抜の対策なら黒田塾。指定校・公募の評定確認から志望理由書・小論文・面接の練習まで、東大卒の代表が個別に担当します。単発添削1答案3,000円、スポット相談60分12,000円。",
    "specialty/kobo-suisen": "公募推薦の対策なら黒田塾。出願条件の確認、評定の扱い、学力試験・小論文・面接の準備を、一般選抜との両立まで含めて設計する個別指導です。指定校推薦との違いも整理します。",
    "specialty/eigo": "英語の専門対策なら黒田塾。単語・文法の土台、長文の読み方、英作文の型を分けて設計し、「長文が読めない」という症状別の進め方を、東大卒講師が答案から個別に指導します。",
    "specialty/kokugo": "国語の専門対策なら黒田塾。現代文の読み方、古文の基礎、漢文の句法を分けて設計し、感覚に頼らない読解の手順と記述の型を、東大卒講師が答案から個別に指導します。",
    "specialty/sugaku": "数学の専門対策なら黒田塾。計算の土台、方針の立て方、答案の書き方を分けて設計し、「解説は分かるのに解けない」という症状別の進め方を、東大卒講師が答案から個別に指導します。",
    "specialty/shakai": "社会の専門対策なら黒田塾。流れの理解と用語の定着、論述への対応を分けて設計し、日本史・世界史・地理・政治経済から志望校に合わせて東大卒講師が個別に指導します。",
    "specialty/shoronbun": "小論文の専門対策なら黒田塾。文章の型と志望分野の材料の両方を積み、課題文型・資料型・テーマ型それぞれの構成と添削を繰り返して、東大卒講師が個別に仕上げます。",
    "specialty/nijishiken": "二次試験・記述の専門対策なら黒田塾。英語・数学・国語・社会の記述答案を採点の視点から添削し、部分点の取り方と時間配分まで東大卒講師が個別に設計します。",
    "specialty/kyotsu-test": "共通テスト対策なら黒田塾。科目別の時間配分と2027年度の予想から設計し、過去問の使い方、狙われる単元、無料の戦略診断まで、東大卒講師が志望校の配点に合わせて整理します。",
    "specialty/march-eigo": "MARCHの英語対策なら黒田塾。明治・青山学院・立教・中央・法政それぞれの長文の形式と時間の厳しさを確認し、語彙・文法の土台から逆算して、東大卒講師が志望大学の形式に合わせた演習を設計します。",
    "specialty/kou1-kou2": "高1・高2の対策なら黒田塾。志望校の形式を知ったうえで英語・数学・国語の基礎を固め、定期テストとの両立、評定の確保、推薦の選択肢を残す設計まで、東大卒講師が個別に計画します。",
    "specialty/kou3-schedule": "高3の学習計画なら黒田塾。春の基礎固め・夏の集中・秋の過去問・直前期の仕上げに分け、時期ごとにやるべき学習と計画の作り方を、東大卒講師が志望校と現在地から逆算して設計します。",
    "specialty/ronin": "浪人生の対策なら黒田塾。昨年の答案と結果を分析して伸びなかった原因を特定し、知識不足か形式対応か時間配分か、原因別に計画を組み替えて、東大卒講師が学習管理と添削を担当します。",
    "specialty/takuro": "宅浪の対策なら黒田塾。予備校に通わず大学受験を目指す人向けに、計画の作り方、外部模試の使い方、生活リズムの保ち方をまとめました。完全オンラインで、面談のみのプランでも学習管理と答案添削を続けられます。",
    "specialty/saijuken": "再受験・社会人の大学受験対策なら黒田塾。限られた学習時間の配分と、ブランクのある科目の立て直し順序を設計し、東大卒講師が一人で担当する個別指導で生活と両立する進め方を作ります。",
    "specialty/kamen-ronin": "仮面浪人の対策なら黒田塾。大学に在籍しながら再受験を目指す人向けに、履修と両立する週次ルーティン、予備校か宅浪かの判断軸、面談のみ月額24,000円でのペース管理、休学・退学を決める時期を整理します。",
    "specialty/chukou-ikkan": "中高一貫校生の対策なら黒田塾。進度の速さを活かす計画の作り方、学校の定期テストと受験勉強の接続、中だるみしやすい学年の立て直し方を、東大卒講師が学校の進度に合わせて直接設計します。",
    "specialty/bukatsu-intai": "部活引退後の対策なら黒田塾。残り時間から逆算して科目と範囲を絞り、引退時期別の優先順位、基礎の穴の特定、演習への移行時期を、東大卒講師が一人で担当する個別指導で整理します。",
    "specialty/tenjuku": "転塾の対策なら黒田塾。合わない理由の特定から始め、いまの塾で足りている部分と不足を分け、変えるべきか残るべきか、移行の進め方まで東大卒講師が個別に整理します。",
    "specialty/kikokusei": "帰国生の大学受験対策なら黒田塾。日本のカリキュラムとの差の把握と、帰国生入試・一般入試の方式選びが要です。オンラインで時差に対応し、東大卒講師が国語・社会などの不足分を計画的に埋めます。",
    "specialty/kaigai": "海外在住の大学受験対策なら黒田塾。時差を前提にした面談の組み方、現地校と日本の出題範囲の差の埋め方、帰国生入試と一般選抜の使い分けをまとめました。完全オンラインで、テキストだけでも進められます。",
    "specialty/joshi": "女子大受験の対策なら黒田塾。津田塾大学・東京女子大学・日本女子大学など、英語の記述や国語の比重など大学ごとの個性に合わせ、志望大学の形式に絞った計画と添削を東大卒講師が個別に担当します。",
    "specialty/igakubu-buntan": "医学部受験の分担型対策なら黒田塾。担当できる文系科目・共通テスト・小論文・面接と学習計画をまとめました。物理・化学・生物・地学は指導対象外のため、他科目との役割分担を正直に整理します。",
    "specialty/kinoka-senko": "金岡千広の対策なら黒田塾。金沢・岡山・千葉・広島大学を目指す受験生向けのオンライン個別指導で、共通テストと二次の配分、文系科目の記述添削、併願設計までを東大教育学部卒の代表が担当します。",
    "specialty/osaka-kouritsu": "大阪公立大学の対策なら黒田塾。2027年度一般選抜を、12学部・学域の配点と共通テストの比率、総合型・学校推薦型の要件から整理し、東大卒講師が配点から計画を設計します。",
    "specialty/saitama": "埼玉大学の対策なら黒田塾。学部ごとに異なる共通テストと二次試験の配分を確認し、科目ごとの目標点を逆算して、東大卒講師が現在の学力と配分を並べて優先順位を個別に設計します。",
    "specialty/kyushu": "九州大学の対策なら黒田塾。2027年度一般選抜を公式の選抜概要から整理し、学部別の配点、文系3学部の2次科目と試験時間、後期の小論文、記述で見る点をまとめました。",
    "specialty/tohoku": "東北大学の対策なら黒田塾。2027年度一般選抜を公式の募集要項から整理し、学部別の配点、文学部・法学部の2次科目と試験時間、記述で見る点、添削の進め方をまとめました。",
    "specialty/todai-bunkei": "東大文系の対策なら黒田塾。二次試験は国語・数学・英語・地歴2科目のすべてが記述式です。東大文科二類に現役合格した講師が、科目配分から答案添削まで専門対策を行います。",
    "specialty/todai-kokugo": "東大国語の対策なら黒田塾。現代文の記述の型と古文・漢文の土台を分け、制限時間の中で根拠を示して書く力を仕上げます。東大卒講師が答案を直接確認し、配点意識を持った答案の作り方を設計します。",
}


def replace_desc(raw: str, old: str, new: str) -> str:
    """meta description / og:description / twitter:description / JSON-LD の説明を差し替える。"""
    out = raw
    for q in (old, html.escape(old)):
        out = out.replace(f'content="{q}"', f'content="{new}"')
        out = out.replace(f'"description":"{q}"', f'"description":"{new}"')
        out = out.replace(f'"description": "{q}"', f'"description": "{new}"')
    return out


def validate() -> list[str]:
    errs: list[str] = []
    for rel in ALL_TITLES:
        if rel in EXCLUDED:
            errs.append(f"target overlaps EXCLUDED: {rel}")
        if rel.startswith(("specialty/waseda-", "specialty/keio-")):
            errs.append(f"faculty page must not be targeted: {rel}")
    for rel, t in ALL_TITLES.items():
        if not 12 <= len(t) <= 40:
            errs.append(f"title length {len(t)}: {rel} {t}")
        if "合格実績多数" in t:
            errs.append(f"jisseki wording not allowed in r152: {rel} {t}")
    for rel, d in DESCS.items():
        if not 60 <= len(d) <= 130:
            errs.append(f"desc length {len(d)}: {rel} {d}")
    if len(set(ALL_TITLES.values())) != len(ALL_TITLES):
        errs.append("duplicate titles inside r152 tables")
    if len(set(DESCS.values())) != len(DESCS):
        errs.append("duplicate descs inside r152 tables")
    seen_t: dict[str, str] = {}
    seen_d: dict[str, str] = {}
    for f in sorted(PUBLIC.rglob("index.html")):
        raw = f.read_text(encoding="utf-8")
        rel = str(f.parent.relative_to(PUBLIC))
        t = D.title_of(raw)
        d = D.desc_of(raw)
        if t:
            seen_t.setdefault(t, rel)
        if d:
            seen_d.setdefault(d, rel)
    for rel, t in ALL_TITLES.items():
        if t in seen_t and seen_t[t] != rel:
            errs.append(f"title collides with {seen_t[t]}: {t}")
    for rel, d in DESCS.items():
        if d in seen_d and seen_d[d] != rel:
            errs.append(f"desc collides with {seen_d[d]}: {rel}")
    for rel in set(ALL_TITLES) | set(DESCS):
        if not (PUBLIC / rel / "index.html").exists():
            errs.append(f"missing page: {rel}")
    return errs


def fix_titles_descs(w: D.W) -> None:
    for rel, new_t in ALL_TITLES.items():
        f = D.page(rel)
        raw = w.read(f)
        old = D.title_of(raw)
        if old != new_t:
            raw = D.replace_title(raw, old, new_t)
            w.put(f, D.bump(raw), "題名")
    for rel, new_d in DESCS.items():
        f = D.page(rel)
        raw = w.read(f)
        old = D.desc_of(raw)
        if old != new_d:
            raw = replace_desc(raw, old, new_d)
            w.put(f, D.bump(raw), "説明文")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    errs = validate()
    if errs:
        print("r152 validation failed:", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 2

    w = D.W(check=args.check)
    fix_titles_descs(w)
    if args.check:
        if w.changed:
            print(f"r152: {len(w.changed)} file(s) still to change")
            return 1
        print("r152: nothing to do")
        return 0
    for p, new in w.changed.items():
        p.write_text(new, encoding="utf-8")
    print(f"r152: wrote {len(w.changed)} file(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
