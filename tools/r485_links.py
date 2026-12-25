#!/usr/bin/env python3
"""r485: 被リンク最弱の地方オンライン系ページ6件（国公立・京大・離島・進学校・東大・医学部）の弱リンク補完。冪等。
オンライン専業の表記を維持し、所在地・教室は書かない。医学部は二次試験の理科が対象外である旨を明記する。"""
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

L = "地方から大学受験の相談をしたい方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。"
SECTIONS = [
    ("specialty/kokkouritsu/index.html", "r485-kokkouritsu-chiho",
     sec("r485-kokkouritsu-chiho", "地方から国公立大を目指す方へ：オンラインで両立させる進め方",
         "国公立大の対策は、共通テストと二次の両立が要になります。地方からオンラインで進める場合の時間配分の組み方は、地方向けの案内ページでも確認できます。",
         "/chiho-juku/kokkoritsu-online/", "地方から国公立大を目指すオンライン個別指導", "共通テストと二次を両立させる受け方と相談の流れ", L)),
    ("specialty/kyotsu-test/index.html", "r485-kyotsu-chiho-kokkouritsu",
     sec("r485-kyotsu-chiho-kokkouritsu", "地方から共通テストと二次を両立させたい方へ",
         "共通テスト対策を地方から進める方には、国公立大向けのオンライン個別指導の進め方も参考になります。あわせて確認してください。",
         "/chiho-juku/kokkoritsu-online/", "地方から国公立大を目指すオンライン個別指導", "共通テストと二次を両立させる受け方と相談の流れ", L)),
    ("specialty/kyodai/index.html", "r485-kyodai-chiho",
     sec("r485-kyodai-chiho", "地方から京大を目指す方へ：オンラインで記述対策を組む形",
         "京大の記述対策は、地方からでもオンラインで答案添削を受けながら進められます。地方向けの案内ページもあわせて確認してください。",
         "/chiho-juku/kyodai-online/", "地方から京大を目指すオンライン個別指導", "記述対策をオンラインで組む受け方と相談の流れ", L)),
    ("online-juku/index.html", "r485-online-kyodai",
     sec("r485-online-kyodai", "地方から京大を目指す方へ：オンライン塾の使い方",
         "オンライン塾を選ぶ際は、志望校に合わせた使い方まで確認すると判断しやすくなります。地方から京大を目指す方向けのページも参考にしてください。",
         "/chiho-juku/kyodai-online/", "地方から京大を目指すオンライン個別指導", "記述対策をオンラインで組む受け方と相談の流れ", L)),
    ("specialty/todai/index.html", "r485-todai-chiho",
     sec("r485-todai-chiho", "地方から東大を目指す方へ：情報の差を埋める進め方",
         "東大対策は、地方からでも配点と過去問を先に揃え、答案添削をオンラインで受ける形で進められます。地方向けの案内ページもあわせて確認してください。",
         "/chiho-juku/todai-online/", "地方から東大を目指すオンライン個別指導", "情報格差を埋める受け方と相談の流れ", L)),
    ("university-exam/index.html", "r485-daigaku-todai-chiho",
     sec("r485-daigaku-todai-chiho", "地方から東大を目指す方へ：オンラインで進める選択肢",
         "大学受験の進め方を考える際、地方から東大を目指す場合はオンラインで受ける形も選択肢になります。専用ページで進め方を確認してください。",
         "/chiho-juku/todai-online/", "地方から東大を目指すオンライン個別指導", "情報格差を埋める受け方と相談の流れ", L)),
    ("juku/index.html", "r485-juku-ritou",
     sec("r485-juku-ritou", "離島・遠方から塾を探している方へ：オンラインで受ける形",
         "近くに通える塾がない地域でも、オンラインであれば通信環境と時間割を整えて受験勉強を進められます。離島から受ける場合の学習設計も確認してください。",
         "/chiho-juku/ritou-online/", "離島から受けるオンライン受験指導", "環境の差を埋める学習設計と相談の流れ", L)),
    ("online-juku/index.html", "r485-online-ritou",
     sec("r485-online-ritou", "離島からオンライン塾を使う方へ：環境づくりが先",
         "離島からオンライン塾を使う場合は、通信環境と時間割を先に整えることが学力以前の土台になります。専用ページで進め方を確認してください。",
         "/chiho-juku/ritou-online/", "離島から受けるオンライン受験指導", "環境の差を埋める学習設計と相談の流れ", L)),
    ("specialty/kokkouritsu/index.html", "r485-kokkouritsu-shinkoukou",
     sec("r485-kokkouritsu-shinkoukou", "地方の進学校から国公立大を目指す方へ：学校と塾の両立",
         "進学校の課題と塾の計画が重なると、どちらも中途半端になりがちです。学校とオンライン塾を併用する場合の分け方は、進学校向けの案内ページでも確認できます。",
         "/chiho-juku/shinkoukou-online/", "地方の進学校からオンライン塾を併用する進め方", "内申と模試の使い方・両立の相談の流れ", L)),
    ("specialty/kyotsu-test/index.html", "r485-kyotsu-shinkoukou",
     sec("r485-kyotsu-shinkoukou", "進学校で共通テスト対策と学校の勉強を両立させたい方へ",
         "学校の進度が速い進学校では、共通テスト対策をいつ・どこまで塾側で担うかの切り分けが大切です。進学校からオンライン塾を併用する進め方も参考にしてください。",
         "/chiho-juku/shinkoukou-online/", "地方の進学校からオンライン塾を併用する進め方", "内申と模試の使い方・両立の相談の流れ", L)),
    ("specialty/igakubu-juku/index.html", "r485-igakubu-chiho",
     sec("r485-igakubu-chiho", "地方から医学部を目指す方へ：オンラインで進める形（二次の理科は対象外）",
         "医学部対策は、地方からでもオンラインで計画と文系科目・数学を進められます。なお黒田塾の医学部対策は二次試験の理科を除きます。地方向けの案内ページもあわせて確認してください。",
         "/chiho-juku/igakubu-online/", "地方から医学部を目指すオンライン個別指導", "地方から医学部を受ける進め方と相談の流れ", L)),
    ("specialty/igakubu-kokkouritsu/index.html", "r485-igakubu-kokkouritsu-chiho",
     sec("r485-igakubu-kokkouritsu-chiho", "地方から国公立医学部を目指す方へ：オンラインの使い方",
         "国公立医学部を地方から目指す場合、共通テストと二次の配分をオンラインで管理する形もあります。なお黒田塾の医学部対策は二次試験の理科を除きます。地方向けページも参考にしてください。",
         "/chiho-juku/igakubu-online/", "地方から医学部を目指すオンライン個別指導", "地方から医学部を受ける進め方と相談の流れ", L)),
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
