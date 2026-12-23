#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r441: 少科目（1〜2科目）で受けられる方式の横断ページ /specialty/shokyouka-anaba/ を新設。冪等。

第102弾（並行作業側）が同名ページを持つと共有されたが、そのコミット
（2ddcc7b03）はこのリポジトリのオブジェクトストア・全ワークツリー・
origin のどこにも存在せず参照できなかったため、こちら側の検証済み
データセット（anaba-dataset.csv）から同テーマのページを自前で構築した。
公開時の突合で両ページを比較し、良い方へ寄せる前提。

方式の科目数・数値はデータセットの記録（大学公表の入試結果・公式要項）だけを使う。
科目数が記録されていない方式は、このページの対象に入れない。

    python3 tools/r441_shokyouka.py
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))


def _load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


r433 = _load("r433_map")
r438 = _load("r438_radar")
build_page = r433.build_page
insert_before_main_end = r433.insert_before_main_end
tbl = r433.tbl
TEMPLATE = r433.TEMPLATE
LINE_LINE = r433.LINE_LINE
ITEMS = r438.ITEMS
score_table = r438.score_table
chart_block = r438.chart_block
reading_guide = r438.reading_guide


def _nsub(i):
    try:
        return float(i["nsub"]) if i["nsub"] else None
    except ValueError:
        return None


SMALL = [i for i in ITEMS if _nsub(i) in (1.0, 2.0)]
CHARTED = sorted([i for i in SMALL if i["anaba"] is not None],
                 key=lambda x: (-x["anaba"], float(x["b"] or 99)))
UNRATED = [i for i in SMALL if i["anaba"] is None and any(a is not None for a in i["axes"])]
UNIS = sorted({i["uni"] for i in SMALL})


def main():
    slug = "shokyouka-anaba"
    out = PUBLIC / "specialty" / slug / "index.html"
    out.unlink(missing_ok=True)  # r442: 表示構成の作り替えに合わせ、常時再生成する
    if True:
        charts = "".join(chart_block(i) for i in CHARTED[:3])
        page = dict(
            slug=slug,
            title="少科目（1〜2科目）で受けられる入試方式一覧｜黒田塾",
            desc="受験科目が1〜2科目に絞られた大学入試の方式を、大学が公表した入試結果（実質倍率・合格最低点・志願者数）と五角形指標で横断比較します。科目数が少ない方式の探し方と注意点もまとめました。",
            h1="少科目（1〜2科目）で受けられる方式を、公表データで比べる",
            phrase="少科目 1科目 2科目 大学入試 方式",
            kw="少科目 入試, 1科目 入試 大学, 2科目型 大学受験, 科目が少ない 大学入試 穴場",
            definition="少科目の方式とは、受験に必要な科目数が1〜2科目に絞られた大学入試の方式のことです。",
            intro=("科目数を絞れる方式は、併願の負担を下げるうえで大きな武器になります。ただし「科目が少ない＝簡単」ではありません。"
                   "科目が少ない分、1科目ごとの完成度で差がつきます。このページでは、データセットに科目数が記録されている方式のうち、"
                   "科目数が1〜2のものを横断して集め、大学が公表した入試結果の数値（実質倍率・合格最低点率・志願者数）と、"
                   "5軸で採点する「穴場の五角形指標」とあわせて示します。科目数が公表資料で確認できていない方式は入れていません。"),
            summary=[
                f"科目数1〜2の方式は、データセットに{len(SMALL)}件（{len(UNIS)}大学）ある",
                f"うち五角形と穴場度が付いた方式は{len(CHARTED)}件。軸が2つ以下で総合を付けていない方式は{len(UNRATED)}件",
                "科目が少ない方式ほど、倍率や最低点率は方式ごとに差が大きい。数値を見て選ぶことが前提になる",
            ],
            rows=[
                ["対象の方式", f"科目数1〜2の方式 {len(SMALL)}件（{len(UNIS)}大学）", "データセット（大学公表の入試結果・公式要項）"],
                ["示す数値", "実質倍率・合格最低点率・志願者数・五角形の穴場度", "算出値は「算出」と明示"],
                ["入れていないもの", "科目数が公表資料で確認できていない方式", "推測で科目数を書かないため"],
            ],
            secs=[
                ("少科目の方式の一覧（五角形つき）",
                 charts
                 + reading_guide()
                 + score_table(CHARTED, "少科目（1〜2科目）の方式の五角形指標（大学公表データから算出）")
                 + "<p>採点方法は<a href=\"/specialty/anaba-shihyo/\">穴場の五角形指標の決め方</a>で全て公開しています。"
                 "穴場度は合格のしやすさの保証ではありません。</p>"),
                ("五角形が付かない少科目の方式",
                 "<p>次の方式は科目数が1〜2であることは確認できていますが、公表数値が2軸以下にとどまるため、総合の穴場度は付けていません。数値そのものは各大学のページにあります。</p>"
                 + score_table(UNRATED, "少科目だが軸がそろわない方式（数値のみ）")),
                ("少科目の方式を選ぶときの注意点",
                 "<p>1つ目は、科目が少ない方式は受験者が絞られる分、1科目の失点がそのまま合否に響くことです。対策の総量は減っても、残した科目の完成度はむしろ高く求められます。</p>"
                 "<p>2つ目は、出願資格で絞る方式（英語資格・評定平均など）が混ざっていることです。資格を持つ人同士の競争になるため、倍率の低さだけで判断しないでください。</p>"
                 "<p>3つ目は、第一志望の方式変更や共通テスト利用に備える科目まで切り捨てないことです。少科目の併願先は、第一志望の対策と重なる科目構成のものを選ぶと、直前期の負担が増えません。</p>"),
                ("科目の絞り方から志望校を組み立てる",
                 "<p>どの科目を残し、どの科目を捨てるかは、第一志望の方式を軸に逆算して決めます。黒田塾では、方式ごとの科目構成と現在の得点状況を見ながら、併願の組み立てまで一緒に設計します。</p>"
                 + LINE_LINE),
            ],
            rel=[
                ("/specialty/anaba-shihyo/", "穴場の五角形指標の決め方"),
                ("/specialty/daigaku-map/", "大学入試総合マップ"),
                ("/specialty/sokei-kamoku/", "早慶で受けなくてよい教科"),
                ("/specialty/nitto-sankin-hoshiki/", "日東駒専・産近甲龍の方式比較（数学なし・2教科型）"),
                ("/specialty/march-kobun/", "MARCHで古文がいらない方式"),
                ("/specialty/kankandoritsu-kobun/", "関関同立で古文がいらない方式"),
            ],
            faq=[
                ("科目が少ない方式は、やはり受かりやすいのですか？",
                 "一概には言えません。科目が少ない分、受験者はその科目に集中して仕上げてくるため、1科目あたりの水準は高くなりがちです。このページでは、倍率と合格最低点率の実数を並べているので、「科目数」と「数値」の両方を見て判断してください。"),
                ("1科目だけで受けられる方式はありますか？",
                 "データセットで科目数1と記録されている方式は、このページの一覧に含めています。ただし英語資格などの出願資格を前提にする方式もあり、誰でも受けられるわけではありません。方式ごとの条件は各大学のページと公式要項で確認してください。"),
                ("少科目の方式だけで併願を組んでも大丈夫ですか？",
                 "第一志望の対策と重なる科目構成なら組み立てられますが、絞りすぎると第一志望の方式変更や共通テスト利用に対応できなくなります。残す科目は第一志望から逆算して決めるのが安全です。"),
            ],
        )
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(build_page(page, TEMPLATE.read_text(encoding="utf-8")), encoding="utf-8")
        print("built:", slug, f"small={len(SMALL)} charted={len(CHARTED)} unrated={len(UNRATED)}")

    link = ('<h2>科目数で探す：少科目（1〜2科目）の方式</h2>'
            "<p>受験科目が1〜2科目に絞られた方式を、大学公表の入試結果と五角形指標で横断比較した"
            '<a href="/specialty/shokyouka-anaba/">少科目で受けられる方式の一覧</a>を作りました。</p>')
    insert_before_main_end("specialty/daigaku-map/index.html", "r441-shokyouka-link",
                           f'<!-- r441-shokyouka-link --><section id="r441-shokyouka-link">{link}</section>')


if __name__ == "__main__":
    main()
