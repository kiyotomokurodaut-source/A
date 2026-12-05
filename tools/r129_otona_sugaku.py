"""r129: 大人の数学学び直し受け皿強化。冪等。
対象: 大人の学び直し層（数学を勉強し直したい社会人、再受験・社会人入試）。
各節は H2直下結論文の Answer Island 形式。料金・実績・未検証数値の新規主張なし。
制度・条件の断定は書かず、募集要項での確認を促す形に統一。
"""
import pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "public"
TAIL = '進め方に不安がある場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'

PAGES = [
    ("study-guides/otona-eigo-manabinaoshi", "大人の英語学び直しガイド"),
    ("specialty/sugaku", "数学の専門対策"),
    ("specialty/saijuken", "再受験・社会人の専門対策"),
    ("study-guides/gap-year-study-plan", "浪人・再受験の勉強計画ガイド"),
]
HEADING = "大人の数学学び直しは、つまずいた単元まで戻って週の設計に入れることが出発点です"

LEADS = {
    "study-guides/otona-eigo-manabinaoshi": "英語と並んで相談が多いのが数学の学び直しで、結論は「高校数学を最初から通しでやり直すのではなく、今の目的に必要な単元まで戻り、週の時間の中に演習と確認を組み込むこと」です。仕事や資格取得、再受験など目的によって戻る範囲は変わるため、まずは目的と使える時間を整理してください。",
    "specialty/sugaku": "社会人が数学を学び直す場合は、受験生向けの進め方をそのまま当てはめず、つまずいた単元まで戻って基礎の確認から始めることが結論です。計算の手順が曖昧なまま応用問題に進むと止まりやすいため、戻る範囲を先に決め、週ごとの演習量を無理のない量に置いてください。",
    "specialty/saijuken": "再受験や社会人入試で数学が必要な場合は、ブランクの長さに応じて戻る単元を決め、仕事と両立できる週の設計に落とすことが結論です。範囲や出題形式は大学・学部・年度で異なるため、学習計画を作る前に募集要項で必要な範囲を確認してください。",
    "study-guides/gap-year-study-plan": "浪人・再受験の計画に数学の学び直しを組み込む場合は、計画の最初に「戻る単元の確認期間」を置くことが結論です。基礎の穴を残したまま演習量だけを増やすと計画が崩れやすいため、確認期間の終わりに到達点を確かめる日を先に決めてください。",
}

def sec(cur):
    links = "、".join(
        f'<a href="/{o}/">{name}</a>' for o, name in PAGES if o != cur)
    return (f'<section class="r129-section"><h2>{HEADING}</h2>'
            f'<p>{LEADS[cur]}</p>'
            f'<p>関連するページは {links} です。料金の具体額は料金ページが正本です。各大学・制度の条件や日程は学部・年度で異なるため、募集要項での確認が前提です。 {TAIL}')

for path, _name in PAGES:
    f = P / path / "index.html"
    if not f.exists():
        print("missing", path); continue
    s = f.read_text()
    if "r129-section" in s:
        print("skip (already)", path); continue
    i = s.find('<section id="faq"')
    if i < 0:
        print("no anchor", path); continue
    f.write_text(s[:i] + sec(path) + s[i:])
    print("added r129 section", path)
