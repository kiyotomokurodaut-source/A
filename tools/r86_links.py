"""r86: ①全ページのフッターに「目的から塾を探す」（5大学群・中学受験・補習・地方）
②京大・関関同立の塾ページと各大学ページから新ガイド3本へのリンク。冪等。"""
import pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "public"
A = '<nav aria-label="学び方ガイド" class="footer-links"><a href="/study-guides/">学習ガイド一覧</a></nav>'
LINKS = [("/todai-juku/", "東大対策の塾"), ("/specialty/kyodai/", "京大対策の塾"),
         ("/specialty/sokei-juku/", "早慶対策の塾"), ("/specialty/march/", "MARCH対策の塾"),
         ("/specialty/kankandoritsu/", "関関同立対策の塾"), ("/junior-high-exam/", "中学受験の個別指導"),
         ("/hoshu/", "補習塾（オンライン）"), ("/chiho-juku/", "近くに塾がない方のオンライン塾")]
NAV = ('<p class="footer-group"><strong>目的から塾を探す</strong></p>'
       '<nav aria-label="目的から塾を探す" class="footer-links">'
       + "".join(f'<a href="{h}">{t}</a>' for h, t in LINKS) + '</nav>')
n = 0
for f in P.rglob("index.html"):
    s = f.read_text()
    if 'aria-label="目的から塾を探す"' in s or A not in s: continue
    f.write_text(s.replace(A, A + NAV, 1)); n += 1
print("footer:", n)

G1 = '<a href="/study-guides/kankandoritsu-exam-subjects/">関関同立の受験科目と入試方式</a>'
G2 = '<a href="/study-guides/kankandoritsu-heigan/">関関同立の併願の組み方</a>'
G3 = '<a href="/study-guides/kyodai-nijishiken-taisaku/">京大二次試験の対策</a>'
ADD = {
    "specialty/kankandoritsu": f"4大学の日程・方式と科目の確かめ方は「{G1}」、併願の決め方は「{G2}」にまとめています。",
    "specialty/kyodai": f"記述答案を科目別に直す手順は「{G3}」に、併願校の組み方は「{G2}」にまとめています。",
    "specialty/kansai": f"関関同立4大学の日程・方式と科目の確かめ方は「{G1}」、併願の決め方は「{G2}」にまとめています。",
    "specialty/kwansei-gakuin": f"関関同立4大学の日程・方式と科目の確かめ方は「{G1}」、併願の決め方は「{G2}」にまとめています。",
    "specialty/doshisha": f"関関同立4大学の日程・方式と科目の確かめ方は「{G1}」、併願の決め方は「{G2}」にまとめています。",
    "specialty/ritsumeikan": f"関関同立4大学の日程・方式と科目の確かめ方は「{G1}」、併願の決め方は「{G2}」にまとめています。",
    "specialty/kyoto": f"京都大学の二次試験の対策は「{G3}」にまとめています。",
}
for rel, txt in ADD.items():
    f = P / rel / "index.html"
    if not f.exists(): print("missing", rel); continue
    s = f.read_text()
    if 'class="r86-guide-links"' in s: continue
    p = f'<p class="r86-guide-links">{txt}</p>'
    i = s.find('<section id="faq"')
    if i < 0: i = s.find("</main>")
    s = s[:i] + p + s[i:]; f.write_text(s); print("guide links", rel)

# 新ガイド3本の更新日を公開日（2026-12-02）にそろえる（テンプレート由来で11/29になるため）
for slug in ("kankandoritsu-exam-subjects", "kankandoritsu-heigan", "kyodai-nijishiken-taisaku"):
    f = P / "study-guides" / slug / "index.html"; s = f.read_text()
    t = (s.replace('更新日：<time datetime="2026-11-29">2026年11月29日', '更新日：<time datetime="2026-12-02">2026年12月2日')
          .replace('"dateModified":"2026-11-29"', '"dateModified":"2026-12-02"')
          .replace('"dateModified": "2026-11-29"', '"dateModified": "2026-12-02"')
          .replace('<meta content="2026-11-29" name="last-modified"/>', '<meta content="2026-12-02" name="last-modified"/>'))
    if t != s: f.write_text(t); print("date", slug)
