#!/usr/bin/env python3
"""r484: 被リンク最弱の地域ページ6件（北九州・さいたま大宮・東京対面・多摩・宇都宮・千葉）の弱リンク補完。冪等。
オンライン専業の表記を維持し、所在地・教室は書かない。東京対面は「常設教室なし・出講で応相談」の既存表記に合わせる。"""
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
    ("specialty/kitakyushu-shiritsu/index.html", "r484-kitakyushu-area",
     sec("r484-kitakyushu-area", "北九州市立大学を目指す方へ：地域から受けるオンライン指導の形",
         "北九州市立大学の対策は、通塾の距離に縛られずオンラインで進めることもできます。北九州エリア向けのオンライン個別指導の案内もあわせて確認してください。",
         "/area/kitakyushu/", "北九州で大学受験のオンライン個別指導を探す方へ", "北九州エリア向けの受け方と相談の流れ",
         "北九州から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/kyushu-kogyo/index.html", "r484-kyushu-kogyo-area",
     sec("r484-kyushu-kogyo-area", "九州工業大学を目指す方へ：北九州エリア向けの案内も確認を",
         "九州工業大学の対策を地域から進める方には、オンラインで受けられる北九州エリア向けの案内も参考になります。あわせて確認してください。",
         "/area/kitakyushu/", "北九州で大学受験のオンライン個別指導を探す方へ", "北九州エリア向けの受け方と相談の流れ",
         "北九州から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/saitama/index.html", "r484-saitama-omiya-area",
     sec("r484-saitama-omiya-area", "埼玉大学を目指す方へ：さいたま・大宮エリア向けの案内",
         "埼玉大学の対策は、通塾の距離に縛られずオンラインで進めることもできます。さいたま・大宮エリア向けのオンライン個別指導の案内もあわせて確認してください。",
         "/area/saitama-omiya/", "さいたま・大宮で大学受験のオンライン個別指導を探す方へ", "さいたま・大宮エリア向けの受け方と相談の流れ",
         "さいたま・大宮から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/saitama-kyoyo/index.html", "r484-saitama-kyoyo-area",
     sec("r484-saitama-kyoyo-area", "埼玉大学の教養系を目指す方へ：地域向けの案内も確認を",
         "埼玉大学の対策を地域から進める方には、オンラインで受けられるさいたま・大宮エリア向けの案内も参考になります。あわせて確認してください。",
         "/area/saitama-omiya/", "さいたま・大宮で大学受験のオンライン個別指導を探す方へ", "さいたま・大宮エリア向けの受け方と相談の流れ",
         "さいたま・大宮から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/bunkyo/index.html", "r484-bunkyo-taimen",
     sec("r484-bunkyo-taimen", "文京区周辺の方へ：都内で対面も相談できる形",
         "黒田塾はオンラインが中心で、常設の教室はありません。都内での対面は出講の形で応相談です。詳しくは東京対面の案内ページを確認してください。",
         "/area/tokyo-taimen/", "都内で対面もできるオンライン塾の案内", "対面の形（出講・応相談）とオンラインの進め方",
         "都内で対面も含めて相談したい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/tokyo/index.html", "r484-tokyo-taimen",
     sec("r484-tokyo-taimen", "東京都内の方へ：オンライン中心で、対面は出講で応相談",
         "東京都内から受ける場合も進め方はオンラインが中心で、常設の教室はありません。都内での対面は出講の形で応相談です。東京対面の案内ページもあわせて確認してください。",
         "/area/tokyo-taimen/", "都内で対面もできるオンライン塾の案内", "対面の形（出講・応相談）とオンラインの進め方",
         "都内で対面も含めて相談したい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/tokyo-toritsu/index.html", "r484-toritsu-tama",
     sec("r484-toritsu-tama", "東京都立大学を目指す方へ：多摩地域向けの案内も確認を",
         "東京都立大学の対策を多摩地域から進める方には、オンラインで受けられる多摩地域向けの案内も参考になります。あわせて確認してください。",
         "/area/tokyo-tama/", "多摩地域で大学受験のオンライン個別指導を探す方へ", "多摩地域向けの受け方と相談の流れ",
         "多摩地域から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("area/tokyo-23ku/index.html", "r484-23ku-tama",
     sec("r484-23ku-tama", "多摩地域の方へ：23区外から受けるオンライン個別指導",
         "多摩地域から大学受験に取り組む場合、教室への移動なしで受けられるオンライン個別指導も選択肢になります。多摩地域向けページで進め方を確認してください。",
         "/area/tokyo-tama/", "多摩地域で大学受験のオンライン個別指導を探す方へ", "多摩地域向けの受け方と相談の流れ",
         "多摩地域から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/utsunomiya/index.html", "r484-utsunomiya-area",
     sec("r484-utsunomiya-area", "宇都宮大学を目指す方へ：地域から受けるオンライン指導の形",
         "宇都宮大学の対策は、通塾の距離に縛られずオンラインで進めることもできます。宇都宮エリア向けのオンライン個別指導の案内もあわせて確認してください。",
         "/area/utsunomiya/", "宇都宮で大学受験のオンライン個別指導を探す方へ", "宇都宮エリア向けの受け方と相談の流れ",
         "宇都宮から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/utsunomiya-daigaku-ko/index.html", "r484-utsunomiya-ko-area",
     sec("r484-utsunomiya-ko-area", "宇都宮大学の工学系を目指す方へ：地域向けの案内も確認を",
         "宇都宮大学の対策を地域から進める方には、オンラインで受けられる宇都宮エリア向けの案内も参考になります。あわせて確認してください。",
         "/area/utsunomiya/", "宇都宮で大学受験のオンライン個別指導を探す方へ", "宇都宮エリア向けの受け方と相談の流れ",
         "宇都宮から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/chiba/index.html", "r484-chiba-area",
     sec("r484-chiba-area", "千葉大学を目指す方へ：地域から受けるオンライン指導の形",
         "千葉大学の対策は、通塾の距離に縛られずオンラインで進めることもできます。千葉エリア向けのオンライン個別指導の案内もあわせて確認してください。",
         "/area/chiba/", "千葉で大学受験のオンライン個別指導を探す方へ", "千葉エリア向けの受け方と相談の流れ",
         "千葉から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
    ("specialty/chiba-eigo/index.html", "r484-chiba-eigo-area",
     sec("r484-chiba-eigo-area", "千葉大学の英語対策を進める方へ：地域向けの案内も確認を",
         "千葉大学の英語対策を地域から進める方には、オンラインで受けられる千葉エリア向けの案内も参考になります。あわせて確認してください。",
         "/area/chiba/", "千葉で大学受験のオンライン個別指導を探す方へ", "千葉エリア向けの受け方と相談の流れ",
         "千葉から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。")),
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
