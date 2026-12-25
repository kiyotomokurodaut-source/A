#!/usr/bin/env python3
"""r483: 被リンク最弱の地域ページ6件（広島・名古屋・札幌・静岡・新潟・岡山）の弱リンク補完。冪等。
オンライン専業の表記を維持し、所在地・教室は書かない。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

def sec(sec_id, h2, body, href, label, desc, lead):
    return f"""
<section id="{sec_id}"><h2>{h2}</h2>
<p>{body}</p>
<ul>
<li><a href="{href}">{label}</a>｜{desc}</li>
</ul>
""" + CTA.format(lead=lead) + """
</section>
"""

SECTIONS = [
    ("specialty/hiroshima-daigaku/index.html", "r483-hiroshima-daigaku-area",
     sec("r483-hiroshima-daigaku-area", "広島大学を目指す方へ：地域から受けるオンライン指導の形",
         "広島大学の対策は、通塾の距離に縛られずオンラインで進めることもできます。広島エリア向けのオンライン個別指導の案内もあわせて確認してください。",
         "/area/hiroshima/", "広島で大学受験のオンライン個別指導を探す方へ", "広島エリア向けの受け方と相談の流れ",
         "広島から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/hiroshima/index.html", "r483-hiroshima-area",
     sec("r483-hiroshima-area", "広島の受験生へ：オンラインで受ける個別指導という選択肢",
         "広島県内から大学受験に取り組む場合、教室への移動なしで受けられるオンライン個別指導も選択肢になります。広島エリア向けページで進め方を確認してください。",
         "/area/hiroshima/", "広島で大学受験のオンライン個別指導を探す方へ", "広島エリア向けの受け方と相談の流れ",
         "広島から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/nagoya/index.html", "r483-nagoya-area",
     sec("r483-nagoya-area", "名古屋の受験生へ：オンラインで受ける個別指導という選択肢",
         "名古屋エリアから大学受験に取り組む場合、教室への移動なしで受けられるオンライン個別指導も選択肢になります。名古屋エリア向けページで進め方を確認してください。",
         "/area/nagoya/", "名古屋で大学受験のオンライン個別指導を探す方へ", "名古屋エリア向けの受け方と相談の流れ",
         "名古屋から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/nagoya-sugaku/index.html", "r483-nagoya-sugaku-area",
     sec("r483-nagoya-sugaku-area", "名古屋で数学対策を進める方へ：地域向けの案内も確認を",
         "名古屋大学の数学対策を地域から進める方には、オンラインで受けられる名古屋エリア向けの案内も参考になります。あわせて確認してください。",
         "/area/nagoya/", "名古屋で大学受験のオンライン個別指導を探す方へ", "名古屋エリア向けの受け方と相談の流れ",
         "名古屋から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/hokudai/index.html", "r483-hokudai-sapporo",
     sec("r483-hokudai-sapporo", "北海道大学を目指す方へ：札幌から受けるオンライン指導の形",
         "北海道大学の対策は、通塾の距離に縛られずオンラインで進めることもできます。札幌エリア向けのオンライン個別指導の案内もあわせて確認してください。",
         "/area/sapporo/", "札幌で大学受験のオンライン個別指導を探す方へ", "札幌エリア向けの受け方と相談の流れ",
         "札幌から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/hokkaido/index.html", "r483-hokkaido-sapporo",
     sec("r483-hokkaido-sapporo", "北海道の受験生へ：札幌エリア向けのオンライン案内",
         "北海道内から大学受験に取り組む場合、教室への移動なしで受けられるオンライン個別指導も選択肢になります。札幌エリア向けページで進め方を確認してください。",
         "/area/sapporo/", "札幌で大学受験のオンライン個別指導を探す方へ", "札幌エリア向けの受け方と相談の流れ",
         "札幌から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/shizuoka-daigaku/index.html", "r483-shizuoka-daigaku-area",
     sec("r483-shizuoka-daigaku-area", "静岡大学を目指す方へ：地域から受けるオンライン指導の形",
         "静岡大学の対策は、通塾の距離に縛られずオンラインで進めることもできます。静岡エリア向けのオンライン個別指導の案内もあわせて確認してください。",
         "/area/shizuoka/", "静岡で大学受験のオンライン個別指導を探す方へ", "静岡エリア向けの受け方と相談の流れ",
         "静岡から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/shizuoka/index.html", "r483-shizuoka-area",
     sec("r483-shizuoka-area", "静岡の受験生へ：オンラインで受ける個別指導という選択肢",
         "静岡県内から大学受験に取り組む場合、教室への移動なしで受けられるオンライン個別指導も選択肢になります。静岡エリア向けページで進め方を確認してください。",
         "/area/shizuoka/", "静岡で大学受験のオンライン個別指導を探す方へ", "静岡エリア向けの受け方と相談の流れ",
         "静岡から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/niigata-daigaku/index.html", "r483-niigata-daigaku-area",
     sec("r483-niigata-daigaku-area", "新潟大学を目指す方へ：地域から受けるオンライン指導の形",
         "新潟大学の対策は、通塾の距離に縛られずオンラインで進めることもできます。新潟エリア向けのオンライン個別指導の案内もあわせて確認してください。",
         "/area/niigata/", "新潟で大学受験のオンライン個別指導を探す方へ", "新潟エリア向けの受け方と相談の流れ",
         "新潟から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/niigata/index.html", "r483-niigata-area",
     sec("r483-niigata-area", "新潟の受験生へ：オンラインで受ける個別指導という選択肢",
         "新潟県内から大学受験に取り組む場合、教室への移動なしで受けられるオンライン個別指導も選択肢になります。新潟エリア向けページで進め方を確認してください。",
         "/area/niigata/", "新潟で大学受験のオンライン個別指導を探す方へ", "新潟エリア向けの受け方と相談の流れ",
         "新潟から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/okayama-daigaku/index.html", "r483-okayama-daigaku-area",
     sec("r483-okayama-daigaku-area", "岡山大学を目指す方へ：地域から受けるオンライン指導の形",
         "岡山大学の対策は、通塾の距離に縛られずオンラインで進めることもできます。岡山エリア向けのオンライン個別指導の案内もあわせて確認してください。",
         "/area/okayama/", "岡山で大学受験のオンライン個別指導を探す方へ", "岡山エリア向けの受け方と相談の流れ",
         "岡山から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/okayama/index.html", "r483-okayama-area",
     sec("r483-okayama-area", "岡山の受験生へ：オンラインで受ける個別指導という選択肢",
         "岡山県内から大学受験に取り組む場合、教室への移動なしで受けられるオンライン個別指導も選択肢になります。岡山エリア向けページで進め方を確認してください。",
         "/area/okayama/", "岡山で大学受験のオンライン個別指導を探す方へ", "岡山エリア向けの受け方と相談の流れ",
         "岡山から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
]

def add_section(rel, sec_id, section):
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    if sec_id in s:
        print(f"{rel}: already present, skip")
        return 0
    anchor = '<section id="faq">'
    assert s.count(anchor) == 1, f"{rel}: faq anchor count = {s.count(anchor)}"
    s = s.replace(anchor, section.lstrip("\n") + anchor, 1)
    p.write_text(s, encoding="utf-8")
    print(f"{rel}: inserted {sec_id}")
    return 1

if __name__ == "__main__":
    total = 0
    for rel, sec_id, section in SECTIONS:
        total += add_section(rel, sec_id, section)
    print("total changes:", total)
