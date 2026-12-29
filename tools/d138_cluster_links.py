#!/usr/bin/env python3
"""d138（2026-12-29）: 被リンクが2本しかなかったページを、内容の近いページどうしでつなぐ。

1. 都道府県別の高校受験ページ（47本）に「近くの都道府県の高校受験」を置き、隣接する県へリンクする。
   県独自の入試ページ（愛知のマークシート、都立の自校作成、神奈川の特色検査、大阪のC問題、
   埼玉の学校選択問題）とその県のページも相互につなぐ。
2. 高校受験の悩み別ページ8本を、互いに3本ずつつなぐ。
3. 共通テスト直前期のページ7本を、互いにつなぐ。
4. /juku/ の比較ページ6本にあった、リンクのない「関連ページ」（存在しない比較ページの名前だけ）を、
   実在する比較・相談ページへのリンクに置き換える。残り2本にも同じ並びを置く。

本文の日付は変えない（リンクの追加だけのため）。

    python3 tools/d138_cluster_links.py           # 適用
    python3 tools/d138_cluster_links.py --check   # 未適用があれば 1
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"

PREF = {
    "hokkaido": "北海道", "aomori": "青森県", "iwate": "岩手県", "miyagi": "宮城県", "akita": "秋田県",
    "yamagata": "山形県", "fukushima": "福島県", "ibaraki": "茨城県", "tochigi": "栃木県", "gunma": "群馬県",
    "saitama": "埼玉県", "chiba": "千葉県", "tokyo": "東京都", "kanagawa": "神奈川県", "niigata": "新潟県",
    "toyama": "富山県", "ishikawa": "石川県", "fukui": "福井県", "yamanashi": "山梨県", "nagano": "長野県",
    "gifu": "岐阜県", "shizuoka": "静岡県", "aichi": "愛知県", "mie": "三重県", "shiga": "滋賀県",
    "kyoto": "京都府", "osaka": "大阪府", "hyogo": "兵庫県", "nara": "奈良県", "wakayama": "和歌山県",
    "tottori": "鳥取県", "shimane": "島根県", "okayama": "岡山県", "hiroshima": "広島県", "yamaguchi": "山口県",
    "tokushima": "徳島県", "kagawa": "香川県", "ehime": "愛媛県", "kochi": "高知県", "fukuoka": "福岡県",
    "saga": "佐賀県", "nagasaki": "長崎県", "kumamoto": "熊本県", "oita": "大分県", "miyazaki": "宮崎県",
    "kagoshima": "鹿児島県", "okinawa": "沖縄県",
}
# 陸続きで接する県を中心に、通学圏・同じ地方の県を3〜4つ（北海道・沖縄は同じ地方の近い県）
NEAR = {
    "hokkaido": ["aomori", "iwate", "akita"], "aomori": ["iwate", "akita", "hokkaido"],
    "iwate": ["aomori", "miyagi", "akita"], "miyagi": ["iwate", "yamagata", "fukushima", "akita"],
    "akita": ["aomori", "iwate", "yamagata", "miyagi"], "yamagata": ["miyagi", "akita", "fukushima", "niigata"],
    "fukushima": ["miyagi", "yamagata", "ibaraki", "tochigi"], "ibaraki": ["fukushima", "tochigi", "saitama", "chiba"],
    "tochigi": ["fukushima", "ibaraki", "gunma", "saitama"], "gunma": ["tochigi", "saitama", "nagano", "niigata"],
    "saitama": ["tokyo", "chiba", "gunma", "tochigi"], "chiba": ["tokyo", "saitama", "ibaraki", "kanagawa"],
    "tokyo": ["kanagawa", "saitama", "chiba", "yamanashi"], "kanagawa": ["tokyo", "shizuoka", "yamanashi", "chiba"],
    "niigata": ["yamagata", "fukushima", "gunma", "nagano"], "toyama": ["ishikawa", "niigata", "gifu", "nagano"],
    "ishikawa": ["toyama", "fukui", "gifu"], "fukui": ["ishikawa", "gifu", "shiga", "kyoto"],
    "yamanashi": ["tokyo", "kanagawa", "shizuoka", "nagano"], "nagano": ["niigata", "gunma", "yamanashi", "gifu"],
    "gifu": ["aichi", "shiga", "nagano", "toyama"], "shizuoka": ["aichi", "kanagawa", "yamanashi", "nagano"],
    "aichi": ["gifu", "mie", "shizuoka", "nagano"], "mie": ["aichi", "nara", "shiga", "gifu"],
    "shiga": ["kyoto", "mie", "gifu", "fukui"], "kyoto": ["osaka", "shiga", "hyogo", "nara"],
    "osaka": ["kyoto", "hyogo", "nara", "wakayama"], "hyogo": ["osaka", "kyoto", "okayama", "tottori"],
    "nara": ["osaka", "kyoto", "mie", "wakayama"], "wakayama": ["osaka", "nara", "mie"],
    "tottori": ["shimane", "okayama", "hyogo", "hiroshima"], "shimane": ["tottori", "hiroshima", "yamaguchi"],
    "okayama": ["hiroshima", "hyogo", "tottori", "kagawa"], "hiroshima": ["okayama", "yamaguchi", "shimane", "ehime"],
    "yamaguchi": ["hiroshima", "shimane", "fukuoka"], "tokushima": ["kagawa", "kochi", "ehime", "hyogo"],
    "kagawa": ["tokushima", "ehime", "okayama", "kochi"], "ehime": ["kagawa", "kochi", "tokushima", "hiroshima"],
    "kochi": ["ehime", "tokushima", "kagawa"], "fukuoka": ["saga", "kumamoto", "oita", "yamaguchi"],
    "saga": ["fukuoka", "nagasaki", "kumamoto"], "nagasaki": ["saga", "fukuoka", "kumamoto"],
    "kumamoto": ["fukuoka", "oita", "miyazaki", "kagoshima"], "oita": ["fukuoka", "kumamoto", "miyazaki"],
    "miyazaki": ["kagoshima", "kumamoto", "oita"], "kagoshima": ["miyazaki", "kumamoto", "okinawa"],
    "okinawa": ["kagoshima", "miyazaki", "fukuoka"],
}
LOCAL = {  # 県独自の入試ページ → 県
    "aichi-marksheet-strategy": ("aichi", "愛知県公立高校入試のマークシート対策"),
    "jiko-sakusei-taisaku": ("tokyo", "都立自校作成問題の対策"),
    "kanagawa-tokushoku-kensa": ("kanagawa", "神奈川県公立高校の特色検査の対策"),
    "osaka-c-mondai": ("osaka", "大阪府公立高校入試のC問題の攻略"),
    "saitama-gakkou-sentaku": ("saitama", "埼玉県の学校選択問題の対策"),
}
KOUKOU = [
    ("futoko-koukou-juken", "不登校からの高校受験"),
    ("kosen-juken-taisaku", "高専受験の対策と勉強法"),
    ("koukou-juken-taiki-chuu", "中3秋・冬からの高校受験ロードマップ"),
    ("moshi-handan-hyouka", "中学模試の判定の見方と復習法"),
    ("nankan-shiritsu-koukou", "難関私立高校と公立併願の勉強法"),
    ("ritou-hekichi-online", "近くに塾がない地域の高校受験オンライン対策"),
    ("suugaku-eigo-chokuzen", "高校受験の数学・英語の直前対策"),
    ("teiki-test-80ten", "中学の定期テストで80点以上を安定させる勉強法"),
]
KYOTSU = [
    ("2027-nenmatsu-nenshi-plan", "共通テスト2027 年末年始の過ごし方と直前計画"),
    ("2027-chokuzen-3days-check", "共通テスト2027 直前3日間の最終確認リスト"),
    ("2027-tojitsu-jikanwari-shuchu", "共通テスト2027 当日の休み時間・切り替え術"),
    ("tsuishi-jouken-tetsuzuki", "共通テスト追試験の条件と申請手順"),
    ("2027-jiko-saiten-after-niji", "共通テスト2027 自己採点後から2次試験の挽回法"),
    ("joho1-chokuzen-taisaku", "共通テスト情報Ⅰの直前対策"),
    ("rikakiso-1kagetsu-kansei", "共通テスト理科基礎を1か月で仕上げる勉強法"),
]
JUKU = [
    ("takedajuku-daitai-hikaku", "武田塾の代替・比較"),
    ("try-kobetsu-daitai-hikaku", "トライ・家庭教師の代替・比較"),
    ("yotsuyagakuin-daitai-hikaku", "四谷学院の代替・比較"),
    ("yozemi-daitai-hikaku", "代々木ゼミナールの代替・比較"),
    ("juku-nashi-vs-online-juku", "塾なし独学の限界とオンライン塾への切り替え基準"),
    ("juku-heiyou-okane-kakarusugi", "塾代が高すぎるときの見直し法"),
    ("online-juku-nagara-boushi", "オンライン塾のながら受講を防ぐ仕組み"),
    ("juku-toiawase-kowai", "塾への問い合わせが不安な人の相談の進め方"),
]
DEAD = re.compile(r'<section><h2>関連ページ</h2><ul>\s*<li>河合塾と黒田塾の比較・併用ガイド</li>\s*<li>駿台と黒田塾の比較・併用ガイド</li>\s*<li>東進と黒田塾の比較・併用ガイド</li>\s*<li>黒田塾の実績・料金・特徴まとめ</li>\s*</ul></section>')


def ul(items: list[tuple[str, str]]) -> str:
    return "<ul>" + "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in items) + "</ul>"


def block(mark: str, heading: str, items, lead: str = "") -> str:
    p = f"<p>{lead}</p>" if lead else ""
    return (f'<!-- d138:{mark} --><section class="d138-links"><h2>{heading}</h2>{p}{ul(items)}</section>'
            f'<!-- /d138:{mark} -->\n')


def put(raw: str, mark: str, chunk: str) -> str:
    s, e = f"<!-- d138:{mark} -->", f"<!-- /d138:{mark} -->"
    if s in raw:
        return re.sub(re.escape(s) + r".*?" + re.escape(e) + r"\n?", lambda m: chunk, raw, count=1, flags=re.S)
    for anchor in ("</article>\n</main>", "</article></main>", "</main>"):
        if anchor in raw:
            return raw.replace(anchor, chunk + anchor, 1)
    return raw


def plan() -> dict[Path, list[tuple[str, str]]]:
    jobs: dict[Path, list] = {}

    def add(rel: str, mark: str, chunk: str):
        jobs.setdefault(PUB / rel / "index.html", []).append((mark, chunk))

    local_by_pref = {v[0]: (k, v[1]) for k, v in LOCAL.items()}
    for slug, name in PREF.items():
        items = [(f"/koukou-juken/pref-{n}/", f"{PREF[n]}の高校受験対策") for n in NEAR[slug]]
        if slug in local_by_pref:
            k, t = local_by_pref[slug]
            items.insert(0, (f"/koukou-juken/{k}/", t))
        head = f"{name}独自の入試と、近くの都道府県の高校受験" if slug in local_by_pref else "近くの都道府県の高校受験"
        add(f"koukou-juken/pref-{slug}", "near",
            block("near", head, items,
                  "入試の仕組みは都道府県ごとに違います。通学できる範囲の県や、隣の県の制度も確かめるときにどうぞ。"))
    for k, (pref, _t) in LOCAL.items():
        add(f"koukou-juken/{k}", "pref",
            block("pref", f"{PREF[pref]}の高校受験の全体像", [(f"/koukou-juken/pref-{pref}/", f"{PREF[pref]}の高校受験対策")]
                  + [(f"/koukou-juken/pref-{n}/", f"{PREF[n]}の高校受験対策") for n in NEAR[pref][:2]]))
    n = len(KOUKOU)
    for i, (slug, _t) in enumerate(KOUKOU):
        items = [(f"/koukou-juken/{KOUKOU[(i + d) % n][0]}/", KOUKOU[(i + d) % n][1]) for d in (1, 2, 3)]
        add(f"koukou-juken/{slug}", "koukou", block("koukou", "高校受験のほかの悩み別ページ", items))
    for slug, _t in KYOTSU:
        items = [(f"/kyotsu/{s}/", t) for s, t in KYOTSU if s != slug]
        add(f"kyotsu/{slug}", "kyotsu", block("kyotsu", "共通テスト直前期にあわせて読むページ", items))
    for slug, _t in JUKU:
        items = [(f"/juku/{s}/", t) for s, t in JUKU if s != slug][:5] + [("/pricing/", "黒田塾の料金・プラン")]
        add(f"juku/{slug}", "juku", block("juku", "塾の比較と相談の関連ページ", items))
    return jobs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    changed = 0
    for path, chunks in plan().items():
        if not path.exists():
            print(f"  （ページなし）{path}")
            continue
        raw = path.read_text(encoding="utf-8")
        new = DEAD.sub("", raw)
        for mark, chunk in chunks:
            new = put(new, mark, chunk)
        if new != raw:
            changed += 1
            if not a.check:
                path.write_text(new, encoding="utf-8")
    print(f"d138 cluster_links: {'未適用' if a.check else '更新'} {changed}ページ")
    return 1 if a.check and changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
