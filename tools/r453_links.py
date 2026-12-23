#!/usr/bin/env python3
"""r453: 判断・出願クラスタの弱リンク補完（冪等）。
対象KW：倍率の読み方／総合型やめとけ／志望校やめとけ／滑り止めなし／推薦もらえない／後期日程（判断クエリ系・共通テスト後〜出願判断の季節需要）。
被リンクが薄い受けページ（3〜5件）へ、強い関連ページから文脈リンクを追加する。
既にリンクがある場合は追加しない。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
MARK = "r453-links"

# (url, anchor, lead)
LINKS = {
    "study-guides/heiganko-kimekata/index.html": [
        ("/study-guides/bairitsu-yomikata/", "倍率の読み方｜志願倍率と実質倍率の違いで判断", "併願校を決めるときは、志願倍率と実質倍率の違いを押さえておくと、難易度の見誤りを減らせます。"),
        ("/study-guides/suberidome-nashi/", "滑り止めなしの受験｜成立する条件と危ない条件", "滑り止めを置かない受験は、成立する条件と危ない条件がはっきり分かれます。出願前に一度確認しておきましょう。"),
        ("/study-guides/kouki-ukerubeki/", "後期日程を受けるか｜前期の手応えと配点で判断", "後期日程まで視野に入れる場合は、前期の手応えと配点の相性で受けるかどうかを決めるのが基本です。"),
    ],
    "study-guides/kyotsu-self-scoring/index.html": [
        ("/study-guides/bairitsu-yomikata/", "倍率の読み方｜志願倍率と実質倍率の違いで判断", "自己採点後の出願判断では、ボーダーだけでなく倍率の読み方も合わせて確認すると判断がぶれにくくなります。"),
        ("/study-guides/kouki-ukerubeki/", "後期日程を受けるか｜前期の手応えと配点で判断", "前期の結果が見えてきたら、後期日程を受けるかどうかの判断基準も先に用意しておきましょう。"),
    ],
    "specialty/sogogata/index.html": [
        ("/study-guides/sogogata-yametoke/", "総合型選抜｜やめとけと言われる理由と向く人", "「総合型はやめとけ」と言われる理由には、向き不向きで説明できるものがあります。受ける前に確認しておきましょう。"),
        ("/study-guides/suisen-moraenai/", "学校推薦がもらえないとき｜次に取れる3つの道", "校内選考で推薦がもらえなかった場合も、総合型選抜を含めて次に取れる道は残っています。"),
    ],
    "specialty/suisen/index.html": [
        ("/study-guides/suisen-moraenai/", "学校推薦がもらえないとき｜次に取れる3つの道", "評定や校内選考の結果で推薦がもらえないときは、一般選抜への切り替えを含めて早めに次の道を決めましょう。"),
    ],
    "study-guides/sogogata-ippan-ryoritsu/index.html": [
        ("/study-guides/sogogata-yametoke/", "総合型選抜｜やめとけと言われる理由と向く人", "総合型と一般の両立を考える前に、「やめとけ」と言われる理由と自分が向いているかを確認しておくと判断しやすくなります。"),
    ],
    "study-guides/heigan-koukai/index.html": [
        ("/study-guides/suberidome-nashi/", "滑り止めなしの受験｜成立する条件と危ない条件", "併願で後悔しやすいパターンの一つが、滑り止めなしの出願です。成立する条件を先に確かめておきましょう。"),
    ],
    "study-guides/goukaku-saiteiten-mikata/index.html": [
        ("/study-guides/bairitsu-yomikata/", "倍率の読み方｜志願倍率と実質倍率の違いで判断", "合格最低点の見方とあわせて、倍率の読み方も押さえておくと、出願校の難易度判断が安定します。"),
    ],
    "study-guides/kyotsu-after-switch/index.html": [
        ("/study-guides/kouki-ukerubeki/", "後期日程を受けるか｜前期の手応えと配点で判断", "共通テスト後の切り替えでは、後期日程を受けるかどうかの判断も早めに済ませておくと動きやすくなります。"),
    ],
    "study-guides/heigan-zenochi/index.html": [
        ("/study-guides/shiboko-yametoke/", "志望校をやめとけと言われたら｜確かめる数字", "全落ち後に志望校を見直すときは、周囲の言葉ではなく、確かめるべき数字から順に判断しましょう。"),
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
            print(f"skip (already r453): {rel}")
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
