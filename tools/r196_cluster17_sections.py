#!/usr/bin/env python3
"""r196: クラスタ17 P1未着手3件への専用節追加（冪等）。
- gokaku-happyo-tetsuzuki: 入学金の延納の確認の仕方
- gakuhi: 奨学金の予約採用（申込手続き・入学前の申請時期）
いずれも <section id="faq"> の直前に挿入。
記述は文部科学省「申請手続きガイド」で検証した範囲のみ。特定大学の制度・日付・金額は書かない。
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r196-section"
ANCHOR = '<section id="faq">'

ENNOU = (
 '<section class="r196-section" id="r196-ennou"><h2>入学金の延納はできる？期限を延ばす制度の確認の仕方</h2>'
 '<p>入学金の納入期限を延ばせるかどうかは、大学ごとに決まっています。延納の制度を用意している大学もあれば、用意していない大学もあります。まず合格した大学の募集要項と入学手続き要項で、「延納」「納入期限の延長」「分納」といった記載があるかを確認してください。制度がある場合でも、対象になる入試方式が限られていたり、国公立大学との併願を条件にしていたり、併願先の受験票の写しなどの書類と申請期限が定められていたりすることがあります。申請は納入期限の前に行うことが前提です。先に納入してしまうと対象にならない場合があるため、順番を間違えないでください。</p>'
 '<p>あわせて、奨学金で入学金をまかなう前提には注意が必要です。文部科学省の案内では、給付型奨学金は入学してから支給が始まるため、進学前に必要な資金に充てることはできません。一方で、学校によっては入学金等の支払猶予制度がある場合があるとされています。延納が見当たらない場合は、分納の制度や支払猶予の有無を、進学先の入試担当・学生支援の窓口に直接確認してください。期限に関わる判断は記事の一般論ではなく、大学の公式の要項と窓口の回答で確定させることが大切です。手続きと受験勉強の両立で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
YOYAKU = (
 '<section class="r196-section" id="r196-yoyaku-saiyo"><h2>奨学金の予約採用：入学前に申し込む時期と手続きの流れ</h2>'
 '<p>予約採用は、大学等へ進学する前に、在学中の高校で奨学金を申し込む方式です。文部科学省の「高等教育の修学支援新制度 申請手続きガイド」によると、対象は高校3年生（卒業後2年以内の既卒生を含みます）で、申込みは高校3年生の春（4月下旬から）が目安です。ただし申込期限は高校ごとに異なるため、「入学前に申し込める時期はいつまでか」は、まず在籍する高校の進路指導・奨学金担当の先生に早めに確認してください。受験勉強が本格化する前に動き始めることが、申し込み忘れを防ぐ一番の対策です。</p>'
 '<p>手続きの流れは、①在籍している高校で申込書類を受け取る、②日本学生支援機構（JASSO）の申込サイト「スカラネット」から申込情報を入力する、③「奨学金確認書兼地方税同意書」をJASSOへ簡易書留で郵送する、④該当する場合は必要書類をJASSOへ提出する、の順です。マイナンバーは生徒本人と保護者の両方の分が必要になるため、早めに準備しておいてください。選考結果の通知は高校3年生の秋から冬で、採用候補者になった人に交付される「採用候補者決定通知」は、大学等へ入学するまで保管します。入学後、進学先で進学届などの手続きをして初めて、給付型奨学金の受給や授業料等減免が始まります。制度の詳細と最新の日程は、<a href="https://www.mext.go.jp/kyufu/guide/index.html" rel="noopener" target="_blank">文部科学省の申請手続きガイド</a>とJASSOの案内で確認してください。費用と進路の整理で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
TARGETS = [
 ("public/study-guides/gokaku-happyo-tetsuzuki/index.html", ENNOU),
 ("public/study-guides/gakuhi/index.html", YOYAKU),
]
def main():
    check = "--check" in sys.argv
    changed = 0
    for rel, section in TARGETS:
        p = ROOT / rel
        html = p.read_text(encoding="utf-8")
        if MARK in html:
            continue
        if html.count(ANCHOR) != 1:
            raise SystemExit(f"anchor count != 1 in {rel}: {html.count(ANCHOR)}")
        if check:
            print(f"pending: {rel}"); changed += 1; continue
        p.write_text(html.replace(ANCHOR, section + ANCHOR, 1), encoding="utf-8")
        print(f"updated: {rel}"); changed += 1
    print(f"changes: {changed}")
if __name__ == "__main__":
    main()
