#!/usr/bin/env python3
"""r482: 被リンク最弱ページ6件（英単語・同名分離・早稲田/東大反対・早稲田費用・共テ失敗）の弱リンク補完。冪等。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

SECTIONS = [
    {"file": "study-guides/eitango-teichaku/index.html", "sec_id": "r482-eitango-teichaku",
     "section": """
<section id="r482-eitango-teichaku"><h2>単語が定着しないとき、覚え方そのものを見直しましたか</h2>
<p>英単語は、回す回数だけでなく「意味をイメージでつかむ」覚え方に変えると定着しやすくなります。コアイメージで覚える英単語教材のページもあわせて確認してください。</p>
<ul>
<li><a href="/eitango/">神単3000｜コアイメージで覚える大学受験英単語</a>｜覚え方の考え方と教材の紹介</li>
</ul>
""" + CTA.format(lead="英単語の覚え方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/eigo-route-juken/index.html", "sec_id": "r482-eigo-route-eitango",
     "section": """
<section id="r482-eigo-route-eitango"><h2>英語の学習ルートで、単語はいつ・どう固めますか</h2>
<p>英語の学習順序を決めるとき、土台になる単語力を早めに固めておくと長文読解の伸びが変わります。イメージで覚える単語の固め方を扱ったページも参考にしてください。</p>
<ul>
<li><a href="/eitango/">神単3000｜コアイメージで覚える大学受験英単語</a>｜覚え方の考え方と教材の紹介</li>
</ul>
""" + CTA.format(lead="英語の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "juku/index.html", "sec_id": "r482-juku-naming",
     "section": """
<section id="r482-juku-naming"><h2>「黒田塾」は同名の塾が複数あるのをご存じですか</h2>
<p>塾を探すとき、同名の別運営の塾と混同されることがあります。このサイトの黒田塾（大学受験・オンライン）と、行政書士講座や他地域の同名塾との見分け方をまとめています。</p>
<ul>
<li><a href="/about/naming/">黒田塾 どれ？同名の塾・法人の見分け方</a>｜別運営の同名塾との違い</li>
</ul>
""" + CTA.format(lead="塾選びで迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "for-parents/index.html", "sec_id": "r482-parents-naming",
     "section": """
<section id="r482-parents-naming"><h2>保護者の方へ：同名の「黒田塾」との混同にご注意ください</h2>
<p>「黒田塾」という名前の塾・法人は複数あり、別運営のものも含まれます。お問い合わせの前に、このサイトの黒田塾の見分け方を確認しておくと安心です。</p>
<ul>
<li><a href="/about/naming/">黒田塾 どれ？同名の塾・法人の見分け方</a>｜別運営の同名塾との違い</li>
</ul>
""" + CTA.format(lead="お子さまの塾選びで迷っている保護者の方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/hogosha-shibouko-oya-ko/index.html", "sec_id": "r482-hogosha-waseda-hantai",
     "section": """
<section id="r482-hogosha-waseda-hantai"><h2>志望校をめぐる意見の違いは、早稲田のケースでも整理できますか</h2>
<p>保護者と本人の間で志望校の考えが分かれるときは、反対の理由を分けて話し合うことが大切です。早稲田大学を例に整理したページもあわせて確認してください。</p>
<ul>
<li><a href="/specialty/waseda-hantai/">早稲田大学に保護者が反対したとき</a>｜話し合いの進め方</li>
</ul>
""" + CTA.format(lead="志望校の話し合いで迷っている保護者の方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "juku/oya-soudan/index.html", "sec_id": "r482-oya-waseda-hantai",
     "section": """
<section id="r482-oya-waseda-hantai"><h2>保護者相談では、早稲田への反対をどう扱えばよいですか</h2>
<p>費用や将来の見通しを心配して保護者が志望校に反対することもあります。早稲田大学を例にした整理を読むと、反対の理由を一つずつ言葉にする進め方が見えてきます。</p>
<ul>
<li><a href="/specialty/waseda-hantai/">早稲田大学に保護者が反対したとき</a>｜話し合いの進め方</li>
</ul>
""" + CTA.format(lead="保護者としての関わり方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/parents-university-exam/index.html", "sec_id": "r482-parents-todai-hantai",
     "section": """
<section id="r482-parents-todai-hantai"><h2>大学受験の保護者対応で、東大志望への反対はどうほぐしますか</h2>
<p>東京大学を志望することに保護者が反対する場合、理由は費用・距離・合格可能性などに分かれます。理由を4つに分けて整理する進め方をまとめたページも参考にしてください。</p>
<ul>
<li><a href="/specialty/todai-hantai/">東京大学に保護者が反対したとき</a>｜話し合いの進め方</li>
</ul>
""" + CTA.format(lead="お子さまへの関わり方で迷っている保護者の方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/juken-oya-dekirukoto/index.html", "sec_id": "r482-juken-todai-hantai",
     "section": """
<section id="r482-juken-todai-hantai"><h2>保護者にできることの前に、東大志望への反対はありませんか</h2>
<p>家庭で支援を始める前に、そもそも志望校そのものへの反対が残っていると話が進みません。東京大学への反対の理由を分けて整理するページで、話し合いの土台を確認してください。</p>
<ul>
<li><a href="/specialty/todai-hantai/">東京大学に保護者が反対したとき</a>｜話し合いの進め方</li>
</ul>
""" + CTA.format(lead="お子さまへの関わり方で迷っている保護者の方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/oya-juku-hiyou/index.html", "sec_id": "r482-oya-waseda-hiyo",
     "section": """
<section id="r482-oya-waseda-hiyo"><h2>保護者の費用計画には、早稲田の受験費用も入っていますか</h2>
<p>塾の費用は受験までの支出の一部です。早稲田大学を志望する場合の受験費用と初年度納付金の考え方を知っておくと、受験期全体の予算を組みやすくなります。</p>
<ul>
<li><a href="/specialty/waseda-hiyo/">早稲田大学の受験にかかる費用</a>｜総額と内訳の確認方法</li>
</ul>
""" + CTA.format(lead="費用計画で迷っている保護者の方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "specialty/waseda-hiyou/index.html", "sec_id": "r482-hiyou-waseda-hiyo",
     "section": """
<section id="r482-hiyou-waseda-hiyo"><h2>費用の確認ページは、表記ゆれで分かれていませんか</h2>
<p>早稲田大学の受験費用については、総額と内訳を確認するためのページを別にまとめています。あわせて読むと、塾代と大学の納付金を含めた全体像がつかめます。</p>
<ul>
<li><a href="/specialty/waseda-hiyo/">早稲田大学の受験にかかる費用</a>｜総額と内訳の確認方法</li>
</ul>
""" + CTA.format(lead="費用の見通しで迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/kyotsu-8wari-senryaku/index.html", "sec_id": "r482-8wari-shippai",
     "section": """
<section id="r482-8wari-shippai"><h2>目標に届かなかったときの立て直し方も決めていますか</h2>
<p>共通テストで目標の得点率に届かなかった場合、出願先の見直しと二次試験への切り替えを急ぐ必要があります。失敗したときの判断手順をまとめたページも確認してください。</p>
<ul>
<li><a href="/study-guides/kyotsu-shippai/">共通テストで失敗したときの立て直し方</a>｜出願判断と切り替え手順</li>
</ul>
""" + CTA.format(lead="共通テスト後の判断で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/kyotsu-1month-left/index.html", "sec_id": "r482-1month-shippai",
     "section": """
<section id="r482-1month-shippai"><h2>直前期の準備には、本番で崩れたときの想定も含まれていますか</h2>
<p>残り1か月の対策とあわせて、本番で思うように解けなかった場合にどう立て直すかを知っておくと、当日の動揺を抑えられます。失敗時の判断手順も先に確認しておきましょう。</p>
<ul>
<li><a href="/study-guides/kyotsu-shippai/">共通テストで失敗したときの立て直し方</a>｜出願判断と切り替え手順</li>
</ul>
""" + CTA.format(lead="共通テスト直前期の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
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
