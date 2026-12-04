"""r87: 新ガイド3本への本文文脈リンクを、ピラー・大学別ページ・記述添削ガイドに挿入。冪等。"""
import pathlib

P = pathlib.Path(__file__).resolve().parent.parent / "public"

KM = '<a href="/study-guides/kyodai-math/">京大数学の対策</a>'
KE = '<a href="/study-guides/kyodai-english/">京大英語の対策</a>'
KKE = '<a href="/study-guides/kankandoritsu-eigo/">関関同立の英語対策</a>'

ADD = {
    "specialty/kyodai": f"科目別の答案の作り方は「{KM}」「{KE}」に分け、手順からまとめています。",
    "specialty/kankandoritsu": f"英語の形式の確かめ方と配分の決め方は「{KKE}」にまとめています。",
    "specialty/kansai": f"関関同立の英語の形式の確かめ方と配分は「{KKE}」にまとめています。",
    "specialty/kwansei-gakuin": f"関関同立の英語の形式の確かめ方と配分は「{KKE}」にまとめています。",
    "specialty/doshisha": f"関関同立の英語の形式の確かめ方と配分は「{KKE}」にまとめています。",
    "specialty/ritsumeikan": f"関関同立の英語の形式の確かめ方と配分は「{KKE}」にまとめています。",
    "study-guides/math-kijutsu-tensaku": f"京都大学の数学に絞った答案作成の手順は「{KM}」にまとめています。",
    "study-guides/eigo-kijutsu-tensaku": f"京都大学の英語に絞った和訳と英作文の手順は「{KE}」にまとめています。",
}

for rel, txt in ADD.items():
    f = P / rel / "index.html"
    if not f.exists():
        print("missing", rel)
        continue
    s = f.read_text()
    if 'class="r87-guide-links"' in s:
        print("skip (already)", rel)
        continue
    p = f'<p class="r87-guide-links">{txt}</p>'
    i = s.find('<section id="faq"')
    if i < 0:
        i = s.find("</main>")
    if i < 0:
        print("no anchor", rel)
        continue
    s = s[:i] + p + s[i:]
    f.write_text(s)
    print("guide links", rel)
