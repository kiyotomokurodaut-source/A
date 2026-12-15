#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r166（2026-12-08）: 題名改革の第3弾。r148（大学別ハブ63ページ）・r152
（ガイド・専門・推薦・主要ハブ131ページ）で未対応だったページ群へ、
同じ型（○○に強い黒田塾／東大卒の塾長が教える）を広げる。

    python3 tools/r166_title_reform3.py           # 適用（何度実行しても同じ結果）
    python3 tools/r166_title_reform3.py --check   # 適用が残っていれば 1 を返す（書き込みなし）

根拠（本人指示 2026-12-08）:
- 「Googleで検索したときの見出しももっと惹きつけられるものに変える
  （合格実績多数、○○に強い、東大卒の塾長が教える、など）も続けて」

対象:
- 学部別ページ（specialty/waseda-*・keio-*。r148・r152で対象外だったもの）
- /school/ の大学別・科目別ページ（r152ではハブのみ変更）
- 地域・エリア系（/area/ ハブ、specialty の都道府県46・地方7・東京圏15。
  r152では d114 のローカル検索型を据え置いたが、本人の継続指示を受け、
  地域名を先頭に残したまま「○○の大学受験に強い黒田塾」型へ寄せる）
- 未改革の記事クラスタ（daigaku-juken・chugaku-juken・koko-juken の各子ページ、
  hikaku、subject の科目別、plan の子ページ、nantonaku ハブ、juku ハブ）

除外（効果測定中・設計上の理由で据え置くもの）:
- r133 CTR第1陣の12ページ、r134で題名変更した29ページ（検証で混入を弾く）
- r148・r152で題名変更し公開したページ（再測期間中）
- 推薦ページ（specialty/*-suisen、suisen/*）は r134 対象のため全て除外
- 「塾 とりあえず」で1位表示中の study-guides/juku-toriaezu、評定平均の2ページ、
  r151・r153 の新規ガイド、トップページ、料金・法務・データ系の実務ページ

実績表記の範囲（捏造禁止ルール）:
- 「合格実績多数」は r148 で使用済みの MARCH・東大・慶應のみ。
  本ウェーブでは新規に一切使わない（検証で混入を弾く）。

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

D.TODAY = "2026-12-08"
D.TODAY_JA = "2026年12月8日"

# ---------------------------------------------------------------------------
# 除外ページ（r133 CTR第1陣・r134題名変更分。対象に混入したら検証で弾く）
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
}

# ---------------------------------------------------------------------------
# 題名: 学部別ページ（早稲田）
# ---------------------------------------------------------------------------
TITLES_WASEDA: dict[str, str] = {
    "specialty/waseda-bungaku": "早稲田文学部に強い黒田塾｜学部別の個別指導・対策",
    "specialty/waseda-bunka-koso": "早稲田文化構想学部に強い黒田塾｜学部別の個別指導・対策",
    "specialty/waseda-eigo": "早稲田英語に強い黒田塾｜学部別の長文・英作文対策",
    "specialty/waseda-hogaku": "早稲田法学部に強い黒田塾｜学部別の個別指導・対策",
    "specialty/waseda-kokusai-kyoyo": "早稲田国際教養学部に強い黒田塾｜学部別の個別指導・対策",
    "specialty/waseda-kyoiku": "早稲田教育学部に強い黒田塾｜学科別の個別指導・対策",
    "specialty/waseda-ningen-kagaku": "早稲田人間科学部に強い黒田塾｜FACT選抜と一般選抜の対策",
    "specialty/waseda-rikou": "早稲田理工に強い黒田塾｜基幹・創造・先進理工の対策",
    "specialty/waseda-seikei": "早稲田政経に強い黒田塾｜学部別の個別指導・対策",
    "specialty/waseda-shakai-kagaku": "早稲田社会科学部に強い黒田塾｜学部別の個別指導・対策",
    "specialty/waseda-shogaku": "早稲田商学部に強い黒田塾｜学部別の個別指導・対策",
    "specialty/waseda-sports": "早稲田スポーツ科学部に強い黒田塾｜総合型と共通テスト対策",
}

# ---------------------------------------------------------------------------
# 題名: 学部別ページ（慶應）
# ---------------------------------------------------------------------------
TITLES_KEIO: dict[str, str] = {
    "specialty/keio-bungaku": "慶應文学部に強い黒田塾｜英語・地歴と小論文の対策",
    "specialty/keio-hogaku": "慶應法学部に強い黒田塾｜英語・地歴と論述力の対策",
    "specialty/keio-igaku": "慶應医学部に強い黒田塾｜500点配分と第2次小論文・面接対策",
    "specialty/keio-kango": "慶應看護医療学部に強い黒田塾｜英語300点と小論文対策",
    "specialty/keio-keizai": "慶應経済学部に強い黒田塾｜英語と数学・地歴の対策",
    "specialty/keio-rikou": "慶應理工学部に強い黒田塾｜学門A〜Eと分野志向型の対策",
    "specialty/keio-sfc": "慶應SFCに強い黒田塾｜小論文と英語・数学の対策",
    "specialty/keio-shogaku": "慶應商学部に強い黒田塾｜方式別の科目配分の対策",
    "specialty/keio-shoronbun": "慶應小論文に強い黒田塾｜学部別の個別指導・対策",
    "specialty/keio-yakugaku": "慶應薬学部に強い黒田塾｜化学150点と学科選択の対策",
}

# ---------------------------------------------------------------------------
# 題名: /school/ の大学別・科目別ページ
# ---------------------------------------------------------------------------
TITLES_SCHOOL: dict[str, str] = {
    "school/doshisha-eigo": "東大卒の塾長が教える同志社英語の対策｜100分200点の解き方",
    "school/hitotsubashi-eigo": "東大卒の塾長が教える一橋英語の時間配分｜自由英作文の順番",
    "school/hitotsubashi-sugaku": "東大卒の塾長が教える一橋数学の時間配分｜部分点の積み方",
    "school/igakubu-sugaku": "東大卒の塾長が教える医学部数学の対策｜部分点を積む設計",
    "school/kansai-eigo": "東大卒の塾長が教える関大英語の対策｜90分200点と外部試験利用",
    "school/keio-eigo": "東大卒の塾長が教える慶應英語の時間配分｜学部別の形式一覧",
    "school/kwansei-gakuin-eigo": "東大卒の塾長が教える関学英語の対策｜傾斜配点から組む順番",
    "school/kyodai-eigo": "東大卒の塾長が教える京大英語の時間配分｜120分4大問の順番",
    "school/kyodai-kokugo": "東大卒の塾長が教える京大国語の時間配分｜記述の解答欄設計",
    "school/kyodai-sugaku": "東大卒の塾長が教える京大数学の時間配分｜完答と部分点の線引き",
    "school/march-bunkei-sugaku": "東大卒の塾長が教えるMARCH文系数学の対策｜5大学の方式差",
    "school/ritsumeikan-eigo": "東大卒の塾長が教える立命館英語の対策｜80分120点の解き方",
    "school/todai-bunkei-sugaku": "東大卒の塾長が教える東大文系数学の対策｜50年200問の分野別",
    "school/waseda-bunkei-sugaku": "東大卒の塾長が教える早稲田文系数学の対策｜学部別の方式差",
}

# ---------------------------------------------------------------------------
# 題名: 地域・エリア系（都道府県・地方・東京圏。地域名を先頭に残す）
# ---------------------------------------------------------------------------
TITLES_PREFS: dict[str, str] = {
    "specialty/aichi": "愛知県の大学受験に強い黒田塾｜名大と私大併願の絞り方",
    "specialty/akita": "秋田県の大学受験に強い黒田塾｜秋田大学・国際教養大の対策",
    "specialty/aomori": "青森県の大学受験に強い黒田塾｜弘前・青森の国公立対策",
    "specialty/chiba-ken": "千葉県の大学受験に強い黒田塾｜千葉大と東葛の都内併願",
    "specialty/ehime": "愛媛県の大学受験に強い黒田塾｜愛媛大と県内私立の設計",
    "specialty/fukui": "福井県の大学受験に強い黒田塾｜福井大と県外併願の設計",
    "specialty/fukuoka": "福岡県の大学受験に強い黒田塾｜九大と九州私大の併願",
    "specialty/fukushima": "福島県の大学受験に強い黒田塾｜福島大・会津大・医大の対策",
    "specialty/gifu": "岐阜県の大学受験に強い黒田塾｜岐阜大と名古屋併願",
    "specialty/gunma": "群馬県の大学受験に強い黒田塾｜群馬大と高崎経済大の対策",
    "specialty/hiroshima": "広島県の大学受験に強い黒田塾｜広島大と県内私立の設計",
    "specialty/hokkaido": "北海道の大学受験に強い黒田塾｜札幌・道内国公立の併願設計",
    "specialty/hyogo": "兵庫県の大学受験に強い黒田塾｜神戸大と関西私大併願",
    "specialty/ibaraki": "茨城県の大学受験に強い黒田塾｜筑波大と都内併願の設計",
    "specialty/ishikawa": "石川県の大学受験に強い黒田塾｜金沢大と北陸の併願設計",
    "specialty/iwate": "岩手県の大学受験に強い黒田塾｜盛岡の国公立と県外併願",
    "specialty/kagawa": "香川県の大学受験に強い黒田塾｜香川大と県内公立の設計",
    "specialty/kagoshima": "鹿児島県の大学受験に強い黒田塾｜鹿児島大と離島の受験",
    "specialty/kanagawa": "神奈川県の大学受験に強い黒田塾｜横浜国大と都内併願",
    "specialty/kochi": "高知県の大学受験に強い黒田塾｜高知大と県内公立の対策",
    "specialty/kumamoto": "熊本県の大学受験に強い黒田塾｜熊本大と県内私立の設計",
    "specialty/kyoto": "京都府の大学受験に強い黒田塾｜京大と関関同立の設計",
    "specialty/mie": "三重県の大学受験に強い黒田塾｜三重大学と名古屋併願",
    "specialty/miyagi": "宮城県の大学受験に強い黒田塾｜仙台の東北大学・私大併願",
    "specialty/miyazaki": "宮崎県の大学受験に強い黒田塾｜宮崎大と県内公立の対策",
    "specialty/nagano": "長野県の大学受験に強い黒田塾｜信州大と圏域別の計画",
    "specialty/nagasaki": "長崎県の大学受験に強い黒田塾｜長崎大と離島からの受験",
    "specialty/nara": "奈良県の大学受験に強い黒田塾｜奈良女子大と大阪併願",
    "specialty/niigata": "新潟県の大学受験に強い黒田塾｜新潟大と圏域別の計画",
    "specialty/oita": "大分県の大学受験に強い黒田塾｜大分大とAPU併願の設計",
    "specialty/okayama": "岡山県の大学受験に強い黒田塾｜岡山大と私立併願の設計",
    "specialty/okinawa": "沖縄県の大学受験に強い黒田塾｜琉球大と本土併願の設計",
    "specialty/osaka-fu": "大阪府の大学受験に強い黒田塾｜大阪大と関関同立の併願",
    "specialty/saga": "佐賀県の大学受験に強い黒田塾｜佐賀大と福岡併願の設計",
    "specialty/saitama-ken": "埼玉県の大学受験に強い黒田塾｜埼玉大と都内併願の設計",
    "specialty/shiga": "滋賀県の大学受験に強い黒田塾｜滋賀大と京都・大阪併願",
    "specialty/shimane": "島根県の大学受験に強い黒田塾｜島根大と県立大の対策",
    "specialty/shizuoka": "静岡県の大学受験に強い黒田塾｜静岡大と東西併願の整理",
    "specialty/tochigi": "栃木県の大学受験に強い黒田塾｜宇都宮大と医学部志望の設計",
    "specialty/tokushima": "徳島県の大学受験に強い黒田塾｜徳島大と県内国公立",
    "specialty/tottori": "鳥取県の大学受験に強い黒田塾｜鳥取大と県内国公立",
    "specialty/toyama": "富山県の大学受験に強い黒田塾｜富山大学の国公立設計",
    "specialty/wakayama": "和歌山県の大学受験に強い黒田塾｜和歌山大と大阪併願",
    "specialty/yamagata": "山形県の大学受験に強い黒田塾｜山形大学と県外併願の設計",
    "specialty/yamaguchi": "山口県の大学受験に強い黒田塾｜山口大と県内公立の対策",
    "specialty/yamanashi": "山梨県の大学受験に強い黒田塾｜山梨大と都内併願の設計",
}
# TITLES_PREFS: 46 pages
TITLES_REGIONS: dict[str, str] = {
    "specialty/chubu-chiho": "中部地方の大学受験に強い黒田塾｜9県から通えるオンライン個別指導",
    "specialty/chugoku-chiho": "中国地方の大学受験に強い黒田塾｜5県から通えるオンライン個別指導",
    "specialty/kanto-chiho": "関東地方の大学受験に強い黒田塾｜1都6県から通えるオンライン個別指導",
    "specialty/kinki-chiho": "近畿地方の大学受験に強い黒田塾｜2府5県から通えるオンライン個別指導",
    "specialty/kyushu-okinawa": "九州・沖縄の大学受験に強い黒田塾｜8県から通えるオンライン個別指導",
    "specialty/shikoku-chiho": "四国地方の大学受験に強い黒田塾｜4県から通えるオンライン個別指導",
    "specialty/tohoku-chiho": "東北地方の大学受験に強い黒田塾｜6県から通えるオンライン個別指導",
}
# TITLES_REGIONS: 7 pages
TITLES_TOKYO: dict[str, str] = {
    "specialty/bunkyo": "文京区の大学受験に強い黒田塾｜東大卒講師のオンライン個別指導",
    "specialty/chiyoda": "千代田区の大学受験に強い黒田塾｜東大卒講師のオンライン個別指導",
    "specialty/edogawabashi": "江戸川橋駅周辺の大学受験に強い黒田塾｜東大卒講師のオンライン個別指導",
    "specialty/gokokuji": "護国寺エリアの大学受験に強い黒田塾｜東大卒講師のオンライン個別指導",
    "specialty/hongo-sanchome": "本郷三丁目の大学受験に強い黒田塾｜東大卒講師のオンライン個別指導",
    "specialty/iidabashi": "飯田橋駅周辺の大学受験に強い黒田塾｜東大卒講師のオンライン個別指導",
    "specialty/kasuga": "春日駅周辺の大学受験に強い黒田塾｜東大卒講師のオンライン個別指導",
    "specialty/korakuen": "後楽園駅周辺の大学受験に強い黒田塾｜東大卒講師のオンライン個別指導",
    "specialty/myogadani": "茗荷谷エリアの大学受験に強い黒田塾｜東大卒講師のオンライン個別指導",
    "specialty/nezu": "根津エリアの大学受験に強い黒田塾｜東大卒講師のオンライン個別指導",
    "specialty/ochanomizu-eki": "御茶ノ水駅周辺の大学受験に強い黒田塾｜東大卒講師のオンライン個別指導",
    "specialty/shinjuku": "新宿区の大学受験に強い黒田塾｜東大卒講師のオンライン個別指導",
    "specialty/todaimae": "東大前駅周辺の大学受験に強い黒田塾｜東大卒講師のオンライン個別指導",
    "specialty/tokyo": "東京都の大学受験に強い黒田塾｜オンライン個別指導",
    "specialty/yushima": "湯島エリアの大学受験に強い黒田塾｜東大卒講師のオンライン個別指導",
}
# TITLES_TOKYO: 15 pages

TITLES_AREA_HUB: dict[str, str] = {
    "area": "大学受験のオンライン塾なら黒田塾｜全国47都道府県対応",
}

# ---------------------------------------------------------------------------
# 題名: 大学受験クラスタ（daigaku-juken の子ページ）
# ---------------------------------------------------------------------------
TITLES_DAIGAKU: dict[str, str] = {
    "daigaku-juken/dokugaku": "東大卒の塾長が教える大学受験の独学・自習管理｜1年間の設計",
    "daigaku-juken/iminasi": "東大卒の塾長が教える塾が意味ないと言われるときの判定基準",
    "daigaku-juken/itsukara": "東大卒の塾長が教える大学受験の塾はいつから｜学年別の始め方",
    "daigaku-juken/juku-hiyou": "東大卒の塾長が教える大学受験の塾の費用｜年間の総額計算",
    "daigaku-juken/juku-nashi": "東大卒の塾長が教える塾なし大学受験｜7類型の判断と独学の限界",
    "daigaku-juken/keikaku": "東大卒の塾長が教える大学受験の学習計画｜4階層の立て方",
    "daigaku-juken/ko3-natsu": "東大卒の塾長が教える高3の夏から間に合う条件｜科目の絞り方",
    "daigaku-juken/kobetsu": "東大卒の塾長が教える大学受験の個別指導の選び方｜5つの基準",
    "daigaku-juken/kyotsu-test": "東大卒の塾長が教える共通テスト対策｜年間の設計と優先順位",
    "daigaku-juken/online": "東大卒の塾長が教える大学受験のオンライン塾｜週の設計",
    "daigaku-juken/ronin": "東大卒の塾長が教える浪人の予備校の選び方｜自宅浪人との比較",
    "daigaku-juken/sankosho-route": "東大卒の塾長が教える参考書ルートの組み方｜科目別の順番",
    "daigaku-juken/seiseki-agaranai": "東大卒の塾長が教える成績が上がらない原因5つ｜塾に通う高校生へ",
    "daigaku-juken/shouronbun": "東大卒の塾長が教える大学受験の小論文対策｜型と練習量の設計",
    "daigaku-juken/sogogata": "東大卒の塾長が教える総合型選抜の対策｜書類・面接・小論文",
    "daigaku-juken/tensaku": "東大卒の塾長が教える答案添削の受け方｜出し方と直し方",
}

# ---------------------------------------------------------------------------
# 題名: 中学受験クラスタ（chugaku-juken の子ページ）
# ---------------------------------------------------------------------------
TITLES_CHUGAKU: dict[str, str] = {
    "chugaku-juken/ganzho": "東大卒の塾長が教える中学受験の願書の書き方｜材料と手順",
    "chugaku-juken/hensachi": "東大卒の塾長が教える中学受験の偏差値の上げ方｜理由と順番",
    "chugaku-juken/iminasi": "東大卒の塾長が教える中学受験の塾が意味ないと言われる理由",
    "chugaku-juken/juku-nashi": "東大卒の塾長が教える塾なし中学受験の条件｜独学の設計と限界",
    "chugaku-juken/juku-yasui": "東大卒の塾長が教える中学受験の塾の費用｜安さと総額の比べ方",
    "chugaku-juken/kakomon": "東大卒の塾長が教える中学受験の過去問｜いつから・何年分",
    "chugaku-juken/kobetsu": "東大卒の塾長が教える中学受験の個別指導｜向く条件と選び方",
    "chugaku-juken/kokugo-kijutsu": "東大卒の塾長が教える中学受験の国語の記述｜字数別の型",
    "chugaku-juken/mensetsu": "東大卒の塾長が教える中学受験の面接対策｜質問の系統と答え方",
    "chugaku-juken/online": "東大卒の塾長が教える中学受験のオンライン塾｜選び方の5点",
    "chugaku-juken/oya-support": "東大卒の塾長が教える中学受験の親のサポート｜学年別の役割",
    "chugaku-juken/sansu-nigate": "東大卒の塾長が教える中学受験の算数の苦手克服｜3層の原因",
    "chugaku-juken/sho4": "東大卒の塾長が教える小4からの中学受験｜作る型と時間の使い方",
    "chugaku-juken/sho5": "東大卒の塾長が教える小5から塾に入る場合｜遅れを取り戻す順番",
    "chugaku-juken/sho6-maniau": "東大卒の塾長が教える小6からの中学受験｜間に合う月別の分岐",
    "chugaku-juken/shukudai": "東大卒の塾長が教える中学受験の宿題が終わらない原因と減らし方",
    "chugaku-juken/stress": "東大卒の塾長が教える中学受験のストレス｜子どものサインと対処",
    "chugaku-juken/tekisei-kensa": "東大卒の塾長が教える公立中高一貫の適性検査対策｜記述と時間配分",
    "chugaku-juken/tenshuku": "東大卒の塾長が教える中学受験の転塾｜判断の条件と時期",
    "chugaku-juken/tsuiteikenai": "東大卒の塾長が教える塾についていけない原因の見分けと立て直し",
    "chugaku-juken/yametai": "東大卒の塾長が教える中学受験の塾を辞めたいときの判断と手順",
}

# ---------------------------------------------------------------------------
# 題名: 高校受験クラスタ（koko-juken の子ページ）
# ---------------------------------------------------------------------------
TITLES_KOKO: dict[str, str] = {
    "koko-juken/chu1": "東大卒の塾長が教える中1から塾に通う場合の設計｜高校受験",
    "koko-juken/chu2": "東大卒の塾長が教える中2から塾に通う場合の設計｜高校受験",
    "koko-juken/chu3-natsu": "東大卒の塾長が教える中3の夏からの高校受験｜間に合う条件",
    "koko-juken/futoko": "東大卒の塾長が教える不登校からの高校受験｜確認する3つ",
    "koko-juken/heigan": "東大卒の塾長が教える高校受験の併願パターン｜日程から組む5型",
    "koko-juken/iminasi": "東大卒の塾長が教える高校受験の塾が意味ないと言われる理由",
    "koko-juken/juku-itsukara": "東大卒の塾長が教える高校受験の塾はいつから｜目的別の開始時期",
    "koko-juken/kobetsu": "東大卒の塾長が教える高校受験の個別指導｜向く条件と確認項目",
    "koko-juken/online": "東大卒の塾長が教える高校受験のオンライン完結｜週の設計",
    "koko-juken/shibouko": "東大卒の塾長が教える高校受験の志望校の決め方｜5つの順番",
    "koko-juken/shouronbun": "東大卒の塾長が教える高校受験の小論文の書き方｜配点と型",
    "koko-juken/suberidome": "東大卒の塾長が教える高校受験の滑り止め校の選び方｜基準と日程",
    "koko-juken/suisen": "東大卒の塾長が教える高校受験の推薦対策｜種類・時期・面接作文",
    "koko-juken/yametai": "東大卒の塾長が教える中学生が塾を辞めたいときの判断と伝え方",
}

# ---------------------------------------------------------------------------
# 題名: 比較クラスタ（hikaku）と、その他の主要ページ
# ---------------------------------------------------------------------------
TITLES_HIKAKU: dict[str, str] = {
    "hikaku": "東大卒の塾長が教える塾の形態比較｜個別・集団・オンライン",
    "hikaku/coach-vs-kobetsu": "東大卒の塾長が教えるコーチング塾と個別塾の選び方の違い",
    "hikaku/erabikata-chugakusei": "東大卒の塾長が教える中学生の塾の選び方｜定期テストと内申",
    "hikaku/joseikin": "東大卒の塾長が教える塾の助成金と兄弟割引｜自治体制度の調べ方",
    "hikaku/kateikyoshi-juku": "東大卒の塾長が教える家庭教師と塾の比較｜費用と進度の違い",
    "hikaku/kobetsu-getsu-souba": "東大卒の塾長が教える個別指導塾の月額相場｜月謝平均の読み方",
    "hikaku/online-demerit": "東大卒の塾長が教えるオンライン塾のデメリットと対策",
    "hikaku/online-ryoukin": "東大卒の塾長が教えるオンライン個別指導の料金｜総額の出し方",
    "hikaku/taiken-jugyo": "東大卒の塾長が教える塾の体験授業で聞くこと｜当日の質問集",
    "hikaku/yasui-online": "東大卒の塾長が教える安いオンライン塾は得か｜費用を抑える順番",
}

TITLES_MISC: dict[str, str] = {
    "juku": "東大卒の塾長が教える個別指導塾の選び方｜料金・講師・添削の比較",
    "nantonaku": "東大卒の塾長が教える塾に通う意味｜なんとなくの4類型と辞める判断",
}

# ---------------------------------------------------------------------------
# 題名: 科目別ページ（subject の子ページ）
# ---------------------------------------------------------------------------
TITLES_SUBJECT: dict[str, str] = {
    "subject/butsuri": "東大卒の塾長が教える物理の勉強法｜力学・電磁気の立式手順",
    "subject/chiri": "東大卒の塾長が教える地理の勉強法｜統計・地形図から地誌への順",
    "subject/eigo-choubun": "東大卒の塾長が教える英語長文の勉強法｜精読から速読への順序",
    "subject/eisakubun": "東大卒の塾長が教える英作文の勉強法｜和文英訳・自由英作文の型",
    "subject/gendaibun": "東大卒の塾長が教える現代文の勉強法｜読み順と記述の根拠取り",
    "subject/joho-1": "東大卒の塾長が教える情報Ⅰの勉強法｜プログラミングとデータ分析",
    "subject/kagaku": "東大卒の塾長が教える化学の勉強法｜理論計算・無機・有機の演習順",
    "subject/kanbun": "東大卒の塾長が教える漢文の勉強法｜句法・返り点・再読文字の順序",
    "subject/kobun": "東大卒の塾長が教える古文の勉強法｜助動詞・敬語・主語補いの順序",
    "subject/listening": "東大卒の塾長が教える英語リスニングの勉強法｜先読みと復習の手順",
    "subject/math-1a": "東大卒の塾長が教える数学Ⅰ・Aの勉強法｜単元の優先順と時間配分",
    "subject/math-2b": "東大卒の塾長が教える数学Ⅱ・B・Cの勉強法｜単元の優先順と演習順",
    "subject/math-3c": "東大卒の塾長が教える数学Ⅲ・Cの勉強法｜計算練習から標準題へ",
    "subject/mensetsu": "東大卒の塾長が教える面接の勉強法｜志望理由との整合と回答の型",
    "subject/nihonshi": "東大卒の塾長が教える日本史の勉強法｜時代区分・史料・論述の順",
    "subject/rinri": "東大卒の塾長が教える倫理の勉強法｜思想の対比表と読解の優先順",
    "subject/sansu": "東大卒の塾長が教える中学受験算数の勉強法｜単元の優先順",
    "subject/seikei": "東大卒の塾長が教える政治・経済の勉強法｜制度比較と計算問題",
    "subject/sekaishi": "東大卒の塾長が教える世界史の勉強法｜地域×時代の整理と論述",
    "subject/shouronbun": "東大卒の塾長が教える小論文の勉強法｜課題文読解と添削の手順",
}

# ---------------------------------------------------------------------------
# 題名: 学習計画クラスタ（plan の子ページ）
# ---------------------------------------------------------------------------
TITLES_PLAN: dict[str, str] = {
    "plan/1week-chuugakusei": "東大卒の塾長が教える中学生の1週間の勉強計画｜学年別の型",
    "plan/hensachi-ageru": "東大卒の塾長が教える偏差値を上げる勉強法｜正答率帯の使い方",
    "plan/kakomon-nannen": "東大卒の塾長が教える過去問は何年分やるか｜目的別の決め方",
    "plan/keikakuhyou": "東大卒の塾長が教える受験の計画表の作り方｜1枚にまとめる3表",
    "plan/kiroku": "東大卒の塾長が教える勉強の記録のつけ方｜3種類の数字で管理",
    "plan/moshi-fukushuu": "東大卒の塾長が教える模試の復習の方法｜1週間で回す4段階",
}

ALL_TITLES = {
    **TITLES_WASEDA, **TITLES_KEIO, **TITLES_SCHOOL,
    **TITLES_PREFS, **TITLES_REGIONS, **TITLES_TOKYO, **TITLES_AREA_HUB,
    **TITLES_DAIGAKU, **TITLES_CHUGAKU, **TITLES_KOKO,
    **TITLES_HIKAKU, **TITLES_MISC, **TITLES_SUBJECT, **TITLES_PLAN,
}

# ---------------------------------------------------------------------------
# meta description: 学部別ページと /area/ ハブのみ、冒頭を「○○の対策なら黒田塾」の
# 塾訴求に寄せて書き換える（r148・r152 の作法）。記事クラスタは題名のみ。
# ---------------------------------------------------------------------------
DESCS: dict[str, str] = {
    "area": "黒田塾の対応エリアは全国47都道府県です。オンライン個別指導のため通塾不要で、東大教育学部卒の代表が全回担当します。地域ページから志望校別の対策と45分の無料相談を確認できます。",
    "specialty/waseda-bungaku": "早稲田大学文学部の対策なら黒田塾。国語・英語・地歴の配分と学部別の出題形式を確認し、東大教育学部卒の代表が計画から答案添削まで一人で担当します。45分の無料相談あり。",
    "specialty/waseda-bunka-koso": "早稲田大学文化構想学部の対策なら黒田塾。国語・英語・地歴の配分と学部別の出題形式を確認し、東大教育学部卒の代表が計画から答案添削まで一人で担当します。45分の無料相談あり。",
    "specialty/waseda-eigo": "早稲田大学の英語対策なら黒田塾。学部ごとに違う長文と英作文の形式を確認し、東大教育学部卒の代表が答案から弱点を特定して個別に指導します。45分の無料相談あり。",
    "specialty/waseda-hogaku": "早稲田大学法学部の対策なら黒田塾。英語・国語・地歴の配分と学部別の出題形式を確認し、東大教育学部卒の代表が計画から答案添削まで一人で担当します。45分の無料相談あり。",
    "specialty/waseda-kokusai-kyoyo": "早稲田大学国際教養学部の対策なら黒田塾。英語の比重と学部別の出題形式を確認し、東大教育学部卒の代表が計画から答案添削まで一人で担当します。45分の無料相談あり。",
    "specialty/waseda-kyoiku": "早稲田大学教育学部の対策なら黒田塾。学科ごとに違う科目と配分を確認し、東大教育学部卒の代表が計画から答案添削まで一人で担当します。45分の無料相談あり。",
    "specialty/waseda-ningen-kagaku": "早稲田大学人間科学部の対策なら黒田塾。FACT選抜と一般選抜それぞれの方式と配分を確認し、東大教育学部卒の代表が計画から答案添削まで一人で担当します。45分の無料相談あり。",
    "specialty/waseda-rikou": "早稲田大学理工3学部の対策なら黒田塾。数学と英語の配分と学部別の形式を確認し、東大教育学部卒の代表が計画から答案添削まで一人で担当します。45分の無料相談あり。",
    "specialty/waseda-seikei": "早稲田大学政治経済学部の対策なら黒田塾。数学必須化と総合問題の形式を確認し、東大教育学部卒の代表が計画から答案添削まで一人で担当します。45分の無料相談あり。",
    "specialty/waseda-shakai-kagaku": "早稲田大学社会科学部の対策なら黒田塾。英語・国語・地歴の配分と学部別の出題形式を確認し、東大教育学部卒の代表が計画から答案添削まで一人で担当します。45分の無料相談あり。",
    "specialty/waseda-shogaku": "早稲田大学商学部の対策なら黒田塾。数学の選択可否と配分を確認し、東大教育学部卒の代表が計画から答案添削まで一人で担当します。45分の無料相談あり。",
    "specialty/waseda-sports": "早稲田大学スポーツ科学部の対策なら黒田塾。総合型選抜と共通テスト利用など方式ごとの条件を確認し、東大教育学部卒の代表が書類と小論文まで一人で担当します。45分の無料相談あり。",
    "specialty/keio-bungaku": "慶應義塾大学文学部の対策なら黒田塾。英語・地歴の仕上げ方と小論文の進め方を、東大教育学部卒の代表が計画から答案添削まで一人で担当します。45分の無料相談あり。",
    "specialty/keio-hogaku": "慶應義塾大学法学部の対策なら黒田塾。英語・地歴と論述力の配分を確認し、東大教育学部卒の代表が計画から答案添削まで一人で担当します。45分の無料相談あり。",
    "specialty/keio-igaku": "慶應義塾大学医学部の対策なら黒田塾。500点配分の取り方と第2次試験の小論文・面接の準備を、東大教育学部卒の代表が個別に設計します。45分の無料相談あり。",
    "specialty/keio-kango": "慶應義塾大学看護医療学部の対策なら黒田塾。英語300点の配分と小論文の進め方を、東大教育学部卒の代表が計画から答案添削まで一人で担当します。45分の無料相談あり。",
    "specialty/keio-keizai": "慶應義塾大学経済学部の対策なら黒田塾。A・B方式で違う英語と数学・地歴の配分を確認し、東大教育学部卒の代表が計画から答案添削まで一人で担当します。45分の無料相談あり。",
    "specialty/keio-rikou": "慶應義塾大学理工学部の対策なら黒田塾。学門A〜Eと分野志向型の違いを確認し、数学・英語の計画を東大教育学部卒の代表が個別に設計します。45分の無料相談あり。",
    "specialty/keio-sfc": "慶應義塾大学SFC（総合政策・環境情報）の対策なら黒田塾。小論文と英語・数学の組み合わせを、東大教育学部卒の代表が計画から答案添削まで一人で担当します。45分の無料相談あり。",
    "specialty/keio-shogaku": "慶應義塾大学商学部の対策なら黒田塾。A・B方式の科目配分の違いを確認し、東大教育学部卒の代表が計画から答案添削まで一人で担当します。45分の無料相談あり。",
    "specialty/keio-shoronbun": "慶應義塾大学の小論文対策なら黒田塾。学部ごとに違う形式と評価の観点を確認し、東大教育学部卒の代表が答案添削まで一人で担当します。45分の無料相談あり。",
    "specialty/keio-yakugaku": "慶應義塾大学薬学部の対策なら黒田塾。化学150点の配分と学科選択の確認から、東大教育学部卒の代表が計画を個別に設計します。45分の無料相談あり。",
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
        if rel.endswith("-suisen") or rel.startswith("suisen/"):
            errs.append(f"suisen page must not be targeted in r166: {rel}")
    for rel, t in ALL_TITLES.items():
        if not 12 <= len(t) <= 40:
            errs.append(f"title length {len(t)}: {rel} {t}")
        if "合格実績多数" in t:
            errs.append(f"jisseki wording not allowed in r166: {rel} {t}")
        if "30分" in t:
            errs.append(f"30min wording not allowed: {rel} {t}")
    for rel, d in DESCS.items():
        if not 60 <= len(d) <= 130:
            errs.append(f"desc length {len(d)}: {rel} {d}")
        if "合格実績多数" in d:
            errs.append(f"jisseki wording not allowed in r166 desc: {rel}")
    if len(set(ALL_TITLES.values())) != len(ALL_TITLES):
        errs.append("duplicate titles inside r166 tables")
    if len(set(DESCS.values())) != len(DESCS):
        errs.append("duplicate descs inside r166 tables")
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
        print("r166 validation failed:", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 2

    w = D.W(check=args.check)
    fix_titles_descs(w)
    if args.check:
        if w.changed:
            print(f"r166: {len(w.changed)} file(s) still to change")
            return 1
        print("r166: nothing to do")
        return 0
    for p, new in w.changed.items():
        p.write_text(new, encoding="utf-8")
    print(f"r166: wrote {len(w.changed)} file(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
