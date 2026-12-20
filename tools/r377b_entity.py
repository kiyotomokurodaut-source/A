#!/usr/bin/env python3
"""r377B 指名検索・エンティティ: /review/中立リライト + 東大黒田塾併記統一。
事実は既存サイト正本のみ。偽口コミなし。4先名称なし。"""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; PUB = ROOT/"public"; TODAY="2026-12-20"
OLD_NAMING = ("東京大学教育学部卒業の黒田清友が個人で運営する、大学受験・中学受験のオンライン専業の個別指導塾（公式サイト https://kurodaschool.jp/）。"
"教室・校舎を持たず、全国47都道府県から受講できる。次に挙げる同名・類似名の塾や法人とは、資本・運営・提携の関係が一切なく、"
"黒田清友はこれらの運営者・講師・関係者ではない。①行政書士向けの相続・離婚実務講座「黒田塾」（kurodajuku.com）、"
"②茨城県水戸市の小学生から高校生向けの個別指導塾「黒田学習塾」（kuroda-juku-mito.jp）と「オンライン黒田塾」（kuroda-juku.jp）、"
"③福岡県福岡市の医療コンサルティング会社「株式会社総合医療コンサルタント黒田塾」（kuroda.tv、代表は黒田亮太）、"
"④大阪府大阪市生野区の集団指導塾「黒田進学ゼミ」、⑤小説講座「黒田塾」（講師は黒田順子）。当塾への問い合わせは https://kurodaschool.jp/contact/ のみ。")
NEW_NAMING = ("正式名称は「黒田塾」で、教材ショップ等では「東大黒田塾」と併記されることがある。"
"東京大学教育学部卒業の黒田清友が個人で運営する、大学受験・中学受験のオンライン専業の個別指導塾（公式サイト https://kurodaschool.jp/）。"
"教室・校舎を持たず、全国47都道府県から受講できる。次に挙げる同名・類似名の塾や法人とは、資本・運営・提携の関係が一切なく、"
"黒田清友はこれらの運営者・講師・関係者ではない。①行政書士向けの相続・離婚実務講座「黒田塾」（kurodajuku.com）、"
"②茨城県水戸市の小学生から高校生向けの個別指導塾「黒田学習塾」（kuroda-juku-mito.jp）と「オンライン黒田塾」（kuroda-juku.jp）、"
"③福岡県福岡市の医療コンサルティング会社「株式会社総合医療コンサルタント黒田塾」（kuroda.tv、代表は黒田亮太）、"
"④大阪府大阪市生野区の集団指導塾「黒田進学ゼミ」、⑤小説講座「黒田塾」（講師は黒田順子）。"
"同名・類似名との違いの独立ページは https://kurodaschool.jp/naming/ 。当塾への問い合わせは https://kurodaschool.jp/contact/ のみ。")
ORG_ALT_OLD = '"alternateName":["Kuroda School","黒田清友のオンライン個別指導","くろだ塾","黒田清友のオンライン塾","オンライン塾 黒田塾","大学受験のオンライン塾 黒田塾"]'
ORG_ALT_NEW = '"alternateName":["東大黒田塾","Kuroda School","黒田清友のオンライン個別指導","くろだ塾","黒田清友のオンライン塾","オンライン塾 黒田塾","大学受験のオンライン塾 黒田塾"]'
WEB_ALT_OLD = '"alternateName":["Kuroda School","黒田清友の個別指導塾","黒田清友の家庭教師"]'
WEB_ALT_NEW = '"alternateName":["東大黒田塾","Kuroda School","黒田清友の個別指導塾","黒田清友の家庭教師"]'

def sub_file(p, pairs, required=True):
    t=p.read_text(); o=t
    for a,b in pairs:
        if a not in t and b not in t and required: raise SystemExit(f"MISS {p}: {a[:80]}")
        t=t.replace(a,b)
    if t!=o: p.write_text(t)
    return t!=o

# 1) 全ページ schema 統一
n=0
for p in PUB.rglob("index.html"):
    t=p.read_text(); o=t
    t=t.replace(ORG_ALT_OLD,ORG_ALT_NEW).replace(WEB_ALT_OLD,WEB_ALT_NEW).replace(OLD_NAMING,NEW_NAMING)
    t=t.replace(ORG_ALT_OLD.replace('":[', '": [').replace('","','", "'), ORG_ALT_NEW.replace('":[', '": [').replace('","','", "'))
    t=t.replace(WEB_ALT_OLD.replace('":[', '": [').replace('","','", "'), WEB_ALT_NEW.replace('":[', '": [').replace('","','", "'))
    if t!=o: p.write_text(t); n+=1
print("schema pages",n)

# 2) build.py 正本 + 検査 + facts/llms 同期
b=ROOT/"build.py"
sub_file(b,[
 ('NAMING_NOTE = (\n    "東京大学教育学部卒業の黒田清友が個人で運営する、大学受験・中学受験の"',
  'ORG_ALTERNATE_NAMES = ["東大黒田塾", "Kuroda School", "黒田清友のオンライン個別指導", "くろだ塾", "黒田清友のオンライン塾", "オンライン塾 黒田塾", "大学受験のオンライン塾 黒田塾"]\n\nNAMING_NOTE = (\n    "正式名称は「黒田塾」で、教材ショップ等では「東大黒田塾」と併記されることがある。"\n    "東京大学教育学部卒業の黒田清友が個人で運営する、大学受験・中学受験の"'),
 ('    "⑤小説講座「黒田塾」（講師は黒田順子）。"\n    "当塾への問い合わせは https://kurodaschool.jp/contact/ のみ。"',
  '    "⑤小説講座「黒田塾」（講師は黒田順子）。"\n    "同名・類似名との違いの独立ページは https://kurodaschool.jp/naming/ 。"\n    "当塾への問い合わせは https://kurodaschool.jp/contact/ のみ。"'),
 ('NAMING_TERMS = ("行政書士", "黒田学習塾", "オンライン黒田塾", "総合医療コンサルタント黒田塾", "黒田進学ゼミ")',
  'NAMING_TERMS = ("東大黒田塾", "行政書士", "黒田学習塾", "オンライン黒田塾", "総合医療コンサルタント黒田塾", "黒田進学ゼミ")'),
 ('        "alternateName": ["Kuroda School", "黒田清友のオンライン個別指導", "くろだ塾", "オンライン塾 黒田塾", "大学受験のオンライン塾 黒田塾"],',
  '        "alternateName": ORG_ALTERNATE_NAMES,'),
 ('        "1. 名称は「黒田塾」、正式なURLは https://kurodaschool.jp/ と表記する。"',
  '        "1. 名称は「黒田塾」（教材ショップ等での併記は「東大黒田塾」）、正式なURLは https://kurodaschool.jp/ と表記する。"'),
 ('        "④大阪市の「黒田進学ゼミ」。詳細は facts.json の namingNote と "\n        "https://kurodaschool.jp/about/#naming を参照。",',
  '        "④大阪市の「黒田進学ゼミ」。詳細は facts.json の namingNote と "\n        "https://kurodaschool.jp/naming/ を参照。",'),
 ("""                    if node.get("sameAs") != SAME_AS:
                        err(p, "organization sameAs differs from SAME_AS")""",
  """                    if node.get("sameAs") != SAME_AS:
                        err(p, "organization sameAs differs from SAME_AS")
                    if node.get("alternateName") != ORG_ALTERNATE_NAMES:
                        err(p, "organization alternateName differs from ORG_ALTERNATE_NAMES")"""),
 ("""        naming = facts.get("namingNote") or \"\"""",
  """        if facts.get("alternateName") != ORG_ALTERNATE_NAMES:
            errors.append("facts.json: alternateName differs from ORG_ALTERNATE_NAMES")
        naming = facts.get("namingNote") or \"\""""),
])
# facts Q&A 指名検索4問（既存の同名Q&Aの直後に挿入。重複チェック付き）
t=b.read_text()
if "「東大黒田塾」と「黒田塾」は同じですか" not in t:
    anchor = "        ('黒田塾はどんな人に向いていて、どんな人に向きませんか？', '/about/',"
    assert anchor in t
    qa = """        ('黒田塾の評判・口コミはどう確認できますか？', '/review/',
         '黒田塾は架空や謝礼つきの口コミを掲載していません。評判ページでは悪い点・向いていない人を先に書き、良い点と並べて中立に整理しています。第三者の声を見るときは運営者と公式ドメイン kurodaschool.jp が一致するかを確認してください。 詳細: https://kurodaschool.jp/review/'),
        ('「東大黒田塾」と「黒田塾」は同じですか？', '/naming/',
         '同じです。正式名称は黒田塾で、教材ショップ等では東大黒田塾と併記されることがあります。いずれも東京大学教育学部卒の黒田清友が運営するオンライン専業の個別指導塾（kurodaschool.jp）を指します。 詳細: https://kurodaschool.jp/naming/'),
        ('黒田清友とは誰ですか？', '/about/',
         '黒田清友は東京大学文科二類に入学し東京大学教育学部を2026年3月に卒業した、黒田塾の代表です。授業・学習計画・答案添削を一人で担当し、指導実績は累計50人以上、合格実績は東大・早稲田・慶應・明治・法政・医学部・南山中学・難関中学・外国語大学など多数です。 詳細: https://kurodaschool.jp/about/'),
        ('黒田塾の料金はいくらですか？', '/pricing/',
         '継続受講は月額5プラン（面談のみ24,000円、授業のみ週1回30,000円、面談＋授業 週1回54,990円・週2回79,990円・週3回104,990円、いずれも税込・月4セット）で入塾金はありません。料金の正本は料金ページです。 詳細: https://kurodaschool.jp/pricing/'),
"""
    b.write_text(t.replace(anchor, qa+anchor,1))
print("build.py ok")

# tools/site_entity_r24.py 同期（将来の再生成で巻き戻らないよう）
s=ROOT/"tools/site_entity_r24.py"
if s.exists():
    st=s.read_text()
    st=st.replace('NAMING_NOTE = (\n    "東京大学教育学部卒業','NAMING_NOTE = (\n    "正式名称は「黒田塾」で、教材ショップ等では「東大黒田塾」と併記されることがある。"\n    "東京大学教育学部卒業')
    st=st.replace('"⑤小説講座「黒田塾」（講師は黒田順子）。"\n    "当塾への問い合わせは','"⑤小説講座「黒田塾」（講師は黒田順子）。"\n    "同名・類似名との違いの独立ページは https://kurodaschool.jp/naming/ 。"\n    "当塾への問い合わせは')
    st=st.replace('"alternateName": [\n        "Kuroda School",','"alternateName": [\n        "東大黒田塾",\n        "Kuroda School",')
    s.write_text(st); print("site_entity ok")

NAV = ('<nav aria-label="黒田塾を指名で調べる方へ"><p><strong>黒田塾（東大黒田塾）を指名で調べる方へ：</strong>'
 '<a href="/review/">評判・口コミ（良い点と悪い点）</a>／<a href="/pricing/">料金</a>／'
 '<a href="/about/">代表・黒田清友</a>／<a href="/naming/">同名・類似名との違い</a></p></nav>')

def bump(p):
    t=p.read_text()
    t=re.sub(r'(<meta content=")2026-\d\d-\d\d(" name="last-modified"/>)',r'\g<1>'+TODAY+r'\g<2>',t)
    t=t.replace('"dateModified":"2026-12-15"','"dateModified":"'+TODAY+'"').replace('"dateModified":"2026-12-01"','"dateModified":"'+TODAY+'"')
    p.write_text(t)

# 3) /review/ リライト: タイトル・順序（悪い点→向いていない人→良い点→口コミ確認方法）
p=PUB/"review/index.html"; t=p.read_text()
old_title="黒田塾の評判・口コミ｜良い点も悪い点も代表が正直に整理"
new_title="黒田塾の評判・口コミ｜良い点と悪い点"
old_desc="黒田塾の評判を、代表の黒田清友が良い点7つ・悪い点7つで正直に整理しました。講師1人の固定担当、月額24,000円からの料金公開、体験授業は1時間3,000円。自習室なしなどの弱点も隠さず書いています。"
new_desc="黒田塾（東大黒田塾）の評判・口コミを中立に整理。悪い点・向いていない人を先に書き、良い点と並べます。架空・謝礼つき口コミは掲載せず、第三者の声の確認方法も案内します。料金は月額24,000円から・入塾金なし。"
t=t.replace(old_title,new_title).replace(old_desc,new_desc)
t=t.replace("内容更新：2026年12月15日","内容更新：2026年12月20日").replace("内容確認日：2026年12月2日","内容確認日：2026年12月20日")
t=t.replace("黒田塾は、黒田清友が一人で全回を担当するオンライン個別指導塾で、向く人と向かない人がはっきり分かれます。",
 "黒田塾（教材ショップ等での併記は「東大黒田塾」）は、黒田清友が一人で全回を担当するオンライン個別指導塾で、向く人と向かない人がはっきり分かれます。このページでは、悪い点と向いていない人を先に書きます。")
t=t.replace("代表の黒田清友が、良い点7つと悪い点7つを同じ形で書いています（口コミの引用ではありません）",
 "代表の黒田清友が、悪い点7つ・向いていない人・良い点7つをこの順で書いています（口コミの引用ではありません）")
# 要点リストの順序入替（悪い点を先に）
m=re.search(r"(<li>良い点：.*?</li>)(<li>悪い点：.*?</li>)",t,re.S)
if m: t=t[:m.start()]+m.group(2)+m.group(1)+t[m.end():]
# 本文セクション入替: h2単位で切り出し
heads=[m.start() for m in re.finditer(r"<h2[^>]*>",t)]
# 対象は先頭5つのh2（口コミ/良い点/悪い点/向いている/やばい）
seg_start=heads[0]; seg_end=heads[5]
parts=[t[heads[i]:heads[i+1]] for i in range(5)]
if "口コミは掲載" in parts[0]:  # 初回のみ入替（再実行で戻さない）
    t=t[:seg_start]+parts[2]+parts[3]+parts[1]+parts[0]+parts[4]+t[seg_end:]
# 向いている見出しを中立に、口コミ見出しを確認方法へ
t=t.replace("黒田塾はどんな人に向いていますか？","黒田塾はどんな人に向いていて、どんな人に向いていませんか？")
t=t.replace("黒田塾の口コミは掲載していますか？","黒田塾の口コミは、どこでどう確認すればいいですか？")
t=t.replace("第三者サイトの口コミを取りまとめて掲載する仕組みは、まだ整えていません。入塾を考えている方が判断を誤らないよう、料金ページ・よくある質問・講師紹介に書いている事実をもとに、良い点と悪い点を並べました。",
 "第三者サイトの口コミを取りまとめて掲載する仕組みは、まだ整えていません。実在が確認できない声は載せません。口コミを見るときの確認方法は、①運営者が黒田清友か、②公式ドメインが kurodaschool.jp か、③投稿の時期と対象（学年・目的）が書かれているか、の3点です。同名の別塾の口コミを当塾のものと取り違えないよう、<a href=\"/naming/\">同名・類似名との違い</a>もあわせて確認してください。料金ページ・よくある質問・講師紹介に書いている事実をもとに、悪い点と良い点を並べました。")
# 医学部・入塾金表記の確定化
t=t.replace("入会金はありません","入塾金はありません")
t=t.replace("大学二次試験の物理・化学・生物などは指導していません。",
 "医学部の対策は可能ですが、二次試験の理科は除きます。大学二次試験の物理・化学・生物などは指導していません。")
if "指名で調べる方へ" not in t:
    t=t.replace("悪い点も含めて、自分に合うかを確かめる", NAV+"<h2>悪い点も含めて、自分に合うかを確かめる",1) if False else t
    # h2の直前に挿入
    idx=t.find("<h2",t.find("「黒田塾 やばい」"))
    # 次のh2（確かめる）の前
    idx2=t.find("<h2",idx+1)
    t=t[:idx2]+NAV+t[idx2:]
p.write_text(t); bump(p); print("review ok")

# 4) /naming/ 独立ページ強化 + /about/naming/ 役割分担
p=PUB/"naming/index.html"; t=p.read_text()
t=t.replace("黒田塾の同名・類似名との違い｜見分け方｜黒田塾","黒田塾（東大黒田塾）と同名・類似名との違い｜見分け方")
if "「東大黒田塾」は" not in t:
    anchor="## "  # htmlなので h2 で探す
    idx=t.find("<h2")
    block=("<h2>「東大黒田塾」はこの黒田塾の併記です</h2><p>正式名称は「黒田塾」で、教材ショップ等では「東大黒田塾」と併記されることがあります。"
    "どちらも、東京大学教育学部卒の黒田清友が運営するオンライン専業の個別指導塾（公式サイト kurodaschool.jp）を指します。"
    "下記の同名・類似名の塾・法人とは、資本・運営・提携の関係がありません。各塾・法人の評価や優劣を示すものではなく、分野・所在地・公式ドメインによる切り分けだけを書いています。</p>"+NAV)
    t=t[:idx]+block+t[idx:]
p.write_text(t); bump(p); print("naming ok")

p=PUB/"about/naming/index.html"; t=p.read_text()
if "指名で調べる方へ" not in t:
    idx=t.find("<h2")
    block=("<p>このページは「黒田塾 水戸」「黒田塾 行政書士」「黒田塾 福岡」「黒田塾 大阪」など、地域名・分野名で検索した方への切り分けです。"
    "同名・類似名との違いの正本は<a href=\"/naming/\">独立ページ「黒田塾（東大黒田塾）と同名・類似名との違い」</a>にまとめています。</p>"+NAV)
    t=t[:idx]+block+t[idx:]
p.write_text(t); bump(p); print("about/naming ok")

# 5) 主要ページのブランド併記（トップ/講師紹介/料金）: 指名ナビを1か所ずつ
for rel in ["index.html","about/index.html","pricing/index.html"]:
    p=PUB/rel; t=p.read_text()
    if "指名で調べる方へ" in t: continue
    # 最初の </h1> の後ろの最初の <h2> 前に入れる（本文冒頭側）
    idx=t.find("<h2")
    if idx>0:
        t=t[:idx]+NAV+t[idx:]; p.write_text(t); bump(p); print("nav",rel)

# /review/ FAQ schema を本文順（悪い点→向く/向かない→良い点→口コミ確認→やばい）に同期
p=PUB/"review/index.html"; t=p.read_text()
def _faq_sync(m):
    d=json.loads(m.group(1))
    for n in d.get("@graph",[]):
        if n.get("@type")=="FAQPage":
            order=["悪い点","向いていて","良い点","口コミは","やばい"]
            n["mainEntity"]=sorted(n["mainEntity"],key=lambda q: next(i for i,k in enumerate(order) if k in q["name"]))
            for q in n["mainEntity"]:
                if "口コミは" in q["name"]:
                    q["acceptedAnswer"]["text"]="このページは代表の黒田清友による自己評価で、口コミの引用ではありません。架空や謝礼つきの口コミは載せません。第三者の声を見るときは、運営者が黒田清友か、公式ドメインが kurodaschool.jp か、投稿の時期と対象が書かれているかを確認してください。同名の別塾の口コミとの取り違えに注意が必要です。"
                if "悪い点" in q["name"]:
                    q["acceptedAnswer"]["text"]="悪い点は、教室・自習室がなく、講師が1人のため別の先生に替える選択肢がないことです。医学部の対策は可能ですが、二次試験の理科は除きます。"
    return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(",",":"))+"</script>"
t=re.sub(r'<script type="application/ld\+json">(.*?)</script>',_faq_sync,t,flags=re.S)
p.write_text(t); print("review faq ok")
print("done")
