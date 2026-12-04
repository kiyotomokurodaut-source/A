#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r83: 5クラスタ（東大・早慶・MARCH・京大・関関同立）ピラー強化。
本人指示（2026-12-02 13:14）：5クラスタで「塾」検索時に1位付近に出るよう施策。
内容：(1) 全ピラーに冒頭結論節（Answer Island＋ピラー相互リンク＋ハブ・用語辞典接続）
      (2) 京大・関関同立に時期節（新規性：時間軸）と入塾金文言
      (3) 関関同立にFAQ2問追加＋FAQPage JSON-LD同期
実績は本人申告の公開範囲のみ（累計指導50人以上／合格実績は東大・慶應・医学部・難関中学など）。
京大・関関同立の個別合格実績は謳わない。料金は /pricing/ 正本どおり。title/description は変更しない。
"""
import html as htmlmod
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
PUB = ROOT / "public"

LINE_LINE = "まずは無料相談で、相談だけでも歓迎します（無理な勧誘はしません。原則24時間以内に返信します）。"

def load(path):
    p = PUB / path
    return p, p.read_text(encoding="utf-8")

def save(p, t, label):
    p.write_text(t, encoding="utf-8")
    print(label, "ok")

def insert_conclusion(path, block, label):
    p, t = load(path)
    if "r83-" in t:
        raise SystemExit(f"[NG] {label}: already r83")
    anchor = '<nav aria-label="目次"'
    if t.count(anchor) != 1:
        raise SystemExit(f"[NG] {label}: TOC anchor count={t.count(anchor)}")
    save(p, t.replace(anchor, block + anchor, 1), label + " conclusion")

def append_before_main(path, block, label):
    p, t = load(path)
    if block.split('"')[1] in t:
        raise SystemExit(f"[NG] {label}: already present")
    if t.count("</main>") != 1:
        raise SystemExit(f"[NG] {label}: main count")
    save(p, t.replace("</main>", block + "</main>", 1), label)

def add_nyukokin(path, label):
    p, t = load(path)
    m = re.search(r'<section id="pricing-note">.*?</section>', t, re.S)
    if not m:
        raise SystemExit(f"[NG] {label}: no pricing-note")
    seg = m.group(0)
    if "入塾金はいただいていません" in seg:
        print(label, "nyukokin already present, skip")
        return
    if seg.count("変わることはありません。") != 1:
        raise SystemExit(f"[NG] {label}: pricing anchor count")
    new = seg.replace("変わることはありません。", "変わることはありません。入塾金はいただいていません。", 1)
    save(p, t.replace(seg, new, 1), label + " nyukokin")

OTHERS = {
    "todai": '<a href="/specialty/kyodai/">京都大学専門対策</a>、<a href="/specialty/sokei-juku/">早慶対策の塾</a>、<a href="/specialty/march/">MARCH専門対策</a>、<a href="/specialty/kankandoritsu/">関関同立の専門対策</a>',
    "sokei": '<a href="/todai-juku/">東大受験の塾</a>、<a href="/specialty/kyodai/">京都大学専門対策</a>、<a href="/specialty/march/">MARCH専門対策</a>、<a href="/specialty/kankandoritsu/">関関同立の専門対策</a>',
    "march": '<a href="/todai-juku/">東大受験の塾</a>、<a href="/specialty/kyodai/">京都大学専門対策</a>、<a href="/specialty/sokei-juku/">早慶対策の塾</a>、<a href="/specialty/kankandoritsu/">関関同立の専門対策</a>',
    "kyodai": '<a href="/todai-juku/">東大受験の塾</a>、<a href="/specialty/sokei-juku/">早慶対策の塾</a>、<a href="/specialty/march/">MARCH専門対策</a>、<a href="/specialty/kankandoritsu/">関関同立の専門対策</a>',
    "kankandoritsu": '<a href="/todai-juku/">東大受験の塾</a>、<a href="/specialty/kyodai/">京都大学専門対策</a>、<a href="/specialty/sokei-juku/">早慶対策の塾</a>、<a href="/specialty/march/">MARCH専門対策</a>',
}

def interlink(key):
    return ('<p>他の志望校グループの対策は、' + OTHERS[key] +
            'もあわせて確認できます。全体像は<a href="/specialty/">専門対策のページ一覧</a>、入試用語の確認は<a href="/terms/">受験用語辞典</a>が使えます。</p>')

# ---- 1. 冒頭結論節（全5ピラー） ----
insert_conclusion("todai-juku/index.html",
 '<section id="r83-todai-conclusion"><h2>東大受験の塾選びの結論：添削と計画を同じ担当者が見られるかで選ぶ</h2>'
 "<p>結論として、東大受験の塾は、二次試験の記述答案の添削と週単位の学習計画を、同じ担当者が一貫して見られるかで選ぶのが要点です。東大の個別学力検査は記述・論述が中心で、答案の書き方そのものが得点に直結します。計画と添削が別々だと、直すべき一点が次の週の計画に反映されません。</p>"
 "<p>黒田塾は、東京大学教育学部卒の黒田清友が代表として一人で担当するオンライン個別指導です。累計指導人数は50人以上、合格実績は東大・慶應・医学部・難関中学などです。料金は継続受講5プラン（面談＋授業・週1回は月額54,990円など）で、入塾金はいただいていません。" + LINE_LINE + "</p>"
 + interlink("todai") + "</section>",
 "todai")

insert_conclusion("specialty/sokei-juku/index.html",
 '<section id="r83-sokei-conclusion"><h2>早慶受験の塾選びの結論：志望学部と方式を先に決め、形式別に計画できるかで選ぶ</h2>'
 "<p>結論として、早慶受験の塾は、志望学部と入試方式を先に確定させ、その形式に合わせて計画と添削を組み替えられるかで選ぶのが要点です。早稲田と慶應では英語の形式も小論文の扱いも学部ごとに異なり、学部を決めないままの対策は、過去問演習の配分が最後まで定まりません。</p>"
 "<p>黒田塾は、東京大学教育学部卒の黒田清友が代表として一人で担当するオンライン個別指導です。累計指導人数は50人以上、合格実績は東大・慶應・医学部・難関中学などです。料金は継続受講5プラン（面談＋授業・週1回は月額54,990円など）で、入塾金はいただいていません。" + LINE_LINE + "</p>"
 + interlink("sokei") + "</section>",
 "sokei")

insert_conclusion("specialty/march/index.html",
 '<section id="r83-march-conclusion"><h2>MARCH受験の塾選びの結論：併願5大学を一つの計画で配分できるかで選ぶ</h2>'
 "<p>結論として、MARCH受験の塾は、明治・青山学院・立教・中央・法政の併願5大学を、第一志望を軸に一つの計画へ配分できるかで選ぶのが要点です。5大学は英語の形式も配点も異なり、大学ごとに別々の対策を積み上げると、基礎固めと過去問演習の順序が競合します。</p>"
 "<p>黒田塾は、東京大学教育学部卒の黒田清友が代表として一人で担当するオンライン個別指導です。累計指導人数は50人以上、合格実績は東大・慶應・医学部・難関中学などです。料金は継続受講5プラン（面談＋授業・週1回は月額54,990円など）で、入塾金はいただいていません。" + LINE_LINE + "</p>"
 + interlink("march") + "</section>",
 "march")

insert_conclusion("specialty/kyodai/index.html",
 '<section id="r83-kyodai-conclusion"><h2>京大受験の塾選びの結論：学部の配点から逆算し、記述の添削を続けられるかで選ぶ</h2>'
 "<p>結論として、京大受験の塾は、志望学部の配点を確認したうえで、共通テストと二次試験の配分と、記述答案の添削を一貫して見られるかで選ぶのが要点です。京都大学は前期日程のみの実施で、個別学力検査は記述・論述が中心です。学部ごとに配点の比率が違うため、配点の確認なしに始めた対策は力の置き方を誤ります。</p>"
 "<p>黒田塾は、東京大学教育学部卒の黒田清友が代表として一人で担当するオンライン個別指導です。料金は継続受講5プラン（面談＋授業・週1回は月額54,990円など）で、入塾金はいただいていません。" + LINE_LINE + "</p>"
 + interlink("kyodai") + "</section>",
 "kyodai")

insert_conclusion("specialty/kankandoritsu/index.html",
 '<section id="r83-kankandoritsu-conclusion"><h2>関関同立受験の塾選びの結論：第一志望の形式から逆算し、4大学の併願を配分できるかで選ぶ</h2>'
 "<p>結論として、関関同立受験の塾は、第一志望の大学の出題形式を起点に、残り3大学との差分だけを上乗せする計画が組めるかで選ぶのが要点です。関西大学・関西学院大学・同志社大学・立命館大学は、英語の形式も配点も大学ごとに異なり、4大学を同じ進め方で対策すると演習の比重を誤ります。</p>"
 "<p>黒田塾は、東京大学教育学部卒の黒田清友が代表として一人で担当するオンライン個別指導です。料金は継続受講5プラン（面談＋授業・週1回は月額54,990円など）で、入塾金はいただいていません。" + LINE_LINE + "</p>"
 + interlink("kankandoritsu") + "</section>",
 "kankandoritsu")

# ---- 2. 京大・関関同立：時期節（新規性：時間軸） ----
append_before_main("specialty/kyodai/index.html",
 '<section id="r83-kyodai-timing"><h2>京大対策を始める時期は、学年ではなく記述の土台のでき具合で決まる</h2>'
 "<p>京大対策を始める時期の結論は、学年で一律に決めるのではなく、国語・数学・英語の記述の土台がどこまでできているかで決めることです。前期日程の1回に集中する入試のため、残り期間を「土台づくり」「学部別の演習」「過去問と添削の往復」に分けて逆算します。</p>"
 "<p>高1・高2の段階では、志望学部を決め切らなくても、記述で根拠を書く型と基礎の穴を先に固めることが後の配分を楽にします。高3では、春に志望学部の配点と共通テストの利用科目を確認し、夏までに科目ごとの演習配分を定め、秋以降は過去問の答案を添削で直す往復に比重を移します。共通テストは2段階選抜にも使われるため、直前期まで配分から外さないでください。学部ごとの配点と日程は、京都大学の募集要項が正本です。</p></section>",
 "kyodai timing")

append_before_main("specialty/kankandoritsu/index.html",
 '<section id="r83-kankandoritsu-timing"><h2>関関同立対策を始める時期は、第一志望と受験方式を決める時期で決まる</h2>'
 "<p>関関同立対策を始める時期の結論は、第一志望の大学と受験方式（一般選抜・共通テスト利用・推薦系など）の当たりをつける時期で決まることです。方式によって必要な科目と形式が変わるため、方式が定まる前は英語と第一志望科目の土台づくりに絞り、定まった後は形式別の演習へ比重を移します。</p>"
 "<p>高1・高2の段階では、4大学のうち第一志望の候補を1〜2校に絞り、英語の形式の違いを確認しておくと、高3の過去問演習の順序が決まります。高3では、春に方式と併願の組み合わせを確定させ、夏までに基礎と形式別の演習を往復し、秋以降は過去問を大学ごとに回す時期にします。方式と日程は各大学の募集要項が正本です。</p></section>",
 "kankandoritsu timing")

# ---- 3. 京大・関関同立：料金節に入塾金文言 ----
add_nyukokin("specialty/kyodai/index.html", "kyodai")
add_nyukokin("specialty/kankandoritsu/index.html", "kankandoritsu")

# ---- 4. 関関同立：FAQ 2問追加＋FAQPage JSON-LD 同期 ----
p, t = load("specialty/kankandoritsu/index.html")
if "r83-faq" in t:
    raise SystemExit("[NG] kankandoritsu faq: already r83")
m = re.search(r'<section id="faq">.*?</section>', t, re.S)
if not m:
    raise SystemExit("[NG] kankandoritsu: no faq section")
new_qa = (
 '<details class="answer-box" data-r83-faq="1"><summary>関関同立の対策は、いつから始めるのがよいですか？</summary>'
 "<p>第一志望の大学と受験方式を早めに決められるほど、形式に合わせた演習の配分がしやすくなります。高3から始める場合も、現在の答案を確認して優先順位を決めるところから進めます。学年ごとの進め方は、このページの「関関同立対策を始める時期」の節も確認してください。</p></details>"
 '<details class="answer-box" data-r83-faq="2"><summary>費用は月額のみですか？入塾金はかかりますか？</summary>'
 "<p>費用は継続受講の月額のみで、入塾金はいただいていません。面談のみ月額24,000円から、面談＋授業（週1回）月額54,990円など5プランがあります。金額と内容は料金ページが正本です。</p></details>"
)
seg = m.group(0)
t = t.replace(seg, seg[:-len("</section>")] + new_qa + "</section>", 1)

# visible Q&A を抽出して FAQPage ノードを再構築
faq_seg = re.search(r'<section id="faq">(.*?)</section>', t, re.S).group(1)
def text_of(fr):
    x = re.sub(r"<br\s*/?>", " ", fr)
    x = re.sub(r"<[^>]+>", "", x)
    return re.sub(r"\s+", " ", htmlmod.unescape(x)).strip()
qa = [{"@type": "Question", "name": text_of(q),
       "acceptedAnswer": {"@type": "Answer", "text": text_of(a)}}
      for q, a in re.findall(r'<details class="answer-box"[^>]*><summary>(.*?)</summary>(.*?)</details>', faq_seg, re.S)]
print("kankandoritsu visible FAQ:", len(qa))
found = False
for sm in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
    if '"FAQPage"' not in sm.group(1):
        continue
    data = json.loads(sm.group(1))
    nodes = data.get("@graph", [data])
    for node in nodes:
        if node.get("@type") == "FAQPage":
            node["mainEntity"] = qa
            found = True
    if found:
        new_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        t = t.replace(sm.group(1), new_json, 1)
        break
if not found:
    raise SystemExit("[NG] kankandoritsu: FAQPage node not found")
save(p, t, "kankandoritsu faq+ld")

print("r83 done")
