#!/usr/bin/env python3
# r422: /for-parents/ restructure (8 H2, CTA consolidation), 12-item checklist,
# /faq/ parent anxiety FAQs, Tier A parent blocks (todai/waseda/keio). Idempotent.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "public"
log = []

def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")

def write(rel, t):
    (ROOT / rel).write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- for-parents
TABLE12 = """<h3>契約前に確認する12項目｜黒田塾の答えを明記します</h3><p>保護者の不安の多くは、費用と条件が先に分からないことから来ます。「確認してください」で終わらせず、公表している答えはここに明記します。契約条件の詳細（振替・退会・休会・返金）は、契約前に文書でお渡しします。</p><div class="table-scroll"><table class="guide-table"><caption>保護者が知りたい12項目と、黒田塾の答え</caption><thead><tr><th>項目</th><th>黒田塾の答え</th></tr></thead><tbody><tr><td>1. 費用総額</td><td>月額5プラン（20,000円〜120,000円・税込・月4セット）を公開しています。12か月続けた場合と年間一括（12か月分を10か月分の額で前払い）の総額は、このページの「費用の見通しを、年間で確認する」に掲載しています。志望校による料金差はありません</td></tr><tr><td>2. 入塾金</td><td>ありません。費用は月額のみです</td></tr><tr><td>3. 教材費</td><td>面談を含むプランでは、生徒専用のオーダーメイド教材の作成費が月額に含まれます。市販教材の購入費は実費です。授業のみプランの教材の扱いは契約前に確認してください</td></tr><tr><td>4. 振替</td><td>条件は契約前に文書でお渡しし、内容を確認してから契約します。口頭の説明だけで契約を進めることはしません</td></tr><tr><td>5. 退会・休会</td><td>条件は契約前に文書でお渡しし、内容を確認してから契約します。無料相談を受けても入塾は任意で、無理な勧誘はしません</td></tr><tr><td>6. 三者面談の有無</td><td>面談＋授業（週2回・週3回）のプランには、保護者面談が月1回含まれます。週1回のプランと面談のみのプランでの扱いは、契約前に確認してください</td></tr><tr><td>7. 共有の頻度と形</td><td>毎週の面談で決めた課題と終了条件、答案の添削結果を文章で残して共有します。月1回は、課題量・正答の推移・次の1か月の優先順位をまとめます</td></tr><tr><td>8. 個人情報の扱い</td><td><a href="/privacy/">プライバシーポリシー</a>で、利用目的・管理方法・第三者提供の考え方を公表しています。成績・答案・氏名・相談内容を、本人の同意なく広告やSNSに掲載しません</td></tr><tr><td>9. 送迎の要否</td><td>不要です。完全オンラインのため、自宅から受講できます</td></tr><tr><td>10. 兄弟割・紹介</td><td>兄弟向けの別料金（兄弟割）は設けていません。紹介プログラムはあり、紹介された方が無料相談を受けると、紹介した方に単発添削1回無料券かスポット相談30分無料を進呈します（条件は<a href="/referral/">紹介プログラム</a>のページ）</td></tr><tr><td>11. 返金条件</td><td>契約前に文書でお渡しし、内容を確認してから契約します。年間一括の途中解約の扱いも、契約前に確認してください</td></tr><tr><td>12. 緊急時の連絡先</td><td>電話 090-8473-2403（受付時間：月〜金 10:00〜21:00／土 10:00〜18:00／日曜休み）と<a href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">公式LINE</a>（返信は原則24時間以内）です</td></tr></tbody></table></div>"""

def split_segments(inner):
    """Split main inner HTML into top-level segments (concatenation == inner)."""
    tag_re = re.compile(r'<!--.*?-->|<(/?)(section|div|nav|table|ul|p)\b[^>]*?(/?)>', re.S)
    starts = []
    depth = 0
    for m in tag_re.finditer(inner):
        if m.group(0).startswith('<!--'):
            if depth == 0:
                starts.append(m.start())
            continue
        closing, tag, selfclose = m.group(1), m.group(2), m.group(3)
        if tag == 'p':
            if depth == 0 and not closing:
                starts.append(m.start())
            continue
        if closing:
            depth -= 1
        else:
            if depth == 0:
                starts.append(m.start())
            if not selfclose:
                depth += 1
    starts = sorted(set(starts))
    segs = []
    if starts and starts[0] > 0:
        segs.append(inner[:starts[0]])
        bounds = starts
    else:
        bounds = starts
    for i, s in enumerate(bounds):
        e = bounds[i + 1] if i + 1 < len(bounds) else len(inner)
        segs.append(inner[s:e])
    # merge comment-only segments into the following segment
    merged = []
    buf = ""
    for s in segs:
        stripped = re.sub(r'<!--.*?-->', '', s, flags=re.S).strip()
        if stripped == "":
            buf += s
        else:
            merged.append(buf + s)
            buf = ""
    if buf:
        if merged:
            merged[-1] += buf
        else:
            merged.append(buf)
    return merged

CHECKS = [
    ('breadcrumb', 'パンくずリスト'),
    ('hero', 'r21-hero'),
    ('kp-p', 'kp:personal-ext'),
    ('s1', 'まず、ご家庭の状況に近い入口から'),
    ('s2', '塾を比較するとき、先に確認したい5項目'),
    ('profile', 'r21-profile'),
    ('method', '進め方は「黒田式メソッド」として公開しています'),
    ('s5', '45分の無料相談で、まず整理する3つのこと'),
    ('trust', '担当と実績は、ここで確認できます'),
    ('price-first', '必要な支援と料金を、先に確認できます'),
    ('sample', '紙で試したい方へ：無料の学習見本4枚'),
    ('share', 'この案内を、必要なご家庭へ伝える'),
    ('oya', '大学受験で、保護者ができることは何ですか？'),
    ('progress', 'id="progress-sharing"'),
    ('r202cta', 'r202-cta'),
    ('cost', 'id="cost-plan"'),
    ('r67', 'id="r67-cta-parents"'),
    ('r27cta', 'r27-cta'),
    ('s54-p', 's49-guides-note'),
    ('referral-sec', 'お知り合いへの紹介について'),
    ('d116-p', 'd116:support'),
    ('d118-p', 'd118:nagare'),
    ('sansha', 'id="r197-sansha"'),
    ('benkyo-shinai', 'id="r206-benkyo-shinai"'),
    ('mimamori', 'id="r206-mimamori"'),
    ('mendan-shitsumon', 'id="r206-mendan-shitsumon"'),
    ('gakuhi', 'id="r225-gakuhi-sodan"'),
    ('nyugaku', 'id="r226-nyugaku-shorui-fubi"'),
    ('wire', 'id="r362a-wire"'),
    ('faq', '<section id="faq">'),
    ('related-nav', 'r21-related'),
    ('learning-env', 'id="learning-env-links"'),
    ('specialty-links', 'id="specialty-guide-links"'),
    ('seasonal', 'id="seasonal-links-27"'),
    ('author', 'id="author-profile"'),
    ('wiring', 'id="r367a-wiring"'),
    ('parents-guide', 'id="r372b-parents"'),
    ('jump-nav', 'jump-links'),
    ('r385', 'id="r385-guide-links"'),
    ('s90-nav', 's90-rel'),
    ('r397e-p', 'r397e-contextual'),
    ('cite', '引用ブロック：この「黒田塾」の要点'),
    ('free-materials', 'id="r405c-free-materials"'),
    ('osusume-link', 'id="r409-osusume-link"'),
    ('s78', 'id="s78-hub"'),
    ('awase', 'あわせて読む学習ガイド（無料）'),
]

ORDER = ['breadcrumb', 'hero', 'kp-p', 's1', 's2', 'profile', 'method', 'trust',
         'price-first', 'sample', 'share', 'progress', 'cost', 's54-p',
         'referral-sec', 'd116-p', 'd118-p', 'sansha', 'mendan-shitsumon',
         'benkyo-shinai', 'mimamori', 'oya', 'gakuhi', 'nyugaku', 'wire',
         'faq', 'related-nav', 'learning-env', 'specialty-links', 'seasonal',
         'author', 'wiring', 'parents-guide', 'jump-nav', 'r385', 's90-nav',
         'r397e-p', 'cite', 'free-materials', 'osusume-link', 'awase', 's78',
         's5', 'r67']
REMOVE = {'r202cta', 'r27cta'}
DEMOTE = {'profile', 'method', 'trust', 'price-first', 'sample', 'share',
          'referral-sec', 'mendan-shitsumon', 'mimamori', 'oya', 'gakuhi',
          'nyugaku', 'wire', 'learning-env', 'specialty-links', 'seasonal',
          'author', 'wiring', 'parents-guide', 'r385', 'cite',
          'free-materials', 'osusume-link', 'awase', 's78', 'r67'}

def classify(seg):
    for key, needle in CHECKS:
        if needle in seg:
            return key
    return None

def demote(seg):
    return seg.replace('<h2', '<h3').replace('</h2>', '</h3>')

def demote_first_h2_after(seg, marker):
    i = seg.find(marker)
    assert i >= 0, 'marker missing: ' + marker
    j = seg.find('<h2', i)
    assert j >= 0, 'h2 missing after ' + marker
    seg = seg[:j] + '<h3' + seg[j + 3:]
    k = seg.find('</h2>', j)
    seg = seg[:k] + '</h3>' + seg[k + 5:]
    return seg

def restructure_for_parents():
    rel = 'for-parents/index.html'
    t = read(rel)
    if 'id="r422-12items"' in t:
        log.append(rel + ': already restructured')
        return
    mi = t.find('<main')
    mstart = t.find('>', mi) + 1
    mend = t.find('</main>')
    inner = t[mstart:mend]
    segs = split_segments(inner)
    assert ''.join(segs) == inner, 'segment split mismatch'
    by_key = {}
    others = []
    for s in segs:
        k = classify(s)
        if k is None:
            others.append(s)
            log.append('for-parents: UNCLASSIFIED segment: ' + re.sub(r'\s+', ' ', s[:90]))
        else:
            assert k not in by_key, 'duplicate key ' + k
            by_key[k] = s
    # --- edits ---
    s1 = by_key['s1']
    s1 = demote_first_h2_after(s1, 'id="r421-checklist"')
    s1 = demote_first_h2_after(s1, 'id="cite-summary"')
    by_key['s1'] = s1
    s2 = by_key['s2']
    s2 = s2.replace('塾を比較するとき、先に確認したい5項目', '塾選びで確認する5項目')
    idx = s2.rfind('</section>')
    s2 = s2[:idx] + '<div id="r422-12items">' + TABLE12 + '</div>' + s2[idx:]
    by_key['s2'] = s2
    pr = by_key['progress']
    pr = pr.replace('入塾後に、何がどう進むか｜保護者の方に共有する4ステップ',
                    '入塾後の共有｜進み具合を週次・月次で文章で残す')
    pr = pr.replace('<h2>週次で、何が共有されるのか</h2>', '<h3>週次で、何が共有されるのか</h3>')
    by_key['progress'] = pr
    by_key['sansha'] = by_key['sansha'].replace(
        '塾の三者面談で進路相談をするとき：生徒・保護者・塾で確認すること',
        '三者面談で確認すること｜生徒・保護者・塾で進路をそろえる')
    by_key['s5'] = by_key['s5'].replace(
        '45分の無料相談で、まず整理する3つのこと',
        '無料相談（45分）｜申し込む前に整理する3つのこと')
    for k in DEMOTE:
        if k in by_key:
            by_key[k] = demote(by_key[k])
    out = []
    for k in ORDER:
        if k in REMOVE:
            continue
        if k in by_key:
            out.append(by_key[k])
    # unclassified segments keep original relative order, placed before s5 block
    tail = []
    for k in ('s5', 'r67'):
        if k in by_key:
            tail.append(by_key[k])
    body = out[:-len(tail)] if tail else out
    new_inner = ''.join(body) + ''.join(others) + ''.join(tail)
    t = t[:mstart] + new_inner + t[mend:]
    write(rel, t)
    log.append(rel + ': restructured (removed r202/r27 CTA, 8 H2, 12-item table)')

# ---------------------------------------------------------------- /faq/
FAQ_NEW = [
    ('担当の先生は途中で変わりますか？',
     '変わりません。授業・学習計画・答案添削は、代表の黒田清友が全回を一人で担当します。講師の交代はありません。'),
    ('通塾の送迎は必要ですか？',
     '必要ありません。黒田塾は教室を持たないオンライン専業で、全国どこからでも自宅で受講できます。送迎にかかる時間もありません。'),
    ('保護者は、どこまで関わればよいですか？',
     'お子さまの無料面談では、保護者様の同席が必須です（保護者様のみのご相談もできます）。入塾後は、面談で決めた計画と進み具合を文章で共有します。面談＋授業（週2回・週3回）のプランには保護者面談が月1回含まれます。日々の学習そのものは本人と塾で進めるため、毎日の管理を保護者の方が担う形ではありません。'),
    ('オンラインの授業で、集中できるか心配です。',
     '授業は1回60分の1対1です。毎週の面談で課題と終わりの条件を決め、進み具合を確認します。答案の添削は直す点を絞って返却し、「次に直す一点」を添えます。通話が苦手な場合は、テキストだけで進めることもできます。'),
]
FAQ_LAST_Q = '成績が下がったときはどうしますか？'

def faq_add():
    rel = 'faq/index.html'
    t = read(rel)
    dirty = False
    for q, a in FAQ_NEW:
        if f'<summary>{q}</summary>' not in t:
            anchor = f'<summary>{FAQ_LAST_Q}</summary>'
            i = t.find(anchor)
            assert i >= 0, 'faq visible anchor missing'
            j = t.find('</details>', i)
            block = f'<details class="r6-faq"><summary>{q}</summary><p>{a}</p></details>'
            t = t[:j + len('</details>')] + block + t[j + len('</details>'):]
            dirty = True
        if f'"name":"{q}"' not in t:
            anchor = f'"name":"{FAQ_LAST_Q}"'
            i = t.find(anchor)
            assert i >= 0, 'faq json anchor missing'
            j = t.find('"}}', i)
            assert j >= 0
            obj = (',{ "@type":"Question","name":' + json.dumps(q, ensure_ascii=False) +
                   ',"acceptedAnswer":{"@type":"Answer","text":' + json.dumps(a, ensure_ascii=False) + '}}')
            obj = obj.replace('{ "@type"', '{"@type"')
            t = t[:j + 3] + obj + t[j + 3:]
            dirty = True
    if dirty:
        write(rel, t)
        log.append(rel + ': added 4 parent anxiety FAQs (visible + JSON-LD)')
    else:
        log.append(rel + ': FAQs already present')

# ---------------------------------------------------------------- Tier A blocks
def parent_block(univ, fact1, fact3):
    return (f'<!-- r422-parents:start --><section class="r422-parents">'
            f'<h2>保護者の方へ：{univ}の受験で、ご家庭が確認しておきたい3点</h2>'
            f'<p>お子さまが{univ}を志望している場合、ご家庭で先に決めておくと迷いが減るのは、費用・共有・併願の3点です。</p>'
            f'<h3>1. 費用の総額</h3><p>{fact1}黒田塾は入塾金なし・月額のみ（税込・月4セット）で、志望学部による料金差はありません。総額の目安は<a href="/for-parents/">保護者向けの案内</a>と<a href="/pricing/">料金ページ</a>で確認できます。</p>'
            f'<h3>2. 進み具合の共有</h3><p>毎週の面談で決めた課題と終了条件、答案の添削結果、翌週の優先順位を、文章で残して共有します。聞き逃しても後から読み返せます。月1回は課題量・正答の推移・次の1か月の優先順位をまとめます。</p>'
            f'<h3>3. 併願と、やめる判断</h3><p>{fact3}合わない場合の退会・振替の条件は、契約前に文書で確認できます。</p>'
            f'<p><a href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">保護者の方だけの無料相談（45分）を申し込む</a>／<a href="/for-parents/">保護者向けの案内をまとめて読む</a></p>'
            f'</section><!-- r422-parents:end -->')

BLOCKS = {
    'specialty/todai/index.html': parent_block(
        '東京大学',
        '東京大学の二次試験は、国語・数学・英語・地歴・理科の記述式を組み合わせ、学部ごとに配点が定められています。科目数が多く記述の比重が高いため、対策は共通テストと二次の配点比率を見ながら、長めの期間で見込む必要があります。',
        '東京大学は前期課程（教養学部）で2年間学んでから専門へ進む進学選択があり、志望学部・学科の確定が対策の出発点になります。国公立の併願は日程の重なりで組み方が限られるため、出願の組み立ては早めにご家庭でも共有しておくと安心です。'),
    'specialty/waseda/index.html': parent_block(
        '早稲田大学',
        '早稲田大学は、学部ごとに受験科目・配点・出題形式が大きく異なります。政治経済学部の総合問題のような学部独自の形式もあるため、志望学部を決めた時点から対策を学部単位に切り替える必要があり、学部が決まる時期によって対策期間の見込みが変わります。',
        '学部ごとに形式が異なるため、学部をまたぐ併願は対策が分散しやすくなります。第一志望の学部を軸に、形式の近い併願先を組み立てることが大切です。方式の選択は早めに決め、ご家庭でも共有しておくと安心です。'),
    'specialty/keio/index.html': parent_block(
        '慶應義塾大学',
        '慶應義塾大学は、学部・方式によって科目・配点・記述の有無が異なり、小論文と英語を学部別に仕上げる必要があります。学部の形式に合わせた演習が中心になるため、対策は志望学部を確定してから長めの期間で見込みます。',
        '学部ごとに形式が異なるため、併願は形式・レベル帯の近い学部や大学で組み立てると、対策の軸がぶれません。出願の組み立ては早めにご家庭でも共有しておくと安心です。'),
}

def tier_a_blocks():
    for rel, block in BLOCKS.items():
        t = read(rel)
        if 'r422-parents:start' in t:
            log.append(rel + ': parent block already present')
            continue
        anchor = '<!-- r407-cite -->'
        i = t.find(anchor)
        assert i >= 0, rel + ': cite anchor missing'
        t = t[:i] + block + t[i:]
        write(rel, t)
        log.append(rel + ': parent block inserted')

if __name__ == '__main__':
    restructure_for_parents()
    faq_add()
    tier_a_blocks()
    print('\n'.join(log))
