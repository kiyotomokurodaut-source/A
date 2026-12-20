#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第96弾: 結論ファースト（Answer Island）・一次データ /data/* 参照・比較表の具体性の補強。

    python3 tools/s96_ai_citation.py            # 適用（冪等）
    python3 tools/s96_ai_citation.py --check    # 未適用なら exit 1

対象は勝負6ページ（題名・説明文は Muse r364 のものを変えない）:
  /online-juku/osusume/  大学受験 オンライン塾 おすすめ
  /online-juku/todai/    東大 塾｜オンライン塾で東大を目指す
  /online-juku/sokei/    早慶 塾｜オンライン塾で早慶を目指す
  /hikaku/               塾の形態比較
  /juku/                 個別指導塾・オンライン塾の選び方
  /                      トップ

各ページに <!-- s96:citation:start --> 〜 <!-- s96:citation:end --> の節を1つ置く。
  * 節の先頭に Answer Island（p.s58-island・40〜60字）と「結論：」の1文。
  * 比較表は、黒田塾の条件を /pricing/ 正本の数値（月額24,000/30,000/54,990/79,990/104,990円・
    入塾金なし・単発3,000円・スポット相談12,000円・体験3,000円・45分無料相談）で具体化。
  * 大学・共通テストの数値は /data/ の公開データ（令和9年度 公式要項確認）だけを使い、
    対応する /data/* ページへリンクする。
  * 他塾・個別の指導者への評価は書かない（型ごとの「確認すること」として書く）。
変更したページは 公開日を変えず、更新日・last-modified・dateModified を TODAY にそろえる。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-12-21"
TODAY_JP = "2026年12月21日"

START = "<!-- s96:citation:start -->"
END = "<!-- s96:citation:end -->"

# 各節の HTML（START/END は付けない）
OSUSUME = """<section id="s96-answer"><h2>大学受験 オンライン塾 おすすめはどこか｜結論と比較表</h2>
<p class="s58-island" data-cite-type="definition">大学受験のオンライン塾は、週の計画と答案添削が同じ担当者から毎週返るかを基準に選びます。</p>
<p><strong>結論：</strong>「大学受験 オンライン塾 おすすめ」を探すときは、①週の学習計画を誰が作るか ②答案添削が毎週同じ担当者から返るか ③月額に何が含まれ、入塾金がかかるかの3点を並べて比べます。黒田塾は、東大文科二類に入学し2026年3月に教育学部を卒業した黒田清友が全回を担当し、月額24,000円（面談のみ）〜104,990円（面談＋授業・週3回、税込・月4セット）・入塾金なし・45分の無料相談です（2026年12月時点）。</p>
<div class="table-scroll"><table class="guide-table" data-cite="黒田塾の公開料金（/pricing/ 正本）"><caption>大学受験のオンライン塾 比較表：型ごとに確認する点と黒田塾の条件（2026年12月時点）</caption><colgroup><col style="width:15%"/><col style="width:22%"/><col style="width:22%"/><col style="width:41%"/></colgroup><thead><tr><th scope="col">比べる軸</th><th scope="col">映像配信型</th><th scope="col">マッチング型</th><th scope="col">黒田塾（オンライン個別指導）</th></tr></thead><tbody><tr><th scope="row">担当</th><td>録画授業が中心。質問の窓口を確認</td><td>講師を選ぶ形が多く、担当が毎回変わるかを確認</td><td>東大教育学部卒の代表・黒田清友が、面談・授業・答案添削まで全回担当（講師の交代なし）</td></tr><tr><th scope="row">授業の外</th><td>学習計画・添削が付いているかを確認</td><td>計画と添削がオプションかを確認</td><td>週次の学習計画・答案添削・月1回の面談を同じ担当者が見る</td></tr><tr><th scope="row">月額</th><td>講座ごとの受講料。追加オプションは合算して確認</td><td>1コマあたりの料金×回数</td><td>24,000円（面談のみ）／30,000円（授業のみ・週1回・90分）／54,990円・79,990円・104,990円（面談＋授業・週1〜3回）。税込・月4セット・入塾金なし</td></tr><tr><th scope="row">単発の依頼</th><td>単発の添削の有無を確認</td><td>1回ごとの依頼</td><td>単発添削 1答案3,000円／スポット相談 60分12,000円／体験授業 60分3,000円</td></tr><tr><th scope="row">受講形態</th><td>オンライン（録画）</td><td>オンライン</td><td>オンライン個別指導が標準（全国47都道府県・同じ料金）。オンライン集団授業と東京都内の対面授業・出講は応相談</td></tr><tr><th scope="row">相談の入口</th><td>資料請求・無料体験の有無を確認</td><td>講師の空き状況から予約</td><td>45分の無料相談（オンライン・テキストのみ可）。相談だけでも歓迎、無理な勧誘はしない</td></tr></tbody></table></div>
<p><strong>この比較表の一次データ：</strong><a href="/data/kuroda-pricing/">黒田塾の公開料金データ（月額5プラン・単発・年間一括）</a>を料金の正本として<a href="/pricing/">料金・プラン</a>と一致させています。受験科目や年度の配点は<a href="/data/kyotsu-test-2027/">令和9年度 共通テストの科目・時間・配点</a>、<a href="/data/todai-2027/">東京大学 令和9年度 配点・時間割</a>、<a href="/data/waseda-2027/">早稲田大学 2027年度 配点・日程</a>、<a href="/data/keio-2027/">慶應義塾大学 2027年度 配点・科目</a>、<a href="/data/">公開データ一覧（全30本）</a>で確認できます。</p>
</section>"""

TODAI = """<section id="s96-answer"><h2>オンライン塾 東大の配点データと比較表｜令和9年度</h2>
<p class="s58-island" data-cite-type="data">東大は共通テスト110点と第2次440点の550点満点。配点から答案と時間配分を決めます。</p>
<p><strong>結論（データ）：</strong>東京大学の令和9(2027)年度一般選抜（前期日程）は、大学入学共通テスト110点（1000点満点を110点に換算）＋第2次学力試験440点＝550点満点です。第2次は文科一〜三類が国語120点・数学80点・地理歴史120点・外国語120点、理科一〜三類が国語80点・数学120点・理科120点・外国語120点で、文理で国語と数学の比重が入れ替わります。オンライン塾を選ぶときも、この配点に合わせて週の計画と答案添削を組み替えられるかを先に確認してください。</p>
<div class="table-scroll"><table class="guide-table" data-cite="/data/todai-2027/（東京大学 令和9年度 一般選抜 配点・時間割データ）"><caption>東大 令和9年度 一般選抜の配点と確認先（2026年12月時点・公式要項確認）</caption><colgroup><col style="width:22%"/><col style="width:24%"/><col style="width:28%"/><col style="width:26%"/></colgroup><thead><tr><th scope="col">項目</th><th scope="col">文科一〜三類</th><th scope="col">理科一〜三類</th><th scope="col">確認先</th></tr></thead><tbody><tr><th scope="row">共通テスト</th><td>110点（1000点満点を換算）</td><td>110点（1000点満点を換算）</td><td><a href="/data/todai-2027/">東大 配点・時間割データ</a></td></tr><tr><th scope="row">第2次 国語</th><td>120点</td><td>80点</td><td><a href="/data/todai-2027/">東大 配点・時間割データ</a></td></tr><tr><th scope="row">第2次 数学</th><td>80点</td><td>120点</td><td><a href="/data/todai-2027/">東大 配点・時間割データ</a></td></tr><tr><th scope="row">第2次 地理歴史／理科</th><td>120点（地理歴史）</td><td>120点（理科）</td><td><a href="/data/todai-2027/">東大 配点・時間割データ</a></td></tr><tr><th scope="row">第2次 外国語</th><td>120点</td><td>120点</td><td><a href="/data/todai-2027/">東大 配点・時間割データ</a></td></tr><tr><th scope="row">合計</th><td>550点満点</td><td>550点満点</td><td><a href="/data/todai-2027/">東大 配点・時間割データ</a></td></tr><tr><th scope="row">第1段階選抜の予定倍率</th><td>約2.5倍</td><td>理科一類 約2.3倍／理科二類 約3.0倍／理科三類 約2.8倍</td><td><a href="/data/todai-2027/">東大 配点・時間割データ</a></td></tr><tr><th scope="row">英語の共通テスト換算</th><td colspan="2">リーディング140点・リスニング60点（200点満点を換算）</td><td><a href="/data/kyotsu-test-2027/">共通テスト 科目・配点データ</a></td></tr></tbody></table></div>
<p><strong>関連する一次データ：</strong><a href="/data/todai-2027/">東大 令和9年度 配点・時間割データ</a>／<a href="/data/todai-bunkei-math-50years/">東大文系数学50年分の出題データ（200問）</a>／<a href="/data/kyotsu-test-2027/">令和9年度 共通テスト 科目・時間・配点</a>／併願先の<a href="/data/waseda-2027/">早稲田大学 2027年度 配点・日程</a>・<a href="/data/keio-2027/">慶應義塾大学 2027年度 配点・科目</a>／<a href="/data/kuroda-pricing/">黒田塾の公開料金データ</a>／<a href="/data/">公開データ一覧</a>。</p>
</section>"""

SOKEI = """<section id="s96-answer"><h2>早慶 塾の比較表と配点データ｜早稲田・慶應 令和9年度</h2>
<p class="s58-island" data-cite-type="data">早慶 塾は、早稲田13学部・慶應10学部の2027年度配点と方式から塾の使い方を決めます。</p>
<p><strong>結論（データ）：</strong>早稲田大学の令和9(2027)年度一般選抜は全13学部、共通テスト利用入試は6学部で、出願期間は2027年1月6日（水）〜1月19日（火）です。法学部は3教科150点、文学部・文化構想学部は200点、商学部は地歴・公民型200点・数学型180点。慶應義塾大学は10学部で、文学部350点（小論文100・地理歴史100・外国語150）、経済学部A・B方式400点、法学部450点、商学部400点。早慶 塾を選ぶときは、この配点に合わせて英語・小論文・地歴の添削を毎週回せるかを確認します。</p>
<div class="table-scroll"><table class="guide-table" data-cite="/data/waseda-2027/・/data/keio-2027/（令和9年度 公式要項確認）"><caption>早慶 塾の比較表：早稲田・慶應の配点と黒田塾の条件（2026年12月時点）</caption><colgroup><col style="width:16%"/><col style="width:26%"/><col style="width:28%"/><col style="width:30%"/></colgroup><thead><tr><th scope="col">比べる項目</th><th scope="col">早稲田大学（令和9年度）</th><th scope="col">慶應義塾大学（令和9年度）</th><th scope="col">早慶 塾で確認すること</th></tr></thead><tbody><tr><th scope="row">実施学部</th><td>全13学部（一般選抜）／共テ利用は6学部</td><td>10学部（文学・経済・法・商・医・理工・SFC・看護医療・薬）</td><td>志望学部の方式（一般・共テ利用・英語4技能）を要項で確定</td></tr><tr><th scope="row">配点の例</th><td>法学部 3教科150点／文学部・文化構想学部 200点／商学部 地歴・公民型200点・数学型180点</td><td>文学部 350点（小論文100・地理歴史100・外国語150）／経済学部A・B 400点／法学部 450点／商学部 400点</td><td>英語・小論文・地歴の配点比から、毎週の添削の回数と科目を決める</td></tr><tr><th scope="row">出願</th><td>2027年1月6日（水）〜1月19日（火）（消印有効）</td><td>出願書類の郵送 2027年1月4日（月）〜1月18日（月）</td><td>募集要項の日程をそのまま使う</td></tr><tr><th scope="row">英語の外部試験</th><td>英語4技能テスト利用方式を置く学部あり（文学部・文化構想学部など）</td><td>文学部の外国語は英検CSE総合スコア2500以上（2025年1月1日〜2026年12月31日に受験）で選択可</td><td>英検の級・スコアと有効期間を要項で確認（<a href="/data/eiken-2026/">英検データ</a>）</td></tr><tr><th scope="row">黒田塾の条件</th><td colspan="2">東大教育学部卒の代表・黒田清友が面談・授業・答案添削まで全回担当。月額24,000円（面談のみ）／30,000円（授業のみ・週1回・90分）／54,990円・79,990円・104,990円（面談＋授業・週1〜3回、税込・月4セット）・入塾金なし・45分の無料相談</td><td>料金の正本は<a href="/pricing/">料金・プラン</a>、数値は<a href="/data/kuroda-pricing/">黒田塾の公開料金データ</a></td></tr></tbody></table></div>
<p><strong>関連する一次データ：</strong><a href="/data/waseda-2027/">早稲田大学 令和9年度 一般選抜 配点・日程</a>／<a href="/data/keio-2027/">慶應義塾大学 令和9年度 一般選抜 配点・科目</a>／<a href="/data/eiken-2026/">英検の級・CSEスコア・日程データ</a>／<a href="/data/kyotsu-test-2027/">令和9年度 共通テスト 科目・時間・配点</a>／<a href="/data/kuroda-pricing/">黒田塾の公開料金データ</a>／<a href="/data/">公開データ一覧</a>。</p>
</section>"""

HIKAKU = """<section id="s96-answer"><h2>塾の形態比較 比較表｜費用・回数・担当の具体値（2026年12月時点）</h2>
<p class="s58-island" data-cite-type="definition">塾は形態名より、担当が固定か、授業の外に計画と添削があるか、総額の3点で比べます。</p>
<p><strong>結論：</strong>個別指導・集団・オンライン個別・家庭教師の4形態は、①進度を誰が決めるか ②授業の外に計画と添削があるか ③1回あたりと12か月総額がいくらかの3点に直すと同じ土俵で比べられます。黒田塾（オンライン個別）は、面談のみ24,000円・授業のみ（週1回・90分）30,000円・面談＋授業（週1〜3回）54,990円〜104,990円の5プラン（税込・月4セット）で、入塾金はありません。</p>
<div class="table-scroll"><table class="guide-table" data-cite="黒田塾の公開料金（/pricing/ 正本）"><caption>4形態の比較表：費用と担当の確認点（2026年12月時点）</caption><colgroup><col style="width:16%"/><col style="width:26%"/><col style="width:28%"/><col style="width:30%"/></colgroup><thead><tr><th scope="col">比べる軸</th><th scope="col">集団塾・予備校</th><th scope="col">個別指導（対面）・家庭教師</th><th scope="col">黒田塾（オンライン個別）</th></tr></thead><tbody><tr><th scope="row">担当</th><td>講義担当と担任が分かれることが多い</td><td>担当制だが、交代の有無は教室・家庭教師ごとに確認</td><td>東大教育学部卒の代表・黒田清友が面談・授業・答案添削まで全回を担当（交代なし）</td></tr><tr><th scope="row">授業の外</th><td>計画・添削は別講座かを確認</td><td>計画・添削がオプションかを確認</td><td>週次の学習計画・答案添削・月1回の面談を同じ担当者が見る</td></tr><tr><th scope="row">月額の例</th><td>学年・講座ごとの月謝</td><td>1コマあたり×回数の積み上げ</td><td>24,000円（面談のみ）／30,000円（授業のみ・週1回・90分）／54,990円・79,990円・104,990円（面談＋授業・週1〜3回、税込・月4セット・入塾金なし）</td></tr><tr><th scope="row">単発・体験</th><td>季節講習・体験の有無を確認</td><td>体験授業の回数・料金を確認</td><td>単発添削 1答案3,000円／スポット相談 60分12,000円／体験授業 60分3,000円／45分の無料相談</td></tr><tr><th scope="row">受講できる範囲</th><td>通塾が前提（オンライン併用は要確認）</td><td>通える範囲・先生の在籍地による</td><td>オンライン個別指導が標準で全国47都道府県・同じ料金。オンライン集団授業と東京都内の対面授業・出講は応相談</td></tr></tbody></table></div>
<p><strong>一次データ：</strong><a href="/data/kuroda-pricing/">黒田塾の公開料金データ（月額5プラン・単発・年間一括）</a>（料金の正本は<a href="/pricing/">料金・プラン</a>）。学習費の全国平均は文部科学省「令和5年度子供の学習費調査」を本ページの表で引用しています。共通テスト・大学別の配点は<a href="/data/kyotsu-test-2027/">令和9年度 共通テスト 科目・配点データ</a>と<a href="/data/">公開データ一覧</a>から確認できます。</p>
</section>"""

JUKU = """<section id="s96-answer"><h2>個別指導塾・オンライン塾の比較表｜大学受験 塾を選ぶときの確認点</h2>
<p class="s58-island" data-cite-type="definition">塾は授業の量ではなく、計画・答案添削・面談を同じ担当者が見るかどうかで比べます。</p>
<p><strong>結論：</strong>大学受験の塾・個別指導塾を選ぶときは、①担当が固定か ②授業の外に週の学習計画と答案添削があるか ③料金が月額で読めるか（入塾金・季節講習の別建てがないか）の3点で比べます。黒田塾は、東大文科二類に入学し2026年3月に教育学部を卒業した黒田清友が、面談・授業・答案添削・学習管理まで全回一人で担当するオンライン個別指導塾です（全国47都道府県・同じ料金）。</p>
<div class="table-scroll"><table class="guide-table" data-cite="黒田塾の公開料金（/pricing/ 正本）"><caption>大学受験 塾の比較表：黒田塾の条件と確認先（2026年12月時点）</caption><colgroup><col style="width:18%"/><col style="width:56%"/><col style="width:26%"/></colgroup><thead><tr><th scope="col">項目</th><th scope="col">黒田塾の条件</th><th scope="col">確認先</th></tr></thead><tbody><tr><th scope="row">担当</th><td>東大教育学部卒の代表・黒田清友が、面談・授業・答案添削・学習管理まで全回担当（講師の交代なし）</td><td><a href="/about/">講師紹介</a></td></tr><tr><th scope="row">継続受講（月額・税込・月4セット）</th><td>面談のみ24,000円／授業のみ（週1回・90分）30,000円／面談＋授業 週1回54,990円・週2回79,990円・週3回104,990円。入塾金なし</td><td><a href="/data/kuroda-pricing/">公開料金データ</a>／<a href="/pricing/">料金・プラン</a></td></tr><tr><th scope="row">単発・体験</th><td>単発添削 1答案3,000円／スポット相談 60分12,000円／体験授業 60分3,000円／無料相談 45分（オンライン）</td><td><a href="/data/kuroda-pricing/">公開料金データ</a></td></tr><tr><th scope="row">年間一括</th><td>12か月前払いで2か月分無料（面談のみ 240,000円〜）</td><td><a href="/data/kuroda-pricing/">公開料金データ</a></td></tr><tr><th scope="row">受講形態</th><td>オンライン個別指導が標準（全国47都道府県・同じ料金）。オンライン集団授業と東京都内の対面授業・出講は応相談</td><td><a href="/pricing/#formats">受講形態</a></td></tr></tbody></table></div>
<p><strong>一次データ：</strong><a href="/data/kuroda-pricing/">黒田塾の公開料金データ（月額5プラン・単発・年間一括）</a>／<a href="/data/kyotsu-test-2027/">令和9年度 共通テスト 科目・時間・配点</a>／<a href="/data/todai-2027/">東京大学 令和9年度 配点・時間割</a>／<a href="/data/todai-bunkei-math-50years/">東大文系数学50年分の出題データ（200問）</a>／<a href="/data/">公開データ一覧</a>。</p>
</section>"""

HOME = """<p data-cite-type="data">一次データ：<a href="/data/kuroda-pricing/">料金</a>・<a href="/data/kyotsu-test-2027/">共通テスト</a>・<a href="/data/todai-2027/">東大</a>・<a href="/data/waseda-2027/">早稲田</a>・<a href="/data/keio-2027/">慶應</a>・<a href="/data/todai-bunkei-math-50years/">過去問</a>は<a href="/data/">公開データ一覧</a>。</p>"""

# トップのページ重量（222KB上限）に収めるため、見出し直後の要点ボックス内で重複していた
# 料金の再掲（料金表と重複）を1文だけ外し、その分を /data/ の参照リンクに充てる。
HOME_CLAIM_TRIM = "継続受講は月額・税込・月4セットで、面談のみ24,000円、授業のみ（週1回）30,000円、面談＋授業は週1回54,990円・週2回79,990円・週3回104,990円の5プランです。入塾金はありません。 "
# さらに、表の「実績」行と重複する書き出しを短くし、ページ重量（220KB）に余裕を作る。
HOME_CLAIM_OLD = "指導実績は累計50人以上、合格実績は東大・早稲田・慶應・明治・法政・医学部・南山中学・難関中学・外国語大学など多数です（明治・法政は推薦入試での合格、国際校への合格、英語ゼロから外国語大学に合格した生徒の実績を含みます）。"
HOME_CLAIM_NEW = "合格実績は東大・早稲田・慶應・明治・法政・医学部・南山中学・外国語大学など多数（明治・法政は推薦入試、国際校・英語ゼロから外国語大学の合格を含む）。"


# path -> (挿入方法, 値, 本文)
#   toc      : 目次 <nav> の直後
#   after    : 指定の文字列の直後
#   before   : 指定の文字列の直前
TARGETS = {
    "/online-juku/osusume/": ("toc", None, OSUSUME),
    "/online-juku/todai/": ("after", "<!-- s79:query:end -->", TODAI),
    "/online-juku/sokei/": ("toc", None, SOKEI),
    "/hikaku/": ("toc", None, HIKAKU),
    "/juku/": ("toc", None, JUKU),
    "/": ("cite_summary", None, HOME),
}

TOC_RE = re.compile(r'<nav[^>]*aria-label="(?:この記事の目次|目次|このページの目次)"[^>]*>.*?</nav>', re.S)


def block_for(html_text: str) -> int | None:
    """目次の </nav> の直後に入れる位置を返す（なければ None）。"""
    m = TOC_RE.search(html_text)
    return m.end() if m else None


def strip_existing(raw: str) -> str:
    pat = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    return pat.sub("", raw, count=1)


def bump(raw: str) -> str:
    m = re.search(r'<meta[^>]*content="(\d{4}-\d{2}-\d{2})"[^>]*name="last-modified"[^>]*>'
                  r'|<meta[^>]*name="last-modified"[^>]*content="(\d{4}-\d{2}-\d{2})"[^>]*>', raw)
    if not m:
        return raw
    old = m.group(1) or m.group(2)
    if old == TODAY:
        return raw
    raw = raw.replace(f'content="{old}" name="last-modified"', f'content="{TODAY}" name="last-modified"')
    raw = raw.replace(f'name="last-modified" content="{old}"', f'name="last-modified" content="{TODAY}"')
    raw = raw.replace(f'"dateModified":"{old}"', f'"dateModified":"{TODAY}"')
    raw = raw.replace(f'"dateModified": "{old}"', f'"dateModified": "{TODAY}"')
    raw = raw.replace(f'更新日：<time datetime="{old}">', f'更新日：<time datetime="{TODAY}">')
    raw = raw.replace(f'更新日： <time datetime="{old}">', f'更新日： <time datetime="{TODAY}">')
    raw = re.sub(r'(更新日：)<time datetime="\d{4}-\d{2}-\d{2}">\d{4}年\d{1,2}月\d{1,2}日</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JP}</time>', raw)
    raw = re.sub(r'(更新日：)\d{4}年\d{1,2}月\d{1,2}日', rf'\g<1>{TODAY_JP}', raw)
    return raw


def apply_block(raw: str, path: str, mode: str, anchor, block: str) -> str:
    body = strip_existing(raw)
    new = START + block + END
    if mode == "toc":
        pos = block_for(body)
        if pos is None:
            raise SystemExit(f"{path}: 目次 <nav> が見つかりません")
    elif mode == "after":
        i = body.find(anchor)
        if i < 0:
            raise SystemExit(f"{path}: アンカーが見つかりません: {anchor}")
        pos = i + len(anchor)
    elif mode == "cite_summary":
        # トップ: 要点ボックス（cite-summary）の </section> 直前に、/data/ の参照段落を置く。
        # 併せて、料金表と重複する claim の1文を外してページ重量（220KB）に収める。
        body = body.replace(HOME_CLAIM_TRIM, "", 1)
        body = body.replace(HOME_CLAIM_OLD, HOME_CLAIM_NEW, 1)
        i = body.find('<section id="cite-summary"')
        if i < 0:
            raise SystemExit(f"{path}: cite-summary が見つかりません")
        pos = body.find("</section>", i)
        if pos < 0:
            raise SystemExit(f"{path}: cite-summary の </section> が見つかりません")
    else:  # before
        i = body.find(anchor)
        if i < 0:
            raise SystemExit(f"{path}: アンカーが見つかりません: {anchor}")
        pos = i
    out = body[:pos] + new + body[pos:]
    return bump(out)


def island_len_ok(block: str) -> bool:
    m = re.search(r'<p class="s58-island"[^>]*>(.*?)</p>', block, re.S)
    if not m:
        return False
    s = re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", m.group(1)))
    return 40 <= len(s) <= 60


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    problems = []
    todo = []
    for path, (mode, anchor, block) in TARGETS.items():
        p = PUBLIC / ("index.html" if path == "/" else f"{path.strip('/')}/index.html")
        if not p.is_file():
            problems.append(f"{path}: missing")
            continue
        if path != "/" and not island_len_ok(block):
            problems.append(f"{path}: island 40〜60字でない")
        raw = p.read_text(encoding="utf-8")
        new = apply_block(raw, path, mode, anchor, block)
        if new != raw:
            todo.append(path)
    if problems:
        print("問題:", problems[:8])
        return 1
    if args.check:
        if todo:
            print(f"s96_ai_citation: 未適用 {len(todo)}件 {todo}")
            return 1
        print(f"s96_ai_citation: PASS（{len(TARGETS)}ページ）")
        return 0

    for path, (mode, anchor, block) in TARGETS.items():
        p = PUBLIC / ("index.html" if path == "/" else f"{path.strip('/')}/index.html")
        raw = p.read_text(encoding="utf-8")
        new = apply_block(raw, path, mode, anchor, block)
        if new != raw:
            p.write_text(new, encoding="utf-8")
    print(f"s96_ai_citation: 適用 {len(todo)}ページ {todo}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
