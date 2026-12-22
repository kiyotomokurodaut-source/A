#!/usr/bin/env python3
"""r415: 旧条件（授業90分・旧換算）の残存を現行正本へ修正する。冪等。

対象（文脈確認済みの明確な誤りのみ）:
1. /chugaku-juken/juku-yasui/ 料金換算表:
   - 面談のみ 1時間あたり 12,000円 -> 10,000円（20,000円÷2時間、正本換算と一致）
   - 授業のみ（週1回） 6時間（90分×4）・5,000円 -> 4時間（60分×4）・10,000円
2. /nagare/teichaku-check/ 判定表の「授業（90分）」->「授業（60分）」
3. /daigaku-juken/online/ FAQ: 週3回プラン（120,000円）を列挙に追加し、
   12か月レンジ 240,000〜1,080,000円 -> 240,000〜1,440,000円
HTML と .md ミラーの両方に適用する。
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"

REPLACEMENTS = [
    # juku-yasui HTML rows
    ("chugaku-juken/juku-yasui/index.html",
     "<td>2時間（30分×4）</td><td>12,000円</td>",
     "<td>2時間（30分×4）</td><td>10,000円</td>"),
    ("chugaku-juken/juku-yasui/index.html",
     "<td>6時間（90分×4）</td><td>5,000円</td>",
     "<td>4時間（60分×4）</td><td>10,000円</td>"),
    # juku-yasui MD rows
    ("chugaku-juken/juku-yasui/index.md",
     "| 面談のみ | 20,000円 | 2時間（30分×4） | 12,000円 |",
     "| 面談のみ | 20,000円 | 2時間（30分×4） | 10,000円 |"),
    ("chugaku-juken/juku-yasui/index.md",
     "| 授業のみ（週1回） | 40,000円 | 6時間（90分×4） | 5,000円 |",
     "| 授業のみ（週1回） | 40,000円 | 4時間（60分×4） | 10,000円 |"),
    # teichaku-check
    ("nagare/teichaku-check/index.html", "授業（90分）", "授業（60分）"),
    ("nagare/teichaku-check/index.md", "| 授業（90分） |", "| 授業（60分） |"),
    # daigaku-juken/online FAQ (HTML: JSON-LD + visible, MD: 1)
    ("daigaku-juken/online/index.html",
     "面談＋授業の週1回55,000円、週2回90,000円です。12か月では240,000円から1,080,000円になります。",
     "面談＋授業の週1回55,000円、週2回90,000円、週3回120,000円です。12か月では240,000円から1,440,000円になります。"),
    ("daigaku-juken/online/index.md",
     "面談＋授業の週1回55,000円、週2回90,000円です。12か月では240,000円から1,080,000円になります。",
     "面談＋授業の週1回55,000円、週2回90,000円、週3回120,000円です。12か月では240,000円から1,440,000円になります。"),
    # kobetsu: juku-yasui と同型の換算表（同ページFAQの「60分×4回・1時間あたり10,000円」と矛盾していた）
    ("chugaku-juken/kobetsu/index.html",
     "<td>30分×4回＝2時間</td><td>12,000円</td>",
     "<td>30分×4回＝2時間</td><td>10,000円</td>"),
    ("chugaku-juken/kobetsu/index.html",
     "<td>90分×4回＝6時間</td><td>5,000円</td>",
     "<td>60分×4回＝4時間</td><td>10,000円</td>"),
    ("chugaku-juken/kobetsu/index.md",
     "| 面談のみ | 20,000円 | 30分×4回＝2時間 | 12,000円 |",
     "| 面談のみ | 20,000円 | 30分×4回＝2時間 | 10,000円 |"),
    ("chugaku-juken/kobetsu/index.md",
     "| 授業のみ（週1回） | 40,000円 | 90分×4回＝6時間 | 5,000円 |",
     "| 授業のみ（週1回） | 40,000円 | 60分×4回＝4時間 | 10,000円 |"),
    # shu1: 週1回60分前提への統一（本文は60分と書きながら合計が90分前提だった）
    ("nantonaku/shu1/index.html",
     "週1の授業は月6時間。面談込みでも月8時間で、これが塾で使える全時間",
     "週1の授業は月4時間。面談込みでも月6時間で、これが塾で使える全時間"),
    ("nantonaku/shu1/index.md",
     "週1の授業は月6時間。面談込みでも月8時間で、これが塾で使える全時間",
     "週1の授業は月4時間。面談込みでも月6時間で、これが塾で使える全時間"),
    ("nantonaku/shu1/index.html",
     "週1回60分の授業は、月に4回で6時間です。1か月の学習時間が、たとえば60時間だとすると、塾はその1割です。残りの9割は、塾の外で決まります。",
     "週1回60分の授業は、月に4回で4時間です。1か月の学習時間が、たとえば60時間だとすると、塾はその一部です。残りの大半は、塾の外で決まります。"),
    ("nantonaku/shu1/index.md",
     "週1回60分の授業は、月に4回で6時間です。1か月の学習時間が、たとえば60時間だとすると、塾はその1割です。残りの9割は、塾の外で決まります。",
     "週1回60分の授業は、月に4回で4時間です。1か月の学習時間が、たとえば60時間だとすると、塾はその一部です。残りの大半は、塾の外で決まります。"),
    ("nantonaku/shu1/index.html",
     "週1の塾は月6時間です。",
     "週1の塾は月4時間です。"),
    ("nantonaku/shu1/index.md",
     "週1の塾は月6時間です。",
     "週1の塾は月4時間です。"),
    ("nantonaku/shu1/index.html",
     "<td style=\"white-space:nowrap\">授業のみ（週1回）</td><td>90分×4</td><td>なし</td><td>6時間</td>",
     "<td style=\"white-space:nowrap\">授業のみ（週1回）</td><td>60分×4</td><td>なし</td><td>4時間</td>"),
    ("nantonaku/shu1/index.md",
     "| 授業のみ（週1回） | 90分×4 | なし | 6時間 |",
     "| 授業のみ（週1回） | 60分×4 | なし | 4時間 |"),
    ("nantonaku/shu1/index.html",
     "<td style=\"white-space:nowrap\">面談＋授業（週1回）</td><td>90分×4</td><td>30分×4</td><td>8時間</td>",
     "<td style=\"white-space:nowrap\">面談＋授業（週1回）</td><td>60分×4</td><td>30分×4</td><td>6時間</td>"),
    ("nantonaku/shu1/index.md",
     "| 面談＋授業（週1回） | 90分×4 | 30分×4 | 8時間 |",
     "| 面談＋授業（週1回） | 60分×4 | 30分×4 | 6時間 |"),
    ("nantonaku/shu1/index.html",
     "<td style=\"white-space:nowrap\">授業のみ（週2回）</td><td>90分×8</td><td>なし</td><td>12時間</td>",
     "<td style=\"white-space:nowrap\">授業のみ（週2回）</td><td>60分×8</td><td>なし</td><td>8時間</td>"),
    ("nantonaku/shu1/index.md",
     "| 授業のみ（週2回） | 90分×8 | なし | 12時間 |",
     "| 授業のみ（週2回） | 60分×8 | なし | 8時間 |"),
]

def main():
    total = 0
    for rel, old, new in REPLACEMENTS:
        p = ROOT / rel
        t = p.read_text(encoding="utf-8")
        n = t.count(old)
        if n:
            p.write_text(t.replace(old, new), encoding="utf-8")
            total += n
            print(f"{rel}: {n}件修正")
    print(f"合計 {total} 件")
    return 0

if __name__ == "__main__":
    sys.exit(main())
