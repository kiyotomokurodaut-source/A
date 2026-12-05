"""r121: 成成明学クラスタ7ページ＋女子大クラスタ7ページ（各 中核4＋推薦3）の相互リンク完成。冪等。
対象KW: #34「学校推薦型選抜 塾」および成成明学・女子大各大学の対策需要。
各節は H2直下結論文の Answer Island 形式。料金・実績・未検証数値の新規主張なし。
配点・推薦条件等の断定は書かず、募集要項での確認を促す形に統一。
"""
import pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "public"
TAIL = '進め方に不安がある場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'

GROUPS = [
    {
        "label": "成成明学",
        "heading": "成成明学は、一般と推薦の対策を並べて比べる",
        "names": {
            "seisei-meigaku": "成成明学の専門対策ハブ",
            "seikei": "成蹊大学の専門対策",
            "seijo": "成城大学の専門対策",
            "meiji-gakuin": "明治学院大学の専門対策",
            "seikei-suisen": "成蹊大学の推薦対策",
            "seijo-suisen": "成城大学の推薦対策",
            "meiji-gakuin-suisen": "明治学院大学の推薦対策",
        },
        "order": ["seisei-meigaku", "seikei", "seijo", "meiji-gakuin",
                  "seikei-suisen", "seijo-suisen", "meiji-gakuin-suisen"],
    },
    {
        "label": "女子大",
        "heading": "女子大は、一般と推薦の対策を並べて比べる",
        "names": {
            "joshi": "女子大の専門対策ハブ",
            "tsuda": "津田塾大学の専門対策",
            "tokyo-joshi": "東京女子大学の専門対策",
            "nihon-joshi": "日本女子大学の専門対策",
            "tsuda-suisen": "津田塾大学の推薦対策",
            "tokyo-joshi-suisen": "東京女子大学の推薦対策",
            "nihon-joshi-suisen": "日本女子大学の推薦対策",
        },
        "order": ["joshi", "tsuda", "tokyo-joshi", "nihon-joshi",
                  "tsuda-suisen", "tokyo-joshi-suisen", "nihon-joshi-suisen"],
    },
]

def lead(group, slug):
    label = group["label"]
    if slug.endswith("-suisen"):
        return f"{label}の推薦対策は、一般選抜の対策と切り離さず、志望校どうしの条件を並べて比べることが結論です。推薦の条件は大学・学部で異なるため、このページの大学だけでなく、他の{label}各大学の一般・推薦ページも併願設計の参考として確認してください。"
    return f"{label}の対策は、一般選抜だけでなく推薦選抜の受け皿も含めて志望校どうしを並べて比べることが結論です。一般の対策ページと推薦の対策ページを行き来して確認すると、併願設計と準備の優先順位が立てやすくなります。"

def sec(group, slug):
    names = group["names"]
    links = "、".join(
        f'<a href="/specialty/{o}/">{names[o]}</a>' for o in group["order"] if o != slug)
    return (f'<section class="r121-section"><h2>{group["heading"]}</h2>'
            f'<p>{lead(group, slug)}</p>'
            f'<p>関連する対策ページは {links} です。各大学の配点・推薦条件や出願条件は学部・年度で異なるため、募集要項での確認が前提です。 {TAIL}')

for group in GROUPS:
    for slug in group["order"]:
        f = P / "specialty" / slug / "index.html"
        if not f.exists():
            print("missing", slug); continue
        s = f.read_text()
        if "r121-section" in s:
            print("skip (already)", slug); continue
        i = s.find('<section id="faq"')
        if i < 0:
            i = s.find('<section class="faq"')
        if i < 0:
            print("no anchor", slug); continue
        f.write_text(s[:i] + sec(group, slug) + s[i:])
        print("added r121 section", slug)
