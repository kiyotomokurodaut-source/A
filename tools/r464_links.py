#!/usr/bin/env python3
"""r464: 過去問「型」レビュー・名古屋大学ページの弱リンク補完（冪等）。
対象：/study-guides/kakomon-kata-nagoya/（名古屋大学過去問の型レビュー）。
被リンクは自ページ含め9ファイル（外部8件）で、国公立の型レビュー群（19〜32件）の中で最弱だった。
強い関連ページ（名古屋大学の専門対策・他旧帝の型レビュー・過去問の進め方ガイド）から
文脈リンクを追加する。既にリンクがある場合は追加しない。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
MARK = "r464-links"
CTA = ('<p>過去問の進め方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。原則24時間以内に返信します。'
       '<a href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">無料相談を申し込む（公式LINE）</a></p>')
TARGET = ("/study-guides/kakomon-kata-nagoya/", "名古屋大学過去問の型レビュー｜大問構成と目標点の置き方")

LINKS = {
    "specialty/nagoya/index.html": [
        (TARGET[0], TARGET[1], "名古屋大学を目指す場合は、過去問の大問構成と目標点の置き方を先に押さえると、残り期間の優先順位が決めやすくなります。"),
    ],
    "specialty/nagoya-sugaku/index.html": [
        (TARGET[0], TARGET[1], "数学を含む名古屋大学の過去問全体の型（大問構成・目標点）は、科目別の対策とあわせて確認しておきましょう。"),
    ],
    "study-guides/kakomon-kata-kyushu/index.html": [
        (TARGET[0], TARGET[1], "同じ旧帝大でも大学ごとに大問の型は異なるため、名古屋大学の型も並べて見ると自分の志望校の特徴が際立ちます。"),
    ],
    "study-guides/kakomon-kata-hokkaido/index.html": [
        (TARGET[0], TARGET[1], "旧帝大の型レビューは大学ごとに読み比べるのが有効で、名古屋大学は大問構成と目標点の置き方が参考になります。"),
    ],
    "study-guides/kakomon-nannenbun-yarubeki/index.html": [
        (TARGET[0], TARGET[1], "何年分解くかを決める前に、志望校の大問の型を知っておくと年度ごとの使い方（通し演習か大問別か）が決めやすくなります。名古屋大学の例はこちらです。"),
    ],
    "study-guides/moshi-to-kakomon-yuusen/index.html": [
        (TARGET[0], TARGET[1], "模試と過去問の優先順位を決める際は、志望校の過去問の型（目標点の置き方）を先に把握しておくと切り替えの判断がしやすくなります。"),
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
            print(f"skip (already r464): {rel}")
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
            f'<!-- {MARK}:start --><section id="{MARK}"><h2>名古屋大学の過去問の型も確認する</h2>'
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
