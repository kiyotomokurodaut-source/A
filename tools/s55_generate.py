#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第55弾: C13 科目別ピラー `/subject/` と前半10本（計11本）。

    python3 tools/s55_generate.py            # 生成＋導線
    python3 tools/s55_generate.py --check    # 生成せず、仕様だけ確認

作るページ:
    /subject/（ピラー）と sansu・math-1a・math-2b・math-3c・eigo-choubun・
    eisakubun・listening・gendaibun・kobun・kanbun

導線:
    * /site-map/ に「科目別の学習法」の節
    * /study-guides/ に科目別ページへの案内（カードは増やさない）
    * 既存の科目別ガイド22ページから文脈リンク（被リンクを確保）

何度実行しても同じ結果になる（マーカー間を差し替える）。ローカル完結（pushしない）。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import s49_common as S49  # noqa: E402
import s55_common as S55  # noqa: E402
import s55_pages_a as A  # noqa: E402
import s55_pages_b as B  # noqa: E402
import s55_pages_c as C  # noqa: E402
import s55_pages_d as D  # noqa: E402
import s55_pages_e as E  # noqa: E402
import s55_pages_f as F  # noqa: E402

PILLARS = [A.SUBJECT_PILLAR_SPEC]
PAGES = [A.SANS, A.MATH_1A, A.MATH_2B, B.MATH_3C, B.EIGO_CHOUBUN,
         B.EISAKUBUN, B.LISTENING, C.GENDAIBUN, C.KOBUN, C.KANBUN,
         # 第56弾: C13 後半10科目
         D.NIHONSHI, D.SEKAISHI, D.CHIRI, E.SEIKEI, E.RINRI, E.BUTSURI,
         F.KAGAKU, F.JOHO1, F.SHOURONBUN, F.MENSETSU]

MAP_START = "<!-- s55:subject-site-map:start -->"
MAP_END = "<!-- s55:subject-site-map:end -->"


def site_map_section() -> str:
    rows = "".join(f'<li><a href="{u}">{label}</a></li>' for u, label in S55.SUBJECT_CHILDREN)
    old = "".join(f'<li><a href="{u}">{label}</a></li>'
                  for u, label in S55.SUBJECT_EXISTING[:6])
    return (MAP_START
            + "<section><h2>科目別の学習法（単元の優先順・時間配分・復習）</h2><ul>"
            '<li><a href="/subject/">科目別の勉強法（ピラー）</a></li>'
            + rows + old
            + "</ul></section>" + MAP_END)


def wire_site_map() -> list[str]:
    p = PUBLIC / "site-map" / "index.html"
    raw = p.read_text(encoding="utf-8")
    block = site_map_section()
    if MAP_START in raw:
        head, rest = raw.split(MAP_START, 1)
        _, tail = rest.split(MAP_END, 1)
        raw = head + block + tail
    else:
        anchor = "<!-- s54:plan-site-map:end -->"
        if anchor not in raw:
            raise SystemExit("site-map: s54 marker not found")
        raw = raw.replace(anchor, anchor + block, 1)
    p.write_text(raw, encoding="utf-8")
    return ["site-map: 科目別の学習法の節を追加"]


def wire_guides_index() -> list[str]:
    p = PUBLIC / "study-guides" / "index.html"
    raw = p.read_text(encoding="utf-8")
    if "s55:guides-note:start" in raw:
        return []
    anchor = "<!-- s55:subject-note-anchor -->"
    if anchor in raw:
        return []
    # 既存の s54 案内の直後（無ければ s49 の案内の直後）に置く
    for base in ("<!-- s54:guides-note:end -->", "<!-- s49:guides-note:end -->"):
        if base in raw:
            raw = raw.replace(base, base + S55.guides_note(), 1)
            p.write_text(raw, encoding="utf-8")
            return ["study-guides: 科目別ページへの案内を追加"]
    raise SystemExit("study-guides: note anchor not found")


# 既存ページ → 新ページ（文脈リンク）
XLINKS = {
    "/study-guides/kyotsu-math-1a/": (
        "<p>単元の優先順と、2次関数・確率・図形の性質の固める順は"
        '<a href="/subject/math-1a/">数学Ⅰ・Aの単元の優先順</a>に'
        "まとめています。</p>"),
    "/study-guides/kyotsu-math-2bc/": (
        "<p>数列・ベクトル・微積の演習順と、東大文系50年200題の"
        "分野別の出題数は"
        '<a href="/subject/math-2b/">数学Ⅱ・B・Cの演習順</a>で扱っています。</p>'),
    "/study-guides/math-kakuritsu/": (
        "<p>確率を含めた単元の優先順と、1問あたりの時間は"
        '<a href="/subject/math-1a/">数学Ⅰ・Aの単元の優先順</a>にあります。</p>'),
    "/study-guides/math-vector/": (
        "<p>ベクトルをどの順に演習するかは"
        '<a href="/subject/math-2b/">数学Ⅱ・B・Cの演習順</a>で'
        "扱っています。</p>"),
    "/study-guides/math-suretsu/": (
        "<p>数列とベクトル・微積をどの順に積むかは"
        '<a href="/subject/math-2b/">数学Ⅱ・B・Cの演習順</a>に'
        "まとめています。</p>"),
    "/study-guides/math-bisekibun/": (
        "<p>微分・積分の計算を固めてから入試標準題へ移る順序は"
        '<a href="/subject/math-3c/">数学Ⅲ・Cの計算練習の順序</a>で'
        "扱っています。</p>"),
    "/study-guides/math-kijutsu-tensaku/": (
        "<p>答案を書く前の、1題あたりの時間と方針の立て方は"
        '<a href="/subject/math-3c/">数学Ⅲ・Cの入試標準題へのつなぎ方</a>に'
        "あります。</p>"),
    "/study-guides/math-self-solve/": (
        "<p>単元ごとの戻り先と、1問あたりの時間は"
        '<a href="/subject/math-1a/">数学Ⅰ・Aの単元の優先順</a>に'
        "まとめています。</p>"),
    "/study-guides/eitango-teichaku/": (
        "<p>語彙を長文の練習と分けて置く週の組み方は"
        '<a href="/subject/eigo-choubun/">英語長文の読み進め方</a>で'
        "扱っています。</p>"),
    "/study-guides/english-reading-diagnosis/": (
        "<p>精読から速読へ移る順序と、1本の長文を3回使う復習は"
        '<a href="/subject/eigo-choubun/">英語長文の読み進め方</a>に'
        "まとめています。</p>"),
    "/study-guides/kyotsu-english-time/": (
        "<p>精読・設問・再読の順序と、1本の長文の使い方は"
        '<a href="/subject/eigo-choubun/">英語長文の読み進め方</a>で'
        "扱っています。</p>"),
    "/study-guides/kyotsu-listening/": (
        "<p>先読みの手順と、1素材を3日で回す復習は"
        '<a href="/subject/listening/">英語リスニングの先読みと復習</a>に'
        "まとめています。</p>"),
    "/study-guides/eigo-kijutsu-tensaku/": (
        "<p>和文英訳と自由英作文の型、減点される7項目は"
        '<a href="/subject/eisakubun/">英作文の型と減点の直し方</a>に'
        "まとめています。</p>"),
    "/study-guides/gendaibun-yomikata/": (
        "<p>設問を先に読む読み順と、記述の根拠の取り方は"
        '<a href="/subject/gendaibun/">現代文の読み順と根拠取り</a>で'
        "扱っています。</p>"),
    "/study-guides/kijutsu-kakenai/": (
        "<p>記述で要素を3つに分ける手順と、字数の配分は"
        '<a href="/subject/gendaibun/">現代文の読み順と根拠取り</a>に'
        "まとめています。</p>"),
    "/study-guides/kobun-tango-bunpo/": (
        "<p>助動詞・敬語・主語補いをどの順に覚えるかは"
        '<a href="/subject/kobun/">古文の助動詞・敬語の順序</a>で'
        "扱っています。</p>"),
    "/study-guides/kanbun-kuho/": (
        "<p>返り点・再読文字・句法の覚える順番は"
        '<a href="/subject/kanbun/">漢文の句法の習得順</a>に'
        "まとめています。</p>"),
    "/study-guides/kyotsu-kokugo/": (
        "<p>現代文・古文・漢文それぞれの1問あたりの時間と読み順は"
        '<a href="/subject/gendaibun/">現代文</a>・'
        '<a href="/subject/kobun/">古文</a>・'
        '<a href="/subject/kanbun/">漢文</a>の科目ページに'
        "まとめています。</p>"),
    "/chugaku-juken/sansu-nigate/": (
        "<p>単元の優先順と、1問あたりの時間は"
        '<a href="/subject/sansu/">中学受験の算数の単元の優先順</a>に'
        "まとめています。</p>"),
    "/chugaku-juken/kakomon/": (
        "<p>単元の優先順と、テスト中の時間配分は"
        '<a href="/subject/sansu/">中学受験の算数の単元の優先順</a>で'
        "扱っています。</p>"),
    "/chugaku-juken/": (
        "<p>算数の単元の優先順と1問あたりの時間は"
        '<a href="/subject/sansu/">中学受験の算数の勉強法</a>に'
        "まとめています。</p>"),
    "/study-guides/kyotsu-2027-yoso/": (
        "<p>科目をまたいだ優先順位と、週の時間配分は"
        '<a href="/subject/">科目別の勉強法</a>で扱っています。</p>'),
    "/study-guides/todai-bunkei-math-strategy/": (
        "<p>出題分野の内訳と、単元の演習順は"
        '<a href="/subject/math-2b/">数学Ⅱ・B・Cの演習順</a>に'
        "まとめています。</p>"),
    "/study-guides/todai-english-time-allocation/": (
        "<p>長文を精読から速読へ移す順序は"
        '<a href="/subject/eigo-choubun/">英語長文の読み進め方</a>で'
        "扱っています。</p>"),
    "/study-guides/todai-english-writing/": (
        "<p>和文英訳と自由英作文の型、減点の直し方は"
        '<a href="/subject/eisakubun/">英作文の型と減点の直し方</a>に'
        "あります。</p>"),
    "/study-guides/todai-listening/": (
        "<p>先読みと復習の順序は"
        '<a href="/subject/listening/">英語リスニングの先読みと復習</a>に'
        "まとめています。</p>"),
    "/daigaku-juken/tensaku/": (
        "<p>添削に出す答案の選び方と、科目ごとの1問の時間は"
        '<a href="/subject/">科目別の勉強法</a>で扱っています。</p>'),
}


def wire_xlinks() -> list[str]:
    notes = []
    for url, block in XLINKS.items():
        p = PUBLIC / url.strip("/") / "index.html"
        if not p.is_file():
            raise SystemExit(f"{url}: page not found")
        raw = p.read_text(encoding="utf-8")
        if "s55:xlink" in raw:
            continue
        anchor = next((a for a in ('<section id="faq">',
                                   "<h2>よくある質問</h2>",
                                   '<!-- r31:hub-guides:start -->',
                                   '<!-- r31:related-guides:start -->',
                                   'id="r13-related"') if a in raw), None)
        if anchor is None:
            raise SystemExit(f"{url}: anchor not found")
        raw = raw.replace(anchor, f"<!-- s55:xlink -->{block}" + anchor, 1)
        p.write_text(raw, encoding="utf-8")
        notes.append(f"xlink: {url}")
    return notes


def _norm_spec(spec: dict) -> dict:
    """`sections` を1本のHTML文字列にそろえる。"""
    if isinstance(spec.get("sections"), (tuple, list)):
        spec["sections"] = "".join(spec["sections"])
    spec.setdefault("faq_heading", f"{spec['crumb']}についてよくある質問")
    return spec


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    for spec in PILLARS + PAGES:
        _norm_spec(spec)
        S49.check_spec(spec)

    if args.check:
        print(f"s55: 仕様 {len(PILLARS) + len(PAGES)}件 OK")
        for spec in PILLARS + PAGES:
            path = PUBLIC / spec["path"].strip("/") / "index.html"
            print(("ある" if path.exists() else "ない"), spec["path"])
        return 0

    report = []
    for spec in PILLARS + PAGES:
        html = S49.render(spec)
        dirpath = PUBLIC / spec["path"].strip("/")
        dirpath.mkdir(parents=True, exist_ok=True)
        (dirpath / "index.html").write_text(html, encoding="utf-8")
        problems = S49.audit(spec, html)
        chars = len(S49.body_text(html))
        links = len(S49.internal_links(html))
        qa = len(spec["qa"])
        report.append((spec["path"], chars, links, problems))
        print(f"{spec['path']:<30} 本文{chars:>5}字 FAQ{qa:>2} リンク{links:>2}本  "
              + ("PASS" if not problems else " / ".join(problems)))

    for note in (wire_site_map() + wire_guides_index() + wire_xlinks()):
        print("配線:", note)

    bad = [r for r in report if r[3]]
    total = sum(r[1] for r in report)
    print(f"s55: {len(report)}ページ生成・本文合計{total:,}字・問題 {len(bad)}件")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
