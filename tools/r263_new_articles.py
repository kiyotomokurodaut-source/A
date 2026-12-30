#!/usr/bin/env python3
"""r263: 本人指示（2026-12-14「黒田塾のSEO強化して」）による季節性の
新規記事3本を、既存記事を雛形に生成し、関連記事から内部リンクを追加する。
いずれも冪等。

テーマ選定（既存245ガイドとの重複チェック結果）:
- 共通テスト残り1か月（kyotsu-1month-left / kyotsu-2027-last-month-subjects）、
  私大一般入試の直前（shiritsu-ippan-chokuzen）、冬休み・年末年始
  （kyotsu-winter-break / nenmatsu-nenshi-study）は既存のため対象外。
- 採用1「中学受験の本番直前」: 12月出願の記事（chugaku-juken-12gatsu-shutsugan）は
  あるが、1月入試〜2月本番の直前期の過ごし方に特化した記事はない（slug: chugaku-juken-chokuzen）。
- 採用2「国公立大学の後期日程」: 後期日程に特化した記事はない（slug: kokuritsu-koki-taisaku）。
  実施日・倍率・足切り等の具体的数値は書かず、募集要項での確認を促す一般論に留める。
- 採用3「高校受験の直前1か月」: koukou-maniawanai（中3・間に合うか）はあるが、
  直前1か月の仕上げ計画に特化した記事はない（slug: koukou-juken-chokuzen）。

料金・条件はサイト正本どおり（無料相談45分／体験授業60分3,000円／単発添削1答案3,000円／
継続受講は月額24,000円から・入塾金なし）。未確認の数値・条件は書かない。
"""
import json, pathlib, re
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATE = "2026-12-14"
DATE_JP = "2026年12月14日"
BYLINE = (f'<p class="byline">執筆・監修：<a href="/about/">黒田清友</a>（東京大学教育学部卒・黒田塾代表）｜'
          f'公開日：<time datetime="{DATE}">{DATE_JP}</time> ｜ 更新日：<time datetime="{DATE}">{DATE_JP}</time></p>')


def extract_faq(html):
    pairs = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            data = json.loads(m.group(1))
        except Exception:
            continue
        def walk(o):
            if isinstance(o, dict):
                if o.get("@type") == "FAQPage":
                    for e in o["mainEntity"]:
                        pairs.append((e["name"], e["acceptedAnswer"]["text"]))
                    return
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(data)
    return pairs


def build_article(spec):
    tpl_path = ROOT / f"public/study-guides/{spec['template']}/index.html"
    html = tpl_path.read_text(encoding="utf-8")
    old_slug = spec["template"]

    def rep(old, new, min_count=1, label=""):
        nonlocal html
        c = html.count(old)
        assert c >= min_count, f"[{spec['slug']}] not found ({c}): {label or old[:60]}"
        html = html.replace(old, new)
        print(f"  [{spec['slug']}] replaced x{c}: {label or old[:40]}")

    old_title = re.search(r"<title>([^<]*)</title>", html).group(1)
    old_desc = re.search(r'<meta content="([^"]*)" name="description"/>', html).group(1)
    old_crumb = re.search(r'<li aria-current="page">([^<]*)</li>', html).group(1)

    m = re.search(r'<div class="summary-box d118-trust">.*?</ul></div>', html, re.S)
    assert m, f"[{spec['slug']}] trust box not found"
    trust = m.group(0)

    old_faq = extract_faq(html)
    assert len(old_faq) == len(spec["faq"]), f"[{spec['slug']}] faq count {len(old_faq)} != {len(spec['faq'])}"

    rep(old_slug, spec["slug"], 5, "slug")
    rep(old_title, spec["title"], 2, "title")
    rep(old_desc, spec["desc"], 2, "desc")
    rep(f'<li aria-current="page">{old_crumb}</li>', f'<li aria-current="page">{spec["short"]}</li>', 1, "crumb")

    # r28 anx リードの「…」内フレーズを新記事の短題へ
    m = re.search(r'(<p class="r28-anx-lead">「)[^」]*(」)', html)
    assert m, f"[{spec['slug']}] anx lead not found"
    html = html[:m.start()] + m.group(1) + spec["short"] + m.group(2) + html[m.end():]
    print(f"  [{spec['slug']}] anx lead updated")

    # 相談リンクのURLエンコード済み短題も、元記事から引き継がない。
    donor_labels = {
        "kokuritsu-koki-taisaku": "共通テスト後の切り替え方",
        "koukou-juken-chokuzen": "中3から高校受験は間に合うか",
        "chugaku-juken-chokuzen": "中学受験2027",
    }
    if spec["slug"] in donor_labels:
        html = html.replace(quote(donor_labels[spec["slug"]], safe=""),
                            quote(spec["short"], safe=""))

    # 日付（このページ自身の datePublished / dateModified / last-modified）
    html, n1 = re.subn(r'"datePublished":\s*"[^"]*"', f'"datePublished": "{DATE}"', html)
    html, n2 = re.subn(r'"dateModified":\s*"[^"]*"', f'"dateModified": "{DATE}"', html)
    html, n3 = re.subn(r'(<meta content=")[^"]*(" name="last-modified"/>)', rf'\g<1>{DATE}\g<2>', html)
    print(f"  [{spec['slug']}] dates updated: published x{n1}, modified x{n2}, last-modified x{n3}")
    assert n1 >= 1 and n2 >= 1 and n3 == 1

    for (oq, oa), (nq, na) in zip(old_faq, spec["faq"]):
        rep(oq, nq, 2, "faq Q")
        rep(oa, na, 2, "faq A")

    body = spec["body"].replace("{TRUST}", trust).replace("{BYLINE}", BYLINE)
    start = html.index("<h1>")
    # 雛形により kuroda-way が anx より前にある場合があるため、本文域は
    # 「<h1> から、anx 開始と kuroda-way 開始のうち早い方まで」とする。
    end = min(html.index("<!-- r28:anx:start -->"), html.index('<section id="kuroda-way">'))
    html = html[:start] + body + html[end:]

    html, n = re.subn(r'<section id="kuroda-way">.*?</section>', lambda _: spec["kuroda"], html, count=1, flags=re.S)
    assert n == 1, f"[{spec['slug']}] kuroda-way not replaced"
    html, n = re.subn(r'<section id="related-specialty">.*?</section>', lambda _: spec["specialty"], html, count=1, flags=re.S)
    assert n == 1, f"[{spec['slug']}] related-specialty not replaced"

    rel_items = "".join(
        f'<li><a href="/study-guides/{s}/">{t}</a><span class="r31-theme">（{th}）</span></li>'
        for s, t, th in spec["related"])
    new_rel = '<ul class="r31-related-list">\n' + rel_items + '\n</ul>'
    html, n = re.subn(r'<ul class="r31-related-list">.*?</ul>', new_rel, html, count=1, flags=re.S)
    assert n == 1, f"[{spec['slug']}] r31 list not replaced"

    nav_links = "".join(f'<a href="/study-guides/{s}/">{t}</a>' for s, t, th in spec["related"])
    new_bottom = ('<nav aria-label="関連ページ" class="jump-links"><a href="/study-guides/">学習ガイド一覧</a>'
                  + nav_links +
                  f'<a href="{spec["specialty_href"]}">{spec["specialty_label"]}</a><a href="/pricing/">料金・プラン</a></nav>')
    html, n = re.subn(r'<nav aria-label="関連ページ" class="jump-links">.*?</nav>', new_bottom, html, count=1, flags=re.S)
    assert n == 1, f"[{spec['slug']}] bottom nav not replaced"

    outdir = ROOT / f"public/study-guides/{spec['slug']}"
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "index.html").write_text(html, encoding="utf-8")
    print(f"written: {outdir / 'index.html'} ({len(html)} chars)")


def kuroda_section(short, steps):
    lis = "".join(f"<li>{s}</li>" for s in steps)
    return ('<section id="kuroda-way"><!-- d118:way --><h2>黒田塾で相談した場合の進め方</h2>'
            f'<p>「{short}」で迷っている場合、黒田塾では次の3段階で進めます。どの段階でやめても構いません。</p>'
            f'<ol>{lis}</ol>'
            '<p>費用は入塾金なしの月額制で、面談のみ月額24,000円からです（税込）。流れの全体と各段階でしていることは'
            '<a href="/nagare/">黒田塾の進め方</a>にまとめています。</p></section>')


ARTICLES = []

# ============================================================
# A. chugaku-juken-chokuzen（中学受験の本番直前）
# ============================================================
ARTICLES.append(dict(
 template="chugaku-juken-12gatsu-shutsugan",
 slug="chugaku-juken-chokuzen",
 title="中学受験の本番直前対策｜1月入試と2月本番の過ごし方｜黒田塾",
 desc="中学受験の本番直前期の過ごし方を整理します。埼玉・千葉の1月入試の位置づけ、東京・神奈川の2月入試に向けた過去問の解き直しと時間配分の固定、睡眠と体調、連日受験の組み方と保護者の動き方です。",
 short="中学受験の本番直前対策",
 kw="中学受験 直前, 中学受験 1月入試, 中学受験 本番 過ごし方, 中学受験 直前期 勉強",
 faq=[
  ("1月入試は、本番の練習として受けたほうがよいですか？",
   "受けるかどうかは、志望校の組み方と本人の状態で決めます。1月入試には、本番と同じ形式・同じ緊張感で試験を受けられるという意味があります。一方で、結果が思わしくなかった場合に引きずるようであれば、2月の本番までの立て直し方を先に決めておくことが前提です。受ける場合は「練習」と割り切るのではなく、時間配分と当日の動きを確認する場として位置づけ、終わった後は結果の話題を長く持ち込まないと家庭で決めておいてください。"),
  ("直前期に、新しい問題集を始めてもよいですか？",
   "原則として始めません。この時期の新しい教材は、過去問の解き直しと弱点の確認の時間を奪います。やることは、受けた過去問の解き直し、間違えた問題の型の確認、時間配分の固定に絞ってください。どうしても演習量が足りない単元がある場合だけ、その単元に絞った薄い教材を1つに限定します。"),
  ("本番の前日と当日、保護者は何をすればよいですか？",
   "役割は、事務と環境の整備に絞るのが基本です。持ち物（受験票・筆記用具・上履き等、学校ごとに案内が異なります）、集合時刻、経路と代替経路を前日までに確認し、当日は普段通りの声かけに留めてください。連日で受験する場合は、結果や手応えの話題を翌日の試験が終わるまで持ち込まないことをおすすめします。学校ごとの持ち物と当日の案内は、各学校の募集要項と受験票の記載が正本です。"),
  ("自分の家庭の場合はどう進めればいいか分かりません。相談できますか？",
   "はい。直前期に残す作業は、志望校・現在の取りこぼし・併願の日程によって変わります。黒田塾では、無料相談（45分・オンライン）で、通っている塾のテスト結果と併願の日程をもとに、本番までにやることを一緒に整理できます。相談だけでも歓迎です。無理な勧誘はいたしません。"),
 ],
 body='''<h1>中学受験の本番直前対策：1月入試の使い方と、2月本番までの過ごし方</h1>
{BYLINE}
<p class="intro">中学受験の入試は、埼玉・千葉の学校を中心に1月から始まり、東京・神奈川の学校は2月1日から始まる日程が中心です。出願が終わった直前期は、新しいことを増やす時期ではなく、過去問の解き直しと当日の動きを固定する時期です。この記事では、1月入試の位置づけ、過去問の使い方、科目別の直前作業、睡眠と体調、保護者の動き方を整理します。出願の手続きは<a href="/study-guides/chugaku-juken-12gatsu-shutsugan/">中学受験2027・12月の出願チェックリスト</a>にまとめています。</p><div class="summary-box"><strong>この記事の要点</strong><ul><li>直前期の中心は、新しい教材ではなく、受けた過去問の解き直しと時間配分の固定</li><li>1月入試は当日の動きを確認する場として位置づけ、結果は2月の本番が終わるまで引きずらない</li><li>科目別の作業は、間違えた問題の型の確認に絞る</li><li>保護者の役割は事務と環境の整備。結果の話題は連日の受験の間は持ち込まない</li></ul></div>
<nav aria-label="この記事の目次" class="toc"><strong>この記事で分かること</strong><ol><li><a href="#sec-1">直前期の全体像：1月入試と2月本番の2つの山</a></li><li><a href="#sec-2">過去問の使い方：解き直しと時間配分を固定する</a></li><li><a href="#sec-3">科目別の直前作業：型の確認に絞る</a></li><li><a href="#sec-4">睡眠・体調・生活リズム：普段通りを崩さない</a></li><li><a href="#sec-5">保護者の動き方：連日受験の組み方と声かけ</a></li></ol></nav>
<section id="sec-1">{TRUST}<h2>直前期の全体像：1月入試と2月本番の2つの山</h2><p>直前期の日程は、大きく2つの山に分かれます。1つ目は埼玉・千葉の学校を中心とする1月入試、2つ目は東京・神奈川の学校が始まる2月入試です。どちらの山を本命とするかで、直前期の力の配分が変わります。</p><ul><li>1月入試を受ける場合：当日の動き（時間配分、休み時間の使い方、移動）の確認の場として位置づける</li><li>2月が本命の場合：1月後半は詰め込みの時期ではなく、受けた過去問の解き直しと生活リズムの維持に寄せる</li><li>連日で受験する場合：学校ごとの集合時刻と経路を1枚に並べ、前日の確認項目を固定する</li></ul><p>併願の日程の組み方そのものは、<a href="/study-guides/heiganko-kimekata/">併願校の決め方</a>もあわせて確認してください。学校ごとの試験日・集合時刻・持ち物は、各学校の募集要項と受験票の記載で必ず確認してください。</p></section>
<section id="sec-2"><h2>過去問の使い方：解き直しと時間配分を固定する</h2><p>直前期の過去問は、「解く」より「解き直す」に重心を移します。</p><ol><li>志望校の過去問は、本番と同じ時間配分でもう一度通す</li><li>間違えた問題は、知識の不足か、読み違いか、時間不足かを分けて記録する</li><li>時間配分（どの問題に何分かけるか、見切りの基準）を科目ごとに固定する</li></ol><p>新しい年度の過去問を増やすこと自体が目的ではありません。本番で「どう解くか」の型が決まっている状態を作ることが、直前期の過去問の役割です。解き直しで同じ型の間違いが繰り返される場合は、その型だけに絞って類題で確認してください。</p></section>
<section id="sec-3"><h2>科目別の直前作業：型の確認に絞る</h2><p>科目別の直前作業は、範囲を広げるのではなく、落としやすい型の確認に絞ります。</p><ul><li>算数：計算の手順と、図を書く問題・場合の数など、間違えた型の解き直し。計算ミスの出方は<a href="/study-guides/chugaku-sansu-miss/">中学受験の算数でミスが多い子の対策</a>にまとめています</li><li>国語：文章の読み方そのものは変えず、設問形式ごとの答え方の確認に絞る</li><li>理科・社会：知識の抜けは、解いた過去問で間違えた範囲から逆に確認する。新しい範囲に手を広げない</li></ul><p>科目ごとに「本番での解き方」が言葉で言える状態を目標にしてください。言えない科目がある場合は、その科目の解き直しを優先します。</p></section>
<section id="sec-4"><h2>睡眠・体調・生活リズム：普段通りを崩さない</h2><p>直前期に最も崩れやすいのは、学力ではなく生活リズムです。夜更かしの追い込みは、翌日の集中力を直接削ります。</p><ul><li>就寝・起床の時刻は、本番の起床時刻に合わせて固定する</li><li>食事は食べ慣れたものを、いつもの量で取る</li><li>体調が悪い場合は無理をせず、学校の案内（欠席時の扱いは学校ごとに異なります）を募集要項で確認する</li></ul><p>本番の週に入ったら、勉強の量を増やすのではなく、同じリズムを繰り返すことを優先してください。</p></section>
<section id="sec-5"><h2>保護者の動き方：連日受験の組み方と声かけ</h2><p>保護者の役割は、事務と環境の整備に絞るのが基本です。</p><ul><li>持ち物・集合時刻・経路と代替経路を、学校ごとに1枚に並べて前日までに確認する</li><li>連日で受験する場合は、結果や手応えの話題を、すべての試験が終わるまで持ち込まない</li><li>声かけは普段通りに留め、直前期だけ特別な言葉を増やさない</li></ul><p>子ども本人の直前期の過ごし方は、家庭の側の動きが静かであるほど安定します。終わった試験の検証は、本番がすべて終わってからにしてください。</p></section>
''',
 related=[("chugaku-juken-12gatsu-shutsugan", "中学受験2027・12月の出願チェックリスト", "中学受験"),
          ("heiganko-kimekata", "併願校の決め方", "受験計画"),
          ("chugaku-sansu-miss", "中学受験の算数でミスが多い子の対策", "中学受験"),
          ("chugaku-heiyo", "中学受験で塾を併用する場合の進め方", "中学受験")],
 specialty=('<section id="related-specialty"><h2>関連するページ</h2><p>中学受験全体の進め方は<a href="/junior-high-exam/">中学受験の個別指導</a>で、'
            '出願の手続きは<a href="/study-guides/chugaku-juken-12gatsu-shutsugan/">中学受験2027・12月の出願チェックリスト</a>で整理しています。'
            '現在の状況に合う対策の方向は、<a href="/shindan/">簡易AI診断</a>でも確認できます。</p></section>'),
 specialty_href="/junior-high-exam/", specialty_label="中学受験の個別指導",
 kuroda=kuroda_section("中学受験の本番直前対策", [
   "無料相談（45分）で、志望校と併願の日程、通っている塾のテスト結果を見て、直前期に残す作業とやめる作業を決めます。",
   "体験授業（60分3,000円）で、間違えた問題を一緒に解き直し、説明が本人に合うかを確かめます。",
   "続ける場合は、いまの塾と併用しながら、過去問の解き直しと当日の時間配分を週ごとに決め、本番までの計画を組み直します。",
 ]),
))

# ============================================================
# B. kokuritsu-koki-taisaku（国公立大学の後期日程）
# ============================================================
ARTICLES.append(dict(
 template="kyotsu-after-switch",
 slug="kokuritsu-koki-taisaku",
 title="国公立大学の後期日程対策｜出願判断と前期との両立｜黒田塾",
 desc="国公立大学の後期日程について、出願を判断する材料、前期日程との両立の仕方、小論文・面接・総合問題が中心になる後期の対策の進め方を整理します。具体的な日程や選抜方法は各大学の募集要項で確認する前提です。",
 short="国公立大学の後期日程対策",
 kw="国公立 後期日程 対策, 後期日程 出願 判断, 国公立 後期 小論文, 後期日程 前期 両立",
 faq=[
  ("後期日程は、出願したほうがよいですか？",
   "一概には言えません。判断の材料は、(1)共通テストの自己採点と、出願先の共通テストの配点の相性、(2)後期の選抜方法（小論文・面接・総合問題・学科試験のどれが中心か）が自分の得意な形式かどうか、(3)その大学・学部に進学する意思の強さ、の3つです。後期の出願は、前期の結果が分かる前に締め切られるため、「前期の結果を見てから考える」ことはできません。自己採点が終わった段階で、この3つをもとに決めてください。"),
  ("後期の対策は、いつから始めればよいですか？",
   "本格的な対策は前期日程が終わってからで間に合います。前期の前にやることは、出願先の選抜方法と形式の確認だけに絞ってください。小論文や面接が中心の大学では、形式に慣れるための確認を前期前に1〜2回行う程度に留め、前期の学科試験の準備を崩さないことが優先です。前期が終わったら、残りの期間はすべて後期の形式に合わせて使います。"),
  ("後期は前期より倍率が高いと聞きます。受ける意味はありますか？",
   "後期は募集人員が前期より少ない大学が多く、倍率の数字は高く出やすくなります。ただし、受験する層や選抜方法も前期とは異なるため、倍率の数字だけで判断はできません。見るべきは、出願先の選抜方法が自分の得意な形式かどうかと、共通テストの配点との相性です。なお、前期で合格し入学手続きをすると、後期の受験資格を失う取り扱いが一般的です。出願先の募集要項で必ず確認してください。"),
  ("自分の場合はどう進めればいいか分かりません。相談できますか？",
   "はい。後期に出願するかどうかは、自己採点・出願先の選抜方法・進学意思で判断が変わります。黒田塾では、無料相談（45分・オンライン）で、自己採点の見込みと出願を考える大学の募集要項をもとに、判断材料を一緒に整理できます。相談だけでも歓迎です。無理な勧誘はいたしません。"),
 ],
 body='''<h1>国公立大学の後期日程対策：出願の判断材料と、前期との両立の仕方</h1>
{BYLINE}
<p class="intro">国公立大学の後期日程は、前期日程の結果が分かる前に出願が締め切られ、前期の合格発表の後に試験が行われる、判断のタイミングが難しい日程です。選抜方法も前期とは異なり、小論文・面接・総合問題を中心とする大学が多くなります。この記事では、出願を判断する材料、前期との両立の仕方、後期の対策の中身を整理します。具体的な日程・配点・選抜方法は大学ごとに異なるため、必ず各大学の募集要項で確認してください。共通テスト後の全体の流れは<a href="/study-guides/kyotsu-after-switch/">共通テスト後の切り替え方</a>にまとめています。</p><div class="summary-box"><strong>この記事の要点</strong><ul><li>後期の出願は前期の結果を待てない。判断は共通テストの自己採点の段階で終える</li><li>判断材料は、自己採点と配点の相性、選抜方法が自分の形式に合うか、進学意思の強さの3つ</li><li>前期の前は形式の確認だけ。本格的な後期対策は前期終了後で間に合う</li><li>後期は小論文・面接・総合問題が中心の大学が多い。前期の学科対策とは別に型を用意する</li></ul></div>
<nav aria-label="この記事の目次" class="toc"><strong>この記事で分かること</strong><ol><li><a href="#sec-1">後期日程の位置づけ：結果を待たずに決める出願</a></li><li><a href="#sec-2">出願判断の3つの材料</a></li><li><a href="#sec-3">前期との両立：前期前は形式の確認だけ</a></li><li><a href="#sec-4">後期の対策の中身：小論文・面接・総合問題</a></li><li><a href="#sec-5">前期の結果発表後の動き</a></li></ol></nav>
<section id="sec-1">{TRUST}<h2>後期日程の位置づけ：結果を待たずに決める出願</h2><p>後期日程の判断が難しいのは、出願の締切が前期日程の結果発表より前に来ることです。流れは次の順番になります。</p><ol><li>共通テストの自己採点をもとに、前期・後期の出願先を決める</li><li>前期日程の試験を受ける</li><li>前期の結果を見て、後期を受けるかどうかを最終判断する</li></ol><p>つまり、出願そのものは「前期の出来が分からない状態」で行い、受験するかどうかは前期の結果の後に決める、という2段階の判断です。自己採点から出願までの進め方は、<a href="/study-guides/kyotsu-self-scoring/">共通テスト自己採点後の出願判断</a>にまとめています。出願期間や試験日は大学ごとに異なるため、この記事では具体的な日付は扱いません。</p></section>
<section id="sec-2"><h2>出願判断の3つの材料</h2><p>後期に出願するかどうかは、次の3つで判断します。</p><ul><li>自己採点と配点の相性：後期は共通テストの配点比重が高い大学もあります。自分の自己採点と、出願先の配点の組み合わせで見ます</li><li>選抜方法との相性：小論文・面接・総合問題・学科試験のどれが中心か。自分の得意な形式かどうかで、対策の見通しが変わります</li><li>進学意思の強さ：合格したら進学する意思がある大学に絞ります。前期で合格し入学手続きをすると後期の受験資格を失う取り扱いが一般的なため、「とりあえず出す」出願は意味を持ちにくくなります</li></ul><p>倍率の数字は、この3つの後で参考にする程度に留めてください。判断に使う数値は、自己採点と募集要項の配点だけです。</p></section>
<section id="sec-3"><h2>前期との両立：前期前は形式の確認だけ</h2><p>前期日程の前に後期の対策へ大きく時間を使うと、前期の学科試験の準備が崩れます。両立の原則は次の通りです。</p><ul><li>前期の前：出願先の選抜方法・形式の確認と、小論文・面接型の形式慣れを1〜2回だけ</li><li>前期の後：残りの期間はすべて後期の形式に合わせて使う</li><li>前期直前期の過ごし方そのものは、<a href="/study-guides/nijishiken-final-stage/">二次試験直前期の過ごし方</a>に沿って変えない</li></ul><p>後期の出願先が前期と大きく違う形式（学科試験中心→小論文中心など）の場合でも、前期前にやるのは「形式を知る」段階までです。書き方・答え方の仕上げは前期の後に回してください。</p></section>
<section id="sec-4"><h2>後期の対策の中身：小論文・面接・総合問題</h2><p>後期の選抜は、大学によって、小論文、面接、総合問題、学科試験、あるいはその組み合わせです。対策は形式ごとに分かれます。</p><ul><li>小論文：出願先の過去の課題の形式を確認し、制限字数と時間の中で「主張→根拠→まとめ」の型で書く練習をする</li><li>面接：志望理由と、学びたい内容を自分の言葉で説明できるようにする。想定質問への答えを文章ではなく話す形で用意する</li><li>総合問題・学科試験：出願先の出題形式に合わせ、資料の読み取りと記述の型を確認する</li></ul><p>いずれの形式でも、過去問や過去の課題が公開されている大学では、それが最も確実な対策材料です。公開の有無と範囲は、各大学の案内で確認してください。</p></section>
<section id="sec-5"><h2>前期の結果発表後の動き</h2><p>前期の結果が出た後は、判断を早く固定することが大切です。</p><ul><li>前期で合格した場合：入学手続きの期限と、後期の受験資格の扱いを募集要項で確認する</li><li>後期を受ける場合：残りの日数は後期の形式の仕上げだけに使い、新しい範囲には広げない</li><li>私立大学との関係：合格済みの私立の入学手続き期限と、後期の日程を並べて確認する</li></ul><p>後期の試験が終わるまでが受験期間です。結果発表後の手続き全体は、<a href="/study-guides/gokaku-happyo-tetsuzuki/">合格発表後の手続き</a>もあわせて確認してください。</p></section>
''',
 related=[("kyotsu-after-switch", "共通テスト後の切り替え方", "共通テスト"),
          ("kyotsu-self-scoring", "共通テスト自己採点後の出願判断", "共通テスト"),
          ("nijishiken-final-stage", "二次試験直前期の過ごし方", "二次試験"),
          ("heiganko-kimekata", "併願校の決め方", "受験計画")],
 specialty=('<section id="related-specialty"><h2>関連するガイドと専門対策ページ</h2><p>出願校の決め方は<a href="/study-guides/kyotsu-self-scoring/">共通テスト自己採点後の出願判断</a>で、'
            '前期直前期の過ごし方は<a href="/study-guides/nijishiken-final-stage/">二次試験直前期の過ごし方</a>で整理しています。'
            '二次試験・記述対策の全体像は<a href="/specialty/nijishiken/">二次試験・記述専門対策</a>をご覧ください。</p></section>'),
 specialty_href="/specialty/nijishiken/", specialty_label="二次試験・記述専門対策",
 kuroda=kuroda_section("国公立大学の後期日程対策", [
   "無料相談（45分）で、共通テストの自己採点の見込みと、出願を考える大学の選抜方法・配点を見て、後期に出願するかどうかを一緒に整理します。",
   "単発添削（1答案3,000円）や体験授業（60分3,000円）で、小論文や記述の答案を実際に見て、形式への合う・合わないを確かめられます。",
   "続ける場合は、前期と後期の日程に合わせて、形式ごとの仕上げの計画を週ごとに決めます。必要な分だけのプランを選べます。",
 ]),
))

# ============================================================
# C. koukou-juken-chokuzen（高校受験の直前1か月）
# ============================================================
ARTICLES.append(dict(
 template="koukou-maniawanai",
 slug="koukou-juken-chokuzen",
 title="高校受験の直前1か月の勉強計画｜公立入試に向けた仕上げ方｜黒田塾",
 desc="高校受験の直前1か月の勉強計画を整理します。内申が固まった後の時間の使い方、志望校の過去問の回し方、教科別の仕上げ、面接・作文がある場合の備え、私立入試との両立と体調管理です。",
 short="高校受験の直前1か月の勉強計画",
 kw="高校受験 直前 1ヶ月, 高校受験 直前 勉強計画, 公立高校 入試 直前 対策, 中3 直前期 勉強",
 faq=[
  ("直前1か月で、新しい問題集を買うべきですか？",
   "原則として買いません。この時期の新しい問題集は、学校のワークや過去問の解き直しの時間を奪います。やることは、志望校の過去問の解き直し、間違えた単元の確認、時間配分の固定に絞ってください。演習量が不足している教科がある場合だけ、その教科に絞った薄い問題集を1冊に限定します。"),
  ("内申点は、直前1か月でも変えられますか？",
   "多くの地域では、中3の成績はこの時期までに固まっていることが一般的です。ただし、成績の付け方や調査書の扱いは地域と学校で異なるため、正確なところは学校の説明で確認してください。直前1か月は、変えられない要素に時間を使うのではなく、当日点で伸ばせる部分（過去問の形式への慣れと、苦手単元の絞り込み）に集中するのが現実的です。"),
  ("私立高校の入試と公立の対策は、どう両立させますか？",
   "まず私立と公立の日程を1枚に並べ、公立の第一志望に時間を厚く配分してください。私立の過去問は形式に慣れる分だけに絞り、解き直しまで終えます。出題形式が公立と近い私立は、1校分の演習が公立の形式慣れにも使えます。私立の結果が出た後も、公立までの計画は変えず、決めた順番で進めることが大切です。"),
  ("自分の場合はどう進めればいいか分かりません。相談できますか？",
   "はい。直前1か月で残す作業は、志望校の形式・現在の取りこぼし・私立との日程で変わります。黒田塾では、無料相談（45分・オンライン）で、定期テストの答案と内申、志望校の入試の形をもとに、本番までにやることを一緒に整理できます。相談だけでも歓迎です。無理な勧誘はいたしません。"),
 ],
 body='''<h1>高校受験の直前1か月の勉強計画：内申から当日点へ、重心を移す仕上げ方</h1>
{BYLINE}
<p class="intro">高校受験の直前1か月は、内申のための勉強から、入試当日の得点のための勉強へ、重心を移す時期です。公立高校の入試は多くの地域で2月を中心に行われ、私立高校の入試がその前後に重なります。この記事では、直前1か月の時間の使い方、過去問の回し方、教科別の仕上げ、面接・作文の備えを整理します。入試の日程や選抜の仕組みは地域ごとに異なるため、具体的な内容は各地域の案内と志望校の募集要項で確認してください。中3の残り期間全体の組み直し方は、<a href="/study-guides/koukou-maniawanai/">中3から高校受験は間に合うか</a>にまとめています。</p><div class="summary-box"><strong>この記事の要点</strong><ul><li>直前1か月の中心は、志望校の過去問の解き直しと時間配分の固定。新しい問題集は買わない</li><li>内申は多くの地域で固まる時期。以後は当日点で伸ばせる部分に集中する</li><li>私立は形式に慣れる分だけ、公立の第一志望に時間を厚く配分する</li><li>面接・作文がある学校は、形式の確認と1〜2回の練習で足りる</li></ul></div>
<nav aria-label="この記事の目次" class="toc"><strong>この記事で分かること</strong><ol><li><a href="#sec-1">直前1か月の位置づけ：内申から当日点へ</a></li><li><a href="#sec-2">過去問の回し方：志望校の形式で時間を計る</a></li><li><a href="#sec-3">教科別の仕上げ：間違えた単元から逆に確認する</a></li><li><a href="#sec-4">面接・作文がある場合の備え</a></li><li><a href="#sec-5">私立入試との両立と、生活リズム</a></li></ol></nav>
<section id="sec-1">{TRUST}<h2>直前1か月の位置づけ：内申から当日点へ</h2><p>この時期に変わるのは、勉強の目的です。定期テストと内申のための勉強は多くの地域で区切りがつき、残りの時間は入試本番の形式に合わせた仕上げに使います。</p><ul><li>内申：多くの地域では中3の成績が固まる時期。仕組みは地域で異なるため、学校の説明で確認する</li><li>当日点：志望校の出題形式（問題の量、時間、記述の有無）に合わせた演習が中心になる</li><li>学校生活：卒業前の行事や手続きも重なるため、勉強時間は「毎日決まった枠」を先に確保する</li></ul><p>内申の仕組みと計算の考え方は、<a href="/study-guides/koukou-naishin/">高校受験の内申点の仕組み</a>にまとめています。直前1か月は、変えられない要素を心配する時間ではなく、当日点の準備に時間を使う時期として扱ってください。</p></section>
<section id="sec-2"><h2>過去問の回し方：志望校の形式で時間を計る</h2><p>過去問は、志望校（公立は都道府県の共通問題、私立は学校ごと）の形式で、本番と同じ時間で解くことが中心です。</p><ol><li>時間を計って解き、大問ごとの時間配分を記録する</li><li>間違えた問題は、知識の不足か、読み違いか、時間不足かを分ける</li><li>同じ形式の年度をもう一度解き直し、配分が守れるかを確認する</li></ol><p>解く年度数を増やすこと自体が目的ではありません。本番で「どの問題から解き、どこで見切るか」が決まっている状態を作ることが、直前期の過去問の役割です。</p></section>
<section id="sec-3"><h2>教科別の仕上げ：間違えた単元から逆に確認する</h2><p>教科別の作業は、新しい範囲の追加ではなく、過去問で間違えた単元から逆に確認する進め方に寄せます。</p><ul><li>英語：長文の解く順番と時間配分を志望校の形式で固定する。単語は過去問で出たものの確認に絞る</li><li>数学：計算と基本問題の取りこぼしをなくすことが先。大問の後半は、解く順番と見切りの基準を決める</li><li>国語・理科・社会：知識の抜けは間違えた範囲から確認する。範囲全体を復習し直さない</li></ul><p>教科ごとに「本番での解き方」が言える状態を目標にしてください。言えない教科がある場合は、その教科の解き直しを優先します。</p></section>
<section id="sec-4"><h2>面接・作文がある場合の備え</h2><p>面接や作文・小論文を実施する学校では、学科試験とは別に形式の備えが必要です。といっても、直前期に大きな時間は要りません。</p><ul><li>面接：志望理由と中学校で力を入れたことを、自分の言葉で話せるようにする。答えは丸暗記ではなく、要点を決めて話す形で用意する</li><li>作文：出題の形式（字数・時間）を確認し、同じ形式で1〜2回書いてみる</li><li>当日の服装や持ち物は、学校の案内に沿って前日までに確認する</li></ul><p>面接の進め方の詳細は、<a href="/study-guides/koukou-mensetsu/">高校受験の面接対策</a>にまとめています。実施の有無と形式は学校ごとに異なるため、募集要項で必ず確認してください。</p></section>
<section id="sec-5"><h2>私立入試との両立と、生活リズム</h2><p>私立高校の入試は、公立の前に行われることが多くあります。両立の原則は、公立の第一志望に時間を厚く配分することです。</p><ul><li>私立の過去問は形式に慣れる分だけに絞り、解き直しまで終える</li><li>私立の結果で一喜一憂せず、公立までの計画は決めた順番のまま進める</li><li>就寝・起床の時刻は本番の起床時刻に合わせて固定し、夜更かしの追い込みをしない</li></ul><p>直前1か月は、計画を作り直す時期ではなく、決めた計画を実行し、教科ごとの型を固定する時期です。本番の週は量を増やさず、同じリズムを繰り返してください。</p></section>
''',
 related=[("koukou-maniawanai", "中3から高校受験は間に合うか", "高校受験"),
          ("koukou-naishin", "高校受験の内申点の仕組み", "高校受験"),
          ("koukou-mensetsu", "高校受験の面接対策", "高校受験"),
          ("koukou-teiki-test", "高校受験と定期テストの両立", "高校受験")],
 specialty=('<section id="related-specialty"><h2>関連する学習ガイド</h2><p>この記事の内容とあわせて、次のガイドも参考にしてください。</p>'
            '<nav class="jump-links"><a href="/study-guides/koukou-naishin/">高校受験の内申点の仕組み</a>'
            '<a href="/study-guides/koukou-maniawanai/">中3から高校受験は間に合うか</a>'
            '<a href="/study-guides/koukou-mensetsu/">高校受験の面接対策</a>'
            '<a href="/study-guides/koukou-juken-online-juku/">高校受験のオンライン塾の選び方</a></nav></section>'),
 specialty_href="/study-guides/koukou-juken-online-juku/", specialty_label="高校受験のオンライン塾の選び方",
 kuroda=kuroda_section("高校受験の直前1か月の勉強計画", [
   "無料相談（45分）で、定期テストの答案と内申、志望校の入試の形を確かめ、直前1か月で残す作業とやめる作業を決めます。",
   "体験授業（60分3,000円）で、苦手な単元を解き直し、説明の仕方が合うかを確かめます。",
   "続ける場合は、過去問の解き直しと教科ごとの仕上げを一つの週間計画にまとめ、授業と面談で毎週確かめます。苦手な1教科だけの受講もできます。",
 ]),
))

for spec in ARTICLES:
    build_article(spec)

# ============================================================
# 孤立ページ対策：関連する既存記事から内部リンクを追加
# ============================================================
LINK_SOURCES = {
 "chugaku-juken-chokuzen": [
   ("chugaku-juken-12gatsu-shutsugan", "中学受験の本番直前対策（1月入試と2月本番の過ごし方）", "中学受験"),
   ("chugaku-shou6-aki-nobinai", "中学受験の本番直前対策（1月入試と2月本番の過ごし方）", "中学受験"),
 ],
 "kokuritsu-koki-taisaku": [
   ("kyotsu-after-switch", "国公立大学の後期日程対策（出願判断と前期との両立）", "後期日程"),
   ("nijishiken-final-stage", "国公立大学の後期日程対策（出願判断と前期との両立）", "後期日程"),
 ],
 "koukou-juken-chokuzen": [
   ("koukou-maniawanai", "高校受験の直前1か月の勉強計画（公立入試に向けた仕上げ方）", "高校受験"),
   ("koukou-chu3-aki", "高校受験の直前1か月の勉強計画（公立入試に向けた仕上げ方）", "高校受験"),
 ],
}
for new_slug, sources in LINK_SOURCES.items():
    for src_slug, label, theme in sources:
        p = ROOT / f"public/study-guides/{src_slug}/index.html"
        h = p.read_text(encoding="utf-8")
        if f"/study-guides/{new_slug}/" in h:
            print(f"{src_slug}: link to {new_slug} already present, skipped")
            continue
        item = (f'<li><a href="/study-guides/{new_slug}/">{label}</a>'
                f'<span class="r31-theme">（{theme}）</span></li>')
        h2, n = re.subn(r'(<ul class="r31-related-list">)', r'\1' + item, h, count=1)
        assert n == 1, f"r31 list not found in {src_slug}"
        p.write_text(h2, encoding="utf-8")
        print(f"{src_slug}: internal link to {new_slug} added")
print("r263 articles done")
