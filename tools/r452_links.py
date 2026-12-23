#!/usr/bin/env python3
"""r452: 二次試験直前期クラスタの弱リンク補完（冪等）。
対象KW：二次試験直前・直前期の優先順位（共通テスト後〜2月入試の季節需要）。
被リンクが薄い受けページ（8〜10件）へ、強い関連ページから文脈リンクを追加する。
既にリンクがある場合は追加しない。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
MARK = "r452-links"

# (url, anchor, lead)
LINKS = {
    "study-guides/nijishiken-final-stage/index.html": [
        ("/study-guides/niji-chokuzen-naniwo/", "二次直前1か月にやること｜科目別の優先順位", "二次試験まで残り1か月を切ったら、科目ごとに何を優先するかを先に決めておきましょう。"),
        ("/study-guides/nijishiken-ensei-junbi/", "地方から二次試験を受けに行く準備｜宿泊・移動・前日の過ごし方", "地方から受験に行く場合は、宿泊・移動・前日の過ごし方まで含めて準備を済ませておくと当日落ち着いて臨めます。"),
        ("/study-guides/juken-chokuzen-juku/", "受験直前に塾へ入る判断｜残り期間でできること", "直前期から塾を使う場合は、失点の型を潰す用途に絞れるかどうかが判断の分かれ目です。"),
    ],
    "specialty/nijishiken/index.html": [
        ("/study-guides/niji-chokuzen-naniwo/", "二次直前1か月にやること｜科目別の優先順位", "直前1か月の進め方は、新しい教材を増やさず過去問の解き直しと答案添削に絞るのが基本です。"),
        ("/study-guides/chokuzen-1kagetsu-yuusenjunni/", "直前期1か月の優先順位｜新規と復習の配分", "新規と復習の配分は、直前期に入る前に決めておくと迷わず回せます。"),
        ("/juku/niji-chokuzen/", "二次試験直前の塾｜残り1か月に何を頼むか", "直前に塾へ頼むなら、過去問の答案添削と時間配分の確認に絞るのが効果的です。"),
    ],
    "study-guides/kyotsu-after-switch/index.html": [
        ("/study-guides/niji-chokuzen-naniwo/", "二次直前1か月にやること｜科目別の優先順位", "共通テスト後から二次試験までの期間は、科目別の優先順位を決めてから対策に入りましょう。"),
        ("/study-guides/nijishiken-ensei-junbi/", "地方から二次試験を受けに行く準備｜宿泊・移動・前日の過ごし方", "遠方で受験する場合は、移動と宿泊の準備も切り替えの一部として早めに固めておきましょう。"),
    ],
    "study-guides/shiritsu-ippan-chokuzen/index.html": [
        ("/study-guides/chokuzen-1kagetsu-yuusenjunni/", "直前期1か月の優先順位｜新規と復習の配分", "私立一般入試の直前1か月も、復習と解き直しを主役にする配分が基本になります。"),
        ("/online-juku/chokuzen/", "オンライン塾 直前期｜過去問と答案で仕上げる", "直前期の仕上げをオンラインで進める場合は、過去問と答案添削に用途を絞ると効率が上がります。"),
    ],
    "study-guides/kakomon-score-stuck/index.html": [
        ("/study-guides/niji-chokuzen-naniwo/", "二次直前1か月にやること｜科目別の優先順位", "直前期に点が伸びないときは、やることを増やすより科目別の優先順位に戻ることが先です。"),
    ],
    "honban/index.html": [
        ("/study-guides/nijishiken-ensei-junbi/", "地方から二次試験を受けに行く準備｜宿泊・移動・前日の過ごし方", "遠征になる場合は、会場までの経路を前日にたどっておくことが当日の最大の対策になります。"),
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
            print(f"skip (already r452): {rel}")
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
            f'<!-- {MARK}:start --><section id="{MARK}"><h2>二次試験直前期にあわせて確認したいこと</h2>'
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
