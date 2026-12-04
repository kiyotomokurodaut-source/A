#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r65（2026-12-01）: 競合ギャップ調査 区分A対応の既存ページ節追加。

- /study-coaching/ へ「高校生の学習コーチングで、塾が担うこと」（学習コーチング 塾 高校生）
- /specialty/tsushin-kou/ へ「通信制高校の大学受験で、塾のサポートが担う部分」（通信制高校 大学受験 塾 サポート）
- /specialty/tenjuku/ へ「塾を変えたいと思ったら、変える前に確認すること」（塾 変えたい 大学受験）
各ページに文面表示付きoaMessage CTAカード（r62〜r64方式・不安解消5点併記）を追加。
相互リンク: /study-guides/shibou-riyusho/ → 添削ガイド、/study-guides/weekly-study-plan/ → 自習管理ガイド。
未検証の数値は書かない。冪等ではない。
"""
import pathlib
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parents[1]
PUB = ROOT / "public"
OA = "https://line.me/R/oaMessage/%40670gzfpd/?"
FIVE = "通話なしでOK／無理な勧誘なし／返信は原則24時間以内／送信文面は入力済みです／相談だけでもOKです。"


def oa(msg):
    return OA + quote(msg, safe="")


def once(t, old, new, label):
    n = t.count(old)
    if n != 1:
        raise SystemExit(f"[NG] {label}: anchor {n}")
    return t.replace(old, new, 1)


def cta_section(sid, msg):
    return (
        f'<section id="{sid}"><div class="cta-box"><h2>LINEで相談する（文面は入力済みです）</h2>'
        "<p>押すと、次の文面が入力された状態でLINEが開きます。内容を確認してから送信してください。</p>"
        f'<p class="r65-line-msg">送信される文面：「{msg}」</p>'
        f'<a class="btn btn-line" href="{oa(msg)}" target="_blank" rel="noopener">無料相談を申し込む</a>'
        f"<p>{FIVE}</p></div></section>"
    )


def add_before_mainend(path, block, label):
    p = PUB / path
    t = p.read_text(encoding="utf-8")
    if "r65-" in t:
        raise SystemExit(f"[NG] {label}: already has r65")
    t = once(t, "</main>", block + "</main>", label)
    p.write_text(t, encoding="utf-8")
    print(label, "ok")


# 1. /study-coaching/ : 高校生の学習コーチング
COACH_MSG = "学習コーチングについて相談したいです。学年と志望校、今の勉強の進み方を送るので、面談で何ができるか相談したいです。"
sc_sec = (
    '<section id="koukousei-coaching"><h2>高校生の学習コーチングで、塾が担うこと</h2>'
    "<p>高校生の学習コーチングで塾が担うのは、授業の代わりではなく、学校の授業と自習を志望校に向けた一本の流れに組み直すことです。担い方は学年で変わります。高1・高2では、定期テストを軸に「授業→復習→解き直し」の型を作り、英語・数学の土台の抜けを早いうちに拾います。高3では、志望校の配点から逆算した範囲の決定と、模試ごとの修正の頻度が中心になります。</p>"
    "<p>学校の課題が多い高校生ほど、やることの総量ではなく優先順位が課題になります。コーチングの面談では、学校の課題・塾の課題・受験向けの自習を1週間の表に並べ、削るものと残すものを決めます。自習そのものの管理の仕組みは<a href=\"/study-guides/jishu-kanri/\">自習の管理を塾に任せる進め方</a>に、コーチング塾同士の比べ方は<a href=\"/study-guides/coaching-juku-erabikata/\">受験コーチング塾の選び方</a>にまとめています。</p>"
    "<p>授業を受けずに面談だけを頼む形でも、この組み直しは成立します。逆に、特定科目の知識そのものが大きく抜けている場合は、面談で戻る範囲を決めたうえで、授業を組み合わせる順番にします。どちらが先かは、直近の定期テストと模試の答案で切り分けます。</p></section>"
)
add_before_mainend("study-coaching/index.html", sc_sec + cta_section("r65-cta-coaching", COACH_MSG), "study-coaching")

# 2. /specialty/tsushin-kou/ : 塾のサポートが担う部分
TSU_MSG = "通信制高校から大学受験を目指しています。学年・志望校・今の学習状況を送るので、進め方を相談したいです。"
ts_sec = (
    '<section id="juku-support"><h2>通信制高校の大学受験で、塾のサポートが担う部分</h2>'
    "<p>通信制高校からの大学受験で、塾のサポートが担うのは主に3つです。1つ目は、レポートとスクーリングの締切を軸にした時間の設計です。卒業要件の学習と受験勉強は別の締切で動くため、週の表に両方を置いて、レポート期間に受験勉強が止まらない組み立てにします。2つ目は、学習の空白の特定です。通信制では学年相当の範囲をどこまで終えているかが人によって大きく違うため、志望校の出題範囲と現在地の差を科目ごとに洗い出し、戻る範囲を決めます。3つ目は、面談による進捗の管理です。登校日が少ない分、計画のずれに気づく場が家庭だけでは不足しがちで、週単位の確認が遅れの早期発見になります。</p>"
    "<p>学校推薦型・総合型選抜を使う場合は、評定の管理もサポートの範囲に入ります。レポートの提出状況と評定は連動するため、受験勉強の配分と合わせて早めに設計します。具体的な推薦要件は志望大学の募集要項が正本です。不登校からの進学の進め方は<a href=\"/specialty/futoukou-tsushin/\">不登校・通信制からの大学受験</a>、学習管理そのものの仕組みは<a href=\"/study-coaching/\">学習管理・受験コーチングとは</a>もあわせて確認してください。</p>"
    "<p>なお、レポートの内容そのものの代筆は行いません。サポートの範囲は、書き方の相談、教科内容の指導、計画と進捗の管理です。</p></section>"
)
add_before_mainend("specialty/tsushin-kou/index.html", ts_sec + cta_section("r65-cta-tsushin", TSU_MSG), "tsushin-kou")

# 3. /specialty/tenjuku/ : 変えたいと思ったら
TEN_MSG = "いま通っている塾が合っているか分かりません。学年と今の状況を送るので、続ける・変えるの判断を相談したいです。"
tj_sec = (
    '<section id="kaetai-check"><h2>塾を変えたいと思ったら、変える前に確認すること</h2>'
    "<p>「塾を変えたい」という気持ちが出てきたとき、まず分けるのは不満の中身です。進度が合わない（速すぎる・遅すぎる）、担当に質問しにくい、宿題の量が回っていない、雰囲気や通いやすさが合わない、の4つでは、直し方が違います。進度と量の問題は、今の塾に相談すれば調整できる場合があります。担当や形式の問題は、相談しても変わらなければ、変える判断の根拠になります。</p>"
    "<p>確認の順番は、①不満を4つのどれかに分ける、②直せるものは今の塾に一度相談し、反応を見る、③変えると決めたら、このページの前半にある移行の手順（時期・引き継ぎ・空白期間の扱い）に沿って進める、の3点です。なんとなく合わない感覚の点検は<a href=\"/nantonaku/\">なんとなく塾に通っている方へ</a>のチェックリスト、辞める判断そのものは<a href=\"/study-guides/juku-yametai/\">塾をやめたいと思ったときの判断</a>もあわせて確認してください。</p>"
    "<p>変えることが正解とは限りません。復習の回し方や受け身の姿勢が原因の場合は、塾を変えても同じ状態が繰り返されます。答案と直近の学習記録を持って、第三者に切り分けてもらう方法もあります。</p></section>"
)
add_before_mainend("specialty/tenjuku/index.html", tj_sec + cta_section("r65-cta-tenjuku", TEN_MSG), "tenjuku")

# 4. cross links
sr_link = (
    '<section id="tensaku-guide-link"><h2>添削を受ける場合の進め方</h2>'
    "<p>書き上げた原稿を添削に出す場合は、指摘の受け方と書き直しのサイクルが仕上がりを左右します。添削で直る点、添削先の選び方、単発添削の使い方は<a href=\"/study-guides/shibou-riyusho-tensaku/\">志望理由書の添削の進め方</a>にまとめています。</p></section>"
)
add_before_mainend("study-guides/shibou-riyusho/index.html", sr_link, "shibou-riyusho-link")

wp_link = (
    '<section id="jishu-kanri-link"><h2>計画が続かない場合は、自習の管理そのものを見直す</h2>'
    "<p>計画表を作っても守れない状態が続く場合は、表の作り方ではなく、確認と修正の仕組みが不足しています。塾に自習の管理を任せる場合の範囲と回し方は<a href=\"/study-guides/jishu-kanri/\">自習の管理を塾に任せる進め方</a>にまとめています。</p></section>"
)
add_before_mainend("study-guides/weekly-study-plan/index.html", wp_link, "weekly-plan-link")
print("r65 sections done")
