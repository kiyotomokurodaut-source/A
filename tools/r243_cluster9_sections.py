#!/usr/bin/env python3
"""r243: クラスタ9 比較2件＋医学部 塾 料金 相場への専用説明追加（冪等）。
- 「都立高校 受験 塾 おすすめ」→ /study-guides/koukou-juken-online-juku/ に比べ方の専用節
- 「中学受験 塾 おすすめ」→ /junior-high-exam/ に比べ方の専用節
- 「医学部 塾 料金 相場」→ /study-guides/juku-hiyo-souba/ に医学部志望の料金の読み方
他社の料金・順位等の未検証情報は書かない。黒田塾の料金は /pricing/ 正本どおり。"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent

KK = ('<section class="r243-section" id="r243-toritsu-hikaku"><h2>都立高校受験の塾は、何を比べて選ぶか</h2>'
 '<p>都立高校受験の塾を探すときは、月謝の安さだけで比べる前に、志望校に合わせた対策が組めるかを確認してください。都立高校の入試は、学校ごとに自校作成問題を使う学校と共通問題の学校があり、内申点（調査書）の扱いも合否に大きく関わります。そのため比べる観点は、(1) 志望校の出題形式（自校作成か共通問題か）に合わせた演習ができるか、(2) 学校の成績対策と受験対策を、週の計画の中でどう両立させる設計か、(3) 授業のない日の復習を誰が見て、遅れをどう戻すか、(4) 料金と契約条件（入塾金・季節講習費・教材費の有無）が先に確認できるか、の4点です。黒田塾はオンラインの個別指導で、代表が一人で担当し、学校の予定と志望校の形式に合わせて計画を作ります。比べている段階の相談だけでも歓迎です。無理な勧誘はしません。</p></section>')

JH = ('<section class="r243-section" id="r243-chugaku-hikaku"><h2>中学受験の塾は、何を比べて選ぶか</h2>'
 '<p>中学受験の塾を探すときは、合格実績の大きさだけで比べる前に、お子さんの現在の学習が回る形かどうかを確認してください。比べる観点は、(1) 集団塾のカリキュラムについていくためのフォロー（宿題の確認・解き直し）を誰が担うか、(2) 家庭学習の管理を保護者だけに任せない仕組みがあるか、(3) 志望校の出題傾向に合わせた過去問の使い方を設計できるか、(4) 費用は月謝だけでなく、季節講習費・教材費まで含めた年間の総額で比べられるか、(5) 今の塾との併用や、合わなかった場合の切り替えがしやすいか、の5点です。黒田塾はオンラインの個別指導で、代表が一人で担当し、集団塾のフォローや併用にも対応します。比べている段階の相談だけでも歓迎です。無理な勧誘はしません。</p></section>')

IG = ('<section class="r243-section" id="r243-igakubu-hiyo"><h2>医学部志望の場合、塾の料金はどう読むか</h2>'
 '<p>医学部志望の塾・予備校は料金の幅が大きく、月謝の表示だけでは比べられません。料金が上がる主な要因は、全科目を個別に対応すること、小論文・面接の対策まで含むこと、学習計画の管理や答案添削の密度が高いことです。比べるときは、入学金・季節講習費・教材費まで含めた年間の総額でそろえ、「授業の時間」だけでなく「答案の添削と計画の見直しまで含まれているか」を確認してください。黒田塾は医学部を含む難関大学の合格実績があり、料金は入塾金なしの月額制です。面談＋授業は週1回54,990円・週2回79,990円・週3回104,990円（いずれも税込・月4セット）で、必要な分だけのプランを選べます。総額の見積もり方から相談したい場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>')

TARGETS = [
    ("public/study-guides/koukou-juken-online-juku/index.html", KK, "r243-toritsu-hikaku", '<section id="faq">'),
    ("public/junior-high-exam/index.html", JH, "r243-chugaku-hikaku", '<section class="r31-hub-guides" id="hub-guides">'),
    ("public/study-guides/juku-hiyo-souba/index.html", IG, "r243-igakubu-hiyo", '<section id="faq">'),
]

def main():
    check = "--check" in sys.argv
    changed = 0
    for rel, section, mark, anchor in TARGETS:
        p = ROOT / rel
        html = p.read_text(encoding="utf-8")
        if mark in html:
            continue
        if html.count(anchor) != 1:
            raise SystemExit(f"anchor count != 1 in {rel}: {html.count(anchor)}")
        if check:
            print(f"pending: {rel}"); changed += 1; continue
        p.write_text(html.replace(anchor, section + anchor, 1), encoding="utf-8")
        print(f"updated: {rel}"); changed += 1
    print(f"changes: {changed}")

if __name__ == "__main__":
    main()
