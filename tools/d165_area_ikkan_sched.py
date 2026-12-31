#!/usr/bin/env python3
"""d165（2027-01-01）: 東京・神奈川・千葉・埼玉・秋田・福島・茨城・栃木・群馬・静岡・愛知・滋賀・京都・大阪・奈良・岡山・広島・愛媛・福岡・佐賀・長崎・宮崎と仙台市の地域ページに、その都県の公立中高一貫校の
2027年度の検査日と発表日を一文で添える（各教育委員会の発表で2027年1月1日に確認。日付は
d131 の適性検査ページの表と同じ）。d162 の段落の直後に置く。冪等・--check対応。"""
from __future__ import annotations
import argparse, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from d131_guides_enrich import bump

PUB = Path(__file__).resolve().parent.parent / "public"
A, B = "<!-- d165:ikkan -->", "<!-- /d165:ikkan -->"
AFTER = "<!-- /d162:univ -->"
LINK = '<a href="/chugaku-juken/tekisei-kensa/">公立中高一貫校の適性検査のページ</a>'
TEXT = {
    "tokyo": "都立中高一貫校（都立中学校・中等教育学校）の一般枠募集は、適性検査が2月3日（水）、合格発表が2月9日（火）です",
    "kanagawa": "神奈川県立中等教育学校と横浜市立の2校（横浜サイエンスフロンティア高等学校附属中学校・南高等学校附属中学校）は、検査が2月3日（水）、合格者の発表が2月10日（水）です",
    "chiba": "千葉県立中学校は、二次検査が1月24日（日）、二次検査結果の発表が2月1日（月）です（一次検査は2026年12月5日に実施済み）",
    "saitama": "埼玉県立伊奈学園中学校は、第1次選考（作文）が1月16日（土）、第2次選考（面接）が1月23日（土）、第2次選考の結果発表が1月28日（木）です",
    "aichi": "愛知県立附属中学校は、1次選抜（適性検査）が1月9日（土）、2次選抜（面接）が1月16日（土）、合格発表が1月22日（金）です",
    "akita": "秋田県立中学校（大館国際情報学院・秋田南高中等部・横手清陵学院）は、2026年12月19日（土）に検査を終え、選抜結果通知書の郵送が1月6日（水）です",
    "fukushima": "福島県立中学校（安積・会津学鳳・ふたば未来学園）は、適性検査・面接が1月9日（土）、合格者の発表が1月19日（火）午後4時からです",
    "ibaraki": "茨城県立中学校・中等教育学校は、選抜検査が1月9日（土）、合格者の発表が1月21日（木）です",
    "tochigi": "栃木県立中学校・中等教育学校は、検査が1月9日（土）、選考結果の発表が1月14日（木）です",
    "gunma": "群馬県立中等教育学校は、本検査が1月23日（土）、選抜結果の発表が2月3日（水）です",
    "shiga": "滋賀県立中学校（河瀬・守山・水口東）は、検査が1月9日（土）、入学許可予定者の発表が1月20日（水）午後3時です",
    "nagasaki": "長崎県立中学校（長崎東・佐世保北・諫早高校附属）は、適性検査・作文・面接が1月10日（日）で、結果は1月18日（月）までに通知されます",
    "ehime": "愛媛県立中等教育学校は、適性検査等が1月9日（土）、入学予定者の発表が1月15日（金）です",
    "saga": "佐賀県立中学校は、適性検査等が1月16日（土）、合格者の発表が1月27日（水）です",
    "miyazaki": "宮崎県立の3校（五ヶ瀬中等教育学校・宮崎西高等学校附属中学校・都城泉ヶ丘高等学校附属中学校）は、入学者選抜検査が1月9日（土）です",
    "sendai": "仙台市立仙台青陵中等教育学校は、検査が1月9日（土）、合格発表が1月15日（金）午後4時です",
    "shizuoka": "静岡県立高等学校中等部は、総合適性検査・作文が1月9日（土）、面接が1月10日（日）、合格者の発表が1月20日（水）です",
    "kyoto": "京都市立西京高等学校附属中学校は、適性をみる検査と面接が1月16日（土）、合格者発表が1月20日（水）です",
    "osaka": "大阪府立中学校（咲くやこの花・水都国際・富田林）は、適性検査等が1月23日（土）、合格者の発表が1月31日（日）です",
    "nara": "奈良県立国際中学校は、適性検査が1月30日（土）・31日（日）、合格者の発表が2月4日（木）です",
    "okayama": "岡山県立中学校・中等教育学校（岡山操山・倉敷天城・津山・岡山大安寺）は、適性検査・面接が1月9日（土）で、結果は1月22日（金）までに通知されます",
    "hiroshima": "広島県立広島中学校・三次中学校は、適性検査が1月17日（日）、合格発表が1月21日（木）です",
    "fukuoka": "福岡県立中学校・中等教育学校は、面接・適性検査・作文が1月10日（日）、結果発表が1月19日（火）です",
}
PAGES = {
    "tokyo": ["tokyo-tama", "bunkyo", "setagaya", "shibuya", "nerima", "hachioji", "machida", "tokyo-taimen"],
    "kanagawa": ["yokohama-kawasaki", "fujisawa", "sagamihara"],
    "chiba": ["chiba", "funabashi", "ichikawa", "kashiwa", "matsudo"],
    "saitama": ["saitama-omiya", "kawagoe", "kawaguchi"],
    "aichi": ["nagoya", "okazaki", "toyohashi", "toyota"],
    "akita": "秋田県立中学校（大館国際情報学院・秋田南高中等部・横手清陵学院）は、2026年12月19日（土）に検査を終え、選抜結果通知書の郵送が1月6日（水）です",
    "fukushima": "福島県立中学校（安積・会津学鳳・ふたば未来学園）は、適性検査・面接が1月9日（土）、合格者の発表が1月19日（火）午後4時からです",
    "ibaraki": "茨城県立中学校・中等教育学校は、選抜検査が1月9日（土）、合格者の発表が1月21日（木）です",
    "tochigi": "栃木県立中学校・中等教育学校は、検査が1月9日（土）、選考結果の発表が1月14日（木）です",
    "akita": ["akita"],
    "fukushima": ["fukushima", "koriyama"],
    "ibaraki": ["ibaraki", "tsukuba"],
    "tochigi": ["utsunomiya"],
    "gunma": "群馬県立中等教育学校は、本検査が1月23日（土）、選抜結果の発表が2月3日（水）です",
    "shiga": "滋賀県立中学校（河瀬・守山・水口東）は、検査が1月9日（土）、入学許可予定者の発表が1月20日（水）午後3時です",
    "nagasaki": "長崎県立中学校（長崎東・佐世保北・諫早高校附属）は、適性検査・作文・面接が1月10日（日）で、結果は1月18日（月）までに通知されます",
    "gunma": ["gunma", "takasaki"],
    "shiga": ["shiga"],
    "nagasaki": ["nagasaki"],
    "ehime": "愛媛県立中等教育学校は、適性検査等が1月9日（土）、入学予定者の発表が1月15日（金）です",
    "saga": "佐賀県立中学校は、適性検査等が1月16日（土）、合格者の発表が1月27日（水）です",
    "ehime": ["ehime"],
    "saga": ["saga"],
    "miyazaki": "宮崎県立の3校（五ヶ瀬中等教育学校・宮崎西高等学校附属中学校・都城泉ヶ丘高等学校附属中学校）は、入学者選抜検査が1月9日（土）です",
    "miyazaki": ["miyazaki"],
    "sendai": ["sendai"],
    "shizuoka": ["shizuoka", "hamamatsu"],
    "kyoto": ["kyoto"],
    "osaka": ["osaka", "sakai", "suita"],
    "nara": ["nara"],
    "okayama": ["okayama", "kurashiki"],
    "hiroshima": ["hiroshima", "fukuyama"],
    "fukuoka": ["fukuoka", "kitakyushu", "kurume"],
}


def para(pref: str) -> str:
    return (f"{A}<p>2027年度（令和9年度）入学の公立中高一貫校のうち、{TEXT[pref]}（教育委員会の発表で2027年1月1日に確認）。"
            f"ほかの地域の日程は{LINK}にまとめています。</p>{B}")


def main() -> int:
    ap = argparse.ArgumentParser(); ap.add_argument("--check", action="store_true"); a = ap.parse_args()
    n = 0; miss = []
    for pref, slugs in PAGES.items():
        for s in slugs:
            p = PUB / "area" / s / "index.html"
            if not p.exists():
                miss.append(s); continue
            raw = p.read_text(encoding="utf-8")
            blk = para(pref)
            if A in raw:
                i = raw.find(A); j = raw.find(B, i) + len(B)
                if raw[i:j] == blk:
                    continue
                new = raw[:i] + blk + raw[j:]
            else:
                k = raw.find(AFTER)
                if k < 0:
                    miss.append(s); continue
                k += len(AFTER)
                new = raw[:k] + blk + raw[k:]
            n += 1
            if not a.check:
                p.write_text(bump(new), encoding="utf-8")
    print(f"d165 area_ikkan_sched: {'未適用' if a.check else '更新'} {n}ページ" + (f" 位置なし{miss}" if miss else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
