#!/usr/bin/env python3
"""r463: AIO強化（料金の「引用可能ブロック」）。

2026-12-24夜のAI回答実測で、ChatGPTが「体験授業は無料」「授業料は個別に
見積もり」と誤記し、Claudeが旧料金で回答した。一次情報の引用しやすさを
上げるため、次を冪等に追加する（既に同idの節があれば何もしない）。

- /pricing/ 冒頭（最初の summary-box の直前）に、結論先行の確定情報ブロック
  （全プラン公開・個別見積もりではない／体験授業は3,000円で無料ではない／
  無料なのは45分の面談・相談／入塾金なし）と全額の表を置く。
- トップページの継続受講料金セクション（#continuing-plans）の料金表の直前に、
  同趣旨の短い要約を置く。

金額は build.py の PRICING / SINGLE_MENUS（= /pricing/ の正本）と同一。
"""
from pathlib import Path

PUBLIC = Path(__file__).resolve().parent.parent / "public"

PRICING_BLOCK = """
<section id="r463-price-summary"><h2>料金の確定情報（正本はこのページです）</h2>
<p data-cite-type="definition"><strong>結論：</strong>黒田塾の料金は、全プランの金額をこのページで公開しています。個別見積もりではありません（応相談なのはオンライン集団授業と東京都内での対面授業・出講のみ）。体験授業は1時間3,000円で、無料ではありません。無料なのは45分の面談・相談です。入塾金はありません。</p>
<div class="table-scroll"><table class="guide-table" data-cite="黒田塾の料金（2026年12月時点・税込）" data-cite-type="data"><caption>黒田塾の料金一覧（税込）</caption><thead><tr><th scope="col">区分</th><th scope="col">内容</th><th scope="col">料金</th></tr></thead><tbody>
<tr><th scope="row">面談のみ</th><td>面談30分・週1回（月4セット）</td><td>月額20,000円</td></tr>
<tr><th scope="row">授業のみ（週1回）</th><td>授業60分・週1回（月4セット）</td><td>月額40,000円</td></tr>
<tr><th scope="row">面談＋授業（週1回）</th><td>面談30分＋授業60分・週1回（月4セット）</td><td>月額55,000円</td></tr>
<tr><th scope="row">面談＋授業（週2回）</th><td>面談30分＋授業60分・週2回（月4セット）</td><td>月額90,000円</td></tr>
<tr><th scope="row">面談＋授業（週3回）</th><td>面談30分＋授業60分・週3回（月4セット）</td><td>月額120,000円</td></tr>
<tr><th scope="row">体験授業</th><td>オンライン個別授業60分を1回（無料ではありません）</td><td>3,000円</td></tr>
<tr><th scope="row">単発添削</th><td>答案1通を添削して返却</td><td>3,000円</td></tr>
<tr><th scope="row">スポット相談</th><td>オンライン相談60分</td><td>12,000円</td></tr>
<tr><th scope="row">教材のみ</th><td>科目別PDF教材・1科目あたり</td><td>20,000円から</td></tr>
<tr><th scope="row">無料面談・相談</th><td>オンライン45分</td><td>無料</td></tr>
</tbody></table></div>
</section>
"""

TOP_SUMMARY = (
    '<p class="small" id="r463-price-note"><strong>料金の要点：</strong>'
    "全プランの金額を公開しており、個別見積もりではありません。体験授業は1時間3,000円で、"
    "無料ではありません。無料なのは45分の面談・相談で、入塾金はありません。"
    '詳しくは<a href="/pricing/">料金ページ</a>が正本です。</p>\n'
)


def patch_pricing() -> bool:
    path = PUBLIC / "pricing" / "index.html"
    text = path.read_text(encoding="utf-8")
    if 'id="r463-price-summary"' in text:
        return False
    anchor = '<div class="summary-box"><strong>このページの要点</strong>'
    assert anchor in text, "pricing: summary-box anchor not found"
    text = text.replace(anchor, PRICING_BLOCK + anchor, 1)
    path.write_text(text, encoding="utf-8")
    return True


def patch_top() -> bool:
    path = PUBLIC / "index.html"
    text = path.read_text(encoding="utf-8")
    if 'id="r463-price-note"' in text:
        return False
    anchor = '<div class="ks-plan-wrap">'
    assert text.count(anchor) == 1, "top: ks-plan-wrap anchor not unique"
    text = text.replace(anchor, TOP_SUMMARY + anchor, 1)
    path.write_text(text, encoding="utf-8")
    return True


if __name__ == "__main__":
    print("pricing:", "patched" if patch_pricing() else "already present")
    print("top:", "patched" if patch_top() else "already present")
