#!/usr/bin/env python3
"""r171: 全ページの EducationalOrganization (#organization) の sameAs に
公式LINE https://lin.ee/VKV65IQ を追加し、build.py / site_entity_r24.py の
SAME_AS 正本（LINE追加済み）と一致させる。

冪等：org sameAs に LINE が既にあるページは変更しない。
Person (#teacher) の sameAs には触れない（LINE公式アカウントは組織側の窓口）。
アンカーは org ブロック固有の並び（smartrador が最終要素で直後に
contactPoint が続く）だけに一致させる。
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
LINE_URL = "https://lin.ee/VKV65IQ"
ANCHOR = '"https://smartrador.com/teachers/6039e30a-2e2d-4d77-ab60-97ac663f2b05/"],"contactPoint"'
REPLACEMENT = (
    '"https://smartrador.com/teachers/6039e30a-2e2d-4d77-ab60-97ac663f2b05/",'
    '"https://lin.ee/VKV65IQ"],"contactPoint"'
)
EXPECTED = [
    "https://x.com/kurodaschool",
    "https://note.com/iris_ruins",
    "https://note.com/large_coyote3612",
    "https://zenn.dev/kurodaschool",
    "https://qiita.com/kiyotomokurodaut-source",
    "https://kurodajuku.booth.pm/",
    "https://coconala.com/users/6410593",
    "https://np-schools.com/news/29554/",
    "https://smartrador.com/teachers/6039e30a-2e2d-4d77-ab60-97ac663f2b05/",
    "https://lin.ee/VKV65IQ",
]


def org_sameas_list(html: str):
    """#organization ノードの sameAs を全て返す（複数ブロックに現れる場合は全部）。"""
    found = []
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            data = json.loads(b)
        except Exception:
            continue
        nodes = data.get("@graph", []) if isinstance(data, dict) else []
        if isinstance(data, dict) and "@graph" not in data and data.get("@id", "").endswith("#organization"):
            nodes = [data]
        for node in nodes:
            if isinstance(node, dict) and node.get("@id") == "https://kurodaschool.jp/#organization":
                found.append(node.get("sameAs"))
    return found


def main() -> int:
    changed, skipped, errors = [], [], []
    for path in sorted(PUBLIC.rglob("*.html")):
        html = path.read_text(encoding="utf-8")
        if "kurodaschool.jp/#organization" not in html:
            continue
        sameas_list = org_sameas_list(html)
        if not sameas_list:
            continue
        if all(s == EXPECTED for s in sameas_list):
            skipped.append(path)
            continue
        if html.count(ANCHOR) == 0:
            errors.append(f"{path.relative_to(ROOT)}: anchor not found, sameAs={sameas_list}")
            continue
        new_html = html.replace(ANCHOR, REPLACEMENT)
        # 検証：全 JSON-LD がパースでき、org sameAs が正本と一致すること
        try:
            for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', new_html, re.S):
                json.loads(b)
        except Exception as e:
            errors.append(f"{path.relative_to(ROOT)}: JSON parse error after edit: {e}")
            continue
        if not all(s == EXPECTED for s in org_sameas_list(new_html)):
            errors.append(f"{path.relative_to(ROOT)}: sameAs mismatch after edit")
            continue
        path.write_text(new_html, encoding="utf-8")
        changed.append(path)
    print(f"changed: {len(changed)}, already-ok: {len(skipped)}, errors: {len(errors)}")
    for e in errors:
        print("ERROR:", e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
