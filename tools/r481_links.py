#!/usr/bin/env python3
"""r481: 被リンク最弱ページ6件（/book/ 2件、費用・保護者・古文系5件 各6件）の弱リンク補完。冪等。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

SECTIONS = [
    {"file": "ai-training/index.html", "sec_id": "r481-ai-book",
     "section": """
<section id="r481-ai-book"><h2>AIに頼りすぎない学び方は、代表の著書でも扱っています</h2>
<p>生成AIを勉強に使うときは、答えを写すのではなく、自分で考える力を残す使い方が大切です。代表・黒田清友の著書『ChatGPT・Claudeに思考の主導権を奪われないために』（ロギカ書房、2027年1月16日発売）で、その考え方をまとめています。</p>
<ul>
<li><a href="/book/">著書紹介｜ChatGPT・Claudeに思考の主導権を奪われないために</a>｜黒田清友の著書と内容紹介</li>
</ul>
""" + CTA.format(lead="AIの使い方や勉強の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/index.html", "sec_id": "r481-guides-book",
     "section": """
<section id="r481-guides-book"><h2>ガイドとあわせて、AI時代の考え方を本で深めませんか</h2>
<p>勉強法のガイドを読むときも、答えだけを集めるのではなく「なぜそう解くのか」を考える習慣が残るかどうかが大切です。代表の著書では、生成AIと付き合いながら自分で考える力を育てる方法を扱っています。</p>
<ul>
<li><a href="/book/">著書紹介｜ChatGPT・Claudeに思考の主導権を奪われないために</a>｜黒田清友の著書と内容紹介</li>
</ul>
""" + CTA.format(lead="勉強の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/hogosha-shibouko-oya-ko/index.html", "sec_id": "r481-hogosha-keio-hantai",
     "section": """
<section id="r481-hogosha-keio-hantai"><h2>志望校をめぐって意見が分かれたとき、慶應のケースも参考になりますか</h2>
<p>保護者と本人の間で志望校の考えが分かれることは珍しくありません。慶應義塾大学を例に、保護者が反対したときにどう話し合いを進めるかを整理したページもあわせて確認してください。</p>
<ul>
<li><a href="/specialty/keio-hantai/">慶應義塾大学に保護者が反対したとき</a>｜話し合いの進め方</li>
</ul>
""" + CTA.format(lead="志望校の話し合いで迷っている保護者の方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "juku/oya-soudan/index.html", "sec_id": "r481-oya-keio-hantai",
     "section": """
<section id="r481-oya-keio-hantai"><h2>保護者相談では、志望校への反対をどう扱えばよいですか</h2>
<p>費用や通学、将来の見通しを心配して保護者が志望校に反対することもあります。慶應義塾大学を例にした整理を読むと、反対の理由を一つずつ言葉にする進め方が見えてきます。</p>
<ul>
<li><a href="/specialty/keio-hantai/">慶應義塾大学に保護者が反対したとき</a>｜話し合いの進め方</li>
</ul>
""" + CTA.format(lead="保護者としての関わり方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/gakuhi/index.html", "sec_id": "r481-gakuhi-todai",
     "section": """
<section id="r481-gakuhi-todai"><h2>学費の全体像は、東大志望の場合で見るとどうなりますか</h2>
<p>塾代だけでなく、大学進学後の学費まで見通しておくと、家計の計画が立てやすくなります。東京大学を志望する場合の費用の考え方をまとめたページも確認してください。</p>
<ul>
<li><a href="/specialty/todai-hiyo/">東京大学の費用</a>｜学費と受験までの費用の考え方</li>
</ul>
""" + CTA.format(lead="費用の見通しで迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/oya-juku-hiyou/index.html", "sec_id": "r481-oya-todai-hiyo",
     "section": """
<section id="r481-oya-todai-hiyo"><h2>保護者の費用計画には、進学先の学費も入っていますか</h2>
<p>塾の費用は受験までの支出の一部です。東京大学を志望する場合の学費と費用の考え方を知っておくと、受験期全体の予算を組みやすくなります。</p>
<ul>
<li><a href="/specialty/todai-hiyo/">東京大学の費用</a>｜学費と受験までの費用の考え方</li>
</ul>
""" + CTA.format(lead="費用計画で迷っている保護者の方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/juken-oya-dekirukoto/index.html", "sec_id": "r481-juken-waseda-oya",
     "section": """
<section id="r481-juken-waseda-oya"><h2>保護者にできることは、志望校ごとに違いがありますか</h2>
<p>声かけや情報収集など保護者にできることは、志望校の入試の形によって力点が変わります。早稲田大学を志望する場合に絞った整理もあわせて確認してください。</p>
<ul>
<li><a href="/specialty/waseda-oya-dekirukoto/">早稲田大学志望で保護者にできること</a>｜時期ごとの関わり方</li>
</ul>
""" + CTA.format(lead="お子さまへの関わり方で迷っている保護者の方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/oya-juku-erabi/index.html", "sec_id": "r481-erabi-waseda-oya",
     "section": """
<section id="r481-erabi-waseda-oya"><h2>塾選びと並行して、家庭でできる早稲田対策の支援も決めましたか</h2>
<p>塾に任せる部分と家庭で支える部分を分けておくと、保護者の負担が偏りません。早稲田大学志望の場合に保護者ができることを、時期ごとに整理しています。</p>
<ul>
<li><a href="/specialty/waseda-oya-dekirukoto/">早稲田大学志望で保護者にできること</a>｜時期ごとの関わり方</li>
</ul>
""" + CTA.format(lead="塾選びと家庭の支援で迷っている保護者の方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "specialty/todai-oya-hantai/index.html", "sec_id": "r481-hantai-todai-oya",
     "section": """
<section id="r481-hantai-todai-oya"><h2>反対をほぐしたあとは、保護者にできる支援を具体化しましたか</h2>
<p>東大志望への反対が和らいだら、次は保護者が実際に何を支えるかを決める段階です。時期ごとにできることを整理したページで、家庭の役割を確認してください。</p>
<ul>
<li><a href="/specialty/todai-oya-dekirukoto/">東京大学志望で保護者にできること</a>｜時期ごとの関わり方</li>
</ul>
""" + CTA.format(lead="お子さまへの関わり方で迷っている保護者の方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/parents-university-exam/index.html", "sec_id": "r481-parents-todai-oya",
     "section": """
<section id="r481-parents-todai-oya"><h2>大学受験の保護者対応は、東大志望の場合どう違いますか</h2>
<p>保護者にできることは志望校によっても変わります。東京大学を志望する場合に絞って、時期ごとの関わり方を整理したページも参考にしてください。</p>
<ul>
<li><a href="/specialty/todai-oya-dekirukoto/">東京大学志望で保護者にできること</a>｜時期ごとの関わり方</li>
</ul>
""" + CTA.format(lead="お子さまへの関わり方で迷っている保護者の方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "specialty/nitto-komasen/index.html", "sec_id": "r481-nitto-sankin-kobun",
     "section": """
<section id="r481-nitto-sankin-kobun"><h2>日東駒専とあわせて、産近甲龍の古文対策も見ましたか</h2>
<p>同じレベル帯では、古文の出題傾向や必要な単語・文法の範囲が大学群ごとに少しずつ異なります。産近甲龍を志望する場合の古文対策も確認しておくと、併願の計画が立てやすくなります。</p>
<ul>
<li><a href="/specialty/sankinkoryu-kobun/">産近甲龍の古文対策</a>｜単語・文法と読み方</li>
</ul>
""" + CTA.format(lead="古文の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "specialty/kokugo/index.html", "sec_id": "r481-kokugo-sankin",
     "section": """
<section id="r481-kokugo-sankin"><h2>国語対策の中でも、産近甲龍の古文は別に見ましたか</h2>
<p>国語全体の進め方に加えて、志望する大学群ごとの古文の傾向を押さえると学習の優先順位が決まります。産近甲龍の古文に絞った対策ページを確認してください。</p>
<ul>
<li><a href="/specialty/sankinkoryu-kobun/">産近甲龍の古文対策</a>｜単語・文法と読み方</li>
</ul>
""" + CTA.format(lead="国語・古文の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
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
