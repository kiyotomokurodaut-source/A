#!/usr/bin/env python3
"""r455: 過去問クラスタの弱リンク補完（冪等）。
対象KW：過去問 いつから（KW41）＋過去問の時間見積もり・点数記録・大問1戦略（共通テスト後→二次直前期の需要）。
被リンクが薄い過去問系受けページ（各8件）へ、強い関連ページから文脈リンクを追加する。
既にリンクがある場合は追加しない。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
MARK = "r455-links"
CTA = ('<p>過去問の進め方や失点の整理に迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。原則24時間以内に返信します。'
       '<a href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">無料相談を申し込む（公式LINE）</a></p>')

LINKS = {
    "study-guides/kakomon-score-stuck/index.html": [
        ("/study-guides/kakomon-1nenbun-jikan/", "過去問1年分にかかる時間の見積もり方", "点数が伸びない原因の一つは、1年分を解いて直す時間の見積もり違いです。解く・採点・直しまで含めた所要時間の置き方を確認しておきましょう。"),
        ("/study-guides/kakomon-tensuu-kiroku-houhou/", "過去問の点数の記録方法｜失点分類と推移の見方", "失点を分類して記録すると、伸びない理由が年度をまたいで見えてきます。記録の付け方と推移の見方をあわせて確認できます。"),
        ("/study-guides/kakomon-daimon1-dake/", "過去問の大問1だけ解く戦略は有効か", "時間が足りず全問に手が回らない場合は、大問1だけを確実に取る戦略が有効な場面もあります。有効になる条件を整理しています。"),
    ],
    "study-guides/kakomon-start-timing/index.html": [
        ("/study-guides/kakomon-tensuu-kiroku-houhou/", "過去問の点数の記録方法｜失点分類と推移の見方", "解き始めたら、点数の記録方法も最初に決めておくと推移を比較できます。失点分類まで含めた記録の型を用意しておきましょう。"),
        ("/study-guides/kakomon-daimon1-dake/", "過去問の大問1だけ解く戦略は有効か", "開始時期が遅れた場合は、解く範囲の絞り込みも判断材料になります。大問1に絞る戦略が向く条件を確認しておきましょう。"),
    ],
    "study-guides/nijishiken-final-stage/index.html": [
        ("/study-guides/kakomon-1nenbun-jikan/", "過去問1年分にかかる時間の見積もり方", "直前期は1年分にかかる時間の見積もりがそのまま計画の精度になります。本番までの残り日数と照らして確認しておきましょう。"),
        ("/study-guides/kakomon-tensuu-kiroku-houhou/", "過去問の点数の記録方法｜失点分類と推移の見方", "直前期こそ点数の推移を記録し、残り期間で直す失点を絞り込むことが大切です。"),
    ],
    "specialty/nijishiken/index.html": [
        ("/study-guides/kakomon-daimon1-dake/", "過去問の大問1だけ解く戦略は有効か", "二次試験で時間配分に悩む場合は、大問ごとの取り方を決めておくことが得点の安定につながります。"),
        ("/study-guides/kakomon-tensuu-kiroku-houhou/", "過去問の点数の記録方法｜失点分類と推移の見方", "記述の失点は分類して記録すると、次に直すべき型が見えてきます。"),
    ],
    "study-guides/kakomon-fukushu-jikan/index.html": [
        ("/study-guides/kakomon-tensuu-kiroku-houhou/", "過去問の点数の記録方法｜失点分類と推移の見方", "復習にかける時間は、記録した失点分類をもとに配分すると無駄が減ります。"),
        ("/study-guides/kakomon-1nenbun-jikan/", "過去問1年分にかかる時間の見積もり方", "解く時間と復習時間の見積もりをセットで置くと、1年分の回し方が現実的になります。"),
    ],
    "study-guides/kakomon-kata-kyodai/index.html": [
        ("/study-guides/kakomon-kata-nagoya/", "名古屋大学過去問の型レビュー｜大問構成と目標点の置き方", "旧帝大の過去問の型は大学ごとに異なります。名古屋大学の大問構成と目標点の置き方もあわせて確認できます。"),
    ],
    "study-guides/kakomon-kata-tohoku/index.html": [
        ("/study-guides/kakomon-kata-nagoya/", "名古屋大学過去問の型レビュー｜大問構成と目標点の置き方", "同じ旧帝大でも出題の型は大学ごとに違います。名古屋大学の型レビューで違いを確認しておきましょう。"),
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
            print(f"skip (already r455): {rel}")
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
            f'<!-- {MARK}:start --><section id="{MARK}"><h2>過去問の進め方をあわせて確認する</h2>'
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
