# r365: raise inbound links for pages with <=2 inbound (audit 2026-12-20)
import pathlib,re,collections,html
root=pathlib.Path(__file__).resolve().parent.parent/'public'
pages={}
for p in root.rglob('index.html'):
    rel=str(p.parent.relative_to(root))
    pages['/' if rel=='.' else f'/{rel}/']=p
inbound=collections.Counter()
for p in pages.values():
    for href in re.findall(r'href="(/[^"#]*)',p.read_text(errors='ignore')): inbound[href]+=1
low=sorted([u for u in pages if inbound[u]<=2])
def anchor(u):
    t=pages[u].read_text(errors='ignore')
    m=re.search(r'<h1[^>]*>(.*?)</h1>',t,re.S)
    s=re.sub(r'<[^>]+>','',m.group(1)) if m else u
    return html.escape(re.sub(r'\s+',' ',s).strip()[:70])
groups={
 '/hikaku/erabikata-daigaku/':('塾の比べ方・選び方の関連ページ',[u for u in low if u.startswith('/hikaku/')]),
 '/study-guides/':('悩み・時期・科目から読む学習ガイド',[u for u in low if u.startswith('/study-guides/')]),
 '/specialty/':('大学・学部・科目別の専門対策ページ',[u for u in low if u.startswith('/specialty/') and 'online-juku' not in u]),
 '/area/':('地域から探すオンライン塾の受けページ',[u for u in low if 'online-juku' in u]),
 '/online-juku/':('都市別オンライン塾の受けページ',[u for u in low if 'online-juku' in u]),
}
for hub,(title,urls) in groups.items():
    if not urls: continue
    p=pages[hub]; t=p.read_text()
    if 'id="r365-inbound"' in t: continue
    items=''.join(f'<li><a href="{u}">{anchor(u)}</a></li>' for u in urls)
    sec=f'<section id="r365-inbound"><h2>{title}</h2><p>志望校・科目・地域が決まっている場合は、該当ページから対策の進め方と料金の考え方を確認できます。迷う場合は、相談だけでも歓迎です。無理な勧誘はせず、原則24時間以内に返信します。</p><ul>{items}</ul><p><a href="https://lin.ee/VKV65IQ">無料相談を申し込む</a>／<a href="/pricing/">料金を確認する</a></p></section>'
    t=t.replace('</main>',sec+'</main>',1)
    p.write_text(t)
    print(hub,len(urls))
print('low total',len(low))
