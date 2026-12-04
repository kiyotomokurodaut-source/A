"""r107: 流入元タグ（source）正式値の付与。冪等。
台帳 ~/workspace/growth-proposals/funnel-ledger.md 第4-2節・第9節のスコープに準拠。

方針:
- 既存値 r27 / r28anx / r28diag / sticky は変更しない（CTAバリエーションの記録として存置）。
- 主要ページ群のページでは、標準CTA値 source=site をページ群の正式値に付け替える。
  （taxonomy 4-2 で site は「上記に当てはまらないサイト内CTA」の値と定義されており、
    対象群以外のページでは site のまま存続する。）
- /pricing/ /shindan/ /referral/ では、パラメータなしの /contact/ リンクに
  正式値（seo-pricing / line-shindan / referral）を新規付与する。
"""
import pathlib
import re

P = pathlib.Path(__file__).resolve().parent.parent / "public"

TODAI = ["todai-juku"] + \
    [f"study-guides/{d.name}" for d in sorted((P / "study-guides").glob("todai-*"))] + \
    [f"specialty/{d.name}" for d in sorted((P / "specialty").glob("todai-*"))]
SUISEN = [f"specialty/{d.name}" for d in sorted((P / "specialty").glob("*-suisen"))] + \
    ["specialty/suisen", "specialty/sogogata", "specialty/kobo-suisen",
     "study-guides/shibou-riyusho", "study-guides/shibou-riyusho-reibun",
     "study-guides/shibou-riyusho-tensaku", "study-guides/hyotei-heikin",
     "study-guides/kounai-senko", "study-guides/suisen-fugoukaku"]
KYOTSU = [f"study-guides/{d.name}" for d in sorted((P / "study-guides").glob("kyotsu-*"))] + \
    ["specialty/kyotsu-test"]
GUIDES = [f"study-guides/{d.name}" for d in sorted((P / "study-guides").iterdir()) if d.is_dir()]

GROUPS = []  # (rel_dir, source_value) 具体的な群を先に適用する
for rel in TODAI:
    GROUPS.append((rel, "seo-todai"))
for rel in SUISEN:
    GROUPS.append((rel, "seo-suisen"))
for rel in KYOTSU:
    GROUPS.append((rel, "seo-kyotsu"))
done = {rel for rel, _ in GROUPS}
for rel in GUIDES:
    if rel not in done:
        GROUPS.append((rel, "seo-guides"))

counts = {}

def bump(key, n):
    if n:
        counts[key] = counts.get(key, 0) + n

# 1) 主要ページ群: source=site -> 群の正式値（/contact/ リンク内のみ）
for rel, val in GROUPS:
    f = P / rel / "index.html"
    if not f.exists():
        print("missing", rel)
        continue
    s = f.read_text()
    new, n = re.subn(r"(contact/\?[^\"']*?)source=site(&|#|\")", rf"\g<1>source={val}\g<2>", s)
    if n:
        f.write_text(new)
    bump(val, n)

# 2) 特殊ページ: パラメータなし /contact/ リンクへ正式値を新規付与
SPECIAL = [
    ("pricing", "pricing", "seo-pricing"),
    ("shindan", "shindan", "line-shindan"),
    ("referral", "referral", "referral"),
]
for rel, topic, val in SPECIAL:
    f = P / rel / "index.html"
    if not f.exists():
        print("missing", rel)
        continue
    s = f.read_text()
    new, n = re.subn(r'href="/contact/"', f'href="/contact/?topic={topic}&amp;source={val}#consultation-flow"', s)
    if n:
        f.write_text(new)
    bump(val + " (plain)", n)

print("counts:", counts)
