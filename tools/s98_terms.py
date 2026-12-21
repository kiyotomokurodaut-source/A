#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第98弾: 受験用語辞典 /terms/（72語）のハブ化・拡充。

各用語ページに「誰が使うか／混同しやすい語／関連する入試制度／該当する大学の例」の節を追加し、
用語同士・大学ページ・/juku/ などへの導線を強める。データは terms_r75_data_*.json と
公開データ /data/*/data.json（既存の検証済みの記載がある大学だけを例に挙げる）から作る。
"""
from __future__ import annotations

import argparse
import glob
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
MARK = "<!-- s98:term-hub -->"

CLUSTER_PAGES = {
    "suisen": [("/specialty/suisen/", "推薦・総合型選抜の対策"), ("/specialty/sogogata/", "総合型選抜の対策"),
               ("/study-guides/kounai-senko/", "校内選考の進め方")],
    "hyotei": [("/study-guides/hyotei-heikin/", "評定平均の上げ方"), ("/specialty/suisen/", "推薦・総合型選抜の対策")],
    "senko": [("/study-guides/mensetsu-taisaku/", "面接対策"), ("/specialty/suisen/", "推薦・総合型選抜の対策")],
    "futoko": [("/futoko/", "不登校の子のオンライン塾"), ("/hattatsu/", "発達特性の学習支援"),
               ("/specialty/tsushin-kou/", "通信制高校からの大学受験")],
    "ippan": [("/university-exam/", "大学受験の全体像"), ("/kyotsu/", "共通テストの科目別対策"),
              ("/data/kyotsu-test-2027/", "共通テスト令和9年度の配点・時間データ")],
    "juku": [("/online-tutoring/", "オンライン個別指導"), ("/study-coaching/", "学習管理・コーチング"),
             ("/pricing/", "料金・プラン")],
}
WHO = {
    "suisen": "高校の進路指導担当・大学の入試担当・塾の進路指導者が、出願書類や校内選考の説明で使います。生徒・保護者が募集要項を読むときにも出てきます。",
    "hyotei": "高校の先生が調査書や評定を説明するとき、大学の出願条件、塾の進路相談で使われます。",
    "senko": "大学の入試要項、高校の面接・小論文指導、塾の対策面談で使われます。",
    "futoko": "高校・教育支援センター・通信制高校・塾の相談で使われます。",
    "ippan": "大学の学生募集要項、高校の進路指導、塾の受験相談で使われます。",
    "juku": "塾・家庭教師との相談や、保護者・担任の先生との会話で使われます。",
}


def load_terms():
    terms = []
    for f in sorted(glob.glob(str(ROOT / "tools" / "terms_r75_data_*.json"))):
        d = json.loads(Path(f).read_text(encoding="utf-8"))
        terms.extend(d["terms"] if isinstance(d, dict) else d)
    return terms


def data_titles():
    out = {}
    for p in sorted((PUBLIC / "data").glob("*/data.json")):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        t = d.get("title") or (d.get("dataset") or {}).get("name") or d.get("name") or p.parent.name
        out[p.parent.name] = (t, p.read_text(encoding="utf-8"))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    terms = load_terms()
    by_cluster = {}
    for t in terms:
        by_cluster.setdefault(t["cluster"], []).append(t)
    dtitles = data_titles()
    changed = []
    for t in terms:
        p = PUBLIC / "terms" / t["slug"] / "index.html"
        if not p.is_file():
            continue
        raw = p.read_text(encoding="utf-8")
        if MARK in raw:
            continue
        term = t["term"]
        cl = t["cluster"]
        sibs = [x for x in by_cluster[cl] if x["slug"] != t["slug"]][:5]
        sib_links = "、".join(f'<a href="/terms/{x["slug"]}/">{html.escape(x["term"])}</a>' for x in sibs)
        pages = "・".join(f'<a href="{u}">{html.escape(n)}</a>' for u, n in CLUSTER_PAGES.get(cl, []))
        # 該当する大学の例: 公開データの記載から拾う（言及がない場合は例を出さない）
        hits = []
        key = term.replace("入試", "") if len(term) > 3 else term
        for slug, (title, txt) in dtitles.items():
            if term in txt or (len(key) >= 2 and key in txt):
                hits.append((slug, title))
        if hits:
            univ = "、".join(
                f'<a href="/data/{s}/">{html.escape(n.split("令和")[0].strip()[:24])}</a>' for s, n in hits[:4]
            )
            univ_line = (
                f"<strong>該当する大学の例：</strong>{univ}。"
                f'いずれも公式要項をもとにした<a href="/data/">公開データ</a>で「{html.escape(term)}」の記載を確認できます。'
            )
        else:
            univ_line = (
                f'<strong>該当する大学の例：</strong>特定の大学に限らず使われる用語です。'
                f'大学別の方式は<a href="/data/">公開データ</a>と<a href="/specialty/">大学・学部別の対策ページ</a>で確認できます。'
            )
        block = (
            f'{MARK}<section class="s98-term-hub" id="s98-term-hub">'
            f"<h2>「{html.escape(term)}」は誰が使う語？混同しやすい語と関連制度</h2>"
            f"<p><strong>誰が使うか：</strong>{html.escape(WHO.get(cl, WHO['ippan']))}</p>"
            f"<p><strong>混同しやすい語：</strong>{sib_links} は近い場面で使われる語です。"
            f'違いは<a href="/terms/">受験用語辞典</a>の各ページで確認してください。</p>'
            f"<p><strong>関連する入試制度：</strong>{pages}。</p>"
            f"<p>{univ_line}</p>"
            '</section>'
        )
        m = re.search(r'<h2[^>]*>関連用語（', raw)
        if m:
            new = raw[:m.start()] + block + raw[m.start():]
        else:
            i = raw.find("</main>")
            new = raw[:i] + block + raw[i:] if i > 0 else raw
        changed.append(t["slug"])
        if not args.check:
            p.write_text(new, encoding="utf-8")

        # ハブ /terms/ から各用語へのリンクは既存の一覧にある。
        # /juku/ と /specialty/ から辞典への導線を1本ずつ追加
    if not args.check:
        for hub in ("/juku/", "/specialty/"):
            hp = PUBLIC / hub.strip("/") / "index.html"
            if not hp.is_file():
                continue
            r = hp.read_text(encoding="utf-8")
            if "<!-- s98:terms-link -->" in r:
                continue
            blk = ('<!-- s98:terms-link --><p class="s98-terms-link">受験の制度や用語の意味は、'
                   '<a href="/terms/">受験用語辞典（72語）</a>で確認できます。'
                   '<a href="/terms/heigan/">併願</a>・<a href="/terms/gakko-suisen-gata/">学校推薦型選抜</a>・'
                   '<a href="/terms/sogogata-senbatsu/">総合型選抜</a>など。</p>')
            i = r.find("</main>")
            if i > 0:
                hp.write_text(r[:i] + blk + r[i:], encoding="utf-8")
    print(f"s98_terms: changed {len(changed)} terms")
    if args.check and changed:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
