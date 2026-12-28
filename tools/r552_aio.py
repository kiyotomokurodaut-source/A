#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r552: AIO受けページ強化（短結論の先行追加3ページ）＋大学群×バリエーション総点検の続き
（MARCH・早慶＝学費、東大＝独学、一橋・東京科学大＝おすすめ/独学の欠けをハブ節追加で補完）。冪等。

AIO対象（指名なし・比較系クエリの受けページで、初H2直後の結論が弱い/無いページ）:
- /online-juku/hikaku/（「個別指導塾 比較」受け）: 短結論53字
- /study-guides/kobetsu-vs-shudan/（「個別指導 集団 違い」受け）: 短結論55字
- /study-guides/todai-juku-choosing/（「東大受験 塾 おすすめ」受け）: 短結論57字
r548・r551でtitle/descriptionを変更した22ページには触れていない。
学費は金額を書かず各大学公式が正本とする一般論のみ。塾料金は /pricing/ 正本どおり。
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUB = ROOT / "public"
TODAY = "2026-12-27"
TODAY_JA = "2026年12月27日"


def load(rel):
    p = PUB / rel
    return p, p.read_text(encoding="utf-8")


def save(p, text):
    p.write_text(text, encoding="utf-8")


def bump_dates(html):
    html = re.sub(r'"dateModified":\s*"\d{4}-\d{2}-\d{2}"',
                  f'"dateModified":"{TODAY}"', html)
    html = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified")',
                  rf"\g<1>{TODAY}\g<2>", html)
    html = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" property="article:modified_time")',
                  rf"\g<1>{TODAY}\g<2>", html)
    html = re.sub(r'更新日：<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                  f'更新日：<time datetime="{TODAY}">{TODAY_JA}</time>', html)
    return html


changed = []

# ================= AIO: 短結論の先行追加 =================
AIO = [
    ("online-juku/hikaku/index.html",
     "オンライン塾の比較の塾を探す前に、最初に決めること</h2>",
     "オンライン塾の比較は、映像型・登録型・担当固定型の3つに分け、計画と添削を誰が担うかで比べるのが要点です。",
     "hikaku: 初H2直後に短結論（53字）追加"),
    ("study-guides/kobetsu-vs-shudan/index.html",
     "個別指導と集団塾の違いとは何か（要点の整理）</h2>",
     "個別指導と集団塾の違いは優劣ではなく、誰の理解度とペースに合わせて進むかです。進度・質問・計画の3点で比べます。",
     "kobetsu-vs-shudan: 初H2直後に短結論（55字）追加"),
    ("study-guides/todai-juku-choosing/index.html",
     "東大受験の塾の選び方とは何か（要点の整理）</h2>",
     "東大受験の塾は、コースの有無より、記述答案を誰がどの頻度で見るかで選びます。黒田塾は東大卒の代表が全回を担当します。",
     "todai-juku-choosing: 初H2直後に短結論（57字）追加"),
]
for rel, anchor, text, label in AIO:
    p, h = load(rel)
    if "r552-conclusion" not in h:
        assert anchor in h, f"{rel}: anchor missing"
        short = (f'<p class="lead-conclusion" id="r552-conclusion"><strong>結論：</strong>{text}</p>')
        h = h.replace(anchor, anchor + "\n" + short, 1)
        changed.append(label)
    h = bump_dates(h)
    save(p, h)

# ================= 大学群ハブ: 欠けバリエーション節 =================
HUBS = [
    ("specialty/march/index.html",
     '<section id="r552-compare"><h2>MARCHの学費の見方：大学の費用は公式で、塾の費用は総額で比べる</h2>'
     "<p>学費（入学金・授業料・施設設備費など）は大学・学部・年度ごとに異なります。金額の正本は各大学の"
     "公式サイトと募集要項です。比べるときは初年度の納入額だけでなく、4年間の総額と、併願校ごとに入学金が"
     "必要になる点まで含めて見ると、進学先を決める時期の負担が見通せます。</p>"
     "<p>塾側の費用は志望校によって変わらず、"
     '<a href="/pricing/">料金とプラン</a>の月額・税込・月4セットの5プラン（面談のみ20,000円から、'
     "面談＋授業は週1回55,000円・週2回90,000円・週3回120,000円）です。オンライン対策の全体像は"
     '<a href="/online-juku/march/">MARCH合格コース｜オンライン個別指導・黒田塾</a>、'
     '塾費用の内訳の見方は<a href="/online-juku/hiyou/">大学受験 オンライン塾 費用｜月額と総額の見方</a>'
     "に整理しています。</p></section>",
     "march: 学費の見方の節を新設"),
    ("specialty/sokei/index.html",
     '<section id="r552-compare"><h2>早慶の学費の見方：大学の費用は公式で確認し、塾の費用は総額で比べる</h2>'
     "<p>早稲田大学・慶應義塾大学の学費は学部ごとに異なり、理系学部では実験実習費などが加わります。"
     "金額の正本は各大学の公式サイトと募集要項です。学部別の総額と内訳の確認先は"
     '<a href="/specialty/waseda-hiyo/">早稲田大学の受験にかかる費用</a>と'
     '<a href="/specialty/keio-hiyo/">慶應義塾大学の受験にかかる費用</a>にまとめています。</p>'
     "<p>塾側の費用は志望校によって変わらず、"
     '<a href="/pricing/">料金とプラン</a>の月額・税込・月4セットの5プラン（面談のみ20,000円から、'
     "面談＋授業は週1回55,000円・週2回90,000円・週3回120,000円）です。オンラインの進め方は"
     '<a href="/online-juku/sokei/">早慶合格コース｜オンライン個別指導・黒田塾</a>をご覧ください。</p></section>',
     "sokei: 学費の見方の節を新設"),
    ("specialty/todai/index.html",
     '<section id="r552-compare"><h2>東大受験と独学：進められる部分と、外部の目が要る部分</h2>'
     "<p>東大の二次試験は記述中心です。知識のインプットと標準問題の演習は独学でも進められますが、"
     "記述答案の減点箇所や、答案の組み立ての癖は自分では気づきにくいのが独学の限界です。"
     "独学の進め方と限界は"
     '<a href="/study-guides/dokugaku-susumekata/">塾なし独学の進め方と限界</a>に整理しています。</p>'
     "<p>塾を使うかどうかは「誰が答案を見るか」で判断するのが要点です。選び方の詳細は"
     '<a href="/study-guides/todai-juku-choosing/">東大受験の塾の選び方</a>をご覧ください。'
     "黒田塾は東京大学教育学部卒の代表が全回を担当し、東大の配点から計画と答案を見ます。</p></section>",
     "todai: 独学の限界と使い分けの節を新設"),
    ("specialty/hitotsubashi/index.html",
     '<section id="r552-compare"><h2>一橋の塾選びで比べる観点：おすすめの見方と独学の限界</h2>'
     "<p>「一橋大学 塾 おすすめ」を探すときは、知名度ではなく、文系でも数学が必須の一橋で、数学と記述の"
     "答案を誰が毎週見るかで比べます。オンラインの進め方は"
     '<a href="/online-juku/ichibashi-titech/">一橋大学・東京科学大学合格コース｜オンライン個別指導・黒田塾</a>'
     "にまとめています。</p>"
     "<p>独学は演習量の確保には有効ですが、学部ごとに配点が異なる一橋では、科目配分の設計ミスに"
     "気づきにくいのが限界です。独学の進め方と限界は"
     '<a href="/study-guides/dokugaku-susumekata/">塾なし独学の進め方と限界</a>、'
     '推薦・総合型選抜の受けページは<a href="/specialty/hitotsubashi-suisen/">一橋大学の推薦入試</a>'
     "をご覧ください。</p></section>",
     "hitotsubashi: おすすめの見方・独学の節を新設"),
    ("specialty/tokyo-kagaku/index.html",
     '<section id="r552-compare"><h2>東京科学大の塾選びで比べる観点：おすすめの見方と独学の限界</h2>'
     "<p>「東京科学大学 塾 おすすめ」を探すときは、知名度ではなく、学院・系ごとの形式に合わせた演習と、"
     "数学・英語の答案を誰が見るかで比べます。なお黒田塾では理科は指導対象外のため、理科は学校の授業などと"
     "分担する前提で、数学・英語を中心に担当します。数学の配点と取捨の設計は"
     '<a href="/specialty/tokyo-kagaku-sugaku/">東京科学大数学対策</a>、オンラインの進め方は'
     '<a href="/online-juku/ichibashi-titech/">一橋大学・東京科学大学合格コース｜オンライン個別指導・黒田塾</a>'
     "にまとめています。</p>"
     "<p>独学は演習量の確保には有効ですが、180分の長丁場での取捨判断のような形式固有の癖は、"
     "答案を見てもらわないと気づきにくいのが限界です。独学の進め方と限界は"
     '<a href="/study-guides/dokugaku-susumekata/">塾なし独学の進め方と限界</a>に整理しています。</p></section>',
     "tokyo-kagaku: おすすめの見方・独学の節を新設（理科は指導対象外・分担前提を明記）"),
]
for rel, section, label in HUBS:
    p, h = load(rel)
    if "r552-compare" not in h:
        anchor = '<section id="faq">'
        assert h.count(anchor) == 1, f"{rel}: faq anchor count = {h.count(anchor)}"
        h = h.replace(anchor, section + "\n" + anchor, 1)
        changed.append(label)
    h = bump_dates(h)
    save(p, h)

for c in changed:
    print(" -", c)
print("done")
