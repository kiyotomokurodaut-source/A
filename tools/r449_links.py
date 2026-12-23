#!/usr/bin/env python3
"""r449: 共通テスト直前クラスタの不足リンク補完＋2027年度本試験日の明記（冪等）。
対象KW：「共通テスト あと1ヶ月 やること」(KW44)・「共通テスト 直前 1週間」系。
- kyotsu-zenjitsu-tojitsu は当日トラブル／体調不良ページへ未リンクだった
- kyotsu-test-last-week は体調不良ページへ未リンクだった
- 両ページとも本文に2027年度本試験日（1月16日・17日）の明記がなかった
既にリンクがある場合は追加しない。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
MARK = "r449-links"
DATE_FACT = "2027年度の大学入学共通テスト本試験は1月16日（土）・17日（日）です。"

# source path -> [(target slug, anchor text, lead sentence)]
LINKS = {
    "study-guides/kyotsu-zenjitsu-tojitsu/index.html": [
        ("kyotsu-tojitsu-trouble", "共通テスト当日のトラブル対処法｜遅刻・忘れ物・交通遅延", "当日に遅刻・忘れ物・交通遅延が起きた場合の対処は、慌てる前に手順を確認しておくと落ち着いて動けます。"),
        ("kyotsu-taicho-furyo", "共通テスト直前に体調を崩したら｜追試験と当日の判断", "前日・当日に体調を崩した場合は、無理をするか追試験を使うかの判断基準を先に知っておくことが大切です。"),
    ],
    "study-guides/kyotsu-test-last-week/index.html": [
        ("kyotsu-taicho-furyo", "共通テスト直前に体調を崩したら｜追試験と当日の判断", "直前1週間で体調を崩した場合は、回復の見込みと追試験の条件から当日の動きを判断します。"),
    ],
}

def main():
    changed = 0
    for rel, items in LINKS.items():
        p = PUB / rel
        html = p.read_text(encoding="utf-8")
        if MARK in html:
            print(f"skip (already r449): {rel}")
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
        section = (
            f'<!-- {MARK}:start --><section id="{MARK}"><h2>本番直前にあわせて確認したいこと</h2>'
            f'<p>{DATE_FACT}</p>'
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
        print(f"updated: {rel} (+{len(lis)} links)")
    print(f"changed files: {changed}")

if __name__ == "__main__":
    main()
