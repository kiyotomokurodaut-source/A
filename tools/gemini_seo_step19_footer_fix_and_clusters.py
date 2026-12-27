#!/usr/bin/env python3
"""Step 19 (17ページの二重/未閉じfooter修正 ＋ 未強化10クラスター約387ページへ無料ツール・LINE導線統合, idempotent):
- 19-A: Fix all 17 pages that have duplicate/unclosed `<footer>` tags (side effect of
        earlier r397 merge), preserving any `<section>` content trapped between the
        duplicate footer and the real final `<footer>` by moving it cleanly before `</main>`.
- 19-B: Wire remaining untouched high-intent clusters (`/juku/`, `/hikaku/`, `/online-juku/`,
        `/kakomon-db/`, `/sankosho-db/`, `/moshi/`, `/moshi-katsuyou/`, `/heigan-senryaku/`,
        `/eiken-riyou/`, `/kyotsu-riyou/`) to the 3 flagship free tools, `/juku/toriaezu-juku/`,
        `/kyotsu/`, `/kokuritsu-koryaku/`, and page-specific prefilled official LINE (@670gzfpd) CTA.
"""
import pathlib
import re
import urllib.parse

ROOT = pathlib.Path("public")


def _page_title(txt: str, fallback: str) -> str:
    m = re.search(r"<title>(.*?)</title>", txt, re.S)
    if not m:
        return fallback
    t = re.sub(r"\s+", " ", m.group(1)).strip()
    return t.split("｜")[0].strip() or fallback


def step19a_fix_broken_footers() -> int:
    fixed = 0
    for fp in sorted(ROOT.rglob("index.html")):
        orig = fp.read_text(encoding="utf-8")
        if orig.count("<footer") <= 1 and orig.count("</footer>") <= 1:
            continue
        first_f = orig.find("<footer")
        last_f = orig.rfind("<footer")
        if first_f == -1 or first_f == last_f:
            continue

        between = orig[first_f:last_f]
        # Rescue any <section>...</section> trapped between the duplicate footer and the real final footer
        trapped_sections = re.findall(r"<section\b.*?</section>", between, re.S)
        # Drop the duplicate footer segment (orig[first_f:last_f])
        new_txt = orig[:first_f] + orig[last_f:]
        # Re-insert rescued sections cleanly before </main> if not already present
        if trapped_sections and "</main>" in new_txt:
            to_add = "".join(s for s in trapped_sections if s not in new_txt)
            if to_add:
                new_txt = new_txt.replace("</main>", to_add + "\n</main>", 1)

        if new_txt != orig and new_txt.count("<footer") == 1 and new_txt.count("</footer>") == 1:
            fp.write_text(new_txt, encoding="utf-8")
            fixed += 1
    return fixed


CLUSTER_COPY = {
    "juku": ("塾選びの判断に使える無料ツール・45分無料相談", "入塾金0円・季節講習の別建てなし（月額20,000円〜120,000円・税込・月4セット）。東大教育学部卒の代表・黒田清友が全回1対1で担当します。"),
    "hikaku": ("塾の比較・年間総額とあわせて使える無料ツール", "黒田塾は入塾金0円・季節講習別建てなし・12か月一括前払いで2か月分無料。他塾や予備校との併用（単発添削1答案3,000円〜）も可能です。"),
    "online-juku": ("オンライン個別指導とあわせて使える無料ツール・一次データ", "全国47都道府県から移動時間ゼロで受講可能（東京都内のみ対面・出講応相談）。大学二次試験の理科は対象外です。"),
    "kakomon-db": ("過去問演習とあわせて使える無料ツール・答案添削", "過去問は解いた後の「失点分析と解き直し」で伸びます。黒田塾では単発添削（1答案3,000円）から記述答案を1対1で直接添削します（大学二次理科は対象外）。"),
    "sankosho-db": ("参考書選びの次に使える無料ツール・志望校別ルート", "参考書は「志望校別の順番と終了条件」を決めると迷わず進みます。24分野の印刷用ルートと勉強計画表ツールを無料で使えます。"),
    "moshi": ("模試の復習・判定の次に使える無料ツール・個別相談", "模試の復習から次の模試までの週次計画を逆算できます。模試結果の写真をもとに45分の無料面談で優先順位を整理します。"),
    "moshi-katsuyou": ("模試の復習・判定の次に使える無料ツール・個別相談", "模試の復習から次の模試までの週次計画を逆算できます。模試結果の写真をもとに45分の無料面談で優先順位を整理します。"),
    "heigan-senryaku": ("併願戦略の設計に使える無料ツール・一次データ", "志望校の配点差と共通テスト平均点を照合して、無理のない併願スケジュールを設計できます。"),
    "eiken-riyou": ("英検利用入試とあわせて使える無料ツール・個別相談", "英検スコアの換算・加点と一般入試の配点バランスを踏まえた受験戦略を、45分の無料面談で一緒に整理します。"),
    "kyotsu-riyou": ("共通テスト利用入試に使える無料ツール・平均点データ", "共通テストの科目別平均点比較と全12科目対策を組み合わせて、共テ利用の目標点と併願校を具体化できます。"),
}


def step19b_wire_remaining_clusters() -> int:
    updated = 0
    for d, (heading, lead) in CLUSTER_COPY.items():
        p = ROOT / d
        if not p.exists():
            continue
        for fp in sorted(p.rglob("index.html")):
            orig = fp.read_text(encoding="utf-8")
            # Skip pages already wired by earlier steps
            if any(
                marker in orig
                for marker in (
                    'id="step19-conversion-nav"',
                    'id="free-tools-hub-links"',
                    'id="toriaezu-tools-and-hubs"',
                    'id="kokuritsu-niji-hub-nav"',
                )
            ):
                continue
            rel = "/" + str(fp.relative_to(ROOT)).replace("index.html", "")
            short_title = _page_title(orig, d)
            slug_id = rel.strip("/").replace("/", "-")
            msg = urllib.parse.quote(
                f"「{short_title}」のページを見ました。学年・志望校・今の悩みを伝えるので、進め方を相談したいです。［サイト:{rel}］"
            )
            block = (
                '<section id="step19-conversion-nav">'
                f'<h2>{heading}</h2>'
                f'<p class="s58-island">{lead}</p>'
                '<ul>'
                '<li><a href="/daigaku-juken/sankosho-route/level-betsu/">志望校別参考書ルート（24分野・印刷用ガイド）</a></li>'
                '<li><a href="/tools/benkyo-keikaku/">大学受験の勉強計画表を自動作成（無料ツール）</a></li>'
                '<li><a href="/data/kyotsu-heikinten/">共通テスト平均点 2026・2025年度の科目別比較</a> ／ <a href="/kyotsu/">共通テスト全12科目対策</a></li>'
                '<li><a href="/kokuritsu-koryaku/">難関国公立の二次試験攻略</a> ／ <a href="/juku/toriaezu-juku/">とりあえず塾を探している人へ（45分無料相談）</a></li>'
                '</ul>'
                '<p>現状の整理や学習計画の相談は、'
                f'<a href="https://line.me/R/oaMessage/%40670gzfpd/?{msg}" target="_blank" rel="noopener" data-line-cta="step19-{slug_id}">公式LINE（@670gzfpd）で無料相談する</a>'
                '（相談だけでも歓迎・テキストのみ可・原則24時間以内に代表の黒田が直接返信）からどうぞ。</p>'
                '</section>'
            )
            if "</main>" in orig:
                fp.write_text(orig.replace("</main>", block + "\n</main>", 1), encoding="utf-8")
                updated += 1
    return updated


def main() -> None:
    c_f = step19a_fix_broken_footers()
    c_w = step19b_wire_remaining_clusters()
    print(f"Step 19 (broken_footers_fixed={c_f}, remaining_clusters_wired={c_w})")


if __name__ == "__main__":
    main()
