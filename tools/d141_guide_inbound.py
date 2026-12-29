#!/usr/bin/env python3
"""d141: 被リンクが5本未満の学習ガイドへ、内容の近いページから文脈リンクを足す。

リンク元ページの本文末（</main> の直前）に「この話題の学習ガイド」ブロックを1つ置く。
同じページに複数のガイドを割り当てた場合は1ブロックにまとめる。冪等（--check で差分のみ表示）。
"""
from __future__ import annotations
import argparse, re
from pathlib import Path

PUB = Path(__file__).resolve().parent.parent / "public"

# ガイド → リンク元（public からの相対ディレクトリ）
MAP: dict[str, list[str]] = {
    "aochart-vs-kisoseiko": ["specialty/march-sugaku", "specialty/kankandoritsu-sugaku", "specialty/seisei-meigaku-sugaku", "kyotsu/suugaku-1a"],
    "chiri-toukei-yomikata": ["kyotsu/chiri", "specialty/kyodai-chiri", "specialty/nagoya-chiri", "specialty/hokudai-chiri"],
    "daigaku-gakubu-erabikata": ["university-exam", "for-parents", "specialty/zenkoku-daigaku-ichiran"],
    "eigo-chobun-sokudoku-step": ["specialty/march-eigo", "specialty/kankandoritsu-eigo", "specialty/seisei-meigaku-eigo", "kyotsu/eigo-reading"],
    "eigo-yoyaku-kotsu": ["specialty/todai-eigo", "specialty/kyodai-eigo", "specialty/hitotsubashi-shogaku-eigo"],
    "eitango-tanki-kioku": ["kyotsu/eigo", "specialty/march-eigo", "specialty/kankandoritsu-eigo", "specialty/shizuoka-eigo"],
    "gendaibun-kijutsu-kotsu": ["specialty/todai-kokugo", "specialty/kyodai-kokugo", "specialty/nagoya-kokugo", "specialty/osaka-kouritsu-kokugo"],
    "jiyuu-eisakubun-kakikata": ["specialty/kyushu-eigo", "specialty/osaka-eigo", "specialty/tohoku-eigo", "specialty/kagoshima-eigo"],
    "kakomon-todokanai-gyakuten": ["specialty/march-gokakusaiteiten", "university-exam", "kyotsu/shiboukou-henkou-handan"],
    "kankandoritsu-heigan-senryaku": ["specialty/kankandoritsu", "specialty/kansai", "specialty/kankandoritsu-juku"],
    "kyudai-niji-1kagetsu": ["specialty/kyushu", "specialty/kyushu-eigo", "specialty/kyushu-sugaku" if (PUB / "specialty/kyushu-sugaku").exists() else "specialty/kyushu-keizai-sugaku"],
    "nihonshi-ronjutsu-kotsu": ["specialty/kyodai-nihonshi", "specialty/hokudai-nihonshi", "specialty/tohoku-nihonshi", "specialty/kyushu-nihonshi"],
    "nittokomasen-goukaku-strategy": ["specialty/nitto-sankin-hoshiki", "specialty/hensachi-45-karano-daigaku", "specialty/march"],
    "sekaishi-tateyoko-benkyoho": ["specialty/kyodai-sekaishi", "specialty/hokudai-sekaishi", "specialty/tohoku-sekaishi", "specialty/kyushu-sekaishi"],
    "akahon-itsukara-tsukaikata": ["university-exam", "specialty/march-gokakusaiteiten"],
    "chiba-daigaku-niji-1kagetsu": ["specialty/chiba", "specialty/chiba-eigo"],
    "handai-niji-1kagetsu": ["specialty/osaka", "specialty/osaka-eigo"],
    "hitotsubashi-niji-1kagetsu": ["specialty/hitotsubashi", "specialty/hitotsubashi-shogaku-eigo"],
    "jochi-march-hikaku": ["specialty/march", "specialty/march-eigo"],
    "kanazawa-daigaku-niji-1kagetsu": ["specialty/kanazawa-daigaku", "specialty/kanazawa-eigo"],
    "kobedai-niji-1kagetsu": ["specialty/kobe", "specialty/kobe-eigo"],
    "kobun-tango-tagigo": ["kyotsu/kobun", "specialty/march-kobun"],
    "kokkouritsu-chihou-erabikata": ["specialty/kyushu-okinawa-kokkouritsu-juku", "specialty/ehime-eigo", "specialty/gunma-eigo"],
    "kumamoto-daigaku-niji-1kagetsu": ["specialty/kumamoto", "specialty/kumamoto-eigo"],
    "kyodai-niji-1kagetsu": ["specialty/kyodai", "specialty/kyodai-eigo"],
    "meidai-niji-1kagetsu": ["specialty/nagoya", "specialty/nagoya-sugaku"],
    "naishinten-agekata-teikitest": ["junior-high-exam", "koukou-juken/pref-tokyo", "koukou-juken/pref-aichi"],
    "niigata-daigaku-niji-1kagetsu": ["specialty/niigata", "specialty/niigata-eigo"],
    "okayama-daigaku-niji-1kagetsu": ["specialty/okayama", "specialty/okayama-eigo"],
    "sankinkoryu-goukaku-strategy": ["specialty/sankinkoryu", "specialty/nitto-sankin-hoshiki"],
    "shouronbun-kakikata-kihon": ["specialty/march-shoronbun", "specialty/igakubu-shouronbun"],
    "sisutan-vs-target1900": ["kyotsu/eigo", "specialty/seisei-meigaku-eigo"],
    "todai-chihou-kouritsu": ["specialty/todai", "online-juku/todai"],
    "todai-shinfuri-kiso": ["specialty/todai-kyoyo", "specialty/todai"],
}

MARK_S, MARK_E = "<!-- d141:guides -->", "<!-- /d141:guides -->"


def title_of(slug: str) -> str:
    raw = (PUB / "study-guides" / slug / "index.html").read_text(encoding="utf-8")
    t = re.search(r"<title>([^<]+)</title>", raw).group(1)
    return re.split(r"\s*[|｜]\s*黒田塾", t)[0].strip()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    by_src: dict[str, list[str]] = {}
    for g, srcs in MAP.items():
        for s in srcs:
            by_src.setdefault(s, []).append(g)
    changed = missing = 0
    for src, guides in sorted(by_src.items()):
        path = PUB / src / "index.html"
        if not path.exists():
            print(f"  （ページなし）{src}")
            missing += 1
            continue
        raw = path.read_text(encoding="utf-8")
        PAT = re.compile(re.escape(MARK_S) + r".*?" + re.escape(MARK_E) + r"\n?", re.S)
        body = PAT.sub("", raw)
        items = [g for g in guides if f'href="/study-guides/{g}/"' not in body]
        if items:
            lis = "".join(f'<li><a href="/study-guides/{g}/">{title_of(g)}</a></li>' for g in items)
            chunk = (f'{MARK_S}<section class="d141-guides"><h2>この話題の学習ガイド</h2>'
                     f'<p>このページの内容とあわせて読むと、勉強の進め方を具体的にできるガイドです。</p>'
                     f'<ul>{lis}</ul></section>{MARK_E}\n')
        else:
            chunk = ""
        if PAT.search(raw):
            new = PAT.sub(lambda _m: chunk, raw, count=1)
        else:
            new = body
        if chunk and not PAT.search(raw):
            for anchor in ("</article>\n</main>", "</article></main>", "</main>"):
                if anchor in new:
                    new = new.replace(anchor, chunk + anchor, 1)
                    break
        if new != raw:
            changed += 1
            if not a.check:
                path.write_text(new, encoding="utf-8")
    print(f"d141 guide_inbound: 更新 {changed}ページ（リンク元 {len(by_src)}・欠け {missing}）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
