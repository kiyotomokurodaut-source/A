#!/usr/bin/env python3
"""r476: 浪人・判断・推薦合格後クラスタの弱リンク補完。冪等。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

SECTIONS = [
    {"file": "study-guides/gap-year-study-plan/index.html", "sec_id": "r476-gap-ronin",
     "section": """
<section id="r476-gap-ronin"><h2>浪人の進め方を決める前に、環境の選び方も確認しましたか</h2>
<p>1年の計画は、予備校に通うか自宅で進めるかという環境の選択で大きく変わります。合格校がある場合の進学か浪人かの判断も、計画の前に整理しておく必要があります。</p>
<ul>
<li><a href="/study-guides/ronin-yobiko-takuro/">浪人は予備校か宅浪か</a>｜向く条件と費用の違い</li>
<li><a href="/study-guides/gokaku-ari-ronin/">滑り止めに合格して浪人するか</a>｜進学との判断</li>
</ul>
""" + CTA.format(lead="浪人の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接計画を見ます。") + """
</section>
"""},
    {"file": "juku/ronin/index.html", "sec_id": "r476-juku-ronin",
     "section": """
<section id="r476-juku-ronin"><h2>浪人向けの塾を探す前に、宅浪という選択肢も比べましたか</h2>
<p>塾に通う前提で探し始めると、費用も時間も固定されてしまいます。自宅学習で進める場合との違いと、合格校がある場合の判断を先に確認してください。</p>
<ul>
<li><a href="/study-guides/ronin-yobiko-takuro/">浪人は予備校か宅浪か</a>｜向く条件と費用の違い</li>
<li><a href="/study-guides/gokaku-ari-ronin/">滑り止めに合格して浪人するか</a>｜進学との判断</li>
</ul>
""" + CTA.format(lead="浪人するか進学するかで迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "online-juku/ronin/index.html", "sec_id": "r476-online-ronin",
     "section": """
<section id="r476-online-ronin"><h2>オンラインで浪人する前に、予備校・宅浪との違いを整理しましたか</h2>
<p>オンライン指導は通学の負担がない一方で、自己管理の仕組みが成果を左右します。他の進め方との比較と、合格校がある場合の判断を合わせて確認してください。</p>
<ul>
<li><a href="/study-guides/ronin-yobiko-takuro/">浪人は予備校か宅浪か</a>｜向く条件と費用の違い</li>
<li><a href="/study-guides/gokaku-ari-ronin/">滑り止めに合格して浪人するか</a>｜進学との判断</li>
</ul>
""" + CTA.format(lead="浪人の環境選びで迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/kyotsu-self-scoring/index.html", "sec_id": "r476-selfscoring-koukai",
     "section": """
<section id="r476-selfscoring-koukai"><h2>自己採点の結果で出願を決めた後に、後悔を防ぐ確認をしましたか</h2>
<p>出願は一度出すと取り消せません。併願の組み方で後悔しやすい型を、出願前に一度だけ確認しておくと判断のブレを減らせます。</p>
<ul>
<li><a href="/study-guides/heigan-koukai/">併願で後悔する3つの型</a>｜出願前に防ぐ確認点</li>
</ul>
""" + CTA.format(lead="出願判断で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/suisen-kounai-senkou/index.html", "sec_id": "r476-suisen-gokaku-go",
     "section": """
<section id="r476-suisen-gokaku-go"><h2>推薦で合格した後の勉強の続け方も、早めに決めておきましたか</h2>
<p>合格後の過ごし方は、入学後の学力にも関わります。一般入試の勉強を続けるかどうかは、条件を分けて順番に判断してください。</p>
<ul>
<li><a href="/study-guides/suisen-gokaku-go/">推薦で合格した後に一般の勉強を続けるか</a>｜判断の順番</li>
</ul>
""" + CTA.format(lead="合格後の過ごし方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
</section>
"""},
    {"file": "study-guides/kou2-suisen-junbi/index.html", "sec_id": "r476-kou2-gokaku-go",
     "section": """
<section id="r476-kou2-gokaku-go"><h2>推薦の準備と並行して、合格後のことも見通しておきましたか</h2>
<p>推薦は合格がゴールではありません。合格後に一般の勉強を続けるかどうかの判断軸を、準備の段階から知っておくと迷いが減ります。</p>
<ul>
<li><a href="/study-guides/suisen-gokaku-go/">推薦で合格した後に一般の勉強を続けるか</a>｜判断の順番</li>
</ul>
""" + CTA.format(lead="推薦入試の進め方で迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接相談を受けます。") + """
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
