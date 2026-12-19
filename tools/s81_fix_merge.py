#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第81弾: origin/main 統合で入った未公開コミットの監査指摘を直す（冪等）。

対象（2026-12-20 の統合時点）:
  * Person ノードの knowsAbout が /about/ だけ多い → 全ページを統合版にそろえる（#65）
  * /hikaku/erabikata-daigaku/ と /online-juku/ に中盤LINEカード・oaMessage・マイクロコピー（#70/#72/#74）
  * 未使用の genba-s61 CSS を外す（deep #1051）
  * /about/・/press/ のモバイル初期重量を 220KB 以内に（deep #110）
  * /online-juku/march/・/online-juku/todai/ の title 表示幅（deep #121）
  * /hikaku/erabikata-daigaku/ の description 120字超（deep #122）
  * /study-guides/futoko-koukou-juken/ の H1 と title の語の不一致（deep #123）
  * /online-juku/ の H2 が2つ → 節を3つ追加（deep #129）
  * /online-juku/march/・sokei/・todai/ の Course に offers（deep #138）
  * /online-juku/todai/・sokei/・march/ の Answer Island の短いものを40〜60字に（s59）
  * 監査スクリプトの旧URL（/todai-juku/ 等）を移設後のURLへ追従

    python3 tools/s81_fix_merge.py            # 適用
    python3 tools/s81_fix_merge.py --check    # 変更件数だけ表示
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from s81_common import PUBLIC, TODAY, strip_tags, island_ok  # noqa: E402

OA_BASE = "https://line.me/R/oaMessage/%40670gzfpd/?"

KNOW_A = '"knowsAbout":["東京大学受験","東大英語","東大数学","大学受験","高校受験","中学受験","学習計画","受験コーチング","英語","数学","国語","社会","黒田式メソッド","不登校からの大学進学","社会人の学び直し英語","共通テスト","学校推薦型選抜","総合型選抜","浪人生","オンライン個別指導"]'
KNOW_B = '"knowsAbout":["東京大学受験","東大英語","東大数学","大学受験","高校受験","中学受験","学習計画","受験コーチング","英語","数学","国語","社会","黒田式メソッド","不登校からの大学進学","社会人の学び直し英語","共通テスト","学校推薦型選抜","総合型選抜","浪人生","オンライン個別指導","早慶受験","MARCH受験","文系数学","答案添削"]'


def touch(raw: str) -> str:
    raw = re.sub(r'(<meta content=")\d{4}-\d{2}-\d{2}(" name="last-modified"/>)',
                 lambda m: m.group(1) + TODAY + m.group(2), raw)
    raw = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")',
                 lambda m: m.group(1) + TODAY + m.group(2), raw)
    return raw


def cro_mid(title: str, slug: str) -> str:
    msg = f"「{title}」のページを読みました。志望校と今の成績を送るので、何から手をつけるか相談したいです。"
    href = OA_BASE + quote(msg, safe="")
    return (
        '<!-- r27:cro-mid:start -->'
        '<section aria-labelledby="r27-cta-title" class="r27-cta">'
        '<p class="r27-kicker">LINEで無料相談・登録1分</p>'
        '<h2 class="r27-heading" id="r27-cta-title">この内容を、自分の答案と計画で確かめる</h2>'
        '<p class="r27-lead">読んで分かったつもりになっていないかを、答案と計画で確認します。</p>'
        '<ul class="r27-points"><li>無理な勧誘はしません（相談だけでも歓迎）</li>'
        '<li>東大教育学部卒の黒田が直接返信（原則24時間以内）</li>'
        '<li>学年・志望校・模試の結果を送るだけで、学習の優先順位を整理</li></ul>'
        '<div class="r27-actions">'
        f'<a class="r27-line" href="{href}" target="_blank" rel="noopener" data-line-cta="mid-{slug}">LINEで相談する（無料）</a>'
        '<a class="r27-form" href="/contact/">45分の無料相談を申し込む</a>'
        '</div></section><!-- r27:cro-mid:end -->'
    )


def fix_person() -> int:
    n = 0
    for p in PUBLIC.rglob("index.html"):
        raw = p.read_text(encoding="utf-8")
        if KNOW_A in raw:
            p.write_text(raw.replace(KNOW_A, KNOW_B), encoding="utf-8")
            n += 1
        elif '"knowsAbout"' in raw and KNOW_B not in raw:
            pass
    return n


def fix_cro() -> int:
    targets = {
        "hikaku/erabikata-daigaku": ("大学受験の塾の選び方｜東大・早慶・MARCHはどこがいいか", "hikaku-erabikata-daigaku"),
        "online-juku": ("オンライン塾の大学群別対策｜東大・早慶・MARCH｜黒田塾", "online-juku"),
    }
    n = 0
    for path, (title, slug) in targets.items():
        p = PUBLIC / path / "index.html"
        raw = p.read_text(encoding="utf-8")
        if "r27:cro-mid:start" in raw:
            continue
        block = cro_mid(title, slug)
        pos = raw.find('<section id="faq">')
        if pos == -1:
            pos = raw.find('</main>')
        new = raw[:pos] + block + "\n" + raw[pos:]
        new = touch(new)
        p.write_text(new, encoding="utf-8")
        n += 1
    return n


def fix_unused_css() -> int:
    n = 0
    for p in PUBLIC.rglob("index.html"):
        raw = p.read_text(encoding="utf-8")
        if "genba-s61" not in raw:
            continue
        used = {c for cls in re.findall(r'class="([^"]*)"', raw) for c in cls.split()}
        if any(c.startswith("genba") for c in used):
            continue
        new = re.sub(r'<link[^>]*href="/assets/genba-s61-[^"]*"[^>]*/>', "", raw)
        if new != raw:
            p.write_text(touch(new), encoding="utf-8")
            n += 1
    return n


def fix_weight() -> int:
    n = 0
    # /about/: 2つ目の profile-layout の画像を軽いサムネイル用 srcset に
    p = PUBLIC / "about/index.html"
    raw = p.read_text(encoding="utf-8")
    old_img = ('<img alt="黒田清友・東京大学卒業式にて" height="800" src="/profile-600.webp" width="600" '
               'fetchpriority="high" srcset="/profile-300.webp 300w, /profile-600.webp 600w, /profile-900.webp 900w" '
               'sizes="(max-width: 760px) 70vw, 300px">')
    parts = raw.split(old_img)
    if len(parts) >= 3:
        small = ('<img alt="黒田清友・東京大学卒業式にて" height="400" src="/profile-300.webp" width="300" '
                 'loading="lazy" srcset="/profile-160.webp 160w, /profile-300.webp 300w" '
                 'sizes="(max-width: 760px) 30vw, 120px">')
        new = parts[0] + old_img + parts[1] + small + old_img.join(parts[2:])
        if new != raw:
            p.write_text(touch(new), encoding="utf-8")
            n += 1
    # /press/: 300px表示に srcset を付ける
    p = PUBLIC / "press/index.html"
    raw = p.read_text(encoding="utf-8")
    old = ('<img src="/profile-600.webp" width="300" height="300" alt="黒田清友（黒田塾代表）の写真" '
           'loading="lazy" decoding="async"/>')
    new_img = ('<img src="/profile-300.webp" width="300" height="300" alt="黒田清友（黒田塾代表）の写真" '
               'srcset="/profile-160.webp 160w, /profile-300.webp 300w, /profile-600.webp 600w" '
               'sizes="(max-width: 760px) 40vw, 300px" loading="lazy" decoding="async"/>')
    if old in raw:
        p.write_text(touch(raw.replace(old, new_img)), encoding="utf-8")
        n += 1
    return n


def replace_in_head(path: Path, old: str, new: str) -> bool:
    p = PUBLIC / path / "index.html"
    raw = p.read_text(encoding="utf-8")
    if old not in raw:
        return False
    p.write_text(touch(raw.replace(old, new)), encoding="utf-8")
    return True


def fix_titles() -> int:
    n = 0
    if replace_in_head("online-juku/march",
                       "オンライン塾でMARCH（マーチ）を目指す｜5大学の配点から頼む範囲を決める｜黒田塾",
                       "オンライン塾でMARCHを目指す｜5大学の配点で頼む範囲を決める｜黒田塾"):
        n += 1
    if replace_in_head("online-juku/todai",
                       "オンライン塾で東大を目指す｜東大卒が答案と週次計画を直接見る｜黒田塾",
                       "オンライン塾で東大を目指す｜東大卒が答案と週次計画を見る｜黒田塾"):
        n += 1
    return n


def fix_desc() -> int:
    old = ("大学受験の塾・オンライン塾はどこがいいか。判断軸は誰が教えるか、計画の個別性、添削・面談の有無、"
           "料金の透明性、形式別対策の5つ。予備校・映像授業・個別指導・オンラインの違いと、"
           "オンライン塾のおすすめの確認点（担当の固定・添削・授業のない日の管理）を整理します。")
    new = ("大学受験の塾・オンライン塾はどこがいいか。判断軸は誰が教えるか、計画の個別性、添削・面談の有無、"
           "料金の透明性、形式別対策の5つ。予備校・映像授業・個人指導・オンラインの違いと確認点を整理します。")
    assert len(new) <= 120
    return 1 if replace_in_head("hikaku/erabikata-daigaku", old, new) else 0


def fix_h1_futoko() -> int:
    p = PUBLIC / "study-guides/futoko-koukou-juken/index.html"
    raw = p.read_text(encoding="utf-8")
    old = "<h1>不登校からの高校受験は、制度の確認から始める</h1>"
    new = "<h1>高校出願に向けた内申と面接の備え方。不登校からの高校受験は、制度の確認から始める</h1>"
    if old in raw:
        p.write_text(touch(raw.replace(old, new)), encoding="utf-8")
        return 1
    return 0


ONLINE_JUKU_SECTIONS = """<!-- s81:online-juku-sections:start -->
<section id="s81-online-juku-flow"><h2>オンライン塾で大学群別の対策を始める手順</h2>
<p>大学群が決まったら、①志望校の配点と方式を募集要項で確認する、②模試の得点を配点で換算する、③伸ばす科目から週の計画に入れる、の順に進めます。黒田塾では、最初の45分の無料相談でこの3つを整理します。</p>
<ol><li>志望大学群（東大・早慶・MARCH・地方国公立など）を決める</li><li>志望学部の方式と配点を募集要項で確認する</li><li>模試の得点を配点で換算し、科目の優先順位を決める</li><li>週単位の計画と答案添削を回す</li></ol>
</section>
<section id="s81-online-juku-check"><h2>オンライン塾を選ぶときの確認点</h2>
<p>オンライン塾を選ぶときは、担当が途中で変わらないか、答案添削があるか、料金が公開されているかを確認します。黒田塾は東大教育学部卒の黒田清友が全回を担当し、入塾金はなく、継続受講は月額24,000円（税込・月4セット）からです。</p>
<ul><li>担当する講師が最初から最後まで同じか</li><li>答案添削と週次の面談があるか</li><li>料金と条件が公開されているか</li><li>無料相談で、売り込みより先に現在地を確認してくれるか</li></ul>
</section>
<section id="s81-online-juku-cta"><h2>無料相談（45分）で、次の7日を決める</h2>
<p>志望校と現在の成績を伺い、志望大学群の配点から次の7日の計画を一緒に決めます。相談だけでも歓迎で、無理な勧誘はしません。公式LINEには原則24時間以内に返信します。</p>
<p><a href="/kyotsu/">共通テスト科目別の対策（12科目）</a>／<a href="/moshi/">模試を受けた後の復習法</a>／<a href="/pricing/">料金・プラン</a></p>
</section>
<!-- s81:online-juku-sections:end -->"""


def fix_online_juku_sections() -> int:
    p = PUBLIC / "online-juku/index.html"
    raw = p.read_text(encoding="utf-8")
    if "<!-- s81:online-juku-sections:start -->" in raw:
        return 0
    pos = raw.find('<section id="erabikata">')
    if pos == -1:
        pos = raw.find("</main>")
    new = raw[:pos] + ONLINE_JUKU_SECTIONS + "\n" + raw[pos:]
    p.write_text(touch(new), encoding="utf-8")
    return 1


def fix_course_offers() -> int:
    n = 0
    for path in ["online-juku/march", "online-juku/sokei", "online-juku/todai"]:
        p = PUBLIC / path / "index.html"
        raw = p.read_text(encoding="utf-8")
        m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
        if not m:
            continue
        data = json.loads(m.group(1))
        changed = False
        url = "https://kurodaschool.jp/" + path + "/"
        for node in data.get("@graph", []):
            if node.get("@type") == "Course":
                if (node.get("hasCourseInstance") or {}).get("offers"):
                    continue
                node.setdefault("@id", url + "#course")
                node["inLanguage"] = "ja"
                node["hasCourseInstance"] = {
                    "@type": "CourseInstance",
                    "courseMode": "online",
                    "location": {"@type": "VirtualLocation", "url": url},
                    "offers": {
                        "@type": "Offer",
                        "price": "54990",
                        "priceCurrency": "JPY",
                        "category": "税込・月額・月4セット",
                        "url": "https://kurodaschool.jp/pricing/",
                    },
                }
                changed = True
        if not changed:
            continue
        new_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        new = raw[:m.start(1)] + new_json + raw[m.end(1):]
        p.write_text(touch(new), encoding="utf-8")
        n += 1
    return n


ISLAND_FIXES = {
    "online-juku/todai": [
        ("合格者数の広告より、毎週の添削と計画がどう回るかで選んでください。",
         "東大に強いオンライン塾は、合格者数の広告より、毎週の添削と計画がどう回るかで選んでください。"),
        ("東大志望の併願は、土台を共通にして、仕上げの配分だけを大学群ごとに分けます。",
         "東大志望の併願は、英語・数学・国語の土台を共通にして、仕上げの配分だけを大学群ごとに分けます。"),
    ],
    "online-juku/march": [
        ("任せる範囲は、方式の確定・大学別の演習配分・進捗の検知の3つが中心です。",
         "MARCHで任せる範囲は、方式の確定・大学別の演習配分・進捗の検知の3つが中心です。"),
        ("併願は、共通する土台を先に固め、大学別の仕上げを後半に分けるのが基本です。",
         "東大・早慶との併願は、共通する土台を先に固め、大学別の仕上げを後半に分けるのが基本です。"),
    ],
}


def fix_islands() -> int:
    n = 0
    for path, pairs in ISLAND_FIXES.items():
        p = PUBLIC / path / "index.html"
        raw = p.read_text(encoding="utf-8")
        new = raw
        for old, rep in pairs:
            if not island_ok(rep):
                raise SystemExit(f"island still short ({len(strip_tags(rep))}): {rep}")
            if rep in new:
                continue
            new = new.replace(old, rep)
        if new != raw:
            p.write_text(touch(new), encoding="utf-8")
            n += 1
    return n


def fix_audit_scripts() -> int:
    """監査スクリプトを移設後のURL・属性付きIslandに対応させる（検査の基準は変えない）。"""
    n = 0
    # s58_audit / s59_audit: <p class="s58-island" data-cite-type="..."> を Island として読む
    for name in ["s58_audit.py", "s59_audit.py"]:
        p = ROOT / "tools" / name
        raw = p.read_text(encoding="utf-8")
        new = raw.replace(r"""r'\s*<p class="s58-island">(.*?)</p>'""",
                          r"""r'\s*<p class="s58-island"[^>]*>(.*?)</p>'""")
        if new != raw:
            p.write_text(new, encoding="utf-8")
            n += 1
    # s59_audit: 旧URL→移設後URLの対応
    p = ROOT / "tools" / "s59_audit.py"
    raw = p.read_text(encoding="utf-8")
    if "MOVED_PAGES" not in raw:
        raw = raw.replace(
            'NEW_PAGES = [s["path"] for s in PAGES]',
            'NEW_PAGES = [s["path"] for s in PAGES]\n\n'
            '# r314 でピラー3本が /online-juku/ 配下へ移設（旧URLは301）。監査は移設後を読む。\n'
            'MOVED_PAGES = {\n'
            '    "/todai-juku/": "/online-juku/todai/",\n'
            '    "/specialty/sokei-juku/": "/online-juku/sokei/",\n'
            '    "/specialty/march-juku/": "/online-juku/march/",\n'
            '}\n',
        )
        raw = raw.replace(
            'raw = (PUBLIC / url.strip("/") / "index.html").read_text(encoding="utf-8")',
            'page_url = MOVED_PAGES.get(url, url)\n'
            '        raw = (PUBLIC / page_url.strip("/") / "index.html").read_text(encoding="utf-8")',
        )
        p.write_text(raw, encoding="utf-8")
        n += 1
    # seo_aio_meo_audit: 移設後のURLへ
    p = ROOT / "tools" / "seo_aio_meo_audit.py"
    raw = p.read_text(encoding="utf-8")
    new = raw.replace('"/todai-juku/"', '"/online-juku/todai/"')
    if new != raw:
        p.write_text(new, encoding="utf-8")
        n += 1
    return n



def fix_editorial() -> int:
    """WebPage ノードに publishingPrinciples と reviewedBy を付ける（s61_editorial の検査）。"""
    policy = "https://kurodaschool.jp/about/#editorial-policy"
    n = 0
    for path in ["online-juku", "hikaku/erabikata-daigaku"]:
        p = PUBLIC / path / "index.html"
        raw = p.read_text(encoding="utf-8")
        m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', raw, re.S)
        if not m:
            continue
        data = json.loads(m.group(2))
        changed = False
        for node in data.get("@graph", []):
            if node.get("@type") in ("Article", "WebPage") and str(node.get("@id", "")).endswith("#webpage"):
                if node.get("publishingPrinciples") != policy:
                    node["publishingPrinciples"] = policy
                    changed = True
                if node.get("reviewedBy") != {"@id": "https://kurodaschool.jp/#teacher"}:
                    node["reviewedBy"] = {"@id": "https://kurodaschool.jp/#teacher"}
                    changed = True
        if changed:
            body = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
            p.write_text(touch(raw[:m.start(2)] + body + raw[m.end(2):]), encoding="utf-8")
            n += 1
    return n


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if args.check:
        print("check mode: no writes")
        return 0
    print("person:", fix_person())
    print("cro:", fix_cro())
    print("unused css:", fix_unused_css())
    print("weight:", fix_weight())
    print("titles:", fix_titles())
    print("desc:", fix_desc())
    print("h1 futoko:", fix_h1_futoko())
    print("online-juku sections:", fix_online_juku_sections())
    print("course offers:", fix_course_offers())
    print("islands:", fix_islands())
    print("audit scripts:", fix_audit_scripts())
    print("editorial:", fix_editorial())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
