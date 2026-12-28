#!/usr/bin/env python3
"""r553: 被リンク最弱ページの文脈リンク補完・第24ラウンド（r552の続き）。冪等。
全数再計測で被リンク7件帯から過去ラウンド未対象の6件を選定：
chugaku-gakko-erabi、chugaku-heigan-kumiawase、chugaku-sansu-shingakunen-tenken、
parents-chu3-haru、rika-kiso-erabikata、shakaijin-dokugaku-tsuzukanai。
関連ページ12件から文脈リンク節を新設し各+2（計12リンク）を配線する。
数値・実績の新規主張は入れない。"""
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

GAKKO = ("/study-guides/chugaku-gakko-erabi/", "中学受験の学校選びの進め方", "見学・説明会の使い方と決める順番")
HEIGAN = ("/study-guides/chugaku-heigan-kumiawase/", "中学受験の併願の組み方", "第一志望を軸にした日程の作り方")
SANSU = ("/study-guides/chugaku-sansu-shingakunen-tenken/", "中学受験の算数、新学年前の総点検", "新小5・新小6の確認単元")
CHU3HARU = ("/study-guides/parents-chu3-haru/", "中3の春に保護者が確認すること", "受験までの見通しと費用")
RIKA = ("/study-guides/rika-kiso-erabikata/", "理科基礎の選び方", "4科目から2科目を決める3つの基準")
SHAKAIJIN = ("/study-guides/shakaijin-dokugaku-tsuzukanai/", "社会人の独学が続かない理由", "やめ時ではなく直し方で考える")

SECTIONS = [
    ("study-guides/chugaku-sho5-maniau/index.html",
     sec("r553-sho5-gakko", "偏差値の見方とあわせて、学校選びの進め方も順番を決めておく",
         "偏差値は学校選びの一つの物差しですが、見学や説明会で何を確認し、どの順番で候補を絞るかを決めておかないと、数値だけで振り回されやすくなります。学校選びの進め方を整理しました。",
         *GAKKO, L)),
    ("study-guides/chugaku-shingakunen-saisho-1kagetsu/index.html",
     sec("r553-1kagetsu-gakko", "学年別の親の役割の中でも、学校選びは早めに進め方を共有しておく",
         "学校選びは親子で温度差が出やすいテーマです。見学・説明会の使い方と、候補を決める順番を先に共有しておくと、学年が上がってからの慌てが減ります。",
         *GAKKO, L2)),
    ("juku/sho4/index.html",
     sec("r553-sho4-heigan", "小5からの進め方を考える際に、併願の組み方の全体像も先に見ておく",
         "残り期間の計画と並行して、第一志望を軸に併願の日程をどう組むかの全体像を早めに知っておくと、出願期の判断がぶれにくくなります。併願の組み方を整理しました。",
         *HEIGAN, L)),
    ("study-guides/chugaku-shingakunen-junbi/index.html",
     sec("r553-junbi-heigan", "小4の準備の段階から、併願は第一志望を軸に組むものだと知っておく",
         "併願の組み方は受験直前に考えるものではなく、第一志望を軸にした日程の作り方を早めに知っておくことで、学年ごとの準備の置き方が変わります。",
         *HEIGAN, L2)),
    ("juku/sho4/index.html",
     sec("r553-sho4-sansu", "新学年の準備では、算数の総点検で確認単元を先に洗い出す",
         "新学年の準備は、算数のどの単元が抜けているかを総点検してから始めると、最初の1か月の進め方が決めやすくなります。新小5・新小6の確認単元を整理しました。",
         *SANSU, L)),
    ("study-guides/chugaku-shingakunen-saisho-1kagetsu/index.html",
     sec("r553-1kagetsu-sansu", "新学年最初の1か月の調整材料として、算数の総点検の結果も使う",
         "最初の1か月の調整は、算数の総点検で見つかった弱点単元を材料にすると優先順位が付けやすくなります。確認単元の洗い出し方をまとめました。",
         *SANSU, L2)),
    ("study-guides/koukou-shin-chu3-haruyasumi/index.html",
     sec("r553-haruyasumi-chu3haru", "新中3の春休みの計画とあわせて、保護者が春に確認することも揃えておく",
         "春休みの総復習の計画と並行して、保護者が受験までの見通しと費用を春のうちに確認しておくと、家庭内での役割分担が早めに固まります。",
         *CHU3HARU, L)),
    ("study-guides/parents-kou2-haru/index.html",
     sec("r553-kou2haru-chu3haru", "中3の1年の流れを見る前に、春の時点で保護者が確認する起点を押さえる",
         "年間の節目を追う前に、春の時点で保護者が何を確認しておくかという起点を押さえておくと、各節目での判断がしやすくなります。見通しと費用の確認点を整理しました。",
         *CHU3HARU, L2)),
    ("kyotsu/rika/index.html",
     sec("r553-kyotsurika-rikakiso", "理系の理科選択の前に、理科基礎2科目の決め方も基準を持っておく",
         "理科の選択は、発展科目の前に理科基礎をどの2科目にするかという段階があります。4科目から2科目を決める3つの基準を整理しました。",
         *RIKA, L)),
    ("kyotsu/index.html",
     sec("r553-kyotsu-rikakiso", "共通テスト理科の対策は、理科基礎の選び方から組み立てる",
         "共通テストの理科は、理科基礎で受験する場合は科目の選び方自体が得点の安定に直結します。4科目から2科目を決める基準を先に確認してください。",
         *RIKA, L2)),
    ("study-guides/shakaijin-shikaku-ryoritsu/index.html",
     sec("r553-shikaku-tsuzukanai", "学び直しの目標設定とあわせて、独学が続かない理由の直し方も知っておく",
         "目標を決めても続かなければ意味がありません。社会人の独学が続かない理由を、やめ時ではなく直し方の観点で整理しました。",
         *SHAKAIJIN, L)),
    ("study-guides/benkyo-tsuzukanai/index.html",
     sec("r553-tsuzukanai-tsuzukanai", "資格勉強との両立が崩れそうなときは、続かない理由の切り分けから始める",
         "両立の計画が崩れる原因は、時間の不足だけとは限りません。独学が続かない理由を切り分けて直す考え方をまとめました。",
         *SHAKAIJIN, L2)),
]

def add_section(rel, section):
    p = PUB / rel
    s = p.read_text(encoding="utf-8")
    sec_id = section.split('<section id="')[1].split('"')[0]
    if sec_id in s:
        print(f"{rel}: already present, skip")
        return 0
    href = section.split('<li><a href="')[1].split('"')[0]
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
