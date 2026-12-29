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
UNIV = [  # 地域の近い大学の学部ページ（大学ページと一覧からしかリンクがなかったもの）
    ("神奈川の大学の学部ページ", [("kamakura-joshi-daigaku-jido", "鎌倉女子大学 児童学部"), ("sagami-joshi-daigaku-gakugei", "相模女子大学 学芸学部"), ("sagami-joshi-daigaku-ningen-shakai", "相模女子大学 人間社会学部")]),
    ("東京の女子大学の学部ページ", [("seisen-joshi-daigaku-bungaku", "清泉女子大学 文学部"), ("seishin-joshi-daigaku-gendai-kyoyo", "聖心女子大学 現代教養学部"), ("toyo-eiwa-jogakuin-daigaku-kokusai-shakai", "東洋英和女学院大学 国際社会学部"), ("toyo-eiwa-jogakuin-daigaku-ningen-kagaku", "東洋英和女学院大学 人間科学部")]),
    ("埼玉・千葉の大学の学部ページ", [("josai-daigaku-gendai-seisaku", "城西大学 現代政策学部"), ("josai-daigaku-keizai", "城西大学 経済学部"), ("reitaku-daigaku-gaikokugo", "麗澤大学 外国語学部"), ("reitaku-daigaku-kokusai", "麗澤大学 国際学部")]),
    ("九州・沖縄の大学の学部ページ", [("kyushu-sangyo-keizai", "九州産業大学 経済学部"), ("kyushu-sangyo-shogaku", "九州産業大学 商学部"), ("meio-daigaku-kokusai", "名桜大学 国際学部")]),
    ("東北の大学の学部ページ", [("tohoku-fukushi-kyoiku", "東北福祉大学 教育学部"), ("tohoku-fukushi-sogo-fukushi", "東北福祉大学 総合福祉学部")]),
    ("近畿・四国の大学の文学部ページ", [("nara-daigaku-bungaku", "奈良大学 文学部"), ("shikoku-daigaku-bungaku", "四国大学 文学部")]),
]
EXTRA = [  # (リンクを置くページ, 印, 見出し, [(リンク先, 文言)])
    ("study-guides/march-exam-guide", "x1", "あわせて比べたいページ", [("/study-guides/jochi-march-hikaku/", "上智大学とMARCHの比較")]),
    ("specialty/sophia", "x1", "上智大学と併願校を比べる", [("/study-guides/jochi-march-hikaku/", "上智大学とMARCHの比較｜難易度・方式・併願戦略")]),
    ("study-guides/kobun-tango-bunpo", "x1", "古文単語をさらに固める", [("/study-guides/kobun-tango-tagigo/", "古文単語の覚え方｜多義語と現代語の意味ズレ")]),
    ("study-guides/kyotsu-kobun", "x1", "古文単語をさらに固める", [("/study-guides/kobun-tango-tagigo/", "古文単語の覚え方｜多義語と現代語の意味ズレ")]),
    ("study-guides/kankandoritsu-exam-guide", "x1", "あわせて確認したい併願先", [("/study-guides/sankinkoryu-goukaku-strategy/", "産近甲龍の合格戦略｜3科目の優先順位と関関同立併願")]),
    ("specialty/kansai", "x1", "併願先として確認したいページ", [("/study-guides/sankinkoryu-goukaku-strategy/", "産近甲龍の合格戦略")]),
    ("study-guides/shakaijin-nyushi", "x1", "社会人の受験の進め方", [("/online-juku/saijuken-shakaijin-plan/", "社会人の大学再受験の勉強法｜仕事と両立する時間術")]),
    ("study-guides/futoko-koukou-chutai", "x1", "通信制高校からの大学受験", [("/online-juku/tsushin-koukou-kokuritsu/", "通信制高校から東大・国公立大学を目指す学習戦略"), ("/online-juku/saijuken-shakaijin-plan/", "社会人の大学再受験の勉強法")]),
    ("futoko", "x1", "通信制高校からの大学受験", [("/online-juku/tsushin-koukou-kokuritsu/", "通信制高校から東大・国公立大学を目指す学習戦略")]),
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
        if (PUB / "area" / slug / "index.html").exists():
            items.append((f"/area/{slug}/", f"{name}のオンライン塾・個別指導"))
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
        items = [(f"/kyotsu/{s}/", t) for s, t in KYOTSU if s != slug] + [("/tools/kyotsu-jikan-planner/", "共通テスト時間配分プランナー（無料）")]
        add(f"kyotsu/{slug}", "kyotsu", block("kyotsu", "共通テスト直前期にあわせて読むページ", items))
    m = len(JUKU)
    for i, (slug, _t) in enumerate(JUKU):
        items = [(f"/juku/{JUKU[(i + d) % m][0]}/", JUKU[(i + d) % m][1]) for d in range(1, 6)] + [("/pricing/", "黒田塾の料金・プラン")]
        add(f"juku/{slug}", "juku", block("juku", "塾の比較と相談の関連ページ", items))
    for heading, members in UNIV:
        for slug, _t in members:
            items = [(f"/specialty/{s2}/", t2) for s2, t2 in members if s2 != slug]
            add(f"specialty/{slug}", "near", block("near", heading, items))
    for rel, mark, heading, items in EXTRA:
        add(rel, mark, block(mark, heading, items))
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
