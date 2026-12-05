"""r118: MARCHクラスタ13ページ（中核7＋推薦6）の相互リンク完成。冪等。
対象KW: #27「MARCH 対策 塾」・#34「学校推薦型選抜 塾」
各節は H2直下結論文の Answer Island 形式。料金・実績・未検証数値の新規主張なし。
配点・推薦条件等の断定は書かず、募集要項での確認を促す形に統一。
"""
import pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "public"
TAIL = '進め方に不安がある場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'

NAMES = {
    "march": "MARCHの専門対策",
    "meiji": "明治大学の専門対策",
    "rikkyo": "立教大学の専門対策",
    "aoyama-gakuin": "青山学院大学の専門対策",
    "chuo": "中央大学の専門対策",
    "hosei": "法政大学の専門対策",
    "gakushuin": "学習院大学の専門対策",
    "meiji-suisen": "明治大学の推薦対策",
    "rikkyo-suisen": "立教大学の推薦対策",
    "aoyama-gakuin-suisen": "青山学院大学の推薦対策",
    "chuo-suisen": "中央大学の推薦対策",
    "hosei-suisen": "法政大学の推薦対策",
    "gakushuin-suisen": "学習院大学の推薦対策",
}
ORDER = ["march", "meiji", "rikkyo", "aoyama-gakuin", "chuo", "hosei", "gakushuin",
         "meiji-suisen", "rikkyo-suisen", "aoyama-gakuin-suisen",
         "chuo-suisen", "hosei-suisen", "gakushuin-suisen"]

def lead(slug):
    if slug.endswith("-suisen"):
        return "MARCHの推薦対策は、一般選抜の対策と切り離さず、志望校どうしの条件を並べて比べることが結論です。推薦の条件は大学・学部で異なるため、このページの大学だけでなく、他のMARCH各大学の一般・推薦ページも併願設計の参考として確認してください。"
    return "MARCHの対策は、一般選抜だけでなく推薦選抜の受け皿も含めて志望校どうしを並べて比べることが結論です。一般の対策ページと推薦の対策ページを行き来して確認すると、併願設計と準備の優先順位が立てやすくなります。"

def sec(slug):
    links = "、".join(
        f'<a href="/specialty/{o}/">{NAMES[o]}</a>' for o in ORDER if o != slug)
    return (f'<section class="r118-section"><h2>MARCHは、一般と推薦の対策を並べて比べる</h2>'
            f'<p>{lead(slug)}</p>'
            f'<p>関連する対策ページは {links} です。各大学の配点・推薦条件や出願条件は学部・年度で異なるため、募集要項での確認が前提です。 {TAIL}')

for slug in ORDER:
    f = P / "specialty" / slug / "index.html"
    if not f.exists():
        print("missing", slug); continue
    s = f.read_text()
    if "r118-section" in s:
        print("skip (already)", slug); continue
    i = s.find('<section id="faq"')
    if i < 0:
        i = s.find('<section class="faq"')
    if i < 0:
        print("no anchor", slug); continue
    f.write_text(s[:i] + sec(slug) + s[i:])
    print("added r118 section", slug)
