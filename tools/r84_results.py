"""r84: ユーザー回答（2026-12-02）「早慶、東大、明治法政などの合格実績があります」を反映。
人数・年次は未提供のため載せない。冪等。"""
import json, re, pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "public"

# ---- 1. サイト全体の合格実績の表記に早稲田・明治・法政を足す ----
REPL = [
    ("東京大学・慶應義塾大学・医学部・難関中学・外国語大学など多数",
     "東京大学・早稲田大学・慶應義塾大学・明治大学・法政大学・医学部・難関中学・外国語大学など多数"),
    ("合格実績は東大・慶應・医学部・難関中学など", "合格実績は東大・早慶・明治・法政・医学部・難関中学など"),
    ("合格実績は東大・慶應・医学部など多数", "合格実績は東大・早慶・明治・法政・医学部など多数"),
]
n = 0
for f in P.rglob("*"):
    if f.suffix not in (".html", ".md", ".txt", ".json") or not f.is_file(): continue
    s = f.read_text(); t = s
    for a, b in REPL: t = t.replace(a, b)
    if t != s: f.write_text(t); n += 1
print("bio files changed:", n)

# ---- 2. 塾ページに合格実績の節とFAQ ----
BASE = "代表・黒田清友がこれまでに指導した生徒の合格実績には、東京大学、早稲田大学、慶應義塾大学、明治大学、法政大学などがあります。"
TAIL = "合格者の人数と年次の内訳は公表していません。合格を保証するものではなく、対策は現在の答案と志望学部の配点から設計します。"
PAGES = {
    "todai-juku": ("東大の合格実績はありますか？", "東京大学への合格実績があります。"),
    "specialty/sokei-juku": ("早稲田・慶應の合格実績はありますか？", "早稲田大学・慶應義塾大学の両方に合格実績があります。"),
    "specialty/waseda": ("早稲田大学の合格実績はありますか？", "早稲田大学への合格実績があります。"),
    "specialty/keio": ("慶應義塾大学の合格実績はありますか？", "慶應義塾大学への合格実績があります。"),
    "specialty/march": ("MARCHの合格実績はありますか？", "MARCHでは、明治大学・法政大学への合格実績があります。"),
    "specialty/meiji": ("明治大学の合格実績はありますか？", "明治大学への合格実績があります。"),
    "specialty/hosei": ("法政大学の合格実績はありますか？", "法政大学への合格実績があります。"),
}
for rel, (q, lead) in PAGES.items():
    f = P / rel / "index.html"; s = f.read_text()
    if 'id="r84-results"' in s: print("skip", rel); continue
    a = lead + BASE + TAIL
    sec = (f'<section id="r84-results"><h2>黒田塾の合格実績（東大・早慶・明治・法政など）</h2>'
           f'<p>{lead}{BASE}</p><p>{TAIL}</p></section>')
    i = s.find('<section id="faq">'); assert i > 0, rel
    s = s[:i] + sec + s[i:]
    i = s.find('<section id="faq">'); j = s.find("</section>", i)
    s = s[:j] + f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>' + s[j:]
    m = re.search(r'"@type":\s*"FAQPage"', s); assert m, rel
    me = re.compile(r'"mainEntity":\s*\[').search(s, m.end()); assert me, rel
    qj = json.dumps({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}},
                    ensure_ascii=False, separators=(",", ":"))
    s = s[:me.end()] + qj + "," + s[me.end():]
    f.write_text(s); print("results", rel)

# ---- 3. 3つの塾ページの説明文に合格実績を一言足す（og/twitter含め全出現を置換） ----
DESC = {
    "todai-juku": ("東大受験の個別指導なら黒田塾。", "東大受験の個別指導なら黒田塾。東大の合格実績あり。"),
    "specialty/sokei-juku": ("早慶対策の塾なら黒田塾。", "早慶対策の塾なら黒田塾。早稲田・慶應とも合格実績あり。"),
    "specialty/march": ("MARCH対策の塾なら黒田塾。", "MARCH対策の塾なら黒田塾。明治・法政に合格実績あり。"),
}
for rel, (a, b) in DESC.items():
    f = P / rel / "index.html"; s = f.read_text()
    if b in s: print("skip desc", rel); continue
    s = s.replace(a, b); f.write_text(s); print("desc", rel, s.count(b))
