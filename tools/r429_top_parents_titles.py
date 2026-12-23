#!/usr/bin/env python3
# r429: (1) top-page direct links to /specialty/todai|waseda|keio/ + /for-parents/
#       (2) parent blocks for kyodai / march / igakubu-juku (total 20 pages)
#       (3) "対策" query title improvements for 20 major specialty pages
# Facts limited to each page's existing verified text. Idempotent.
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent / "public"
log = []

# ---------------------------------------------------------------- (1) top page
p = ROOT / "index.html"
t = p.read_text(encoding="utf-8")
if 'r429-top:start' in t:
    log.append('index: already present')
else:
    anchor = '<a href="/specialty/kyodai-juku/">'
    i = t.find(anchor)
    assert i >= 0, 'index: kyodai-juku anchor missing'
    todai_link = ('<!-- r429-top:start -->'
                  '<a class="r89-home" href="/specialty/todai/"><span>東大</span>東京大学対策の塾（オンライン個別指導）<span aria-hidden="true">↗</span></a>')
    t = t[:i] + todai_link + t[i:]
    anchor2 = '<a href="/online-juku/march/">'
    j = t.find(anchor2)
    assert j >= 0, 'index: online-juku/march anchor missing'
    sokei_links = ('<a class="r89-home" href="/specialty/waseda/"><span>早稲田</span>早稲田大学対策の塾（オンライン個別指導）<span aria-hidden="true">↗</span></a>'
                   '<a class="r89-home" href="/specialty/keio/"><span>慶應</span>慶應義塾大学対策の塾（オンライン個別指導）<span aria-hidden="true">↗</span></a>')
    t = t[:j] + sokei_links + t[j:]
    anchor3 = '公式LINEで「セミナー」と送る ↗</a></div></div></section>'
    k = t.find(anchor3)
    assert k >= 0, 'index: seminar anchor missing'
    parents_link = ('<p class="r429-parents-link"><a class="text-link" href="/for-parents/">保護者の方へ：費用・進み具合の共有・併願の確認事項をまとめた案内 →</a></p><!-- r429-top:end -->')
    t = t[:k + len(anchor3)] + parents_link + t[k + len(anchor3):]
    p.write_text(t, encoding="utf-8")
    log.append('index: todai/waseda/keio + for-parents links inserted')

# ---------------------------------------------------------------- (2) parent blocks
def parent_block(univ, fact1, fact3):
    return (f'<!-- r429-parents:start --><section class="r429-parents">'
            f'<h2>保護者の方へ：{univ}の受験で、ご家庭が確認しておきたい3点</h2>'
            f'<p>お子さまが{univ}を志望している場合、ご家庭で先に決めておくと迷いが減るのは、費用・共有・併願の3点です。</p>'
            f'<h3>1. 費用の総額</h3><p>{fact1}黒田塾は入塾金なし・月額のみ（税込・月4セット）で、志望学部による料金差はありません。総額の目安は<a href="/for-parents/">保護者向けの案内</a>と<a href="/pricing/">料金ページ</a>で確認できます。</p>'
            f'<h3>2. 進み具合の共有</h3><p>毎週の面談で決めた課題と終了条件、答案の添削結果、翌週の優先順位を、文章で残して共有します。聞き逃しても後から読み返せます。月1回は課題量・正答の推移・次の1か月の優先順位をまとめます。</p>'
            f'<h3>3. 併願と、やめる判断</h3><p>{fact3}合わない場合の退会・振替の条件は、契約前に文書で確認できます。</p>'
            f'<p>相談だけでも歓迎・無理な勧誘はしない・原則24時間以内に返信します。<a href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">保護者の方だけの無料相談（45分）を申し込む</a>／<a href="/for-parents/">保護者向けの案内をまとめて読む</a></p>'
            f'</section><!-- r429-parents:end -->')

BLOCKS = {
    'specialty/kyodai/index.html': (
        '<!-- r407-cite -->',
        parent_block(
            '京都大学',
            '京都大学の前期日程は、学部ごとに共通テストと個別学力検査の比率が異なります。たとえば文学部は共通テスト250点・個別500点、法学部は共通テスト285点・個別600点（2026年度）で、国語・数学・英語はいずれも記述式です。志望学部と配点比率を先に確定することが、費用と対策期間の見込みの出発点になります。',
            '京大は前期日程が中心になるため、併願は大阪大学・神戸大学・関関同立など形式の近い大学と並べて設計します。学部の配点比率に合わせた併願の組み立てを早めにご家庭でも共有しておくと、共通テスト後の出願判断がぶれません。')),
    'specialty/march/index.html': (
        '<!-- r407-cite -->',
        parent_block(
            'MARCH',
            'MARCHは5大学で学部・方式ごとに科目・配点が異なり、英語の配点が大きい大学が多いのが特徴です。志望学部と方式、併願する大学の組み合わせを先に決めないと費用と期間の見込みが立たないため、具体的な配点は各大学の募集要項で確認しながら設計することが出発点になります。',
            '併願は5大学を横に並べ、配点と形式の近さで組み合わせを決めます。大学ごとに仕上げの時期を分ける計画をご家庭でも共有しておくと、出願の判断が直前に集中しません。')),
    'specialty/igakubu-juku/index.html': (
        '</main>',
        parent_block(
            '医学部',
            '医学部は国公立と私立で選抜の組み立てが異なり、共通テストと二次・個別試験に面接・小論文が加わる大学も多いため、志望校と方式を先に固定して配点を読むことが出発点になります。黒田塾の医学部対策は英語・数学・国語・小論文・面接と学習計画が対象で、二次試験の理科（物理・化学・生物・地学）は除きます。理科は学校・予備校・専門教材と分担し、その演習時間を週の計画に先に置く前提で、費用と期間を見込む必要があります。',
            '併願は国公立の前期・後期、私立の複数日程、地域枠を分けて並べ、試験日が重ならないように組みます。面接・小論文の準備も重なるため、併願校の数と日程をご家庭でも早めに共有しておくと、直前の判断が落ち着きます。')),
}

for rel, (anchor, block) in BLOCKS.items():
    p = ROOT / rel
    t = p.read_text(encoding="utf-8")
    if 'r429-parents:start' in t:
        log.append(rel + ': already present'); continue
    assert 'r422-parents:start' not in t and 'r423-parents:start' not in t and 'r424-parents:start' not in t, rel + ': unexpected earlier parent block'
    i = t.find(anchor)
    assert i >= 0, rel + ': anchor missing'
    p.write_text(t[:i] + block + t[i:], encoding="utf-8")
    log.append(rel + ': parent block inserted')

# ---------------------------------------------------------------- (3) titles
TITLES = {
    'specialty/todai/index.html': (
        '東京大学｜東大卒塾長が直接指導｜黒田塾',
        '東京大学の受験対策｜配点から逆算する科目別の優先順位｜黒田塾'),
    'specialty/kyodai/index.html': (
        '京都大学｜京大の記述・配点の専門対策｜黒田塾',
        '京都大学の受験対策｜学部別の配点（共通テストと二次）と記述対策｜黒田塾'),
    'specialty/waseda/index.html': (
        '早稲田大学｜早稲田受験の個別指導｜黒田塾',
        '早稲田大学の受験対策｜学部別の配点と方式で決める｜黒田塾'),
    'specialty/keio/index.html': (
        '慶應義塾大学｜慶應合格実績多数の個別指導｜黒田塾',
        '慶應義塾大学の受験対策｜小論文の配点と学部別の方式｜黒田塾'),
    'specialty/meiji/index.html': (
        '明治大学の塾｜明治受験の個別指導・専門対策｜黒田塾',
        '明治大学の受験対策｜学部別の配点と英語の比重｜黒田塾'),
    'specialty/rikkyo/index.html': (
        '立教大学｜立教受験の個別指導・対策｜黒田塾',
        '立教大学の受験対策｜英語のスコア活用と当日2科目の仕上げ｜黒田塾'),
    'specialty/aoyama-gakuin/index.html': (
        '青山学院大学｜青学受験の個別指導｜黒田塾',
        '青山学院大学の受験対策｜全学部日程と個別学部日程の違い｜黒田塾'),
    'specialty/chuo/index.html': (
        '中央大学｜中央受験の個別指導・対策｜黒田塾',
        '中央大学の受験対策｜学部・方式別の配点から決める｜黒田塾'),
    'specialty/hosei/index.html': (
        '法政大学｜法政受験の個別指導・対策｜黒田塾',
        '法政大学の受験対策｜A方式・T日程と英語外部試験の使い方｜黒田塾'),
    'specialty/gakushuin/index.html': (
        '学習院大学｜学習院受験の個別指導｜黒田塾',
        '学習院大学の受験対策｜コア試験・プラス試験・共通テスト利用の3方式｜黒田塾'),
    'specialty/sophia/index.html': (
        '上智大学｜上智受験の個別指導・対策｜黒田塾',
        '上智大学の受験対策｜方式別の英語配点（100〜200点）とTEAPの活用｜黒田塾'),
    'specialty/doshisha/index.html': (
        '同志社大学｜同志社受験の個別指導｜黒田塾',
        '同志社大学の受験対策｜文系500点・英語200点の配点と日程の選び方｜黒田塾'),
    'specialty/ritsumeikan/index.html': (
        '立命館大学｜立命館受験の個別指導｜黒田塾',
        '立命館大学の受験対策｜全学統一320点・学部個別配点方式の選び方｜黒田塾'),
    'specialty/kansai/index.html': (
        '関西大学｜関大受験の個別指導・対策｜黒田塾',
        '関西大学の受験対策｜全学日程450点と英語配点の違い｜黒田塾'),
    'specialty/kwansei-gakuin/index.html': (
        '関西学院大学｜関学受験の個別指導｜黒田塾',
        '関西学院大学の受験対策｜傾斜配点型・均等配点型と英語の比重｜黒田塾'),
    'specialty/chiba/index.html': (
        '千葉大学｜千葉大受験の個別指導・対策｜黒田塾',
        '千葉大学の受験対策｜共通テスト475点＋二次900点（1,375点）の配点｜黒田塾'),
    'specialty/tsukuba/index.html': (
        '筑波大学｜筑波大受験の個別指導・対策｜黒田塾',
        '筑波大学の受験対策｜総合選抜と学類選抜の配点の違い｜黒田塾'),
    'specialty/hitotsubashi/index.html': (
        '一橋大学｜一橋受験の個別指導・対策｜黒田塾',
        '一橋大学の受験対策｜二次700〜820点・学部ごとに違う配点｜黒田塾'),
    'specialty/hokudai/index.html': (
        '北海道大学｜北海道大学受験の個別指導・対策｜黒田塾',
        '北海道大学の受験対策｜文系は共通テスト315点・個別450点の配点｜黒田塾'),
    'specialty/tohoku/index.html': (
        '東北大学｜文系4学部の2次対策｜黒田塾',
        '東北大学の受験対策｜文系4学部で違う配点の置き方｜黒田塾'),
}

for rel, (old, new) in TITLES.items():
    assert len(new) <= 42, rel + ': new title too long'
    p = ROOT / rel
    t = p.read_text(encoding="utf-8")
    if new in t:
        log.append(rel + ': title already new'); continue
    assert old in t, rel + ': old title not found'
    p.write_text(t.replace(old, new), encoding="utf-8")
    log.append(rel + ': title replaced')

print('\n'.join(log))
