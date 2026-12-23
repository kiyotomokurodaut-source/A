#!/usr/bin/env python3
# r421: ranking-plan P1-P7 implementation (idempotent).
# P1 university "taisaku" conclusion blocks + faculty/subject heading links
# P2 /for-parents/ title + checklist + FAQ
# P3 /daigaku-juken/kobetsu/ aggregation section
# P4 /online-tutoring/ personal-contract market/notes section
# P5 futoukou FAQ (operations specifics)
# P6 /online-juku/todai/ disambiguation note
# P7 /online-juku/koko-juken/ selection-criteria section
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "public"
log = []

def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")

def write(rel, t):
    (ROOT / rel).write_text(t, encoding="utf-8")

def insert_before(rel, anchor, block, marker):
    t = read(rel)
    if marker in t:
        log.append(f"{rel}: already has {marker}")
        return t
    i = t.find(anchor)
    assert i >= 0, (rel, "anchor missing: " + anchor[:60])
    t = t[:i] + block + t[i:]
    write(rel, t)
    log.append(f"{rel}: inserted {marker}")
    return t

def faq_append(rel, pairs, last_visible_summary, last_json_name):
    """Append FAQ entries to visible details list + FAQPage JSON-LD (r420 pattern)."""
    t = read(rel)
    dirty = False
    for q, a in pairs:
        if f"<summary>{q}</summary>" not in t:
            anchor = f"<summary>{last_visible_summary}</summary>"
            i = t.find(anchor)
            assert i >= 0, (rel, "visible anchor missing")
            j = t.find("</details>", i)
            assert j >= 0
            block = f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
            t = t[:j + len("</details>")] + block + t[j + len("</details>"):]
            dirty = True
        if f'"name":"{q}"' not in t:
            anchor = f'"name":"{last_json_name}"'
            i = t.find(anchor)
            assert i >= 0, (rel, "json anchor missing")
            j = t.find('"}}', i)
            assert j >= 0
            insert_at = j + 3
            obj = (',{ "@type":"Question","name":' + json.dumps(q, ensure_ascii=False) +
                   ',"acceptedAnswer":{"@type":"Answer","text":' + json.dumps(a, ensure_ascii=False) + '}}')
            obj = obj.replace('{ "@type"', '{"@type"')
            t = t[:insert_at] + obj + t[insert_at:]
            dirty = True
    if dirty:
        write(rel, t)
        log.append(f"{rel}: faq appended ({len(pairs)})")
    else:
        log.append(f"{rel}: faq already present")

# ---------------------------------------------------------------- P1
UNIS = {
    "waseda": dict(
        uni="早稲田大学", prefix="waseda",
        heading="早稲田大学対策の結論：学部を決めた時点から、対策は学部単位に切り替える",
        lead="早稲田大学の対策で最初に決めるのは、志望学部です。学部ごとに受験科目・配点・出題形式が大きく異なるため、「早稲田の入試」という一括りの対策は存在しません。黒田塾では、学部を確定し、その学部の形式に合わせて科目配分と演習の順番を組み立てます。",
        bullets=[
            "志望学部・学科と入試方式を先に確定し、科目・配点・形式を募集要項で確認する",
            "政治経済学部の総合問題のように学部独自の形式は、学部の公表問題で型を確かめてから演習に入る",
            "英語・国語の読解を軸に、社会・数学の選択と配分を学部ごとに設計する",
            "答案の添削を継続し、失点を知識・解き方・時間配分に分けて優先順位を付ける",
        ],
        subjects=[("waseda-eigo", "英語の対策"), ("waseda-kokugo", "国語の対策"), ("waseda-sugaku", "数学の対策"),
                  ("waseda-nihonshi", "日本史の対策"), ("waseda-sekaishi", "世界史の対策"), ("waseda-shoronbun", "小論文の対策")],
    ),
    "meiji": dict(
        uni="明治大学", prefix="meiji",
        heading="明治大学対策の結論：方式と学部を確定し、合計点から逆算する",
        lead="明治大学の対策は、学部と入試方式の確定が出発点です。同じ大学でも学部によって英語の配点が150点型と100点型に分かれるなど作戦が変わるため、黒田塾では志望学部の配点表から合計点の取り方を逆算し、科目配分を決めます。",
        bullets=[
            "学部ごとに問題の「型」が違うため、志望学部の配点表と公表問題で形式を先に確認する",
            "英語150点型の学部は英語の比重を上げ、100点型では他科目とのバランスで設計する",
            "併願は、共通する土台の学習を先に固め、大学別の形式への仕上げを時期ごとに分ける",
            "推薦・総合型も含め、方式ごとの入口の条件は募集要項で確認する",
        ],
        subjects=[("meiji-eigo", "英語の対策"), ("meiji-sugaku", "数学の対策"), ("meiji-hogaku-eigo", "法学部の英語対策")],
    ),
    "hosei": dict(
        uni="法政大学", prefix="hosei",
        heading="法政大学対策の結論：A方式を軸に、T日程は併願の道具として使う",
        lead="法政大学の一般選抜は、3科目のA方式（英語150点・国語100点・選択100点の350点型が基本）を軸に、2科目のT日程、英語外部試験利用、共通テスト利用を組み合わせる設計が要です。黒田塾では、第一志望を狙う軸と、併願の道具を分けて計画します。",
        bullets=[
            "A方式は募集人員が大きい学科が多く、第一志望を狙う軸として対策の中心に置く",
            "T日程（2月5日の統一日程）は、科目パターンが同じなら複数学部を併願できる道具として使う",
            "英語外部試験利用は基準を満たすと英語が免除されるため、資格の有無で作戦が変わる",
            "学部選びは、市ケ谷・多摩・小金井の3キャンパスの違いもセットで確認する",
        ],
        subjects=[("hosei-eigo", "英語の対策"), ("hosei-sugaku", "数学の対策")],
    ),
    "rikkyo": dict(
        uni="立教大学", prefix="rikkyo",
        heading="立教大学対策の結論：英語スコアを先に確保し、当日は国語と選択科目に集中する",
        lead="立教大学の一般入試は、文学部の一部日程を除き大学独自の英語試験がなく、英語は外部検定のスコアか共通テスト英語のうち高い方で判定されます。当日は国語と選択科目の2科目が勝負になるため、黒田塾では英語スコアの早期確保と、当日2科目の仕上げを分けて設計します。",
        bullets=[
            "英語スコアは複数回提出できる仕組みを使い、早い時期から検定を受けて良いスコアを確保する",
            "換算の計算式は公表されていないため、「何点で何点になるか」は断定せず、スコア自体を上げることに集中する",
            "選択科目は偏差値法で処理されるため、素点の合計だけで合否を推測しない",
            "学部選びは、池袋・新座の両キャンパスの違いも確認する",
        ],
        subjects=[("rikkyo-eigo", "英語の対策"), ("rikkyo-keiei-eigo", "経営学部の英語対策")],
    ),
    "aoyama-gakuin": dict(
        uni="青山学院大学", prefix="aoyama",
        heading="青山学院大学対策の結論：全学部日程と個別学部日程を、別物として設計する",
        lead="青山学院大学の対策は、全学部日程（英語150点・国語100点・選択100点の350点型が基本）と、学部ごとに方式が分かれる個別学部日程を分けて考えることが出発点です。個別学部日程は共通テストと独自問題（総合問題・論述など）を組み合わせる形が多く、黒田塾では方式ごとに演習を分けます。",
        bullets=[
            "全学部日程だけに頼らず、個別学部日程と組み合わせて受験機会を設計する",
            "経営学部の個別学部日程は2027年度から独自問題が「総合問題」に変わるため、新しい形式で形式確認をする",
            "英語資格を使える方式は学部・方式ごとに限られるため、対象を募集要項で確認する",
            "学部選びは、青山・相模原の両キャンパスの違いもセットで確認する",
        ],
        subjects=[("aoyama-gakuin-eigo", "英語の対策"), ("aoyama-kokusai-seikei-eigo", "国際政治経済学部の英語対策")],
    ),
    "gakushuin": dict(
        uni="学習院大学", prefix="gakushuin",
        heading="学習院大学対策の結論：コア・プラス・共通テスト利用の3方式を組み合わせる",
        lead="学習院大学の一般選抜は、コア試験・プラス試験・共通テスト利用の3方式があり、6学部で科目の組み合わせと重みが変わります。黒田塾では、第一志望学部のコア試験を軸に、プラス試験と共通テスト利用をどう重ねるかから計画を組み立てます。",
        bullets=[
            "コア試験は学部ごとに3科目の重みが違うため、志望学部の配点から科目配分を決める",
            "プラス試験は他学部のコア試験と共通の問題で受けられるため、併願の幅を広げる道具になる",
            "共通テスト利用は学科ごとに3〜6科目の型が決まっているため、使う科目数を先に確認する",
            "過去2年分の入試問題と出題意図が公式に公開されているため、志望学部の形式確認に活用する",
        ],
        subjects=[],
    ),
}

def faculty_links(slug, prefix):
    t = read(f"specialty/{slug}/index.html")
    out, seen = [], set()
    if slug == "waseda":
        seg = t[t.find('id="faculties"'):t.find('id="faculties"') + 20000]
        for href, text in re.findall(r'href="(/specialty/[a-z0-9\-]+/)">([^<]+)</a></h3>', seg):
            name = text.replace("専門対策", "")
            if href not in seen:
                seen.add(href); out.append((href, name))
        return out
    i = t.find('id="s82b-faculties"')
    seg = t[i:i + 6000] if i >= 0 else ""
    for href, text in re.findall(r'<li><a href="(/specialty/[a-z0-9\-]+/)">([^<]+)</a></li>', seg):
        if href in seen or href.endswith("-suisen/") or "zenkoku" in href:
            continue
        if slug == "meiji" and "meiji-gakuin" in href:
            continue
        if slug == "aoyama-gakuin" and (href.endswith("-eigo/") or href == "/specialty/aoyama-gakuin-suisen/"):
            continue
        seen.add(href); out.append((href, text))
    return out

for slug, d in UNIS.items():
    rel = f"specialty/{slug}/index.html"
    fac = faculty_links(slug, d["prefix"])
    assert len(fac) >= 4, (slug, fac)
    fac_html = "".join(
        f'<article class="r9-card"><h4><a href="{h}">{name}の対策</a></h4></article>' for h, name in fac)
    sub_html = ""
    if d["subjects"]:
        sub_html = ('<h3>' + d["uni"] + 'の科目別対策</h3><div class="r9-card-grid">' + "".join(
            f'<article class="r9-card"><h4><a href="/specialty/{s}/">{d["uni"]}{label}</a></h4></article>'
            for s, label in d["subjects"]) + '</div>')
    bullets = "".join(f"<li>{b}</li>" for b in d["bullets"])
    block = (f'<!-- r421:conclusion:start --><section id="r421-conclusion"><h2>{d["heading"]}</h2>'
             f'<p>{d["lead"]}</p><ul>{bullets}</ul>'
             f'<h3>{d["uni"]}の学部別対策（学部名から選ぶ）</h3><div class="r9-card-grid">{fac_html}</div>'
             f'{sub_html}</section><!-- r421:conclusion:end -->\n')
    insert_before(rel, "<!-- r375a:hub -->", block, "r421:conclusion")

# ---------------------------------------------------------------- P2
rel = "for-parents/index.html"
t = read(rel)
OLD_TITLE = "保護者の方へ｜東大卒の塾長が全回担当するオンライン個別指導"
NEW_TITLE = "保護者のための塾の選び方｜東大卒の塾長が全回担当｜黒田塾"
assert len(NEW_TITLE) <= 42
if OLD_TITLE in t:
    t = t.replace(OLD_TITLE, NEW_TITLE)
    write(rel, t)
    log.append("for-parents: title replaced")
else:
    log.append("for-parents: title already new")

CHECKLIST = ('<!-- r421:checklist:start --><section id="r421-checklist"><h2>保護者が塾選びで確認する順番｜入塾前チェックリスト</h2>'
    '<p>塾選びで失敗しないために、申し込みの前に次の5点を順に確認してください。各項目に、黒田塾の場合の答えを併記しています。どの塾を検討する場合でも、同じ順番で比べると判断がぶれにくくなります。</p>'
    '<table><thead><tr><th>確認する点</th><th>なぜ確認するか</th><th>黒田塾の場合</th></tr></thead><tbody>'
    '<tr><td>1. 担当は固定か</td><td>計画を作る人と教える人が分かれると、つまずきの記録が引き継がれません</td><td>代表・黒田清友が全回担当し、途中で変わりません</td></tr>'
    '<tr><td>2. 年間の総額はいくらか</td><td>月額だけでは、1年でいくらかかるかが見えません</td><td>5プランの月額と年間総額を公開しています。入塾金はありません</td></tr>'
    '<tr><td>3. 進み具合は何で共有されるか</td><td>「任せきり」にしないためには、文章で残る共有の形が必要です</td><td>週次・月次に共有する内容を決め、文章で残します</td></tr>'
    '<tr><td>4. 振替・解約・休会の条件</td><td>始めたあとに困らないよう、やめ方・休み方を先に知る必要があります</td><td>条件は契約前に文書でお渡しし、確認してから契約します</td></tr>'
    '<tr><td>5. 今の塾との併用はできるか</td><td>すぐに替える必要はなく、役割分担で両立できる場合があります</td><td>併用できます。今の塾の課題の必須範囲を勝手に省かずに組み立てます</td></tr>'
    '</tbody></table>'
    '<p>お子さまの無料面談は保護者同席を基本とし、保護者様のみの相談も可能です。45分の無料相談で、この5点への答えを一緒に確認できます。無理な勧誘はしません。</p>'
    '</section><!-- r421:checklist:end -->\n')
t = read(rel)
if "r421:checklist" not in t:
    i = t.find("<h2>保護者が塾を選ぶときの要点</h2>")
    assert i >= 0
    j = t.rfind("<section", 0, i)
    assert j >= 0
    t = t[:j] + CHECKLIST + t[j:]
    write(rel, t)
    log.append("for-parents: checklist inserted")
else:
    log.append("for-parents: checklist already present")

faq_append(rel, [
    ("振替・解約・休会の条件は、どうなっていますか？",
     "条件は契約前に文書でお渡しし、内容を確認してから契約します。口頭の説明だけで契約を進めることはありません。無料相談を受けても入塾は任意で、無理な勧誘はしません。"),
    ("不登校のお子さまの場合、時間帯や進め方は相談できますか？",
     "はい。開始時間や進め方は、現在の生活リズムに合わせて相談できます。通話が苦手な場合は、テキストだけで進めることもできます。なお、塾の受講だけで学校の出席扱いにはなりません。出席扱いを目指す場合は、在籍校への確認が前提になります。"),
], "年間の費用は、どのくらいになりますか？", "年間の費用は、どのくらいになりますか？")

# ---------------------------------------------------------------- P3
rel = "daigaku-juken/kobetsu/index.html"
KOBETSU_SECTION = ('<!-- r421:aggregate:start --><section id="r421-aggregate"><h2>黒田塾の個別指導：担当・料金・実績を1か所に</h2>'
    '<h3>担当する講師</h3><p>東京大学文科二類に現役合格・入学し、東京大学教育学部基礎教育学コースを卒業した黒田清友が、黒田塾の代表として、学習計画の作成・授業・答案添削を一人で担当します。担当が途中で変わることはありません。経歴と指導方針は<a href="/about/">講師紹介</a>で確認できます。</p>'
    '<h3>料金（税込・月4セット）</h3><table><thead><tr><th>プラン</th><th>内容</th><th>月額</th></tr></thead><tbody>'
    '<tr><td>面談のみ</td><td>30分の面談で学習計画と進捗確認</td><td>20,000円</td></tr>'
    '<tr><td>授業のみ（週1回）</td><td>60分の個別授業</td><td>40,000円</td></tr>'
    '<tr><td>面談＋授業（週1回）</td><td>30分面談＋60分授業</td><td>55,000円</td></tr>'
    '<tr><td>面談＋授業（週2回）</td><td>30分面談＋60分授業を週2回</td><td>90,000円</td></tr>'
    '<tr><td>面談＋授業（週3回）</td><td>30分面談＋60分授業を週3回</td><td>120,000円</td></tr>'
    '</tbody></table><p>入塾金はありません。単発の答案添削は1答案3,000円、スポット相談は60分12,000円です。料金の正本は<a href="/pricing/">料金ページ</a>です。</p>'
    '<h3>指導実績と合格実績</h3><p>累計指導人数は50人以上です。合格実績は、東大・早稲田・慶應・明治・法政・医学部・南山中学・難関中学・外国語大学など多数です（明治・法政は推薦入試での合格を含みます）。</p>'
    '</section><!-- r421:aggregate:end -->\n')
t = read(rel)
if "r421:aggregate" not in t:
    i = t.find("<h2>まとめ</h2>")
    assert i >= 0
    j = t.rfind("<section", 0, i)
    assert j >= 0
    t = t[:j] + KOBETSU_SECTION + t[j:]
    write(rel, t)
    log.append("kobetsu: aggregate section inserted")
else:
    log.append("kobetsu: aggregate already present")

# ---------------------------------------------------------------- P4
rel = "online-tutoring/index.html"
OT_SECTION = ('<!-- r421:kojin:start --><section id="r421-kojin"><h2>個人契約の相場と注意点｜仲介型との違い</h2>'
    '<p>オンライン家庭教師を個人契約で頼む場合の料金は、講師の経験で大きく変わります。一般的な目安として、学生講師は時給2,000〜3,000円程度、指導を本業とするプロ講師は時給5,000円を超えることもあります（家庭教師の料金相場を扱う公開解説に基づく目安で、2026年12月に確認しました。実際の金額は科目・学年・地域で変わります）。仲介型（センター経由）は、この時給に管理費や入会金が加わる代わりに、代替手配や相談窓口の仕組みがあります。</p>'
    '<h3>契約の前に確認する5点</h3><ol>'
    '<li>料金の総額：時給だけでなく、月額の総額と、交通費・教材費・管理費の有無を確認する</li>'
    '<li>契約条件の書面化：支払い方法・支払い時期・キャンセルと振替の扱いを、口頭でなく書面で残す</li>'
    '<li>講師が続けられなくなったとき：代替手配があるか、家庭側で探し直す必要があるかを確認する</li>'
    '<li>指導の範囲：授業だけでなく、学習計画の作成・答案添削・進捗の報告が含まれるかを確認する</li>'
    '<li>経歴の確認方法：学歴や指導実績を、公開情報や書類で確かめられるかを確認する</li></ol>'
    '<p>黒田塾は個人運営の塾ですが、料金と契約条件は<a href="/pricing/">料金ページ</a>と<a href="/legal/">特定商取引法に基づく表記</a>で公開し、代表が全回担当します。個人契約の手軽さと、条件を公開する透明性の両方を取る形です。</p>'
    '</section><!-- r421:kojin:end -->\n')
t = read(rel)
if "r421:kojin" not in t:
    i = t.find("<h2>オンライン個別指導についてよくある質問</h2>")
    assert i >= 0
    j = t.rfind("<section", 0, i)
    assert j >= 0
    t = t[:j] + OT_SECTION + t[j:]
    write(rel, t)
    log.append("online-tutoring: kojin section inserted")
else:
    log.append("online-tutoring: kojin already present")

# ---------------------------------------------------------------- P5
faq_append("specialty/futoukou-tsushin/index.html", [
    ("授業の時間帯は、生活リズムに合わせて相談できますか？",
     "はい。調子のよい時間帯に核となる勉強を置くなど、現在の生活リズムに合わせて開始時間と量を相談できます。崩れた週を責めるのではなく、翌週に立て直す仕組みを含めて計画します。"),
    ("通話が苦手でも、テキストだけで相談・受講できますか？",
     "はい。通話が苦手な場合は、テキストだけで進めることができます。相談も、LINEやメールの文章で受け付けています。"),
    ("塾に通えば、学校の出席扱いになりますか？",
     "塾の受講だけで出席扱いにはなりません。出席扱いとされる場合は学校長の判断によるもので、別室登校やフリースクール等の扱いも学校ごとに異なるため、在籍校への確認が前提です。"),
], "指導実績はどれくらいですか？", "指導実績はどれくらいですか？")

# ---------------------------------------------------------------- P6
rel = "online-juku/todai/index.html"
t = read(rel)
if "r421:note" not in t:
    anchor = "オンライン塾 東大を探すときは、記述答案の添削と週の計画を同じ担当者が見られるかを確認してください。</p>"
    i = t.find(anchor)
    assert i >= 0
    note = ('<p class="r421-note"><!-- r421:note -->なお、「東大オンライン」という名称の他社サービスとは別の塾です。このページは、東大受験専門のオンライン個別指導としての黒田塾の案内です。掲載情報は2026年12月時点のものです。</p>')
    t = t[:i + len(anchor)] + note + t[i + len(anchor):]
    write(rel, t)
    log.append("todai: disambiguation note inserted")
else:
    log.append("todai: note already present")

# ---------------------------------------------------------------- P7
rel = "online-juku/koko-juken/index.html"
KJ_SECTION = ('<!-- r421:erabikata:start --><section id="r421-erabikata"><h2>高校受験のオンライン塾の選び方・比較の物差し</h2>'
    '<p>「おすすめ」で探す前に、形態ごとの向き・不向きを並べると、自宅の状況に合う形が見えてきます。</p>'
    '<table><thead><tr><th>形態</th><th>向いている場合</th><th>確認したい点</th></tr></thead><tbody>'
    '<tr><td>集団塾</td><td>決まった進度に乗り、周囲と競いながら進めたい場合</td><td>ついていけない単元が出たときの補い方</td></tr>'
    '<tr><td>映像授業</td><td>自分のペースで先取りしたい場合</td><td>見たあとの演習と質問の受け皿があるか</td></tr>'
    '<tr><td>オンライン個別指導</td><td>内申対策と当日点対策を、学校の進度に合わせて調整したい場合</td><td>担当の固定、計画と進捗の共有の形、料金の総額</td></tr>'
    '</tbody></table>'
    '<p>黒田塾はオンライン個別指導で、担当は代表が固定し、内申（学校の定期テスト）と当日点（入試本番）の両方を一つの計画で見ます。料金は<a href="/pricing/">料金ページ</a>に公開し、入塾金はありません。</p>'
    '</section><!-- r421:erabikata:end -->\n')
t = read(rel)
if "r421:erabikata" not in t:
    i = t.find("<h2>よくある質問</h2>")
    assert i >= 0
    j = t.rfind("<section", 0, i)
    assert j >= 0
    t = t[:j] + KJ_SECTION + t[j:]
    write(rel, t)
    log.append("koko-juken: erabikata section inserted")
else:
    log.append("koko-juken: erabikata already present")

print("\n".join(log))
