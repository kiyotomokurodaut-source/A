#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第59弾: 「東大・京大・早慶・MARCH・関関同立 × 塾」の受け皿を生成し、導線を張る。

    python3 tools/s59_generate.py            # 生成＋導線
    python3 tools/s59_generate.py --check    # 生成せず、仕様と下書きだけ確認

作るページ（11本）:
    /specialty/kankandoritsu-juku/ ・ /specialty/kyodai-juku/
    /school/doshisha-eigo/ ・ ritsumeikan-eigo/ ・ kwansei-gakuin-eigo/ ・ kansai-eigo/
    /suisen/doshisha/ ・ ritsumeikan/ ・ kwansei-gakuin/ ・ kansai/ ・ kyodai/

点検・強化するページ（5本の看板）:
    /todai-juku/ ・ /specialty/sokei-juku/ ・ /specialty/march-juku/ ・
    /specialty/kyodai/ ・ /specialty/kankandoritsu/
    * 各H2直下に Answer Island（40〜60字）を置く（`s59:island`）
    * FAQを1問足し、「〇〇 塾」の検索意図に答える（`s59:faq`）
    * 東大と関関同立は title/description に「塾」を入れる

導線:
    * /school/ ・ /suisen/ ・ /specialty/ ・ /daigaku-juken/ ・ /university-exam/

ローカル完結（git push しない）。何度実行しても同じ結果になる。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))

import s49_common as S49  # noqa: E402
import s59_common as C  # noqa: E402
import s59_pages_a as A  # noqa: E402
import s59_pages_b as B  # noqa: E402
import s59_pages_c as Cc  # noqa: E402
from s58_common import ISLAND_ISSUES  # noqa: E402

PAGES = A.PAGES + B.PAGES + Cc.PAGES


# --------------------------------------------------------------------------- #
# 5大学群の看板ページ: Answer Island（H2直下・40〜60字）
# --------------------------------------------------------------------------- #
ISLANDS: dict[str, dict[str, str]] = {
    "/todai-juku/": {
        "東大対策を「科目ごとの勉強の足し算」にしない":
            "東大は1科目の伸びより総合点なので、志望科類と現在地を並べて科目配分を先に決めます。",
        "黒田塾の東大対策は、4つを同じ担当者が見る":
            "学習計画・参考書・過去問・答案添削の4つを、代表の黒田が週単位でまとめて見ます。",
        "指導の考え方は、東大数学の公開解説で確認できます":
            "指導の考え方は、東大理系数学2026年第3問の無料の公開解説を読むと確認できます。",
        "東大対策の90日計画は、3段階で作る":
            "90日は基礎の穴、典型問題の方針、過去問の3段階に分け、各段階の終了条件を決めます。",
        "大手予備校・学校との併用も前提にできます":
            "予備校や学校の授業はそのままに、復習・添削・過去問管理だけを足す併用ができます。",
        "東大英語を、失点原因ごとに対策する":
            "東大英語は要約・英作文・リスニング・時間配分に分け、失点した型から直していきます。",
        "東大文系数学の出題データを公開しています":
            "1977〜2026年の文系数学200問を、分野と難易度で整理したデータを無料で公開しています。",
        "東大受験の塾選びの結論：添削と計画を同じ担当者が見られるかで選ぶ":
            "東大受験の塾は、記述答案の添削と週単位の計画を同じ担当が一貫して見られるかで選びます。",
        "東大受験の塾は、学年と学校で選び方が変わる":
            "東大受験の塾は、学年と学校の進度で足りない支援が違うため、先に現在地を確かめて選びます。",
        "東大対策の塾を選ぶときの確認点":
            "東大対策の塾は、答案の直し方・科目配分・過去問の記録の3点を確認して選んでください。",
        "黒田塾の合格実績（東大・早慶・明治・法政など）":
            "黒田塾には東京大学への合格実績があり、指導した生徒は早慶・明治・法政などにも合格しています。",
        "東大受験の塾は、過去問の添削と週ごとの計画を同じ担当が見られるかで選ぶ":
            "東大の塾は、過去問の添削と週ごとの計画点検を同じ担当が担えるかで選ぶのが結論です。",
        "東大塾の費用は、月額と添削で分けて見る":
            "東大塾の費用は、月額・添削の回数・入塾金の3つに分けると、比べられる数字になります。",
        "東大を塾なしで進める場合":
            "東大を塾なしで進めるなら、答案を見せる相手と、科目配分を決める時期を先に確保します。"
    },
    "/specialty/sokei-juku/": {
        "早慶の対策で、つまずきやすい点":
            "早慶は学部ごとに試験が別物なので、「早慶レベル」という一括りの勉強を先に分けます。",
        "方式の決め方：要項で確認する順番":
            "方式は、入試方式の一覧、科目と配点、共通テスト利用、推薦の順に要項で確認します。",
        "オンライン専業だからできること":
            "教室を持たないオンライン専業のため、住む場所にかかわらず計画と添削の条件が同じです。",
        "黒田塾の早慶対策":
            "志望学部と方式を固定し、英語・国語・社会・小論文の配分を決めてから過去問に入ります。",
        "早慶対策の塾は、タイプごとに確認点が違う":
            "塾は合格者数ではなく、毎週誰が答案を見るかで選ぶと、志望学部に合うか判断できます。",
        "早慶塾の費用":
            "料金は志望校や住む場所で変わらず、継続の5プランは月額24,000円（税込）からです。",
        "確認しておきたいこと":
            "科目・配点・方式は年度で変わるため、志望学部の募集要項を正本として確認してください。",
        "早慶の過去問は、何年分やるか":
            "第一志望の学部は直近5年分、併願学部は3年分を、解き直し込みで回すのが一つの目安です。",
        "早稲田と慶應は、対策の組み立てが違う":
            "早稲田は学部別の3科目型、慶應は小論文と独自問題が軸で、対策の組み立てが変わります。",
        "合格最低点の見方：公表値をどう使うか":
            "合格最低点は大学の公表資料で、学部・方式・年度ごとに分けて見るのが正しい使い方です。",
        "早慶は「大学」ではなく「学部」で分ける":
            "早稲田13学部・慶應11学部で、科目も配点も違うため、塾を探す前に学部を決めます。",
        "英語の比重が高い学部は、土台と時間配分を分ける":
            "早慶の英語は、語彙と文法の土台、設問を解く時間配分、長文の処理の3つに分けて直します。",
        "慶應の小論文は、型と発想を分けて直す":
            "慶應の小論文は、設問の要求・構成・根拠の3つに分けて見ると、直す順番が決まります。",
        "塾で頼む範囲は、答案の種類で決める":
            "頼む範囲は、英語の答案・国語の記述・小論文のどれを毎週見てもらうかで決めてください。",
        "早慶塾は、いつから通うか（併願と、始める時期）":
            "併願は9月までに共通の土台を固め、9月以降に大学別の形式へ切り替えると重複が減ります。",
        "早慶受験の塾選びの結論：志望学部と方式を先に決め、形式別に計画できるかで選ぶ":
            "早慶の塾は、志望学部と方式を先に決め、形式に合わせて計画と添削を組み替えられるかで選びます。",
        "黒田塾の合格実績（東大・早慶・明治・法政など）":
            "黒田塾は早稲田・慶應の両方に合格実績があり、東大・明治・法政などへの合格者も出しています。",
        "早慶受験の塾は、早稲田と慶應の出題の違いを分けて計画できるかで選ぶ":
            "早慶の塾は、早稲田と慶應を一括りにせず、学部ごとの出題形式に合わせて計画できるかで選びます。",
        "早慶対策は、学部を決める時期が計画の分かれ目になる":
            "早慶対策は、始める時期より志望学部と方式をいつ決めるかで計画が変わるため、高3の春までに決めます。",
        "大手予備校や映像授業で、早慶対策が伸び悩んでいる方へ":
            "早慶で伸び悩む原因は努力量より配分のずれにあり、学部ごとの形式に合わせた演習へ組み替えます。",
        "早慶塾の選び方｜比較する5つの基準":
            "早慶の塾は、学部と方式を固定したうえで、毎週だれが答案を見るかで選ぶと外れません。",
        "早稲田と慶應の塾を、大学別に選ぶ":
            "早稲田と慶應では学部の数も方式も違うため、塾に頼む範囲は大学ごとに分けて決めます。",
        "早慶を塾なしで進める場合":
            "早慶を塾なしで進めるなら、受ける学部の固定と、答案を見せる相手を先に決めてください。"
    },
    "/specialty/march-juku/": {
        "このページと「MARCH専門対策」の違い":
            "出題傾向は「MARCH専門対策」、塾の選び方と頼む範囲はこのページで確認してください。",
        "MARCH5大学は、何が違うのか":
            "5大学は一般選抜の方式と英語の扱いで性格が分かれ、塾に頼む範囲もそれぞれ変わります。",
        "塾で頼む範囲は、1つに絞る":
            "頼む範囲は、苦手1科目・過去問の直し・計画管理のどれか1つに絞ると効果が見えます。",
        "集団・個別・オンラインは、何で選ぶか":
            "形態は費用より先に、毎週誰が答案を見るかで選ぶと、無理なく続けられる塾になります。",
        "MARCH塾は、いつから通うか":
            "高2の冬から高3の春が目安です。高3の秋からでも過去問1年分の直しから入れます。",
        "MARCH塾の費用は、何で決まるか":
            "費用は月額と回数、付帯費用、解約条件の4点に分けて比べると、判断しやすくなります。",
        "併願設計は、MARCHの外側まで組む":
            "併願は早慶・上智・成成明学まで視野に入れ、共通する土台と大学別の仕上げに分けて組みます。",
        "確認しておきたいこと":
            "配点・科目は募集要項が正本です。当サイトでは合格を保証する数字を書いていません。",
        "MARCH塾の選び方｜比較する5つの基準":
            "塾は費用より先に、毎週だれが答案を見るかと、やめる条件の2点で絞ると失敗が減ります。",
        "明治・青学・立教・中央・法政の塾を、大学別に選ぶ":
            "5大学は同じMARCHでも方式が違うため、塾に頼む範囲は大学ごとに決め直してください。",
        "MARCH・GMARCHを塾なしで進める場合":
            "MARCHは併願の数が多く、塾なしで進めるなら日程と総点の管理から先に決めてください。"
    },
    "/specialty/kyodai/": {
        "京都大学を目指す受験生の課題":
            "京大は国語・数学・英語とも記述式で、書けない原因を3つに分けると直す順番が決まります。",
        "黒田塾の京都大学対策は、配点の確認と記述答案の分解から組み立てる":
            "配点を要項で確認し、記述答案を分解したうえで、共通テストと二次の時期を分けます。",
        "京都大学の入試方式と、学部別の配点（2026年度）":
            "文学部は共通テスト250点・個別500点、法学部は285点・600点で、比率が違います。",
        "対策の進め方":
            "診断・記述の型・前期までの仕上げの3段階で、各段階の終了条件を決めて進めていきます。",
        "併願と、予備校・他塾を併用するときの設計":
            "併願は阪大・神戸大などの国公立前期と関関同立が中心で、共通の土台と仕上げを分けます。",
        "料金について":
            "料金は志望学部や住む地域で変わらず、面談のみの月額24,000円（税込）から始められます。",
        "推薦・総合型での受験も考える場合":
            "推薦・総合型も考える場合は、評定の確認と書類の締切が一般選抜の対策より先に来ます。",
        "京大受験の塾選びの結論：学部の配点から逆算し、記述の添削を続けられるかで選ぶ":
            "京大の塾は、学部の配点から逆算し、共通テストと二次の配分と記述の添削を続けられるかで選びます。",
        "京大対策の塾は、記述答案の添削と学部別の配点設計を同じ担当が見られるかで選ぶ":
            "京大の塾は、記述答案の添削と学部別の配点設計を同じ担当が一貫して見られるかで選びます。",
        "京大対策を始める時期は、学年ではなく記述の土台のでき具合で決まる":
            "京大対策を始める時期は学年ではなく、国語・数学・英語の記述の土台ができたかで決まります。",
        "集団指導や映像授業で、京大の記述対策に不安がある方へ":
            "京大の記述は答案を第三者に直される往復が必要で、集団でも添削が任意だと本数が減ります。",
    },
    "/specialty/kankandoritsu/": {
        "関関同立を目指す受験生の課題":
            "文系3教科の総点は320点から600点まで開き、試験日は2月1日から10日に集中します。",
        "4大学の型と配点":
            "4大学とも中心は本学独自の3教科型で、日程の置き方と配点の作り方がそれぞれ違います。",
        "同志社大学":
            "同志社は全学部日程が2月4日・5日、学部個別が2月6日〜10日で、文系は500点です。",
        "立命館大学":
            "立命館は全学統一が2月1日〜4日で320点、学部個別配点が2月7日で370点です。",
        "関西学院大学":
            "関西学院は全学部と学部個別で配点が変わり、学部個別日程はどちらの型も600点です。",
        "関西大学":
            "関西大学は全学日程1が450点、全学日程2が各150点で、合格発表は2月16日です。",
        "英語の条件":
            "英語は配点も時間も基準点も大学で違うため、自分が受ける方式の数字で練習してください。",
        "関西圏と地方からの対策":
            "4大学とも関西の外に試験場を置くため、地方からでも本学の一般選抜を受けられます。",
        "推薦・総合型":
            "関関同立も総合型・学校推薦型を実施し、出願時期と方式名は4大学それぞれで異なります。",
        "黒田塾の関関同立対策は、配点の並べ替えから":
            "配点を並べ、日程の重なりを外して受ける日と方式を決めるのが、最初の作業になります。",
        "対策の進め方":
            "対策は4段階に分け、各段階の終了条件を満たしたことを確かめてから次へ進んでください。",
        "料金について":
            "料金は4大学のどれを志望しても同じで、答案添削のみは1通3,000円（税込）です。",
    },
}

# 看板ページのH2のうち、Islandを置かない見出し（CTA・一覧・FAQ・まとめ）
ISLAND_SKIP = {
    "/todai-juku/": {
        # r134（2026-12-06）で無料相談を45分に統一したため、見出しは45分。
        "無料相談（45分）で、次の7日を決める",
        "無料相談（30分）で、次の7日を決める",
        "東大対策についてよくある質問",
        "東大対策で、いま最優先の一手を決める。",
        "あわせて読む学習ガイド（無料）",
        "自分の場合、何を確かめるか迷ったら",
    },
    "/specialty/sokei-juku/": {
        # r134（2026-12-06）で無料相談を45分に統一したため、見出しは45分。
        "無料相談（45分）で、次の7日を決める",
        "無料相談（30分）で、次の7日を決める",
        "早慶の対策についてよくある質問",
        "まとめ",
        "このページの作成者",
        "早慶の対策で、いま最優先の一手を決める。",
    },
    "/specialty/march-juku/": {
        "「MARCH受験の塾」の対策を、現在地から組み直す",
        "MARCH志望で、塾に頼む範囲を1つに絞る。",
        "MARCH受験の塾についてよくある質問",
        "まとめ",
        "このページの作成者",
    },
    "/specialty/kyodai/": {
        "京都大学の対策を、現在地から組み直す",
        "京都大学専門対策についてよくある質問",
        "京都大学対策で、いま最優先の一手を決める。",
        "関西の大学対策",
        "あわせて確認したい専門対策",
    },
    "/specialty/kankandoritsu/": {
        "「関関同立」の対策を、現在地から組み直す",
        "関関同立の対策についてよくある質問",
        "出典",
        "関西の大学対策",
        "このページの著者",
    },
}

# 看板ページに足すFAQ（画面とFAQPage構造化データの両方に同じ配列から入れる）
EXTRA_FAQ: dict[str, tuple[str, str]] = {
    "/todai-juku/": (
        "東大受験の塾は、何年生から通えますか？",
        "高1・高2から相談できます。学年が早い場合は、過去問を急がず、英数国の基礎と"
        "学校の進度をどこまで先行させるかを面談で決めます。浪人生も同じ設計です。",
    ),
    "/specialty/sokei-juku/": (
        "早慶対策の塾は、どこで選べばよいですか？",
        "合格者数より、毎週誰が答案を見るかで選んでください。早稲田と慶應、学部ごとに"
        "試験の形式が違うため、志望学部の過去問をどのように見るかを確認すると判断できます。",
    ),
    "/specialty/march-juku/": (
        "MARCH受験の塾は、どこで選べばよいですか？",
        "5大学の配点と日程を並べたうえで、頼む範囲を1つに絞れるかで選んでください。"
        "全科目を一度に変える塾は、学校の課題や定期テストと両立しにくくなります。",
    ),
    "/specialty/kyodai/": (
        "京大の塾は、高3の秋からでも間に合いますか？",
        "間に合う可能性はあります。過去問1年分を時間を計って解き、失点を"
        "知らない・気づかない・表現できないの3つに分ければ、残り期間で直す順番を決められます。",
    ),
    "/specialty/kankandoritsu/": (
        "関関同立の塾は、4大学をまとめて見てもらえますか？",
        "見てもらえます。ただし4大学ぶんの過去問を同じ量だけ解く時間はないため、"
        "第一志望の形式を先に固め、配点と時間の近い大学へ差分を足す順で進めます。",
    ),
}

# title/description の差し替え（「塾」の検索意図に合わせる）
HEAD_UPDATES = {
    "/todai-juku/": (
        ("東大受験の個別指導｜東大卒の代表が全回を直接担当｜黒田塾",
         "東大受験の塾｜東大卒の代表が全回を直接担当｜黒田塾"),
        ("""東大受験の塾を探す人向けに、科目の時間配分・過去問の回し方・答案添削を一人の担当者が見る設計と、90日計画の作り方を東大教育学部卒が整理します。""",
         "東大受験の塾を探す人向けに、科目の時間配分・過去問の回し方・答案添削を"
         "一人の担当者が見る設計と、90日計画の作り方を東大教育学部卒が整理します。"
         "30分の無料相談があります。"),
    ),
    "/specialty/kankandoritsu/": (
        ("関関同立の専門対策｜4大学の配点と英語の形式から設計",
         "関関同立の専門対策｜4大学の配点と英語の形式から設計｜黒田塾"),
        ("""関関同立の2027年度一般選抜を、配点・日程・英語の条件で並べます。同志社は英語200点と法学部・経済学部の80点基準、立命館は320点、関学は600点、関大は450点。地方からのオンライン対策と推薦・総合型も整理します。""",
         "関関同立の2027年度一般選抜を、配点・日程・英語の条件で並べます。"
         "同志社は英語200点と法学部・経済学部の80点基準、立命館は320点、"
         "関学は600点、関大は450点。塾に頼む範囲は関関同立の塾で整理します。"),
    ),
}


# --------------------------------------------------------------------------- #
# ファイル操作
# --------------------------------------------------------------------------- #
def strip_tags(s: str) -> str:
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", s))


def upsert(path: Path, start: str, end: str, block: str, anchor: str,
           before: bool = True) -> bool:
    raw = path.read_text(encoding="utf-8")
    if start in raw:
        head, rest = raw.split(start, 1)
        _, tail = rest.split(end, 1)
        new = head + block + tail
    else:
        if anchor not in raw:
            raise SystemExit(f"{path}: anchor not found: {anchor[:40]}")
        new = raw.replace(anchor, block + anchor if before else anchor + block, 1)
    if new == raw:
        return False
    path.write_text(new, encoding="utf-8")
    return True


def render_pages() -> list[tuple[str, int, int, list[str]]]:
    report = []
    for spec in PAGES:
        S49.check_spec(spec)
        html = C.render(spec)
        # 生成日を 2026-12-02 にそろえる（JSON-LDのdateModifiedとmetaを同時に置換）
        html = html.replace("2026-12-01", C.TODAY).replace("2026年12月1日",
                                                           "2026年12月2日")
        dirpath = PUBLIC / spec["path"].strip("/")
        dirpath.mkdir(parents=True, exist_ok=True)
        (dirpath / "index.html").write_text(html, encoding="utf-8")
        report.append((spec["path"], len(S49.body_text(html)),
                       len(S49.internal_links(html)), S49.audit(spec, html)))
    return report


def add_islands() -> list[str]:
    notes = []
    for path, mapping in ISLANDS.items():
        p = PUBLIC / path.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        head, rest = raw.split("<main", 1)
        main, tail = rest.split("</main>", 1)
        added = 0
        for title, text in mapping.items():
            # すでに入っていれば置き換え（冪等）
            pat = re.compile(
                r'(<h2[^>]*>' + re.escape(title) + r'</h2>)\s*(<p class="s58-island">.*?</p>)?',
                re.S)
            m = pat.search(main)
            if not m:
                raise SystemExit(f"{path}: h2 not found: {title}")
            if m.group(2):
                main = main[:m.start(2)] + f'<p class="s58-island">{text}</p>' + main[m.end(2):]
            else:
                block = m.group(1) + f'<p class="s58-island">{text}</p>'
                main = main[:m.start()] + block + main[m.end():]
                added += 1
        new = head + "<main" + main + "</main>" + tail
        if new != raw:
            p.write_text(new, encoding="utf-8")
        notes.append(f"island: {path} 追加{added}件")
    return notes


def add_faqs() -> list[str]:
    notes = []
    for path, (q, a) in EXTRA_FAQ.items():
        p = PUBLIC / path.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        if q in raw:
            notes.append(f"faq: {path} 既に入っている")
            continue
        idx = raw.find('<section id="faq">')
        if idx < 0:
            raise SystemExit(f"{path}: faq section not found")
        end = raw.find("</section>", idx)
        detail = (f'<details class="answer-box"><summary>{q}</summary>'
                  f"<p>{a}</p></details>")
        raw = raw[:end] + detail + raw[end:]
        # JSON-LD の FAQPage に同じQ&Aを足す
        m = re.search(r'<script type="application/ld\+json">(.*?)</script>',
                      raw, re.S)
        data = json.loads(m.group(1))
        node = next(n for n in data["@graph"] if n.get("@type") == "FAQPage")
        node["mainEntity"].append({
            "@type": "Question", "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a}})
        raw = (raw[:m.start(1)]
               + json.dumps(data, ensure_ascii=False, separators=(",", ":"))
               + raw[m.end(1):])
        p.write_text(raw, encoding="utf-8")
        notes.append(f"faq: {path} 1問追加")
    return notes


def update_head() -> list[str]:
    notes = []
    for path, (old_title, new_title), (old_desc, new_desc) in [
        (k, v[0], v[1]) for k, v in HEAD_UPDATES.items()]:
        p = PUBLIC / path.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        if new_title not in raw and old_title in raw:
            raw = raw.replace(old_title, new_title)
            notes.append(f"head: {path} title")
        if new_desc not in raw and old_desc in raw:
            raw = raw.replace(old_desc, new_desc)
            notes.append(f"head: {path} description")
        p.write_text(raw, encoding="utf-8")
    return notes


H1_UPDATES = {
    # title の主題語（東大受験の塾）を H1 にも入れる（深掘り診断 #123）
    "/todai-juku/": ("東大対策の個別指導塾。<br/>東大卒講師が、答案と学習計画を直接見る。",
                     "東大受験の塾。<br/>東大卒講師が、答案と学習計画を直接見る。"),
}


def update_h1() -> list[str]:
    notes = []
    for path, (old, new) in H1_UPDATES.items():
        p = PUBLIC / path.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        if new in raw:
            continue
        if old in raw:
            p.write_text(raw.replace(old, new, 1), encoding="utf-8")
            notes.append(f"h1: {path}")
    return notes


def sync_faq_order() -> list[str]:
    """画面のFAQの並びに、FAQPage の mainEntity を合わせる（既存の順序ずれの修正）。"""
    notes = []
    for path in ISLANDS:
        p = PUBLIC / path.strip("/") / "index.html"
        raw = p.read_text(encoding="utf-8")
        visible = [strip_tags(v) for v in re.findall(
            r'<details class="answer-box"><summary>(.*?)</summary>', raw, re.S)]
        m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
        data = json.loads(m.group(1))
        node = next((n for n in data["@graph"]
                     if n.get("@type") == "FAQPage"), None)
        if node is None:
            continue
        names = [x.get("name", "") for x in node["mainEntity"]]
        if names == visible:
            continue
        by_name = {x["name"]: x for x in node["mainEntity"]}
        if set(by_name) != set(visible):
            notes.append(f"faq順: {path} は集合が違うため保留")
            continue
        node["mainEntity"] = [by_name[n] for n in visible]
        raw = (raw[:m.start(1)]
               + json.dumps(data, ensure_ascii=False, separators=(",", ":"))
               + raw[m.end(1):])
        p.write_text(raw, encoding="utf-8")
        notes.append(f"faq順: {path} を画面の順に合わせた")
    return notes


def wire_kyodai_suisen() -> list[str]:
    """京都大学専門対策から特色入試ページへの導線（被リンクを増やす）。"""
    p = PUBLIC / "specialty" / "kyodai" / "index.html"
    raw = p.read_text(encoding="utf-8")
    needle = "特色入試など総合型の方式は、募集要項で選考の形式を確認してください。"
    add = ('特色入試の対策は<a href="/suisen/kyodai/">京都大学の特色入試対策</a>に'
           "まとめています。")
    if add in raw or needle not in raw:
        return []
    p.write_text(raw.replace(needle, needle + add, 1), encoding="utf-8")
    return ["link: /specialty/kyodai/ → /suisen/kyodai/"]


def wire_hubs() -> list[str]:
    notes = []
    pairs = [
        ("school", C.hub_block_school(), "<!-- s59:school-list:start -->",
         "<!-- s59:school-list:end -->", '<section id="faq">'),
        ("suisen", C.hub_block_suisen(), "<!-- s59:suisen-list:start -->",
         "<!-- s59:suisen-list:end -->", '<section id="summary">'),
        ("specialty", C.hub_block_specialty(), "<!-- s59:specialty-list:start -->",
         "<!-- s59:specialty-list:end -->",
         '<section id="exam-grade">'),
        ("daigaku-juken", C.hub_block_daigaku(), "<!-- s59:daigaku-link:start -->",
         "<!-- s59:daigaku-link:end -->",
         "<h3>あわせて読みたい（既存のページ）</h3>"),
        ("university-exam", C.hub_block_university(),
         "<!-- s59:university-link:start -->", "<!-- s59:university-link:end -->",
         '<section id="r13-related">'),
    ]
    for name, block, start, end, anchor in pairs:
        p = PUBLIC / name / "index.html"
        if upsert(p, start, end, block, anchor):
            notes.append(f"hub: /{name}/")
    return notes


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    C.list_check()
    for spec in PAGES:
        S49.check_spec(spec)
    if ISLAND_ISSUES:
        for n, t in ISLAND_ISSUES:
            print(f"Answer Island が40〜60字の外: {n}字 {t}", file=sys.stderr)
        return 1
    for path, mapping in ISLANDS.items():
        for text in mapping.values():
            n = len(text)
            if not 40 <= n <= 60:
                print(f"{path}: island {n}字 {text}", file=sys.stderr)
                return 1

    if args.check:
        print(f"s59: 仕様 {len(PAGES)}件 OK / Island {sum(len(v) for v in ISLANDS.values())}件")
        return 0

    report = render_pages()
    notes = (add_islands() + add_faqs() + sync_faq_order() + update_head()
             + update_h1() + wire_kyodai_suisen() + wire_hubs())
    for path, chars, links, problems in report:
        print(f"{path:<32} 本文{chars:>5}字 リンク{links:>2}本  "
              + ("PASS" if not problems else " / ".join(problems)))
    for note in notes:
        print("配線:", note)
    bad = [r for r in report if r[3]]
    total = sum(r[1] for r in report)
    print(f"s59: {len(report)}ページ生成・本文合計{total:,}字・問題 {len(bad)}件")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
