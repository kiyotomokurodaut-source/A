#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第81弾: origin/main の r347〜r349 で追加された95ページ（大学別83・学習ガイド12）に
足りない要素を補い、監査を通す（冪等）。

対象:
  * SpeakableSpecification（deep/audit #64）と Person ノードの統一（#65）
  * 中盤のLINE相談カード・oaMessage・マイクロコピー（#70/#72/#74）
  * 学習ガイド12本: 質問形式のH2の追加（#26）、本文3,000字以上（deep #125）、
    記事末の関連リンク3本以上（#77）
  * /specialty/ と /study-guides/ の重量（deep #110）を220KB以内へ

    python3 tools/s81_fix_origin.py
"""
from __future__ import annotations

import copy
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from s81_common import PUBLIC, TODAY, strip_tags  # noqa: E402
from s81_fix_merge import cro_mid, touch, KNOW_A, KNOW_B  # noqa: E402

SITE = "https://kurodaschool.jp"

ORIGIN_GUIDES = {
    "goufugou-test": {
        "q": "合不合判定テストの結果が悪かったとき、最初に何を見直せばいい？",
        "paras": [
            "合不合判定テストの結果が悪かったときは、判定の数字ではなく、間違えた問題の種類を見直します。"
            "間違えた問題を「解き方が分からなかった」「読み違い」「時間不足」の3つに分け、"
            "解き方が分からなかった問題から順に直します。判定はその回の受験者の中での位置を示す目安なので、"
            "1回の結果で志望校を決め切る必要はありません。",
            "見直しの順番は、算数の大問の前半にある基礎問題、国語の選択肢の根拠、理科と社会の用語と原理です。"
            "1週間後にもう一度解き直し、正解できた問題はクリアにします。解けなかった問題だけを残して、"
            "次の模試までの計画に入れてください。",
        ],
    },
    "kumiwake-test": {
        "q": "組分けテストは範囲がないのに、どう勉強すればいい？",
        "paras": [
            "組分けテストは範囲のない実力テストなので、直前の数日で詰め込むより、ふだんの解き直しが大切です。"
            "テスト前は、これまでに解いた問題集の間違えた問題を解き直し、算数は大問の前半の基礎問題を"
            "確実に取る練習をします。国語は選択肢の根拠を本文から探す練習を重ねます。",
            "テストが返ってきたら、点数や順位だけでなく、間違えた問題の原因を確認します。"
            "「解き方」「読み違い」「時間不足」に分けると、次にやることが見えます。"
            "結果に一喜一憂せず、次の組分けテストまでの復習の計画に使ってください。",
        ],
    },
    "yoshu-series": {
        "q": "予習シリーズが終わらないときは、どう進めればいい？",
        "paras": [
            "予習シリーズが終わらないときは、全部を完璧にやろうとせず、優先する問題を決めて絞り込みます。"
            "基本問題を先に終わらせ、難しい問題は「やらない」と決めることで、1週間の学習サイクルを守ります。"
            "予習・演習・解き直し・復習を1週間で回すと、定着しやすくなります。",
            "算数は例題を理解してから演習問題に進み、間違えた問題のつまずいた段階を確認します。"
            "国語・理科・社会は、読むだけで終わらせず、要点を自分の言葉でまとめることが大切です。"
            "1週間後の週末に解き直しをして、定着を確かめてください。",
        ],
    },
    "sundai-moshi-review": {
        "q": "駿台全国模試の記述答案は、どう復習すればいい？",
        "paras": [
            "駿台全国模試の記述答案は、模範解答と自分の答案を並べ、書けなかった要素と、"
            "書き方が合わなかった点を分けて確認します。「何を書くか」が合っていても、"
            "問いの形（理由・どのようなことか）に合った書き方でないと点になりません。",
            "復習のときは、失点を「知識不足」「読み違い」「時間不足」「書き方」の4つに分けて記録します。"
            "書き方による失点が多い場合は、同じ問題を時間を置いてもう一度書いてみます。"
            "判定は目安として受け取り、記述の失点を次の模試につなげてください。",
        ],
    },
    "zentou-moshi-review": {
        "q": "全統模試の復習は、いつまでに終わらせればいい？",
        "paras": [
            "全統模試の復習は、結果が返却されてから1週間以内に1回、さらに1週間後にもう一度解くのが目安です。"
            "間違えた問題と迷った問題を対象にし、「なぜ間違えたか」を1行で記録します。"
            "1週間後に正解できた問題はクリアにし、解けなかった問題だけを残します。",
            "復習が終わったら、次の模試までの期間で何をやるかを決めます。正答率の低い分野を優先し、"
            "毎週の計画に「復習する分野」と「解き直す問題」を入れます。"
            "計画は次の模試の1週間前までに終わるように立てると、余裕を持って進められます。",
        ],
    },
    "shinken-moshi-review": {
        "q": "進研模試の結果票は、どこを見ればいい？",
        "paras": [
            "進研模試の結果票は、偏差値よりも科目別・分野別の正答率を見て、基礎で取りこぼしている分野を探します。"
            "進研模試は学校の学習範囲に合わせた出題が多いため、学校の授業の復習や定期テスト対策にもつながります。",
            "復習は基礎的な問題から順に、間違えた問題を解き直します。失点を「知識不足」「読み違い」"
            "「時間不足」に分け、知識不足なら教科書に戻って確認します。1週間後にもう一度解き、"
            "解けた問題はノートから外していきます。",
        ],
    },
    "kyotsu-chiri": {
        "q": "共通テスト地理の統計・図表問題は、どう読めばいい？",
        "paras": [
            "共通テスト地理の統計問題は、まずグラフの「国・年・単位・凡例」を確認します。"
            "多いか少ないかだけで判断すると、違う国を選んでしまいます。数値の変化と地域差、"
            "「一人あたり」か「総量」かの違いに注目して読みます。",
            "地図・地形図の問題では、方位と縮尺、地図記号を確認し、川と台地の位置関係を押さえます。"
            "ハザードマップは凡例と浸水想定区域、避難場所を確認してから選択肢を読みます。"
            "組合せ問題は、確実に判定できる選択肢から消していくと時間を節約できます。",
        ],
    },
    "kyotsu-eigo": {
        "q": "共通テスト英語のリスニングは、どう対策すればいい？",
        "paras": [
            "共通テスト英語のリスニングは、2回読みの問題40点、1回読みの問題60点で構成されています。"
            "音声が流れる前に設問と選択肢を先読みし、聞き取るべき情報（数字・場所・理由など）を確認します。"
            "メモは記号や数字で短く取り、聞き逃しても次の問題に切り替えます。",
            "リーディングは80分・100点です。大問ごとに目標時刻を決め、前半の大問を短めに処理して、"
            "後半の長文に時間を残します。長文は設問を先に読み、本文で答えのありかを探す読み方が有効です。",
        ],
    },
    "kyotsu-kanbun": {
        "q": "共通テスト漢文は、何から覚えればいい？",
        "paras": [
            "共通テスト漢文は、反語・抑揚・限定・使役・受身の5つの句形を、書き下しと現代語訳セットで"
            "覚えることから始めます。句形は文の中でどれにあたるかを見つけられれば、選択肢の正誤を判断できます。",
            "返り点はレ点・一二点・上下点の順に読み、書き下し文にしてから意味を取ります。"
            "置き字は書かない、再読文字は二度読むというルールも確認しておきます。"
            "過去問は17分の目安で時間を測って解き、句形の見落としを記録してください。",
        ],
    },
    "kyotsu-kobun": {
        "q": "共通テスト古文は、どこから勉強すればいい？",
        "paras": [
            "共通テスト古文は、助動詞・敬語・主語・和歌の4点に絞ると対策しやすくなります。"
            "助動詞は接続・活用・意味をセットで覚え、意味が複数ある助動詞は前後の文脈から意味を選ぶ練習をします。",
            "敬語は動作の向き（誰から誰へ）を押さえ、主語が省略された文を補う材料にします。"
            "和歌は掛詞・縁語・枕詞などの修辞と情景を押さえ、前後の地の文にヒントがないか確認します。"
            "過去問は18分の目安で時間を測って解いてください。",
        ],
    },
    "kyotsu-nihonshi": {
        "q": "共通テスト日本史の資料問題は、どう読めばいい？",
        "paras": [
            "共通テスト日本史の資料問題は、まず「いつ・誰が・何のために作ったか」を確認し、"
            "次に設問で問われている部分を資料の中から探します。資料の中の語句や図像が、"
            "教科書のどの時代・出来事に対応するかを結びつけます。",
            "歴史総合の範囲が25点を占めるため、日本史の近現代だけでなく世界史の流れも確認しておきます。"
            "正誤組合せ問題は、各文の正誤を先に判定し、明らかな誤りを1つ見つけて選択肢を絞ります。"
            "過去問は60分で解き、時代別・分野別の失点を記録してください。",
        ],
    },
    "kyotsu-sekaishi": {
        "q": "共通テスト世界史の資料問題は、どう対策すればいい？",
        "paras": [
            "共通テスト世界史の資料問題は、地図・統計グラフ・図版・文献など様々な形式で出ます。"
            "まず資料が「いつの・どこの地域」のものかを特定し、次に選択肢と照合します。"
            "統計グラフは軸と単位、凡例を確認してから読みます。",
            "歴史総合の範囲が25点を占め、2026年度の本試験では資料に関わる出題が35点まで増えました。"
            "過去問の資料を種類別にまとめ、年代と地域を特定する練習を重ねます。"
            "正誤問題は、年代・地域・人物のずれを1つずつ確認して切りましょう。",
        ],
    },
}

RELATED = {
    "goufugou-test": ["chugaku-juken-chokuzen", "kumiwake-test", "yoshu-series", "chugaku-sansu-zukei"],
    "kumiwake-test": ["chugaku-juken-chokuzen", "goufugou-test", "yoshu-series", "chugaku-kokugo-dokkai"],
    "yoshu-series": ["chugaku-juken-chokuzen", "kumiwake-test", "goufugou-test", "chugaku-teiki-test"],
    "sundai-moshi-review": ["mock-exam-review", "moshi-kekka-mikata", "zentou-moshi-review", "shinken-moshi-review"],
    "zentou-moshi-review": ["mock-exam-review", "moshi-kekka-mikata", "sundai-moshi-review", "shinken-moshi-review"],
    "shinken-moshi-review": ["mock-exam-review", "moshi-kekka-mikata", "sundai-moshi-review", "zentou-moshi-review"],
    "kyotsu-chiri": ["kyotsu-chiri-tokei", "kyotsu-shakai", "kyotsu-shakai-chokuzen", "chihou-kokuritsu-exam-guide"],
    "kyotsu-eigo": ["kyotsu-english-time", "kyotsu-listening", "eigo-gaibu-kentei-nyushi", "eitango-teichaku"],
    "kyotsu-kanbun": ["kyotsu-kobun", "kyotsu-kokugo", "kyotsu-kokugo-chokuzen", "kyotsu-gendaibun"],
    "kyotsu-kobun": ["kyotsu-kanbun", "kyotsu-kokugo", "kyotsu-kokugo-chokuzen", "kobun-tango-bunpo"],
    "kyotsu-nihonshi": ["kyotsu-nihonshi-shiryo", "kyotsu-shakai", "kyotsu-shakai-chokuzen", "nihonshi-nagare"],
    "kyotsu-sekaishi": ["kyotsu-sekaishi-shiryo", "kyotsu-shakai", "kyotsu-shakai-chokuzen", "sekaishi-yoko"],
}


def guide_title(slug: str) -> str:
    p = PUBLIC / "study-guides" / slug / "index.html"
    if not p.is_file():
        return slug
    m = re.search(r"<title>(.*?)</title>", p.read_text(encoding="utf-8"), re.S)
    import html as _h
    return _h.unescape(m.group(1)).split("｜")[0].strip() if m else slug


def canonical_person() -> dict:
    raw = (PUBLIC / "index.html").read_text(encoding="utf-8")
    d = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S).group(1))
    return next(n for n in d["@graph"] if n.get("@type") == "Person")


def fix_jsonld_and_mid() -> int:
    person = canonical_person()
    n = 0
    for p in sorted(PUBLIC.rglob("index.html")):
        raw = p.read_text(encoding="utf-8")
        m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', raw, re.S)
        if not m:
            continue
        try:
            data = json.loads(m.group(2))
        except Exception:
            continue
        graph = data.get("@graph", [])
        changed = False
        for i, node in enumerate(graph):
            if node.get("@type") == "Person" and node.get("@id") == f"{SITE}/#teacher":
                if node != person:
                    graph[i] = copy.deepcopy(person)
                    changed = True
            if node.get("@type") == "WebPage" and str(node.get("@id", "")).endswith("#webpage"):
                if "speakable" not in node:
                    node["speakable"] = {"@type": "SpeakableSpecification",
                                         "cssSelector": ["h1", ".summary-box"]}
                    changed = True
                if node.get("publishingPrinciples") != f"{SITE}/about/#editorial-policy":
                    node["publishingPrinciples"] = f"{SITE}/about/#editorial-policy"
                    changed = True
                if node.get("reviewedBy") != {"@id": f"{SITE}/#teacher"}:
                    node["reviewedBy"] = {"@id": f"{SITE}/#teacher"}
                    changed = True
        new = raw
        if changed:
            body = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
            new = raw[:m.start(2)] + body + raw[m.end(2):]
        # 中盤LINEカード（未設置ページのみ）
        if "r27:cro-mid:start" not in new:
            title = re.search(r"<title>(.*?)</title>", new, re.S).group(1)
            path = "/" + str(p.relative_to(PUBLIC)).replace("index.html", "")
            slug = path.strip("/").replace("/", "-")
            block = cro_mid(title, slug)
            pos = new.find('<section id="faq">')
            if pos == -1:
                pos = new.find('<nav aria-label="関連ページ"')
            if pos == -1:
                pos = new.find("</main>")
            if pos != -1:
                new = new[:pos] + block + "\n" + new[pos:]
                changed = True
        if new != raw:
            p.write_text(touch(new), encoding="utf-8")
            n += 1
    return n


def fix_guides() -> int:
    n = 0
    for slug, spec in ORIGIN_GUIDES.items():
        p = PUBLIC / "study-guides" / slug / "index.html"
        if not p.is_file():
            continue
        raw = p.read_text(encoding="utf-8")
        new = raw
        if "s81:guide-extra:start" not in new:
            paras = "".join(f"<p>{x}</p>" for x in spec["paras"])
            block = (
                "<!-- s81:guide-extra:start -->"
                f'<section id="s81-guide-extra"><h2>{spec["q"]}</h2>{paras}</section>'
                "<!-- s81:guide-extra:end -->"
            )
            pos = new.find('<section id="faq">')
            if pos == -1:
                pos = new.find("</main>")
            new = new[:pos] + block + "\n" + new[pos:]
        if "r31:related-guides:start" not in new:
            items = "".join(
                f'<li><a href="/study-guides/{s}/">{guide_title(s)}</a></li>'
                for s in RELATED[slug]
            )
            rel = (
                "<!-- r31:related-guides:start -->\n"
                '<section class="r31-related" id="related-guides" aria-labelledby="related-guides-title">\n'
                '<h2 id="related-guides-title">あわせて読みたい学習ガイド</h2>\n'
                "<p>この記事と近いテーマの記事です。読み終えたら、次に必要な1本だけ選んでください。</p>\n"
                f'<ul class="r31-related-list">{items}</ul>\n'
                "</section>\n<!-- r31:related-guides:end -->"
            )
            pos = new.find("</main>")
            new = new[:pos] + rel + "\n" + new[pos:]
        if new != raw:
            p.write_text(touch(new), encoding="utf-8")
            n += 1
    return n


def page_weight(raw: str) -> int:
    from urllib.parse import unquote
    total = len(raw.encode())
    for ref in re.findall(r'<link[^>]+href="([^"]+\.css[^"]*)"', raw):
        f = PUBLIC / unquote(ref.split("?")[0]).lstrip("/")
        if f.is_file():
            total += f.stat().st_size
    for ref in re.findall(r'<script[^>]+src="([^"]+)"', raw):
        f = PUBLIC / unquote(ref.split("?")[0]).lstrip("/")
        if f.is_file():
            total += f.stat().st_size
    for m in re.findall(r"<img[^>]+>", raw):
        src = re.search(r'src="([^"]+)"', m)
        ss = re.search(r'srcset="([^"]+)"', m)
        best = None
        if ss:
            for cand in ss.group(1).split(","):
                path = cand.strip().split(" ")[0]
                f = PUBLIC / unquote(path.split("?")[0]).lstrip("/")
                if f.is_file():
                    sz = f.stat().st_size
                    best = sz if best is None else min(best, sz)
        if best is None and src:
            f = PUBLIC / unquote(src.group(1).split("?")[0]).lstrip("/")
            if f.is_file():
                best = f.stat().st_size
        total += best or 0
    return total


def fix_weight() -> int:
    from s81_wire import specialty_hub_block
    n = 0
    # /specialty/: 第81弾ブロックを、他の節からリンクされていないページだけの一覧に絞る
    sp = PUBLIC / "specialty/index.html"
    raw = sp.read_text(encoding="utf-8")
    outside = re.sub(r"<!-- s81:specialty-links:start -->.*?<!-- s81:specialty-links:end -->", "", raw, flags=re.S)
    ours = []
    for p in sorted(PUBLIC.glob("specialty/*/index.html")):
        slug = p.parent.name
        if slug in ("index",):
            continue
        s = p.read_text(encoding="utf-8")
        if 'data-line-cta="mid-specialty' not in s:
            continue  # origin のページ・既存ページは除く
        if f'href="/specialty/{slug}/"' not in outside:
            ours.append(slug)
    import html as _h
    def label(slug):
        s = (PUBLIC / "specialty" / slug / "index.html").read_text(encoding="utf-8")
        t = _h.unescape(re.search(r"<title>(.*?)</title>", s, re.S).group(1))
        return t.split("｜")[0]
    links = "".join(f'<li><a href="/specialty/{s}/">{label(s)}</a></li>' for s in ours)
    block = (
        "<!-- s81:specialty-links:start -->\n"
        '<section id="s81-new-specialty"><h2>第81弾で追加した大学別・医学部の対策ページ</h2>'
        "<p>旧帝大・医学部・地方国公立のうち、第81弾で対策ページを追加した大学です。</p>"
        f"<ul>{links}</ul>"
        '<p><a href="/kyotsu/">共通テスト科目別の対策（12科目）</a>／'
        '<a href="/moshi/">模試を受けた後の復習法</a>／'
        '<a href="/chugaku-juken/gakushu-keikaku/">中学受験の学習計画の立て方</a></p>'
        "</section>\n<!-- s81:specialty-links:end -->"
    )
    new = re.sub(r"<!-- s81:specialty-links:start -->.*?<!-- s81:specialty-links:end -->", lambda _m: block, raw, flags=re.S)
    if new != raw:
        sp.write_text(touch(new), encoding="utf-8")
        n += 1

    # /study-guides/: 長い紹介文を最初の1文に縮めて 220KB 以内へ
    sg = PUBLIC / "study-guides/index.html"
    raw = sg.read_text(encoding="utf-8")
    target = 212_000
    rounds = 0
    while page_weight(raw) > target and rounds < 6:
        rounds += 1
        def trim(mm):
            inner = mm.group(1)
            if "<" in inner or len(inner) < 60:
                return mm.group(0)
            first = inner.split("。")[0] + "。"
            if 12 <= len(first) <= 45:
                return f"<p>{first}</p>"
            return f"<p>{inner[:42]}…</p>"
        new = re.sub(r"<p>([^<]{60,})</p>", trim, raw)
        if new == raw:
            break
        raw = new
    if raw != sg.read_text(encoding="utf-8"):
        sg.write_text(touch(raw), encoding="utf-8")
        n += 1
    return n



PILLAR_ISLANDS = [
    ("online-juku/todai", "東大受験の深掘り：550点の読み方、科類選び、併願と年間計画",
     "東大受験は、科類選び・550点の読み方・併願と年間計画を並べて、最初に配分を決めます。"),
    ("specialty/kyodai", "京大受験の深掘り：学部選び、記述の傾向、併願と年間計画",
     "京大受験は、学部選び・記述の傾向・併願と年間計画を並べて、勉強の配分を決めます。"),
]


def fix_pillar_islands() -> int:
    n = 0
    for path, h, isl in PILLAR_ISLANDS:
        p = PUBLIC / path / "index.html"
        raw = p.read_text(encoding="utf-8")
        needle = ">" + h + "</h2>"
        pos = raw.find(needle)
        if pos == -1:
            continue
        after = pos + len(needle)
        tail = raw[after:after + 120]
        if re.match(r"\s*<p class=\"s58-island\"", tail):
            continue
        new = raw[:after] + f'\n<p class="s58-island">{isl}</p>' + raw[after:]
        p.write_text(touch(new), encoding="utf-8")
        n += 1
    return n


def main() -> int:
    print("jsonld+mid:", fix_jsonld_and_mid())
    print("guides:", fix_guides())
    print("weight:", fix_weight())
    print("pillar islands:", fix_pillar_islands())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
