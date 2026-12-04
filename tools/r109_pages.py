#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r109（2026-12-04・SEO第12弾）: 「客が実際に調べている言葉を、題名と一番上の見出しに入れる」
「本文は答えから」「店ならではの情報を1つ入れる」「最後に相談の案内」という手順に沿った手直し。

  - Googleの検索候補（12/4に「オンライン塾」「オンライン塾 高校生」「オンライン 個別指導」
    「塾 選び方」で確認）で出た語のうち、サイトに受け皿がない「オンライン塾 デメリット」に
    学習ガイドを1本新設する。黒田塾の実際の仕様（授業の形・添削・面談・自習室がないこと）を
    一次情報として載せる。
  - 検索候補に出た「帰国子女」を、帰国生のページの題名と見出しに入れる。
  - 学習ガイドのうち、題名の検索語が一番上の見出し（h1）に入っていない30本の見出しを、
    検索語を先頭に置いた形に直す（結論の文は残す）。
  - 毎月の数字（LINE・電話・フォーム）をそろえて見るため、電話番号を電話リンクにして
    phone_click、相談文のコピーに form_copy、メールに mail_click の計測を付ける。
数値の実績・統計・合格者数・架空の事例は書かない。

    python3 tools/r109_pages.py            # ガイド生成＋題名・見出し・計測・リンク
    python3 tools/r109_pages.py --links-only
    python3 tools/r109_pages.py --check
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))
import r48_build as R48  # noqa: E402

TODAY = "2026-12-04"
TODAY_JA = "2026年12月4日"
R48.TODAY = TODAY

CTA_BODY = (
    "黒田塾の無料相談（30分・オンライン）では、今の成績や答案、志望校の条件から、"
    "次に優先することを一緒に決めます。相談だけでも歓迎で、無理な勧誘はしません。"
    "公式LINEには原則24時間以内に返信します。"
)

ARTICLES = [
    {
        "slug": "online-juku-demerit",
        "short": "オンライン塾のデメリット",
        "title": "オンライン塾のデメリットは？向かない子と確かめる5つ｜黒田塾",
        "description": (
            "オンライン塾のデメリットは、手元の答案が見えにくい、授業の外の勉強が見えにくい、"
            "自習室や競争がない、通信の準備が要るの4つです。向かない子の特徴と、質問・学習管理・"
            "料金など始める前に確かめる5つを整理します。"
        ),
        "h1": "オンライン塾のデメリットは4つ。どれも「始める前に確かめる」ことで避けられる",
        "intro": (
            "オンライン塾の主なデメリットは、手元のノートや答案が先生から見えにくいこと、"
            "授業の外でどれだけ勉強したかが見えにくいこと、自習室や周りの競争がないこと、"
            "通信と機材の準備が要ることの4つです。どれも、塾の進め方と家庭の環境しだいで"
            "小さくできます。この記事では、デメリットごとに起きやすいことと確かめること、"
            "向かない子の特徴、オンライン専業の黒田塾が実際にどうしているかを整理します。"
        ),
        "summary": [
            "デメリットは、手元が見えにくい・授業の外が見えにくい・自習室や競争がない・通信の準備の4つ",
            "手元の答案をどう見せるか、授業の外をどう確認するかで、塾ごとの差が大きい",
            "向かないのは、一人では机に向かえない時期の子と、周りと競う環境で伸びる子",
            "始める前に、質問の方法・学習管理・料金に含まれるもの・担当の交代・体験の5つを確かめる",
        ],
        "sections": [
            {
                "h2": "オンライン塾の4つのデメリット",
                "paras": [
                    "次の表は、オンライン塾で起きやすいことと、申し込む前に確かめることを"
                    "並べたものです。デメリットの大きさは、オンラインかどうかより、"
                    "塾の進め方で変わります。",
                ],
                "table": {
                    "caption": "オンライン塾のデメリットと、始める前に確かめること",
                    "head": ["デメリット", "起きやすいこと", "始める前に確かめること"],
                    "rows": [
                        ["手元のノートや答案が見えにくい",
                         "途中式や書きかけの答案を先生が見られず、どこで止まったかが分からないまま進む",
                         "答案をどう見せるか（撮影して送る・画面共有・書画カメラなど）"],
                        ["授業の外の勉強が見えにくい",
                         "授業の日だけ勉強し、宿題や復習が進んでいなくても気づかれない",
                         "授業以外の学習を、誰が・どの頻度で確認するか"],
                        ["自習室や周りの競争がない",
                         "家で集中できる場所がないと、勉強を始めるまでに時間がかかる",
                         "家で勉強する場所と時間を、先に決められるか"],
                        ["通信と機材の準備が要る",
                         "音声が途切れる、画面が小さくて資料が読みにくい",
                         "使う機器（パソコン・タブレット）と、通信が不安なときの代わりの方法"],
                    ],
                },
            },
            {
                "h2": "オンライン塾が向かない子・合う子",
                "paras": [
                    "向かないのは、まだ一人では机に向かえない時期の子と、同じ教室の友達と"
                    "競うことで力が出る子です。オンラインは、勉強を始めるきっかけを本人と家庭が"
                    "作る必要があり、周りの生徒の様子も見えません。",
                    "合いやすいのは、通える範囲に合う塾がない子、部活や学校行事で通塾の時間が"
                    "取れない子、苦手な科目や答案の書き方など、直したいところがはっきりしている子です。"
                    "移動の時間がかからないぶん、授業と復習に時間を回せます。",
                ],
            },
            {
                "h2": "始める前に確かめる5つ",
                "paras": [
                    "体験授業や無料相談では、次の5つを質問すると、入ってからの差が見えます。",
                ],
                "bullets": [
                    "質問の方法：授業の外で質問できるか、返信はいつまでに来るか",
                    "学習管理：授業以外の勉強を、誰がどの頻度で確認するか",
                    "料金に含まれるもの：授業・面談・添削・教材費のどれが月額に入っているか",
                    "担当の交代：同じ先生が続けて担当するか、交代があるか",
                    "体験：入る前に、実際の授業の進め方を試せるか",
                ],
            },
            {
                "h2": "デメリットを小さくする、家での準備",
                "paras": [
                    "オンライン塾のデメリットの多くは、始める前の準備で小さくできます。"
                    "特に、勉強する場所と、授業のない日の勉強の時間を先に決めておくことが大切です。",
                ],
                "bullets": [
                    "勉強する場所：授業と自習に使う机を決め、スマートフォンは手の届かない所に置く",
                    "機器：資料と答案が読める大きさの画面（パソコンかタブレット）を用意する",
                    "答案を見せる方法：スマートフォンで撮影して送るなど、手元を見せる手順を決めておく",
                    "授業のない日：何曜日の何時から何をするかを、週の初めに書き出す",
                ],
            },
            {
                "h2": "黒田塾ではどうしているか（実際の進め方）",
                "paras": [
                    "黒田塾はオンライン専業の個別指導で、教室はありません。上のデメリットに対して、"
                    "実際には次のように進めています。",
                ],
                "h3": [
                    ("手元の答案は、撮影して共有してもらう",
                     "授業は90分のビデオ通話です。答案やノートは撮影して共有してもらい、"
                     "画面共有で同じものを見ながら、どこで止まったかを確かめます。添削した答案は返します。"),
                    ("授業の外は、週1回30分の面談で確かめる",
                     "面談を含むプランでは、週1回30分の面談で、1週間に進んだことと止まったところを"
                     "確認し、次の1週間の計画を見直します。授業と面談は、代表の黒田清友が全回担当します。"),
                    ("自習室と、大人数の競争環境はない",
                     "黒田塾には自習室も、同じ教室の生徒と競う環境もありません。"
                     "家で勉強する場所と時間を、面談で一緒に決めるところから始めます。"),
                    ("通話が苦手なら、テキストのみでも相談できる",
                     "無料相談は30分で、通話が苦手な場合はテキストのみでも構いません。"
                     "公式LINEには原則24時間以内に返信します。入る前に進め方を確かめたい場合は、"
                     "体験授業（1時間3,000円）があります。"),
                ],
                "cta": "今の勉強の進め方が、オンラインで続けられるかを一緒に確かめられます。",
            },
        ],
        "faq": [
            ("オンライン塾でも質問はできますか？",
             "できる塾が多いですが、授業の外で質問できるか、返信がいつまでに来るかは塾によって"
             "違います。申し込む前に確かめてください。"),
            ("オンライン塾は学習管理をしてくれますか？",
             "塾によります。授業だけの塾もあれば、面談で授業の外の勉強を確認する塾もあります。"
             "誰が、どの頻度で確認するかを質問してください。"),
            ("オンライン塾は通塾より安いですか？",
             "教室の家賃がかからない形ですが、料金は塾ごとに違います。授業・面談・添削・教材費の"
             "どれが月額に含まれるかをそろえて比べてください。"),
            ("小学生でもオンライン塾は使えますか？",
             "使えますが、機器の操作や授業の前後の準備に、保護者の手助けが要ることが多くなります。"
             "最初の数回は、保護者が近くで様子を見られる時間に授業を入れると安心です。"),
        ],
        "related": [
            ("/online-tutoring/", "大学受験のオンライン塾（黒田塾）"),
            ("/study-guides/choosing-a-juku/", "塾の選び方"),
            ("/study-guides/online-tutoring-fees/", "オンライン個別指導の料金"),
            ("/study-guides/koukou-juken-online-juku/", "高校受験のオンライン塾の選び方"),
        ],
        "keywords": "オンライン塾,デメリット,向かない子,オンライン個別指導,学習管理,質問,料金,塾の選び方",
        "cta_title": "オンラインで続けられるかを、先に確かめる",
        "cta_body": CTA_BODY,
        "cta_msg": "オンライン塾が自分に合うか相談したいです。学年・志望校・今の勉強の進め方を送ります。",
    },
]

# ---------------------------------------------------------------- 題名の修正
# 検索候補に「帰国子女 塾 オンライン」が出る。帰国生のページに「帰国子女」の語がない。
RETITLE = {
    "specialty/kikokusei": {
        "title": "帰国子女・帰国生の大学受験対策｜海外からも受けられるオンライン個別指導｜黒田塾",
        "desc": None,
    },
}

# ---------------------------------------------------------------- 一番上の見出し（h1）
# 題名の検索語が h1 に入っていないガイド。検索語を先頭に置き、結論の文を残す。
H1 = {
    "specialty/kikokusei": "帰国子女・帰国生の大学受験対策。<br/>カリキュラムの差を測り、オンラインで埋める。",
    "study-guides/weekly-study-plan": "学習計画表の作り方と、無料の週間計画テンプレート（大学受験）",
    "study-guides/touki-koshu-fukushu": "冬期講習後の復習法：講習の効果は、終わった後の復習で決まる",
    "study-guides/naishin-tarinai": "内申点が足りない高校受験は、まず足りない幅を数字で測ってから判断する",
    "study-guides/mock-e-hantei-recovery": "模試E判定から逆転するには、判定を「距離の内訳」として読む",
    "study-guides/kyotsu-winter-break": "共通テストの冬休みの過ごし方は、本番の時間割で解く練習に切り替える",
    "study-guides/kyotsu-shakai": "共通テスト社会（地歴公民）の対策は、科目選択のルールを先に確かめ、60分の配分を決める",
    "study-guides/kyotsu-math-2bc": "共通テスト数学ⅡBCの時間配分は、最初の3分で選択3項目を決めると70分が足りる",
    "study-guides/kyotsu-listening": "共通テスト英語リスニングの対策は、「耳の良さ」より先読みと原因別の練習",
    "study-guides/kyotsu-kakomon": "共通テスト過去問の使い方は、何年分を・いつから・どの順で解くかで決まる",
    "study-guides/kyotsu-english-time": "共通テスト英語の時間配分：80分で足りないときは、配分を先に決めて止まる作業を分ける",
    "study-guides/kyotsu-2027-yoso": "共通テスト2027の難易度予想：新課程3年目の日程・科目と、科目別の狙い目",
    "study-guides/kyotsu-1month-left": "共通テストまであと1ヶ月でやることは、「追加」ではなく「選別」",
    "study-guides/kijutsu-kakenai": "記述問題が書けない原因は、書く前の「材料の拾い方」と「構成」にある",
    "study-guides/chugaku-koritsu-ikkan": "公立中高一貫校の適性検査対策は、私立入試の勉強の延長では届かない",
    "study-guides/taicho-suimin-mental": "受験期の体調管理・睡眠・本番メンタルは、生活リズムを崩さないことが土台",
    "study-guides/kakomon-score-stuck": "過去問の点数が伸びない原因は、解く量ではなく失点の扱い方にある",
    "study-guides/todai-ashikiri": "東大の足切り（第一段階選抜）は、科類ごとに共通テストの得点で判定される",
    "study-guides/kyutei-ashikiri": "旧帝大の足切り（二段階選抜）は、大学・学部ごとに実施と基準が違う",
    "study-guides/hyotei-heikin": "評定平均の計算方法と足りないときの対策は、「計算→条件確認→3つの選択肢」で考える",
    "study-guides/coaching-juku-erabikata": "受験コーチング塾の選び方は、「管理の中身」で決める",
    "study-guides/winter-chugakusei": "中学生の冬休みの勉強法は、苦手の持ち越しを止める2週間に使う",
    "study-guides/ima-kara-maniau": "今から受験勉強を始めても間に合うかは、残り時間と科目数で決まる",
    "study-guides/chugaku-heiyo": "中学受験で塾と家庭教師を併用するなら、役割を分けないと負担だけが増える",
    "study-guides/joho-1-taisaku": "共通テスト情報Iの対策は、暗記ではなく手順と思考の型を身につける",
    "study-guides/sogogata-jisseki-nai": "総合型選抜で活動実績がないときは、経験を言葉にして棚卸しする",
    "study-guides/kyodai-nijishiken-taisaku": "京大二次試験の対策は、学部の配点を確かめてから記述答案を科目別に直す",
    "study-guides/chireki-ronjutsu-tensaku": "地歴論述（日本史・世界史）の添削：用語を並べても点が止まる理由と直し方",
    "study-guides/todai-listening": "東大リスニングの対策は、「聞こえない」を4種類に分けて復習する",
    "study-guides/shutsugan-tetsuzuki": "出願手続き・願書の準備は、締切から逆算する実務",
}

# ---------------------------------------------------------------- 本文リンク
L_DEM = ('オンライン塾のデメリットと、向かない子の特徴・始める前に確かめる5つは'
         '「<a href="/study-guides/online-juku-demerit/">オンライン塾のデメリット</a>」に'
         'まとめています。')

LINKS = {
    "online-tutoring": [L_DEM],
    "study-guides/choosing-a-juku": [L_DEM],
    "study-guides/online-tutoring-fees": [L_DEM],
    "study-guides/online-tutoring-vs-agency": [L_DEM],
    "study-guides/koukou-juken-online-juku": [L_DEM],
    "study-guides/junior-high-online-tutoring": [L_DEM],
    "study-guides/chihou-online-strategy": [L_DEM],
    "chiho-juku": [L_DEM],
    "study-coaching": [L_DEM],
}

ANCHORS = ('<section class="r31-related"', '<section id="related-terms"',
           '<section class="r31-hub-guides"', '<section id="related-specialty"',
           '<section id="author-profile"', '</main>')

PHONE = "090-8473-2403"
PHONE_LINK = f'<a data-ga-event="phone_click" href="tel:09084732403">{PHONE}</a>'


def bump(new: str) -> str:
    new = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                 f'<meta content="{TODAY}" name="last-modified"/>', new)
    new = re.sub(r'"dateModified":\s*"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{TODAY}"', new)
    new = re.sub(r'(更新日：\s*)<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JA}</time>', new)
    return new


def retitle() -> None:
    for rel, cfg in RETITLE.items():
        f = PUBLIC / rel / "index.html"
        s = f.read_text(encoding="utf-8")
        old_t = re.search(r"<title>(.*?)</title>", s).group(1)
        new = s
        if old_t != cfg["title"]:
            new = new.replace(old_t, cfg["title"])
        if cfg["desc"]:
            old_d = re.search(r'<meta content="([^"]*)" name="description"/>', new).group(1)
            if old_d != cfg["desc"]:
                new = new.replace(old_d, cfg["desc"])
        if new != s:
            f.write_text(bump(new), encoding="utf-8")
            print("retitled", rel)


def headings() -> None:
    """h1 の中身を検索語が先頭に来る形に置き換える（冪等）。"""
    for rel, h1 in H1.items():
        f = PUBLIC / rel / "index.html"
        if not f.exists():
            print("missing", rel)
            continue
        s = f.read_text(encoding="utf-8")
        m = re.search(r"<h1([^>]*)>(.*?)</h1>", s, re.S)
        if not m or m.group(2) == h1:
            continue
        new = s[:m.start()] + f"<h1{m.group(1)}>{h1}</h1>" + s[m.end():]
        f.write_text(bump(new), encoding="utf-8")
        print("h1", rel)


def tracking() -> None:
    """電話・フォーム（相談文のコピー）・メールに計測の目印を付ける（冪等）。"""
    n = 0
    for f in PUBLIC.rglob("*.html"):
        s = f.read_text(encoding="utf-8")
        new = s
        if f.suffix == ".html":
            # 本文の「電話 090-…」だけをリンクにする（構造化データや既存リンクには触れない）
            new = new.replace(f"電話 {PHONE}）", f"電話 {PHONE_LINK}）")
        new = re.sub(r'<a href="mailto:([^"]+)">', r'<a data-ga-event="mail_click" href="mailto:\1">', new)
        for bid in ("quick-copy", "consult-copy"):
            new = re.sub(rf'<button class="([^"]*)" id="{bid}" type="button">',
                         rf'<button class="\1" data-ga-event="form_copy" id="{bid}" type="button">', new)
        if new != s:
            f.write_text(new, encoding="utf-8")
            n += 1
    print("tracking marked", n, "files")


def links() -> None:
    for rel, paras in LINKS.items():
        f = PUBLIC / rel / "index.html"
        if not f.exists():
            print("missing", rel)
            continue
        s = f.read_text(encoding="utf-8")
        add = "".join(f'<p class="r101-link">{p}</p>' for p in paras
                      if re.search(r'href="([^"]+)"', p).group(1) not in s)
        if not add:
            continue
        for a in ANCHORS:
            i = s.find(a)
            if i > 0:
                s = s[:i] + add + s[i:]
                break
        f.write_text(s, encoding="utf-8")
        print("linked", rel)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--links-only", action="store_true")
    a = ap.parse_args()
    if a.check:
        return R48.run(ARTICLES, True)
    if not a.links_only:
        rc = R48.run(ARTICLES, False)
        if rc:
            return rc
        retitle()
    headings()
    tracking()
    links()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
