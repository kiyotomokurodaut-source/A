"""r128: 大人・社会人・再受験クラスタ6ページの相互リンク完成。冪等。
対象: 大人の学び直し層（英語・数学を勉強し直したい社会人、再受験・社会人入試・高認）。
各節は H2直下結論文の Answer Island 形式。料金・実績・未検証数値の新規主張なし。
入試制度・条件の断定は書かず、募集要項での確認を促す形に統一。
"""
import pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "public"
TAIL = '進め方に不安がある場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'

PAGES = [
    ("study-guides/otona-eigo-manabinaoshi", "大人の英語学び直しガイド"),
    ("specialty/saijuken", "再受験・社会人の専門対策"),
    ("specialty/ronin", "浪人生の専門対策"),
    ("study-guides/gap-year-study-plan", "浪人・再受験の勉強計画ガイド"),
    ("study-guides/kounin-daigaku-juken", "高卒認定から大学受験を目指すガイド"),
    ("terms/shakaijin-nyushi", "社会人入試の用語解説"),
]
HEADING = "大人になってから学び直す・受験し直すなら、近い境遇のページも並べて確認する"

LEADS = {
    "study-guides/otona-eigo-manabinaoshi": "大人の学び直しは、英語だけを切り取らず、再受験や社会人入試など近い境遇の進め方も並べて確認することが結論です。仕事と両立する週の設計は境遇ごとに共通する部分が多く、目的が資格取得か大学受験かで入口が変わるため、関連ページで全体像を先に押さえてください。",
    "specialty/saijuken": "再受験・社会人入試の対策は、学び直し全般の進め方と切り離さず、近い境遇のページも並べて比べることが結論です。ブランクの戻し方や週の時間の置き方は境遇ごとに共通するため、関連ページで入口と計画の立て方を確認してください。",
    "specialty/ronin": "浪人期の対策は、再受験や学び直しなど近い境遇の進め方も並べて確認することが結論です。計画の立て直しやブランクへの向き合い方は境遇を越えて共通するため、関連ページで考え方を広げてから自分の計画に落としてください。",
    "study-guides/gap-year-study-plan": "浪人・再受験の勉強計画は、学び直しや社会人入試など近い境遇の進め方も並べて確認することが結論です。週の設計と確認日の置き方は境遇ごとに共通するため、関連ページで全体像を押さえてから計画を作ってください。",
    "study-guides/kounin-daigaku-juken": "高卒認定から大学受験を目指す場合は、再受験や学び直しなど近い境遇の進め方も並べて確認することが結論です。制度の確認と学習の戻し方は段階ごとに分かれるため、関連ページで次の段階の見通しまで押さえてください。",
    "terms/shakaijin-nyushi": "社会人入試の制度を調べるときは、用語の確認だけでなく、学び直しや再受験の実際の進め方も並べて確認することが結論です。制度は大学・学部で異なるため、関連ページで学習面の進め方を押さえたうえで募集要項を確認してください。",
}

def sec(cur):
    links = "、".join(
        f'<a href="/{o}/">{name}</a>' for o, name in PAGES if o != cur)
    return (f'<section class="r128-section"><h2>{HEADING}</h2>'
            f'<p>{LEADS[cur]}</p>'
            f'<p>関連するページは {links} です。各大学・制度の条件や日程は学部・年度で異なるため、募集要項での確認が前提です。 {TAIL}')

for path, _name in PAGES:
    f = P / path / "index.html"
    if not f.exists():
        print("missing", path); continue
    s = f.read_text()
    if "r128-section" in s:
        print("skip (already)", path); continue
    i = s.find('<section id="faq"')
    if i < 0:
        print("no anchor", path); continue
    f.write_text(s[:i] + sec(path) + s[i:])
    print("added r128 section", path)
