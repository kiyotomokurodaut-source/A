"""r122: 旧帝大系8ページ＋その他単独10ページ＋関西私大推薦のみ4ページの相互リンク完成。冪等。
対象KW: #34「学校推薦型選抜 塾」および各大学の対策需要。
各節は H2直下結論文の Answer Island 形式。料金・実績・未検証数値の新規主張なし。
配点・推薦条件等の断定は書かず、募集要項での確認を促す形に統一。
理科は指導対象外の大学（東京理科大等）についても新規の指導主張はしない（リンク節のみ）。
"""
import pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "public"
TAIL = '進め方に不安がある場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'

GROUPS = [
    {
        "label": "旧帝大・難関国立",
        "heading": "旧帝大・難関国立は、一般と推薦の対策を並べて比べる",
        "names": {
            "kyutei": "旧帝大の専門対策ハブ",
            "kyodai": "京都大学の専門対策",
            "hokudai": "北海道大学の専門対策",
            "tohoku-dai": "東北大学の専門対策",
            "kobe": "神戸大学の専門対策",
            "hokudai-suisen": "北海道大学の推薦対策",
            "tohoku-suisen": "東北大学の推薦対策",
            "kobe-suisen": "神戸大学の推薦対策",
        },
        "order": ["kyutei", "kyodai", "hokudai", "tohoku-dai", "kobe",
                  "hokudai-suisen", "tohoku-suisen", "kobe-suisen"],
    },
    {
        "label": "その他単独大学",
        "heading": "単独大学は、一般と推薦の対策を並べて比べる",
        "names": {
            "dokkyo": "獨協大学の専門対策",
            "icu": "国際基督教大学の専門対策",
            "tokyo-rika": "東京理科大学の専門対策",
            "tokyo-gakugei": "東京学芸大学の専門対策",
            "ochanomizu": "お茶の水女子大学の専門対策",
            "dokkyo-suisen": "獨協大学の推薦対策",
            "icu-suisen": "国際基督教大学の推薦対策",
            "tokyo-rika-suisen": "東京理科大学の推薦対策",
            "tokyo-gakugei-suisen": "東京学芸大学の推薦対策",
            "ochanomizu-suisen": "お茶の水女子大学の推薦対策",
        },
        "order": ["dokkyo", "icu", "tokyo-rika", "tokyo-gakugei", "ochanomizu",
                  "dokkyo-suisen", "icu-suisen", "tokyo-rika-suisen",
                  "tokyo-gakugei-suisen", "ochanomizu-suisen"],
    },
    {
        "label": "関西私大の推薦",
        "heading": "関西私大の推薦は、志望校どうしの条件を並べて比べる",
        "names": {
            "kindai-suisen": "近畿大学の推薦対策",
            "konan-suisen": "甲南大学の推薦対策",
            "ryukoku-suisen": "龍谷大学の推薦対策",
            "kyoto-sangyo-suisen": "京都産業大学の推薦対策",
        },
        "order": ["kindai-suisen", "konan-suisen", "ryukoku-suisen", "kyoto-sangyo-suisen"],
    },
]

def lead(group, slug):
    label = group["label"]
    if slug.endswith("-suisen"):
        return f"{label}の推薦対策は、一般選抜の対策と切り離さず、志望校どうしの条件を並べて比べることが結論です。推薦の条件は大学・学部で異なるため、このページの大学だけでなく、他の各大学の一般・推薦ページも併願設計の参考として確認してください。"
    return f"{label}の対策は、一般選抜だけでなく推薦選抜の受け皿も含めて志望校どうしを並べて比べることが結論です。一般の対策ページと推薦の対策ページを行き来して確認すると、併願設計と準備の優先順位が立てやすくなります。"

def sec(group, slug):
    names = group["names"]
    links = "、".join(
        f'<a href="/specialty/{o}/">{names[o]}</a>' for o in group["order"] if o != slug)
    return (f'<section class="r122-section"><h2>{group["heading"]}</h2>'
            f'<p>{lead(group, slug)}</p>'
            f'<p>関連する対策ページは {links} です。各大学の配点・推薦条件や出願条件は学部・年度で異なるため、募集要項での確認が前提です。 {TAIL}')

for group in GROUPS:
    for slug in group["order"]:
        f = P / "specialty" / slug / "index.html"
        if not f.exists():
            print("missing", slug); continue
        s = f.read_text()
        if "r122-section" in s:
            print("skip (already)", slug); continue
        i = s.find('<section id="faq"')
        if i < 0:
            i = s.find('<section class="faq"')
        if i < 0:
            print("no anchor", slug); continue
        f.write_text(s[:i] + sec(group, slug) + s[i:])
        print("added r122 section", slug)
