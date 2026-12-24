#!/usr/bin/env python3
"""r456: 推薦・総合型クラスタの弱リンク補完（冪等）。
対象KW：推薦入試テーマ（評定平均・内申・活動報告書・志望理由書、target-keywords I系 57〜66）。
被リンクが薄い推薦・総合型系受けページ（各8件）へ、強い関連ページから文脈リンクを追加する。
既にリンクがある場合は追加しない。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
MARK = "r456-links"
CTA = ('<p>推薦・総合型の書類や評定の進め方に迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。原則24時間以内に返信します。'
       '<a href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">無料相談を申し込む（公式LINE）</a></p>')

LINKS = {
    "study-guides/hyotei-heikin/index.html": [
        ("/study-guides/naishin-ten-juku/", "内申点 塾で上げられるか｜観点別評価と定期テスト対策", "評定平均は内申点の積み重ねで決まります。塾で内申点を上げられる範囲と、定期テスト対策の進め方を確認しておきましょう。"),
        ("/study-guides/chiho-kokuritsu-suisen/", "地方国公立の推薦・総合型の選び方", "評定の条件を満たすなら、地方国公立の推薦・総合型も選択肢に入ります。出願先の選び方をあわせて確認できます。"),
    ],
    "study-guides/suisen-kounai-senkou/index.html": [
        ("/study-guides/naishin-ten-juku/", "内申点 塾で上げられるか｜観点別評価と定期テスト対策", "校内選考で見られる内申点は、日々の定期テスト対策で積み上げます。上げられる範囲と対策の進め方を整理しています。"),
        ("/study-guides/katsudo-houkokusho/", "活動報告書の書き方｜総合型・推薦の書類を添削で仕上げる", "校内選考を通過した後の書類では、活動報告書の出来が差になります。書き方の型を確認しておきましょう。"),
    ],
    "study-guides/suisen-shorui-kakikata/index.html": [
        ("/study-guides/katsudo-houkokusho/", "活動報告書の書き方｜総合型・推薦の書類を添削で仕上げる", "推薦の書類一式の中でも活動報告書は実績の見せ方が問われます。書類全体の書き方とあわせて確認できます。"),
        ("/study-guides/shibou-riyusho-keizai-gakubu/", "経済学部の志望理由書の書き方", "学部によって志望理由書で求められる視点は変わります。経済学部を志望する場合は専用の書き方も確認しておきましょう。"),
    ],
    "study-guides/sogogata-shorui-kakikata/index.html": [
        ("/study-guides/katsudo-houkokusho/", "活動報告書の書き方｜総合型・推薦の書類を添削で仕上げる", "総合型選抜の書類では活動報告書が中心になります。実績をどう言語化するか、型を確認しておきましょう。"),
        ("/study-guides/sogogata-kokuritsu-heigan/", "総合型選抜と国公立一般選抜の併願設計", "総合型に挑戦する場合も、国公立の一般選抜との併願設計を先に決めておくと書類に集中できます。"),
    ],
    "study-guides/shibou-riyusho/index.html": [
        ("/study-guides/sogogata-kokuritsu-heigan/", "総合型選抜と国公立一般選抜の併願設計", "志望理由書を書きながら、一般選抜との併願の組み方も早めに決めておくと、秋以降の計画がぶれません。"),
        ("/study-guides/joshi-dai-suisen-heigan/", "女子大の推薦・総合型と併願の組み方", "女子大の推薦・総合型を考える場合は、併願の組み方が大学ごとに異なります。組み方の考え方を確認できます。"),
    ],
    "study-guides/sogogata-ippan-ryoritsu/index.html": [
        ("/study-guides/sogogata-kokuritsu-heigan/", "総合型選抜と国公立一般選抜の併願設計", "国公立志望の場合は、総合型と一般選抜の併願設計が専用の考え方になります。配分と日程の置き方を確認しておきましょう。"),
        ("/study-guides/chiho-kokuritsu-suisen/", "地方国公立の推薦・総合型の選び方", "地方国公立には推薦・総合型の受け皿が多くあります。両立の計画とあわせて選び方を確認できます。"),
        ("/study-guides/joshi-dai-suisen-heigan/", "女子大の推薦・総合型と併願の組み方", "女子大の推薦・総合型も、一般選抜との両立を前提に併願を組むのが基本です。"),
    ],
    "study-guides/mensetsu-suisen-taisaku/index.html": [
        ("/study-guides/joshi-dai-suisen-heigan/", "女子大の推薦・総合型と併願の組み方", "女子大の推薦・総合型では面接の比重が高い大学もあります。併願の組み方とあわせて確認しておきましょう。"),
        ("/study-guides/chiho-kokuritsu-suisen/", "地方国公立の推薦・総合型の選び方", "地方国公立の推薦・総合型でも面接対策が合否を分けます。出願先の選び方から確認できます。"),
    ],
    "study-guides/kou2-suisen-junbi/index.html": [
        ("/study-guides/naishin-ten-juku/", "内申点 塾で上げられるか｜観点別評価と定期テスト対策", "高2のうちに内申点を積み上げておくことが、推薦の選択肢を広げます。対策の進め方を確認しておきましょう。"),
        ("/study-guides/shibou-riyusho-keizai-gakubu/", "経済学部の志望理由書の書き方", "経済学部を志望する場合は、高2のうちから志望理由書の材料を集めておくと高3で慌てません。"),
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
            print(f"skip (already r456): {rel}")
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
            f'<!-- {MARK}:start --><section id="{MARK}"><h2>推薦・総合型の準備をあわせて確認する</h2>'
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
