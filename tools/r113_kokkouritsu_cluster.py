"""r113: 国公立クラスタ中核9ページの相互リンク完成。冪等。
対象KW: #28「国公立大学 塾 対策」
各節は H2直下結論文の Answer Island 形式。料金・実績・未検証数値の新規主張なし。
配点・足切り等の断定は書かず、募集要項での確認を促す形に統一。
"""
import pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "public"
TAIL = '進め方に不安がある場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'

NAMES = {
    "kokkouritsu": "国公立大学の専門対策",
    "chiba": "千葉大学の専門対策",
    "tsukuba": "筑波大学の専門対策",
    "yokohama-kokuritsu": "横浜国立大学の専門対策",
    "tokyo-toritsu": "東京都立大学の専門対策",
    "saitama": "埼玉大学の専門対策",
    "hitotsubashi": "一橋大学の専門対策",
    "tokyo-gaigo": "東京外国語大学の専門対策",
    "chihou-kokkouritsu-juku": "地方国公立大学の対策",
}
ORDER = ["kokkouritsu", "chiba", "tsukuba", "yokohama-kokuritsu", "tokyo-toritsu",
         "saitama", "hitotsubashi", "tokyo-gaigo", "chihou-kokkouritsu-juku"]

LEADS = {
    "kokkouritsu": "国公立大学の対策は、志望校ごとの配点と共通テスト・二次試験の比重を見てから組み立てることが結論です。大学ごとに必要な対策が違うため、まず全体像を押さえ、次に志望校別のページで具体策を確認してください。",
    "chiba": "千葉大学を目指す場合も、対策の出発点は国公立全体の配点の考え方と、他大学との併願設計です。千葉大学だけを孤立して考えず、近隣の国公立大学の対策と並べて確認すると計画が立てやすくなります。",
    "tsukuba": "筑波大学を目指す場合も、対策の出発点は国公立全体の配点の考え方と、他大学との併願設計です。筑波大学だけを孤立して考えず、近隣の国公立大学の対策と並べて確認すると計画が立てやすくなります。",
    "yokohama-kokuritsu": "横浜国立大学を目指す場合も、対策の出発点は国公立全体の配点の考え方と、他大学との併願設計です。横浜国立大学だけを孤立して考えず、近隣の国公立大学の対策と並べて確認すると計画が立てやすくなります。",
    "tokyo-toritsu": "東京都立大学を目指す場合も、対策の出発点は国公立全体の配点の考え方と、他大学との併願設計です。東京都立大学だけを孤立して考えず、近隣の国公立大学の対策と並べて確認すると計画が立てやすくなります。",
    "saitama": "埼玉大学を目指す場合も、対策の出発点は国公立全体の配点の考え方と、他大学との併願設計です。埼玉大学だけを孤立して考えず、近隣の国公立大学の対策と並べて確認すると計画が立てやすくなります。",
    "hitotsubashi": "一橋大学を目指す場合も、対策の出発点は国公立全体の配点の考え方と、文系科目の比重の確認です。一橋大学だけを孤立して考えず、他の国公立大学の対策と並べて確認すると計画が立てやすくなります。",
    "tokyo-gaigo": "東京外国語大学を目指す場合も、対策の出発点は国公立全体の配点の考え方と、英語の比重の確認です。東京外国語大学だけを孤立して考えず、他の国公立大学の対策と並べて確認すると計画が立てやすくなります。",
    "chihou-kokkouritsu-juku": "地方国公立大学の対策は、地元大学の配点に絞って設計することが結論です。そのうえで、首都圏の国公立大学の対策ページも併願設計の参考として並べて確認してください。",
}

def sec(slug):
    links = "、".join(
        f'<a href="/specialty/{o}/">{NAMES[o]}</a>' for o in ORDER if o != slug)
    return (f'<section class="r113-section"><h2>国公立大学の対策は、志望校どうしを並べて比べる</h2>'
            f'<p>{LEADS[slug]}</p>'
            f'<p>関連する対策ページは {links} です。各大学の配点や出願条件は学部・年度で異なるため、募集要項での確認が前提です。 {TAIL}')

for slug in ORDER:
    f = P / "specialty" / slug / "index.html"
    if not f.exists():
        print("missing", slug); continue
    s = f.read_text()
    if "r113-section" in s:
        print("skip (already)", slug); continue
    i = s.find('<section id="faq"')
    if i < 0:
        i = s.find('<section class="faq"')
    if i < 0:
        print("no anchor", slug); continue
    f.write_text(s[:i] + sec(slug) + s[i:])
    print("added r113 section", slug)
