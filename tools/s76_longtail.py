#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第76弾(2): 「どんな塾関連検索でも出る」ロングテール・検索意図の底上げ。

    python3 tools/s76_longtail.py            # 適用（冪等）
    python3 tools/s76_longtail.py --check    # 書かずに未適用だけ確認

対象（第76弾で弱かった・未カバーだった主要検索語）:
  * 個別指導 オンライン        → /online-tutoring/
  * 浪人 オンライン塾          → /specialty/ronin/
  * 中高一貫校 塾              → /specialty/chukou-ikkan/
  * 推薦 塾 / 推薦入試 塾       → /suisen/
  * 総合型選抜 塾              → /specialty/sogogata/
  * 共通テスト 対策 塾          → /specialty/kyotsu-test/
  * 英語 やり直し 社会人 塾     → /study-guides/otona-eigo-manabinaoshi/
  * 中学受験 伴走 塾            → /study-guides/chugaku-juku-follow/

各行: 検索語を含むH2の直答節（結論→数値→確認点→関連リンク）＋FAQを1問追加し、
FAQPage JSON-LD の mainEntity にも同じQ&Aを足す。更新日は 2026-12-17 に揃える。
事実は公開済みのもの（料金5プラン・90分・45分相談・指導実績50人以上・東大文科二類入学/
教育学部2026年3月卒業・黒田式メソッド）だけを使う。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://kurodaschool.jp"
TODAY = "2026-12-17"
TODAY_JA = "2026年12月17日"

sys.path.insert(0, str(ROOT / "tools"))
import d114_fix as D  # noqa: E402

D.TODAY = TODAY
D.TODAY_JA = TODAY_JA


def bump(raw: str) -> str:
    raw = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" name="last-modified"/>',
                 f'<meta content="{TODAY}" name="last-modified"/>', raw)
    raw = re.sub(r'<meta name="last-modified" content="\d{4}-\d{2}-\d{2}"/>',
                 f'<meta content="{TODAY}" name="last-modified"/>', raw)
    raw = re.sub(r'"dateModified":\s*"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{TODAY}"', raw)
    raw = re.sub(r'(更新日：\s*)<time datetime="\d{4}-\d{2}-\d{2}">[^<]*</time>',
                 rf'\g<1><time datetime="{TODAY}">{TODAY_JA}</time>', raw)
    return raw


SPECS = [
    {
        "key": "online-tutoring",
        "path": "online-tutoring",
        "anchor": '<section id="faq">',
        # このページはモバイル重量が上限（220KB）に近いので、FAQは追加せず直答節だけにする。
        "no_faq": True,
        "h2": "個別指導をオンラインで探すなら｜月額24,000円から",
        "body": [
            "個別指導 オンラインで探すときは、担当が固定か、週の計画を誰が点検するか、"
            "答案の添削が月額に含まれるかを確認します。黒田塾は3点とも東大教育学部卒の黒田清友が担当します。",
            '授業は90分の個別指導が標準で、月額24,000円（税込・月4セット）から'
            '全国47都道府県で同額です。'
            '<a href="/pricing/#formats">受講形態の比較</a>',
        ],
        "faq": (
            "個別指導をオンラインで受ける場合、何を確認すればよいですか？",
            "担当が固定か、週の計画を誰が点検するか、答案の添削が含まれるかの3点を確認します。黒田塾は東大教育学部卒の黒田清友が全回担当です。",
        ),
    },
    {
        "key": "ronin-online",
        "path": "specialty/ronin",
        "anchor": '<section id="faq">',
        "h2": "浪人におすすめのオンライン塾｜宅浪・予備校併用の選び方",
        "body": [
            "浪人でオンライン塾を探すなら、①昨年の答案から伸びなかった原因を分けられるか、"
            "②週の計画を毎週点検できるか、③過去問の記述を添削できるかで選びます。黒田塾は東大教育学部卒の塾長が、"
            "昨年の答案と結果を分析し、知識不足・形式対応・時間配分のどれが課題かを分けて計画を組み替えます。",
            "通塾の移動がないぶん、予備校の講義と併用しながら、答案確認と計画の管理だけを外に出す使い方もできます。"
            "面談のみは月額24,000円（税込・月4セット）、面談＋授業は週1回54,990円から。"
            "全国47都道府県から同じ料金で受講できます。",
            '浪人を決める前の確認は<a href="/daigaku-juken/ronin/">浪人の予備校の選び方</a>、'
            '宅浪の進め方は<a href="/specialty/takuro/">宅浪の対策</a>、'
            '仮面浪人は<a href="/specialty/kamen-ronin/">仮面浪人の対策</a>にまとめています。',
        ],
        "faq": (
            "浪人でもオンライン塾で足りますか？",
            "予備校の講義を併用し、答案確認と週の計画だけをオンラインで頼む使い方ができます。"
            "黒田塾は東大教育学部卒の塾長が昨年の答案を分析し、面談のみ月額24,000円（税込・月4セット）から担当します。",
        ),
    },
    {
        "key": "chukou-ikkan",
        "path": "specialty/chukou-ikkan",
        "anchor": '<section id="faq">',
        "h2": "中高一貫校の塾は何を基準に選ぶ？学校の進度と定期テストの両立",
        "body": [
            "中高一貫校の塾を選ぶときは、先取りの量より、学校の進度と大学受験の形式をつなげられるかを見ます。"
            "黒田塾は東大教育学部卒の塾長が、学校の定期テストの予定と志望校の配点を並べ、週ごとに何をやるかを組みます。",
            "授業は90分のオンライン個別指導が標準で、答案は撮影して共有します。中だるみしやすい中2・中3の時期も、"
            "面談で計画を点検しながら、その学年のうちに土台を作ります。",
            'あわせて<a href="/daigaku-juken/">大学受験の塾の選び方</a>と'
            '<a href="/study-guides/juku-itsukara-daigaku/">塾はいつから通うか</a>も確認できます。',
        ],
        "faq": (
            "中高一貫校の塾は、学校の授業と両立できますか？",
            "学校の進度と定期テストの予定を前提に週の計画を組めば両立できます。"
            "黒田塾は東大教育学部卒の塾長が、中高一貫校の進度に合わせて答案確認と学習計画をオンラインで担当します。",
        ),
    },
    {
        "key": "suisen-juku",
        "path": "suisen",
        "anchor": '<section id="faq">',
        "h2": "推薦入試の塾は必要？指定校・公募の準備を誰が見るか",
        "body": [
            '__ISLAND__指定校は校内選考の時期、公募は小論文と面接を募集要項から整理し、東大教育学部卒の塾長が添削します。',
            "推薦入試の塾が必要かは、出願資格の確認と、志望理由書・小論文・面接の準備を誰が一貫して見るかで決まります。"
            "黒田塾は学校推薦型選抜の対策を、東大教育学部卒の塾長が担当します。",
            "指定校推薦は評定と校内選考の時期、公募制推薦は出願条件と小論文・面接の対策を、募集要項で確認するところから始めます。"
            "書類1本からなら単発添削1答案3,000円、相談から始めるならスポット相談60分12,000円で試せます。",
            '出願時期の早見表は<a href="/study-guides/suisen-itsukara/">推薦・総合型の対策はいつから</a>、'
            '評定の確認は<a href="/study-guides/suisen-hyotei-heikin/">評定平均の計算</a>、'
            '面接と小論文は<a href="/specialty/shoronbun/">小論文の専門対策</a>にまとめています。',
        ],
        "faq": (
            "推薦入試の塾は必要ですか？指定校・公募で何を頼めますか？",
            "出願資格と校内選考の時期を確認し、志望理由書・小論文・面接の準備を誰が見るかで決めます。"
            "黒田塾は学校推薦型選抜の書類と面接を東大教育学部卒の塾長が確認し、単発添削1答案3,000円から頼めます。",
        ),
    },
    {
        "key": "sogogata-juku",
        "path": "specialty/sogogata",
        "anchor": '<section id="faq">',
        "h2": "総合型選抜の塾はいつから必要？書類・小論文・面接の準備順",
        "body": [
            '__ISLAND__出願2〜3か月前ではなく材料集めの段階から設計すると、志望理由書と小論文と面接を一つの軸で揃えられます。',
            "総合型選抜の塾は、出願の2〜3か月前ではなく、志望理由書と活動報告書の材料を集め始める段階で考えると余裕ができます。"
            "黒田塾では東大卒の塾長が、志望理由書・小論文・面接を一つの軸で仕上げるよう添削と設計を担当します。",
            "募集要項で確認するのは、出願資格（評定や活動実績）、出願時期、選考の方法、共通テストの要否の4点です。"
            "単発添削は1答案3,000円、スポット相談は60分12,000円で、継続契約なしで頼めます。",
            '推薦との違いは<a href="/suisen/">推薦・総合型選抜の対策</a>、一般選抜との両立は'
            '<a href="/study-guides/sogogata-ippan-ryoritsu/">総合型と一般選抜の両立</a>、'
            '小論文の書き方は<a href="/subject/shouronbun/">小論文の勉強法</a>にまとめています。',
        ],
        "faq": (
            "総合型選抜の塾はいつから必要ですか？",
            "出願の2〜3か月前ではなく、志望理由書と活動報告書の材料を集め始める段階で考えると余裕ができます。"
            "黒田塾は東大教育学部卒の塾長が、志望理由書・小論文・面接を一つの軸で添削し、単発添削1答案3,000円から試せます。",
        ),
    },
    {
        "key": "kyotsu-test-juku",
        "path": "specialty/kyotsu-test",
        "anchor": '<section id="faq">',
        "h2": "共通テストの対策を塾に頼むときの確認点｜科目配分と直しの分担",
        "body": [
            "共通テストの対策を塾に頼むなら、新しい教材を増やす前に、科目ごとの配点と現在の失点を分けます。"
            "黒田塾では東大文科二類入学・教育学部卒の塾長が、2027年度の出題予想と時間配分を踏まえ、"
            "共通テストと二次・私大の配分を一緒に決めます。",
            "答案の直しまで見てもらえるかは、選択の軸になります。黒田塾は答案を撮影して共有し、失点原因を分類して返します。"
            "45分の無料相談から始められます。",
            '関連：<a href="/daigaku-juken/kyotsu-test/">共通テスト対策の年間設計</a>・'
            '<a href="/study-guides/kyotsu-kakomon/">共通テストの過去問の使い方</a>・'
            '<a href="/study-guides/kyotsu-2027-yoso/">2027年度の予想</a>',
        ],
        "faq": (
            "共通テストの対策を塾に頼むと何をしてもらえますか？",
            "科目別の時間配分と失点の分類、答案の直しまでを見ます。黒田塾は東大文科二類入学・教育学部卒の塾長が、"
            "2027年度の予想と志望校の配点に合わせて、共通テストと二次・私大の学習配分を設計します。",
        ),
    },
    {
        "key": "otona-eigo-juku",
        "path": "study-guides/otona-eigo-manabinaoshi",
        "anchor": '<section id="faq">',
        "h2": "社会人が英語をやり直すとき、塾に頼む範囲は？独学との分け方",
        "body": [
            "社会人が英語をやり直すときは、独学で進められる範囲と、塾に頼む範囲を分けます。"
            "黒田塾では東大文科二類入学・教育学部卒の塾長が、中学英語の文法と基本語彙の戻る範囲を絞り、"
            "仕事と両立する週の固定枠と確認日を決めます。",
            "英会話やTOEICの前に、文を作るための文法を使える状態にすることが先です。答案の添削と週の計画の確認は、"
            "ビデオ通話が難しければテキストだけでも進められます。",
            'あわせて<a href="/english-support/">英語長文と学び直し英語の個別指導</a>、'
            '<a href="/study-guides/otona-sugaku-manabinaoshi/">大人の数学学び直し</a>、'
            '<a href="/pricing/">料金</a>も確認できます。',
        ],
        "faq": (
            "社会人が英語をやり直すなら、塾と独学のどちらがよいですか？",
            "範囲を絞って独学で進められる部分と、週の確認・答案添削を伴走に頼る部分を分けるのが現実的です。"
            "黒田塾では中学英語の文法と基本語彙まで戻り、仕事と両立する週の固定枠を決めます。45分の無料相談で切り分けられます。",
        ),
        "faq_kind": "h3",
    },
    {
        "key": "chugaku-juku-follow",
        "path": "study-guides/chugaku-juku-follow",
        "anchor": "<h2>よくある質問</h2>",
        "h2": "中学受験の塾の伴走とは？家庭で見る範囲と頼む範囲の分け方",
        "body": [
            "中学受験の伴走は、塾の授業を置き換えるのではなく、家庭での解き直しの順序と量を決める役割です。"
            "黒田塾は集団塾に通ったまま、塾のテキストと宿題をそのまま使って、解き直しの1冊と週の時間割を整えます。",
            "家庭で見るのは「やったか」の確認、塾に頼むのは「なぜ間違えたか」の分類と次の1週間の計画です。"
            "週1回の面談は月額24,000円（税込・月4セット）から、週2回の授業は月額79,990円です。",
            'あわせて<a href="/chugaku-juken/">中学受験の塾の選び方</a>、'
            '<a href="/chugaku-juken/online/">中学受験のオンライン塾</a>、'
            '<a href="/study-guides/chugaku-juku-itsukara/">中学受験の塾はいつから</a>も確認できます。',
        ],
        "faq": (
            "中学受験の塾の伴走だけを頼めますか？",
            "できます。黒田塾は集団塾に通ったまま、塾のテキストと宿題をそのまま使って、家庭での解き直しの順序と"
            "週の時間割を整えます。面談のみ月額24,000円（税込・月4セット）からです。",
        ),
        "faq_section_after": True,
    },
]


def block_html(spec: dict) -> str:
    paras = "".join(
        f'<p class="s58-island">{p[10:]}</p>' if p.startswith("__ISLAND__") else f"<p>{p}</p>"
        for p in spec["body"]
    )
    return (
        f'<!-- s76:longtail:{spec["key"]} -->'
        f'<section id="s76-{spec["key"]}"><h2>{spec["h2"]}</h2>{paras}</section>'
    )


def faq_markup(spec: dict) -> str:
    q, a = spec["faq"]
    if spec.get("faq_kind") == "h3":
        return f"<h3>{q}</h3><p>{a}</p>"
    return f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'


def add_faq_ld(raw: str, q: str, a: str) -> str:
    open_tag = '<script type="application/ld+json">'
    close_tag = "</script>"
    out = []
    pos = 0
    while True:
        s = raw.find(open_tag, pos)
        if s < 0:
            out.append(raw[pos:])
            break
        e = raw.find(close_tag, s)
        if e < 0:
            out.append(raw[pos:])
            break
        body = raw[s + len(open_tag):e]
        try:
            data = json.loads(body)
        except Exception:
            out.append(raw[pos:e + len(close_tag)])
            pos = e + len(close_tag)
            continue
        nodes = data.get("@graph") if isinstance(data, dict) else (data if isinstance(data, list) else None)
        changed = False
        if isinstance(nodes, list):
            for node in nodes:
                if isinstance(node, dict) and node.get("@type") == "FAQPage":
                    ents = node.setdefault("mainEntity", [])
                    if not any(x.get("name") == q for x in ents if isinstance(x, dict)):
                        ents.append({
                            "@type": "Question",
                            "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a},
                        })
                        changed = True
        if changed:
            sep = (", ", ": ") if '": ' in body else (",", ":")
            body = json.dumps(data, ensure_ascii=False, separators=sep)
        out.append(raw[pos:s + len(open_tag)])
        out.append(body)
        out.append(close_tag)
        pos = e + len(close_tag)
    return "".join(out)


def process(spec: dict, check: bool) -> bool:
    path = PUBLIC / spec["path"] / "index.html"
    raw = path.read_text(encoding="utf-8")
    marker = f'<!-- s76:longtail:{spec["key"]} -->'
    if marker in raw:
        return False

    anchor = spec["anchor"]
    idx = raw.find(anchor)
    assert idx >= 0, (spec["path"], anchor)
    new = raw[:idx] + block_html(spec) + raw[idx:]

    # FAQを1問追加（画面 + FAQPage JSON-LD）。no_faq のページは直答節だけ。
    if not spec.get("no_faq"):
        q, a = spec["faq"]
        if spec.get("faq_section_after"):
            # <h2>よくある質問</h2> の直後のセクション末尾に置く
            start = new.find(anchor)
            sec_end = new.find("</section>", start)
            assert sec_end > 0, spec["path"]
            new = new[:sec_end] + faq_markup(spec) + new[sec_end:]
        else:
            start = new.find('<section id="faq">')
            sec_end = new.find("</section>", start)
            assert sec_end > 0, spec["path"]
            new = new[:sec_end] + faq_markup(spec) + new[sec_end:]
        new = add_faq_ld(new, q, a)
    new = bump(new)

    if new != raw and not check:
        path.write_text(new, encoding="utf-8")
    return new != raw


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changed = []
    for spec in SPECS:
        if process(spec, args.check):
            changed.append(spec["path"])
    if args.check:
        print(f"check: {len(changed)} ファイルが未適用")
        for p in changed:
            print("  -", p)
        return 1 if changed else 0
    print(f"第76弾(ロングテール直答+FAQ): {len(changed)} ファイルを更新")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
