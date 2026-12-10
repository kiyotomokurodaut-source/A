#!/usr/bin/env python3
"""r207: クラスタ14 P2未着手3件への専用節追加（冪等）。全て /study-guides/parents-university-exam/ 担当。
- 保護者 受験 情報収集
- 出願 スケジュール 保護者
- 合格後 手続き 保護者
特定大学の制度・日付・金額、実績・統計・体験談は含まない。
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r207-section"
ANCHOR = '<section id="faq">'

S1 = (
 '<section class="r207-section" id="r207-joho-shushu"><h2>受験の情報収集は、保護者がどこまで担うか：公式情報を「一次情報」でそろえる</h2>'
 '<p>受験情報は量が多いほど安心できるわけではありません。保護者が担うとよいのは、出願条件・日程・検定料・提出書類といった手続き情報の収集で、確認先は大学の募集要項、大学入試センターや文部科学省の公表資料といった一次情報に絞ります。SNSや口コミの体験談は、年度や学部が違えば条件も変わるため、判断の根拠にはしません。集めた情報は「大学名・方式・締切・必要書類」を1枚にメモして本人と共有し、勉強の中身の判断は本人と塾・学校に任せる形にすると、家庭内で情報が錯綜しにくくなります。情報の整理で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S2 = (
 '<section class="r207-section" id="r207-shutsugan-schedule"><h2>出願スケジュールの管理：締切から逆算し、保護者と本人で1枚を共有する</h2>'
 '<p>出願まわりでつまずきやすいのは、勉強の遅れよりも手続きの抜け漏れです。志望校ごとに、出願期間、検定料の支払い期限、受験票の確認方法、試験日、合格発表日、入学手続きの締切を1枚の表にまとめ、保護者と本人の両方が見られる場所で共有してください。各締切の数日前を家庭内の期限として置くと、書類の不備や支払い方法の確認にも余裕ができます。併願校が増える時期ほど表を先に更新し、勉強計画と手続き計画を分けて管理することが大切です。段取りの整理で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S3 = (
 '<section class="r207-section" id="r207-gokakugo"><h2>合格後の手続きで保護者が担うこと：発表直後に慌てないための準備</h2>'
 '<p>合格発表の直後は、入学手続きの締切まで短い期間しかない大学もあります。保護者が先に準備できるのは、手続きの流れの確認と資金・書類の段取りです。進学先の入学手続き要項で、納入の方法と期限、提出書類、辞退や延納の扱いがあるかどうかを発表前に一度読んでおくと、発表後の判断が落ち着きます。合格が重なった場合の進学先の決定は本人の意思を優先し、保護者は期限と条件を並べて見せる役割に徹すると、家庭内の話し合いが進めやすくなります。具体的な制度や期限は大学ごとに異なるため、必ず進学先の要項で確認してください。相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
TARGETS = [
 ("public/study-guides/parents-university-exam/index.html", [S1, S2, S3], ANCHOR),
]
def main():
    check = "--check" in sys.argv
    changed = 0
    for rel, sections, anchor in TARGETS:
        p = ROOT / rel
        html = p.read_text(encoding="utf-8")
        if MARK in html:
            continue
        if html.count(anchor) != 1:
            raise SystemExit(f"anchor count != 1 in {rel}: {html.count(anchor)}")
        if check:
            print(f"pending: {rel}"); changed += 1; continue
        p.write_text(html.replace(anchor, "".join(sections) + anchor, 1), encoding="utf-8")
        print(f"updated: {rel}"); changed += 1
    print(f"changes: {changed}")
if __name__ == "__main__":
    main()
