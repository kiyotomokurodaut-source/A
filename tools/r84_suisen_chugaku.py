#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r84: intents #65 shibou-riyusho funnel, #69 kounai-senko maintenance,
#83/#85 chugaku cluster hub links.
Novelty: procedure concretization + cluster internal links. No unverified scores/lines.
Prices follow /pricing/ canon (single tensaku 3,000 yen). Eligibility follows official youkou."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
PUB = ROOT / "public"
def add(path, block, label):
    p = PUB / path; t = p.read_text(encoding="utf-8")
    if "r84-" in t: raise SystemExit(f"[NG] {label}: already r84")
    if t.count("</main>") != 1: raise SystemExit(f"[NG] {label}: main count")
    p.write_text(t.replace("</main>", block + "</main>", 1), encoding="utf-8"); print(label, "ok")

add("study-guides/shibou-riyusho/index.html",
 '<section id="r84-shibou-funnel"><h2>志望理由書は、書き方を確認してから例文で型を確かめ、最後に添削で仕上げる</h2>'
 "<p>志望理由書の進め方の結論は、最初から本文を書き始めるのではなく、構成の型を確認し、例文で自分の材料との違いを見て、書き上げた原稿を添削で仕上げる順に進めることです。型を知らないまま書くと、活動実績の列挙で終わりやすく、大学で学びたいことと入学後の計画がつながらなくなります。逆に、例文をそのまま写すと自分の言葉にならないため、例文は「型の確認」にだけ使ってください。</p>"
 '<p>順番は、まずこのページで構成と文字数配分を確認し、次に<a href="/study-guides/shibou-riyusho-reibun/">志望理由書の例文ガイド</a>で型を確かめ、書き上げたら<a href="/study-guides/shibou-riyusho-tensaku/">志望理由書の添削ガイド</a>で添削の進め方を確認してください。学校推薦型選抜全体の流れは<a href="/specialty/suisen/">学校推薦型選抜のページ</a>、総合型選抜は<a href="/specialty/sogogata/">総合型選抜のページ</a>もあわせて確認できます。出願条件・字数・様式は大学ごとに異なるため、各大学の募集要項が正本です。黒田塾の単発添削は1答案3,000円で、料金は<a href="/pricing/">料金ページ</a>が正本です。相談だけでも歓迎します。無理な勧誘はしません。返信は原則24時間以内です。</p></section>',
 "shibou")

add("study-guides/kounai-senko/index.html",
 '<section id="r84-kounai-switch"><h2>校内選考の結果が出たら、基準の確認と一般選抜への切り替えを分けて進める</h2>'
 "<p>校内選考の結論は、通らなかった場合に慌てて次の推薦先を探すのではなく、まず校内の基準と自分の評定・活動のどこが届かなかったかを確認し、そのうえで公募制推薦や総合型選抜に切り替えるか、一般選抜に集中するかを分けて決めることです。切り替えの判断が遅れるほど一般選抜の準備時間が減るため、結果が出た週のうちに方針を一つに絞ってください。校内選考の基準や評定の扱いは学校ごとに異なるため、学校の案内が正本です。</p>"
 '<p>推薦で不合格になった後の進め方は<a href="/study-guides/suisen-fugoukaku/">推薦で不合格になった後のガイド</a>、評定の確認は<a href="/study-guides/hyotei-heikin/">評定平均のガイド</a>、学校推薦型選抜全体の流れは<a href="/specialty/suisen/">学校推薦型選抜のページ</a>で確認できます。黒田塾はオンラインで全国対応し、代表が一人で担当します。料金は<a href="/pricing/">料金ページ</a>が正本です（面談のみ月額24,000円〜）。相談だけでも歓迎します。無理な勧誘はしません。返信は原則24時間以内です。</p></section>',
 "kounai")

add("study-guides/chugaku-sho5-maniau/index.html",
 '<section id="r84-sho5-hub"><h2>小5からの中学受験は、間に合うかの判断を単元ごとの到達度で分けて確認する</h2>'
 "<p>小5から中学受験を始める場合の結論は、開始時期だけで間に合うかを決めるのではなく、算数の計算と割合・速さなどの基礎単元がどこまでできているか、国語の読み取りがどの段階かで分けて確認することです。不足が基礎単元に集中している場合は戻って埋める順番が作れますが、確認をせずに志望校の過去問題から始めると、解けない理由が分からないまま時間だけが過ぎます。志望校の出願条件と試験科目は各学校の募集要項が正本です。</p>"
 '<p>中学受験全体の進め方は<a href="/junior-high-exam/">中学受験のハブページ</a>、集団塾についていけない場合は<a href="/study-guides/chugaku-juku-follow/">中学受験で塾についていけない場合のガイド</a>、個別指導が必要な条件は<a href="/study-guides/chugaku-kobetsu-hitsuyo/">中学受験の個別指導ガイド</a>も確認できます。黒田塾はオンラインで全国対応し、代表が一人で担当します。料金は<a href="/pricing/">料金ページ</a>が正本です。相談だけでも歓迎します。無理な勧誘はしません。返信は原則24時間以内です。</p></section>',
 "sho5")

add("study-guides/chugaku-juku-follow/index.html",
 '<section id="r84-follow-hub"><h2>中学受験で集団塾についていけない場合は、置いていかれている単元を特定してから補い方を決める</h2>'
 "<p>集団塾についていけない場合の結論は、すぐに塾を変えるかどうかの前に、どの単元で置いていかれているのかをテストと宿題のつまずきから特定することです。原因が一部の単元なら、その単元だけを戻って補う方法が取れますが、授業の進度そのものが合っていない場合は、個別に進度を調整できる形への切り替えも含めて検討してください。塾を変える場合も、特定した単元の記録を引き継ぐと新しい環境で同じ確認を繰り返さずに済みます。</p>"
 '<p>個別指導が必要な条件は<a href="/study-guides/chugaku-kobetsu-hitsuyo/">中学受験の個別指導ガイド</a>、小5からの開始は<a href="/study-guides/chugaku-sho5-maniau/">小5からの中学受験ガイド</a>、中学受験全体の進め方は<a href="/junior-high-exam/">中学受験のハブページ</a>で確認できます。黒田塾はオンラインで全国対応し、代表が一人で担当します。料金は<a href="/pricing/">料金ページ</a>が正本です。相談だけでも歓迎します。無理な勧誘はしません。返信は原則24時間以内です。</p></section>',
 "follow")
print("r84 done")
