"""r119: 早慶上智クラスタ6ページ（中核3＋推薦3）の相互リンク完成。冪等。
対象KW: #25「早稲田 塾 対策」・#26「慶應 塾 対策」・#29「上智大学 対策 塾」・#34「学校推薦型選抜 塾」
各節は H2直下結論文の Answer Island 形式。料金・実績・未検証数値の新規主張なし。
配点・推薦条件等の断定は書かず、募集要項での確認を促す形に統一。
"""
import pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "public"
TAIL = '進め方に不安がある場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'

NAMES = {
    "waseda": "早稲田大学の専門対策",
    "keio": "慶應義塾大学の専門対策",
    "sophia": "上智大学の専門対策",
    "waseda-suisen": "早稲田大学の推薦対策",
    "keio-suisen": "慶應義塾大学の推薦対策",
    "sophia-suisen": "上智大学の推薦対策",
}
ORDER = ["waseda", "keio", "sophia",
         "waseda-suisen", "keio-suisen", "sophia-suisen"]

def lead(slug):
    if slug.endswith("-suisen"):
        return "早慶上智の推薦対策は、一般選抜の対策と切り離さず、志望校どうしの条件を並べて比べることが結論です。推薦の条件は大学・学部で異なるため、このページの大学だけでなく、他の早慶上智各大学の一般・推薦ページも併願設計の参考として確認してください。"
    return "早慶上智の対策は、一般選抜だけでなく推薦選抜の受け皿も含めて志望校どうしを並べて比べることが結論です。一般の対策ページと推薦の対策ページを行き来して確認すると、併願設計と準備の優先順位が立てやすくなります。"

def sec(slug):
    links = "、".join(
        f'<a href="/specialty/{o}/">{NAMES[o]}</a>' for o in ORDER if o != slug)
    return (f'<section class="r119-section"><h2>早慶上智は、一般と推薦の対策を並べて比べる</h2>'
            f'<p>{lead(slug)}</p>'
            f'<p>関連する対策ページは {links} です。各大学の配点・推薦条件や出願条件は学部・年度で異なるため、募集要項での確認が前提です。 {TAIL}')

for slug in ORDER:
    f = P / "specialty" / slug / "index.html"
    if not f.exists():
        print("missing", slug); continue
    s = f.read_text()
    if "r119-section" in s:
        print("skip (already)", slug); continue
    i = s.find('<section id="faq"')
    if i < 0:
        i = s.find('<section class="faq"')
    if i < 0:
        print("no anchor", slug); continue
    f.write_text(s[:i] + sec(slug) + s[i:])
    print("added r119 section", slug)
