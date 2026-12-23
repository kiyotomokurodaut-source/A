#!/usr/bin/env python3
"""r450: 共通テスト直前クラスタ第2弾の不足リンク補完＋2027年度本試験日の明記（冪等）。
対象KW：「共通テスト あと1ヶ月 やること」(KW44)・直前2週間／前日当日系。
- kyotsu-2weeks-left（被リンク59件と強い受けページ）が当日トラブル／体調不良／2日目切替／マークへ未リンク
- kyotsu-test-last-week が2日目切替／マークへ未リンク
- taicho-suimin-mental／parents-kyotsu-exam-day／kyotsu-test-final-stage は当日系へ未リンクで2027年度本試験日の明記なし
既にリンクがある場合は追加しない。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
MARK = "r450-links"
DATE_FACT = "2027年度の大学入学共通テスト本試験は1月16日（土）・17日（日）です。"

LINKS = {
    "study-guides/kyotsu-2weeks-left/index.html": [
        ("kyotsu-tojitsu-trouble", "共通テスト当日のトラブル対処法｜遅刻・忘れ物・交通遅延", "残り2週間のうちに、当日の遅刻・忘れ物・交通遅延への対処手順も先に決めておくと、本番で慌てずに済みます。"),
        ("kyotsu-taicho-furyo", "共通テスト直前に体調を崩したら｜追試験と当日の判断", "直前期に体調を崩した場合の判断基準（無理をするか、追試験を使うか）は、元気なうちに確認しておくのが安全です。"),
        ("kyotsu-day2-kirikae", "共通テスト2日目への切り替え方｜1日目の夜と当日の進め方", "2日目への切り替え方（1日目の夜の過ごし方と自己採点の扱い）も、直前期の計画に組み込んでおきましょう。"),
        ("kyotsu-mark-sheet", "共通テストのマークミスを防ぐ｜塗り方と確認の手順", "マークミスの防止手順は、直前期の演習で一度型を作っておくと本番でそのまま使えます。"),
    ],
    "study-guides/kyotsu-test-last-week/index.html": [
        ("kyotsu-day2-kirikae", "共通テスト2日目への切り替え方｜1日目の夜と当日の進め方", "直前1週間では、1日目終了後の夜の過ごし方と2日目への切り替え方まで決めておくと安心です。"),
        ("kyotsu-mark-sheet", "共通テストのマークミスを防ぐ｜塗り方と確認の手順", "マークの塗り方と確認の手順は、直前の模擬演習で一度通して確認しておきましょう。"),
    ],
    "study-guides/taicho-suimin-mental/index.html": [
        ("kyotsu-2weeks-left", "共通テストまであと2週間でやること｜演習と絞り込みの配分", "睡眠と体調の整え方は、残り2週間の演習配分とセットで計画すると無理が出ません。"),
        ("kyotsu-taicho-furyo", "共通テスト直前に体調を崩したら｜追試験と当日の判断", "それでも体調を崩してしまった場合の判断基準は、こちらのページで確認できます。"),
    ],
    "study-guides/parents-kyotsu-exam-day/index.html": [
        ("kyotsu-tojitsu-trouble", "共通テスト当日のトラブル対処法｜遅刻・忘れ物・交通遅延", "当日にトラブルが起きた場合に受験生本人が取る手順は、保護者の方も把握しておくと落ち着いて対応できます。"),
        ("kyotsu-taicho-furyo", "共通テスト直前に体調を崩したら｜追試験と当日の判断", "前日・当日の体調不良と追試験の判断は、家庭でも事前に共有しておきたい内容です。"),
    ],
    "study-guides/kyotsu-test-final-stage/index.html": [
        ("kyotsu-tojitsu-trouble", "共通テスト当日のトラブル対処法｜遅刻・忘れ物・交通遅延", "直前期の仕上げとあわせて、当日のトラブル対処手順も確認しておきましょう。"),
        ("kyotsu-day2-kirikae", "共通テスト2日目への切り替え方｜1日目の夜と当日の進め方", "1日目から2日目への切り替え方は、直前期に決めておく項目の一つです。"),
    ],
}

def main():
    changed = 0
    total = 0
    for rel, items in LINKS.items():
        p = PUB / rel
        html = p.read_text(encoding="utf-8")
        if MARK in html:
            print(f"skip (already r450): {rel}")
            continue
        lis = []
        for slug, anchor, lead in items:
            url = f"/study-guides/{slug}/"
            if url in html:
                continue
            lis.append(f'<li>{lead}<a href="{url}">{anchor}</a></li>')
        if not lis:
            print(f"skip (all linked): {rel}")
            continue
        date_p = f"<p>{DATE_FACT}</p>" if "1月16日" not in html else ""
        section = (
            f'<!-- {MARK}:start --><section id="{MARK}"><h2>本番直前にあわせて確認したいこと</h2>'
            f'{date_p}'
            f'<ul>{"".join(lis)}</ul>'
            f'<p>直前期の進め方に迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。原則24時間以内に返信します。'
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
