#!/usr/bin/env python3
"""Step 9 (idempotent):
- 9-A: Wire the 11 national/medical hub pages
       (東大・京大・一橋・東京科学大・医学部 across /online-juku/ and /specialty/)
       to the 3 free tools/data pages + /juku/toriaezu-juku/, plus reciprocal
       links from /specialty/hitotsubashi/ & /specialty/tokyo-kagaku/ to
       /online-juku/ichibashi-titech/.
- 9-B: Expand reverse hub links on the 3 free tools/data pages to also cover
       京大・一橋・東京科学大・医学部 and /juku/toriaezu-juku/.
- 9-C: Add free tools & core university hub navigation on /juku/toriaezu-juku/.
"""
import pathlib

ROOT = pathlib.Path("public")

NATIONAL_MEDICAL_HUBS = [
    (
        "online-juku/todai/index.html",
        "東大対策",
        "二次記述の配点と志望校別の参考書ルート・勉強計画表・共通テスト平均点を併用して、相談前に現在地を整理できます。",
        None,
    ),
    (
        "specialty/todai/index.html",
        "東大対策",
        "東大入試の記述対策とあわせて、志望校別の参考書ルート・勉強計画表・共通テスト平均点で現在地を整理できます。",
        None,
    ),
    (
        "online-juku/kyodai/index.html",
        "京大対策",
        "京大の記述・論述対策とあわせて、参考書ルート・勉強計画表・共通テスト平均点で学習計画を具体化できます。",
        None,
    ),
    (
        "specialty/kyodai/index.html",
        "京大対策",
        "京大入試の記述対策とあわせて、参考書ルート・勉強計画表・共通テスト平均点で現在地を確認できます。",
        None,
    ),
    (
        "online-juku/ichibashi-titech/index.html",
        "一橋・東京科学大対策",
        "一橋大・東京科学大の配点に合わせて、参考書ルート・勉強計画表・共通テスト平均点で逆算計画を組めます（大学二次試験の理科は対象外）。",
        None,
    ),
    (
        "specialty/hitotsubashi/index.html",
        "一橋大対策",
        "一橋大の数学・英語・論述対策とあわせて、参考書ルート・勉強計画表・共通テスト平均点で現在地を整理できます。",
        ("/online-juku/ichibashi-titech/", "一橋大学・東京科学大学合格コース（オンライン個別指導の受講形態・料金）"),
    ),
    (
        "specialty/tokyo-kagaku/index.html",
        "東京科学大対策",
        "東京科学大の英語・数学対策とあわせて、参考書ルート・勉強計画表・共通テスト平均点で計画を整理できます（大学二次試験の理科は対象外）。",
        ("/online-juku/ichibashi-titech/", "一橋大学・東京科学大学合格コース（オンライン個別指導の受講形態・料金）"),
    ),
    (
        "online-juku/igakubu/index.html",
        "医学部対策",
        "医学部の英語・数学・国語・小論文・面接対策（二次試験の理科は除く）とあわせて、参考書ルート・勉強計画表・共通テスト平均点を活用できます。",
        None,
    ),
    (
        "specialty/igakubu-juku/index.html",
        "医学部対策",
        "医学部の英語・数学・国語・小論文・面接対策（二次試験の理科は除く）とあわせて、参考書ルート・勉強計画表・共通テスト平均点を活用できます。",
        None,
    ),
    (
        "specialty/igakubu-kokkouritsu/index.html",
        "国公立医学部対策",
        "国公立医学部の共通テスト配点とあわせて、参考書ルート・勉強計画表・共通テスト平均点で目標点を確認できます（二次試験の理科は除く）。",
        None,
    ),
    (
        "specialty/igakubu-shiritsu/index.html",
        "私立医学部対策",
        "私立医学部の併願判断（二次試験の理科は除く）とあわせて、参考書ルート・勉強計画表・共通テスト平均点を活用できます。",
        None,
    ),
]


def step9a_hubs_to_tools() -> int:
    updated = 0
    for rel_file, label, lead, extra_link in NATIONAL_MEDICAL_HUBS:
        fp = ROOT / rel_file
        if not fp.exists():
            continue
        orig = fp.read_text(encoding="utf-8")
        if 'id="free-tools-hub-links"' in orig:
            continue
        extra_li = ""
        if extra_link and extra_link[0] not in orig:
            extra_li = f'<li><a href="{extra_link[0]}">{extra_link[1]}</a>：週次計画・記述添削の進め方と料金</li>'
        block = (
            f'<section id="free-tools-hub-links">'
            f'<h2>{label}とあわせて使える無料ツール・一次データ</h2>'
            f'<p class="s58-island">{lead}</p>'
            f'<ul>'
            f'<li><a href="/daigaku-juken/sankosho-route/level-betsu/">志望校別参考書ルート（日東駒専・MARCH・早慶・旧帝大・東京一工）</a>：24分野の進め方と印刷用ガイド</li>'
            f'<li><a href="/tools/benkyo-keikaku/">大学受験の勉強計画表を自動作成（無料ツール）</a>：試験日と勉強時間から週別・日別配分を逆算</li>'
            f'<li><a href="/data/kyotsu-heikinten/">共通テスト平均点 2026・2025年度の科目別比較（CSV/JSON対応）</a>：共テボーダー・配点戦略の確認に活用</li>'
            f'<li><a href="/juku/toriaezu-juku/">とりあえず塾を探している人向けの選び方と45分無料相談の使い方</a>：入塾を迷っている段階の確認点</li>'
            f'{extra_li}'
            f'</ul>'
            f'</section>'
        )
        if "</main>" in orig:
            fp.write_text(orig.replace("</main>", block + "\n</main>", 1), encoding="utf-8")
            updated += 1
    return updated


def step9b_expand_free_tools_reverse_links() -> int:
    extra_links = (
        '<a href="/specialty/todai/">東大入試対策</a>'
        '<a href="/online-juku/kyodai/">京大合格コース</a>'
        '<a href="/specialty/kyodai/">京大入試対策</a>'
        '<a href="/online-juku/ichibashi-titech/">一橋・東京科学大合格コース</a>'
        '<a href="/specialty/hitotsubashi/">一橋大入試対策</a>'
        '<a href="/specialty/tokyo-kagaku/">東京科学大入試対策</a>'
        '<a href="/online-juku/igakubu/">医学部合格コース（二次理科除く）</a>'
        '<a href="/specialty/igakubu-juku/">医学部完全対策</a>'
        '<a href="/juku/toriaezu-juku/">とりあえず塾を探している人へ</a>'
    )
    anchor = '<a href="/online-juku/todai/">東大合格コース</a>'
    updated = 0
    for tool_rel in (
        "tools/benkyo-keikaku/index.html",
        "data/kyotsu-heikinten/index.html",
        "daigaku-juken/sankosho-route/level-betsu/index.html",
    ):
        fp = ROOT / tool_rel
        if not fp.exists():
            continue
        orig = fp.read_text(encoding="utf-8")
        if "/online-juku/igakubu/" in orig:
            continue
        if anchor in orig:
            fp.write_text(orig.replace(anchor, anchor + extra_links, 1), encoding="utf-8")
            updated += 1
    return updated


def step9c_toriaezu_hub_links() -> int:
    fp = ROOT / "juku/toriaezu-juku/index.html"
    if not fp.exists():
        return 0
    orig = fp.read_text(encoding="utf-8")
    if 'id="toriaezu-tools-and-hubs"' in orig:
        return 0
    block = (
        '<section id="toriaezu-tools-and-hubs">'
        '<h2>無料相談の前に使える無料ツール・志望校別ガイド</h2>'
        '<p class="s58-island">志望校が固まっている人も迷っている人も、無料ツールと志望校別ガイドから現在地を整理できます。</p>'
        '<ul>'
        '<li><a href="/daigaku-juken/sankosho-route/level-betsu/">志望校別参考書ルート（日東駒専・MARCH・早慶・旧帝大・東京一工）</a></li>'
        '<li><a href="/tools/benkyo-keikaku/">大学受験の勉強計画表を自動作成（無料ツール）</a></li>'
        '<li><a href="/data/kyotsu-heikinten/">共通テスト平均点 2026・2025年度の科目別比較</a></li>'
        '</ul>'
        '<p>志望校別の対策ページ：'
        '<a href="/online-juku/todai/">東大</a> ／ '
        '<a href="/online-juku/kyodai/">京大</a> ／ '
        '<a href="/online-juku/ichibashi-titech/">一橋・東京科学大</a> ／ '
        '<a href="/online-juku/igakubu/">医学部（二次理科除く）</a> ／ '
        '<a href="/online-juku/sokei/">早慶</a> ／ '
        '<a href="/online-juku/march/">MARCH</a> ／ '
        '<a href="/online-juku/seiseimeigaku/">成成明学</a> ／ '
        '<a href="/online-juku/kankandoritsu/">関関同立</a> ／ '
        '<a href="/area/">地域別ガイド</a></p>'
        '</section>\n'
    )
    marker = '<nav aria-label="関連ページ" class="jump-links">'
    if marker in orig:
        fp.write_text(orig.replace(marker, block + marker, 1), encoding="utf-8")
        return 1
    return 0


def main() -> None:
    c1 = step9a_hubs_to_tools()
    c2 = step9b_expand_free_tools_reverse_links()
    c3 = step9c_toriaezu_hub_links()
    print(f"Step 9 (hubs={c1}, free_tools_reverse={c2}, toriaezu_hub={c3})")


if __name__ == "__main__":
    main()
