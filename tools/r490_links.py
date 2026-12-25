#!/usr/bin/env python3
"""r490: 共通テスト直前・本番クラスタの被リンク最弱6件（r489新規3ページ＋本番系3ページ）の弱リンク補完。冪等。
強い関連ページから文脈リンク節を新設し、各対象へ+2リンクを配線する。数値・実績の新規主張は入れない。"""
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
SECTIONS = [
    ("study-guides/kyotsu-test-last-week/index.html", "r490-lastweek-tokei",
     sec("r490-lastweek-tokei", "直前1週間は時間管理の型も固める：試験室の時計ルールを確認",
         "直前期の仕上げでは、解く順番だけでなく、時計が使えない前提で時間を区切る型まで決めておくと本番で慌てません。",
         "/study-guides/kyotsu-tokei/", "共通テストの時計ルール", "試験室に時計はない前提の時間管理", L)),
    ("study-guides/kyotsu-test-final-stage/index.html", "r490-finalstage-tokei",
     sec("r490-finalstage-tokei", "直前期の時間配分の最終確認：時計ルールに合わせた区切り方",
         "科目ごとの時間配分は、試験室に時計がない前提で区切り方を決めて初めて本番で使えます。ルール面もあわせて確認してください。",
         "/study-guides/kyotsu-tokei/", "共通テストの時計ルール", "試験室に時計はない前提の時間管理", L)),
    ("study-guides/kyotsu-after-switch/index.html", "r490-switch-saiten",
     sec("r490-switch-saiten", "二次への切り替え判断の前に：自己採点のやり方を手順で固める",
         "共通テスト後の切り替え判断は、自己採点の精度が土台になります。採点ミスを防ぐ手順を先に確認してから判断してください。",
         "/study-guides/kyotsu-jiko-saiten-yarikata/", "共通テスト自己採点のやり方", "解答速報の使い方と採点ミスを防ぐ手順", L)),
    ("study-guides/kyotsu-research-shussan/index.html", "r490-research-saiten",
     sec("r490-research-saiten", "判定資料を見る前に：自己採点の精度を手順で担保する",
         "ボーダーや判定の資料は、自己採点の点数が正確でなければ意味を持ちません。採点の手順とミス防止を先に押さえてください。",
         "/study-guides/kyotsu-jiko-saiten-yarikata/", "共通テスト自己採点のやり方", "解答速報の使い方と採点ミスを防ぐ手順", L)),
    ("study-guides/kyotsu-riyo-nyushi/index.html", "r490-riyo-seiseki",
     sec("r490-riyo-seiseki", "利用入試の出願判断とあわせて：点数がいつ分かるかを知っておく",
         "共通テスト利用入試は、正式な成績通知を待たずに自己採点で出願する仕組みです。通知の仕組みを知ると出願の順番が組みやすくなります。",
         "/study-guides/kyotsu-seiseki-tsuchi/", "共通テストの点数はいつ分かる？", "成績通知の仕組みと自己採点で出願する理由", L)),
    ("study-guides/kyotsu-border-todokanai/index.html", "r490-border-seiseki",
     sec("r490-border-seiseki", "ボーダーと比べる前に：成績通知の仕組みと自己採点の位置づけ",
         "ボーダーとの比較は自己採点の点数で行います。正式な点数がいつ・どう届くのかを知っておくと、出願判断の見通しが立ちます。",
         "/study-guides/kyotsu-seiseki-tsuchi/", "共通テストの点数はいつ分かる？", "成績通知の仕組みと自己採点で出願する理由", L)),
    ("study-guides/kyotsu-zenjitsu-tojitsu/index.html", "r490-zenjitsu-mochimono",
     sec("r490-zenjitsu-mochimono", "前日・当日の流れとあわせて：持ち物リストで最終チェック",
         "当日の動きをイメージできたら、持ち物はリストで機械的に確認するのが確実です。必ず持つ物と安心のために持つ物を分けて点検してください。",
         "/honban/mochimono/", "大学受験当日の持ち物リスト", "必ず持つ物と安心な物", L)),
    ("honban/index.html", "r490-honban-mochimono",
     sec("r490-honban-mochimono", "本番対策の仕上げに：当日の持ち物をリストで点検する",
         "本番直前の準備は、知識の詰め込みより当日の失敗を防ぐ点検が効きます。持ち物リストで抜けを先に潰してください。",
         "/honban/mochimono/", "大学受験当日の持ち物リスト", "必ず持つ物と安心な物", L)),
    ("honban/kinchou/index.html", "r490-kinchou-futsuka",
     sec("r490-kinchou-futsuka", "緊張との付き合い方とあわせて：2日目の切り替え方も先に知る",
         "2日目がある入試では、初日の出来を引きずらない切り替え方が結果を分けます。初日の夜と2日目の朝の過ごし方を先に確認してください。",
         "/honban/futsuka-me/", "大学受験2日目の切り替え方", "初日の夜と2日目朝の過ごし方", L)),
    ("study-guides/kyotsu-tojitsu-trouble/index.html", "r490-trouble-futsuka",
     sec("r490-trouble-futsuka", "当日のトラブル対応とあわせて：2日目への切り替え方",
         "初日にトラブルや手応えの悪さがあっても、2日目の入試は別物として立て直せます。夜と朝の切り替え方を確認してください。",
         "/honban/futsuka-me/", "大学受験2日目の切り替え方", "初日の夜と2日目朝の過ごし方", L)),
    ("honban/mochimono/index.html", "r490-mochimono-taichou",
     sec("r490-mochimono-taichou", "持ち物の準備とあわせて：直前に体調を崩したときの判断も知っておく",
         "当日の持ち物には体調面の備えも含まれます。直前に体調を崩した場合の判断の順番も、慌てる前に知っておいてください。",
         "/honban/taichou/", "大学受験直前に体調を崩したら", "当日の判断の順番", L)),
    ("study-guides/kyotsu-zenjitsu-tojitsu/index.html", "r490-zenjitsu-taichou",
     sec("r490-zenjitsu-taichou", "前日の過ごし方とあわせて：体調を崩したときの判断を先に決める",
         "前日・当日の流れを整える目的は、体調の波があっても判断に迷わないことです。崩したときの判断基準を先に確認してください。",
         "/honban/taichou/", "大学受験直前に体調を崩したら", "当日の判断の順番", L)),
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
