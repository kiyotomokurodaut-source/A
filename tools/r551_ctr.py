#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r551: GSC実測に基づくCTR改善・第2弾（1ページ1変数、titleのみ変更）。

根拠: GSC再計測（対象期間2026-11-27〜12-24、全体 クリック4,408・表示212,135・CTR 2.1%・平均順位8.3）。
r548で変更した12ページは効果計測中のため対象外。本波は r548 で未対応だった
「表示があるのにクリック0〜数件」のクエリ・ページ9件（実体10ページ中、受けページが
重なる2組は1ページに集約）と、主要ランディング1件（/specialty/ ハブ）を対象にする。
題名の型は本人のCTR指針（数字・判断・意外性・比較・限定／検索意図に直結）。

対象（GSC表記 → 実体パス、実測）:
- クエリ「口頭試問とは」表示675・クリック0・順位8.5 → terms/koto-shimon
- ページ /study-guides/kobosei-suisen/ 表示1,000・クリック0・順位12.4 ＋
  クエリ「公募推薦」表示239・クリック0・順位10.1 → terms/kobosei-suisen（同一実体）
- クエリ「併願とは」表示200・クリック0・順位11.0 → terms/heigan
- ページ /study-guides/shiteiko-suisen/ 表示419・クリック0・順位19.1 ＋
  クエリ「指定校推薦 校内選考」表示181・クリック0・順位12.0 → terms/shiteiko-suisen（同一実体）
- ページ /study-guides/naishin-ten/ 表示584・クリック1・CTR 0.2%・順位11.0 → terms/naishin-ten
- ページ /study-guides/hitotsubashi-suisen/ 表示458・クリック3・CTR 0.7%・順位11.8 → specialty/hitotsubashi-suisen
- ページ /study-guides/teijisei-koko/ 表示427・クリック0・順位13.3 → terms/teijisei-koko
- クエリ「漢文早覚え速答法」表示216・クリック0・順位10.9 → sankosho-db/kanbun-hayaoboe
- クエリ「大岩のいちばんはじめの英文法」表示180・クリック0・順位11.9 → sankosho-db/ooiwa-bunpo
- ランディング /specialty/ ハブ（比較フック「配点で比べる」を追加）
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import d114_fix as D  # noqa: E402

D.TODAY = "2026-12-27"
D.TODAY_JA = "2026年12月27日"

TITLES: dict[str, str] = {
    "terms/koto-shimon": "口頭試問とは｜面接との違いは？その場で考えて答える対策の順番｜黒田塾",
    "terms/kobosei-suisen": "公募推薦とは｜誰でも出願できる？評定条件と指定校推薦との違い｜黒田塾",
    "terms/heigan": "併願とは｜何校受けるのが普通？専願との違いと失敗しない決め方｜黒田塾",
    "terms/shiteiko-suisen": "指定校推薦とは｜校内選考で落ちる理由と枠の仕組み・注意点｜黒田塾",
    "terms/naishin-ten": "内申点とは｜大学受験で見るのは評定平均？違いと推薦での使われ方｜黒田塾",
    "specialty/hitotsubashi-suisen": "一橋大学の推薦入試｜学部で違う選考方法と共通テストの扱い｜黒田塾",
    "terms/teijisei-koko": "定時制高校とは？卒業は3年か4年か、通信制との違いと大学進学｜黒田塾",
    "sankosho-db/kanbun-hayaoboe": "漢文早覚え速答法の使い方｜何周で終わらせる？句法の覚え方と失敗例｜黒田塾",
    "sankosho-db/ooiwa-bunpo": "大岩のいちばんはじめの英文法｜何日で終わる？次にやる参考書の順番｜黒田塾",
    "specialty": "大学別専門対策｜配点で比べる東大・早慶・MARCHの対策ページ一覧｜黒田塾",
}


def sync_modified_time(raw: str) -> str:
    """article:modified_time を dateModified（TODAY）にそろえる（build --check の整合チェック対応）。"""
    import re

    return re.sub(
        r'(<meta content=")\d{4}-\d{2}-\d{2}(" property="article:modified_time"/>)',
        rf"\g<1>{D.TODAY}\g<2>",
        raw,
    )


def main() -> int:
    w = D.W(check=False)
    for rel, new_t in TITLES.items():
        assert 12 <= len(new_t) <= 40, (rel, len(new_t))
        f = D.page(rel)
        raw = w.read(f)
        old = D.title_of(raw)
        out = raw
        if old != new_t:
            print(f"  title {rel}\n    - {old}\n    + {new_t}")
            out = D.replace_title(out, old, new_t)
        out = D.bump(sync_modified_time(out))
        if out != raw:
            w.put(f, out, "題名")
    for p, text in w.changed.items():
        p.write_text(text, encoding="utf-8")
    print(f"changed files: {len(w.changed)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
