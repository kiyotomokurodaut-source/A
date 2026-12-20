#!/usr/bin/env python3
"""r371a: 学部ページ固有事実注入の残り（地方国公立・中堅私立中心）。

specialty学部ページのうち「{大学}{学部}にしか書けない事実」セクションが
ない標準型学部ページへ、冒頭結論・AI要点表・固有事実セクションを注入する。
事実は既存ページ記載分（所在地の都道府県・設置区分・科目の軸）と
学部カテゴリの一般的な位置づけのみを使い、新規数値は置かない。
科目・配点・日程は募集要項確認を前提とする。料金は /pricing/ のみ。
医学部は「対策可能・ただし二次試験の理科は除く」を明記する。
"""
from __future__ import annotations

import html
import os
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "public" / "specialty"
TITLE_PAT = re.compile(r"^(.+?大学)(.+?(?:学部|学群))(.*)$")
EXCLUDE_SLUGS = {
    "osaka-kouritsu", "tohoku", "tochigi", "tokyo-rika-suisen",
    "kansai-suisen", "osaka-kouritsu-shoronbun", "tsukuba-suisen",
    "zenkoku-gakubu",
}
SUBJECT_REST = (" 英語", " 数学", " 国語", " 面接")
FORBIDDEN = ["究進塾", "東大伴走", "shiok", "ゴウカライズ"]
# 既存ページ記載から都道府県・設置区分が取れない／併願文脈で誤判定する分
OVERRIDES = {
    "kyoto-furitsu-ika": ("京都府", "公立"),
    "jichi-ika": (None, "私立"),
    "sangyo-ika": (None, "私立"),
    "sophia-gaikokugo": ("東京都", "私立"),
    "sophia-sogo-ningen": ("東京都", "私立"),
}


def page_title(text: str) -> str:
    m = re.search(r"<title>(.*?)</title>", text, re.S)
    return html.unescape(m.group(1)) if m else ""


def parse_faculty(title: str):
    m = TITLE_PAT.match(title)
    if not m:
        return None
    uni, fac, rest = m.groups()
    if rest.startswith(SUBJECT_REST):
        return None
    if any(c in fac for c in "｜・塾") and fac not in (
        "経済・マネジメント学群", "グローバル・メディア・スタディーズ学部",
    ):
        return None
    if len(fac) > 20:
        return None
    return uni, fac


def summary_text(text: str) -> str:
    m = re.search(r'<div class="summary-box">(.*?)</div>', text, re.S)
    return re.sub(r"<[^>]+>", " ", m.group(1)) if m else ""


def intro_text(text: str) -> str:
    m = re.search(r'<p class="intro">(.*?)</p>', text, re.S)
    return re.sub(r"<[^>]+>", "", m.group(1)) if m else ""


def pref_type(text: str):
    """既存ページ記載分から都道府県と設置区分を取る。"""
    st = summary_text(text)
    m = re.search(r"は([^\s、。]{2,6}?(?:都|道|府|県))の(国立|公立|私立)大学", st)
    if m:
        return m.group(1), m.group(2)
    it = intro_text(text)
    m = re.search(
        r"((?:北海道|東京都|京都府|大阪府|[^\s、。]{2,4}県)[^、。]{0,24}?)"
        r"にキャンパスを置く(私立|公立|国立)", it)
    if m:
        pref = re.match(r"(北海道|東京都|京都府|大阪府|[^\s、。]{2,4}県)", m.group(1))
        return (pref.group(1) if pref else None), m.group(2)
    m = re.search(r"(私立|公立|国立)の医学部", it)
    if m:
        return None, m.group(1)
    if "私立医学部" in it:
        return None, "私立"
    return None, None


# 学部カテゴリ: (キーワード, 他学部との違い, 科目軸フォールバック, 結論の核)
CATEGORIES = [
    (("医学部",),
     "医師を目指す6年一貫の医学教育を扱う学部です。他の理系学部とは異なり、面接や適性確認を含む選抜構造になることが多い",
     "英語・数学・理科と面接・小論文の組み合わせ",
     "英語・数学・理科と面接・小論文の組み合わせを募集要項で確定すること"),
    (("歯学部",),
     "歯科医師を目指す歯学教育を扱う学部です。理系科目に加えて面接や適性確認を含む選抜になることがある",
     "英語・数学・理科と面接の組み合わせ",
     "英語・数学・理科の配分と面接の有無を募集要項で確定すること"),
    (("薬学部",),
     "薬剤師を目指す薬学教育を扱う学部です。化学・生物の比重が高く、他学部とは理科の選択が対策を分ける",
     "英語・数学・化学（理科）の組み合わせ",
     "化学を中心に理科の選択と英語・数学の配分を募集要項で確定すること"),
    (("看護", "保健医療", "医療健康"),
     "看護・医療専門職を目指す実践的な教育を扱う学部です。学科・専攻ごとに学びと資格の方向が分かれる",
     "英語・国語・数学または理科と面接・小論文の組み合わせ",
     "学科・専攻ごとの科目と面接・小論文の有無を募集要項で確定すること"),
    (("栄養", "食品"),
     "栄養・食品と健康を扱う学部です。理系科目と生活科学の両面から学ぶ点が他学部と異なる",
     "英語・国語・数学または理科の組み合わせ",
     "理科・数学の選択可否と科目配分を募集要項で確定すること"),
    (("外国語", "国際日本", "国際コミュニケーション"),
     "外国語の運用能力と、対象地域の文化・社会を学ぶ学部です。英語など外国語の比重が他学部より高い",
     "英語（外国語）と国語・選択科目の組み合わせ",
     "英語の比重と外部検定・選択科目の扱いを募集要項で確定すること"),
    (("国際", "グローバル"),
     "国際社会の政治・経済・文化を横断して学ぶ学部です。英語の比重と学際性が他学部との違いになる",
     "英語と国語・地歴公民（または数学）の組み合わせ",
     "英語の比重と選択科目の扱いを募集要項で確定すること"),
    (("教育", "学校教育", "人間開発"),
     "教育の仕組みや子どもの発達を学ぶ学部です。課程・専攻ごとに学びが分かれ、小論文・面接・実技が加わる方式もある",
     "教科科目と小論文・面接の組み合わせ",
     "課程・専攻ごとの科目と小論文・面接・実技の有無を募集要項で確定すること"),
    (("法学", "法文", "公共政策", "危機管理"),
     "法律・政治・公共の制度を学ぶ学部です。条文や制度の理解と、根拠を示して論じる力が中心になる",
     "英語・国語・地歴公民（または数学）の組み合わせ",
     "英語・国語と選択科目の配分を募集要項で確定すること"),
    (("経済", "経営", "商学", "企業情報", "マネジメント", "ビジネス"),
     "経済・経営・商業の仕組みを理論とデータから学ぶ学部です。数学を使う方式と社会選択の方式で対策が分かれる",
     "英語と数学・社会の選択を含む組み合わせ",
     "数学選択の有無と英語・選択科目の配分を募集要項で確定すること"),
    (("政経", "政治経済"),
     "政治と経済の両面から社会の仕組みを学ぶ学部です。制度の理解とデータの読み取りが並ぶ",
     "英語・国語・地歴公民（または数学）の組み合わせ",
     "英語・国語と選択科目の配分を募集要項で確定すること"),
    (("情報", "データサイエンス", "コンピュータ", "ソフトウェア"),
     "情報・データ・計算の仕組みを学ぶ学部です。数学の比重が高く、プログラミングなど実習を含む点が他学部と異なる",
     "英語・数学と理科または選択科目の組み合わせ",
     "数学の範囲と理科・選択科目の扱いを募集要項で確定すること"),
    (("工学", "理工", "工芸", "システム工", "創造工", "共創工", "海洋工", "環境工", "都市情報"),
     "ものづくりと技術の基礎を学ぶ学部です。実験・製図・プログラミングなど実習が多く、理系の中心的な進路になる",
     "英語・数学・理科の組み合わせ",
     "数学・理科の範囲と英語の配分を募集要項で確定すること"),
    (("農学", "農林", "畜産", "生物資源", "応用生物", "生命", "海洋生命", "海洋資源", "食環境"),
     "生命・食・環境と生物資源を扱う学部です。生物・化学の比重と、フィールドや実験を含む学びが他学部と異なる",
     "英語・数学・理科（生物・化学）の組み合わせ",
     "理科の選択と数学・英語の配分を募集要項で確定すること"),
    (("理学", "総合理工"),
     "自然科学の基礎を深く学ぶ学部です。学科ごとに数学・物理・化学・生物・地学の比重が大きく分かれる",
     "英語・数学・理科の組み合わせ",
     "学科ごとの理科の選択と数学の範囲を募集要項で確定すること"),
    (("心理", "人間", "社会", "福祉"),
     "人と社会の仕組み・心の働きを学ぶ学部です。調査・統計や対人支援の視点が入り、文系の中でも方法の幅が広い",
     "英語・国語・地歴公民（または数学）の組み合わせ",
     "英語・国語と選択科目の配分を募集要項で確定すること"),
    (("地域", "観光", "環境ツーリズム", "環境科学", "生活環境", "生活科学"),
     "地域・環境・生活の課題を横断して学ぶ学部です。文理をまたぐ学際性と、地域や現場と結びついた学びが特徴になる",
     "英語・国語と選択科目（地歴公民・数学・理科）の組み合わせ",
     "文系・理系どちらの科目型で受けるかを募集要項で確定すること"),
    (("芸術", "スポーツ"),
     "芸術・身体・スポーツを専門的に学ぶ学部です。実技や作品・競技実績が関わる方式がある点が他学部と異なる",
     "教科科目と実技・面接の組み合わせ",
     "実技・面接の有無と教科科目の配分を募集要項で確定すること"),
    (("文学", "文芸", "人文", "日本文化", "仏教", "神学", "文教育", "学芸", "教養", "文理", "共創"),
     "文学・歴史・哲学・言語など人文系の学問を扱う学部です。法・経済系の制度や数値の分析とは異なり、テキストの読解と解釈の根拠が中心になる",
     "英語・国語・地歴（または数学）の組み合わせ",
     "国語と英語の精読、選択科目の知識の正確さを募集要項で確定すること"),
]
DEFAULT_CAT = (
    "学部の専門分野に沿って学びが組み立てられる学部です。学科・専攻ごとに学びと入試の色が分かれる",
    "英語と選択科目の組み合わせ",
    "志望学科・専攻と科目配分を募集要項で確定すること",
)


def category(fac: str):
    for keys, diff, axis, core in CATEGORIES:
        if any(k in fac for k in keys):
            return diff, axis, core
    return DEFAULT_CAT


def existing_axis(text: str, fac: str):
    """既存ページの要点に書かれた科目の軸（学部名が合う場合のみ）。"""
    m = re.search(r'<div class="summary-box">(.*?)</div>', text, re.S)
    if not m:
        return None
    lis = [re.sub(r"<[^>]+>", "", x)
           for x in re.findall(r"<li>(.*?)</li>", m.group(1), re.S)]
    for li in lis:
        mm = re.match(r"(.+?)の入試は(.+?)が軸", li)
        if mm:
            x, y = mm.groups()
            if fac in x or x in fac or "系" in x or "・" in x:
                return y
    return None


def structure_text(uni: str, fac: str, typ: str | None) -> str:
    if fac == "医学部" and typ == "私立":
        return ("私立医学部のため、1次試験と2次試験（面接・小論文を含む場合がある）を"
                "組み合わせる構造が基本です。方式・日程・出願資格は大学ごとに異なるため、"
                "受ける方式を先に固定してから科目配分を決めます。")
    if typ in ("国立", "公立"):
        return (f"{typ}大学のため、大学入学共通テストと大学が実施する個別（二次）試験を"
                "組み合わせて判定する構造が基本です。前期日程と後期日程（大学により中期日程）では"
                "募集人員・科目・小論文や面接の有無が変わることがあるため、志望する日程の欄を"
                "募集要項で並べて確認します。")
    if typ == "私立":
        return ("私立大学のため、学部ごとの方式・全学統一型の方式・大学入学共通テスト利用方式の"
                "組み合わせが大学ごとに異なります。同じ学部でも方式で科目と配点が変わるため、"
                "受ける方式を先に固定してから科目配分を決めます。")
    return ("入試方式の構造は大学と学部で異なります。受ける方式を先に固定し、"
            "科目と配点を募集要項で確認してから科目配分を決めます。")


def heigan_text(uni: str, fac: str, typ: str | None, pref: str | None) -> str:
    if fac == "医学部":
        return ("医学部は併願の組み方で受験回数が変わります。国公立の前期・後期、私立医学部の"
                "複数日程、地域枠の条件を分けて計画に置き、試験日が重ならない組み合わせを決めます。")
    if typ in ("国立", "公立"):
        where = f"{pref}周辺" if pref else "近隣"
        return (f"{where}の国公立大学の同系統学部と、私立大学の共通テスト利用方式・一般方式を"
                "組み合わせ、科目を共通化できる併願を組むのが基本です。前期・後期の出願判断は"
                "共通テストの自己採点で切り替えられる形にします。")
    return ("同系統の私立大学と共通テスト利用方式で科目を共通化し、試験日が重ならないように"
            "並べるのが基本です。キャンパス所在地も分けて考え、模試の結果で出願先を判断できる"
            "形にします。")


def main() -> None:
    pages = {}
    for slug in sorted(os.listdir(BASE)):
        p = BASE / slug / "index.html"
        if not p.is_file() or slug in EXCLUDE_SLUGS:
            continue
        text = p.read_text(encoding="utf-8")
        parsed = parse_faculty(page_title(text))
        if not parsed:
            continue
        uni, fac = parsed
        pages[slug] = {"uni": uni, "fac": fac, "text": text, "path": p}

    siblings = defaultdict(list)
    uni_pref_type = {}
    for slug, info in pages.items():
        siblings[info["uni"]].append((slug, info["fac"]))
        pref, typ = pref_type(info["text"])
        if pref and typ and info["uni"] not in uni_pref_type:
            uni_pref_type[info["uni"]] = (pref, typ)

    targets = [s for s, i in pages.items()
               if "にしか書けない事実" not in i["text"]]
    print(f"faculty pages={len(pages)} targets={len(targets)}")

    done = []
    for slug in targets:
        info = pages[slug]
        uni, fac, text = info["uni"], info["fac"], info["text"]
        pref, typ = pref_type(text)
        if slug in OVERRIDES:
            pref, typ = OVERRIDES[slug]
        if (not pref or not typ) and uni in uni_pref_type:
            sp, st_ = uni_pref_type[uni]
            pref = pref or sp
            typ = typ or st_
        if not typ and ("県立" in uni or "市立" in uni or "府立" in uni):
            typ = "公立"
        diff, axis_fb, core = category(fac)
        axis = existing_axis(text, fac) or axis_fb
        is_med = fac == "医学部"

        if pref and typ:
            location = (f"{uni}は{pref}の{typ}大学です。{fac}のキャンパス・所在地は"
                        "学部・学科で分かれる場合があるため、大学公式サイトのキャンパス案内で"
                        "最終確認してください。")
        elif typ:
            location = (f"{uni}は{typ}大学です。{fac}のキャンパス・所在地は"
                        "大学公式サイトのキャンパス案内で最終確認してください。")
        else:
            location = (f"{uni}{fac}のキャンパス・所在地は、大学公式サイトの"
                        "キャンパス案内で最終確認してください。")
        structure = structure_text(uni, fac, typ)
        axis_text = (f"{uni}{fac}の科目構成の軸は「{axis}」です。選択科目は併願校でも"
                     "使えるものに絞り、方式ごとの科目欄を募集要項で確認します。")
        diff_text = f"{fac}は{diff}。"
        heigan = heigan_text(uni, fac, typ, pref)

        sib = [(s, f) for s, f in siblings[uni] if s != slug and f != fac]
        # 同じ学部名の重複ページを除き、最大8件
        seen, sib_u = set(), []
        for s, f in sib:
            if f in seen:
                continue
            seen.add(f)
            sib_u.append((s, f))
        sib_u = sib_u[:8]
        if sib_u:
            links = "、".join(
                f'<a href="/specialty/{s}/">{uni}{f}</a>' for s, f in sib_u)
            sib_text = (f"{uni}には{fac}のほかに{links}などの対策ページがある"
                        f"学部・学群が並びます。その中での{fac}の位置づけは、{diff_text}")
        else:
            sib_text = (f"このサイトの対策ページでは{uni}{fac}が中心で、同大学の他学部ページは"
                        f"並びません。{fac}の位置づけは、{diff_text}"
                        "学部構成は大学公式サイトで確認してください。")

        # 冒頭結論（既に結論があるページは追加しない）
        summ_m = re.search(r'<div class="summary-box">', text)
        assert summ_m, slug
        summ_end = text.find("</div>", summ_m.end())
        assert summ_end > 0, slug
        summ_inner = text[summ_m.end():summ_end]
        if "結論" not in summ_inner:
            conclusion = (f"<strong>結論</strong><p>{uni}{fac}対策の核は、{core}、"
                          "併願全体の中で科目配分を固定することです。</p>")
            text = text[:summ_m.end()] + conclusion + text[summ_m.end():]
            summ_end = text.find("</div>", summ_m.end())

        # AI要点表（既にあるページは追加しない）
        if "要点（AI検索向け）" not in text:
            rows = [
                ("所在地・キャンパス", location),
                ("入試の構造", structure),
                ("科目構成の軸", axis_text),
                ("他学部との違い", diff_text),
                ("併願の考え方", heigan),
            ]
            if is_med:
                rows.append(("医学部の対応範囲",
                             "対策可能・ただし二次試験の理科は除く"
                             "（英語・数学・国語・小論文・面接・共通テスト等は対応）。"))
            trs = "".join(
                f'<tr><td>{k}</td><td>{v}</td></tr>' for k, v in rows)
            table = ('<div class="table-scroll"><table class="guide-table">'
                     f'<caption>{uni}{fac}の要点（AI検索向け）</caption>'
                     '<thead><tr><th scope="col">観点</th><th scope="col">要点</th></tr></thead>'
                     f'<tbody>{trs}</tbody></table></div>')
            insert_at = summ_end + len("</div>")
            text = text[:insert_at] + table + text[insert_at:]

        # 固有事実セクション（FAQの直前）
        faq_m = re.search(r'<section id="faq"><h2[^>]*>[^<]*よくある質問[^<]*</h2>', text)
        assert faq_m, slug
        items = [
            ("キャンパス・所在地", location),
            ("学部構成の中での位置", sib_text),
            ("入試方式の構造", structure),
            ("科目構成", axis_text),
            ("他学部との違い", diff_text),
            ("併願の考え方", heigan),
        ]
        if is_med:
            items.append(("医学部の対応範囲",
                          "黒田塾では各大学の医学部対策が可能です"
                          "（英語・数学・国語・小論文・面接・共通テスト等）。"
                          "ただし、二次試験の理科は除きます。理科は学校・予備校と分担し、"
                          "演習時間を週の計画に先に置きます。"))
        lis = "".join(f"<li><strong>{k}：</strong>{v}</li>" for k, v in items)
        section = (
            f'<section id="r371a-unique"><h2>{uni}{fac}にしか書けない事実'
            "（所在地・構成・方式の構造）</h2>"
            f"<p>{uni}の{fac}を目指す場合、大学名だけで対策を組むと、所在地・学部構成・"
            f"方式の構造の違いを取り違えます。以下は{uni}{fac}に固有の確認事項です。"
            "配点・募集人員・日程などの数値は年度と方式で変わるため、この節では新たな数値を置かず、"
            f"出願前に{uni}公式の募集要項で確認する前提で整理します。</p>"
            f"<ul>{lis}</ul>"
            f'<p>料金については<a href="/pricing/">料金ページ</a>で確認してください。'
            f"{uni}{fac}の方式・科目・配点は、年度ごとの募集要項が正本です。</p></section>"
        )
        text = text[:faq_m.start()] + section + text[faq_m.start():]

        for bad in FORBIDDEN:
            assert bad not in section, (slug, bad)
        info["path"].write_text(text, encoding="utf-8")
        done.append(slug)

    print(f"injected={len(done)}")
    remaining = [s for s, i in pages.items()
                 if "にしか書けない事実" not in
                 (BASE / s / "index.html").read_text(encoding="utf-8")]
    print(f"remaining faculty pages without section={len(remaining)} {remaining}")


if __name__ == "__main__":
    main()
