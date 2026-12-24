#!/usr/bin/env python3
"""r465 (overnight 2026-12-25 cycle 1): 旧帝大分析の拡充＋共通テスト→旧帝大科目リンク＋北大FAQ矛盾修正。冪等。

案1: 東大・名大に r461式「入試分析：合格最低点の見方（2026年度）」を新設、東北大に「合格最低点は公式未公表」の明記節を新設。
  数値は ~/workspace/seo-sprint/data/anaba-dataset.csv の公式行のみを使う。
案2: 共通テスト科目ガイド4本から旧帝大科目ページへの文脈リンク節を新設。
案3: 北大FAQの旧回答（最低点を扱っていない）を分析節の実数に沿った回答へ差し替え（可視＋JSON-LD）。
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

TODAI = """
<section id="r465-analysis-todai"><h2>東京大学の入試分析：合格最低点の見方（2026年度）</h2>
<p>東京大学は、科類ごとの合格者最低点を公式に公表しています（東京大学公式「令和9年度入学者募集要項」別紙）。最低点は共通テスト換算110点と二次試験440点を合わせた550点満点の総点で、2026年度は理科三類の62.9%が最も高く、理科一類の55.2%が最も低いという並びでした。</p>
<div class="table-scroll"><table class="guide-table"><caption>東京大学 一般選抜・前期日程の合格最低点（2026年度・公式公表値）</caption><thead><tr><th>科類</th><th>満点</th><th>合格最低点</th><th>最低点率</th><th>志願者</th><th>合格者</th></tr></thead><tbody>
<tr><td>文科一類</td><td>550</td><td>325.01</td><td>59.1%</td><td>1,229</td><td>403</td></tr>
<tr><td>文科二類</td><td>550</td><td>330.47</td><td>60.1%</td><td>996</td><td>355</td></tr>
<tr><td>文科三類</td><td>550</td><td>316.32</td><td>57.5%</td><td>1,281</td><td>470</td></tr>
<tr><td>理科一類</td><td>550</td><td>303.39</td><td>55.2%</td><td>2,736</td><td>1,121</td></tr>
<tr><td>理科二類</td><td>550</td><td>305</td><td>55.5%</td><td>1,710</td><td>542</td></tr>
<tr><td>理科三類</td><td>550</td><td>346.09</td><td>62.9%</td><td>377</td><td>99</td></tr>
</tbody></table></div>
<h3>読み方：文系は二類が最も高く、理系は三類だけが6割を超える</h3>
<p>文系3科類は57.5%〜60.1%の範囲に収まり、科類のあいだの差は最大でも2.6ポイントです。科類選びを最低点の低さで決めるほどの差ではないため、進みたい学部の系統で選ぶのが先です。理系は一類・二類が55%台なのに対して三類（医学部）だけが62.9%と離れています。いずれの科類も、総点のうち二次試験が440点（8割）を占めるため、共通テストの得点を110点に換算した残りを、二次で何点取るかという形で目標を置いてください。</p>
<h3>対策の優先順位</h3>
<div class="table-scroll"><table class="guide-table"><thead><tr><th>順番</th><th>決めること</th></tr></thead><tbody>
<tr><td>1</td><td>志望科類の最低点率を確認し、目標の総点を550点満点で置く（最低点ではなく、その少し上を目安にする）</td></tr>
<tr><td>2</td><td>共通テスト換算110点の見込みを先に固定し、残りを二次の4教科に配分する</td></tr>
<tr><td>3</td><td>配分の大きい二次（440点）の過去問得点を科目別に測り、最も伸びる科目から順に埋める</td></tr>
</tbody></table></div>
""" + CTA.format(lead="科類ごとの目標点の置き方や、共通テストと二次の配分で迷っている東大志望の方へ。大手より、親身に寄り添う個人塾として、代表が直接答案と計画を見ます。") + """
<p><small>出典：<a href="https://www.u-tokyo.ac.jp/content/400303085.pdf">東京大学公式「令和9年度入学者募集要項」別紙3・別紙4</a>。最低点率は最低点÷満点の計算値です。配点・日程は年度で変わるため、出願年度の募集要項で必ず確認してください。</small></p>
</section>
"""

NAGOYA = """
<section id="r465-analysis-nagoya"><h2>名古屋大学の入試分析：合格最低点の見方（2026年度）</h2>
<p>名古屋大学は、学部の合格者の最高点・最低点・平均点を公式に公表しています。ここでは、数値を確認できた文学部と医学部医学科の前期日程を並べます。同じ大学でも満点も最低点率も学部で大きく違うため、「名大の最低点」を一つの数字では語れません。</p>
<div class="table-scroll"><table class="guide-table"><caption>名古屋大学 一般選抜・前期日程の合格最低点（2026年度・公式公表値）</caption><thead><tr><th>学部</th><th>満点</th><th>合格最低点</th><th>最低点率</th><th>志願者</th><th>合格者</th></tr></thead><tbody>
<tr><td>文学部</td><td>2,150</td><td>1,450.8</td><td>67.5%</td><td>230</td><td>115</td></tr>
<tr><td>医学部 医学科</td><td>2,750</td><td>2,058</td><td>74.8%</td><td>254</td><td>96</td></tr>
</tbody></table></div>
<h3>読み方：文学部は総点の約3分の2、医学科は約4分の3</h3>
<p>文学部の最低点率は67.5%で、総点は共通テスト900点と個別試験1,250点の合計です。文系の学部としては高い水準ですが、個別試験の配分が大きいため、共通テストの失点を二次で取り返す設計が成り立ちます。医学科は74.8%と7.3ポイント高く、必要な完成度が一段違います。なお医学科の最低点は、大学の公式注記のとおり一般枠・地域枠すべての前期合格者に基づく値で、志願者・合格者も両枠の合算です。この表に無い学部の最低点は、公式の合格者得点一覧で学部ごとに確認してください。</p>
<h3>対策の優先順位</h3>
<div class="table-scroll"><table class="guide-table"><thead><tr><th>順番</th><th>決めること</th></tr></thead><tbody>
<tr><td>1</td><td>志望学部の最低点率と満点を確認し、目標の総点を置く</td></tr>
<tr><td>2</td><td>学部の配点表で、共通テストと個別試験に目標点を分ける（文学部は個別1,250点の比重が大きい）</td></tr>
<tr><td>3</td><td>二次の記述答案の得点を科目別に測り、配点の大きい科目から順に埋める</td></tr>
</tbody></table></div>
""" + CTA.format(lead="志望学部の目標点の置き方や、共通テストと個別試験の配分で迷っている名大志望の方へ。大手より、親身に寄り添う個人塾として、代表が直接答案と計画を見ます。") + """
<p><small>出典：名古屋大学公式「令和8年度入学試験 合格最高・最低点及び合格者の平均点一覧」および令和9年度学校推薦型選抜学生募集要項の付録（令和8年度結果）。最低点率は最低点÷満点の計算値です。配点・日程は年度で変わるため、出願年度の募集要項で必ず確認してください。</small></p>
</section>
"""

TOHOKU = """
<section id="r465-analysis-tohoku"><h2>東北大学の入試分析：合格最低点は公式に公表されていません</h2>
<p>東北大学は、一般選抜の合格最低点を公式には公表していません。そのため、このページでも合格最低点の表は作りません。予備校や攻略サイトに載る「東北大の最低点」は、大学の公式値ではない転載や推計が混ざるため、目標点の根拠には使わないでください。</p>
<h3>最低点が無いときの目標点の置き方</h3>
<div class="table-scroll"><table class="guide-table"><thead><tr><th>順番</th><th>決めること</th></tr></thead><tbody>
<tr><td>1</td><td>志望学部の配点表（このページの一般選抜の構造）で、共通テストと二次の比率を先に確認する</td></tr>
<tr><td>2</td><td>過去問を本番の時間で解き、科目別の得点を配点に換算して「今の総点」を出す</td></tr>
<tr><td>3</td><td>模試の判定は学部・学科ごとの志望者内での位置として読み、総点の不足分を配点の大きい科目から埋める順番を決める</td></tr>
</tbody></table></div>
<p>最低点という一つの数字が無いぶん、東北大では「配点×自分の過去問得点」の精度がそのまま計画の精度になります。数字を外部の推計で埋めず、要項の配点と自分の答案で判断するのが、公表が無い大学への正しい向き合い方です。</p>
""" + CTA.format(lead="目標点の置き方や、配点と過去問得点の並べ方で迷っている東北大志望の方へ。大手より、親身に寄り添う個人塾として、代表が直接答案と計画を見ます。") + """
<p><small>確認先：<a href="https://admissions.tohoku.ac.jp/ja/materials/admission_requirement/">東北大学公式 入学者選抜要項</a>。配点・日程は年度で変わるため、出願年度の募集要項で必ず確認してください。</small></p>
</section>
"""

def insert(slug, sec_id, html, anchor):
    p = PUB / "specialty" / slug / "index.html"
    s = p.read_text(encoding="utf-8")
    if sec_id in s:
        print(f"{slug}: already present, skip")
        return 0
    assert anchor in s, f"{slug}: anchor not found: {anchor}"
    s = s.replace(anchor, html.lstrip("\n") + anchor, 1)
    p.write_text(s, encoding="utf-8")
    print(f"{slug}: inserted {sec_id}")
    return 1

def hokudai_faq():
    p = PUB / "specialty" / "hokudai" / "index.html"
    s = p.read_text(encoding="utf-8")
    old = ("このページでは合格最低点・得点率・ボーダーを扱っていません。年度や募集単位で変わる数値で、過去の1つの数字を目標にすると、科目の優先順位を誤るためです。"
           "判断に使うのは、要項に載っている配点と、自分が過去問で取った科目別の得点です。配点表と答案を並べれば、どの科目を何点上げるかを決められます。")
    new = ("2026年度の合格最低点は北海道大学が公式に公表しており、このページの入試分析の表に載せています。前期日程では文学部が566.45点（765点満点・74.0%）、"
           "医学部医学科が684.25点（840点満点・81.5%）、医学部保健学科の5専攻が60.3〜63.1%です。表に無い募集単位（総合入試など）は公表範囲外のため扱っていません。"
           "最低点は年度や募集単位で変わるため、目標は最低点そのものではなく合格者平均点を目安に置き、要項の配点と過去問の科目別得点で優先順位を決めてください。")
    n = s.count(old)
    if n == 0:
        print("hokudai faq: old text not found (already fixed?)")
        return 0
    s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")
    print(f"hokudai faq: replaced {n} occurrences")
    return 1

LINKS = {
    "study-guides/kyotsu-eigo/index.html": ("共通テストの英語から、旧帝大の二次英語へ",
        [("/specialty/kyutei-eigo/", "旧帝大の英語対策｜共通テストの先にある記述・要約の型",
          "旧帝大を目指す場合は、共通テストの英語で時間内に読み切る力に加えて、二次の記述・要約で答案を作る力が要ります。")]),
    "study-guides/kyotsu-kokugo/index.html": ("共通テストの国語から、旧帝大の二次国語・小論文へ",
        [("/specialty/kyutei-kokugo/", "旧帝大の国語対策｜共通テストの速読から記述へ",
          "旧帝大の二次国語は、共通テストの選択式とは別に、本文の根拠を文章で示す記述が中心になります。"),
         ("/specialty/kyutei-shoronbun/", "旧帝大の小論文対策｜後期日程と推薦の受け皿",
          "北大の文系後期など、旧帝大には小論文だけで決まる日程もあります。共通テスト後の切り替え先として先に型を知っておくと判断が速くなります。")]),
    "study-guides/kyotsu-math-1a/index.html": ("共通テストの数学ⅠAから、旧帝大の二次数学へ",
        [("/specialty/kyutei-sugaku/", "旧帝大の数学対策｜共通テストの計算力から記述の答案へ",
          "旧帝大の二次数学は、共通テストの短時間処理とは違い、答案の書き方そのものが得点になります。")]),
    "study-guides/kyotsu-math-2bc/index.html": ("共通テストの数学ⅡBCから、旧帝大の二次数学へ",
        [("/specialty/kyutei-sugaku/", "旧帝大の数学対策｜選択単元の決め方と記述の型",
          "ⅡBCの選択単元（統計・ベクトル・複素数など）の決め方は、二次の出題範囲と合わせて考えると無駄が減ります。")]),
}
MARK = "r465-links"
CTA2 = ('<p>科目ごとの進め方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。原則24時間以内に返信します。'
        '<a href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">無料相談を申し込む（公式LINE）</a></p>')

def links():
    changed = 0; total = 0
    for rel, (title, items) in LINKS.items():
        p = PUB / rel
        html = p.read_text(encoding="utf-8")
        if MARK in html:
            print(f"skip (already r465): {rel}"); continue
        lis = []
        for url, anchor, lead in items:
            if url in html: continue
            lis.append(f'<li>{lead}<a href="{url}">{anchor}</a></li>')
        if not lis:
            print(f"skip (all linked): {rel}"); continue
        section = f'<!-- {MARK}:start --><section id="{MARK}"><h2>{title}</h2><ul>{"".join(lis)}</ul>{CTA2}</section><!-- {MARK}:end -->'
        assert "</main>" in html, rel
        html = html.replace("</main>", section + "</main>", 1)
        p.write_text(html, encoding="utf-8")
        changed += 1; total += len(lis)
        print(f"updated: {rel} (+{len(lis)} links)")
    print(f"links: changed files {changed}, links {total}")
    return changed

if __name__ == "__main__":
    n = 0
    n += insert("todai", "r465-analysis-todai", TODAI, '<section id="faq">')
    n += insert("nagoya", "r465-analysis-nagoya", NAGOYA, '<section id="pricing-note">')
    n += insert("tohoku", "r465-analysis-tohoku", TOHOKU, '<section id="pricing-note">')
    n += hokudai_faq()
    links()
    print(f"analysis/faq pages changed: {n}")
