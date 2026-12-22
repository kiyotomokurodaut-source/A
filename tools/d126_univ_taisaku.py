#!/usr/bin/env python3
"""d126（2026-12-22）: 「〇〇大学 対策」の受け皿づくりと保護者向けの訴求。

1. 大学別ページ（/specialty/<大学>/、168本）の題名を「〇〇大学対策の塾｜…｜黒田塾」に。
   これまでの題名は先頭が大学名だけ（「明治大学｜明治受験の個別指導・対策｜黒田塾」）で、
   「明治大学 対策」の2語が題名の頭で並んでいなかった。「対策の塾」とすることで
   「〇〇大学 塾」（r420 が GSC で拾った語）も同じ題名で受ける。2つ目の区切りは各ページの
   既存の文言を残し、重複する「・対策」「・専門対策」だけ落とす。
   生成元（r148_title_reform など tools/*.py）の古い題名も同じ文字列で置き換える。
2. 同じ168本の「よくある質問」の直前に、保護者向けの節を1つ足す。
   費用（料金ページの公開値）・進み具合の共有・方式と併願の3点に絞り、
   大学名・学部別ページの本数・推薦ページの有無をページごとに差し込む。
   新しい数値や条件は作らない（料金・面談・返信の条件は /pricing/・/faq/ の既存記載のみ）。
3. /for-parents/ の「保護者が確認する項目」表に、サイト内で既に公開している条件を足す
   （授業時間・教材費・送迎・振替/解約/休会・連絡手段・個人情報・紹介）。
   途中解約の返金は本人の回答（2026-12-23「週で割って月額の何割かを返金」）で追加。
   兄弟割・三者面談・緊急時の連絡などの未公開の条件は足さない（本人に確認中）。

使い方:
    python3 tools/d126_univ_taisaku.py           # 適用
    python3 tools/d126_univ_taisaku.py --check   # 未適用があれば 1（書き込みなし）
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import d114_fix as D  # noqa: E402

SPEC = D.PUBLIC / "specialty"
SKIP = {"kokkouritsu", "icu"}
TODAY = "2026-12-23"
TODAY_JA = "2026年12月23日"
LINE = "https://lin.ee/VKV65IQ"
GENERATORS = sorted((ROOT / "tools").glob("*.py"))

P_MARK, P_END = "<!-- d126:parents -->", "<!-- /d126:parents -->"
FAQ_ANCHOR = '<section id="faq">'


def bump(raw: str) -> str:
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                 f'<meta content="{TODAY}" name="last-modified"/>', raw)
    raw = re.sub(r'<meta name="last-modified" content="\d{4}-\d{2}-\d{2}">',
                 f'<meta name="last-modified" content="{TODAY}">', raw)
    raw = re.sub(r'"dateModified":\s*"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{TODAY}"', raw)
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" property="article:modified_time"/>',
                 f'<meta content="{TODAY}" property="article:modified_time"/>', raw)
    raw = re.sub(r'<meta property="article:modified_time" content="\d{4}-\d{2}-\d{2}">',
                 f'<meta property="article:modified_time" content="{TODAY}">', raw)
    raw = re.sub(r'(更新日：\s*)<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JA}</time>', raw)
    return raw


def hubs() -> list[tuple[str, str, str]]:
    """(slug, 現在の題名, 大学名)。題名の先頭が大学名だけのページ。"""
    out = []
    for d in sorted(SPEC.iterdir()):
        f = d / "index.html"
        if d.name in SKIP or not f.exists():
            continue
        t = D.title_of(f.read_text(encoding="utf-8")) or ""
        head = t.split("｜")[0]
        if "対策" in head and P_MARK not in f.read_text(encoding="utf-8"):
            continue
        u = re.sub(r"の塾$", "", re.sub(r"対策の塾$", "", head))
        if re.search(r"(大学|大学校)$", u):
            out.append((d.name, t, u))
    return out


def new_title(old: str, u: str) -> str:
    parts = old.split("｜")
    mid = parts[1] if len(parts) >= 3 else ""
    mid = re.sub(r"・(専門)?対策$", "", mid)
    t = f"{u}対策の塾｜{mid}｜黒田塾" if mid else f"{u}対策の塾｜黒田塾"
    if len(t) > 40:
        t = f"{u}対策の塾｜黒田塾"
    return t


def parents_block(slug: str, u: str, raw: str) -> str:
    fac = re.search(r'<!-- s82b:faculty-links:start --><section id="([^"]+)">(.*?)</section>', raw, re.S)
    n_fac = 0
    if fac:
        n_fac = len(set(re.findall(rf'href="/specialty/{re.escape(slug)}-[a-z0-9-]+/"', fac.group(2))))
    suisen = None
    for cand in (f"{slug}-suisen", re.sub(r"-daigaku$", "", slug) + "-suisen"):
        if f'href="/specialty/{cand}/"' in raw and (SPEC / cand / "index.html").exists():
            suisen = cand
            break
    haiten = any("配点" in h for h in re.findall(r"<h2[^>]*>(.*?)</h2>", raw))
    what = "このページの配点の表" if haiten else "受ける学部の入試科目"
    third = f"{u}は、受ける学部・方式・日程によって科目と配点が変わることがあります。"
    if fac and n_fac:
        third += f'学部ごとの違いは<a href="#{fac.group(1)}">{u}の学部別の対策ページ（{n_fac}本）</a>で確かめられます。'
    if suisen:
        third += f'推薦・総合型も考えるなら、<a href="/specialty/{suisen}/">{u}の推薦・総合型の対策</a>と一般選抜を並べて決めてください。'
    third += "受ける学部と方式は、出願の前にご家庭でも共有しておくと安心です。"
    return (
        f'{P_MARK}<section id="d126-parents"><h2>保護者の方へ：{u}の受験で、ご家庭が先に確認したい3点</h2>'
        f'<p class="s58-island">{u}志望のご家庭が先に確認したいのは、'
        "費用の見通し・進み具合の共有・方式と併願の3点です。</p><ol>"
        "<li><strong>費用の見通し</strong>：黒田塾の継続受講は月額20,000円〜120,000円（税込・月4セット）の5プランで、"
        f"入塾金はありません。料金は志望校によって変わりません。{what}を見て、苦手科目にかける期間を先に見積もると、"
        '何か月・どのプランが要るかが決まります。年間の見通しは<a href="/for-parents/#cost-plan">保護者の方へ（費用の見通し）</a>にまとめています。</li>'
        "<li><strong>進み具合の共有</strong>：毎週の面談で決めた計画と、答案添削の結果を共有します。"
        "共有の方法（テキスト・写真・通話）と頻度は面談で決めます。LINEの返信は原則24時間以内です。</li>"
        f"<li><strong>方式と併願</strong>：{third}</li></ol>"
        "<p>保護者様だけのご相談もできます（無料・45分・オンライン。お子さまの面談は保護者様の同席が必須です）。"
        f'<a href="{LINE}" target="_blank" rel="noopener">LINEで無料相談する</a> ／ '
        '<a href="/for-parents/">保護者の方への案内を読む</a></p></section>'
        f"{P_END}\n"
    )


def fix_hubs(w: D.W) -> None:
    changed: dict[str, str] = {}
    for slug, old, u in hubs():
        f = SPEC / slug / "index.html"
        raw = w.read(f)
        new = raw
        nt = new_title(old, u)
        if old != nt:
            new = D.replace_title(new, old, nt)
            changed[old] = nt
        block = parents_block(slug, u, new)
        if P_MARK in new:
            new = re.sub(re.escape(P_MARK) + r".*?" + re.escape(P_END) + r"\n?", lambda m: block, new, flags=re.S)
        elif new.count(FAQ_ANCHOR) == 1:
            new = new.replace(FAQ_ANCHOR, block + FAQ_ANCHOR, 1)
        else:
            print(f"  （差し込み位置なし）{slug}")
        if new != raw:
            w.put(f, bump(new), "大学別ページ")
    if not changed:
        return
    for g in GENERATORS:
        if g.name.startswith("d126_"):
            continue
        raw = w.read(g)
        new = raw
        for old, nt in changed.items():
            new = new.replace(f'"{old}"', f'"{nt}"').replace(f"'{old}'", f"'{nt}'")
        if new != raw:
            w.put(g, new, "題名（生成元）")
    for f in sorted(D.PUBLIC.rglob("index.html")):
        raw = w.read(f)
        new = raw
        for old, nt in changed.items():
            new = new.replace(f">{old}<", f">{nt}<")
        if new != raw:
            w.put(f, new, "一覧の題名")


ROWS = [
    ("授業と面談", "授業は1回60分、面談は1回30分。ビデオ通話またはテキストで行う", "/pricing/", "料金ページ"),
    ("教材費", "面談を含むプランはオーダーメイド教材の制作費を含む。市販教材の購入費は実費。授業のみプランの教材の扱いは契約前に確認する", "/pricing/", "料金ページ"),
    ("送迎", "標準はオンライン受講のため送迎は不要（東京都内の対面授業・出講は応相談）", "/pricing/", "料金ページ"),
    ("振替・解約・休会", "条件は契約前に文書でお渡しする。口頭の説明だけで契約を進めない", "/pricing/", "料金ページ"),
    ("途中解約の返金", "月の途中でやめる場合は、月額を週（月4セット）で割って計算し、受講していない週の分を返金する", "/contact/", "相談の流れ"),
    ("連絡手段", "公式LINE（返信は原則24時間以内）と電話（月〜金10:00〜21:00／土10:00〜18:00／日曜休み）", "/contact/", "相談の流れ"),
    ("個人情報", "利用目的・管理方法・第三者提供の考え方をプライバシーポリシーで公開している", "/privacy/", "プライバシーポリシー"),
    ("紹介", "紹介した方・紹介された方それぞれへの特典と条件を公開している", "/referral/", "紹介プログラム"),
]
R_MARK, R_END = "<!-- d126:rows -->", "<!-- /d126:rows -->"
R_ANCHOR = '</tbody></table></div><p class="fine-print">表の数値・条件は黒田塾の公開情報'


def fix_parents(w: D.W) -> None:
    f = D.PUBLIC / "for-parents" / "index.html"
    raw = w.read(f)
    rows = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td><a href="{c}">{d}</a></td></tr>' for a, b, c, d in ROWS)
    block = f"{R_MARK}{rows}{R_END}"
    if R_MARK in raw:
        new = re.sub(re.escape(R_MARK) + r".*?" + re.escape(R_END), lambda m: block, raw, flags=re.S)
    elif raw.count(R_ANCHOR) == 1:
        new = raw.replace(R_ANCHOR, block + R_ANCHOR, 1)
    else:
        print("  （for-parents の表の位置なし）")
        return
    if new != raw:
        w.put(f, bump(new), "保護者の表")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    w = D.W(a.check)
    for step in (fix_hubs, fix_parents):
        step(w)
        if not a.check:
            for p, s in w.changed.items():
                p.write_text(s, encoding="utf-8")
            w.changed.clear()
    print(f"d126 univ_taisaku: {'未適用 ' + str(len(w.changed)) + '件' if a.check else '完了'}")
    return 1 if a.check and w.changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
