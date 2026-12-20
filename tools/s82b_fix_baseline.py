#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第82弾: origin/main の先行公開分（r350〜r356g）に残っていた監査指摘を補完する。

    python3 tools/s82b_fix_baseline.py            # 適用（冪等）
    python3 tools/s82b_fix_baseline.py --check    # 未適用件数の確認だけ

対象（origin/main 969 URL 時点で FAIL / WARN だったもの）:
  * 中盤 CTA（#70 FAIL）: 新規32ページ（学部別16・小論文8・学習ガイド8）に r27:cro-mid を設置
  * 相談テンプレ（#72 WARN）: 同じ24ページに oaMessage の文言プリフィルを設置
  * 学習ガイド8本の補完: 質問形式の見出し（#26）・本文3,000字（deep #125）・
    学習ガイド同士の関連リンク3本以上（#77）
  * 題名幅（deep #121）: 66超の4ページを短縮
  * 更新日の三重一致（deep #115）: tokyo-rika / tokyo-toritsu の meta を JSON-LD に合わせる
  * Cache-Control（deep #107）: 新規JSアセットにルール追加（public/_headers）
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
TODAY = "2026-12-20"
OA_BASE = "https://line.me/R/oaMessage/%40670gzfpd/?"

# --------------------------------------------------------------------------- #
# 1. 中盤CTA（r27:cro-mid）
# --------------------------------------------------------------------------- #
MID_SLUGS_SPECIALTY = [
    "aoyama-keizai", "aoyama-kokusai-seikei", "chuo-hogaku", "chuo-keizai",
    "doshisha-keizai", "doshisha-shogaku", "hosei-hogaku", "hosei-keizai",
    "meiji-hogaku", "meiji-keiei", "meiji-seikei", "rikkyo-bungaku",
    "rikkyo-keiei", "ritsumeikan-keiei", "sophia-gaikokugo", "sophia-sogo-ningen",
]
# 小論文8ページは既に r27-cta セクションを持っているので、マーカーで囲む
MID_SLUGS_SHORONBUN = [
    "hitotsubashi-shoronbun", "icu-shoronbun", "kobe-shoronbun", "kyushu-shoronbun",
    "osaka-kouritsu-shoronbun", "sophia-shoronbun", "tsukuba-shoronbun",
    "yokohama-kokuritsu-shoronbun",
]
MID_SLUGS_GUIDES = [
    "igakubu-heigan", "joshi-dai-heigan", "kokuritsu-shiritsu-heigan",
    "kyotsu-tokuten-ichiran", "march-heigan", "sokei-march-heigan",
    "sophia-march-heigan", "teidai-chiho-heigan",
]

# 学習ガイド8本の補完（質問見出し・本文・関連リンク）
GUIDE_EXTRAS = {
    "igakubu-heigan": {
        "h2": "医学部の併願は、理科の演習時間をどう配分すると崩れにくい？",
        "paras": [
            "医学部の併願は、試験日程が増えるほど理科2科目の演習時間が圧迫されます。"
            "国公立医学部の前期・後期と私立医学部の複数日程を全部受ける前提で組むと、"
            "共通テスト対策と二次の記述対策がぶつかり、どちらも仕上がりません。"
            "まず共通テストで必要な得点率を確認し、二次の理科は学校・予備校の演習を週の計画に先に置き、"
            "英語・数学・面接の準備を黒田塾で担当する分担を前提に組みます。",
            "医学部の対策は、志望校の配点比率を確認してから「共通テストで稼ぐ」「二次で稼ぐ」のどちらを軸にするかを決めます。"
            "併願校を増やす場合は、同じ教科の演習を共有できる大学を並べ、試験日が連続しないよう隔週で組むと崩れにくくなります。"
            "黒田塾では、東大教育学部卒の塾長が面談と答案添削を担当し、理科の進み具合も含めて週単位で計画を見直します。",
        ],
        "related": [
            ("/specialty/igakubu-juku/", "医学部に強い塾"),
            ("/specialty/igakubu-kokkouritsu/", "国公立医学部の対策"),
            ("/specialty/igakubu-shiritsu/", "私立医学部の対策"),
            ("/specialty/igakubu-buntan/", "医学部受験の分担型対策"),
        ],
    },
    "joshi-dai-heigan": {
        "h2": "女子大学の併願は、どの科目を共通化すると負担が減る？",
        "paras": [
            "女子大学の併願は、英語と国語の出来がほぼすべての大学で共通して問われるため、"
            "この2科目を同じ教材で仕上げると対策の負担が大きく減ります。"
            "津田塾大学・東京女子大学・日本女子大学は、英語の扱いや共通テスト利用の有無が大学ごとに違うため、"
            "英語の配点と外部検定の換算条件を先に並べて確認します。",
            "女子大学は少人数の講義や英語教育に特徴があり、募集要項で科目・配点が細かく指定されます。"
            "併願は「英語の形式が近い大学」「国語の記述量が近い大学」を軸に選び、"
            "試験日程が重ならないよう並べます。黒田塾では、志望校の過去問を同じ担当者が添削し、"
            "答案の書き方のずれを週単位で直していきます。",
        ],
        "related": [
            ("/specialty/joshi/", "女子大受験に強い塾"),
            ("/specialty/tsuda/", "津田塾大学対策"),
            ("/specialty/tokyo-joshi/", "東京女子大学対策"),
            ("/specialty/nihon-joshi/", "日本女子大学対策"),
        ],
    },
    "kokuritsu-shiritsu-heigan": {
        "h2": "国公立と私立の併願は、共通テストの自己採点後にどう振り分ける？",
        "paras": [
            "国公立大学と私立大学の併願は、共通テストの自己採点の結果で出願先を決められるようにしておくことが大切です。"
            "前期に出願する国公立大学を第一志望に置き、共通テスト利用で受けられる私立大学を複数入れておくと、"
            "自己採点が予想を下回っても出願の選択肢が残ります。私立の一般入試は日程が固まっているため、"
            "共通テスト前から出願校を絞っておく必要があります。",
            "国公立は共通テストと二次試験の配点比率が大学・学部ごとに異なり、私立は個別日程と共通テスト利用の両方があります。"
            "どちらも募集要項の配点欄が正本なので、同じ表に並べて勉強時間の配分を決めます。"
            "黒田塾では、面談で志望校の一覧を作り、共通テスト後にどの出願を選ぶかまでを最初の計画に組み込みます。",
        ],
        "related": [
            ("/specialty/kokkouritsu/", "国公立大学に強い塾"),
            ("/specialty/chihou-kokkouritsu-juku/", "地方国公立に強い塾"),
            ("/kyotsu/", "共通テスト科目別の対策"),
            ("/specialty/igakubu-kokkouritsu/", "国公立医学部の対策"),
        ],
    },
    "kyotsu-tokuten-ichiran": {
        "h2": "共通テスト得点率の目安は、志望校を決める材料としてどう使う？",
        "paras": [
            "共通テスト得点率の目安は、大学が公表する合格者の得点や過去のボーダーをもとにした目安であり、"
            "年度や方式によって変動します。一覧の数値を「この得点率を取れば合格」と受け取るのではなく、"
            "自分の模試の得点率と並べて、志望校の順番を決めるための材料として使ってください。"
            "足りていない科目がどれかを特定できれば、残りの期間で伸ばす科目を決めやすくなります。",
            "共通テストの得点率は、私立大学の共通テスト利用方式や国公立大学の足切りの判断にも使われます。"
            "同じ大学でも学部・方式ごとに目安が異なるため、志望学部の欄を確認し、"
            "個別試験の配点も合わせて見ておくことが大切です。黒田塾では、模試の結果を配点で換算し、"
            "科目ごとに必要な上乗せ点を書き出して計画を作ります。",
        ],
        "related": [
            ("/kyotsu/", "共通テスト科目別の対策"),
            ("/specialty/kyotsu-test/", "共通テスト対策"),
            ("/specialty/ashikiri/", "旧帝大の共通テスト足切り"),
            ("/study-guides/kyotsu-6weeks-student/", "共通テスト直前6週間の進め方"),
        ],
    },
    "march-heigan": {
        "h2": "MARCH同士の併願は、英語の換算方式をどう見て選ぶ？",
        "paras": [
            "MARCH同士の併願では、英語の測られ方が大学ごとに違う点に注意が必要です。"
            "立教大学は英語資格の換算や独自の英語試験の方式があり、中央大学法学部は数学を含む4教科型と3教科型が並び、"
            "法政大学はT日程やA方式で科目の数が変わります。同じ3科目でも、自分が受ける方式の配点を並べ直して"
            "から併願校を選ぶと、対策を共通化できる組み合わせが見つかります。",
            "併願校は、第一志望の学部と出題形式が近い大学を中心に、日程が連続しないよう組みます。"
            "共通テスト利用は保険として有効ですが、科目数が増える型を選ぶと個別試験の準備とぶつかるため、"
            "出願校の数は模試の安定度で決めます。黒田塾では、東大教育学部卒の塾長が志望校リストと模試の記録を並べ、"
            "科目ごとの優先順位を一緒に整理します。",
        ],
        "related": [
            ("/online-juku/march/", "MARCH受験の塾"),
            ("/specialty/march/", "MARCH塾はどこがいい？"),
            ("/specialty/march-eigo/", "MARCH英語の対策"),
            ("/study-guides/sokei-march-heigan/", "早慶とMARCHの併願"),
        ],
    },
    "sokei-march-heigan": {
        "h2": "早慶とMARCHの併願は、対策を共通化できる学部から並べる？",
        "paras": [
            "早慶とMARCHの併願は、早慶の記述量の多い出題に準備を寄せつつ、MARCHを同じ3科目で受けられる形にすると"
            "効率が上がります。早稲田大学は学部ごとに英語の形式が分かれ、慶應義塾大学は法学部・経済学部などで"
            "小論文や独自の科目構成があります。MARCH側は、早慶の準備と同じ英語・国語・地歴で受けられる学部を選びます。",
            "併願校を増やすと過去問の量が足りなくなるため、第一志望の過去問を中心に据え、"
            "形式の近い学部だけを併願に加えます。共通テスト利用は出願の保険として位置づけ、"
            "秋までに型を決めておくと直前の計画が乱れません。黒田塾では、答案の添削と週単位の計画を"
            "同じ担当者が見て、科目ごとのずれを早めに直します。",
        ],
        "related": [
            ("/online-juku/sokei/", "早慶の塾"),
            ("/specialty/march/", "MARCH塾はどこがいい？"),
            ("/specialty/waseda/", "早稲田大学に強い塾"),
            ("/specialty/keio/", "慶應義塾大学に強い塾"),
        ],
    },
    "sophia-march-heigan": {
        "h2": "上智大学とMARCHの併願は、英語の形式をどう比べて選ぶ？",
        "paras": [
            "上智大学とMARCHの併願は、英語の出題形式が近い学部を選ぶと対策を共有できます。"
            "上智大学は学部ごとに独自の英語試験やTEAP・英検などの利用方式があり、"
            "外国語学部・総合人間科学部などでは配点の構成も異なります。MARCH側も立教大学の英語資格換算や"
            "青山学院大学の個別方式など、英語の扱いが大学ごとに分かれているため、方式を並べて確認します。",
            "併願を組むときは、第一志望の上智大学の方式を確定させ、同じ英語の準備で届くMARCHの学部を選びます。"
            "日程は2月上旬に集中するため、連日受験にならないよう間隔を確認してください。"
            "黒田塾では、志望校の過去問の添削と学習計画を塾長一人が担当し、面接・小論文の準備も含めて相談できます。",
        ],
        "related": [
            ("/specialty/sophia/", "上智大学に強い塾"),
            ("/specialty/march/", "MARCH塾はどこがいい？"),
            ("/specialty/sophia-gaikokugo/", "上智大学外国語学部対策"),
            ("/specialty/sophia-sogo-ningen/", "上智大学総合人間科学部対策"),
        ],
    },
    "teidai-chiho-heigan": {
        "h2": "旧帝大と地方国公立の併願は、共通テストの配点差をどう埋める？",
        "paras": [
            "旧帝大と地方国公立の併願は、共通テストと二次試験の配点比率が大学ごとに違うため、"
            "共通テストの目標点を別々に置く必要があります。旧帝大は二次試験の配点が大きく、"
            "記述式の問題が多い一方、地方国公立大学は共通テストの比率が高い学部もあり、"
            "前期日程の科目構成も大学ごとに異なります。",
            "併願の組み方としては、旧帝大を第一志望に置き、同じ地方の国公立大学を前期・後期で受ける形が基本です。"
            "後期日程は募集人員が少なく、前期と同じ科目で受けられる大学を選ぶと対策の負担が減ります。"
            "黒田塾では、志望校の配点を表に並べ、共通テストと二次の勉強時間の配分を面談で決めます。",
        ],
        "related": [
            ("/specialty/kyutei-juku/", "旧帝大の塾"),
            ("/specialty/chihou-kokkouritsu-juku/", "地方国公立に強い塾"),
            ("/specialty/kyutei/", "旧帝大に強い塾"),
            ("/study-guides/kokuritsu-shiritsu-heigan/", "国公立と私立の併願"),
        ],
    },
}


def specialty_title(path: Path) -> str:
    raw = path.read_text(encoding="utf-8")
    m = re.search(r"<title>(.*?)</title>", raw, re.S)
    return m.group(1).strip() if m else path.parent.name


def mid_cta_block(title: str, slug: str) -> str:
    msg = (
        f"「{title}」のページを読みました。学年・志望校・いまの成績を送るので、"
        "何から手をつけるか相談したいです。"
    )
    href = OA_BASE + quote(msg, safe="")
    return (
        '<!-- r27:cro-mid:start -->'
        '<section aria-labelledby="r27-cta-title" class="r27-cta">'
        '<p class="r27-kicker">LINEで無料相談・登録1分</p>'
        '<h2 class="r27-heading" id="r27-cta-title">この内容を、自分の答案と計画で確かめる</h2>'
        '<p class="r27-lead">読んで分かったつもりになっていないかを、答案と計画で確認します。'
        "志望校にそのまま当てはめる必要はありません。</p>"
        '<ul class="r27-points"><li>無理な勧誘はしません（相談だけでも歓迎）</li>'
        "<li>東大教育学部卒の黒田が直接返信（原則24時間以内）</li>"
        "<li>学年・志望校・模試の結果を送るだけで、学習の優先順位を整理</li></ul>"
        '<div class="r27-actions">'
        f'<a class="r27-line" href="{href}" target="_blank" rel="noopener" '
        f'data-line-cta="mid-{slug}" data-cta-variant="a">LINEで無料相談（登録1分）</a>'
        '<a class="r27-alt" href="/contact/?topic=guide&amp;source=r27#consultation-form" rel="nofollow">'
        "相談文を作ってLINEで送る（通話なし）</a></div>"
        '<p class="r27-fact">無料・45分／オンライン（通話が苦手ならテキストのみでも可）／'
        "継続受講は月額24,000円〜（税込・月4セット）</p>"
        "</section><!-- r27:cro-mid:end -->"
    )


def insert_mid_cta(raw: str, block: str) -> str:
    if "<!-- r27:cro-mid:start -->" in raw:
        return raw
    for anchor in ('<section id="faq"', "<h2>よくある質問", '<section id="sources"'):
        pos = raw.find(anchor)
        if pos != -1:
            return raw[:pos] + block + "\n" + raw[pos:]
    pos = raw.find("</main>")
    return raw[:pos] + block + raw[pos:] if pos != -1 else raw


def apply_mid_cta(check: bool) -> int:
    changed = 0
    for slug in MID_SLUGS_SPECIALTY:
        p = PUBLIC / "specialty" / slug / "index.html"
        raw = p.read_text(encoding="utf-8")
        if "<!-- r27:cro-mid:start -->" in raw:
            continue
        title = specialty_title(p).split("｜")[0]
        block = mid_cta_block(title, f"specialty-{slug}")
        if check:
            changed += 1
            continue
        p.write_text(insert_mid_cta(raw, block), encoding="utf-8")
        changed += 1
    for slug in MID_SLUGS_SHORONBUN:
        p = PUBLIC / "specialty" / slug / "index.html"
        raw = p.read_text(encoding="utf-8")
        if "<!-- r27:cro-mid:start -->" in raw:
            continue
        m = re.search(r'<section aria-labelledby="r27-cta-title" class="r27-cta">', raw)
        if not m:
            continue
        start = m.start()
        end = raw.find("</section>", start) + len("</section>")
        if check:
            changed += 1
            continue
        raw = raw[:start] + "<!-- r27:cro-mid:start -->" + raw[start:end] + "<!-- r27:cro-mid:end -->" + raw[end:]
        p.write_text(raw, encoding="utf-8")
        changed += 1
    for slug in MID_SLUGS_GUIDES:
        p = PUBLIC / "study-guides" / slug / "index.html"
        raw = p.read_text(encoding="utf-8")
        if "<!-- r27:cro-mid:start -->" in raw:
            continue
        t = specialty_title(p).split("｜")[0]
        block = mid_cta_block(t, f"study-guides-{slug}")
        if check:
            changed += 1
            continue
        p.write_text(insert_mid_cta(raw, block), encoding="utf-8")
        changed += 1
    return changed


# --------------------------------------------------------------------------- #
# 2. 学習ガイド8本の補完（質問見出し・本文・related-guides）
# --------------------------------------------------------------------------- #
def guide_extra_block(slug: str) -> str:
    ex = GUIDE_EXTRAS[slug]
    paras = "".join(f"<p>{p}</p>" for p in ex["paras"])
    lis = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in ex["related"])
    return (
        f'<!-- s82b:guide-extra:start --><section id="s82b-extra">'
        f"<h2>{ex['h2']}</h2>{paras}</section>"
        f"<!-- s82b:guide-extra:end -->"
        f'<!-- r31:related-guides:start -->'
        f'<section class="r31-related" id="related-guides" aria-labelledby="related-guides-title">'
        f'<h2 id="related-guides-title">あわせて読みたい学習ガイド</h2>'
        f"<p>この記事と近いテーマの記事です。読み終えたら、次に必要な1本だけ選んでください。</p>"
        f'<ul class="r31-related-list">{lis}</ul></section>'
        f"<!-- r31:related-guides:end -->"
    )


def apply_guide_extras(check: bool) -> int:
    changed = 0
    for slug in MID_SLUGS_GUIDES:
        p = PUBLIC / "study-guides" / slug / "index.html"
        raw = p.read_text(encoding="utf-8")
        if "<!-- s82b:guide-extra:start -->" in raw:
            continue
        block = guide_extra_block(slug)
        if check:
            changed += 1
            continue
        # 料金セクションの前に挿入（本文の流れ: 設計 → 補完 → 料金 → FAQ）
        anchor = '<section id="pricing-note">'
        pos = raw.find(anchor)
        if pos == -1:
            pos = raw.find('<section id="faq"')
        if pos == -1:
            pos = raw.find("</main>")
        raw = raw[:pos] + block + "\n" + raw[pos:]
        p.write_text(raw, encoding="utf-8")
        changed += 1
    return changed


# --------------------------------------------------------------------------- #
# 3. 題名幅（deep #121）
# --------------------------------------------------------------------------- #
TITLE_FIX = {
    "specialty/meiji-seikei": "明治大学政治経済学部対策｜配点の読み方と個別指導｜黒田塾",
    "specialty/chuo-hogaku": "中央大学法学部対策｜入試方式の読み方と個別指導｜黒田塾",
    "specialty/sophia-gaikokugo": "上智大学外国語学部対策｜方式の選び方と個別指導｜黒田塾",
    "specialty/aoyama-kokusai-seikei": "青山学院大学国際政治経済学部対策｜配点の読み方｜黒田塾",
}


def dwidth(s: str) -> int:
    return sum(2 if ord(c) > 0x2E7F else 1 for c in s)


def apply_title_fix(check: bool) -> int:
    changed = 0
    for rel, new in TITLE_FIX.items():
        p = PUBLIC / rel / "index.html"
        raw = p.read_text(encoding="utf-8")
        m = re.search(r"<title>(.*?)</title>", raw, re.S)
        cur = m.group(1)
        if dwidth(cur) <= 66:
            continue
        if dwidth(new) > 66:
            raise SystemExit(f"新題名がまだ長い: {new} ({dwidth(new)})")
        if check:
            changed += 1
            continue
        raw = raw.replace(cur, new)
        p.write_text(raw, encoding="utf-8")
        changed += 1
    return changed


# --------------------------------------------------------------------------- #
# 4. 更新日の三重一致（deep #115）
# --------------------------------------------------------------------------- #
def apply_date_fix(check: bool) -> int:
    changed = 0
    for rel in ("specialty/tokyo-rika", "specialty/tokyo-toritsu"):
        p = PUBLIC / rel / "index.html"
        raw = p.read_text(encoding="utf-8")
        m = re.search(r'<meta content="(\d{4}-\d{2}-\d{2})" name="last-modified"/>', raw)
        if not m or m.group(1) == TODAY:
            continue
        if check:
            changed += 1
            continue
        raw = raw[: m.start(1)] + TODAY + raw[m.end(1):]
        p.write_text(raw, encoding="utf-8")
        changed += 1
    return changed


# --------------------------------------------------------------------------- #
# 5. Cache-Control（deep #107）
# --------------------------------------------------------------------------- #
def apply_headers(check: bool) -> int:
    p = PUBLIC / "_headers"
    raw = p.read_text(encoding="utf-8")
    add = []
    for name in ("shindan-diagnosis-r32-06ddb8952462.js", "shindan-diagnosis-r32-8c456da83d39.js"):
        if f"/assets/{name}" in raw:
            continue
        add.append(f"/assets/{name}\n  Cache-Control: public, max-age=31536000, immutable\n")
    if not add:
        return 0
    if check:
        return len(add)
    # 同じ shindan 系の行の後ろに置く
    anchor = "/assets/shindan-diagnosis-r32-c4f5406245bc.js\n  Cache-Control: public, max-age=31536000, immutable\n"
    pos = raw.find(anchor)
    block = "\n" + "\n".join(add)
    raw = raw[: pos + len(anchor)] + block + raw[pos + len(anchor):]
    p.write_text(raw, encoding="utf-8")
    return len(add)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    counts = {
        "mid_cta": apply_mid_cta(args.check),
        "guide_extras": apply_guide_extras(args.check),
        "title_fix": apply_title_fix(args.check),
        "date_fix": apply_date_fix(args.check),
        "headers": apply_headers(args.check),
    }
    print(counts)
    return 0 if all(v == 0 for v in counts.values()) or not args.check else 1


if __name__ == "__main__":
    raise SystemExit(main())
