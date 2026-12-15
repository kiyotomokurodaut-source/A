#!/usr/bin/env python3
"""r203: メソッド・信頼ウェーブ（計画 method-trust-wave-plan-r203-2026-12-10）。

対象6ページのみに、既存の「黒田式メソッド」への接続と信頼・実績ブロックを
マーカー方式で冪等に適用する。title は変更しない。新名称は作らない。
既存ツール（line_cro_r27.py / r202_funnel.py 等）の再実行は行わない。

- トップ: eyebrow のみ差し替え＋ヒーローチップ1件追加（H1・title は不変）
- /university-exam/: byline 直後に1文＋共通メソッド節（標準版）
- /todai-juku/: 共通メソッド節（標準版・柱2は同ページ内データ節向け文言）
- /juku/: 導入に1文＋共通メソッド節（短縮版）＋信頼・実績ブロック
- /for-parents/: 担当節の冒頭に1文＋共通メソッド節（短縮版）＋信頼・実績ブロック
- /about/: 概要冒頭文の差し替え＋「指導の進め方」節へ id="method-detail" 付与と橋渡し文
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUB = ROOT / "public"

METHOD_MARK = "<!-- r203:method:start -->"
TRUST_MARK = "<!-- r203:trust:start -->"


def method_standard(pillar2_tail: str) -> str:
    return (
        METHOD_MARK
        + '<section id="r203-method">'
        + "<h2>黒田式メソッド｜答えの前に、判断する理由を</h2>"
        + "<p>黒田塾の指導は、代表の黒田清友（東京大学教育学部卒）が最初から最後まで一人で担当します。進め方の軸は、次の3つです。</p>"
        + "<h3>1. 解法を選ぶ理由から教える</h3>"
        + "<p>授業では、答え合わせより先に「なぜその一手を選んだのか」を確かめます。記述の添削では、結論だけでなく根拠の位置と条件の拾い方まで見て、直す点は1回に1〜2個に絞り、同じ型の問題で再現できるまで戻ります。</p>"
        + "<h3>2. 過去問の分析を、演習の順番に変える</h3>"
        + "<p>志望校の過去問は、年度ごとに解くだけでは使い切れません。単元・設問形式・配点で横に並べ、繰り返し出ている型と、合否を分けやすい1問を先に特定してから演習に入ります。"
        + pillar2_tail
        + "</p>"
        + "<h3>3. 計画は、週次で組み直す</h3>"
        + "<p>最初に模試や答案から現在地を診断し、週・日の計画と教材を決めます。課題は「教材名・範囲・期限・終了条件」まで具体化し、毎週の進み具合と答案の変化を見て計画を更新します。計画は、作って終わりにしません。</p>"
        + '<p>進め方の全体は<a href="/#method">黒田式メソッド（トップページ）</a>と、<a href="/about/#method-detail">指導の進め方（講師紹介）</a>にまとめています。</p>'
        + "</section><!-- r203:method:end -->"
    )


PILLAR2_STD = (
    '東大文系数学については、1977〜2026年の200問を分野別に整理し、'
    '<a href="/data/todai-bunkei-math-50years/">出題データとして公開</a>しています。'
)
PILLAR2_TODAI = "この整理の実物が、東大文系数学50年分の出題データです。"


def method_short(section_attrs: str = "") -> str:
    open_tag = f"<section {section_attrs}>" if section_attrs else "<section>"
    return METHOD_MARK + open_tag + (
        "<h2>進め方は「黒田式メソッド」として公開しています</h2>"
        "<p>黒田塾の指導は、答えを覚える前に「なぜその解法を選ぶのか」という判断の理由を確かめることから始めます。過去問の分析で演習の順番を決め、計画は週ごとに見直します。担当は、東京大学教育学部卒の代表・黒田清友が一人で続けます。詳しくは"
        '<a href="/#method">黒田式メソッド</a>と<a href="/about/#method-detail">指導の進め方</a>をご覧ください。</p>'
        "</section><!-- r203:method:end -->"
    )


def trust_block(section_attrs: str = "") -> str:
    open_tag = f"<section {section_attrs}>" if section_attrs else "<section>"
    return (
        TRUST_MARK
        + open_tag
        + "<h2>担当と実績は、ここで確認できます</h2>"
        + "<ul>"
        + "<li><strong>代表・講師</strong>：黒田清友（東京大学文科二類に現役合格、東京大学教育学部卒業）</li>"
        + "<li><strong>担当の範囲</strong>：授業・学習計画・答案添削を代表が一人で担当します。講師の交代はありません</li>"
        + "<li><strong>指導実績</strong>：累計50人以上の生徒を指導してきました</li>"
        + "<li><strong>合格実績</strong>：東京大学・慶應義塾大学・医学部・難関中学・外国語大学など多数</li>"
        + "<li><strong>発信</strong>：教育メディア「みんなの学校新聞」で、教育コラムを連載しています</li>"
        + "<li><strong>公開資料</strong>：東大文系数学50年分（1977〜2026年・200問）の出題データを無料で公開しています</li>"
        + "</ul>"
        + '<p>詳しい経歴は<a href="/about/">講師紹介</a>、指導の進め方は<a href="/#method">黒田式メソッド</a>、実際の指導の記録は<a href="/cases/">指導事例</a>で確認できます。</p>'
        + "</section><!-- r203:trust:end -->"
    )


def apply(path: Path, ops: list) -> str:
    """ops: list of (guard_text, anchor, replacement, label).
    guard_text が既に含まれていればその op はスキップ（冪等）。"""
    raw = path.read_text(encoding="utf-8")
    changed = []
    for guard, anchor, replacement, label in ops:
        if guard in raw:
            continue
        n = raw.count(anchor)
        if n != 1:
            raise SystemExit(f"{path}: anchor for {label} found {n} times (expected 1)")
        raw = raw.replace(anchor, replacement, 1)
        changed.append(label)
    if changed:
        path.write_text(raw, encoding="utf-8")
    return ", ".join(changed) if changed else "no change (already applied)"


def main() -> int:
    results = {}

    # --- トップ: eyebrow 差し替え＋ヒーローチップ追加 ---
    results["index"] = apply(
        PUB / "index.html",
        [
            (
                "大学受験専門のオンライン個別指導 · 全国47都道府県対応（中学受験にも対応）",
                '<p class="eyebrow">大学受験・中学受験のオンライン塾 · 全国47都道府県対応</p>',
                '<p class="eyebrow">大学受験専門のオンライン個別指導 · 全国47都道府県対応（中学受験にも対応）</p>',
                "eyebrow",
            ),
            (
                "東京大学教育学部卒の代表が全回担当",
                "<span>オンライン専業・全国47都道府県対応</span></div>",
                "<span>オンライン専業・全国47都道府県対応</span><span>東京大学教育学部卒の代表が全回担当</span></div>",
                "hero-chip",
            ),
        ],
    )

    # --- /juku/: 導入1文＋メソッド短縮版＋信頼ブロック ---
    juku_intro = (
        "<p>黒田塾は、大学受験を主軸とするオンライン個別指導塾です（中学受験にも対応しています）。"
        "授業・学習管理・答案添削は、東京大学教育学部卒の代表・黒田清友が一人で担当します。</p>\n"
    )
    results["juku"] = apply(
        PUB / "juku" / "index.html",
        [
            (
                "黒田塾は、大学受験を主軸とするオンライン個別指導塾です（中学受験にも対応しています）",
                "一つの計画にまとめます。</p>\n<p class=\"byline\">",
                "一つの計画にまとめます。</p>\n" + juku_intro + '<p class="byline">',
                "intro",
            ),
            (
                METHOD_MARK,
                '</section><p><a class="text-link" href="/cases/">実際の指導事例（課題・見直し・結果の言い方）を読む →</a></p></section>',
                "</section>" + method_short('id="r203-method"') + '<p><a class="text-link" href="/cases/">実際の指導事例（課題・見直し・結果の言い方）を読む →</a></p></section>',
                "method-short",
            ),
            (
                TRUST_MARK,
                '<section id="juku-trust">',
                trust_block('id="r203-trust"') + '<section id="juku-trust">',
                "trust",
            ),
        ],
    )

    # --- /university-exam/: byline 直後1文＋メソッド標準版 ---
    results["university-exam"] = apply(
        PUB / "university-exam" / "index.html",
        [
            (
                "このページは大学受験専用の案内です",
                '</time></p><a class="btn btn-line" data-line-cta="university-exam-line-2"',
                "</time></p>"
                "<p>このページは大学受験専用の案内です。黒田塾は大学受験を主軸に、志望校から逆算した学習計画と受験コーチングを、代表が一人で担当します。</p>"
                '<a class="btn btn-line" data-line-cta="university-exam-line-2"',
                "byline-note",
            ),
            (
                METHOD_MARK,
                '<section id="specialty-hubs">',
                method_standard(PILLAR2_STD) + '<section id="specialty-hubs">',
                "method-standard",
            ),
        ],
    )

    # --- /todai-juku/: メソッド標準版（柱2差し替え） ---
    results["todai-juku"] = apply(
        PUB / "todai-juku" / "index.html",
        [
            (
                METHOD_MARK,
                '<section id="r84-results">',
                method_standard(PILLAR2_TODAI) + '<section id="r84-results">',
                "method-standard-todai",
            ),
        ],
    )

    # --- /about/: 概要差し替え＋アンカー付与＋橋渡し文 ---
    results["about"] = apply(
        PUB / "about" / "index.html",
        [
            (
                "黒田塾は、大学受験を主軸とするオンライン個別指導塾です。代表は東京大学教育学部卒業の黒田清友で",
                "<p>黒田塾は、東京大学教育学部卒業の黒田清友が代表を務め、授業・学習管理・答案添削のすべてを一人で担当する個別指導塾です。</p>",
                "<p>黒田塾は、大学受験を主軸とするオンライン個別指導塾です。代表は東京大学教育学部卒業の黒田清友で、授業・学習管理・答案添削のすべてを一人で担当します（中学受験にも対応しています）。</p>",
                "overview",
            ),
            (
                'id="method-detail"',
                "<h2>指導の進め方と、過去問50年分析の使い方</h2>",
                '<h2>指導の進め方と、過去問50年分析の使い方</h2><span id="method-detail" class="anchor"></span>',
                "anchor",
            ),
            (
                "受験指導の手順に落としたものです",
                "黒田塾の進め方をここにまとめます。</p>",
                "黒田塾の進め方をここにまとめます。この進め方は、トップページで「黒田式メソッド」としてまとめている学び方（理解→再現→適用）を、受験指導の手順に落としたものです。</p>",
                "bridge",
            ),
        ],
    )

    # --- /for-parents/: 担当節冒頭1文＋メソッド短縮版＋信頼ブロック ---
    fp_lead = (
        "<p>黒田塾は大学受験を主軸とする専門塾で、授業・学習計画・答案添削のすべてを、"
        "東京大学教育学部卒の代表・黒田清友が一人で担当します。担当が途中で変わることはありません。</p>"
    )
    results["for-parents"] = apply(
        PUB / "for-parents" / "index.html",
        [
            (
                "黒田塾は大学受験を主軸とする専門塾で",
                "<h2>黒田清友が直接担当します</h2><p>東京大学教育学部卒。個別授業、答案の確認、学習計画を担当します。",
                "<h2>黒田清友が直接担当します</h2>" + fp_lead + "<p>東京大学教育学部卒。個別授業、答案の確認、学習計画を担当します。",
                "profile-lead",
            ),
            (
                METHOD_MARK,
                '</section><section class="r21-section"><h2>45分の無料相談で、まず整理する3つのこと</h2>',
                "</section>" + method_short('class="r21-section"') + '<section class="r21-section"><h2>45分の無料相談で、まず整理する3つのこと</h2>',
                "method-short",
            ),
            (
                TRUST_MARK,
                '<section class="r21-section"><h2>必要な支援と料金を、先に確認できます</h2>',
                trust_block('class="r21-section"') + '<section class="r21-section"><h2>必要な支援と料金を、先に確認できます</h2>',
                "trust",
            ),
        ],
    )

    for page, res in results.items():
        print(f"{page}: {res}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
