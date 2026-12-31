"""d159: Course の offers に price/priceCurrency が欠けているページだけ、ほかのページと同じ値（20,000円・JPY）を足す。冪等・--check対応。"""
import glob, re, sys
PAT = re.compile(r'"offers":\{"@type":"Offer",("url":"https://kurodaschool\.jp/pricing/","category":"料金は料金・プランページが正本"[^{}]*)\}')
check = "--check" in sys.argv
n = 0
def fix(m):
    body = m.group(1)
    if '"price"' in body:
        return m.group(0)
    return '"offers":{"@type":"Offer","price":20000,"priceCurrency":"JPY",' + body + '}'
for f in glob.glob("public/**/index.html", recursive=True):
    h = open(f, encoding="utf-8").read()
    h2 = PAT.sub(fix, h)
    if h2 != h:
        n += 1
        if not check:
            open(f, "w", encoding="utf-8").write(h2)
print(f"d159 course_offer_price: {'未適用' if check else '更新'} {n}ページ")
