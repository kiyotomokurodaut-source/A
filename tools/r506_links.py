#!/usr/bin/env python3
"""r506: 被リンク最弱ページの全数再計測にもとづく弱リンク補完・第3ラウンド（r494・r499の続き）。冪等。
対象6件（kesseki-tsuishiken 3件、kyotsu-ato-tsuika-shutsugan 3件、nyugaku-jitai 3件、
suberidome-nashi リンク元6件、keio-hiyo 7件、nitto-sankin-hoshiki 7件。r494・r499補完済み
各6件・/404.html・/business/ai-training/ は対象外）へ、強い関連ページ12件から文脈リンク節を
新設し各+2を配線する。数値・実績の新規主張は入れない。"""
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
KES = ("/study-guides/kesseki-tsuishiken/", "体調不良・インフルエンザで受験できないとき", "追試験と欠席の扱いの確認手順")
TUIKA = ("/study-guides/kyotsu-ato-tsuika-shutsugan/", "共通テスト後の追加出願", "まだ間に合う出願の増やし方と判断基準")
JITAI = ("/study-guides/nyugaku-jitai/", "合格後の入学辞退の手続き", "連絡の進め方と入学金の扱い")
NASHI = ("/study-guides/suberidome-nashi/", "滑り止めなしの受験", "成立する条件と危ない条件")
KEIOHIYO = ("/specialty/keio-hiyo/", "慶應義塾大学の受験にかかる費用", "親が確認する総額と内訳")
HOSHIKI = ("/specialty/nitto-sankin-hoshiki/", "日東駒専・産近甲龍で数学なし・2教科で受けられる方式", "少科目で受けられる入試方式の整理")

SECTIONS = [
    ("study-guides/kyotsu-zenjitsu-tojitsu/index.html", "r506-zenjitsu-kes",
     sec("r506-zenjitsu-kes", "当日に体調を崩したら：追試験と欠席の扱いも確認を",
         "前日・当日の準備とあわせて、万一体調不良で受けられなくなった場合の扱いも先に知っておくと、当日の判断が慌てません。追試験の申請や欠席時の確認手順を整理しました。",
         *KES, L)),
    ("study-guides/kyotsu-tojitsu-trouble/index.html", "r506-trouble-kes",
     sec("r506-trouble-kes", "体調不良で受けられない場合は、追試験の確認へ",
         "当日のトラブルの中でも、発熱やインフルエンザなどで受験自体が難しくなるケースは、別枠の確認が必要です。追試験の対象や申請の流れ、欠席したときの扱いをまとめました。",
         *KES, L)),
    ("kyotsu/index.html", "r506-kyotsu-tuika",
     sec("r506-kyotsu-tuika", "共通テストが終わったあと：追加出願という選択肢",
         "自己採点の結果を見てから、出願先を増やす判断をする受験生も少なくありません。テスト後にまだ間に合う追加出願の探し方と、増やすかどうかの判断基準をまとめました。",
         *TUIKA, L)),
    ("study-guides/kyotsu-after-switch/index.html", "r506-switch-tuika",
     sec("r506-switch-tuika", "切り替えと並行して：追加出願で受け先を増やす",
         "二次試験への切り替えを進めながら、私立の追加出願で受け先を増やせる場合があります。出願を増やす判断基準と、締切までに確認する手順を整理しました。",
         *TUIKA, L)),
    ("study-guides/heiganko-kimekata/index.html", "r506-kimekata-jitai",
     sec("r506-kimekata-jitai", "併願校が複数受かったら：入学辞退の手続き",
         "併願校の組み立てには、合格後の手続きまで含めておくと安心です。進学先が決まったあとの入学辞退の連絡の進め方と、入学金の扱いをまとめました。",
         *JITAI, L2)),
    ("goukaku-tetsuzuki/index.html", "r506-tetsuzuki-jitai",
     sec("r506-tetsuzuki-jitai", "進学先が変わったら：入学辞退の連絡も手続きのうち",
         "合格後の手続きには、入学を取りやめる場合の連絡も含まれます。辞退の進め方と入学金の扱いを、期限とあわせて確認しておきましょう。",
         *JITAI, L2)),
]

SECTIONS += [
    ("study-guides/suisen-sengan-heigan/index.html", "r506-sengan-nashi",
     sec("r506-sengan-nashi", "専願・併願の組み立てで考える：滑り止めなしは成立するか",
         "推薦の専願と一般の併願をどう組み合わせるかで、安全策の置き方は変わります。滑り止めを置かない受験が成立する条件と、危ない条件を整理しました。",
         *NASHI, L)),
    ("study-guides/kokuritsu-suisen-ippan-heigan/index.html", "r506-kokuhei-nashi",
     sec("r506-kokuhei-nashi", "国公立の推薦・一般の併願と、滑り止めの置き方",
         "国公立を軸にする場合でも、滑り止めをどうするかは早めに決めておく論点です。滑り止めなしの受験が成立する条件と危ない条件を確認してください。",
         *NASHI, L)),
    ("specialty/waseda-hiyou/index.html", "r506-waseda-keiohiyo",
     sec("r506-waseda-keiohiyo", "早稲田とあわせて：慶應の受験費用も総額で確認",
         "私立の併願では、受験料と入学金を含めた総額で比べることが大切です。慶應義塾大学の受験にかかる費用の総額と内訳も、保護者向けに整理しました。",
         *KEIOHIYO, L2)),
    ("hikaku/nenkan-hiyo/index.html", "r506-nenkan-keiohiyo",
     sec("r506-nenkan-keiohiyo", "大学別の費用確認：慶應義塾大学の総額と内訳",
         "年間の費用比較とあわせて、志望校ごとの受験費用そのものも確認しておきましょう。慶應義塾大学について、受験にかかる費用の総額と内訳をまとめました。",
         *KEIOHIYO, L2)),
    ("specialty/anaba-shihyo/index.html", "r506-shihyo-hoshiki",
     sec("r506-shihyo-hoshiki", "日東駒専・産近甲龍の少科目方式も穴場指標の対象です",
         "穴場度は大学群ごとに測ります。日東駒専・産近甲龍で数学なし・2教科で受けられる方式を整理したページも、あわせて確認してください。",
         *HOSHIKI, L)),
    ("study-guides/nyushi-hoshiki-erabikata/index.html", "r506-erabikata-hoshiki",
     sec("r506-erabikata-hoshiki", "方式の選び方：日東駒専・産近甲龍の少科目方式",
         "教科数が少ない方式は、選び方次第で負担を大きく下げられます。日東駒専・産近甲龍で数学なし・2教科で受けられる方式を一覧にしました。",
         *HOSHIKI, L)),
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
