#!/usr/bin/env python3
"""r466 (overnight 2026-12-25 cycle 2): 京大分析節新設＋自己採点ガイド→旧帝大分析リンク＋京大FAQ追加。冪等。

案1: 京大に「入試分析：合格最低点の見方（2026年度）」を新設。数値は anaba-dataset.csv の公式行のみ
  （医学部医学科 876.62/1275・68.8%、医学部人間健康科学科 518.5/1025・50.6%）。
案2: kyotsu-self-scoring から旧帝大7校の分析節への文脈リンク節を新設。
案3: 京大FAQに合格最低点のQ&Aを追加（可視＋FAQPage JSON-LD一致）。
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
CTA = ('<p>{lead}まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。'
       '相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

KYODAI = """
<section id="r466-analysis-kyodai"><h2>京都大学の入試分析：合格最低点の見方（2026年度）</h2>
<p>京都大学は、学部・学科ごとの合格者最低点を公式に公表しています（京都大学公式「一般選抜諸統計／入学者選抜実施状況」）。ここでは、数値の照合が済んだ医学部の2学科を並べます。同じ大学でも満点も最低点率も学科で大きく違うため、「京大の最低点」を一つの数字では語れません。他の学部の最低点は、公式の統計ページで学部・学科ごとに確認してください。</p>
<div class="table-scroll"><table class="guide-table"><caption>京都大学 一般選抜の合格最低点（2026年度・公式公表値、医学部）</caption><thead><tr><th>学部・学科</th><th>満点</th><th>合格最低点</th><th>最低点率</th><th>志願者</th><th>合格者</th></tr></thead><tbody>
<tr><td>医学部 医学科</td><td>1,275</td><td>876.62</td><td>68.8%</td><td>267</td><td>105</td></tr>
<tr><td>医学部 人間健康科学科</td><td>1,025</td><td>518.5</td><td>50.6%</td><td>244</td><td>78</td></tr>
</tbody></table></div>
<h3>読み方：同じ医学部でも、学科で最低点率が18ポイント違う</h3>
<p>医学科の最低点率は68.8%で、京大の全学部・学科の中で最も高い水準です。人間健康科学科は50.6%で、同じ医学部の中でも必要な完成度が一段違います。ただし、この2学科だけで京大全体の水準は決められません。志望学部・学科の最低点は公式統計で個別に確認し、総点の目標は「最低点そのもの」ではなく合格者平均点も見て、その少し上に置くのが安全です。なお、京大の二次試験は記述式が中心で、総点の内訳は共通テストと個別学力検査の合算です。最低点率だけを見ず、学部の配点表で共通テストと二次の比率を確認してから目標を分けてください。</p>
<h3>対策の優先順位</h3>
<div class="table-scroll"><table class="guide-table"><thead><tr><th>順番</th><th>決めること</th></tr></thead><tbody>
<tr><td>1</td><td>志望学部・学科の最低点と満点を公式統計で確認し、目標の総点を置く</td></tr>
<tr><td>2</td><td>学部の配点表で、共通テストと個別学力検査に目標点を分ける（2段階選抜の第1段階に届く共通テスト得点も先に確認する）</td></tr>
<tr><td>3</td><td>二次の記述答案の得点を科目別に測り、配点の大きい科目から順に埋める</td></tr>
</tbody></table></div>
""" + CTA.format(lead="志望学科の目標点の置き方や、共通テストと二次の配分で迷っている京大志望の方へ。大手より、親身に寄り添う個人塾として、代表が直接答案と計画を見ます。") + """
<p><small>出典：<a href="https://www.kyoto-u.ac.jp/ja/admissions/undergrad/statistics">京都大学公式「一般選抜諸統計／入学者選抜実施状況」（令和8年度）</a>。最低点率は最低点÷満点の計算値です。配点・日程は年度で変わるため、出願年度の募集要項で必ず確認してください。</small></p>
</section>
"""

FAQ_Q = "京都大学の合格最低点はどれくらいですか？"
FAQ_A = ("2026年度の一般選抜では、医学部医学科が876.62点（1,275点満点・68.8%）、医学部人間健康科学科が518.5点（1,025点満点・50.6%）で、"
         "いずれも京都大学が公式に公表している値です。同じ大学でも学部・学科で満点も最低点率も大きく違うため、他の学部の最低点は公式の統計ページで学部・学科ごとに確認してください。"
         "目標は最低点そのものではなく、合格者平均点も見てその少し上に置くのが安全です。")


def kyodai():
    p = PUB / "specialty" / "kyodai" / "index.html"
    s = p.read_text(encoding="utf-8")
    changed = 0
    if "r466-analysis-kyodai" not in s:
        anchor = '<section id="faq">'
        assert anchor in s, "kyodai: faq anchor not found"
        s = s.replace(anchor, KYODAI.lstrip("\n") + anchor, 1)
        changed += 1
        print("kyodai: inserted r466-analysis-kyodai")
    else:
        print("kyodai: analysis already present, skip")
    # FAQ visible
    if FAQ_Q not in s.split("FAQPage")[0] or f"<summary>{FAQ_Q}</summary>" not in s:
        if f"<summary>{FAQ_Q}</summary>" not in s:
            anchor2 = '<section id="faq"><h2>京都大学専門対策についてよくある質問</h2>'
            assert anchor2 in s, "kyodai: faq h2 anchor not found"
            details = f'<details class="answer-box"><summary>{FAQ_Q}</summary><p>{FAQ_A}</p></details>'
            s = s.replace(anchor2, anchor2 + details, 1)
            changed += 1
            print("kyodai: inserted visible FAQ")
    # FAQ JSON-LD
    if f'"name":"{FAQ_Q}"' not in s:
        first_q = '"name":"京都大学は、後期日程を受験できますか？"'
        assert first_q in s, "kyodai: JSON-LD first question not found"
        import json as _json
        entry = ('{"@type":"Question","name":' + _json.dumps(FAQ_Q, ensure_ascii=False) +
                 ',"acceptedAnswer":{"@type":"Answer","text":' + _json.dumps(FAQ_A, ensure_ascii=False) + '}},')
        s = s.replace('{"@type":"Question",' + first_q, entry + '{"@type":"Question",' + first_q, 1)
        changed += 1
        print("kyodai: inserted JSON-LD FAQ")
    if changed:
        p.write_text(s, encoding="utf-8")
    return changed


LINKS_SEC = """
<section id="r466-kyutei-analysis-links"><h2>旧帝大志望の自己採点後：各校の合格最低点の見方へ</h2>
<p>旧帝大を目指す場合は、自己採点の合計点を、各校が公式に公表している合格最低点と配点に照らして読むのが出願判断の中心になります。大学ごとに最低点の水準も、共通テストと二次の比率も違うため、下の各校の分析で志望校の数字を先に確認してください。東北大学だけは合格最低点を公式に公表していないため、推計ではなく配点と過去問得点で目標を置く手順をまとめています。</p>
<ul>
<li><a href="/specialty/todai/#r465-analysis-todai">東京大学の入試分析：合格最低点の見方（2026年度）</a>｜6科類とも550点満点で、文系57.5〜60.1%・理系55.2〜62.9%</li>
<li><a href="/specialty/kyodai/#r466-analysis-kyodai">京都大学の入試分析：合格最低点の見方（2026年度）</a>｜医学科68.8%と人間健康科学科50.6%で、同じ学部でも学科で違う</li>
<li><a href="/specialty/osaka/#r461-analysis-osaka">大阪大学の入試分析：合格最低点の見方（2026年度）</a>｜外国語学部と医学部医学科の公式値から読む</li>
<li><a href="/specialty/hokudai/#r461-analysis-hokudai">北海道大学の入試分析：合格最低点の見方（2026年度）</a>｜文学部74.0%・医学科81.5%など公式公表値</li>
<li><a href="/specialty/nagoya/#r465-analysis-nagoya">名古屋大学の入試分析：合格最低点の見方（2026年度）</a>｜文学部67.5%・医学科74.8%</li>
<li><a href="/specialty/kyushu-dai/#r461-analysis-kyushu">九州大学の入試分析：合格最低点（2026年度）</a>｜前期28区分＋後期5区分の公式公表値</li>
<li><a href="/specialty/tohoku/#r465-analysis-tohoku">東北大学の入試分析：合格最低点は公式に公表されていません</a>｜推計を使わず、配点と過去問で目標を置く手順</li>
</ul>
""" + CTA.format(lead="自己採点の結果と志望校の最低点・配点を並べたうえで、前期・後期の組み立てに迷っている方へ。大手より、親身に寄り添う個人塾として、代表が直接答案と計画を見ます。") + """
</section>
"""


def self_scoring():
    p = PUB / "study-guides" / "kyotsu-self-scoring" / "index.html"
    s = p.read_text(encoding="utf-8")
    if "r466-kyutei-analysis-links" in s:
        print("kyotsu-self-scoring: already present, skip")
        return 0
    anchor = '<section id="faq">'
    assert anchor in s, "kyotsu-self-scoring: faq anchor not found"
    s = s.replace(anchor, LINKS_SEC.lstrip("\n") + anchor, 1)
    p.write_text(s, encoding="utf-8")
    print("kyotsu-self-scoring: inserted r466-kyutei-analysis-links")
    return 1


if __name__ == "__main__":
    print("kyodai changed:", kyodai())
    print("self-scoring changed:", self_scoring())
