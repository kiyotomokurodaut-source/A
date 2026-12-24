#!/usr/bin/env python3
"""r458: 浪人・再受験（働きながら）クラスタの弱リンク補完（冪等）。
対象KW：KW45「浪人 塾 オンライン」＋再受験・社会人再受験系（target-keywords G系）。
被リンクが薄い再受験スケジュール系受けページ（各8件）へ、強い関連ページから文脈リンクを追加する。
既にリンクがある場合は追加しない。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
MARK = "r458-links"
CTA = ('<p>浪人・再受験の進め方に迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。原則24時間以内に返信します。'
       '<a href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">無料相談を申し込む（公式LINE）</a></p>')

LINKS = {
    "specialty/ronin/index.html": [
        ("/saijuken-schedule/kazoku-kakunin/", "再受験を家族に伝える｜話し合う3つのこと", "浪人・再受験を決める際は、家族との話し合いの進め方を先に整理しておくと、その後の計画がぶれにくくなります。"),
        ("/saijuken-schedule/shorui/", "社会人の再受験の出願書類｜証明書の取り方", "卒業から時間が空いている場合は、証明書の取り寄せに時間がかかるため、出願書類は早めに確認しておきましょう。"),
    ],
    "study-guides/gap-year-study-plan/index.html": [
        ("/saijuken-schedule/asagata-yorugata/", "働きながらの朝型・夜型｜睡眠を崩さない決め方", "働きながら浪人・再受験する場合は、朝型・夜型の決め方で1年の継続しやすさが変わります。"),
        ("/saijuken-schedule/shigoto-10jikan/", "働きながら受験勉強 週10時間の作り方｜平日と休日の配分", "確保できる時間が限られる場合は、週10時間を平日と休日にどう配分するかから計画を組み立てます。"),
    ],
    "study-guides/ronin-handan/index.html": [
        ("/saijuken-schedule/kazoku-kakunin/", "再受験を家族に伝える｜話し合う3つのこと", "浪人するかどうかを判断する段階で、家族への伝え方と費用・期間の共有もあわせて整理しておきましょう。"),
        ("/saijuken-schedule/yuukyuu/", "再受験の有給の使い方｜休む日と試験日の決め方", "在職中の再受験では、有給を試験日と直前にどう残すかも判断材料の一つになります。"),
    ],
    "study-guides/saijuken-benkyo/index.html": [
        ("/saijuken-schedule/asagata-yorugata/", "働きながらの朝型・夜型｜睡眠を崩さない決め方", "再受験の勉強を続けるには、睡眠を崩さない生活リズムの決め方が土台になります。"),
        ("/saijuken-schedule/shigoto-10jikan/", "働きながら受験勉強 週10時間の作り方｜平日と休日の配分", "仕事と両立する場合は、週単位で確保できる時間を先に固定してから科目配分を決めます。"),
    ],
    "study-guides/saijuken-juku/index.html": [
        ("/saijuken-schedule/shakaijin-nyushi/", "社会人入試と一般選抜の併用｜日程と出願の組み方", "社会人の再受験では、社会人入試と一般選抜を併用できるかで出願の組み方が変わります。"),
        ("/saijuken-schedule/shorui/", "社会人の再受験の出願書類｜証明書の取り方", "塾選びと並行して、出願書類の準備期限も早めに把握しておくと直前の慌ただしさを避けられます。"),
    ],
    "online-juku/saijuken/index.html": [
        ("/saijuken-schedule/shakaijin-nyushi/", "社会人入試と一般選抜の併用｜日程と出願の組み方", "オンラインで再受験対策を進める場合も、出願方式の組み方は先に決めておく必要があります。"),
        ("/saijuken-schedule/yuukyuu/", "再受験の有給の使い方｜休む日と試験日の決め方", "試験当日に向けた有給の取り方は、オンライン・対面を問わず早めに職場と調整しておきましょう。"),
    ],
    "juku/ronin/index.html": [
        ("/saijuken-schedule/shigoto-10jikan/", "働きながら受験勉強 週10時間の作り方｜平日と休日の配分", "アルバイトや仕事と両立する浪人生は、週の勉強時間の作り方から見直すと計画が現実的になります。"),
    ],
    "juku/saijuken/index.html": [
        ("/saijuken-schedule/asagata-yorugata/", "働きながらの朝型・夜型｜睡眠を崩さない決め方", "再受験生の塾選びでは、生活リズムに合った学習時間帯を続けられるかも重要な基準です。"),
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
            print(f"skip (already r458): {rel}")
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
            f'<!-- {MARK}:start --><section id="{MARK}"><h2>浪人・再受験の進め方をあわせて確認する</h2>'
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
