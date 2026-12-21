#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第98弾: /data/*（30ページ）に schema.org/Dataset JSON-LD と CC BY 4.0 の引用案内を整備。

  * JSON-LD の @graph に Dataset ノード（name / description / creator / license /
    distribution〔実在する data.json・data.csv〕/ temporalCoverage / variableMeasured）を追加・更新
  * 本文に「データのライセンスと引用」（CC BY 4.0 表記＋引用用HTMLスニペット）節を追加

実データ（各ページの data.json）と既存ページの文言だけから作り、数値は捏造しない。冪等。
"""
from __future__ import annotations

import argparse
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"
LICENSE = "https://creativecommons.org/licenses/by/4.0/"
MARK = "<!-- s98:dataset-cite -->"

KEY_LABELS = {
    "schedule": "日程", "date": "試験日", "dateEnd": "試験日",
    "scores": "配点", "scoresAllFaculty": "配点", "facultyScores": "配点",
    "scoresGeneral": "配点", "scoresCommonTest": "配点", "points": "配点",
    "pointsZenki": "配点（前期）", "pointsKoki": "配点（後期）", "totalPoints": "合計点",
    "commonTestPoints": "共通テスト配点", "secondExamPoints": "二次試験配点",
    "commonTestPointsBySubject": "共通テスト科目別配点",
    "secondExamPointsBySubject": "二次試験科目別配点",
    "secondExamTimetable": "二次試験時間割", "firstStageMultipliers": "第一段階選抜",
    "testDate": "試験日程",
    "selectionTypes": "入試方式", "systems": "入試方式", "methods": "入試方式",
    "englishExternalUse": "英語外部試験利用", "englishExternalTest": "英語外部試験",
    "englishExternal": "英語外部試験", "englishCertificates": "英語資格証明書",
    "englishValidity": "英語資格の有効期間", "commonTestEnglish": "共通テスト英語",
    "externalTests": "外部英語試験", "englishBaseline": "英語の基準点",
    "capacity": "募集人員", "quotaByFaculty": "学部別募集人員",
    "fee": "費用", "fees": "費用", "additionalFee": "追加費用",
    "subjects": "試験科目", "timetable": "時間割",
    "grades": "級", "cefr": "CEFR対照",
    "monthlyPlans": "月額プラン", "singleMenus": "単発メニュー",
    "domains": "出題分野", "records": "出題記録",
    "applicationStart": "出願開始", "applicationPeriod": "出願期間",
    "applicationPeriods": "出願期間", "webApplication": "Web出願",
    "fiveFacultyCommonExam": "5学部共通選抜", "commonTest": "共通テスト利用",
    "commonTestTypes": "共通テスト利用型", "kyotsu": "共通テスト利用",
    "kyotsuPoints": "共通テスト配点", "kobetsu": "個別試験",
    "kyodai-2027": "配点", "changes2027": "2027年度変更点",
    "faculties": "学部別", "allFacultyUnified": "全学部統一",
    "published": "公表",
}
META_KEYS = {"title", "asOf", "sources", "source", "notes", "note", "updated",
             "license", "publisher", "url", "dataset", "name", "coverage"}


def temporal(d: dict, slug: str) -> str:
    if isinstance(d.get("coverage"), str) and d["coverage"].strip():
        return d["coverage"].strip()
    if "dataset" in d and isinstance(d["dataset"], dict) and d["dataset"].get("coverage"):
        return str(d["dataset"]["coverage"]).strip()
    m = re.search(r"(\d{4})[〜~\-/](\d{4})", json.dumps(d, ensure_ascii=False))
    if m and slug.endswith("math-50years"):
        return f"{m.group(1)}/{m.group(2)}"
    if "2027" in slug:
        return "2027"
    if slug == "eiken-2026":
        return "2026"
    if slug == "kuroda-pricing":
        return "2026"
    return "2026"


def dataset_name(d: dict) -> str:
    if isinstance(d.get("title"), str):
        return d["title"]
    return d.get("name", "")


def var_measured(d: dict):
    out = []
    for k in d.keys():
        if k in META_KEYS or isinstance(d[k], (str, int, float)):
            continue
        label = KEY_LABELS.get(k, k)
        if label not in out:
            out.append(label)
    return out


def build_dataset_node(slug: str, page_desc: str, page_title: str, d: dict) -> dict:
    url = f"{SITE}/data/{slug}/"
    name = dataset_name(d) or page_title.split("｜")[0]
    dist = [
        {
            "@type": "DataDownload",
            "encodingFormat": "application/json",
            "contentUrl": f"{url}data.json",
        }
    ]
    if (PUBLIC / "data" / slug / "data.csv").exists():
        dist.append(
            {
                "@type": "DataDownload",
                "encodingFormat": "text/csv",
                "contentUrl": f"{url}data.csv",
            }
        )
    return {
        "@type": "Dataset",
        "@id": f"{url}#dataset",
        "name": name,
        "description": page_desc,
        "url": url,
        "creator": {"@id": f"{SITE}/#teacher"},
        "publisher": {"@id": f"{SITE}/#organization"},
        "license": LICENSE,
        "isAccessibleForFree": True,
        "temporalCoverage": temporal(d, slug),
        "variableMeasured": var_measured(d),
        "distribution": dist,
        "isPartOf": {"@id": f"{SITE}/#website"},
    }


def visible_block(slug: str, name: str, page_url: str, page_title: str) -> str:
    title = html.escape(page_title.split("｜")[0])
    snip = (
        f'<blockquote cite="{page_url}">「{title}」（黒田塾、{page_url}）'
        "／CC BY 4.0（https://creativecommons.org/licenses/by/4.0/）</blockquote>"
    )
    return (
        f'{MARK}<section class="s98-dataset-cite" id="s98-dataset-cite">'
        "<h2>データのライセンスと引用</h2>"
        f'<p><strong>{html.escape(name)}</strong>は、黒田塾が公開する無料の一次データです。'
        f'ライセンスは<a href="{LICENSE}" target="_blank" rel="noopener">CC BY 4.0</a>で、'
        "出典（黒田塾とこのページのURL）を示せば、授業・レポート・記事などに引用できます。"
        f'機械可読ファイルは<a href="/data/{slug}/data.json">data.json</a>と'
        f'<a href="/data/{slug}/data.csv">data.csv</a>です。</p>'
        "<p>引用例（そのまま使えます）:</p>"
        f"<p>{snip}</p>"
        "<p>数値は各ページの公式要項・入試問題に基づき、黒田塾が整理したものです。年度や方式は必ず最新の公式発表と照らして確認してください。"
        '詳しい使い方は<a href="/data/">公開データ一覧</a>からたどれます。</p>'
        "</section>"
    )


def process(p: Path) -> bool:
    slug = p.parent.name
    raw = p.read_text(encoding="utf-8")
    dj = PUBLIC / "data" / slug / "data.json"
    if not dj.exists():
        return False
    d = json.loads(dj.read_text(encoding="utf-8"))
    mdesc = re.search(r'<meta content="([^"]*)" name="description"/>', raw) or re.search(
        r'<meta name="description" content="([^"]*)"/>', raw)
    page_desc = html.unescape(mdesc.group(1)) if mdesc else ""
    mtitle = re.search(r"<title>(.*?)</title>", raw, re.S)
    page_title = html.unescape(mtitle.group(1)) if mtitle else ""
    page_url = f"{SITE}/data/{slug}/"
    node = build_dataset_node(slug, page_desc, page_title, d)

    # JSON-LD ブロックを書き換え
    blocks = list(re.finditer(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S))
    done = False
    for b in blocks:
        try:
            data = json.loads(b.group(1))
        except Exception:
            continue
        if not isinstance(data, dict):
            continue
        graph = data.get("@graph")
        if not isinstance(graph, list):
            continue
        idx = next((i for i, n in enumerate(graph)
                    if isinstance(n, dict) and n.get("@type") == "Dataset"), None)
        if idx is not None:
            old = graph[idx]
            merged = dict(old)
            merged.update(node)
            # 既存の属性で上書きしたくない独自フィールドは残す
            graph[idx] = merged
        else:
            graph.append(node)
        new_block = ('<script type="application/ld+json">'
                     + json.dumps(data, ensure_ascii=False, separators=(",", ":"))
                     + "</script>")
        raw = raw[:b.start()] + new_block + raw[b.end():]
        done = True
        break
    if not done:
        return False
    # 本文節
    if MARK not in raw:
        vis = visible_block(slug, dataset_name(d) or page_title.split("｜")[0], page_url, page_title)
        i = raw.find("</main>")
        if i > 0:
            raw = raw[:i] + vis + raw[i:]
    p.write_text(raw, encoding="utf-8")
    return True


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    n = 0
    for p in sorted((PUBLIC / "data").glob("*/index.html")):
        if args.check:
            raw = p.read_text(encoding="utf-8")
            if '"@type":"Dataset"' not in raw or MARK not in raw:
                n += 1
        else:
            if process(p):
                n += 1
    print(f"s98_datasets: processed {n} pages")
    if args.check and n:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
