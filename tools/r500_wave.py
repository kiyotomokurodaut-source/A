#!/usr/bin/env python3
# r500: 医学部系ページ3件へ「合格最低点の分析節＋FAQ3問」を追加する（冪等）。
# r497の次点候補（北里・東京医科・福岡）の展開・第2弾。
# 数値は ~/workspace/seo-sprint/data/anaba-dataset.csv（2026年度・出典種別つき）の検証済み値のみ。
# 北里・東京医科は二次情報源のため、節冒頭・表キャプション・出典・FAQすべてで
# 「二次情報源／公式公表値ではない」と明示する（r493青山学院・r495関西・r497順天堂の型）。
# 北里の322点は「第2次試験合格者の一次試験における最低点」で、一次試験そのものの
# 通過ラインではない旨を明記する。福岡の281点は公式公表値だが一次試験の合格最低点のため、
# その旨と「最終合格の最低点ではない」旨を全面に明記する。
# 旧帝の専用医学部ページは本体ページの分析節に医学科の値が掲載済みのため重複掲載を見送り。
# 既存の「医学部対策は可能だが二次試験の理科は除く」旨の明記は変更しない。
import json, sys, pathlib, re

BASE = pathlib.Path(__file__).resolve().parent.parent / 'public' / 'specialty'
LINE = 'https://lin.ee/VKV65IQ'

def cta(univ):
    return (f'<p>{univ}の方式選びや、最低点を踏まえた目標点の設定で迷っている{univ}志望の方へ。'
            f'大手より、親身に寄り添う個人塾として、代表が直接答案と計画を見ます。'
            f'まずは<a href="{LINE}">公式LINEの無料相談</a>へどうぞ。'
            f'相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>')

def cta_md(univ):
    return (f'{univ}の方式選びや、最低点を踏まえた目標点の設定で迷っている{univ}志望の方へ。'
            f'大手より、親身に寄り添う個人塾として、代表が直接答案と計画を見ます。'
            f'まずは [公式LINEの無料相談]({LINE})へどうぞ。'
            f'相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。')

def build_html(slug, cfg):
    rows = '\n'.join(
        f'<tr><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td></tr>' for r in cfg['rows'])
    steps = '\n'.join(f'<tr><td>{i+1}</td><td>{s}</td></tr>' for i, s in enumerate(cfg['steps']))
    return (
        f'<section id="r500-analysis-{slug}"><h2>{cfg["univ"]}の入試分析：合格最低点の見方（2026年度）</h2>\n'
        f'<p>{cfg["intro"]}</p>\n'
        f'<div class="table-scroll"><table class="guide-table"><caption>{cfg["caption"]}</caption>'
        f'<thead><tr><th>学部・学科（方式）</th><th>満点</th><th>合格最低点</th><th>最低点率</th></tr></thead><tbody>\n'
        f'{rows}\n</tbody></table></div>\n'
        f'<h3>{cfg["read_h"]}</h3>\n<p>{cfg["read_p"]}</p>\n'
        f'<h3>対策の優先順位</h3>\n'
        f'<div class="table-scroll"><table class="guide-table"><thead><tr><th>順番</th><th>決めること</th></tr></thead><tbody>\n'
        f'{steps}\n</tbody></table></div>\n'
        f'{cta(cfg["univ"])}\n'
        f'<p><small>出典：{cfg["source"]}</small></p>\n</section>\n')

def build_md(cfg):
    rows = '\n'.join(f'| {r[0]} | {r[1]} | {r[2]} | {r[3]} |' for r in cfg['rows'])
    steps = '\n'.join(f'| {i+1} | {s} |' for i, s in enumerate(cfg['steps']))
    return (
        f'## {cfg["univ"]}の入試分析：合格最低点の見方（2026年度）\n\n'
        f'{cfg["intro"]}\n\n'
        f'*{cfg["caption"]}*\n\n'
        f'| 学部・学科（方式） | 満点 | 合格最低点 | 最低点率 |\n| --- | --- | --- | --- |\n'
        f'{rows}\n\n'
        f'### {cfg["read_h"]}\n\n{cfg["read_p"]}\n\n'
        f'### 対策の優先順位\n\n'
        f'| 順番 | 決めること |\n| --- | --- |\n{steps}\n\n'
        f'{cta_md(cfg["univ"])}\n\n'
        f'出典：{cfg["source_md"]}\n\n')

def scan_node(s, start):
    depth = 0; in_str = False; esc = False
    for j in range(start, len(s)):
        c = s[j]
        if in_str:
            if esc: esc = False
            elif c == '\\': esc = True
            elif c == '"': in_str = False
        else:
            if c == '"': in_str = True
            elif c == '{': depth += 1
            elif c == '}':
                depth -= 1
                if depth == 0: return j + 1
    raise ValueError('node not closed')

def add_faq_jsonld(html, faqs):
    i = html.find('"@type":"FAQPage"')
    assert i >= 0, 'FAQPage not found'
    start = html.rfind('{', 0, i)
    end = scan_node(html, start)
    node = html[start:end]
    k = node.find('"mainEntity":[')
    assert k >= 0, 'mainEntity not found'
    arr_start = node.find('[', k)
    depth = 0; in_str = False; esc = False; arr_end = None
    for j in range(arr_start, len(node)):
        c = node[j]
        if in_str:
            if esc: esc = False
            elif c == '\\': esc = True
            elif c == '"': in_str = False
        else:
            if c == '"': in_str = True
            elif c == '[': depth += 1
            elif c == ']':
                depth -= 1
                if depth == 0: arr_end = j; break
    assert arr_end is not None
    items = ',' + ','.join(
        json.dumps({'@type': 'Question', 'name': q,
                    'acceptedAnswer': {'@type': 'Answer', 'text': a}},
                   ensure_ascii=False, separators=(',', ':')) for q, a in faqs)
    new_node = node[:arr_end] + items + node[arr_end:]
    json.loads(new_node)
    return html[:start] + new_node + html[end:]

def process(slug, cfg):
    hp = BASE / slug / 'index.html'
    mp = BASE / slug / 'index.md'
    html = hp.read_text(encoding='utf-8')
    md = mp.read_text(encoding='utf-8')
    marker = f'r500-analysis-{slug}'
    changed = False
    if marker not in html:
        anchor = '<section id="faq">'
        assert anchor in html, f'{slug}: faq anchor missing'
        html = html.replace(anchor, build_html(slug, cfg) + anchor, 1)
        last = html.rfind('<details class="answer-box">')
        assert last >= 0, f'{slug}: answer-box not found'
        dend = html.find('</details>', last)
        assert dend >= 0
        dend += len('</details>')
        details = ''.join(
            f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>' for q, a in cfg['faqs'])
        html = html[:dend] + details + html[dend:]
        html = add_faq_jsonld(html, cfg['faqs'])
        hp.write_text(html, encoding='utf-8')
        changed = True
    if 'の入試分析：合格最低点の見方（2026年度）' not in md:
        m0 = re.search(r'^## [^\n]*よくある質問[^\n]*$', md, re.M)
        assert m0, f'{slug}: md faq anchor missing'
        md = md[:m0.start()] + build_md(cfg) + md[m0.start():]
        m = re.search(r'^## [^\n]*よくある質問[^\n]*$', md, re.M)
        assert m, f'{slug}: md faq heading missing'
        fi2 = m.start()
        nxt = md.find('\n## ', fi2 + 1)
        assert nxt >= 0, f'{slug}: md next heading missing'
        faq_md = ''.join(f'{q}\n\n{a}\n\n' for q, a in cfg['faqs'])
        md = md[:nxt+1] + faq_md + md[nxt+1:]
        mp.write_text(md, encoding='utf-8')
        changed = True
    print(f'{slug}: {"applied" if changed else "already applied, skip"}')
    return changed

CONFIGS = {}

CONFIGS['kitasato-igaku'] = {
 'univ': '北里大学医学部',
 'intro': 'このページで扱う合格最低点は、二次情報源に基づく値で、公式公表値ではありません。北里大学の公式原典では直接確認できなかったため、ここに載せる322点は、大学回答に基づく大学受験パスナビ（旺文社）や、大学公表資料を引く医学部受験メディアで確認した値です。しかもこの322点は、第2次試験の合格者の中で一次試験の得点が最も低かった人の点数で、一次試験そのものの通過ライン（一次合格の最低点）ではありません。数値の扱いには注意し、出願判断の正本は大学の公式発表としてください。',
 'caption': '北里大学 医学部医学科 一般選抜の合格最低点（2026年度・二次情報源に基づく値で、公式公表値ではありません。第2次試験合格者の一次試験における最低点）',
 'rows': [
   ('医学部 医学科（一般選抜・第2次試験合格者の一次試験最低点）', '500', '322', '64.4%'),
 ],
 'read_h': '読み方：322点（64.4%）は「最終合格者の一次試験の最低点」。一次の通過ラインではない',
 'read_p': '一般選抜の一次試験は英語・数学・理科2科目の計4科目で、満点は500点です。二次情報源に基づく値では、第2次試験まで進んで合格した人の中で、一次試験の得点が最も低かったのは322点（64.4%）でした。これは「一次試験で322点取れば一次に合格する」という意味ではなく、一次の通過ラインそのものはこの値からは分かりません。逆に言えば、最終合格者でも一次試験は64%台の人がいたという読み方になります。ただし二次情報源の参考値である点は割り引いて受け止め、目標はこの値ちょうどではなく余裕を持って置いてください。',
 'steps': [
   '322点は二次情報源の参考値と位置づけ、一次試験（500点満点）の目標はその上に余裕を持って置く',
   '一次の科目配分（英語・数学・理科2科目）を要項で確認し、科目ごとの得点計画に落とす',
   '数値は二次情報源として扱い、出願の最終判断は大学の公式発表と募集要項で確認する',
 ],
 'source': '大学受験パスナビ（旺文社）の北里大学医学部のページ（<a href="https://passnavi.obunsha.co.jp/univ/2320/bairitsu/?facultyID=025">パスナビ</a>）および大学公表資料を引く医学部受験メディアに基づく二次情報源の値です。322点は第2次試験合格者の一次試験における最低点で、北里大学の公式原典では直接確認できておらず、公式公表値ではありません。最低点率は最低点÷満点の計算値です。配点・日程は年度で変わるため、出願年度の募集要項と公式発表で必ず確認してください。',
 'source_md': '大学受験パスナビ（旺文社）の北里大学医学部のページ（[パスナビ](https://passnavi.obunsha.co.jp/univ/2320/bairitsu/?facultyID=025)）および大学公表資料を引く医学部受験メディアに基づく二次情報源の値です。322点は第2次試験合格者の一次試験における最低点で、北里大学の公式原典では直接確認できておらず、公式公表値ではありません。最低点率は最低点÷満点の計算値です。配点・日程は年度で変わるため、出願年度の募集要項と公式発表で必ず確認してください。',
 'faqs': [
   ('北里大学医学部の合格最低点はどのくらいですか？',
    '二次情報源に基づく値では、2026年度一般選抜で第2次試験の合格者の一次試験における最低点は322点（満点500点、64.4%）です。大学の公式原典では直接確認できていない値で、公式公表値ではありません。また、これは一次試験そのものの通過ラインではなく、最終合格者の一次試験の最低点です。'),
   ('北里大学医学部の合格最低点はなぜ公式公表値ではないのですか？',
    '北里大学の公式原典で合格最低点を直接確認できなかったためです。このページの数値は、大学回答に基づく大学受験パスナビや、大学公表資料を引く医学部受験メディアで確認した二次情報源の値で、参考として扱ってください。'),
   ('北里大学医学部の一次試験では何点を目標にすればよいですか？',
    '二次情報源の値では、最終合格者の一次試験の最低点は322点（64.4%）でした。ただしこれは一次の通過ラインではなく、年度によっても動きます。目標はこの値ちょうどではなく余裕を持って置き、最終的な判断は大学の公式発表で確認してください。'),
 ],
}

CONFIGS['tokyo-ika'] = {
 'univ': '東京医科大学',
 'intro': 'このページで扱う合格最低点は、二次情報源に基づく値で、公式公表値ではありません。東京医科大学の公式資料「2026年度入学者選抜実施結果」には合格最低点の記載がなく、ここに載せる326点は、大学が公表した第2次試験の合格最低点とされる値を、公式資料に基づく二次資料で確認したものです。数値の扱いには注意し、出願判断の正本は大学の公式発表としてください。',
 'caption': '東京医科大学 医学部医学科 一般選抜・第2次試験の合格最低点（2026年度・二次情報源に基づく値で、公式公表値ではありません）',
 'rows': [
   ('医学部 医学科（一般選抜・第2次試験合格最低点）', '500', '326', '65.2%'),
 ],
 'read_h': '読み方：326点（65.2%）は第2次試験の合格最低点とされる値。ただし二次情報源として割り引いて読む',
 'read_p': '一般選抜の一次試験は英語・数学・理科2科目の計4科目です。二次情報源に基づく値では、第2次試験の合格最低点は326点（満点500点、65.2%）とされています。大学の公式の実施結果資料そのものには合格最低点が載っていないため、この値は公式資料に基づく二次資料で確認した参考値です。年度の判定や目標設定の目安には使えますが、最終的な判断は大学の公式発表と募集要項で確認してください。目標は最低点ちょうどではなく、少し上に置くのが基本です。',
 'steps': [
   '第2次試験の合格最低点とされる326点（500点満点）を把握し、目標はその少し上に置く',
   '一次の科目配分（英語・数学・理科2科目）を要項で確認し、科目ごとの得点計画に落とす',
   '数値は二次情報源の参考値として扱い、出願の最終判断は大学の公式発表で確認する',
 ],
 'source': '東京医科大学公式「2026年度入学者選抜実施結果」（<a href="https://admissions-tokyo-med.jp/wp-content/uploads/2024/12/med-data.pdf">公式PDF</a>）に基づく二次資料（進学塾リオンの記事ほか）で確認した二次情報源の値です。同PDF自体には合格最低点の記載がなく、326点は公式公表値ではありません。最低点率は最低点÷満点の計算値です。配点・日程は年度で変わるため、出願年度の募集要項と公式発表で必ず確認してください。',
 'source_md': '東京医科大学公式「2026年度入学者選抜実施結果」（[公式PDF](https://admissions-tokyo-med.jp/wp-content/uploads/2024/12/med-data.pdf)）に基づく二次資料（進学塾リオンの記事ほか）で確認した二次情報源の値です。同PDF自体には合格最低点の記載がなく、326点は公式公表値ではありません。最低点率は最低点÷満点の計算値です。配点・日程は年度で変わるため、出願年度の募集要項と公式発表で必ず確認してください。',
 'faqs': [
   ('東京医科大学の合格最低点はどのくらいですか？',
    '二次情報源に基づく値では、2026年度一般選抜の第2次試験の合格最低点は326点（満点500点、65.2%）とされています。大学の公式資料「2026年度入学者選抜実施結果」には合格最低点の記載がなく、公式公表値ではない点に注意してください。'),
   ('東京医科大学の合格最低点はなぜ公式公表値ではないのですか？',
    '東京医科大学の公式の実施結果資料には、合格最低点が記載されていないためです。このページの数値は、公式資料に基づく二次資料で確認した二次情報源の値で、参考として扱ってください。'),
   ('東京医科大学では何点を目標にすればよいですか？',
    '二次情報源の値では第2次試験の合格最低点は326点（65.2%）とされています。最低点は年度によって動くため、目標はこの値ちょうどではなく少し上に置き、最終的な判断は大学の公式発表で確認してください。'),
 ],
}

CONFIGS['fukuoka-daigaku-igaku'] = {
 'univ': '福岡大学医学部',
 'intro': '福岡大学は、入試状況を公式に公表しています。このページでは医学部医学科の一般選抜（系統別日程）の値を扱います。公表されている合格最低点281点は、一次試験の合格最低点です（一次選考400点満点、公式表の注記による）。一次試験は外国語・数学・理科2科目です。第2次試験を含めた最終合格の最低点は、この281点ではありません。公式資料では、系統別日程の二次合格者は123人（追加合格28人を除く）とされています。',
 'caption': '福岡大学 医学部医学科 一般選抜（系統別日程）・一次試験の合格最低点（2026年度・公式公表値、最終合格の最低点ではない）',
 'rows': [
   ('医学部 医学科（一般選抜 系統別日程・一次試験）', '400', '281', '70.3%'),
 ],
 'read_h': '読み方：281点（70.3%）は一次試験の通過ライン。最終合格の最低点ではない',
 'read_p': '系統別日程の一次試験の合格最低点は281点（満点400点）で、率は70.3%です。一次の科目は外国語・数学・理科2科目です。この値は一次試験の通過ラインであり、第2次試験を含めた最終合格の最低点は公表されていません。「70%取れば最終合格できる」という読み方は誤りで、一次は通過点、最終合格は二次試験の出来も含めて決まります。目標設定では、一次の最低点をそのまま目指すのではなく、少し上に置いてください。',
 'steps': [
   '系統別日程の一次試験（400点満点）で最低点281点を上回る得点を目標に置く',
   '一次の科目配分（外国語・数学・理科2科目）を要項で確認し、科目ごとの得点計画に落とす',
   '第2次試験の準備は別枠として、一次対策と並行して早めに着手する',
 ],
 'source': '福岡大学公式「令和8年度 入試状況」（<a href="https://nyushi.fukuoka-u.ac.jp/cms/wp-content/uploads/2026/05/jyokyo2026.pdf">公式PDF</a>）。281点は一次試験の合格最低点です（一次選考400点満点、公式表の注記による）。第2次試験を含めた最終合格の最低点は公表されていません。最低点率は最低点÷満点の計算値です。配点・日程は年度で変わるため、出願年度の募集要項で必ず確認してください。',
 'source_md': '福岡大学公式「令和8年度 入試状況」（[公式PDF](https://nyushi.fukuoka-u.ac.jp/cms/wp-content/uploads/2026/05/jyokyo2026.pdf)）。281点は一次試験の合格最低点です（一次選考400点満点、公式表の注記による）。第2次試験を含めた最終合格の最低点は公表されていません。最低点率は最低点÷満点の計算値です。配点・日程は年度で変わるため、出願年度の募集要項で必ず確認してください。',
 'faqs': [
   ('福岡大学医学部の合格最低点はどのくらいですか？',
    '公式公表値では、2026年度一般選抜（系統別日程）の一次試験の合格最低点は281点（満点400点、70.3%）です。これは一次試験の通過ラインで、第2次試験を含めた最終合格の最低点は公表されていません。'),
   ('福岡大学医学部の最終合格の最低点は公表されていますか？',
    '公表されていません。公式に確認できるのは一次試験の合格最低点のみです。そのため、一次の数値だけで最終合格のラインを判断することはできません。'),
   ('福岡大学医学部の一次試験では何点を目標にすればよいですか？',
    '最低点はその年度の一次合格者の中で最も低かった得点で、年度によって動きます。2026年度系統別日程の最低点は281点（70.3%）でしたが、目標はこの値ちょうどではなく、少し上に置くのが基本です。'),
 ],
}

if __name__ == '__main__':
    targets = sys.argv[1:] or list(CONFIGS)
    changed = 0
    for slug in targets:
        if process(slug, CONFIGS[slug]):
            changed += 1
    print(f'changed: {changed}')
