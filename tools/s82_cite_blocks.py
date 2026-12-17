#!/usr/bin/env python3
"""s82: /online-juku/ 配下4ページに引用ブロックの種別マーカーを実装する。

手順書 v2.0 P6-01 は data-cite="definition|data|procedure|comparison|claim" の
5種別を要求するが、当サイトでは第80弾以来 data-cite は「出典＋時点」の
ラベルとして公開運用されている（tools/s80_pillars.py）。既存の出典ラベルを
壊さないため、種別は data-cite-type 属性で併記する（cite_lint は両対応）。

新規の数値は作らない。ハブに追加する料金表は MARCH ピラーの公開済み
料金表（/pricing/ 正本と同一）をそのまま複製し、比較表・手順リストは
ハブ自身の既存 prose（要点・選び方5基準）を構造化したもの。
"""
import re, pathlib, sys

PUB = pathlib.Path(__file__).resolve().parent.parent / "public"

def sub_once(s, old, new, label):
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"NG {label}: 置換対象が {n} 件（1件のはず）")
    return s.replace(old, new)

def add_type_to_table_before_caption(s, caption, typ, label):
    i = s.find(f"<caption>{caption}")
    if i < 0:
        raise SystemExit(f"NG {label}: caption が見つからない")
    j = s.rfind("<table", 0, i)
    k = s.find(">", j)
    tag = s[j:k]
    if "data-cite-type" in tag:
        raise SystemExit(f"NG {label}: 既に種別あり")
    return s[:k] + f' data-cite-type="{typ}"' + s[k:]

def add_type_to_table_with_cite(s, cite_value, typ, label):
    old = f'data-cite="{cite_value}">'
    return sub_once(s, old, f'data-cite="{cite_value}" data-cite-type="{typ}">', label)

def add_type_after_h2_ol(s, h2_text, typ, label):
    i = s.find(h2_text)
    if i < 0:
        raise SystemExit(f"NG {label}: H2 が見つからない")
    j = s.find("<ol>", i)
    if j < 0:
        raise SystemExit(f"NG {label}: ol が見つからない")
    return s[:j] + f'<ol data-cite-type="{typ}">' + s[j + len("<ol>"):]

# ---------------- ピラー共通 ----------------
PILLARS = {
    "todai": dict(
        def_text="オンライン塾で東大を目指すなら",
        data_cite="東大文系数学50年の出題データ（1977〜2026年・200問・主分野で集計・2026年12月時点）",
        comp_caption="東大対策の形態ごとの違い（一般的な形態の説明で、特定の塾・指導者の評価ではありません）",
        claim_old='<p class="s58-island">1977〜2026年の文系数学200問を',
        claim_new='<p class="s58-island" data-cite-type="claim">1977〜2026年の文系数学200問を',
    ),
    "sokei": dict(
        def_text="オンライン塾で早慶を目指すなら",
        data_cite="黒田塾の公開料金（2026年12月時点・税込・月4セット）",
        comp_caption="塾を選ぶ5つの比較基準（早慶）",
        claim_old='<p class="fine-print">このページの数値（配点・募集人員・日程・料金）は',
        claim_new='<p class="fine-print" data-cite-type="claim">このページの数値（配点・募集人員・日程・料金）は',
    ),
    "march": dict(
        def_text="オンライン塾でMARCHを目指すなら",
        data_cite="各大学の学生募集要項（2027年度・2026年12月時点）",
        comp_caption="塾を選ぶ5つの比較基準（MARCH）",
        claim_old='<p class="fine-print">このページの数値（配点・募集人員・日程・料金）は',
        claim_new='<p class="fine-print" data-cite-type="claim">このページの数値（配点・募集人員・日程・料金）は',
    ),
}

for slug, cfg in PILLARS.items():
    p = PUB / "online-juku" / slug / "index.html"
    s = p.read_text(encoding="utf-8")
    s = sub_once(s, f'<p class="s58-island">{cfg["def_text"]}',
                 f'<p class="s58-island" data-cite-type="definition">{cfg["def_text"]}',
                 f"{slug} definition")
    s = add_type_after_h2_ol(s, "とは、どういうことか</h2>", "procedure", f"{slug} procedure")
    s = add_type_to_table_with_cite(s, cfg["data_cite"], "data", f"{slug} data")
    s = add_type_to_table_before_caption(s, cfg["comp_caption"], "comparison", f"{slug} comparison")
    s = sub_once(s, cfg["claim_old"], cfg["claim_new"], f"{slug} claim")
    p.write_text(s, encoding="utf-8")
    print(f"OK pillar {slug}")

# ---------------- ハブ ----------------
hub = PUB / "online-juku" / "index.html"
s = hub.read_text(encoding="utf-8")
march = (PUB / "online-juku" / "march" / "index.html").read_text(encoding="utf-8")

# definition: 冒頭の intro
s = sub_once(s, '<p class="intro">黒田塾は',
             '<p class="intro" data-cite-type="definition">黒田塾は', "hub definition")

# claim: 要点の料金li（断定＋料金ページへの出典リンクを付す）
s = sub_once(s, "<li>料金は志望校で変わりません。",
             '<li data-cite-type="claim">料金は志望校で変わりません。', "hub claim li")
s = sub_once(s, "志望校によって料金が変わることはありません。</li>",
             '志望校によって料金が変わることはありません（<a href="/pricing/">料金ページ</a>）。</li>',
             "hub claim link")

# comparison: 大学群別の比較表（要点の既存文を表に構造化）を #groups の末尾に追加
comp_table = (
    '<div class="table-scroll"><table class="guide-table" '
    'data-cite="黒田塾の整理（2026年12月時点）" data-cite-type="comparison">'
    "<caption>大学群ごとに対策の中心は違う</caption>"
    '<thead><tr><th scope="col">大学群</th><th scope="col">対策の中心</th><th scope="col">対策ページ</th></tr></thead>'
    "<tbody>"
    '<tr><td>東大</td><td>記述答案の添削</td><td><a href="/online-juku/todai/">オンライン塾 東大</a></td></tr>'
    '<tr><td>早慶</td><td>学部ごとの形式対応</td><td><a href="/online-juku/sokei/">オンライン塾 早慶</a></td></tr>'
    '<tr><td>MARCH</td><td>方式の確定</td><td><a href="/online-juku/march/">オンライン塾 MARCH</a></td></tr>'
    "</tbody></table></div>"
)
anchor = '<p>MARCHは5大学で方式が大きく違います。大学ごとに頼む範囲を決め直す進め方を整理しています。合格実績には明治大学・法政大学などがあります。</p></section>'
s = sub_once(s, anchor,
             '<p>MARCHは5大学で方式が大きく違います。大学ごとに頼む範囲を決め直す進め方を整理しています。合格実績には明治大学・法政大学などがあります。</p>'
             + comp_table + "</section>", "hub comparison")

# procedure + data: #erabikata の prose を、手順リスト（既存の5基準）と
# 料金表（MARCHピラーの公開済み表を複製）に構造化する
m = re.search(r'<div class="table-scroll"><table class="guide-table" data-cite="黒田塾の公開料金.*?</table></div>',
              march, re.S)
if not m:
    raise SystemExit("NG hub data: MARCHピラーの料金表が見つからない")
price_table = m.group(0).replace('data-cite="黒田塾の公開料金（2026年12月時点・税込・月4セット）"',
                                 'data-cite="黒田塾の公開料金（2026年12月時点・税込・月4セット）" data-cite-type="data"')
old_p = ('<p>大学群が決まったら、次は塾の選び方です。担当が固定か、週次計画を一人ひとりに作るか、'
         '添削と面談があるか、料金が公開されているか、解約と振替の条件が文章で確認できるか。'
         'この5つの基準と黒田塾の料金は、<a href="/online-tutoring/">オンライン塾の選び方と料金</a>のページと'
         '<a href="/pricing/">料金ページ</a>で整理しています。形態ごとの違いから比べたい場合は'
         '<a href="/hikaku/erabikata-daigaku/">大学受験の塾の選び方</a>をご覧ください。</p>')
new_p = ('<p>大学群が決まったら、次は塾の選び方です。見る点は5つあります。</p>'
         '<ol data-cite-type="procedure"><li>担当が固定か</li><li>週次計画を一人ひとりに作るか</li>'
         '<li>添削と面談があるか</li><li>料金が公開されているか</li>'
         '<li>解約と振替の条件が文章で確認できるか</li></ol>'
         + price_table +
         '<p>この5つの基準と黒田塾の料金は、<a href="/online-tutoring/">オンライン塾の選び方と料金</a>のページと'
         '<a href="/pricing/">料金ページ</a>で整理しています。形態ごとの違いから比べたい場合は'
         '<a href="/hikaku/erabikata-daigaku/">大学受験の塾の選び方</a>をご覧ください。</p>')
s = sub_once(s, old_p, new_p, "hub procedure+data")
hub.write_text(s, encoding="utf-8")
print("OK hub")
