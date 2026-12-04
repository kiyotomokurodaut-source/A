#!/usr/bin/env python3
"""r82: 東大・京大・早慶・MARCH・関関同立の「〇〇 塾」検索向けに柱ページを強化（冪等）。"""
import json, re, sys
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "public"

def L(s): return len(s)

# ---- 1. タイトル・説明文・H1 ----
T = {
 "specialty/march": ("MARCH対策の塾｜明治・青学・立教・中央・法政の専門個別指導｜黒田塾",
   "MARCH対策の塾なら黒田塾。明治・青山学院・立教・中央・法政の傾向の違いと併願日程を1つの計画で管理し、過去問の添削まで東大卒の代表が直接担当します。オンラインで全国対応、継続受講は月額24,000円〜。",
   "MARCH対策の個別指導塾。"),
 "specialty/sokei-juku": ("早慶対策の塾｜早稲田・慶應専門のオンライン個別指導｜黒田塾",
   "早慶対策の塾なら黒田塾。早稲田・慶應の学部と方式ごとに異なる試験に合わせ、英語と小論文・論述の答案添削まで東大教育学部卒の代表が直接担当します。オンラインで全国対応、継続受講は月額24,000円〜。",
   "早慶対策の個別指導塾。"),
 "specialty/kyodai": ("京大対策の塾｜京都大学専門のオンライン個別指導｜黒田塾",
   "京大対策の塾なら黒田塾。前期日程のみ・記述中心の京都大学の二次試験に合わせ、学部別の配点確認から答案添削まで東大教育学部卒の代表が直接担当します。オンラインで全国対応、継続受講は月額24,000円〜。",
   "京大対策の個別指導塾。"),
 "specialty/kankandoritsu": ("関関同立対策の塾｜関大・関学・同志社・立命館の個別指導｜黒田塾",
   "関関同立対策の塾なら黒田塾。関西大学・関西学院大学・同志社大学・立命館大学の形式の違いに合わせ、計画と過去問の添削を東大卒の代表が直接担当します。オンラインで全国から受講でき、継続受講は月額24,000円〜。",
   "関関同立対策の個別指導塾。"),
 "specialty/keio": ("慶應対策の塾｜小論文と英語を学部別に仕上げる個別指導｜黒田塾", None, "慶應対策の個別指導塾。"),
 "specialty/waseda": ("早稲田対策の塾｜学部別の出題傾向に合わせる個別指導｜黒田塾", None, "早稲田対策の個別指導塾。"),
}

def retitle(rel, new_t, new_d, new_h1):
    f = P / rel / "index.html"; s = f.read_text()
    old_t = re.search(r"<title>(.*?)</title>", s).group(1)
    ch = False
    if old_t != new_t:
        assert 12 <= L(new_t) <= 40, (rel, L(new_t))
        s = s.replace(old_t, new_t)
        ob, nb = old_t.replace("｜黒田塾", ""), new_t.replace("｜黒田塾", "")
        s = s.replace(ob, nb); ch = True
    if new_d:
        old_d = re.search(r'<meta content="([^"]*)" name="description"', s).group(1)
        if old_d != new_d:
            assert 60 <= L(new_d) <= 130, (rel, L(new_d))
            s = s.replace(old_d, new_d); ch = True
    m = re.search(r"<h1>(.*?)</h1>", s, re.S)
    h1 = m.group(1)
    if new_h1 and not h1.startswith(new_h1):
        if "<br/>" in h1:
            rest = h1.split("<br/>", 1)[1]
        else:  # 早慶: 一文のH1
            rest = h1.replace("早慶対策は、", "").rstrip("。") + "。"
        s = s[:m.start(1)] + new_h1 + "<br/>" + rest + s[m.end(1):]; ch = True
    if ch: f.write_text(s); print("retitled", rel)
    else: print("skip (already)", rel)

for k, (t, d, h) in T.items(): retitle(k, t, d, h)

# ---- 2. 大学群別の塾ハブ ----
G = [
 ("/todai-juku/", "東大対策の塾", "東大卒の代表が、過去問の添削と週ごとの計画を同じ担当で見ます。"),
 ("/specialty/kyodai/", "京大対策の塾", "前期日程のみ・記述中心の二次試験に合わせ、学部別の配点から設計します。"),
 ("/specialty/sokei-juku/", "早慶対策の塾", "早稲田と慶應の、学部・方式ごとの違いを分けて計画します。"),
 ("/specialty/march/", "MARCH対策の塾", "明治・青学・立教・中央・法政の併願を、1つの計画で管理します。"),
 ("/specialty/kankandoritsu/", "関関同立対策の塾", "関大・関学・同志社・立命館の形式の違いから逆算します。"),
]
FOOT = '<p>いずれもオンラインで全国から受講できます。30分の無料相談のほか、体験授業（1時間3,000円）も受けられます。料金の詳細は<a href="/pricing/">料金ページ</a>で確認できます。</p>'

def hub(current=None):
    items = []
    for href, name, desc in G:
        if href == current:
            items.append(f'<li><strong aria-current="page">{name}</strong>（このページ）：{desc}</li>')
        else:
            items.append(f'<li><a href="{href}">{name}</a>：{desc}</li>')
    return ('<section id="r82-group-juku"><h2>大学群別の対策塾（東大・京大・早慶・MARCH・関関同立）</h2>'
            '<p>黒田塾は、志望する大学群ごとに出題形式に合わせた対策ページを用意しています。どのページも、東京大学教育学部卒の代表・黒田清友が最初から最後まで担当します。</p>'
            f'<ul class="r31-cluster-list">{"".join(items)}</ul>{FOOT}</section>')

def insert(rel, html, anchor_before=None):
    f = P / rel / "index.html" if rel else P / "index.html"
    s = f.read_text()
    if 'id="r82-group-juku"' in s: print("skip (already) hub", rel or "/"); return
    if anchor_before and anchor_before in s:
        i = s.find(anchor_before)
    elif '<p class="editor-note">' in s:
        i = s.find('<p class="editor-note">')
    else:
        i = s.find("</main>")
    assert i > 0, rel
    f.write_text(s[:i] + html + s[i:]); print("hub", rel or "/")

home = ('<section class="section wrap" id="r82-group-juku"><div class="split-heading"><div><p class="eyebrow">UNIVERSITY</p>'
        '<h2>大学群別の対策塾。<br>東大・京大・早慶・MARCH・関関同立。</h2></div><a class="text-link" href="/specialty/">専門対策をすべて見る →</a></div>'
        '<nav class="guide-links" aria-label="大学群別の対策塾">'
        + "".join(f'<a href="{h}"><span>{n.replace("対策の塾","")}</span>{n}（オンライン個別指導）<span aria-hidden="true">↗</span></a>' for h, n, _ in G)
        + '</nav></section>')
insert("", home, '<section class="section wrap" id="learning-resources">')

pillar = {"todai-juku": "/todai-juku/", "specialty/kyodai": "/specialty/kyodai/", "specialty/sokei-juku": "/specialty/sokei-juku/",
          "specialty/march": "/specialty/march/", "specialty/kankandoritsu": "/specialty/kankandoritsu/"}
for rel, cur in pillar.items(): insert(rel, hub(cur))
others = ["university-exam", "juku", "specialty", "about", "specialty/waseda", "specialty/keio",
          "specialty/meiji", "specialty/aoyama-gakuin", "specialty/rikkyo", "specialty/chuo", "specialty/hosei",
          "specialty/kansai", "specialty/kwansei-gakuin", "specialty/doshisha", "specialty/ritsumeikan",
          "specialty/kyoto", "specialty/osaka", "specialty/kobe", "specialty/todai-bunkei", "specialty/todai-rikei",
          "study-guides/todai-juku-choosing"]
for rel in others:
    if (P / rel / "index.html").exists(): insert(rel, hub())
    else: print("missing", rel)

# ---- 3. 京大・関関同立に「塾の選び方」節とFAQ ----
SEC = {
 "specialty/kyodai": '<section id="r82-kyodai-erabikata"><h2>京大対策の塾は、記述答案の添削と学部別の配点設計を同じ担当が見られるかで選ぶ</h2>'
   '<p>京大対策で塾を選ぶ結論は、記述答案の添削を継続して受けられ、学部ごとの共通テストと個別学力検査の配分、併願校までを1つの計画で見られるかです。京都大学の一般選抜は前期日程のみで、国語・数学・英語の個別学力検査は記述式のため、答案のどこで点を落としているかを毎週確かめられないと、同じ失点を繰り返しやすいからです。</p>'
   '<p>比較の観点は、①担当が変わらず答案と計画を一貫して見られるか、②学部別の配点（共通テストと二次の比率）に合わせて時間配分を変えられるか、③大阪大学・神戸大学・関関同立などの併願まで同じ計画に入るか、の3点です。他塾の料金や合格実績の数値は、各塾の公式案内で確認してください。</p>'
   '<p>黒田塾は代表1人が最初から最後まで担当し、オンラインで全国から受講できます。継続受講は面談のみ月額24,000円からです。大学二次レベルの理科は指導対象外のため、理系学部では国語・数学・英語の記述と計画の管理を分担します。併願校の対策は<a href="/specialty/osaka/">大阪大学</a>、<a href="/specialty/kobe/">神戸大学</a>、<a href="/specialty/kankandoritsu/">関関同立</a>の各ページ、記述の直し方は<a href="/specialty/nijishiken/">二次試験・記述専門対策</a>で確認できます。</p></section>',
 "specialty/kankandoritsu": '<section id="r82-kankandoritsu-erabikata"><h2>関関同立対策の塾は、4大学の形式の違いを1つの計画で見られるかで選ぶ</h2>'
   '<p>関関同立対策で塾を選ぶ結論は、第一志望の大学の形式に合わせた演習と、併願する大学の形式の差分までを、同じ担当が1つの計画で管理できるかです。関西大学・関西学院大学・同志社大学・立命館大学は、英語の出題形式や国語・社会の扱いが大学ごとに異なり、4大学を同じ勉強で回すと、どの形式にも中途半端にしか慣れないためです。</p>'
   '<p>比較の観点は、①担当が変わらず併願全体の計画を一貫して見られるか、②過去問の添削で大学ごとの形式に合わせた直し方まで示されるか、③一般選抜と共通テスト利用・併用方式の比重を早い段階で決められるか、の3点です。他塾の料金や合格実績の数値は、各塾の公式案内で確認してください。</p>'
   '<p>黒田塾は代表1人が最初から最後まで担当し、オンラインで関西以外からも受講できます。継続受講は面談のみ月額24,000円からです。大学別の対策は<a href="/specialty/kansai/">関西大学</a>、<a href="/specialty/kwansei-gakuin/">関西学院大学</a>、<a href="/specialty/doshisha/">同志社大学</a>、<a href="/specialty/ritsumeikan/">立命館大学</a>の各ページ、関東の私大との併願は<a href="/specialty/march/">MARCH対策の塾</a>のページで確認できます。</p></section>',
}
for rel, html in SEC.items():
    f = P / rel / "index.html"; s = f.read_text()
    sid = re.search(r'id="([^"]+)"', html).group(1)
    if f'id="{sid}"' in s: print("skip (already) sec", rel); continue
    i = s.find('<section id="faq">'); assert i > 0, rel
    s = s[:i] + html + s[i:]; f.write_text(s); print("sec", rel)

# 関関同立FAQ追加（表示とJSON-LD）
f = P / "specialty/kankandoritsu/index.html"; s = f.read_text()
Q = "関関同立対策の塾は、どう選べばいいですか？"
A = "第一志望の形式に合わせた演習と併願校の形式の差分を、同じ担当が1つの計画で管理できるかで判断してください。具体的には、担当が変わらず併願全体を見られるか、過去問の添削で大学ごとの直し方まで示されるか、一般選抜と共通テスト利用・併用方式の比重を早く決められるか、の3点です。"
if Q not in s:
    i = s.find('<section id="faq">'); j = s.find("</section>", i)
    s = s[:j] + f'<details class="answer-box"><summary>{Q}</summary><p>{A}</p></details>' + s[j:]
    k = s.find('"@type":"FAQPage"'); assert k > 0
    me = s.find('"mainEntity":[', k) + len('"mainEntity":[')
    q = json.dumps({"@type": "Question", "name": Q, "acceptedAnswer": {"@type": "Answer", "text": A}}, ensure_ascii=False, separators=(",", ":"))
    s = s[:me] + q + "," + s[me:]
    f.write_text(s); print("faq kankandoritsu")
else: print("skip (already) faq")

# ---- 4. トップの「大学受験の対策塾を探す」に京大・関関同立を追加 ----
f = P / "index.html"; s = f.read_text()
a = '<a class="text-link" href="/specialty/march/">MARCH対策塾 →</a>'
if '>京大対策塾 →</a>' not in s and a in s:
    s = s.replace(a, a + '<a class="text-link" href="/specialty/kyodai/">京大対策塾 →</a><a class="text-link" href="/specialty/kankandoritsu/">関関同立対策塾 →</a>', 1)
    s = s.replace('志望校別の専門対策（東大文系・早稲田・慶應・MARCH）', '志望校別の専門対策（東大・京大・早慶・MARCH・関関同立）')
    f.write_text(s); print("home find-by-goal")
else: print("skip (already) home find-by-goal")
