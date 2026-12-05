#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第65弾: 47都道府県ページの残り37県を、第64弾と同じ構造で地域固有化する。

    python3 tools/s65_pages.py            # 実行（冪等）
    python3 tools/s65_pages.py --check    # 書かずに適用状況だけ確認

第64弾（tools/s64_pages.py）は主要10都道府県
（東京・神奈川・埼玉・千葉・愛知・大阪・京都・兵庫・福岡・北海道）に、
「共通テストと個別試験の組み合わせ」の節を足した。第65弾は残り37県に、
同じ骨格（Answer Island・目次同期・大学の一般選抜の型・併願の組み方・
オンライン個別指導での進め方）を、県ごとに異なる文面で入れる。

書き方の線引き（第64弾と同じ）:
* 大学名・所在地・設置区分は tools/prefecture_data_r24.py の公開情報だけを使う。
* 一般選抜の「型」は設置区分から導く一般的な制度説明にとどめ、
  特定大学の科目・配点・日程は断定しない（募集要項が正本であることを明記）。
* 偏差値・合格者数・合格率・他塾の相場・口コミは書かない。
* 料金（24,000／30,000／54,990／79,990／104,990円・税込・月4セット）と
  オンライン専業（教室なし・住所非表示）の方針は変えない。
* 何度実行しても同じ結果になる（`s65:pref:<slug>` マーカーで冪等）。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

sys.path.insert(0, str(ROOT / "tools"))
import prefecture_data_r24 as PREFDATA  # noqa: E402

# 第64弾で固有化済みの10都道府県（s64:pref マーカーがある）
DONE_IN_S64 = {
    "tokyo", "kanagawa", "saitama-ken", "chiba-ken", "aichi",
    "osaka-fu", "kyoto", "hyogo", "fukuoka", "hokkaido",
}

results: list[str] = []

CSS = (
    "<style>"
    ".s65-note{font-size:13.5px;color:#5a6572;background:#fdf4e7;border-radius:8px;"
    "padding:12px 16px;line-height:1.8;}"
    ".s65-steps{margin:14px 0 0;padding-left:1.4em;}"
    ".s65-steps li{margin:6px 0;line-height:1.85;}"
    ".s65-method{list-style:none;padding:0;margin:16px 0 0;display:grid;gap:10px;}"
    ".s65-method li{background:#f4f7fb;border-left:4px solid #0e2a52;border-radius:6px;"
    "padding:10px 14px;font-size:14px;line-height:1.85;}"
    ".s65-method strong{display:block;color:#0e2a52;margin-bottom:4px;}"
    "</style>"
)

STYLE_BY_KIND = {
    "国立": "共通テスト＋個別試験（前期日程が中心。後期を置く学部もある）",
    "公立": "共通テスト＋個別試験（中期・後期を置く大学もある）",
    "私立": "個別方式と共通テスト利用",
}


def _by_kind(unis, kind):
    return [u[0] for u in unis if u[2] == kind]


def _counts_sentence(name: str, unis) -> str:
    """県内の主な進学先を、設置区分ごとの校数と大学名で書く（データから算出）。"""
    parts: list[str] = []
    for kind in ("国立", "公立", "私立"):
        names = _by_kind(unis, kind)
        if not names:
            continue
        joined = "・".join(names)
        parts.append(f"{kind}{len(names)}校（{joined}）")
    return (
        f"{name}内で志望校になりやすいのは、"
        + "、".join(parts)
        + f"です（公開情報で確認できる範囲）。"
    )


def _advice(kind: str, note: str) -> str:
    """「併願で見る点」は設置区分と大学の性格から導く一般的な確認事項にとどめる。"""
    if "医学部" in note:
        return "医学部は募集人員と受験料が大きい。日程と入学手続の期限を先に一覧にする"
    if any(k in note for k in ("看護", "保健", "医療", "福祉")):
        return "募集人員が少ない分野。併願校を多めに置く"
    if "単科大学" in note:
        return "単科大学は方式が絞られる。過去問で配点を確かめる"
    if kind == "国立":
        return "前期日程を軸に、私立の併願日を重ねる"
    if kind == "公立":
        return "中期・後期の有無を募集要項で確かめる"
    return "共通テスト利用の出願条件（科目・配点）を確かめる"


def _table(name: str, unis) -> str:
    head = "<tr><th>大学</th><th>設置区分</th><th>一般選抜の型（目安）</th>" \
           "<th>併願で見る点</th></tr>"
    rows = ""
    for uname, _place, kind, note in unis:
        style = STYLE_BY_KIND.get(kind, "募集要項で確認")
        rows += (
            f"<tr><td>{uname}</td><td>{kind}</td><td>{style}</td>"
            f"<td>{_advice(kind, note)}</td></tr>"
        )
    return (
        '<div class="table-scroll"><table class="guide-table">'
        f"<caption>{name}で志望校になりやすい大学の、一般選抜の型</caption>"
        '<colgroup><col style="width:28%"/><col style="width:10%"/>'
        '<col style="width:34%"/><col style="width:28%"/></colgroup>'
        f"<thead>{head}</thead><tbody>{rows}</tbody></table></div>"
    )


def _section(slug: str, info: dict) -> str:
    name = info["name"]
    unis = info["unis"]
    island = (
        f"{name}は国公立が中心でも、私立の個別方式と共通テスト利用まで"
        "分けて見ると併願が組みやすくなります。"
    )
    return (
        f"<!-- s65:pref:{slug} -->" + CSS +
        '<section id="s65-shikumi">'
        f"<h2>{name}の大学入試は、共通テストと個別試験をどう組み合わせるか</h2>"
        f'<p class="s58-island">{island}</p>'
        f"<p>{name}で志望校を決めるときは、大学名より先に「どの方式で受けるか」を"
        f"分けます。{_counts_sentence(name, unis)}"
        "国立は共通テストと個別試験（二次）の両方が必要で、前期・後期の日程があります。"
        "公立は共通テストと個別試験が中心で、中期・後期を置く大学もあります。"
        "私立は大学独自の個別方式と、共通テストの結果を使う方式に分かれます。"
        "同じ大学でも学部ごとに配点が違うため、志望学部の募集要項で確認してください。</p>"
        + _table(name, unis) +
        '<p class="s65-note">方式・科目・配点・日程は年度で変わります。'
        "必ず志望学部の最新の募集要項と、大学が公表する過去問で確認してください。"
        "合格を保証するものではありません。</p>"
        "<h3>併願を組むときの順番</h3>"
        '<ol class="s65-steps">'
        "<li>第一志望の方式と日程を確定する。</li>"
        "<li>同じ方式で受けられる併願校を2〜3校置く。</li>"
        "<li>共通テスト利用の出願条件（科目・配点・判定の型）を確認する。</li>"
        "<li>受験料と入学手続の期限を一覧にする。</li>"
        "</ol>"
        "<h3>オンライン個別指導での進め方</h3>"
        '<ul class="s65-method">'
        "<li><strong>答案は撮影して共有する</strong>"
        "ノートと答案を写真で送ってもらい、どこで考え方がずれたかを見ます。"
        "通話が難しい日も、添削は文章で返せます。</li>"
        "<li><strong>週の計画と30分の面談で組み直す</strong>"
        "学校・部活・通学の予定を前提に、次の7日の課題と「終わりの条件」を決めます。"
        "移動がないぶん、その時間を演習と復習に回せます。</li>"
        "<li><strong>過去問は分野別に並べてから通す</strong>"
        "年度別に解く前に、同じ型の問題を横に並べ、繰り返し出ている型から固めます。"
        "詳しい決め方は<a href=\"/study-guides/heiganko-kimekata/\">併願校の決め方</a>と"
        "<a href=\"/study-guides/akabon-kakomon-tsukaikata/\">過去問集の使い方</a>に"
        "まとめました。</li>"
        "</ul>"
        f'<p>{name}から受講する場合も、料金と内容は地域で変わりません。'
        '<a href="/online-tutoring/">オンライン個別指導の進め方</a>と'
        '<a href="/pricing/">料金</a>、'
        '<a href="/contact/">30分の無料相談の入口</a>から確認できます。</p>'
        "</section>"
    )


TOC_ANCHOR = '<li><a href="#pricing-note">料金</a></li>'
TOC_ITEM = '<li><a href="#s65-shikumi">入試の組み合わせ</a></li>'
SECTION_ANCHOR = '<section id="flow">'

# 第64弾で「フォーム」の実体が変わった（自動送信するフォームは無い）のに、
# facts.json・llms-full.txt・全ページのJSON-LDだけが「Webフォーム・メール」の
# ままだった。実体（LINE・相談文・電話）に揃える。
ENTITY_OLD = "オンライン相談の受付（Webフォーム・メール・LINE）。"
ENTITY_NEW = "オンライン相談の受付（LINE・相談文・電話）。"


def apply_page(slug: str, info: dict, check: bool) -> None:
    path = PUBLIC / "specialty" / slug / "index.html"
    html = path.read_text(encoding="utf-8")
    marker = f"<!-- s65:pref:{slug} -->"
    if marker in html:
        results.append(f"skip (already): specialty/{slug}/")
        return
    if SECTION_ANCHOR not in html:
        results.append(f"NO CHANGE: specialty/{slug}/ [no {SECTION_ANCHOR}]")
        return
    if TOC_ANCHOR not in html:
        results.append(f"NO CHANGE: specialty/{slug}/ [no TOC anchor]")
        return

    block = _section(slug, info)
    new = html.replace(SECTION_ANCHOR, block + SECTION_ANCHOR, 1)
    new = new.replace(TOC_ANCHOR, TOC_ITEM + TOC_ANCHOR, 1)

    if check:
        results.append(f"would apply: specialty/{slug}/")
        return
    path.write_text(new, encoding="utf-8")
    results.append(f"applied: specialty/{slug}/")


def fix_entity_contact(check: bool) -> None:
    """JSON-LD の連絡手段を、実際の入口（LINE・相談文・電話）に揃える（冪等）。"""
    changed = 0
    for path in sorted(PUBLIC.rglob("*.html")):
        raw = path.read_text(encoding="utf-8")
        if ENTITY_OLD not in raw:
            continue
        changed += 1
        if not check:
            path.write_text(raw.replace(ENTITY_OLD, ENTITY_NEW), encoding="utf-8")
    verb = "would update" if check else "updated"
    results.append(f"{verb} JSON-LD 連絡手段: {changed} pages")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    targets = [
        (slug, info)
        for slug, info in PREFDATA.PREFECTURES.items()
        if slug not in DONE_IN_S64
    ]
    for slug, info in targets:
        apply_page(slug, info, args.check)

    fix_entity_contact(args.check)

    for r in results:
        print(r)
    applied = len([r for r in results if r.startswith(("applied", "would apply"))])
    skipped = len([r for r in results if r.startswith("skip")])
    bad = len([r for r in results if r.startswith("NO CHANGE")])
    print(f"\n{len(results)} pages, {applied} applied, {skipped} skipped, {bad} warnings")
    return 1 if bad and not args.check else 0


if __name__ == "__main__":
    raise SystemExit(main())
