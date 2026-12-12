#!/usr/bin/env python3
"""r225: クラスタ17 P2未着手 4件への専用節追加（冪等）。
- 推薦書 依頼 先生 頼み方 → /specialty/suisen/
- 出願 締切 過ぎた 対処 → /university-exam/
- 入学金 返還 手続き → /faq/
- 学費 納入 相談 保護者 → /for-parents/
大学ごとの金額・期限・返還条件等の未検証数値、新規の実績・統計・体験談は含まない。
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r225-section"
S1 = (
 '<section class="r225-section" id="r225-suisen-irai"><h2>推薦書を先生に依頼するときの頼み方：締切と必要な材料をそろえて、余裕を持ってお願いする</h2>'
 '<p>推薦書の依頼で大切なのは、文章の出来よりも先に、締切・提出形式・宛先を正確に伝えることです。依頼するときは、志望大学と方式、学校側の提出締切、推薦書の書式があるかどうか、自分で用意した志望理由書の下書きや活動のメモをそろえて渡してください。直前の依頼は先生の予定を圧迫するため、校内選考の日程が分かった段階で早めに相談することが前提です。内容については、書いてほしいことを箇条書きで押し付けるのではなく、授業や活動で取り組んだ事実を材料として渡し、表現は先生に委ねる形が適切です。依頼の可否や校内の手続きは学校ごとに異なるため、まず担任や進路指導の案内で確認してください。書類全体の進め方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S2 = (
 '<section class="r225-section" id="r225-shutsugan-shimekiri"><h2>出願の締切を過ぎてしまったときの対処：まず出願先の案内と窓口を確認し、次の選択肢を並べ直す</h2>'
 '<p>出願締切を過ぎた場合、その出願先で受け付けてもらえるかどうかは大学・方式ごとに決まっており、一律の救済方法はありません。慌てて自己判断せず、まず募集要項と出願サイトの案内を確認し、問い合わせ窓口が示されている場合は期限や状況を正確に伝えて確認してください。そのうえで、まだ出願できる他の大学・方式・日程がないか、併願校の組み立て直しができないかを並べ直すことが現実的な次の一手です。締切直前の混乱を防ぐには、出願書類・検定料の支払い・郵送やアップロードの完了確認を、締切の数日前までに終える逆算表を作っておくことが有効です。出願校の組み立て直しで迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S3 = (
 '<section class="r225-section" id="r225-nyugakukin-henkan"><h2>入学金の返還手続きについて：返還の可否と範囲は大学ごとに異なるため、まず募集要項と入学手続案内で確認する</h2>'
 '<p>入学金や入学手続時納入金の扱いは、大学ごとに入学手続の案内で定められています。辞退した場合に何が返還されるか、返還を受けるための手続きと期限は大学によって異なるため、このページに一律の条件を載せることはせず、合格した大学の募集要項と入学手続案内で確認する進め方を勧めます。確認する点は、辞退の申し出方法と期限、返還の対象になる費用とならない費用、返還の時期の3点です。併願校の結果待ちで入学手続きを先に進める場合は、納入期限と辞退時の扱いを、手続きをする前に表に書き出しておくと判断を誤りにくくなります。手続きの進め方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S4 = (
 '<section class="r225-section" id="r225-gakuhi-sodan"><h2>学費の納入について保護者が相談したいとき：相談先は大学の窓口と公的な支援制度を先に確認する</h2>'
 '<p>大学の学費の納入や支援制度についての相談先は、まず進学先の大学の学生支援や学費担当の窓口です。納入期限の扱いや分割・延納の可否は大学ごとに制度が異なるため、募集要項と入学手続案内を確認したうえで、早めに大学へ直接相談してください。あわせて、日本学生支援機構の奨学金など公的な支援制度は、種類ごとに申請時期と条件が決まっているため、公式案内で早めに確認することが大切です。塾でできるのは、受験全体の費用計画の中で学費の納入時期を並べ、無理のない出願校の組み立てを一緒に整理することまでです。費用計画で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
TARGETS = [
 ("public/specialty/suisen/index.html", [S1], '<section id="faq">'),
 ("public/university-exam/index.html", [S2], '<section id="faq">'),
 ("public/faq/index.html", [S3], '<section id="author-profile">'),
 ("public/for-parents/index.html", [S4], '<section id="faq">'),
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
