#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r439: 穴場度（五角形）の再採点と適用拡大。冪等（既存の r438/r439 節は除去して再生成）。

r438 で導入した穴場度（定義の正本は /specialty/anaba-shihyo/）を、
r439 で拡充したデータセット（72行→155行）で再採点する。
- 阪大外国語・京大医学科に志願者/合格者、京大人健・阪大外国語に科目数を追加
- 早慶の方式別データを取り込み、sokei-kamoku の「付けていない」注記を実節に差し替え
- 新規に14大学ページへ五角形節を追加し、既存14ページ＋関連ページを再生成
- 総合型・推薦への軸追加は見送り（判断理由を sogogata-anaba の節に明記）

    python3 tools/r439_radar.py
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

spec = importlib.util.spec_from_file_location("r438_radar", ROOT / "tools" / "r438_radar.py")
r438 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r438)

ITEMS = r438.ITEMS
CHARTED = r438.CHARTED
build_page = r438.build_page
insert_before_main_end = r438.insert_before_main_end
tbl = r438.tbl
TEMPLATE = r438.TEMPLATE
score_table = r438.score_table
chart_block = r438.chart_block
reading_guide = r438.reading_guide
AXES = r438.AXES

SEC_RE = re.compile(r"<!-- r43[89]-[a-z0-9-]+ --><section id=\"r43[89]-[a-z0-9-]+\">.*?</section>", re.S)


def strip_sections(rel):
    p = PUBLIC / rel
    html = p.read_text(encoding="utf-8")
    new = SEC_RE.sub("", html)
    if new != html:
        p.write_text(new, encoding="utf-8")
        print("stripped:", rel)


def uni_section(items, caption):
    charted = [i for i in items if i["anaba"] is not None]
    body = score_table(items, caption)
    charts = "".join(chart_block(i) for i in sorted(charted, key=lambda x: -x["anaba"])[:2])
    note = ('<p>採点方法は<a href="/specialty/anaba-shihyo/">穴場度の決め方</a>で全て公開しています。'
            '穴場度は合格のしやすさの保証ではありません。</p>')
    return f"<h2>穴場度で見る方式の数値（五角形）</h2>{charts}{reading_guide()}{body}{note}"


UNI_PAGES = [
    ("specialty/todai/index.html", "東京大学", None),
    ("specialty/hitotsubashi/index.html", "一橋大学", None),
    ("specialty/tokyo-kagaku/index.html", "東京科学大学", None),
    ("specialty/kyodai/index.html", "京都大学", None),
    ("specialty/osaka-gaikokugo/index.html", "大阪大学", lambda i: i["fac"] == "外国語学部"),
    ("specialty/gakushuin/index.html", "学習院大学", None),
    ("specialty/chuo/index.html", "中央大学", lambda i: i["fac"] == "法学部"),
    ("specialty/chuo-bungaku/index.html", "中央大学", lambda i: i["fac"] == "文学部"),
    ("specialty/hosei/index.html", "法政大学", lambda i: i["fac"] != "経済学部"),
    ("specialty/hosei-keizai/index.html", "法政大学", lambda i: i["fac"] == "経済学部"),
    ("specialty/aoyama-gakuin/index.html", "青山学院大学", None),
    ("specialty/rikkyo/index.html", "立教大学", None),
    ("specialty/doshisha/index.html", "同志社大学", None),
    ("specialty/meiji/index.html", "明治大学", None),
    ("specialty/kwansei-gakuin/index.html", "関西学院大学", None),
    ("specialty/ritsumeikan/index.html", "立命館大学", None),
    ("specialty/kansai/index.html", "関西大学", None),
    ("specialty/waseda/index.html", "早稲田大学", None),
    ("specialty/keio/index.html", "慶應義塾大学", None),
    ("specialty/toyo/index.html", "東洋大学", None),
    ("specialty/nihon/index.html", "日本大学", None),
    ("specialty/senshu/index.html", "専修大学", None),
    ("specialty/kyoto-sangyo/index.html", "京都産業大学", None),
    ("specialty/ryukoku/index.html", "龍谷大学", None),
    ("specialty/kindai/index.html", "近畿大学", None),
    ("specialty/seikei/index.html", "成蹊大学", None),
    ("specialty/seijo/index.html", "成城大学", None),
    ("specialty/meiji-gakuin/index.html", "明治学院大学", None),
    ("specialty/dokkyo/index.html", "獨協大学", None),
    ("specialty/kokugakuin/index.html", "國學院大学", None),
    ("specialty/musashi/index.html", "武蔵大学", None),
    ("specialty/nagoya/index.html", "名古屋大学", None),
    ("specialty/konan/index.html", "甲南大学", None),
    ("specialty/sophia/index.html", "上智大学", None),
    ("specialty/tokyo-rika/index.html", "東京理科大学", None),
]


def wire_uni_pages():
    for rel, uni, f in UNI_PAGES:
        items = [i for i in ITEMS if i["uni"] == uni and any(a is not None for a in i["axes"])]
        if f:
            items = [i for i in items if f(i)]
        if not items:
            print("skip (no items):", rel)
            continue
        strip_sections(rel)
        marker = "r439-" + rel.split("/")[-2] + "-radar"
        sec = uni_section(items, f"{uni}の穴場度（五角形・大学公表データから算出）")
        insert_before_main_end(rel, marker, f'<!-- {marker} --><section id="{marker}">{sec}</section>')


def rebuild_shihyo():
    out = PUBLIC / "specialty" / "anaba-shihyo" / "index.html"
    out.unlink(missing_ok=True)
    d = r438.shihyo_page()
    html = build_page(d, TEMPLATE.read_text(encoding="utf-8"))
    bs = [float(i["b"]) for i in ITEMS if i["b"]]
    aps = [int(i["appl"]) for i in ITEMS if i["appl"]]
    html = html.replace("実質倍率は約1.0〜13倍", f"実質倍率は約{min(bs):.1f}〜{max(bs):.0f}倍")
    rts = [float(i["rate"]) for i in ITEMS if i["rate"] and not i["partial"]]
    html = html.replace("合格最低点率は約49〜77%", f"合格最低点率は約{min(rts):.0f}〜{max(rts):.0f}%")
    html = html.replace("志願者数は1〜4,423人", f"志願者数は{min(aps)}〜{max(aps):,}人")
    out.write_text(html, encoding="utf-8")
    print("rebuilt: anaba-shihyo")


def wire_kyutei():
    rel = "specialty/kyutei-bunkei-anaba/index.html"
    strip_sections(rel)
    items = [i for i in ITEMS if i["uni"] in ("京都大学", "大阪大学")]
    sec = ('<h2>穴場度で見る：京大人間健康科学科・京大医学科・阪大外国語学部（五角形）</h2>'
           + "".join(chart_block(i) for i in items if i["anaba"] is not None)
           + reading_guide()
           + "<p>人間健康科学科は、最低点と受験者層の軸が高い一方、科目負担（二次は4教科5科目）と倍率の軸が低く、"
           "「水準は低いが負担は重い」という形が五角形に出ています。</p>"
           + score_table(items, "国立の穴場度（五角形・大学公表データから算出）")
           + '<p>北海道大学・東北大学・名古屋大学法学部は科目数だけが確認できているため、総合は付けていません。'
           '採点方法は<a href="/specialty/anaba-shihyo/">穴場度の決め方</a>で公開しています。</p>')
    insert_before_main_end(rel, "r439-kyutei-radar",
                           f'<!-- r439-kyutei-radar --><section id="r439-kyutei-radar">{sec}</section>')


def wire_map():
    rel = "specialty/daigaku-map/index.html"
    strip_sections(rel)
    picks = []
    for key in ["京都大学 医学部 人間健康科学科", "大阪大学 外国語学部",
                "龍谷大学 文学部 真宗学科", "慶應義塾大学 経済学部 一般選抜 A方式"]:
        for i in CHARTED:
            if i["name"].startswith(key):
                picks.append(i)
                break
    sec = ('<h2>穴場度のピックアップ</h2>'
           + "".join(chart_block(i) for i in picks)
           + reading_guide()
           + '<p>穴場度の付け方と全対象の一覧は<a href="/specialty/anaba-shihyo/">穴場度の決め方</a>にまとめています。</p>')
    insert_before_main_end(rel, "r439-map-radar",
                           f'<!-- r439-map-radar --><section id="r439-map-radar">{sec}</section>')


def wire_sogogata():
    rel = "specialty/sogogata-anaba/index.html"
    strip_sections(rel)
    sec = ('<h2>穴場度について（総合型・推薦の扱い）</h2>'
           "<p>このサイトの<a href=\"/specialty/anaba-shihyo/\">穴場度</a>は、公表データが3軸以上そろう方式にだけ付けます。"
           "総合型・推薦は公表数値が倍率と志願者数に限られる方式が多く、このページの実例も軸が2つ以下のため、五角形と穴場度は付けていません。"
           "付けない理由の詳細は<a href=\"/specialty/anaba-shihyo/\">穴場度の決め方</a>にまとめています。倍率の数値そのものは上の表のとおりです。</p>")
    insert_before_main_end(rel, "r439-sogogata-radar",
                           f'<!-- r439-sogogata-radar --><section id="r439-sogogata-radar">{sec}</section>')


def wire_sokei():
    rel = "specialty/sokei-kamoku/index.html"
    strip_sections(rel)
    items = [i for i in ITEMS if i["uni"] in ("早稲田大学", "慶應義塾大学")
             and any(a is not None for a in i["axes"])]
    top = sorted([i for i in items if i["anaba"] is not None], key=lambda x: -x["anaba"])[:2]
    sec = ('<h2>穴場度で見る早慶の方式（五角形）</h2>'
           + "".join(chart_block(i) for i in top)
           + reading_guide()
           + score_table(items, "早慶の穴場度（五角形・大学公表データから算出、2026年度）")
           + "<ul>"
           "<li>慶應の合格最低点は正規合格者の最低総合点、早稲田は補欠合格者を含む定義で、両大学で定義が異なります</li>"
           "<li>早稲田の共通テスト利用入試（単独型）の合格最低点は非公開のため、率は出していません</li>"
           "<li>慶應の総合政策・環境情報は、満点が確認できないため倍率・科目数・志願者数の3軸で採点しています</li>"
           "</ul>"
           + '<p>採点方法は<a href="/specialty/anaba-shihyo/">穴場度の決め方</a>で公開しています。'
           "穴場度は合格のしやすさの保証ではありません。</p>")
    insert_before_main_end(rel, "r439-sokei-radar",
                           f'<!-- r439-sokei-radar --><section id="r439-sokei-radar">{sec}</section>')


def main():
    rebuild_shihyo()
    wire_uni_pages()
    wire_kyutei()
    wire_map()
    wire_sogogata()
    wire_sokei()
    print(f"items={len(ITEMS)} charted={len(r438.CHARTED)} unrated={len(r438.UNRATED)} noaxis={len(r438.NOAXIS)}")


if __name__ == "__main__":
    main()
