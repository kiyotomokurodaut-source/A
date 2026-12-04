"""r109: 関関同立クラスタ相互リンク完成。冪等。
目標KW #30 関関同立 対策 塾
9ページ（一般5＋推薦4）の相互リンク欠落を補完する。各節は H2直下結論文の Answer Island 形式。
料金・実績・未検証数値の新規主張なし。
"""
import pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "public"
NAMES = {
    "specialty/kankandoritsu": "関関同立の専門対策",
    "specialty/doshisha": "同志社大学の専門対策",
    "specialty/ritsumeikan": "立命館大学の専門対策",
    "specialty/kansai": "関西大学の専門対策",
    "specialty/kwansei-gakuin": "関西学院大学の専門対策",
    "specialty/doshisha-suisen": "同志社大学の推薦対策",
    "specialty/ritsumeikan-suisen": "立命館大学の推薦対策",
    "specialty/kansai-suisen": "関西大学の推薦対策",
    "specialty/kwansei-gakuin-suisen": "関西学院大学の推薦対策",
}
LEADS = {
    "specialty/kankandoritsu": "関関同立は大学ごとに推薦の方式と一般選抜の傾向が異なるため、一般と推薦を分けて確認すると、併願の優先順位を間違えません。",
    "specialty/doshisha": "同志社の対策は、関関同立の他大学の一般対策と推薦対策を並べて見ると、併願先ごとの準備の違いが整理できます。",
    "specialty/ritsumeikan": "立命館の対策は、関関同立の他大学の一般対策と推薦対策を並べて見ると、方式ごとの準備の順番を決めやすくなります。",
    "specialty/kansai": "関西大学の対策は、関関同立の他大学の一般対策と推薦対策を並べて見ると、併願計画の抜けに気づけます。",
    "specialty/kwansei-gakuin": "関西学院の対策は、関関同立の他大学の一般対策と推薦対策を並べて見ると、出願方式ごとの違いを整理できます。",
    "specialty/doshisha-suisen": "同志社の推薦を考える場合は、関関同立の他大学の推薦と一般対策も並べて確認すると、推薦一本に寄せすぎるリスクを避けられます。",
    "specialty/ritsumeikan-suisen": "立命館の推薦を考える場合は、関関同立の他大学の推薦と一般対策も並べて確認すると、準備の優先順位を決めやすくなります。",
    "specialty/kansai-suisen": "関西大学の推薦を考える場合は、関関同立の他大学の推薦と一般対策も並べて確認すると、校内選考と一般の両立を計画できます。",
    "specialty/kwansei-gakuin-suisen": "関西学院の推薦を考える場合は、関関同立の他大学の推薦と一般対策も並べて確認すると、方式ごとの準備を整理できます。",
}
TITLES = {
    "specialty/kankandoritsu": "関関同立は、一般対策と推薦対策を大学ごとに分けて確認する",
    "specialty/doshisha": "同志社の対策は、関関同立の他大学と推薦も並べて決める",
    "specialty/ritsumeikan": "立命館の対策は、関関同立の他大学と推薦も並べて決める",
    "specialty/kansai": "関西大学の対策は、関関同立の他大学と推薦も並べて決める",
    "specialty/kwansei-gakuin": "関西学院の対策は、関関同立の他大学と推薦も並べて決める",
    "specialty/doshisha-suisen": "同志社の推薦は、関関同立の他大学の対策と並べて決める",
    "specialty/ritsumeikan-suisen": "立命館の推薦は、関関同立の他大学の対策と並べて決める",
    "specialty/kansai-suisen": "関西大学の推薦は、関関同立の他大学の対策と並べて決める",
    "specialty/kwansei-gakuin-suisen": "関西学院の推薦は、関関同立の他大学の対策と並べて決める",
}
TAIL = '進め方に不安がある場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
import re
for rel, name in NAMES.items():
    f = P / rel / "index.html"
    if not f.exists():
        print("missing", rel); continue
    s = f.read_text()
    if "r109-section" in s:
        print("skip (already)", rel); continue
    existing = set(re.findall(r'href="(/specialty/[^"]+/)"', s))
    missing = [k for k in NAMES if k != rel and f"/{k}/" not in existing]
    if not missing:
        print("no missing", rel); continue
    links = "」「".join(f'<a href="/{k}/">{NAMES[k]}</a>' for k in missing)
    html = (f'<section class="r109-section"><h2>{TITLES[rel]}</h2>'
            f'<p>{LEADS[rel]}</p><p>あわせて「{links}」も確認してください。 {TAIL}')
    i = s.find('<section id="faq"')
    if i < 0:
        i = s.find('<section class="faq"')
    if i < 0:
        print("no anchor", rel); continue
    f.write_text(s[:i] + html + s[i:])
    print("added r109 section", rel, "links:", len(missing))
