#!/usr/bin/env python3
"""r454: 保護者向けクラスタの弱リンク補完（冪等）。
対象KW：子どもが塾を嫌がる／勉強しない子への対応／塾選び 失敗／受験 不安 保護者／高2 塾 始め方（保護者＝意思決定者テーマ、ジャーニー「比較→検証→相談」段階）。
被リンクが薄い保護者向け受けページ（各8件）へ、強い関連ページから文脈リンクを追加する。
既にリンクがある場合は追加しない。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
MARK = "r454-links"

LINKS = {
    "for-parents/index.html": [
        ("/study-guides/kodomo-juku-iyagaru/", "子どもが塾を嫌がるとき｜原因の分け方と親の対応", "子どもが塾を嫌がるときは、塾そのものへの拒否か、負担や相性の問題かで対応が変わります。原因の分け方を先に確認しておきましょう。"),
        ("/study-guides/hogosha-benkyo-shinai-ko/", "勉強しない子への対応｜保護者が変える環境と約束", "勉強しない理由が分からないまま声をかけ続けると、親子とも疲れてしまいます。保護者が変えられる環境と約束の作り方から整理できます。"),
        ("/study-guides/hogosha-juku-erabi-shippai/", "塾選びで失敗しないための確認点", "塾選びの失敗は、入塾前の確認点でかなり防げます。費用と条件のチェックとあわせて読んでおくと判断がぶれにくくなります。"),
    ],
    "juku/index.html": [
        ("/study-guides/hogosha-juku-erabi-shippai/", "塾選びで失敗しないための確認点", "個別指導か集団塾かを決める前に、塾選びで失敗しやすい確認漏れも押さえておきましょう。"),
        ("/study-guides/kou2-juku/", "高2 塾の始め方｜志望校から逆算する最後の余裕期", "高2から塾を始める場合は、志望校から逆算した始め方がそのまま受験期の余裕になります。"),
    ],
    "study-guides/parents-mock-exam-hantei/index.html": [
        ("/study-guides/juken-fuan-support/", "受験期の不安への学習支援｜塾にできること・できないこと", "模試の結果で不安が強くなったときは、判定の読み方とあわせて、支援できることとできないことの線引きも確認しておきましょう。"),
        ("/study-guides/hogosha-benkyo-shinai-ko/", "勉強しない子への対応｜保護者が変える環境と約束", "判定が悪い時期に勉強へ向かえない場合は、叱る前に環境と約束の作り方を見直す方が動きやすくなります。"),
    ],
    "specialty/tenjuku/index.html": [
        ("/study-guides/kodomo-juku-iyagaru/", "子どもが塾を嫌がるとき｜原因の分け方と親の対応", "転塾を考えるきっかけが「塾を嫌がる」ことなら、移る前に原因の分け方を確認しておくと、次の塾選びを誤りにくくなります。"),
    ],
    "specialty/futoukou-tsushin/index.html": [
        ("/study-guides/juken-fuan-support/", "受験期の不安への学習支援｜塾にできること・できないこと", "不登校・通信制からの受験では不安への向き合い方も計画の一部です。支援の範囲を先に知っておくと相談しやすくなります。"),
        ("/study-guides/kodomo-juku-iyagaru/", "子どもが塾を嫌がるとき｜原因の分け方と親の対応", "塾を嫌がる背景に体調や負担の問題がある場合は、無理に通わせる前に原因を分けて考えることが大切です。"),
    ],
    "study-guides/juku-toriaezu/index.html": [
        ("/study-guides/kou2-juku/", "高2 塾の始め方｜志望校から逆算する最後の余裕期", "「とりあえず塾」と考え始めたのが高2なら、逆算の余裕が残っているうちに始め方を決めるのが有利です。"),
    ],
    "study-guides/kobetsu-vs-shudan/index.html": [
        ("/study-guides/hogosha-juku-erabi-shippai/", "塾選びで失敗しないための確認点", "個別か集団かの比較とあわせて、契約前に確認すべき点を押さえておくと、入塾後の食い違いを減らせます。"),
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
            print(f"skip (already r454): {rel}")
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
            f'<!-- {MARK}:start --><section id="{MARK}"><h2>保護者の方にあわせて確認したいこと</h2>'
            f'<ul>{"".join(lis)}</ul>'
            f'<p>お子さまの状況の整理に迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。原則24時間以内に返信します。'
            f'<a href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">無料相談を申し込む（公式LINE）</a></p></section>'
            f'<!-- {MARK}:end -->'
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
