#!/usr/bin/env python3
"""r457: 不登校・通信制クラスタの弱リンク補完（冪等）。
対象KW：KW49「不登校 大学受験 塾」・KW50「通信制高校 大学受験 塾」（target-keywords G系）。
被リンクが薄い不登校・通信制系受けページ（8〜9件）へ、強い関連ページから文脈リンクを追加する。
既にリンクがある場合は追加しない。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
MARK = "r457-links"
CTA = ('<p>不登校・通信制からの進め方に迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。原則24時間以内に返信します。'
       '<a href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">無料相談を申し込む（公式LINE）</a></p>')

LINKS = {
    "specialty/futoukou-tsushin/index.html": [
        ("/kousotsu-nintei/tsushin-nankan/", "通信制高校から難関大を目指す｜計画と勉強量の作り方", "通信制から難関大を目指す場合は、単位修得と受験勉強の配分を先に決めることが出発点です。"),
        ("/kousotsu-nintei/futoko-kousotsu/", "不登校から高卒認定と大学受験｜進め方の順番", "高卒認定を経由する場合は、認定取得と受験勉強の順番を間違えないことが大切です。"),
        ("/study-guides/futoko-online-text-jugyo/", "不登校のオンライン授業｜通話なし・テキストで進める方法", "通話に抵抗がある場合は、テキスト中心で進める方法もあります。無理のない形から始められます。"),
    ],
    "study-guides/tsushinsei-daigaku-juken/index.html": [
        ("/kousotsu-nintei/tsushin-ippan/", "通信制高校と一般受験の両立｜レポートと受験勉強", "一般選抜で受ける場合は、レポート提出と受験勉強の両立の組み立てが合否を分けます。"),
        ("/kousotsu-nintei/tsushin-report/", "通信制高校のレポートと試験｜単位修得と受験の両立", "レポートとスクーリングの負荷を把握しておくと、受験勉強の時間を確保しやすくなります。"),
        ("/hikaku/tsushin-vs-juku/", "通信教育・タブレット教材と塾の違い｜比較", "教材だけで進めるか塾を併用するかで、学習管理の担い手が変わります。違いを比較しておきましょう。"),
    ],
    "study-guides/futoko-daigaku-juken/index.html": [
        ("/kousotsu-nintei/futoko-kousotsu/", "不登校から高卒認定と大学受験｜進め方の順番", "在籍校の単位で進められない場合は、高卒認定からの進め方も選択肢になります。"),
        ("/study-guides/futoko-online-text-jugyo/", "不登校のオンライン授業｜通話なし・テキストで進める方法", "対面や通話が負担な時期は、テキストで進める授業から再開する方法があります。"),
    ],
    "online-juku/futoko/index.html": [
        ("/hikaku/tsushin-vs-juku/", "通信教育・タブレット教材と塾の違い｜比較", "オンライン塾と通信教育の違いを知っておくと、家庭に合う形を選びやすくなります。"),
        ("/kousotsu-nintei/tsushin-nankan/", "通信制高校から難関大を目指す｜計画と勉強量の作り方", "通信制から難関大を狙う場合の計画の作り方は、通常の進め方と少し異なります。"),
    ],
    "study-guides/tsushinsei-juku-erabi/index.html": [
        ("/kousotsu-nintei/tsushin-report/", "通信制高校のレポートと試験｜単位修得と受験の両立", "塾を選ぶ前に、レポートと試験の年間負荷を把握しておくと、両立できる指導量が見えてきます。"),
        ("/saijuken-schedule/tsushin-daigaku/", "通信制大学から再受験｜単位と受験勉強の両立", "通信制大学在学中の再受験は、単位と受験勉強の両立設計が別途必要です。"),
    ],
    "study-guides/futoko-juku-erabi/index.html": [
        ("/study-guides/futoko-online-text-jugyo/", "不登校のオンライン授業｜通話なし・テキストで進める方法", "塾選びでは、通話なし・テキスト中心など、本人が続けられる形式かどうかも基準になります。"),
        ("/kousotsu-nintei/futoko-kousotsu/", "不登校から高卒認定と大学受験｜進め方の順番", "高卒認定を使う進め方を選ぶ場合は、塾選びの前に全体の順番を確認しておきましょう。"),
    ],
    "study-guides/futoko-benkyo-saikai/index.html": [
        ("/kousotsu-nintei/tsushin-ippan/", "通信制高校と一般受験の両立｜レポートと受験勉強", "通信制に在籍しながら一般受験を目指す場合は、レポートとの両立が再開後の課題になります。"),
    ],
    "koko-juken/futoko/index.html": [
        ("/saijuken-schedule/tsushin-daigaku/", "通信制大学から再受験｜単位と受験勉強の両立", "進学後の再受験を視野に入れる場合は、通信制大学との両立の考え方も早めに知っておけます。"),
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
            print(f"skip (already r457): {rel}")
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
            f'<!-- {MARK}:start --><section id="{MARK}"><h2>不登校・通信制からの進め方をあわせて確認する</h2>'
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
