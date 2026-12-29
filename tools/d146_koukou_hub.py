#!/usr/bin/env python3
"""d146: 高校受験ハブ（/koukou-juken/）に学年別の進め方などの節を足し、内部の作業名（Step 82）を表示から外す。冪等。"""
from __future__ import annotations
import argparse
from pathlib import Path

PUB = Path(__file__).resolve().parent.parent / "public"
MS, ME = "<!-- d146:hub -->", "<!-- /d146:hub -->"
ANCHOR = "<section><h2>黒田塾の指導形態と料金</h2>"
BODY = MS + """<section><h2>学年ごとに、高校受験で先にやること</h2>
<p>高校受験は中3の1年だけで決まるものではありません。多くの都道府県で、内申点（調査書の評定）が中1〜中3のどこから入るかが決まっているため、学年ごとにやることが変わります。対象学年や配点の比率は都道府県の公式発表で確かめてください。</p>
<div class="table-scroll"><table class="guide-table"><caption>学年別の重点（一例）</caption><thead><tr><th scope="col">学年</th><th scope="col">先にやること</th><th scope="col">あわせて読むページ</th></tr></thead><tbody>
<tr><th scope="row">中1</th><td>定期テストの勉強の型と、提出物を期限内に出す習慣を作る</td><td><a href="/koukou-juken/teiki-test-80ten/">定期テスト80点以上の型</a></td></tr>
<tr><th scope="row">中2</th><td>英語・数学の苦手単元を残さない。内申点が入る県では評定を落とさない</td><td><a href="/koukou-juken/naishin-agekata/">内申点の上げ方</a></td></tr>
<tr><th scope="row">中3の春〜夏</th><td>中1・中2の総復習と、模試で今の位置を知る</td><td><a href="/study-guides/koukou-shin-chu3-haruyasumi/">新中3の春休みの総復習</a></td></tr>
<tr><th scope="row">中3の秋〜冬</th><td>志望校と併願校を決め、過去問で形式に慣れる</td><td><a href="/study-guides/koukou-kakomon-tsukaikata/">高校受験の過去問の使い方</a></td></tr>
</tbody></table></div>
<p>中3の1年の流れは<a href="/study-guides/koukou-chu3-nenkan-nagare/">中3の1年（受験学年）の進め方</a>にまとめています。</p>
</section>
<section><h2>内申点と当日の点数は、両方を見て計画する</h2>
<p>公立高校の入試では、内申点と当日の学力検査の点数を合わせて合否を決める県が多く、その比率は都道府県や高校によって違います。内申点の比重が大きい県では定期テストと提出物、当日点の比重が大きい県や独自問題のある高校では入試問題の演習に、時間を多く回します。</p>
<ul>
<li><strong>まず確かめること</strong>：住んでいる都道府県の選抜方法（内申点の対象学年と、当日点との比率）。都道府県別のページで、確認先と考え方をまとめています。</li>
<li><strong>独自問題・特色検査がある場合</strong>：<a href="/koukou-juken/jiko-sakusei-taisaku/">都立自校作成問題</a>、<a href="/koukou-juken/osaka-c-mondai/">大阪府のC問題</a>、<a href="/koukou-juken/kanagawa-tokushoku-kensa/">神奈川県の特色検査</a>、<a href="/koukou-juken/saitama-gakkou-sentaku/">埼玉県の学校選択問題</a>のように、通常の問題とは別の対策が要ります。</li>
<li><strong>私立との併願</strong>：日程と手続きの期限を先に並べてから受け方を決めます。<a href="/koukou-juken/kouritsu-shiritsu-heigan/">公立・私立の併願戦略</a>と<a href="/study-guides/koukou-shutsugan-tetsuzuki/">出願手続きの進め方</a>をあわせて確かめてください。</li>
</ul>
</section>
<section><h2>黒田塾での1か月の進め方</h2>
<p>黒田塾の面談＋授業のプランでは、面談（1回30分）と授業（1回60分）を1セットとして、月4セットで進めます（面談のみ・授業のみのプランもあります）。代表の黒田清友が、計画と授業の両方を担当します。</p>
<ol>
<li><strong>面談</strong>：定期テストの日程、提出物、模試の結果を見て、その週にやることを決めます。</li>
<li><strong>授業</strong>：英語・数学を中心に、間違えた問題の解き直しと、入試の形式に合わせた演習を行います。高校受験の理科は全範囲に対応します。</li>
<li><strong>宿題の確認</strong>：次の面談で、宿題のどこでつまずいたかを確かめ、計画を直します。</li>
</ol>
<p>保護者の方は<a href="/study-guides/parents-chu3-haru/">高校受験での保護者の役割</a>、費用の見通しは<a href="/study-guides/koukou-gakuhi-shienkin/">高等学校等就学支援金と3年間の学費</a>も参考にしてください。</p>
</section>
""" + ME + "\n"
REPL = {
    "koukou-juken": [("都道府県別の公立高校受験対策（主要20都道府県）", "都道府県別の公立高校受験対策（北海道から福岡まで20都道府県）"),
                     ("都道府県別の公立高校受験対策（残り27県・全国47都道府県完備）", "都道府県別の公立高校受験対策（そのほかの27県）"),
                     ("Step 82の主要20都道府県とあわせ、全国47都道府県すべての公立高校受験ガイドがそろいました。", "上の20都道府県とあわせて、全国47都道府県すべての公立高校受験ガイドがあります。")],
    "area": [("都道府県別の公立高校受験対策（残り27県・全国47都道府県完備）", "都道府県別の公立高校受験対策（そのほかの27県）"),
             ("Step 82の主要20都道府県とあわせ、全国47都道府県すべての公立高校受験ガイドがそろいました。", "全国47都道府県すべての公立高校受験ガイドがあります。")],
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    changed = 0
    for rel, pairs in REPL.items():
        path = PUB / rel / "index.html"
        raw = path.read_text(encoding="utf-8")
        new = raw
        for o, n in pairs:
            new = new.replace(o, n)
        if rel == "koukou-juken":
            if MS in new:
                i, j = new.index(MS), new.index(ME) + len(ME) + 1
                new = new[:i] + BODY + new[j:]
            else:
                new = new.replace(ANCHOR, BODY + ANCHOR, 1)
        if new != raw:
            changed += 1
            if not a.check:
                path.write_text(new, encoding="utf-8")
    print(f"d146 koukou_hub: 更新 {changed}ページ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
