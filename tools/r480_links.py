#!/usr/bin/env python3
"""r480: r478/r479新規ガイド6ページ（被リンク3〜4件）の弱リンク補完。冪等。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

SECTIONS = [
    {"file": "study-guides/futoko-daigaku-juken/index.html", "sec_id": "r480-futoko-moshi",
     "section": """
<section id="r480-futoko-moshi"><h2>大学受験を考え始めたら、模試の受け方も早めに決めましたか</h2>
<p>不登校・通信制からの受験では、模試を「受けるかどうか」から迷うことが少なくありません。在宅受験や会場受験の選び方、判定の見方を先に知っておくと、出願までの計画が立てやすくなります。</p>
<ul>
<li><a href="/study-guides/futoko-moshi-ukekata/">不登校・通信制の模試の受け方</a>｜在宅・会場の選び方と判定の見方</li>
</ul>
""" + CTA.format(lead="受験までの進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/futoko-shutsugan-schedule/index.html", "sec_id": "r480-shutsugan-moshi",
     "section": """
<section id="r480-shutsugan-moshi"><h2>出願スケジュールと並行して、模試の予定も入れましたか</h2>
<p>出願の締切だけでなく、模試を受ける時期も早めに決めておくと、判定を見て出願校を調整する余裕が生まれます。不登校・通信制の方が模試を受ける方法を確認してください。</p>
<ul>
<li><a href="/study-guides/futoko-moshi-ukekata/">不登校・通信制の模試の受け方</a>｜在宅・会場の選び方と判定の見方</li>
</ul>
""" + CTA.format(lead="出願までの段取りで迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/sogogata-presentation/index.html", "sec_id": "r480-presentation-gd",
     "section": """
<section id="r480-presentation-gd"><h2>プレゼン対策とあわせて、グループディスカッションの対策も必要ですか</h2>
<p>総合型選抜では、プレゼンテーションとグループディスカッションの両方が課される大学もあります。発言の役割分担や、意見が割れたときの進め方を事前に知っておくと本番で慌てません。</p>
<ul>
<li><a href="/study-guides/group-discussion-taisaku/">グループディスカッション対策</a>｜役割分担と進め方</li>
</ul>
""" + CTA.format(lead="総合型選抜の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/mensetsu-suisen-taisaku/index.html", "sec_id": "r480-mensetsu-gd",
     "section": """
<section id="r480-mensetsu-gd"><h2>面接対策の次は、グループディスカッションの練習もしましたか</h2>
<p>推薦入試では面接とグループディスカッションが同じ日に行われることもあります。一人で答える面接とは違い、他の受験生との関わり方が見られる点を押さえてください。</p>
<ul>
<li><a href="/study-guides/group-discussion-taisaku/">グループディスカッション対策</a>｜役割分担と進め方</li>
</ul>
""" + CTA.format(lead="推薦入試の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/kou2-fuyuyasumi/index.html", "sec_id": "r480-kou2-dojitsu",
     "section": """
<section id="r480-kou2-dojitsu"><h2>高2の冬は、共通テスト同日体験受験も候補に入れましたか</h2>
<p>1月の共通テストと同じ日に同じ問題を解く同日体験受験は、今の実力と本番までの距離を測る良い機会です。受け方と、結果の使い方を確認してください。</p>
<ul>
<li><a href="/study-guides/kyotsu-dojitsu-taiken/">共通テスト同日体験受験</a>｜高2の受け方と結果の使い方</li>
</ul>
""" + CTA.format(lead="高2の冬の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/kou1-natsu-benkyo/index.html", "sec_id": "r480-kou1-dojitsu",
     "section": """
<section id="r480-kou1-dojitsu"><h2>高1のうちから、共通テストを体験する機会を知っておきましたか</h2>
<p>高2になると、共通テストと同日に同じ問題を解く同日体験受験を受けられます。今のうちに仕組みを知っておくと、高2の冬の計画が立てやすくなります。</p>
<ul>
<li><a href="/study-guides/kyotsu-dojitsu-taiken/">共通テスト同日体験受験</a>｜高2の受け方と結果の使い方</li>
</ul>
""" + CTA.format(lead="これからの進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "specialty/kyotsu-test/index.html", "sec_id": "r480-kyotsu-keisha",
     "section": """
<section id="r480-kyotsu-keisha"><h2>共通テストの点数は、大学ごとに傾斜配点で換算されることを知っていましたか</h2>
<p>共通テストの素点がそのまま合否に使われるわけではなく、大学・学部ごとに傾斜配点や得点換算で姿を変えます。仕組みと調べ方を知っておくと、自己採点後の出願判断がぶれにくくなります。</p>
<ul>
<li><a href="/study-guides/kyotsu-keisha-haiten/">共通テストの傾斜配点と得点換算</a>｜仕組みと調べ方</li>
</ul>
""" + CTA.format(lead="出願判断で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/kyotsu-8wari-senryaku/index.html", "sec_id": "r480-8wari-keisha",
     "section": """
<section id="r480-8wari-keisha"><h2>8割を目指す戦略は、傾斜配点で換算した後の点数で立てましたか</h2>
<p>目標の得点率は、志望校の傾斜配点で換算して初めて意味を持ちます。換算の仕組みを確認してから、科目ごとの目標を置き直してください。</p>
<ul>
<li><a href="/study-guides/kyotsu-keisha-haiten/">共通テストの傾斜配点と得点換算</a>｜仕組みと調べ方</li>
</ul>
""" + CTA.format(lead="得点戦略で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/suisen-fugoukaku/index.html", "sec_id": "r480-suisen-parents",
     "section": """
<section id="r480-suisen-parents"><h2>保護者の方は、不合格のときにどう声をかけるか決めていますか</h2>
<p>推薦で不合格になったとき、保護者の最初の一言が次の一般選抜への切り替えを左右します。声かけの順番と、家庭で決めておくことを確認してください。</p>
<ul>
<li><a href="/study-guides/parents-fugokaku-taio/">不合格発表後の保護者の対応</a>｜声かけと次の判断</li>
</ul>
""" + CTA.format(lead="お子さまへの関わり方で迷っている保護者の方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/gokaku-happyo-tetsuzuki/index.html", "sec_id": "r480-happyo-parents",
     "section": """
<section id="r480-happyo-parents"><h2>発表が不合格だった場合の、保護者の対応も準備しましたか</h2>
<p>手続きの確認と並行して、不合格だった場合に家庭でどう動くかも先に決めておくと、切り替えが早くなります。声かけと次の出願判断の順番を確認してください。</p>
<ul>
<li><a href="/study-guides/parents-fugokaku-taio/">不合格発表後の保護者の対応</a>｜声かけと次の判断</li>
</ul>
""" + CTA.format(lead="発表後の対応で迷っている保護者の方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/heiganko-kimekata/index.html", "sec_id": "r480-kimekata-kuriage",
     "section": """
<section id="r480-kimekata-kuriage"><h2>併願校を決めるとき、繰り上げ合格の仕組みも見込んでいましたか</h2>
<p>補欠・繰り上げ合格は、発表後しばらく続くことがあります。連絡の来方と、いつまで待つかの目安を知っておくと、入学手続きの判断がしやすくなります。</p>
<ul>
<li><a href="/study-guides/kuriage-gokaku/">繰り上げ合格・補欠合格</a>｜連絡の時期と待ち方</li>
</ul>
""" + CTA.format(lead="併願の組み方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/heigan-nyugaku-tetsuzuki-kigen/index.html", "sec_id": "r480-kigen-kuriage",
     "section": """
<section id="r480-kigen-kuriage"><h2>手続き期限とあわせて、繰り上げ合格の連絡時期も確認しましたか</h2>
<p>繰り上げ合格の連絡は、入学手続きの期限と重なる時期に来ることがあります。いつまで・どのような形で連絡が来るのかを先に知っておくと、判断を誤りません。</p>
<ul>
<li><a href="/study-guides/kuriage-gokaku/">繰り上げ合格・補欠合格</a>｜連絡の時期と待ち方</li>
</ul>
""" + CTA.format(lead="手続きの判断で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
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
    for g in SECTIONS:
        total += add_section(g["file"], g["sec_id"], g["section"])
    print("total changes:", total)
