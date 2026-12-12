#!/usr/bin/env python3
"""r226: クラスタ17 P2未着手 残り4件への専用節追加（冪等）。
- 補欠合格 連絡 手続き / 繰り上げ合格 電話 対応 → /university-exam/
- 入学手続き 書類 不備 対処 → /for-parents/
- 資料請求 塾 手続き → /materials/
大学ごとの連絡時期・期限・必要書類等の未検証数値、新規の実績・統計・体験談は含まない。
黒田塾に存在しない資料請求フォームは案内せず、公式LINE経由の相談・教材案内に留める。
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r226-section"
S1 = (
 '<section class="r226-section" id="r226-hoketsu"><h2>補欠合格の連絡と手続き：連絡方法と期限は大学ごとに異なるため、合格発表時に案内を確認しておく</h2>'
 '<p>補欠合格（補欠者）からの繰り上げは、大学ごとに対象者への連絡方法・連絡が来る時期・入学手続きの期限が決まっており、一律の進め方をこのページに載せることはできません。まず合格発表の案内で、自分が補欠の対象かどうか、連絡は電話・郵送・出願サイトのどの方法か、手続きの期限はどう示されるかを確認してください。連絡が来た場合は、その場で手続きの期限と必要書類をメモし、期限内に手続きを終えることが最優先です。連絡が来るかどうか分からない期間は、他の合格校の入学手続きの期限と並べて表に書き出し、どちらに進んでも間に合うよう段取りを決めておくと判断を誤りにくくなります。進め方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S2 = (
 '<section class="r226-section" id="r226-kuriage-denwa"><h2>繰り上げ合格の電話への対応：その場で期限と必要書類を聞き取り、家族と共有してから手続きに入る</h2>'
 '<p>繰り上げ合格の連絡が電話で来た場合は、慌てて即答しようとせず、まず大学名と担当部署、入学手続きの期限、必要書類、手続きの方法を聞き取ってメモしてください。本人不在時の扱いや、回答を保留できるかどうかも大学ごとに異なるため、その場で確認することが大切です。電話の内容は家族と共有し、すでに手続き済みの大学がある場合は、辞退や費用の扱いも含めて募集要項と入学手続案内で確認してから動いてください。知らない番号からの電話を繰り上げ連絡と決めつけず、大学の公式な連絡先かどうかを出願サイトや募集要項で確かめることも忘れないでください。対応で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S3 = (
 '<section class="r226-section" id="r226-nyugaku-shorui-fubi"><h2>入学手続きの書類に不備があったときの対処：自分で直さず、まず大学の窓口へ連絡して指示を受ける</h2>'
 '<p>入学手続きの書類に不備が見つかった場合は、自己判断で書き直したり期限を過ぎてから送ったりせず、まず入学手続案内に示された大学の窓口へ連絡し、どの書類のどの部分が不備なのか、再提出の方法と期限を正確に確認してください。卒業証明書など出身校に発行を依頼する書類は、再発行に時間がかかることがあるため、不備に気づいた時点で学校側へも早めに相談することが大切です。提出前には、必要書類の一覧と照らし合わせて、記入漏れ・押印や署名の漏れ・同封漏れを家族と二重に確認しておくと、不備そのものを減らせます。進め方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S4 = (
 '<section class="r226-section" id="r226-shiryo-seikyu"><h2>黒田塾の資料請求について：専用フォームはなく、教材の内容はこのページと公式LINEで案内しています</h2>'
 '<p>黒田塾では、紙の資料を郵送する資料請求フォームは設けていません。教材の科目・内容・価格はこのページに掲載しており、試し読みサンプルもページから確認できます。自分に合う教材が分からない場合や、受講とあわせて検討したい場合は、公式LINEから「無料相談を申し込む」で相談してください。学年・志望校・困っている科目を送っていただければ、必要な教材と進め方を個別に案内します。相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
TARGETS = [
 ("public/university-exam/index.html", [S1, S2], '<section id="faq">'),
 ("public/for-parents/index.html", [S3], '<section id="faq">'),
 ("public/materials/index.html", [S4], '<section class="section wrap narrow" id="faq">'),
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
