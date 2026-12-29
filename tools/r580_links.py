#!/usr/bin/env python3
"""r580: 被リンク2件帯6件（共通テスト系6件）への文脈リンク補完。冪等。
関連の強いページから各+2を配線する。数値・実績の新規主張は入れない。"""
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
L = "受験の進め方に迷う方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。"
L2 = "一人で抱え込まず、まずは状況を聞かせてください。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。"
TARGETS = {
    "chokuzen3": ("/kyotsu/2027-chokuzen-3days-check/", "共通テスト2027 直前3日間の最終確認リスト", "直前3日間で確認すべき項目と当日の流れを確認する"),
    "jikosaiten": ("/kyotsu/2027-jiko-saiten-after-niji/", "共通テスト2027 自己採点後から2次試験の挽回法", "自己採点の結果を踏まえて出願と二次対策へ切り替える進め方を確認する"),
    "nenmatsu": ("/kyotsu/2027-nenmatsu-nenshi-plan/", "共通テスト2027 年末年始の過ごし方と直前計画", "年末年始の学習計画と直前期の過ごし方を確認する"),
    "tojitsu": ("/kyotsu/2027-tojitsu-jikanwari-shuchu/", "共通テスト2027 当日の休み時間・切り替え術", "科目間の休み時間の使い方と気持ちの切り替え方を確認する"),
    "joho1": ("/kyotsu/joho1-chokuzen-taisaku/", "共通テスト情報Iの直前対策（頻出分野と時間配分）", "情報Iの頻出分野の確認と時間配分の進め方を確認する"),
    "tsuishi": ("/kyotsu/tsuishi-jouken-tetsuzuki/", "共通テスト追試験の条件と申請手順", "体調不良時などに追試験の条件と申請の流れを確認する"),
}
BODY = "関連するテーマも、全体の計画の中に位置づけておくことが大切です。{label}をまとめました。"
SOURCES = {
    "chokuzen3": [
        ("kyotsu/honban-mental-sleep/index.html", "本番の緊張対策とあわせて、直前3日間の最終確認も済ませておく", BODY),
        ("study-guides/kyotsu-test-last-week/index.html", "直前1週間の過ごし方とあわせて、直前3日間の確認リストも確認しておく", BODY),
    ],
    "jikosaiten": [
        ("kyotsu/jiko-saiten-border-mikata/index.html", "自己採点ボーダーの見方とあわせて、自己採点後から二次試験への挽回法も確認しておく", BODY),
        ("kyotsu/saiten-go-1w-koudou/index.html", "自己採点後1週間の行動計画とあわせて、二次試験への挽回法も確認しておく", BODY),
    ],
    "nenmatsu": [
        ("study-guides/kyotsu-2027-last-month-subjects/index.html", "残り1か月の科目別対策とあわせて、年末年始の過ごし方と直前計画も確認しておく", BODY),
        ("study-guides/chokuzen-1kagetsu-yuusenjunni/index.html", "直前期1か月の優先順位とあわせて、年末年始の計画も確認しておく", BODY),
    ],
    "tojitsu": [
        ("study-guides/kyotsu-kyukei-jikan/index.html", "当日の休み時間の使い方とあわせて、切り替え術も確認しておく", BODY),
        ("study-guides/kyotsu-tojitsu-trouble/index.html", "当日のトラブル対処とあわせて、休み時間の切り替え術も確認しておく", BODY),
    ],
    "joho1": [
        ("study-guides/joho-1-chokuzen/index.html", "情報Iの直前対策とあわせて、頻出分野と時間配分のコツも確認しておく", BODY),
        ("study-guides/joho-1-taisaku/index.html", "情報Iの対策全般とあわせて、直前対策の進め方も確認しておく", BODY),
    ],
    "tsuishi": [
        ("study-guides/kesseki-tsuishiken/index.html", "欠席・追試験の扱いとあわせて、共通テスト追試験の条件と手順も確認しておく", BODY),
        ("study-guides/kyotsu-taicho-furyo/index.html", "直前に体調を崩した場合の判断とあわせて、追試験の条件と手順も確認しておく", BODY),
    ],
}
SECTIONS = []
for slug, (href, label, desc) in TARGETS.items():
    for i, (src, h2t, bodyt) in enumerate(SOURCES[slug]):
        lead = L if i == 0 else L2
        tag = "a" if i == 0 else "b"
        SECTIONS.append((src, sec(f"r580-{slug}-{tag}", h2t, bodyt.format(label=label), href, label, desc, lead)))
ANCHORS = ['<section id="faq">', '<section style="margin:2rem 0;"><h2>よくある質問</h2>', '<section><h2>よくある質問（FAQ）</h2>', '<section><h2>よくある質問</h2>', '<section class="wave-f-related">', '<!-- r400:wave-f --><section class="wave-f-related">']
def add_section(rel, section):
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    sec_id = section.split('<section id="')[1].split('"')[0]
    if sec_id in s:
        print(f"{rel}: already present, skip"); return 0
    href = section.split('<li><a href="')[1].split('"')[0]
    assert f'href="{href}"' not in s, f"{rel}: already links to {href}"
    for anchor in ANCHORS:
        if s.count(anchor) == 1:
            s = s.replace(anchor, section.lstrip("\n") + anchor, 1)
            p.write_text(s, encoding="utf-8")
            print(f"{rel}: inserted {sec_id}"); return 1
    raise AssertionError(f"{rel}: no unique anchor found counts={[s.count(a) for a in ANCHORS]}")
if __name__ == "__main__":
    total = 0
    for rel, section in SECTIONS:
        total += add_section(rel, section)
    print("total changes:", total)
