"""r102: 過去問・E判定・週間計画クラスタ補完。冪等。
目標KW #41 過去問 いつから / #46 E判定 挽回 塾 / #40 受験勉強 計画 立て方
各節は H2直下結論文の Answer Island 形式。料金・実績・未検証数値の新規主張なし。
"""
import pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "public"
SECTIONS = {
    "study-guides/kakomon-start-timing": (
        '<section class="r102-section"><h2>過去問の点が伸びないときは、判定ではなく原因から分ける</h2>'
        '<p>過去問は始める時期だけでなく、解いた後に原因を分けて直す順番まで決めると得点に変わります。</p>'
        '<p>模試の判定が気になる場合は「<a href="/study-guides/mock-e-hantei-recovery/">模試でE判定だったときの巻き返し方</a>」で残り期間の優先順位を確認し、'
        '週単位の組み直しは「<a href="/study-guides/weekly-study-plan/">受験勉強の週間計画の立て方</a>」に落としてください。'
        '一人で判断が難しい場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
    ),
    "study-guides/mock-e-hantei-recovery": (
        '<section class="r102-section"><h2>E判定からの巻き返しは、過去問の開始時期とセットで決める</h2>'
        '<p>E判定でも、過去問で取るべき大問を絞り、週計画に復習枠を先に置けば、残り期間の使い方は決まります。</p>'
        '<p>過去問をいつから本格化させるかは「<a href="/study-guides/kakomon-start-timing/">過去問はいつから始めるべきか</a>」で確認し、'
        '日々の配分は「<a href="/study-guides/weekly-study-plan/">受験勉強の週間計画の立て方</a>」で固定してください。'
        '巻き返しの優先順位に迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
    ),
    "study-guides/weekly-study-plan": (
        '<section class="r102-section"><h2>週間計画には、過去問の復習枠を最初に入れる</h2>'
        '<p>週間計画は新しい演習を詰める前に、過去問の解き直しと弱点復習の枠を先に確保すると崩れにくくなります。</p>'
        '<p>過去問の開始時期は「<a href="/study-guides/kakomon-start-timing/">過去問はいつから始めるべきか</a>」、'
        '判定が伸び悩むときの立て直しは「<a href="/study-guides/mock-e-hantei-recovery/">模試でE判定だったときの巻き返し方</a>」をあわせて確認してください。'
        '計画の組み直しで迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
    ),
}
for rel, html in SECTIONS.items():
    f = P / rel / "index.html"
    if not f.exists():
        print("missing", rel); continue
    s = f.read_text()
    if "r102-section" in s:
        print("skip (already)", rel); continue
    i = s.find('<section id="faq"')
    if i < 0:
        print("no anchor", rel); continue
    f.write_text(s[:i] + html + s[i:])
    print("added r102 section", rel)
