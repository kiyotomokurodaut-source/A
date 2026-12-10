#!/usr/bin/env python3
"""r202: 問い合わせ導線強化（仕様書 funnel-strengthening-spec-r201-2026-12-10 の
案A・案B・案C・案E）を対象ページへ適用する（冪等）。

- 案A: /contact/ の入口を「電話（受付時間つき）・LINE・相談文フォーム」の3択に
  再構成し、後半の「電話で聞きたい場合」節はメール案内だけに統合する。
- 案B: /pricing/ の月額5プランの各行直下にプラン別2ボタン（LINEはプラン名入り
  プリセット文面）、プラン表直下と単発表直下に横断2択バーを置く。
  CTA文言に価格は書かない（価格は表内の正本のみ）。
- 案C: ランディング5ページ＋/faq/ の本文中盤に「LINE＋電話」2択ブロックを追加。
- 案E: 新規CTAは「無料相談（45分・オンライン）」表記に統一し、電話CTAには
  data-tel-cta（sticky-/mid-/pricing-plan-/pricing-common/pricing-single/
  contact-entry の命名規則）を付ける。

追従バーの文言変更（案D-1）は生成元 tools/line_cro_r27.py 側で実施済み。
既存の r27 本文中CTA・r194〜r198 の専用節・見出しには触れない。
"""
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
TEL_HREF = "tel:09084732403"
TEL_NUMBER = "090-8473-2403"
HOURS = "月〜金 10:00〜21:00／土 10:00〜18:00／日曜休み"
OA_BASE = "https://line.me/R/oaMessage/%40670gzfpd/?"


def oa(text: str) -> str:
    return OA_BASE + quote(text, safe="")


def mid_line_href(raw: str, slug: str) -> str:
    m = re.search(
        r'<a class="r27-line" href="([^"]+)"[^>]*data-line-cta="mid-'
        + re.escape(slug)
        + r'"',
        raw,
    )
    if not m:
        raise SystemExit(f"mid LINE href not found for slug={slug}")
    return m.group(1)


def dual_block(slug: str, line_href: str) -> str:
    return (
        f'<!-- r202:mid-dual:start --><section class="r202-cta" '
        f'aria-labelledby="r202-cta-title-{slug}">'
        f'<h2 id="r202-cta-title-{slug}">無料相談（45分・オンライン）で、進め方を決める</h2>'
        '<p class="r202-lead">入塾金なし。相談だけで終えてもかまいません。'
        "担当は代表の黒田が直接対応します。</p>"
        '<div class="r202-actions">'
        f'<a class="r202-line" href="{line_href}" target="_blank" rel="noopener" '
        f'data-line-cta="mid-{slug}">LINEで無料相談する</a>'
        f'<a class="r202-tel" href="{TEL_HREF}" data-tel-cta="mid-{slug}">'
        f"電話で無料相談する {TEL_NUMBER}</a>"
        "</div>"
        f'<p class="r202-hours">電話の受付時間：{HOURS}。時間外はLINEからお送りください'
        "（原則24時間以内に返信します）。</p>"
        "</section><!-- r202:mid-dual:end -->"
    )


# --- 案C: 中盤2択ブロック（対象ページ, スラッグ, 挿入アンカー） ----------------
DUAL_TARGETS = [
    ("public/online-tutoring/index.html", "online-tutoring",
     '<nav aria-label="関連する指導案内" class="jump-links">'),
    ("public/university-exam/index.html", "university-exam",
     '<section id="faq">'),
    ("public/todai-juku/index.html", "todai-juku",
     '<section id="r74-todai-links">'),
    ("public/specialty/march-juku/index.html", "specialty-march-juku",
     '<section id="sec-7">'),
    ("public/for-parents/index.html", "for-parents",
     '<section id="cost-plan">'),
    ("public/faq/index.html", "faq",
     '<section id="fee">'),
]


def fix_dual(rel: str, slug: str, anchor: str, raw: str) -> str:
    if "r202:mid-dual" in raw:
        return raw
    if raw.count(anchor) != 1:
        raise SystemExit(f"anchor count != 1 in {rel}: {raw.count(anchor)}")
    block = dual_block(slug, mid_line_href(raw, slug))
    return raw.replace(anchor, block + anchor, 1)


# --- 案A: /contact/ -----------------------------------------------------------
TEL_CARD = (
    '<div class="s64-card"><span class="s64-no">入口1</span>'
    "<h3>電話で相談する（その場で聞ける）</h3>"
    f"<p>無料相談（45分・オンライン）の希望や、いま困っていることを、その場で直接"
    f"うかがいます。番号は<strong>{TEL_NUMBER}</strong>です。"
    f"受付時間：{HOURS}。授業中で出られないときは、公式LINEからお送りください。"
    "原則24時間以内に返信します。</p>"
    f'<a class="btn r202-tel-btn" href="{TEL_HREF}" data-tel-cta="contact-entry">'
    "電話で無料相談する（45分）</a></div>"
)

OLD_PHONE_SECTION = (
    '<section class="r124-section"><h2>電話で聞きたい場合</h2>'
    '<p>電話で直接聞きたい方は、<a href="tel:09084732403">090-8473-2403</a>へ'
    "おかけください。授業中で出られないときは、公式LINEまたはこのページの相談文から"
    "お送りください。LINEには原則24時間以内に返信します。<!-- d118:mail -->"
    'メールは<a href="mailto:kiyotomokurodaut@gmail.com">kiyotomokurodaut@gmail.com</a>'
    "でも受け付けています。</p></section>"
)
NEW_MAIL_SECTION = (
    '<section class="r124-section"><h2>メールで聞きたい場合</h2>'
    '<p><!-- d118:mail -->メールは'
    '<a href="mailto:kiyotomokurodaut@gmail.com">kiyotomokurodaut@gmail.com</a>'
    "でも受け付けています。電話での相談は、上の「入口1（電話で相談する）」から、"
    "受付時間内におかけください。</p></section>"
)


def fix_contact(raw: str) -> str:
    if 'data-tel-cta="contact-entry"' in raw:
        return raw
    start = raw.find('<section id="s64-entries"')
    end = raw.find('<section id="s64-flow"')
    if not (0 < start < end):
        raise SystemExit("contact: s64-entries section not found")
    old = raw[start:end]
    parts = old.split('<div class="s64-card">')
    if len(parts) != 4:
        raise SystemExit(f"contact: expected 3 cards, got {len(parts) - 1}")
    line_card = ('<div class="s64-card">' + parts[1]).replace(
        '<span class="s64-no">入口1</span>', '<span class="s64-no">入口2</span>', 1
    )
    form_card = ('<div class="s64-card">' + parts[2]).replace(
        '<span class="s64-no">入口2</span>', '<span class="s64-no">入口3</span>', 1
    )
    tail = parts[3]
    trust = tail[tail.find('<ul class="s64-trust">'):]
    trust = trust[: trust.rfind("</section>")]
    new_section = (
        '<section id="s64-entries" aria-labelledby="s64-entries-h">'
        '<h2 id="s64-entries-h">相談の入口は3つ。電話・LINE・相談文から選べます。</h2>'
        '<p class="s58-island">電話で聞く・LINEで送る・相談文を作って送る、の3つです。</p>'
        '<div class="s64-cards">'
        + TEL_CARD
        + line_card
        + form_card
        + "</div>"
        '<p class="r202-flow-link">45分の流れと対応時間帯を先に読みたい方は、'
        '<a href="#s64-flow">45分相談の流れ</a>から確認できます。</p>'
        + trust
        + "</section>\n"
    )
    raw = raw[:start] + new_section + raw[end:]
    if OLD_PHONE_SECTION not in raw:
        raise SystemExit("contact: old phone section not found")
    raw = raw.replace(OLD_PHONE_SECTION, NEW_MAIL_SECTION, 1)
    return raw


# --- 案B: /pricing/ -----------------------------------------------------------
PLAN_SLUGS = {
    "interview-lesson-3": "mendan-jugyo-w3",
    "interview-lesson-2": "mendan-jugyo-w2",
    "interview-lesson-1": "mendan-jugyo-w1",
    "lesson-only": "jugyo-w1",
    "interview-only": "mendan-only",
}


def bar(heading: str, line_href: str, key: str, note: bool = True) -> str:
    hours = (
        f'<p class="r202-hours">電話の受付時間：{HOURS}。</p>' if note else ""
    )
    return (
        f'<!-- r202:bar-{key}:start --><div class="r202-bar">'
        f"<h3>{heading}</h3>"
        '<div class="r202-actions">'
        f'<a class="r202-line" href="{line_href}" target="_blank" rel="noopener" '
        f'data-line-cta="{key}">LINEで相談する</a>'
        f'<a class="r202-tel" href="{TEL_HREF}" data-tel-cta="{key}">'
        f"電話で相談する {TEL_NUMBER}</a>"
        "</div>"
        + hours
        + "</div>"
        f"<!-- r202:bar-{key}:end -->"
    )


def fix_pricing(raw: str) -> str:
    if 'data-tel-cta="pricing-plan-' in raw:
        return raw
    # 1) プラン別CTA行
    for pid, slug in PLAN_SLUGS.items():
        m = re.search(
            r'<tr data-price-plan="' + pid + r'"[^>]*>.*?</tr>', raw, re.S
        )
        if not m:
            raise SystemExit(f"pricing: plan row not found: {pid}")
        name_m = re.search(r'<th scope="row">(.*?)</th>', m.group(0))
        name = name_m.group(1)
        line_href = oa(
            f"『{name}』プランを見ました。学年と志望校を送るので、"
            "プランの選び方を相談したいです。"
        )
        row = (
            '<tr class="r202-plan-cta"><td colspan="5"><div class="r202-actions">'
            f'<a class="r202-line" href="{line_href}" target="_blank" rel="noopener" '
            f'data-line-cta="pricing-plan-{slug}">{name}をLINEで相談する</a>'
            f'<a class="r202-tel" href="{TEL_HREF}" '
            f'data-tel-cta="pricing-plan-{slug}">電話で相談する {TEL_NUMBER}</a>'
            "</div></td></tr>"
        )
        raw = raw[: m.end()] + row + raw[m.end():]
    # 2) プラン表直下の横断バー
    anchor = '</table></div>\n<!-- r28:table-cta:start -->'
    if raw.count(anchor) != 1:
        raise SystemExit(f"pricing: plan table anchor count {raw.count(anchor)}")
    common = bar(
        "どのプランが合うかは、無料相談（45分・オンライン）で決められます",
        mid_line_href(raw, "pricing"),
        "pricing-common",
    )
    raw = raw.replace(anchor, "</table></div>\n" + common + "\n<!-- r28:table-cta:start -->", 1)
    # 3) 単発表直下のバー（表の注記段落の後）
    m = re.search(r'<p class="fine-print">単発添削は.*?</p>', raw, re.S)
    if not m:
        raise SystemExit("pricing: oneoff fine-print not found")
    single = bar(
        "単発メニューの使い方も、無料相談（45分・オンライン）で決められます",
        oa("単発メニューを見ました。学年と志望校を送るので、使い方を相談したいです。"),
        "pricing-single",
    )
    raw = raw[: m.end()] + single + raw[m.end():]
    return raw


def main() -> int:
    check = "--check" in sys.argv
    changed = 0
    targets = [(rel, "dual", slug, anchor) for rel, slug, anchor in DUAL_TARGETS]
    targets.append(("public/contact/index.html", "contact", None, None))
    targets.append(("public/pricing/index.html", "pricing", None, None))
    for rel, kind, slug, anchor in targets:
        p = ROOT / rel
        raw = p.read_text(encoding="utf-8")
        if kind == "dual":
            new = fix_dual(rel, slug, anchor, raw)
        elif kind == "contact":
            new = fix_contact(raw)
        else:
            new = fix_pricing(raw)
        if new != raw:
            changed += 1
            if check:
                print(f"pending: {rel}")
            else:
                p.write_text(new, encoding="utf-8")
                print(f"updated: {rel}")
    print(f"changes: {changed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
