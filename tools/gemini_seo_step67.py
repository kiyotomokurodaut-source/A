#!/usr/bin/env python3
"""Step 6 + Step 7 (idempotent):
- Step 6: Enhance all 21 /area/ pages with area-tailored local-commute vs online comparison table,
          explicit annual total cost breakdown (入塾金0円・季節講習別建てなし・12か月一括2か月分無料),
          and contextual official LINE (@670gzfpd) free consultation CTA.
- Step 7: Wire bidirectional navigation between the 8 core university-group hubs
          (MARCH, 早慶, 成成明学, 関関同立 across /online-juku/ and /specialty/)
          and the 3 new high-value free tools/data pages
          (/tools/benkyo-keikaku/, /data/kyotsu-heikinten/, /daigaku-juken/sankosho-route/level-betsu/),
          plus mutual link & annual cost check on seiseimeigaku.
"""
import pathlib
import urllib.parse

ROOT = pathlib.Path("public")

AREA_CONTEXT = {
    "/area/": ("全国47都道府県", "教室を持たないオンライン専業（東京都内のみ対面・出講応相談）で、地域による指導の質や料金の差をなくしています。"),
    "/area/chiba/": ("千葉エリア", "総武線・京葉線・常磐線沿線での通塾移動や部活後の時間ロスを省き、東大・早慶・MARCH・千葉大対策に演習時間を充てられます。"),
    "/area/fukuoka/": ("福岡エリア", "天神・博多への通塾時間を削り、九州大学や東京圏（東大・早慶・MARCH）併願の記述添削を自宅で受けられます。"),
    "/area/hiroshima/": ("広島エリア", "広島大や難関国公立・関西圏私大の記述対策を、移動時間ゼロで東大教育学部卒の代表から直接受けられます。"),
    "/area/kanazawa/": ("金沢エリア", "冬の悪天候や通塾距離に左右されず、金沢大・旧帝大・難関私大の週次計画と答案添削を継続できます。"),
    "/area/kitakyushu/": ("北九州エリア", "小倉周辺への移動負担をなくし、九州大・国公立大・難関私大に向けた個別カリキュラムを自宅で回せます。"),
    "/area/kobe/": ("神戸エリア", "三宮周辺への通塾や学校課題との両立負担を減らし、神戸大・京大・阪大・関関同立の記述対策に集中できます。"),
    "/area/kyoto/": ("京都エリア", "京大・同志社・立命館などの記述・論述対策を、予備校と併用しながら答案添削と週次計画に特化して受けられます。"),
    "/area/nagoya/": ("名古屋エリア", "名駅・栄への通塾時間を演習に回し、名古屋大・南山中学・南山大や首都圏難関大の併願計画を一貫して管理できます。"),
    "/area/niigata/": ("新潟エリア", "冬季の移動負担や近隣の難関大専門塾の少なさを解消し、全国同一料金で東大卒代表の1対1指導を受けられます。"),
    "/area/okayama/": ("岡山エリア", "岡山駅周辺への通塾時間を省き、岡山大・難関国公立・関関同立の配点に合わせた週次計画と添削を続けられます。"),
    "/area/osaka/": ("大阪エリア", "梅田・難波・天王寺の大手予備校と併用しつつ、阪大・大阪公立大・関関同立の記述添削と復習計画だけを補完できます。"),
    "/area/saitama-omiya/": ("さいたま・大宮エリア", "大宮周辺の大手塾・予備校と併用し、週次の自習計画と東大・早慶・MARCHの記述答案添削を1対1で固められます。"),
    "/area/sapporo/": ("札幌エリア", "冬の積雪時の通塾負担をなくし、北海道大学や首都圏難関大の二次記述対策を自宅で安定して継続できます。"),
    "/area/sendai/": ("仙台エリア", "仙台駅周辺への移動時間を減らし、東北大学や難関私大の英語・数学・国語の答案添削と週次計画を回せます（大学二次理科は対象外）。"),
    "/area/shizuoka/": ("静岡エリア", "静岡・浜松エリアから首都圏・関西圏の難関大（東大・早慶・MARCH・関関同立）を狙う際の情報差と添削不足を埋めます。"),
    "/area/tokyo-23ku/": ("東京23区エリア", "大手予備校の講義と併用し、計画管理と記述添削だけを切り出す使い方が可能です（東京都内は対面授業・出講も応相談）。"),
    "/area/tokyo-taimen/": ("東京都内（対面・オンライン併用）", "基本のオンライン個別指導に加え、東京都内では対面授業・出講も応相談で柔軟に組み合わせられます。"),
    "/area/tokyo-tama/": ("東京・多摩エリア", "都心の大手予備校まで片道1時間かける移動を省き、浮いた時間を過去問演習と添削に充てられます（都内対面も応相談）。"),
    "/area/utsunomiya/": ("宇都宮エリア", "宇都宮駅周辺への送迎や通塾時間を削減し、東北大・筑波大・早慶・MARCH対策の個別指導を自宅で完結できます。"),
    "/area/yokohama-kawasaki/": ("横浜・川崎エリア", "横浜・川崎の大手塾や学校課題と両立しながら、横国大・横市大・早慶・MARCHの記述添削と学習計画を整えられます。"),
}


def step6_enhance_area_pages() -> int:
    updated = 0
    for fp in sorted((ROOT / "area").rglob("index.html")):
        rel = "/" + str(fp.relative_to(ROOT)).replace("index.html", "")
        orig = fp.read_text(encoding="utf-8")
        if 'id="area-online-annual-guide"' in orig:
            continue
        area_name, area_note = AREA_CONTEXT.get(
            rel,
            ("お住まいの地域", "通塾時間ゼロで全国47都道府県から同一料金・同一品質で受講できます。"),
        )
        msg = urllib.parse.quote(
            f"「{area_name}」のページを見ました。学年・志望校・今の状況を伝えるので、オンライン個別指導の進め方を相談したいです。［サイト:{rel}］"
        )
        block = (
            f'<section id="area-online-annual-guide">'
            f'<h2>{area_name}の通塾とオンライン個別指導の比較・年間総額</h2>'
            f'<p class="s58-island">{area_name}からでも入塾金0円・季節講習の別建てなしで、東大教育学部卒の代表が全回1対1で担当します。</p>'
            f'<p>{area_note}</p>'
            f'<div class="table-scroll"><table class="guide-table">'
            f'<caption>{area_name}での塾選び：通塾型と黒田塾（オンライン個別）の比較（2026年12月時点）</caption>'
            f'<thead><tr><th scope="col">比較項目</th><th scope="col">地域の通塾型（一般的）</th><th scope="col">黒田塾（オンライン個別）</th></tr></thead>'
            f'<tbody>'
            f'<tr><th scope="row">移動・送迎時間</th><td>往復30〜90分・天候や部活の影響を受けやすい</td><td>移動0分（自宅から受講／都内のみ対面も応相談）</td></tr>'
            f'<tr><th scope="row">担当講師</th><td>アルバイト講師や年度途中の交代があることも</td><td>東大教育学部卒の代表・黒田清友が全回担当（交代なし）</td></tr>'
            f'<tr><th scope="row">入塾金・季節講習</th><td>入塾金や夏期・冬期講習が別建てになりやすい</td><td>入塾金0円・季節講習の別建てなし（市販教材費のみ実費）</td></tr>'
            f'<tr><th scope="row">月額・年間総額の目安</th><td>講習費込みで年間総額が読みにくい</td><td>月額20,000円（面談のみ）〜120,000円（税込・月4セット）。12か月一括前払いは2か月分無料</td></tr>'
            f'<tr><th scope="row">試しやすい入口</th><td>入会前提の説明会が多い</td><td>45分の無料相談（テキストのみOK）／体験授業60分3,000円／単発添削1答案3,000円</td></tr>'
            f'</tbody></table></div>'
            f'<p>料金の正本は<a href="/pricing/">料金・プラン</a>をご確認ください。{area_name}からの受験計画や予備校との併用は、'
            f'<a href="https://line.me/R/oaMessage/%40670gzfpd/?{msg}" target="_blank" rel="noopener" data-line-cta="area-annual-{rel.strip("/").replace("/", "-")}">公式LINE（@670gzfpd）で無料相談する</a>'
            f'からそのままご相談いただけます（相談だけでも歓迎・無理な勧誘なし・原則24時間以内に返信）。</p>'
            f'</section>'
        )
        if "</main>" in orig:
            fp.write_text(orig.replace("</main>", block + "\n</main>", 1), encoding="utf-8")
            updated += 1
    return updated


def step7_wire_university_hubs_and_free_tools() -> tuple[int, int, int]:
    # 7-A: Add free-tool navigation block to the 8 university-group hubs
    hubs = [
        ("online-juku/march/index.html", "MARCH対策"),
        ("specialty/march/index.html", "MARCH対策"),
        ("online-juku/sokei/index.html", "早慶対策"),
        ("specialty/sokei/index.html", "早慶対策"),
        ("online-juku/seiseimeigaku/index.html", "成成明学対策"),
        ("specialty/seisei-meigaku/index.html", "成成明学対策"),
        ("online-juku/kankandoritsu/index.html", "関関同立対策"),
        ("specialty/kankandoritsu/index.html", "関関同立対策"),
    ]
    hubs_updated = 0
    for rel_file, label in hubs:
        fp = ROOT / rel_file
        if not fp.exists():
            continue
        orig = fp.read_text(encoding="utf-8")
        if 'id="free-tools-hub-links"' in orig:
            continue
        block = (
            f'<section id="free-tools-hub-links">'
            f'<h2>{label}とあわせて使える無料ツール・一次データ</h2>'
            f'<p class="s58-island">志望校別の参考書ルート・勉強計画表・共通テスト平均点を使って、相談前に現在地を整理できます。</p>'
            f'<ul>'
            f'<li><a href="/daigaku-juken/sankosho-route/level-betsu/">志望校別参考書ルート（日東駒専・MARCH・早慶・旧帝大・東京一工）</a>：24分野の進め方と印刷用ガイド</li>'
            f'<li><a href="/tools/benkyo-keikaku/">大学受験の勉強計画表を自動作成（無料ツール）</a>：試験日と勉強時間から週別・日別配分を逆算</li>'
            f'<li><a href="/data/kyotsu-heikinten/">共通テスト平均点 2026・2025年度の科目別比較（CSV/JSON対応）</a>：共テ利用入試の目標設定に活用</li>'
            f'<li><a href="/juku/toriaezu-juku/">とりあえず塾を探している人向けの選び方と45分無料相談の使い方</a>：入塾を迷っている段階の確認点</li>'
            f'</ul>'
            f'</section>'
        )
        if "</main>" in orig:
            fp.write_text(orig.replace("</main>", block + "\n</main>", 1), encoding="utf-8")
            hubs_updated += 1

    # 7-B: Ensure seiseimeigaku mutual link & annual cost transparency
    seisei_updated = 0
    for rel_file, other_href, other_title in (
        ("online-juku/seiseimeigaku/index.html", "/specialty/seisei-meigaku/", "成成明学の専門対策（学部別配点・併願戦略）"),
        ("specialty/seisei-meigaku/index.html", "/online-juku/seiseimeigaku/", "成成明学合格コース（オンライン個別指導の受講形態・料金）"),
    ):
        fp = ROOT / rel_file
        if not fp.exists():
            continue
        orig = fp.read_text(encoding="utf-8")
        txt = orig
        if other_href not in txt and 'id="seisei-crosslink"' not in txt:
            cross = (
                f'<section id="seisei-crosslink"><h2>関連する成成明学ページ</h2>'
                f'<p>あわせて<a href="{other_href}">{other_title}</a>も確認すると、対策方針と受講プランの全体像が揃います。</p></section>'
            )
            txt = txt.replace("</main>", cross + "\n</main>", 1)
        if ("入塾金0円" not in txt and "2か月分無料" not in txt) and 'id="annual-cost-summary"' not in txt:
            annual = (
                '<section id="annual-cost-summary">'
                '<h2>入塾金・講習費を含めた年間総額の目安</h2>'
                '<p class="s58-island">黒田塾は入塾金0円・季節講習の別建てなしで、月額プラン×受講月数だけで年間総額が読めます。</p>'
                '<p>継続受講は月額・税込・月4セット（面談のみ20,000円／授業のみ週1回40,000円／面談＋授業 週1回55,000円・週2回90,000円・週3回120,000円）、'
                '12か月一括前払いは2か月分無料です。市販教材費のみ実費。詳細は<a href="/pricing/">料金・プラン</a>をご確認ください。</p>'
                '</section>'
            )
            txt = txt.replace("</main>", annual + "\n</main>", 1)
        if txt != orig:
            fp.write_text(txt, encoding="utf-8")
            seisei_updated += 1

    # 7-C: Add reverse links from the 3 free tools/data pages back to the university-group hubs
    tools_updated = 0
    for tool_rel in (
        "tools/benkyo-keikaku/index.html",
        "data/kyotsu-heikinten/index.html",
        "daigaku-juken/sankosho-route/level-betsu/index.html",
    ):
        fp = ROOT / tool_rel
        if not fp.exists():
            continue
        orig = fp.read_text(encoding="utf-8")
        if 'id="univ-group-hub-links"' in orig:
            continue
        if tool_rel.startswith("daigaku-juken/sankosho-route/level-betsu/"):
            rev_block = (
                '<section id="univ-group-hub-links" style="max-width:1160px;width:92%;margin:0 auto 24px;'
                'padding:18px 22px;border:1px solid #dce5e4;border-radius:12px;background:#fff">'
                '<h2 style="font-size:1.15rem;margin-bottom:8px">志望大学群別の対策コース・専門ガイド</h2>'
                '<p style="display:flex;flex-wrap:wrap;gap:12px">'
                '<a href="/online-juku/todai/">東大合格コース</a>'
                '<a href="/online-juku/sokei/">早慶合格コース</a>'
                '<a href="/specialty/sokei/">早慶完全対策</a>'
                '<a href="/online-juku/march/">MARCH合格コース</a>'
                '<a href="/specialty/march/">MARCH完全対策</a>'
                '<a href="/online-juku/kankandoritsu/">関関同立合格コース</a>'
                '<a href="/online-juku/seiseimeigaku/">成成明学合格コース</a>'
                '<a href="/area/">全国47都道府県・地域別ガイド</a>'
                '</p></section>'
            )
        else:
            rev_block = (
                '<section class="ks-pane" id="univ-group-hub-links">'
                '<h2>志望大学群別の対策コース・専門ガイド</h2>'
                '<p>計画や数値が見えたら、志望大学群ごとの配点と個別指導の進め方も確認できます。</p>'
                '<div class="ks-links">'
                '<a href="/online-juku/todai/">東大合格コース</a>'
                '<a href="/online-juku/sokei/">早慶合格コース</a>'
                '<a href="/specialty/sokei/">早慶完全対策</a>'
                '<a href="/online-juku/march/">MARCH合格コース</a>'
                '<a href="/specialty/march/">MARCH完全対策</a>'
                '<a href="/online-juku/kankandoritsu/">関関同立合格コース</a>'
                '<a href="/online-juku/seiseimeigaku/">成成明学合格コース</a>'
                '<a href="/area/">全国47都道府県・地域別ガイド</a>'
                '</div></section>'
            )
        if "</main>" in orig:
            fp.write_text(orig.replace("</main>", rev_block + "\n</main>", 1), encoding="utf-8")
            tools_updated += 1

    return hubs_updated, seisei_updated, tools_updated


def main() -> None:
    a_cnt = step6_enhance_area_pages()
    h_cnt, s_cnt, t_cnt = step7_wire_university_hubs_and_free_tools()
    print(f"Step 6 (/area/ pages enhanced): {a_cnt}")
    print(f"Step 7 (hubs={h_cnt}, seiseimeigaku={s_cnt}, free_tools_reverse={t_cnt})")


if __name__ == "__main__":
    main()
