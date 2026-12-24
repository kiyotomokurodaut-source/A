#!/usr/bin/env python3
"""r459: 塾比較・選び方（/hikaku/）クラスタの弱リンク補完（冪等）。
対象：塾選びの比較検討段階（ジャーニー「比較→検証→相談」）の受けページで被リンクが薄いもの（各8件）。
強い関連ページから文脈リンクを追加する。既にリンクがある場合は追加しない。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
MARK = "r459-links"
CTA = ('<p>塾選びで迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。原則24時間以内に返信します。'
       '<a href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">無料相談を申し込む（公式LINE）</a></p>')

LINKS = {
    "juku/index.html": [
        ("/hikaku/juku-awanai/", "塾が合わない｜原因の分け方と対処", "今の塾が合わないと感じたら、講師・進度・費用のどこに原因があるかを分けてから、続けるか変えるかを判断しましょう。"),
        ("/hikaku/furikae-kesseki/", "塾の振替・欠席時の扱い｜授業を休んだときの確認点", "部活や体調で休む場面は必ずあるため、振替や欠席時の扱いは入塾前に確認しておくべき項目です。"),
    ],
    "study-guides/kobetsu-vs-shudan/index.html": [
        ("/hikaku/kobetsu-shudan-eizo-3keitai/", "個別・集団・映像授業の3形態比較｜向き不向きと選び方", "個別と集団の2択で迷う場合は、映像授業を加えた3形態で比べると向き不向きが見えやすくなります。"),
        ("/hikaku/shudan-kobetsu-heiyou/", "集団塾と個別指導の併用｜分け方と費用", "どちらか一方に絞れない場合は、科目ごとに集団と個別を使い分ける併用という選択肢もあります。"),
    ],
    "study-guides/juku-toriaezu/index.html": [
        ("/hikaku/ichikamoku-juku/", "1科目だけ塾｜絞り方と費用の見方", "とりあえず塾を始めるなら、苦手な1科目だけに絞る形は費用を抑えながら効果を確かめやすい始め方です。"),
        ("/hikaku/jugyo-kaisu-kimekata/", "塾の授業回数の決め方｜週1回・週2回・週3回の選び方", "始める前に、週何回通う（受ける）のが今の状況に合うかを決めておくと、無理のない計画になります。"),
    ],
    "specialty/tenjuku/index.html": [
        ("/hikaku/juku-futatsu/", "塾を2つ掛け持ち｜やめる判断と続け方", "転塾を考える前に、今の塾と新しい塾の掛け持ちが割に合うかどうかを整理しておきましょう。"),
        ("/hikaku/jukucho-chokusei-vs-haken/", "塾長直接指導と講師派遣型の違い｜担当の固定で比べる", "塾を変える際は、担当が固定されるかどうかも、指導の一貫性を左右する比較軸になります。"),
    ],
    "for-parents/index.html": [
        ("/hikaku/mensetsu-shitsumon/", "塾の面談で聞くこと｜事前の準備と質問例", "保護者の方が面談で何を聞くべきかを先に整理しておくと、塾の説明をその場で判断しやすくなります。"),
        ("/hikaku/nyujukukin-souba/", "入塾金 相場と入塾金なしの塾｜初期費用の比べ方", "月謝だけでなく入塾金などの初期費用まで含めて比べることが、家計に合う塾選びの前提です。"),
    ],
    "study-guides/choosing-a-juku/index.html": [
        ("/hikaku/taiken-go-handan/", "体験授業の後の判断基準｜入塾を決める前に見る5点", "体験授業を受けた後は、印象だけでなく決める前に見るべき点をそろえて判断しましょう。"),
        ("/hikaku/kamokusuu-erabikata-hiyo/", "塾で受ける科目数の決め方｜絞るか増やすかと費用の関係", "塾選びでは、何科目受けるかで費用も負担も大きく変わるため、科目数の決め方もあわせて確認しておきましょう。"),
    ],
    "hikaku/kobetsu-vs-shudan/index.html": [
        ("/hikaku/shudan-juku-osusume/", "集団塾 おすすめはどんな子か｜個別指導との切り分け", "個別と集団で迷う場合は、集団塾が向く子の条件から切り分けると判断が早くなります。"),
        ("/hikaku/online-plus-yobiko/", "オンライン塾と予備校の費用｜総額の見方", "形式の違いに加えて、予備校と併用した場合の総額の見方も比較材料になります。"),
    ],
    "hikaku/online-erabikata/index.html": [
        ("/hikaku/kisetsu-koshu-hiyo-kakunin/", "季節講習の費用確認｜夏期・冬期講習で総額が膨らむ理由", "オンライン塾を選ぶ際も、季節講習で総額がどう膨らむかは先に確認しておくべき費用項目です。"),
        ("/hikaku/taiken-go-handan/", "体験授業の後の判断基準｜入塾を決める前に見る5点", "体験の後に何を見て決めるかを決めておくと、オンラインでも対面でも判断がぶれません。"),
    ],
}

def main():
    changed = 0
    total = 0
    for rel, items in LINKS.items():
        p = PUB / rel
        if not p.exists():
            print(f"missing: {rel}")
            continue
        html = p.read_text(encoding="utf-8")
        if MARK in html:
            print(f"skip (already r459): {rel}")
            continue
        lis = []
        for url, anchor, lead in items:
            if url in html:
                continue
            lis.append(f'<li>{lead}<a href="{url}">{anchor}</a></li>')
        if not lis:
            print(f"skip (all linked): {rel}")
            continue
        section = (
            f'<!-- {MARK}:start --><section id="{MARK}"><h2>塾の比べ方をあわせて確認する</h2>'
            f'<ul>{"".join(lis)}</ul>{CTA}</section><!-- {MARK}:end -->'
        )
        if "</main>" not in html:
            print(f"WARN no </main>: {rel}")
            continue
        html = html.replace("</main>", section + "</main>", 1)
        p.write_text(html, encoding="utf-8")
        changed += 1
        total += len(lis)
        print(f"updated: {rel} (+{len(lis)} links)")
    print(f"changed files: {changed}, links: {total}")

if __name__ == "__main__":
    main()
