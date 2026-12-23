#!/usr/bin/env python3
"""r451: 共通テスト後・出願判断クラスタの弱リンク補完（冪等）。
対象KW：判断クエリ系（滑り止め・ボーダー・共テ利用不合格・併願後悔）。
被リンクが薄い受けページ6件へ、強い関連ページから文脈リンクを追加する。
既にリンクがある場合は追加しない。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
MARK = "r451-links"

LINKS = {
    "study-guides/kyotsu-self-scoring/index.html": [
        ("kyotsu-border-todokanai", "共通テストがボーダーに届かないとき｜出願を変える判断", "自己採点でボーダーに届かなかった場合は、出願先を変えるかどうかの判断手順を先に確認しましょう。"),
        ("kyotsu-shippai", "共通テストで失敗したとき｜2日目と出願の順番", "思うように取れなかったときは、気持ちの切り替えと出願の順番を整理することから始めます。"),
        ("suberidome-nankou", "滑り止めは何校受けるか｜数と日程と費用で決める", "自己採点の結果によっては、滑り止めの校数と日程を見直す必要が出てきます。"),
    ],
    "study-guides/kyotsu-after-switch/index.html": [
        ("kyotsu-border-todokanai", "共通テストがボーダーに届かないとき｜出願を変える判断", "切り替えの前に、ボーダーとの差をどう見るか、出願変更の判断軸を確認しておきましょう。"),
        ("kyotsu-riyo-ochita", "共通テスト利用で落ちたとき｜一般への切り替え判断", "共通テスト利用で結果が出なかった場合は、一般選抜への切り替え判断が次の論点になります。"),
    ],
    "heigan-senryaku/index.html": [
        ("suberidome-nankou", "滑り止めは何校受けるか｜数と日程と費用で決める", "併願全体の設計では、滑り止めを何校置くかを数・日程・費用で決めることが土台になります。"),
        ("heigan-koukai", "併願で後悔する3つの型｜出願前に防ぐ確認点", "出願後に後悔しやすい型は決まっています。出願前に確認点として押さえておきましょう。"),
        ("heigan-zenochi", "併願の全落ちを防ぐ｜安全圏の置き方と確認順", "全落ちを防ぐための安全圏の置き方は、併願戦略の最後の安全装置です。"),
    ],
    "study-guides/heiganko-kimekata/index.html": [
        ("heigan-koukai", "併願で後悔する3つの型｜出願前に防ぐ確認点", "併願校を決めた後も、後悔しやすい3つの型に当てはまっていないか出願前に点検できます。"),
        ("heigan-zenochi", "併願の全落ちを防ぐ｜安全圏の置き方と確認順", "安全圏の置き方が甘いと全落ちのリスクが残ります。確認の順番まで含めて見直しましょう。"),
    ],
    "specialty/kyotsu-test/index.html": [
        ("kyotsu-shippai", "共通テストで失敗したとき｜2日目と出願の順番", "本番で失敗したと感じたときの立て直し方と出願の順番は、事前に知っておくと落ち着いて動けます。"),
        ("kyotsu-riyo-ochita", "共通テスト利用で落ちたとき｜一般への切り替え判断", "共通テスト利用の結果が振るわなかった場合の、一般選抜への切り替え判断も押さえておきましょう。"),
    ],
    "study-guides/nijishiken-final-stage/index.html": [
        ("kyotsu-border-todokanai", "共通テストがボーダーに届かないとき｜出願を変える判断", "二次試験対策に入る前に、自己採点結果を受けた出願先の判断を済ませておくと集中できます。"),
    ],
}

def main():
    changed = 0
    total = 0
    for rel, items in LINKS.items():
        p = PUB / rel
        html = p.read_text(encoding="utf-8")
        if MARK in html:
            print(f"skip (already r451): {rel}")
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
            f'<!-- {MARK}:start --><section id="{MARK}"><h2>出願と判断であわせて確認したいこと</h2>'
            f'<ul>{"".join(lis)}</ul>'
            f'<p>出願の判断に迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。原則24時間以内に返信します。'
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
