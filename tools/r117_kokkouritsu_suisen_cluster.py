"""r117: 国公立クラスタ16ページ（中核9＋推薦7）の相互リンク完成。冪等。
対象KW: #28「国公立大学 塾 対策」・#34「学校推薦型選抜 塾」
各節は H2直下結論文の Answer Island 形式。料金・実績・未検証数値の新規主張なし。
配点・推薦条件等の断定は書かず、募集要項での確認を促す形に統一。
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
    "chiba-suisen": "千葉大学の推薦対策",
    "tsukuba-suisen": "筑波大学の推薦対策",
    "yokohama-kokuritsu-suisen": "横浜国立大学の推薦対策",
    "tokyo-toritsu-suisen": "東京都立大学の推薦対策",
    "saitama-suisen": "埼玉大学の推薦対策",
    "hitotsubashi-suisen": "一橋大学の推薦対策",
    "tokyo-gaigo-suisen": "東京外国語大学の推薦対策",
}
ORDER = ["kokkouritsu", "chiba", "tsukuba", "yokohama-kokuritsu", "tokyo-toritsu",
         "saitama", "hitotsubashi", "tokyo-gaigo", "chihou-kokkouritsu-juku",
         "chiba-suisen", "tsukuba-suisen", "yokohama-kokuritsu-suisen",
         "tokyo-toritsu-suisen", "saitama-suisen", "hitotsubashi-suisen", "tokyo-gaigo-suisen"]

def lead(slug):
    if slug.endswith("-suisen"):
        return "国公立大学の推薦対策は、一般選抜の対策と切り離さず、志望校どうしの条件を並べて比べることが結論です。推薦の条件は大学・学部で異なるため、このページの大学だけでなく、他の国公立大学の一般・推薦ページも併願設計の参考として確認してください。"
    return "国公立大学の対策は、一般選抜だけでなく推薦選抜の受け皿も含めて志望校どうしを並べて比べることが結論です。一般の対策ページと推薦の対策ページを行き来して確認すると、併願設計と準備の優先順位が立てやすくなります。"

def sec(slug):
    links = "、".join(
        f'<a href="/specialty/{o}/">{NAMES[o]}</a>' for o in ORDER if o != slug)
    return (f'<section class="r117-section"><h2>国公立大学は、一般と推薦の対策を並べて比べる</h2>'
            f'<p>{lead(slug)}</p>'
            f'<p>関連する対策ページは {links} です。各大学の配点・推薦条件や出願条件は学部・年度で異なるため、募集要項での確認が前提です。 {TAIL}')

for slug in ORDER:
    f = P / "specialty" / slug / "index.html"
    if not f.exists():
        print("missing", slug); continue
    s = f.read_text()
    if "r117-section" in s:
        print("skip (already)", slug); continue
    i = s.find('<section id="faq"')
    if i < 0:
        i = s.find('<section class="faq"')
    if i < 0:
        print("no anchor", slug); continue
    f.write_text(s[:i] + sec(slug) + s[i:])
    print("added r117 section", slug)
