#!/usr/bin/env python3
"""Step 18 (中学受験・高校受験・不登校/発達支援・推薦/総合型選抜・小論文 全105ページ強化, idempotent):
- Enhance all 105 pages across 8 high-intent personal-juku clusters:
  1. 中学受験 (`/chugaku-juken/` 36 + `/junior-high-exam/` 1 = 37 pages)
  2. 高校受験 (`/koko-juken/` 25 pages)
  3. 不登校・発達支援 (`/futoko/` 1 + `/hattatsu/` 1 = 2 pages; strictly within
     学習支援・個別指導 scope, zero medical/diagnosis/therapy/guarantee claims)
  4. 推薦・総合型選抜・小論文 (`/suisen/` 17 + `/suisen-taisaku/` 13 + `/shoronbun-gakubu/` 11 = 41 pages)
- Adds cluster-tailored annual total cost transparency (入塾金0円・季節講習別建てなし),
  relevant free tools & hub cross-links, and page-specific prefilled official LINE (@670gzfpd) CTA.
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


def _build_block(cluster: str, rel: str, short_title: str) -> str:
    slug_id = rel.strip("/").replace("/", "-")

    if cluster == "chugaku":
        heading = "中学受験の個別フォロー・年間総額と無料相談（入塾金0円）"
        lead = (
            "中学受験は算数・国語・理科・社会の4科目に対応し、東大教育学部卒の代表・黒田清友が全回1対1で担当します。"
            "大手進学塾の復習・宿題整理だけの併用も、入塾金0円・季節講習の別建てなしで始められます。"
        )
        links = (
            '<li><a href="/chugaku-juken/">中学受験対策ガイド一覧</a> ／ <a href="/junior-high-exam/">中学受験オンライン個別指導</a> ／ <a href="/online-juku/chugaku-juken/">中学受験合格コース</a></li>'
            '<li><a href="/pricing/">料金・プラン（月額20,000円〜120,000円・税込・月4セット／12か月一括2か月分無料）</a></li>'
            '<li><a href="/juku/toriaezu-juku/">とりあえず塾を探している人へ（45分無料相談の使い方）</a> ／ <a href="/area/">全国47都道府県・地域別ガイド</a></li>'
        )
        msg = urllib.parse.quote(
            f"「{short_title}」のページを見ました。学年・志望校・現在の塾や家庭学習の状況を伝えるので、中学受験の進め方を相談したいです。［サイト:{rel}］"
        )
    elif cluster == "koko":
        heading = "高校受験の5科目対策・内申ツール・年間総額（入塾金0円）"
        lead = (
            "高校受験は英語・数学・国語・理科・社会の5科目と定期テスト・内申対策に対応しています。"
            "入塾金0円・季節講習の別建てなし（市販教材費のみ実費）で、月額20,000円〜120,000円（税込・月4セット）から選べます。"
        )
        links = (
            '<li><a href="/koko-juken/">高校受験対策ガイド一覧</a> ／ <a href="/online-juku/koko-juken/">高校受験合格コース</a> ／ <a href="/tools/naishin-keisan/">内申点計算ツール（無料）</a></li>'
            '<li><a href="/tools/benkyo-keikaku/">勉強計画表を自動作成（無料ツール）</a> ／ <a href="/pricing/">料金・プラン（12か月一括2か月分無料）</a></li>'
            '<li><a href="/juku/toriaezu-juku/">とりあえず塾を探している人へ（45分無料相談）</a> ／ <a href="/area/">全国47都道府県・地域別ガイド</a></li>'
        )
        msg = urllib.parse.quote(
            f"「{short_title}」のページを見ました。学年・志望高校・内申や模試の状況を伝えるので、高校受験の進め方を相談したいです。［サイト:{rel}］"
        )
    elif cluster == "support":
        heading = "学習支援の範囲・料金の透明性と安心して相談できる入口"
        lead = (
            "黒田塾は学習支援・個別指導の範囲でお子さまのペースに合わせた勉強計画と1対1指導を行います"
            "（医療・診断・療育などの専門対応や結果の保証は行っていません）。"
            "入塾金0円・季節講習の別建てなしで、通話が負担な場合はLINEのテキスト相談のみでも歓迎しています。"
        )
        links = (
            '<li><a href="/futoko/">不登校の生徒の学習支援</a> ／ <a href="/hattatsu/">発達特性のある生徒の学習支援</a> ／ <a href="/online-juku/futoko/">不登校オンライン個別指導</a></li>'
            '<li><a href="/pricing/">料金・プラン（月額20,000円〜120,000円・税込・月4セット／体験授業60分3,000円）</a></li>'
            '<li><a href="/juku/toriaezu-juku/">入塾を迷っている段階での45分無料相談の使い方</a> ／ <a href="/for-parents/">保護者の方へ</a></li>'
        )
        msg = urllib.parse.quote(
            f"「{short_title}」のページを見ました。お子さまの学年と今の学習状況・負担にならない進め方を相談したいです（テキスト相談のみ希望も可）。［サイト:{rel}］"
        )
    else:  # suisen / shoronbun
        heading = "推薦・総合型選抜・小論文の1対1添削と無料ツール（入塾金0円）"
        lead = (
            "志望理由書・小論文・面接対策を、東大教育学部卒の代表・黒田清友が1対1で直接添削します。"
            "単発添削（1答案3,000円）から試せて、入塾金0円・季節講習の別建てなし。一般入試との併願計画も一貫して設計します。"
        )
        links = (
            '<li><a href="/suisen/">推薦・総合型選抜ガイド</a> ／ <a href="/suisen-taisaku/">推薦対策一覧</a> ／ <a href="/shoronbun-gakubu/">学部別小論文対策</a> ／ <a href="/online-juku/suisen/">推薦合格コース</a></li>'
            '<li><a href="/kijutsu/shoronbun/">小論文の記述対策</a> ／ <a href="/daigaku-juken/sankosho-route/level-betsu/">志望校別参考書ルート（24分野）</a> ／ <a href="/tools/benkyo-keikaku/">勉強計画表自動作成（無料ツール）</a></li>'
            '<li><a href="/pricing/">料金・プラン（単発添削3,000円〜／月額20,000円〜120,000円）</a> ／ <a href="/juku/toriaezu-juku/">45分無料相談の使い方</a></li>'
        )
        msg = urllib.parse.quote(
            f"「{short_title}」のページを見ました。志望大学・学部と推薦/総合型・小論文の課題を伝えるので、添削や併願計画を相談したいです。［サイト:{rel}］"
        )

    return (
        '<section id="step18-cluster-guide">'
        f'<h2>{heading}</h2>'
        f'<p class="s58-island">{lead}</p>'
        f'<ul>{links}</ul>'
        '<p>無理な勧誘はありません。現状の整理だけでも、'
        f'<a href="https://line.me/R/oaMessage/%40670gzfpd/?{msg}" target="_blank" rel="noopener" data-line-cta="step18-{slug_id}">公式LINE（@670gzfpd）で無料相談する</a>'
        '（45分無料面談・テキスト相談のみOK・原則24時間以内に代表の黒田が直接返信）からご相談ください。</p>'
        '</section>'
    )


def main() -> None:
    groups = [
        ("chugaku", ["chugaku-juken", "junior-high-exam"]),
        ("koko", ["koko-juken"]),
        ("support", ["futoko", "hattatsu"]),
        ("suisen", ["suisen", "suisen-taisaku", "shoronbun-gakubu"]),
    ]
    counts = {}
    for cluster, dirs in groups:
        c = 0
        for d in dirs:
            p = ROOT / d
            if not p.exists():
                continue
            for fp in sorted(p.rglob("index.html")):
                orig = fp.read_text(encoding="utf-8")
                if 'id="step18-cluster-guide"' in orig:
                    continue
                rel = "/" + str(fp.relative_to(ROOT)).replace("index.html", "")
                short_title = _page_title(orig, d)
                block = _build_block(cluster, rel, short_title)
                if "</main>" in orig:
                    fp.write_text(orig.replace("</main>", block + "\n</main>", 1), encoding="utf-8")
                    c += 1
        counts[cluster] = c
    print("Step 18:", counts, "total=", sum(counts.values()))


if __name__ == "__main__":
    main()
