#!/usr/bin/env python3
"""r416: Search Console の Dataset 構造化データ問題を修正する。冪等。

問題: /data/ 配下38ページの Dataset ノードの isPartOf が
  {"@id":"https://kurodaschool.jp/#website"}（@type: WebSite）を指しており、
  Google の Dataset バリデータが「項目『isPartOf』のオブジェクトタイプが無効」と通知。

対応: Dataset の isPartOf の参照先を、同一 @graph 内にある当該ページ自身の
  WebPage ノード（@type: WebPage = CreativeWork のサブクラス、
  @id: https://kurodaschool.jp/data/<slug>/#webpage）へ変更する。
  - schema.org の Dataset.isPartOf の期待型は CreativeWork。WebPage はその
    サブクラスであり型整合が取れる。データセットはそのページで説明・配布
    されているため意味的にも正しい。
  - WebPage ノード側の isPartOf -> #website は標準的な形であり変更しない。
  - .md ミラーには JSON-LD の isPartOf が含まれないため対象外。
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
OLD = '"isPartOf":{"@id":"https://kurodaschool.jp/#website"}'


def dataset_span(html: str) -> tuple[int, int] | None:
    """Return (start, end) of the Dataset node object text in the JSON-LD."""
    i = html.find('"@type":"Dataset"')
    if i < 0:
        return None
    start = html.rfind('{', 0, i)
    depth = 0
    in_str = False
    esc = False
    for j in range(start, len(html)):
        c = html[j]
        if in_str:
            if esc:
                esc = False
            elif c == '\\':
                esc = True
            elif c == '"':
                in_str = False
            continue
        if c == '"':
            in_str = True
        elif c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                return start, j + 1
    return None


def main() -> int:
    changed = 0
    checked = 0
    for path in sorted(ROOT.glob('data/*/index.html')):
        slug = path.parent.name
        html = path.read_text(encoding='utf-8')
        if '"@type":"Dataset"' not in html:
            continue
        checked += 1
        span = dataset_span(html)
        if span is None:
            print(f'FAIL no dataset span: {path}')
            return 1
        s, e = span
        node_text = html[s:e]
        new_ref = f'"isPartOf":{{"@id":"https://kurodaschool.jp/data/{slug}/#webpage"}}'
        if new_ref in node_text:
            continue  # already fixed (idempotent)
        if OLD not in node_text:
            print(f'FAIL unexpected isPartOf in Dataset: {path}')
            return 1
        node_text_new = node_text.replace(OLD, new_ref)
        html_new = html[:s] + node_text_new + html[e:]
        # verify: JSON-LD still parses and Dataset.isPartOf now points at a
        # WebPage node present in the same graph
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', html_new, re.S):
            data = json.loads(m.group(1))
            graph = data.get('@graph', []) if isinstance(data, dict) else []
            types = {n.get('@id'): n.get('@type') for n in graph if isinstance(n, dict)}
            for n in graph:
                if isinstance(n, dict) and n.get('@type') == 'Dataset':
                    target = n.get('isPartOf', {}).get('@id')
                    assert types.get(target) == 'WebPage', (path, target, types.get(target))
        path.write_text(html_new, encoding='utf-8')
        changed += 1
    print(f'dataset pages checked: {checked}, changed: {changed}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
