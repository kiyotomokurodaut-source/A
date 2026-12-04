"""r91: 新ガイド京大国語への本文文脈リンクを、京大ピラー・京大数学/英語ガイド・記述ガイドに挿入。冪等。"""
import pathlib

P = pathlib.Path(__file__).resolve().parent.parent / "public"

KK = '<a href="/study-guides/kyodai-kokugo/">京大国語の対策</a>'

ADD = {
    "specialty/kyodai": f"科目別の答案の作り方は、数学・英語に加えて「{KK}」も手順からまとめています。",
    "study-guides/kyodai-math": f"国語の記述答案の作り方は「{KK}」にまとめています。",
    "study-guides/kyodai-english": f"国語の記述答案の作り方は「{KK}」にまとめています。",
    "study-guides/kijutsu-kakenai": f"京都大学の国語に絞った記述答案の手順は「{KK}」にまとめています。",
}

for rel, txt in ADD.items():
    f = P / rel / "index.html"
    if not f.exists():
        print("missing", rel)
        continue
    s = f.read_text()
    if 'class="r91-guide-links"' in s:
        print("skip (already)", rel)
        continue
    p = f'<p class="r91-guide-links">{txt}</p>'
    i = s.find('<section id="faq"')
    if i < 0:
        i = s.find("</main>")
    if i < 0:
        print("no anchor", rel)
        continue
    s = s[:i] + p + s[i:]
    f.write_text(s)
    print("guide links", rel)
