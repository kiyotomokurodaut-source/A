#!/usr/bin/env python3
"""d160: 国公立大学の大学トップページのうち、2027年度の一般選抜の日程が載っていないページに、
国立大学協会の入試日程（2026年12月31日に確認）にもとづく前期・後期の主な日程の表を足す。冪等・--check対応。
大学ごとの試験日・科目・中期日程の有無は各大学の学生募集要項で確かめるよう明記する。"""
from __future__ import annotations
import argparse, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from d131_guides_enrich import bump  # 更新日の書き換えを共通化

PUB = Path(__file__).resolve().parent.parent / "public"
UNIVS = {
    "shizuoka-daigaku": "静岡大学", "gifu-daigaku": "岐阜大学", "kumamoto-daigaku": "熊本大学",
    "yokohama-shiritsu": "横浜市立大学", "yamagata-daigaku": "山形大学", "ibaraki-daigaku": "茨城大学",
    "shinshu": "信州大学", "niigata-daigaku": "新潟大学", "gunma-daigaku": "群馬大学", "mie-daigaku": "三重大学",
    "kyoto-furitsu": "京都府立大学", "tokushima-daigaku": "徳島大学", "kagoshima-daigaku": "鹿児島大学",
    "saitama": "埼玉大学", "hyogo-kenritsu-daigaku": "兵庫県立大学", "yamaguchi-daigaku": "山口大学",
    "ehime-daigaku": "愛媛大学", "ryukyu": "琉球大学", "ochanomizu": "お茶の水女子大学",
    "nara-joshi": "奈良女子大学", "shiga-daigaku": "滋賀大学",
    # 2026-12-31 追加（国立・公立の大学トップで日程がなかったもの）
    "kyutei": "旧帝大",
    "aichi-kyoiku": "愛知教育大学",
    "akita-daigaku": "秋田大学",
    "denki-tsushin": "電気通信大学",
    "fukui-daigaku": "福井大学",
    "fukuoka-kyoiku": "福岡教育大学",
    "fukushima-daigaku": "福島大学",
    "hirosaki": "弘前大学",
    "hokkaido-kyoiku": "北海道教育大学",
    "hyogo-kyoiku": "兵庫教育大学",
    "iwate-daigaku": "岩手大学",
    "kagawa-daigaku": "香川大学",
    "kitami-kogyo": "北見工業大学",
    "kochi-daigaku": "高知大学",
    "kyoto-kyoiku": "京都教育大学",
    "miyagi-kyoiku": "宮城教育大学",
    "miyazaki-daigaku": "宮崎大学",
    "muroran-kogyo": "室蘭工業大学",
    "obihiro-chikusan": "帯広畜産大学",
    "oita-daigaku": "大分大学",
    "osaka-kyoiku": "大阪教育大学",
    "otaru-shoka-daigaku": "小樽商科大学",
    "saga-daigaku": "佐賀大学",
    "shimane-daigaku": "島根大学",
    "tokyo-gakugei": "東京学芸大学",
    "tokyo-kaiyo-daigaku": "東京海洋大学",
    "tokyo-noko": "東京農工大学",
    "tottori-daigaku": "鳥取大学",
    "toyama-daigaku": "富山大学",
    "utsunomiya": "宇都宮大学",
    "wakayama-daigaku": "和歌山大学",
    "yamanashi-daigaku": "山梨大学",
    "todai": "東京大学",
    "aichi-kenritsu-daigaku": "愛知県立大学",
    "akita-kenritsu-daigaku": "秋田県立大学",
    "aomori-koritsu-daigaku": "青森公立大学",
    "fukuchiyama-koritsu-daigaku": "福知山公立大学",
    "fukui-kenritsu": "福井県立大学",
    "fukuoka-joshi-daigaku": "福岡女子大学",
    "fukuoka-kenritsu": "福岡県立大学",
    "hakodate-mirai": "公立はこだて未来大学",
    "hiroshima-shiritsu-daigaku": "広島市立大学",
    "ibaraki-iryo": "茨城県立医療大学",
    "ishikawa-kenritsu": "石川県立大学",
    "iwate-kenritsu-daigaku": "岩手県立大学",
    "kenritsu-hiroshima-daigaku": "県立広島大学",
    "kitakyushu-shiritsu": "北九州市立大学",
    "kochi-koka-daigaku": "高知工科大学",
    "kumamoto-kenritsu-daigaku": "熊本県立大学",
    "maebashi-koka": "前橋工科大学",
    "meio-daigaku": "名桜大学",
    "miyagi-daigaku": "宮城大学",
    "miyazaki-koritsu-daigaku": "宮崎公立大学",
    "nagano-daigaku": "長野大学",
    "nagano-kenritsu-daigaku": "長野県立大学",
    "nagasaki-kenritsu-daigaku": "長崎県立大学",
    "nara-kenritsu-daigaku": "奈良県立大学",
    "nara-kenritsu-ika": "奈良県立医科大学",
    "niigata-kenritsu-daigaku": "新潟県立大学",
    "oita-kango": "大分県立看護科学大学",
    "okayama-kenritsu-daigaku": "岡山県立大学",
    "onomichi-shiritsu": "尾道市立大学",
    "saitama-kenritsu-daigaku": "埼玉県立大学",
    "sapporo-shiritsu-daigaku": "札幌市立大学",
    "shiga-kenritsu-daigaku": "滋賀県立大学",
    "shimane-kenritsu-daigaku": "島根県立大学",
    "shimonoseki-shiritsu": "下関市立大学",
    "shizuoka-kenritsu": "静岡県立大学",
    "takasaki-keizai-daigaku": "高崎経済大学",
    "tottori-kankyo": "公立鳥取環境大学",
    "toyama-kenritsu": "富山県立大学",
    "tsuru-bunka-daigaku": "都留文科大学",
    "wakayama-kenritsu-ika": "和歌山県立医科大学",
    "yamaguchi-kenritsu-daigaku": "山口県立大学",
    "yamanashi-kenritsu-daigaku": "山梨県立大学",
}
A = "<!-- d160:sched -->"
B = "<!-- /d160:sched -->"
JANU = '<a href="https://www.janu.jp/exam/" rel="noopener" target="_blank">国立大学協会の入試日程</a>'


def block(name: str) -> str:
    return f"""{A}<section id="nittei-2027"><h2>{name}を含む国公立大学の2027年度一般選抜の主な日程</h2>
<p>{JANU}（2026年12月31日に確認）では、2027年度の国公立大学の一般選抜の主な日程は次のとおりです。後期日程を行わない大学・学部もあります。{name}の個別の試験日、試験科目、後期日程・中期日程の有無は、{name}の学生募集要項で確かめてください。</p>
<div class="table-scroll"><table class="guide-table"><caption>2027年度 国公立大学の一般選抜の主な日程</caption><thead><tr><th scope="col">項目</th><th scope="col">前期日程</th><th scope="col">後期日程</th></tr></thead><tbody>
<tr><th scope="row">出願期間</th><td colspan="2">1月25日（月）〜2月3日（水）</td></tr>
<tr><th scope="row">試験</th><td>2月25日（木）から</td><td>3月12日（金）以降</td></tr>
<tr><th scope="row">合格発表</th><td>3月6日（土）〜10日（水）</td><td>3月20日（土）〜24日（水）</td></tr>
<tr><th scope="row">入学手続きの締切</th><td>3月15日（月）</td><td>3月27日（土）（第1次）</td></tr>
</tbody></table></div>
<p>共通テストの本試験は2027年1月16日（土）・17日（日）です。自己採点のあと、出願の締切まではおよそ2週間あります。</p>
</section>{B}
"""


def main() -> int:
    ap = argparse.ArgumentParser(); ap.add_argument("--check", action="store_true"); a = ap.parse_args()
    n = 0; miss = []
    for slug, name in UNIVS.items():
        p = PUB / "specialty" / slug / "index.html"
        raw = p.read_text(encoding="utf-8")
        if A in raw:
            i = raw.find(A); j = raw.find(B, i) + len(B)
            if raw[i:j] + "\n" == block(name) or raw[i:j] == block(name).rstrip("\n"):
                continue
            new = bump(raw[:i] + block(name).rstrip("\n") + raw[j:])
            n += 1
            if not a.check:
                p.write_text(new, encoding="utf-8")
            continue
        i = raw.find('<section id="faq">')
        if i < 0:
            j = raw.find('\n<h2>よくある質問（FAQ）</h2>')
            i = j + 1 if j >= 0 else -1
        if i < 0:
            miss.append(slug); continue
        new = bump(raw[:i] + block(name) + raw[i:])
        n += 1
        if not a.check:
            p.write_text(new, encoding="utf-8")
    print(f"d160 univ_top_schedule: {'未適用' if a.check else '更新'} {n}ページ" + (f" 位置なし{miss}" if miss else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
