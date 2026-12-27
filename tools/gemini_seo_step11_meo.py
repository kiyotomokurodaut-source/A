#!/usr/bin/env python3
"""Step 11 (MEO / Local SEO強化, idempotent):
- 11-A: Inject region-specific Schema.org `Service` node into `@graph` JSON-LD
        on all 20 regional `/area/*/` pages (matching `/area/index.html` schema
        with exact City + AdministrativeArea `areaServed`, Service-Area Business
        `availableChannel`, and `provider` -> `#organization`, without exposing
        any street address).
- 11-B: Add a unified Service-Area Business / NAP & consultation summary block
        (`id="meo-sab-profile"`) on all 21 `/area/` pages so site copy matches
        Google Business Profile (非店舗型ビジネス・全国47都道府県オンライン・
        東京都内対面応相談・電話 090-8473-2403・公式LINE @670gzfpd・
        特商法住所は請求に応じて開示).
- 11-C: Wire all 9 `/chiho-juku/` pages to the 3 free tools + `/juku/toriaezu-juku/`
        + `/area/` (preserving 「二次試験の理科は除く」 on `igakubu-online`).
"""
import json
import pathlib
import re

ROOT = pathlib.Path("public")

AREA_GEO = {
    "chiba": ("千葉エリア（千葉市・船橋市・柏市ほか千葉県全域）", [{"@type": "AdministrativeArea", "name": "千葉県"}, {"@type": "City", "name": "千葉市"}, {"@type": "City", "name": "船橋市"}, {"@type": "City", "name": "柏市"}]),
    "fukuoka": ("福岡エリア（福岡市・久留米市ほか福岡県全域）", [{"@type": "AdministrativeArea", "name": "福岡県"}, {"@type": "City", "name": "福岡市"}]),
    "hiroshima": ("広島エリア（広島市・福山市ほか広島県全域）", [{"@type": "AdministrativeArea", "name": "広島県"}, {"@type": "City", "name": "広島市"}]),
    "kanazawa": ("金沢エリア（金沢市ほか石川県・北陸全域）", [{"@type": "AdministrativeArea", "name": "石川県"}, {"@type": "City", "name": "金沢市"}]),
    "kitakyushu": ("北九州エリア（北九州市・小倉周辺ほか）", [{"@type": "AdministrativeArea", "name": "福岡県"}, {"@type": "City", "name": "北九州市"}]),
    "kobe": ("神戸エリア（神戸市・西宮市・芦屋市ほか兵庫県全域）", [{"@type": "AdministrativeArea", "name": "兵庫県"}, {"@type": "City", "name": "神戸市"}, {"@type": "City", "name": "西宮市"}]),
    "kyoto": ("京都エリア（京都市ほか京都府全域）", [{"@type": "AdministrativeArea", "name": "京都府"}, {"@type": "City", "name": "京都市"}]),
    "nagoya": ("名古屋エリア（名古屋市ほか愛知県・東海全域）", [{"@type": "AdministrativeArea", "name": "愛知県"}, {"@type": "City", "name": "名古屋市"}]),
    "niigata": ("新潟エリア（新潟市・長岡市ほか新潟県全域）", [{"@type": "AdministrativeArea", "name": "新潟県"}, {"@type": "City", "name": "新潟市"}]),
    "okayama": ("岡山エリア（岡山市・倉敷市ほか岡山県全域）", [{"@type": "AdministrativeArea", "name": "岡山県"}, {"@type": "City", "name": "岡山市"}]),
    "osaka": ("大阪エリア（大阪市・堺市・豊中市ほか大阪府全域）", [{"@type": "AdministrativeArea", "name": "大阪府"}, {"@type": "City", "name": "大阪市"}, {"@type": "City", "name": "堺市"}]),
    "saitama-omiya": ("さいたま・大宮エリア（さいたま市・川口市・浦和ほか埼玉県全域）", [{"@type": "AdministrativeArea", "name": "埼玉県"}, {"@type": "City", "name": "さいたま市"}]),
    "sapporo": ("札幌エリア（札幌市ほか北海道全域）", [{"@type": "AdministrativeArea", "name": "北海道"}, {"@type": "City", "name": "札幌市"}]),
    "sendai": ("仙台エリア（仙台市ほか宮城県・東北全域）", [{"@type": "AdministrativeArea", "name": "宮城県"}, {"@type": "City", "name": "仙台市"}]),
    "shizuoka": ("静岡エリア（静岡市・浜松市ほか静岡県全域）", [{"@type": "AdministrativeArea", "name": "静岡県"}, {"@type": "City", "name": "静岡市"}, {"@type": "City", "name": "浜松市"}]),
    "tokyo-23ku": ("東京23区エリア（オンライン専業＋東京都内対面・出講応相談）", [{"@type": "AdministrativeArea", "name": "東京都"}, {"@type": "City", "name": "東京23区"}]),
    "tokyo-taimen": ("東京都内（対面授業・出講応相談＋オンライン個別指導）", [{"@type": "AdministrativeArea", "name": "東京都"}]),
    "tokyo-tama": ("東京・多摩エリア（八王子・立川・町田・武蔵野ほか）", [{"@type": "AdministrativeArea", "name": "東京都"}, {"@type": "City", "name": "八王子市"}, {"@type": "City", "name": "立川市"}, {"@type": "City", "name": "町田市"}]),
    "utsunomiya": ("宇都宮エリア（宇都宮市ほか栃木県全域）", [{"@type": "AdministrativeArea", "name": "栃木県"}, {"@type": "City", "name": "宇都宮市"}]),
    "yokohama-kawasaki": ("横浜・川崎エリア（横浜市・川崎市ほか神奈川県全域）", [{"@type": "AdministrativeArea", "name": "神奈川県"}, {"@type": "City", "name": "横浜市"}, {"@type": "City", "name": "川崎市"}]),
}

RE_LD = re.compile(r'(<script[^>]+application/ld\+json[^>]*>)(.*?)(</script>)', re.S)


def step11a_area_service_schema() -> int:
    updated = 0
    for slug, (area_label, area_served) in sorted(AREA_GEO.items()):
        fp = ROOT / "area" / slug / "index.html"
        if not fp.exists():
            continue
        orig = fp.read_text(encoding="utf-8")
        service_id = f"https://kurodaschool.jp/area/{slug}/#service"
        if service_id in orig:
            continue

        replaced = False

        def _inject(m: re.Match) -> str:
            nonlocal replaced
            if replaced:
                return m.group(0)
            try:
                data = json.loads(m.group(2))
            except Exception:
                return m.group(0)
            if not isinstance(data, dict) or "@graph" not in data or not isinstance(data["@graph"], list):
                return m.group(0)
            if any(isinstance(n, dict) and n.get("@id") == service_id for n in data["@graph"]):
                return m.group(0)
            tokyo_note = "東京都内は対面授業・出講も応相談。" if slug.startswith("tokyo") else ""
            service_node = {
                "@type": "Service",
                "@id": service_id,
                "name": f"黒田塾のオンライン個別指導（{area_label}）",
                "url": f"https://kurodaschool.jp/area/{slug}/",
                "description": (
                    f"{area_label}から受講できる、東大教育学部卒の代表・黒田清友による1対1のオンライン個別指導。"
                    f"{tokyo_note}入塾金なし・季節講習の別建てなし。無料面談45分。"
                ),
                "provider": {"@id": "https://kurodaschool.jp/#organization"},
                "dateModified": "2026-12-27",
                "areaServed": area_served + [{"@type": "Country", "name": "日本"}],
                "availableChannel": {
                    "@type": "ServiceChannel",
                    "serviceUrl": f"https://kurodaschool.jp/area/{slug}/",
                    "servicePhone": {
                        "@type": "ContactPoint",
                        "telephone": "+81-90-8473-2403",
                        "contactType": "customer support",
                        "availableLanguage": "ja",
                        "areaServed": "JP",
                    },
                    "serviceLocation": {
                        "@type": "VirtualLocation",
                        "url": f"https://kurodaschool.jp/area/{slug}/",
                    },
                },
                "availableLanguage": "ja",
                "serviceType": "オンライン個別指導塾（大学受験・高校受験・中学受験）",
            }
            data["@graph"].insert(0, service_node)
            replaced = True
            return m.group(1) + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + m.group(3)

        new_txt = RE_LD.sub(_inject, orig)
        if replaced and new_txt != orig:
            fp.write_text(new_txt, encoding="utf-8")
            updated += 1
    return updated


def step11b_area_sab_profile() -> int:
    updated = 0
    for fp in sorted((ROOT / "area").rglob("index.html")):
        orig = fp.read_text(encoding="utf-8")
        if 'id="meo-sab-profile"' in orig:
            continue
        rel = "/" + str(fp.relative_to(ROOT)).replace("index.html", "")
        slug = rel.strip("/").split("/")[-1] if rel != "/area/" else ""
        area_label = AREA_GEO[slug][0] if slug in AREA_GEO else "全国47都道府県（オンライン専業＋東京都内のみ対面応相談）"
        block = (
            '<section id="meo-sab-profile">'
            '<h2>黒田塾の基本情報・対応エリア（公式プロフィール統一情報）</h2>'
            '<div class="table-scroll"><table class="guide-table">'
            '<caption>黒田塾の公式事業者情報（非店舗型オンライン個別指導）</caption>'
            '<tbody>'
            '<tr><th scope="row">正式名称・運営</th><td>黒田塾（代表・講師：黒田清友／東京大学教育学部卒）</td></tr>'
            f'<tr><th scope="row">対応エリア</th><td>{area_label}（全国47都道府県オンライン対応／東京都内のみ対面・出講応相談）</td></tr>'
            '<tr><th scope="row">指導形態・所在地</th><td>教室を持たないオンライン専業の個人塾（特商法上の住所は<a href="/legal/">特定商取引法に基づく表記</a>の通り請求に応じて開示）</td></tr>'
            '<tr><th scope="row">連絡先・受付</th><td>公式LINE（<a href="https://lin.ee/VKV65IQ" target="_blank" rel="noopener">@670gzfpd</a>）／電話 090-8473-2403（オンライン相談は24時間受付・原則24時間以内に返信）</td></tr>'
            '<tr><th scope="row">同名塾との見分け方</th><td>茨城県水戸市の「オンライン黒田塾」等とは一切無関係です。詳細は<a href="/naming/">「黒田塾」の見分け方</a>をご確認ください。</td></tr>'
            '</tbody></table></div>'
            '</section>'
        )
        if "</main>" in orig:
            fp.write_text(orig.replace("</main>", block + "\n</main>", 1), encoding="utf-8")
            updated += 1
    return updated


def step11c_chiho_juku_links() -> int:
    updated = 0
    for fp in sorted((ROOT / "chiho-juku").rglob("index.html")):
        orig = fp.read_text(encoding="utf-8")
        if 'id="free-tools-hub-links"' in orig:
            continue
        is_igakubu = "igakubu-online" in str(fp)
        lead = (
            "地方から医学部を目指す場合も、英語・数学・国語・小論文・面接（二次試験の理科は除く）の計画づくりに無料ツールと一次データを活用できます。"
            if is_igakubu
            else "近くに難関大専門の塾がない地域でも、志望校別の参考書ルート・勉強計画表・共通テスト平均点と地域別ガイドを組み合わせて現在地を整理できます。"
        )
        block = (
            '<section id="free-tools-hub-links">'
            '<h2>地方からの受験計画に使える無料ツール・地域別ガイド</h2>'
            f'<p class="s58-island">{lead}</p>'
            '<ul>'
            '<li><a href="/daigaku-juken/sankosho-route/level-betsu/">志望校別参考書ルート（日東駒専・MARCH・早慶・旧帝大・東京一工）</a>：24分野の進め方と印刷用ガイド</li>'
            '<li><a href="/tools/benkyo-keikaku/">大学受験の勉強計画表を自動作成（無料ツール）</a>：試験日と勉強時間から週別・日別配分を逆算</li>'
            '<li><a href="/data/kyotsu-heikinten/">共通テスト平均点 2026・2025年度の科目別比較（CSV/JSON対応）</a>：共テ目標点と配点確認に活用</li>'
            '<li><a href="/juku/toriaezu-juku/">とりあえず塾を探している人向けの選び方と45分無料相談の使い方</a>：入塾を迷っている段階の確認点</li>'
            '<li><a href="/area/">全国47都道府県・地域別オンライン塾ガイド</a>：主要20エリアの通塾比較と年間総額</li>'
            '</ul>'
            '</section>'
        )
        if "</main>" in orig:
            fp.write_text(orig.replace("</main>", block + "\n</main>", 1), encoding="utf-8")
            updated += 1
    return updated


def main() -> None:
    c1 = step11a_area_service_schema()
    c2 = step11b_area_sab_profile()
    c3 = step11c_chiho_juku_links()
    print(f"Step 11 MEO (area_service_schema={c1}, area_sab_profile={c2}, chiho_juku_links={c3})")


if __name__ == "__main__":
    main()
