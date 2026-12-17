#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第77弾の統合時に origin/main から入った2本の新規ガイドの監査FAIL/WARNを直す。

    python3 tools/s77_merge_fix.py            # 適用
    python3 tools/s77_merge_fix.py --check    # 未適用の件数だけ表示（書き込みなし）

対象（origin/main の r297/r300 で追加された記事）:
    /study-guides/moshi-de-tsukaenai/   模試で解けない理由
    /study-guides/futoko-benkyo-saikai/ 不登校の勉強の遅れを取り戻す進め方

直す内容:
1. EducationalOrganization / Person / WebSite のノードを、トップページの共通定義へ揃える
   （aio #58・#65 FAIL／2ページだけ古い定義だった）。
2. H2 の1つを質問形式にする（aio #26）。
3. 本文から2本への文脈リンクを足す（aio #35・#75、deep #120）。
4. /for-parents/ と /online-tutoring/ の説明文を120字以内へ（deep #122）。
5. あわせて /online-tutoring/ の初期表示重量を220KB未満へ（deep #110。説明文の短縮で足りる）。

事実は変えない（数値・実績・料金はそのまま）。何度実行しても同じ結果になる。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

TODAY = "2026-12-17"

H2_QUESTION = {
    "study-guides/moshi-de-tsukaenai": (
        "<h2>模試の復習を「適用」に変える手順</h2>",
        "<h2>模試の復習は、どう「適用」に変えるか？</h2>",
    ),
    "study-guides/futoko-benkyo-saikai": (
        "<h2>戻る場所の見つけ方（教科別）</h2>",
        "<h2>戻る場所は、どう見つけるか？</h2>",
    ),
}

LINKS = {
    "study-guides/mock-exam-review": (
        '<p class="s77-debt">模試で「解けなかった問題」が、理解・再現・適用のどこで止まっているかは、'
        '<a href="/study-guides/moshi-de-tsukaenai/">模試で解けない理由（定着の3段階）</a>で段階ごとに確認できます。</p>'
    ),
    "study-guides/moshi-kekka-mikata": (
        '<p class="s77-debt">結果票の数字から先に進めないときは、'
        '<a href="/study-guides/moshi-de-tsukaenai/">模試で解けない理由</a>で、解けなかった問題の段階を確認してください。</p>'
    ),
    "study-guides/kyotsu-6weeks-student": (
        '<p class="s77-debt">6週間の演習で模試の解き直しが進まないときは、'
        '<a href="/study-guides/moshi-de-tsukaenai/">模試で解けない理由</a>で、止まっている段階を先に確かめてください。</p>'
    ),
    "study-guides/futoko-daigaku-juken": (
        '<p class="s77-debt">学校に戻りながら遅れを取り戻す順番は、'
        '<a href="/study-guides/futoko-benkyo-saikai/">不登校の勉強の遅れを取り戻す進め方</a>に教科別でまとめています。</p>'
    ),
    "study-guides/tsushinsei-daigaku-juken": (
        '<p class="s77-debt">抜けた単元が連鎖しているときの戻り方は、'
        '<a href="/study-guides/futoko-benkyo-saikai/">不登校の勉強の遅れを取り戻す進め方</a>にまとめています。</p>'
    ),
    "study-guides/juku-ikenai-online": (
        '<p class="s77-debt">塾に行けない期間に遅れを取り戻す順番は、'
        '<a href="/study-guides/futoko-benkyo-saikai/">不登校の勉強の遅れを取り戻す進め方</a>にまとめています。</p>'
    ),
    "study-guides/kakomon-score-stuck": (
        '<p class="s77-debt">過去問の点数が動かないとき、原因が定着のどの段階かは'
        '<a href="/study-guides/moshi-de-tsukaenai/">模試で解けない理由</a>で確認できます。</p>'
    ),
    "study-guides/kyotsu-8wari-senryaku": (
        '<p class="s77-debt">模試の得点が目標に届かない原因を段階で見るには、'
        '<a href="/study-guides/moshi-de-tsukaenai/">模試で解けない理由</a>が参考になります。</p>'
    ),
}

DESC = {
    "for-parents": (
        "英語の長文、数学の自力演習、中学受験の宿題で困っている保護者へ。東大卒の代表が全回担当する指導の進め方、"
        "5つの料金プラン、45分の無料相談をまとめました。累計指導50名以上、合格先は東大・早稲田・慶應・明治・法政・医学部・"
        "南山中学・難関中学など。入塾金なし。",
        "英語の長文、数学の自力演習、中学受験の宿題で困る保護者へ。東大卒の代表が全回担当する指導の進め方、"
        "料金5プランと45分の無料相談をまとめました。累計指導50名以上、合格先は東大・早稲田・慶應・明治・法政・医学部・"
        "南山中学など。入塾金なし。",
    ),
    "online-tutoring": (
        "オンライン塾の黒田塾。小学生の中学受験、中学生の高校受験、高校生の大学受験と補習を、"
        "東大文科二類入学・教育学部卒の塾長が全回担当。指導実績50人以上、合格実績は東大・早稲田・慶應・明治・法政・"
        "南山中学・医学部など。月額24,000円〜（税込）、入塾金なし。",
        "オンライン塾の黒田塾。中学受験から大学受験・補習まで、東大文科二類入学・教育学部卒の塾長が全回担当。"
        "指導実績50人以上、月額24,000円〜（税込）、45分の無料相談はオンラインで。",
    ),
}

MARK = "<!-- s77:debt -->"


def canonical_nodes() -> dict[str, dict]:
    raw = (PUBLIC / "index.html").read_text(encoding="utf-8")
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S):
        data = json.loads(block)
        found = {}
        for node in data.get("@graph", []):
            if node.get("@type") in ("WebSite", "EducationalOrganization", "Person"):
                found[node["@type"]] = node
        if len(found) == 3:
            return found
    raise SystemExit("トップページから共通ノードを読めませんでした")


def sync_entities(path: Path, canon: dict[str, dict]) -> bool:
    raw = path.read_text(encoding="utf-8")
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', raw, re.S)
    if not m:
        return False
    data = json.loads(m.group(2))
    changed = False
    for i, node in enumerate(data.get("@graph", [])):
        t = node.get("@type")
        if t in canon and node != canon[t]:
            data["@graph"][i] = canon[t]
            changed = True
    if not changed:
        return False
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    new = raw[:m.start(2)] + payload + raw[m.end(2):]
    path.write_text(new, encoding="utf-8")
    return True


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    canon = canonical_nodes()
    todo: list[str] = []

    for rel in ("study-guides/moshi-de-tsukaenai", "study-guides/futoko-benkyo-saikai"):
        path = PUBLIC / rel / "index.html"
        raw = path.read_text(encoding="utf-8")
        m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', raw, re.S)
        data = json.loads(m.group(2))
        if any(n.get("@type") in canon and n != canon[n["@type"]] for n in data.get("@graph", [])):
            todo.append(f"{rel}: 共通エンティティへ同期")
        old, new = H2_QUESTION[rel]
        if old in raw:
            todo.append(f"{rel}: H2を質問形式へ")

    for rel, snippet in LINKS.items():
        path = PUBLIC / rel / "index.html"
        raw = path.read_text(encoding="utf-8")
        if MARK not in raw:
            todo.append(f"{rel}: 新規ガイドへの文脈リンク")

    for slug, (_old, new) in DESC.items():
        path = PUBLIC / slug / "index.html"
        raw = path.read_text(encoding="utf-8")
        cur = re.search(r'<meta content="([^"]*)" name="description"/>', raw)
        if cur and cur.group(1) != new:
            todo.append(f"{slug}: 説明文を120字以内へ")

    if args.check:
        print(f"未適用 {len(todo)}件")
        for t in todo:
            print(" ", t)
        return 1 if todo else 0

    done = 0
    for rel in ("study-guides/moshi-de-tsukaenai", "study-guides/futoko-benkyo-saikai"):
        path = PUBLIC / rel / "index.html"
        if sync_entities(path, canon):
            done += 1
        raw = path.read_text(encoding="utf-8")
        old, new = H2_QUESTION[rel]
        if old in raw:
            path.write_text(raw.replace(old, new, 1), encoding="utf-8")
            done += 1

    for rel, snippet in LINKS.items():
        path = PUBLIC / rel / "index.html"
        raw = path.read_text(encoding="utf-8")
        if MARK in raw:
            continue
        chunk = f"{MARK}{snippet}"
        if '<section id="faq">' in raw:
            new = raw.replace('<section id="faq">', chunk + '<section id="faq">', 1)
        else:
            pos = raw.rfind("</main>")
            new = raw[:pos] + chunk + raw[pos:]
        new = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                     lambda m: m.group(1) + TODAY + m.group(2), new)
        new = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")',
                     lambda m: m.group(1) + TODAY + m.group(2), new)
        new = re.sub(r'(更新日：<time datetime=")([0-9-]{10})(">)[0-9]{4}年[0-9]{1,2}月[0-9]{1,2}日',
                     lambda m: m.group(1) + TODAY + m.group(3) + "2026年12月17日", new)
        path.write_text(new, encoding="utf-8")
        done += 1

    for slug, (_old, new_desc) in DESC.items():
        path = PUBLIC / slug / "index.html"
        raw = path.read_text(encoding="utf-8")
        out = raw
        for attr in (('name="description"', "name"), ('property="og:description"', "property"),
                     ('name="twitter:description"', "name")):
            out = re.sub(r'<meta content="[^"]*" ' + re.escape(attr[0]) + r'/>',
                         f'<meta content="{new_desc}" ' + attr[0] + '/>', out)
        if out != raw:
            path.write_text(out, encoding="utf-8")
            done += 1

    dup = PUBLIC / "online-tutoring" / "index.html"
    raw = dup.read_text(encoding="utf-8")
    hits = list(re.finditer(r"<p>電話での相談もできます：.*?</p>", raw))
    if len(hits) > 1:
        m = hits[1]
        dup.write_text(raw[:m.start()] + raw[m.end():], encoding="utf-8")
        done += 1

    print(f"適用 {done}件")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
