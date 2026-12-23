#!/usr/bin/env python3
"""r448: r446判断クエリ第2弾8ページへの内部リンク追加配線（冪等）。
被リンクが2〜4件と薄かった8ページへ、関連ハブ・関連ガイドから文脈リンク節を追加する。
既にリンクがある場合は追加しない。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
MARK = "r448-links"

# source path -> [(target slug, anchor text, lead sentence)]
LINKS = {
    "specialty/kyotsu-test/index.html": [
        ("kyotsu-border-todokanai", "共通テストがボーダーに届かないときの出願判断", "自己採点でボーダーに届かなかった場合は、出願先を変えるかどうかを先に判断します。"),
        ("kyotsu-riyo-ochita", "共通テスト利用で落ちたときの一般への切り替え判断", "共通テスト利用で結果が出なかった場合は、一般選抜への切り替え手順を確認します。"),
        ("moshi-a-hantei", "模試A判定でも落ちるか｜直前期の判断", "模試の判定が良くても、本番で落とす条件は別にあります。直前期の確認に使えます。"),
    ],
    "specialty/ronin/index.html": [
        ("ronin-yobiko-takuro", "浪人は予備校か宅浪か｜向く条件と費用の違い", "浪人の進め方は、予備校に通うか宅浪かで費用も管理の形も変わります。"),
        ("gokaku-ari-ronin", "滑り止めに合格して浪人するか｜進学との判断", "滑り止めに合格したうえで浪人を選ぶかどうかは、条件を分けて判断します。"),
    ],
    "specialty/suisen/index.html": [
        ("suisen-gokaku-go", "推薦で合格した後に一般の勉強を続けるか", "推薦で合格した後も一般の勉強を続けるべきかは、入学後の準備と合わせて判断します。"),
    ],
    "specialty/sogogata/index.html": [
        ("shibou-gakubu-kaeru", "志望学部を変えるか｜配点と得意科目で判断する", "志望学部を変えるかどうかは、配点と得意科目の合いで判断できます。"),
        ("suisen-gokaku-go", "推薦で合格した後に一般の勉強を続けるか", "合格後の勉強の続け方は、推薦の種類によって判断が分かれます。"),
    ],
    "study-guides/kyotsu-riyo-nyushi/index.html": [
        ("kyotsu-riyo-ochita", "共通テスト利用で落ちたときの一般への切り替え判断", "利用入試で結果が出なかった場合の切り替え手順はこちらにまとめています。"),
    ],
    "study-guides/heiganko-kimekata/index.html": [
        ("shibou-gakubu-kaeru", "志望学部を変えるか｜配点と得意科目で判断する", "併願校を決める前に、志望学部自体を変えるべきかを配点から確認できます。"),
        ("suberidome-nankou", "滑り止めは何校受けるか｜数と日程と費用で決める", "滑り止めの校数は、日程と費用の条件から決めます。"),
    ],
    "study-guides/mock-exam-review/index.html": [
        ("moshi-a-hantei", "模試A判定でも落ちるか｜直前期の判断と落とし穴", "A判定が出た後の油断と落とし穴は、判定の読み方と合わせて確認できます。"),
    ],
    "study-guides/goukaku-saiteiten-mikata/index.html": [
        ("kyotsu-border-todokanai", "共通テストがボーダーに届かないときの出願判断", "最低点の見方と合わせて、ボーダーに届かない場合の出願判断も確認できます。"),
    ],
}

def main():
    changed = 0
    for rel, items in LINKS.items():
        p = PUB / rel
        html = p.read_text(encoding="utf-8")
        if MARK in html:
            print(f"skip (already r448): {rel}")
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
            f'<!-- {MARK}:start --><section id="{MARK}"><h2>判断に迷ったときの関連ガイド</h2>'
            f'<ul>{"".join(lis)}</ul>'
            f'<p>どの判断にも迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。原則24時間以内に返信します。'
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
