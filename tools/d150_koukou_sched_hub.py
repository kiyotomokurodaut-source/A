#!/usr/bin/env python3
"""d150: 高校受験ハブ（/koukou-juken/）に、2027年度（令和9年度）公立高校入試の主な日程を都道府県別の一覧で載せる。
各県の日付は d140_section_data.py の県別日程表（各教育委員会の公式発表で確認済み）からの抜き出しで、
抜き出した日付が県別ページの表に実在するかを毎回照合する。冪等。--check で未適用数だけ数える。"""
from __future__ import annotations
import argparse
import sys
from pathlib import Path
import sys as _sys
_sys.path.insert(0, str(Path(__file__).resolve().parent))
from d131_guides_enrich import bump  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from d140_section_data import PAGES  # noqa: E402

PUB = Path(__file__).resolve().parent.parent / "public"
MS, ME = "<!-- d150:sched -->", "<!-- /d150:sched -->"
ANCHOR = "<!-- d146:hub -->"

# (slug, 表示名, 一般選抜などの学力検査, 合格発表) 北から順
ROWS = [
    ("hokkaido", "北海道", "3月3日（水）", "3月16日（火）"),
    ("aomori", "青森県", "3月4日（木）", "3月12日（金）"),
    ("iwate", "岩手県", "3月4日（木）・5日（金）", "3月15日（月）"),
    ("miyagi", "宮城県", "3月3日（水）", "3月15日（月）"),
    ("akita", "秋田県", "3月4日（木）", "3月12日（金）"),
    ("yamagata", "山形県", "3月7日（日）", "3月17日（水）"),
    ("fukushima", "福島県", "3月3日（水）", "3月15日（月）"),
    ("ibaraki", "茨城県", "2月25日（木）", "3月11日（木）"),
    ("tochigi", "栃木県", "2月24日（水）", "3月12日（金）"),
    ("gunma", "群馬県", "2月16日（火）・17日（水）", "3月3日（水）"),
    ("saitama", "埼玉県", "2月25日（木）", "3月5日（金）"),
    ("chiba", "千葉県", "2月16日（火）・17日（水）", "3月2日（火）"),
    ("tokyo", "東京都", "2月21日（日）", "3月1日（月）"),
    ("kanagawa", "神奈川県", "2月16日（火）", "2月26日（金）"),
    ("yamanashi", "山梨県", "3月3日（水）・4日（木）", "3月11日（木）"),
    ("nagano", "長野県", "3月9日（火）", "3月18日（木）"),
    ("niigata", "新潟県", "2月25日（木）・26日（金）", "3月8日（月）"),
    ("toyama", "富山県", "3月9日（火）・10日（水）", "3月18日（木）"),
    ("ishikawa", "石川県", "3月9日（火）・10日（水）", "3月17日（水）"),
    ("fukui", "福井県", "2月18日（木）・19日（金）", "3月3日（水）"),
    ("gifu", "岐阜県", "3月3日（水）", "3月12日（金）"),
    ("shizuoka", "静岡県", "3月3日（水）・4日（木）", "3月12日（金）"),
    ("aichi", "愛知県", "2月24日（水）", "3月8日（月）"),
    ("mie", "三重県", "3月9日（火）", "3月16日（火）"),
    ("shiga", "滋賀県", "3月3日（水）", "3月11日（木）"),
    ("kyoto", "京都府", "2月18日（木）（前期選抜）", "3月5日（金）"),
    ("osaka", "大阪府", "3月10日（水）", "3月18日（木）"),
    ("nara", "奈良県", "2月24日（水）・25日（木）", "3月8日（月）"),
    ("wakayama", "和歌山県", "3月10日（水）", "3月18日（木）"),
    ("tottori", "鳥取県", "3月4日（木）", "3月15日（月）"),
    ("okayama", "岡山県", "3月9日（火）", "3月17日（水）"),
    ("hiroshima", "広島県", "2月24日（水）から（26日は予備日）", "3月8日（月）"),
    ("shimane", "島根県", "3月3日（水）", "3月12日（金）"),
    ("yamaguchi", "山口県", "3月9日（火）", "3月16日（火）"),
    ("tokushima", "徳島県", "3月3日（水）", "3月13日（土）"),
    ("ehime", "愛媛県", "3月4日（木）・5日（金）", "3月18日（木）"),
    ("fukuoka", "福岡県", "3月9日（火）", "3月18日（木）"),
    ("saga", "佐賀県", "3月2日（火）・3日（水）", "3月10日（水）"),
    ("nagasaki", "長崎県", "2月16日（火）・17日（水）", "3月4日（木）"),
    ("kumamoto", "熊本県", "3月4日（木）・5日（金）", "3月12日（金）"),
    ("oita", "大分県", "3月3日（水）・4日（木）", "3月12日（金）"),
    ("miyazaki", "宮崎県", "3月3日（水）・4日（木）", "3月17日（水）"),
    ("kagoshima", "鹿児島県", "3月3日（水）・4日（木）", "3月12日（金）"),
    ("okinawa", "沖縄県", "3月3日（水）・4日（木）", "3月17日（水）"),
]


def verify() -> None:
    import re
    bad = []
    for slug, name, test, ann in ROWS:
        html = PAGES.get(f"koukou-juken/pref-{slug}", "")
        if f"<h2>{name}の2027年度" not in html:
            bad.append(f"{slug}: 県別の日程表がない")
            continue
        for part in (test, ann):
            for d in re.findall(r"\d{1,2}月\d{1,2}日（.）", part):
                if d not in html:
                    bad.append(f"{slug}: {d} が県別の表にない")
    if bad:
        raise SystemExit("d150 照合エラー:\n" + "\n".join(bad))


def body() -> str:
    trs = "".join(
        f'<tr><th scope="row"><a href="/koukou-juken/pref-{s}/">{n}</a></th><td>{t}</td><td>{a}</td></tr>'
        for s, n, t, a in ROWS)
    return MS + f"""<section id="kouritsu-nittei-2027"><h2>2027年度（令和9年度）公立高校入試の主な日程（都道府県別）</h2>
<p>{len(ROWS)}都道府県について、一般選抜（県によって呼び方が違い、一般入学者選抜・後期選抜・第一次募集などと呼ばれます）の学力検査日と合格発表日を、各教育委員会の公式発表で確かめて並べました（2026年12月31日時点）。推薦・特色選抜の日程や追検査、発表の時刻は、県名のリンク先の各ページにまとめています。</p>
<div class="table-scroll"><table class="guide-table"><caption>2027年度 公立高校入試の学力検査日と合格発表日（都道府県別）</caption><thead><tr><th scope="col">都道府県</th><th scope="col">学力検査（一般選抜など）</th><th scope="col">合格発表</th></tr></thead><tbody>{trs}</tbody></table></div>
<p>学力検査が2月中旬の県と3月上旬の県では、私立高校の入試からの間隔が大きく違います。自分の県の日程から逆算して、過去問を解き始める時期を決めてください。日程は変更されることがあるため、出願の前に必ず教育委員会の発表と志望校の案内で確かめてください。ここにない県は、公式の日程を確かめられしだい追加します。</p>
</section>
""" + ME + "\n"


FAQ_MS, FAQ_ME = "<!-- d150:faq -->", "<!-- /d150:faq -->"
FAQ_Q = "2027年度の公立高校入試の学力検査はいつですか？"


def faq_answer() -> str:
    import re
    firsts = []
    for slug, name, test, ann in ROWS:
        m = re.match(r"(\d{1,2})月(\d{1,2})日（(.)）", test)
        firsts.append(((int(m.group(1)), int(m.group(2))), m.group(0), name))
    lo = min(f[0] for f in firsts)
    hi = max(f[0] for f in firsts)
    lo_names = "・".join(f[2] for f in firsts if f[0] == lo)
    hi_names = "・".join(f[2] for f in firsts if f[0] == hi)
    lo_d = next(f[1] for f in firsts if f[0] == lo)
    hi_d = next(f[1] for f in firsts if f[0] == hi)
    return (f"都道府県によって違います。2026年12月29日・31日に各教育委員会の発表で確かめた{len(ROWS)}都道府県では、"
            f"一般選抜などの学力検査が最も早く始まるのは{lo_names}の{lo_d}、最も遅く始まるのは{hi_names}の{hi_d}です。"
            f"都道府県別の学力検査日と合格発表日は、このページの日程一覧にまとめています。")


def add_faq(raw: str) -> str:
    import json
    import re
    ans = faq_answer()
    item = (FAQ_MS + f'<div class="faq-item"><h3>Q. {FAQ_Q}</h3><p>{ans}</p></div>' + FAQ_ME)
    if FAQ_MS in raw:
        i, j = raw.index(FAQ_MS), raw.index(FAQ_ME) + len(FAQ_ME)
        raw = raw[:i] + item + raw[j:]
    else:
        h = raw.index("<h2>よくある質問（FAQ）</h2>")
        end = raw.index("</section>", h)
        raw = raw[:end] + "\n" + item + raw[end:]

    def fix_ld(m: re.Match) -> str:
        js = m.group(1)
        d = json.loads(js)
        seps = next((sp for sp in ((",", ":"), (", ", ": ")) if json.dumps(d, ensure_ascii=False, separators=sp) == js), None)
        if seps is None:
            return m.group(0)
        changed = False
        for n in d.get("@graph", [d]) if isinstance(d, dict) else []:
            if isinstance(n, dict) and n.get("@type") == "FAQPage":
                q = {"@type": "Question", "name": FAQ_Q, "acceptedAnswer": {"@type": "Answer", "text": ans}}
                ents = [e for e in n["mainEntity"] if e.get("name") != FAQ_Q]
                ents.append(q)
                n["mainEntity"] = ents
                changed = True
        if not changed:
            return m.group(0)
        return m.group(0).replace(js, json.dumps(d, ensure_ascii=False, separators=seps))

    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix_ld, raw, flags=re.S)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    verify()
    path = PUB / "koukou-juken" / "index.html"
    raw = path.read_text(encoding="utf-8")
    b = body()
    if MS in raw:
        i, j = raw.index(MS), raw.index(ME) + len(ME) + 1
        new = raw[:i] + b + raw[j:]
    elif ANCHOR in raw:
        new = raw.replace(ANCHOR, b + ANCHOR, 1)
    else:
        raise SystemExit("d150: 差し込み位置が見つからない")
    new = add_faq(new)
    if FAQ_Q not in new.split("</head>")[0]:
        raise SystemExit("d150: FAQの構造化データに追加できなかった")
    changed = int(new != raw)
    if changed:
        new = bump(new)
    if changed and not a.check:
        path.write_text(new, encoding="utf-8")
    print(f"d150 koukou_sched_hub: {'未適用' if a.check else '更新'} {changed}ページ（{len(ROWS)}都道府県）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
