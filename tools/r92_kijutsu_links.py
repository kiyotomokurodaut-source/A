"""r92: 記述クラスタ中核7ページの相互リンク欠落を本文文脈リンクで補完。冪等。"""
import pathlib

P = pathlib.Path(__file__).resolve().parent.parent / "public"

ADD = {
    "study-guides/eigo-kijutsu-tensaku": (
        '記述の型は科目をまたいで共通します。論述形式の小論文は「<a href="/specialty/shoronbun/">小論文の対策</a>」、'
        '国語の記述答案の作り方は「<a href="/study-guides/kyodai-kokugo/">京大国語の対策</a>」もあわせて確認してください。'
    ),
    "study-guides/kokugo-kijutsu-tensaku": (
        '同じ記述でも、科目ごとに求められる型は異なります。小論文の書き方は「<a href="/specialty/shoronbun/">小論文の対策</a>」、'
        '京大の国語に絞った答案の手順は「<a href="/study-guides/kyodai-kokugo/">京大国語の対策</a>」にまとめています。'
    ),
    "study-guides/chireki-ronjutsu-tensaku": (
        '論述の考え方は小論文にも通じます。形式の違いは「<a href="/specialty/shoronbun/">小論文の対策</a>」、'
        '国語の記述答案の作り方は「<a href="/study-guides/kyodai-kokugo/">京大国語の対策</a>」で確認できます。'
    ),
    "specialty/nijishiken": (
        '二次試験の記述対策は、科目別の添削ページとあわせて進めると弱点が見えやすくなります。'
        '論述形式の「<a href="/specialty/shoronbun/">小論文の対策</a>」と、国語の答案作成を手順化した「<a href="/study-guides/kyodai-kokugo/">京大国語の対策</a>」も参考にしてください。'
    ),
    "specialty/shoronbun": (
        '小論文と一般の記述問題は、根拠の示し方や構成の型が共通します。まず「<a href="/study-guides/eigo-kijutsu-tensaku/">英語記述の添削</a>」'
        '「<a href="/study-guides/kokugo-kijutsu-tensaku/">国語記述の添削</a>」「<a href="/study-guides/chireki-ronjutsu-tensaku/">地歴論述の添削</a>」で科目別の型を確認し、'
        '二次試験全体の進め方は「<a href="/specialty/nijishiken/">二次試験・記述の対策</a>」、京大志望者は「<a href="/study-guides/kyodai-kokugo/">京大国語の対策</a>」もあわせて読んでください。'
    ),
    "study-guides/kyodai-kokugo": (
        '京大国語の記述でつまずく場合は、まず「<a href="/study-guides/kijutsu-kakenai/">記述問題が書けない原因と対策</a>」で共通の型を整え、'
        '英語の記述は「<a href="/study-guides/eigo-kijutsu-tensaku/">英語記述の添削</a>」、地歴の論述は「<a href="/study-guides/chireki-ronjutsu-tensaku/">地歴論述の添削</a>」で補強してください。'
        '二次試験全体の計画は「<a href="/specialty/nijishiken/">二次試験・記述の対策</a>」、論述形式の小論文は「<a href="/specialty/shoronbun/">小論文の対策</a>」が参考になります。'
    ),
}

for rel, txt in ADD.items():
    f = P / rel / "index.html"
    if not f.exists():
        print("missing", rel)
        continue
    s = f.read_text()
    if 'class="r92-guide-links"' in s:
        print("skip (already)", rel)
        continue
    p = f'<p class="r92-guide-links">{txt}</p>'
    i = s.find('<section id="faq"')
    if i < 0:
        i = s.find("</main>")
    if i < 0:
        print("no anchor", rel)
        continue
    s = s[:i] + p + s[i:]
    f.write_text(s)
    print("guide links", rel)
