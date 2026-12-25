#!/usr/bin/env python3
"""r487: 被リンク最弱の新規系ガイド6件（不登校模試・グループディスカッション・同日体験・傾斜配点・不合格時保護者・繰り上げ合格）の弱リンク補完。冪等。
r478/r479で新設したページ群が被リンク総数5〜6件で最弱だったため、強い関連ページから文脈リンクを配線する。数値・実績の新規主張は入れない。"""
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
    ("study-guides/futoko-juku-erabi/index.html", "r487-juku-moshi",
     sec("r487-juku-moshi", "不登校・通信制の塾選びで迷う方へ：模試をどう受けるかも先に決めておく",
         "塾を選ぶ段階で、模試を会場で受けるのか、在宅や別室など受けられる形を探すのかも決めておくと、入塾後の計画が立てやすくなります。",
         "/study-guides/futoko-moshi-ukekata/", "不登校・通信制の模試の受け方", "受けられる形の探し方と判定の割り引き方", L)),
    ("study-guides/futoko-mensetsu-tsutaekata/index.html", "r487-mensetsu-moshi",
     sec("r487-mensetsu-moshi", "不登校の経緯の伝え方とあわせて：模試の受け方も早めに整える",
         "面接で経緯をどう伝えるかと同じくらい、模試を受けられる形を早めに整えておくことが受験準備の土台になります。受け方と結果の見方も確認してください。",
         "/study-guides/futoko-moshi-ukekata/", "不登校・通信制の模試の受け方", "受けられる形の探し方と判定の割り引き方", L)),
    ("study-guides/sogogata-yametoke/index.html", "r487-yametoke-gd",
     sec("r487-yametoke-gd", "総合型が向くか迷う方へ：グループディスカッションの実際を知ってから判断する",
         "総合型選抜への不安の多くは、選考の中身が見えないことから来ます。グループディスカッションで何が見られ、どう練習するのかを知ると、向き不向きの判断材料が増えます。",
         "/study-guides/group-discussion-taisaku/", "グループディスカッション対策", "進め方と発言の作り方、練習の進め方", L)),
    ("specialty/suisen/index.html", "r487-suisen-gd",
     sec("r487-suisen-gd", "学校推薦型選抜を考える方へ：集団討論がある方式の備え",
         "推薦入試の中にはグループディスカッション（集団討論）を課す方式があります。出願先にその方式がある場合は、発言の作り方と話し合いを進める練習を早めに始めてください。",
         "/study-guides/group-discussion-taisaku/", "グループディスカッション対策", "進め方と発言の作り方、練習の進め方", L)),
    ("study-guides/kyotsu-2027-yoso/index.html", "r487-yoso-dojitsu",
     sec("r487-yoso-dojitsu", "共通テストの見通しを立てる高2の方へ：同日体験受験で今の位置を測る",
         "出題の見通しとあわせて、高2のうちに本番と同日に同じ問題を解く体験受験をしておくと、残り1年の計画が具体化します。受け方と結果の使い方も確認してください。",
         "/study-guides/kyotsu-dojitsu-taiken/", "共通テスト同日体験受験（高2）", "受け方と結果の活かし方", L)),
    ("study-guides/spring-break-shin-kou3/index.html", "r487-shinkou3-dojitsu",
     sec("r487-shinkou3-dojitsu", "新高3の春休みを迎える方へ：同日体験の結果を春の計画に変える",
         "同日体験受験を受けた方は、その結果を春休みの学習計画に落とし込むところまでが一続きです。結果の使い方を押さえてから計画を立ててください。",
         "/study-guides/kyotsu-dojitsu-taiken/", "共通テスト同日体験受験（高2）", "受け方と結果の活かし方", L)),
    ("study-guides/kyotsu-riyo-nyushi/index.html", "r487-riyo-keisha",
     sec("r487-riyo-keisha", "共通テスト利用入試を考える方へ：傾斜配点の換算まで読んでから比べる",
         "利用入試の有利不利は、素点の合計だけでは判断できません。志望校の傾斜配点に換算してから比べる読み方もあわせて確認してください。",
         "/study-guides/kyotsu-keisha-haiten/", "共通テストの傾斜配点と換算", "自己採点を志望校の物差しに換算する読み方", L)),
    ("study-guides/heigan-kamoku-kyotsu-sekkei/index.html", "r487-sekkei-keisha",
     sec("r487-sekkei-keisha", "併願の科目設計をする方へ：傾斜配点で得意科目の重みが変わる",
         "併願校ごとに傾斜配点が違うと、同じ得意科目でも効き方が変わります。科目設計の前に、配点の換算の仕組みを押さえておいてください。",
         "/study-guides/kyotsu-keisha-haiten/", "共通テストの傾斜配点と換算", "自己採点を志望校の物差しに換算する読み方", L)),
    ("study-guides/gokaku-ari-ronin/index.html", "r487-gokakuari-fugokaku",
     sec("r487-gokakuari-fugokaku", "合格がある状態で浪人を考える保護者の方へ：まず声かけと期限の整理から",
         "進学先がある中での浪人の判断は、家庭内の声かけの整え方が結果を左右します。不合格発表後の対応と次の一手の整理もあわせて確認してください。",
         "/study-guides/parents-fugokaku-taio/", "不合格発表のあと、保護者ができること", "声かけと次の一手の期限順の整理", L)),
    ("study-guides/ronin-handan/index.html", "r487-handan-fugokaku",
     sec("r487-handan-fugokaku", "浪人するかを判断する前に：結果発表直後の家庭での対応を整える",
         "浪人の判断は、結果発表直後の気持ちが落ち着いてからでないと冷静に進めにくいものです。保護者の声かけと次の一手の整理から始めてください。",
         "/study-guides/parents-fugokaku-taio/", "不合格発表のあと、保護者ができること", "声かけと次の一手の期限順の整理", L)),
    ("study-guides/suberidome-nashi/index.html", "r487-nashi-kuriage",
     sec("r487-nashi-kuriage", "滑り止めなしで受ける方へ：繰り上げ合格の連絡の来方を先に知っておく",
         "滑り止めを置かない受験では、補欠・繰り上げの仕組みを知っているかどうかが、発表後の判断の速さを左右します。連絡の来方と待つ間の決め事を確認してください。",
         "/study-guides/kuriage-gokaku/", "繰り上げ合格・補欠合格の仕組み", "連絡の来方と待つ間の判断", L)),
    ("study-guides/gokaku-go-nyugaku-mae/index.html", "r487-nyugakumae-kuriage",
     sec("r487-nyugakumae-kuriage", "入学前の手続きを進める方へ：繰り上げ合格が来た場合の判断も並行して決めておく",
         "入学手続きを進めながら第一志望の繰り上げを待つ場合は、連絡が来たときにすぐ判断できるよう、期限と費用の決め事を先にそろえておくことが大切です。",
         "/study-guides/kuriage-gokaku/", "繰り上げ合格・補欠合格の仕組み", "連絡の来方と待つ間の判断", L)),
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
