#!/usr/bin/env python3
"""r549: 被リンク最弱ページの文脈リンク補完・第21ラウンド（r547の続き）。冪等。
全数再計測で被リンク6件×2・7件×4の6件を選定：
futoko-shogakusei-benkyo(6)、koukou-kakomon-tsukaikata(6)、futoko-koukou-chutai(7)、
kesseki-tsuishiken(7)、kyotsu-tokei(7)、shin-kou3-nenkan-keikaku(7)。
関連ページ12件から文脈リンク節を新設し各+2（計12リンク）を配線する。
数値・実績の新規主張は入れない。制度事項は要項確認の留保付き一般論のみ。"""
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

SHOGAKU = ("/study-guides/futoko-shogakusei-benkyo/", "不登校の小学生の勉強", "遅れの見取り方と中学進学への備え")
KOUKAKO = ("/study-guides/koukou-kakomon-tsukaikata/", "高校受験の過去問の使い方", "始める時期・解く年数・解き直しの手順")
CHUTAI = ("/study-guides/futoko-koukou-chutai/", "高校を中退したら大学受験はどうなる", "高卒認定・通信制編入・再入学の選択肢")
KESSEKI = ("/study-guides/kesseki-tsuishiken/", "体調不良で受験できないときの追試験と欠席の扱い", "確認手順と大学・学校への連絡の進め方")
TOKEI = ("/study-guides/kyotsu-tokei/", "共通テストの時計ルール", "試験室に時計はない前提の時間管理")
SHINKOU3 = ("/study-guides/shin-kou3-nenkan-keikaku/", "新高3の年間計画の立て方", "本番から逆算して作る受験勉強の進め方")

SECTIONS = [
    ("study-guides/futoko-juku-erabi/index.html",
     sec("r549-jukuerabi-shogaku", "不登校の塾選びでは、小学生の段階での遅れの見取り方も確認しておく",
         "不登校のお子さんの塾選びを考えるときは、学年によって確認すべき点が変わります。小学生では遅れをどう見取り、中学進学へどう備えるかをまとめました。",
         *SHOGAKU, L)),
    ("study-guides/futoko-oya-benkyo-kakawari/index.html",
     sec("r549-oya-shogaku", "保護者の関わり方は、小学生の勉強の遅れの見取り方と合わせて考える",
         "不登校のお子さんの勉強への関わり方は、遅れの量ではなく今どこまで戻ればよいかを見取ることから始まります。小学生の見取り方と中学進学への備えを整理しました。",
         *SHOGAKU, L2)),
    ("study-guides/kakomon-nannenbun-yarubeki/index.html",
     sec("r549-nannen-kouko", "過去問を何年分解くかは、高校受験での使い方全体の中で決める",
         "過去問の年数は、始める時期や解き直しの手順とセットで決めると無理がありません。高校受験の過去問の使い方を、時期・年数・解き直しの順でまとめました。",
         *KOUKAKO, L)),
    ("study-guides/kakomon-tensuu-kiroku-houhou/index.html",
     sec("r549-kiroku-kouko", "過去問の点数の記録は、高校受験の使い方の手順とつなげて残す",
         "解いた過去問の点数を記録する方法は、解き直しまで含めた使い方の流れの中で決めると続けやすくなります。高校受験での始める時期・年数・解き直しの手順を整理しました。",
         *KOUKAKO, L2)),
    ("study-guides/futoko-teijisei-koukou/index.html",
     sec("r549-teiji-chutai", "定時制高校を調べる過程で、高校中退後の大学受験の選択肢も知っておく",
         "進路の選択肢を広く調べる際は、高校を中退した場合に大学受験へどうつなげるか（高卒認定・通信制編入・再入学）もあわせて知っておくと判断材料が増えます。",
         *CHUTAI, L)),
    ("study-guides/futoko-shusseki-atsukai/index.html",
     sec("r549-shusseki-chutai", "出席扱いの確認とあわせて、高校中退後の進路の選択肢も押さえておく",
         "不登校の出席や単位の扱いを確認する過程で、在籍の形そのものを見直す選択肢が出てくることがあります。高校中退後の大学受験へのつなげ方をまとめました。",
         *CHUTAI, L2)),
    ("honban/tojitsu-nagare/index.html",
     sec("r549-tojitsu-kesseki", "当日の流れを確認したら、体調不良で受けられない場合の扱いも知っておく",
         "入試当日の流れを押さえる際は、体調不良やインフルエンザで受験できない場合の追試験・欠席の扱いの確認手順もあわせて知っておくと、万一のときに慌てません。扱いは大学・学校ごとに異なるため、募集要項と公式案内で確認してください。",
         *KESSEKI, L)),
    ("honban/suimin/index.html",
     sec("r549-suimin-kesseki", "睡眠を整えても体調を崩すことはあるため、追試験の確認手順も用意しておく",
         "本番前の睡眠や体調管理を整えていても、当日に受験できない事態は起こり得ます。追試験と欠席の扱いの確認手順を事前に知っておくことが、そのまま安心材料になります。詳細は各大学・学校の募集要項で確認してください。",
         *KESSEKI, L2)),
    ("study-guides/kyotsu-jiko-saiten-yarikata/index.html",
     sec("r549-saiten-tokei", "自己採点の手順とあわせて、試験室の時計ルールも本番前に確認しておく",
         "共通テストの準備では、自己採点のやり方だけでなく、試験室に時計はない前提でどう時間を見るかも当日の動きを左右します。時計ルールと時間管理の考え方をまとめました。ルールは年度で変わる場合があるため、大学入試センターの公式案内で確認してください。",
         *TOKEI, L)),
    ("study-guides/kyotsu-1month-left/index.html",
     sec("r549-1month-tokei", "残り1か月の対策では、当日の時計ルールに合わせた時間配分の練習も入れる",
         "共通テストまで残り1か月になると、演習の時間配分を本番の条件に寄せることが大切になります。試験室の時計ルールと、当日の時間の見方を確認しておきましょう。ルールは大学入試センターの公式案内が正本です。",
         *TOKEI, L2)),
    ("study-guides/kou3-haru-benkyo/index.html",
     sec("r549-haru-shinkou3", "高3の春の勉強は、新高3の年間計画の中に位置づけて進める",
         "春の勉強は単発の計画ではなく、本番から逆算した年間計画の中に置くと優先順位がぶれません。新高3の年間計画の立て方を手順で整理しました。",
         *SHINKOU3, L)),
    ("study-guides/winter-break-study-plan/index.html",
     sec("r549-winter-shinkou3", "冬休みの計画の先にある、新高3の年間計画も早めに描いておく",
         "冬休みの勉強計画を立てる際は、その先の新高3の1年間をどう逆算して組むかも見通しておくと、春からの動き出しが速くなります。年間計画の立て方をまとめました。",
         *SHINKOU3, L2)),
]

def add_section(rel, section):
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    sec_id = section.split('<section id="')[1].split('"')[0]
    if sec_id in s:
        print(f"{rel}: already present, skip")
        return 0
    href = section.split("<li><a href=\"")[1].split('"')[0]
    assert f'href="{href}"' not in s, f"{rel}: already links to {href}"
    anchor = '<section id="faq">'
    assert s.count(anchor) == 1, f"{rel}: faq anchor count = {s.count(anchor)}"
    s = s.replace(anchor, section.lstrip("\n") + anchor, 1)
    p.write_text(s, encoding="utf-8")
    print(f"{rel}: inserted {sec_id}")
    return 1

if __name__ == "__main__":
    total = 0
    for rel, section in SECTIONS:
        total += add_section(rel, section)
    print("total changes:", total)
