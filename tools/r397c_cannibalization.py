#!/usr/bin/env python3
"""r397 ウェーブC: カニバリ構造競合10組の内部リンク集約＋薄いページ増強（冪等）。

方針（r388-inventory-2026-12-21.md 第2節・第4節）:
- 301統合・削除はしない（GSCクエリ×ページ未実測）。
- 従属ページに「役割の使い分け」節を追加し、主受けページへ統一アンカーで文脈リンク。
- 薄い・低被リンクの study-guides に固有節（確認手順・つまずき）と内部リンクを追加。
マーカー <!-- r397c:... --> があるページは再実行時にスキップする。
"""
from __future__ import annotations
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
TODAY = "2026-12-21"

changed: list[str] = []
skipped: list[str] = []


def page_path(url: str) -> Path:
    return PUBLIC / url.strip("/") / "index.html"


def bump_dates(txt: str) -> str:
    m = re.search(r'<meta content="(\d{4}-\d{2}-\d{2})" name="last-modified"/>', txt)
    if not m:
        m = re.search(r'<meta name="last-modified" content="(\d{4}-\d{2}-\d{2})"/>', txt)
    if m and m.group(1) != TODAY:
        old = m.group(1)
        txt = txt.replace(f'content="{old}" name="last-modified"', f'content="{TODAY}" name="last-modified"')
        txt = txt.replace(f'name="last-modified" content="{old}"', f'name="last-modified" content="{TODAY}"')
        txt = txt.replace(f'"dateModified":"{old}"', f'"dateModified":"{TODAY}"')
        txt = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" property="article:modified_time"/>',
                     f'<meta content="{TODAY}" property="article:modified_time"/>', txt)
        txt = re.sub(r'<meta property="article:modified_time" content="\d{4}-\d{2}-\d{2}"/>',
                     f'<meta property="article:modified_time" content="{TODAY}"/>', txt)
        y, mo, d = old.split("-")
        txt = txt.replace(
            f'更新日：<time datetime="{old}">{int(y)}年{int(mo)}月{int(d)}日</time>',
            f'更新日：<time datetime="{TODAY}">2026年12月21日</time>',
        )
    return txt


def insert_section(url: str, marker: str, section_html: str) -> None:
    p = page_path(url)
    if not p.exists():
        raise SystemExit(f"MISSING page: {url}")
    txt = p.read_text()
    tag = f"<!-- r397c:{marker} -->"
    if tag in txt:
        # 既適用ページでも日付メタの同期だけは行う（冪等な補正）
        fixed = re.sub(r'<meta content="\d{4}-\d{2}-\d{2}" property="article:modified_time"/>',
                       f'<meta content="{TODAY}" property="article:modified_time"/>', txt)
        fixed = re.sub(r'<meta property="article:modified_time" content="\d{4}-\d{2}-\d{2}"/>',
                       f'<meta property="article:modified_time" content="{TODAY}"/>', fixed)
        if fixed != txt:
            p.write_text(fixed)
            changed.append(url + " (date-fix)")
        else:
            skipped.append(url)
        return
    block = tag + section_html
    # FAQ節の直前（なければCTA/著者の直前）に置く。本文末尾の導線として読める位置。
    for anchor in ('<section id="faq">', '<div class="cta-box">', '<section id="author-profile">'):
        if anchor in txt:
            txt = txt.replace(anchor, block + anchor, 1)
            break
    else:
        raise SystemExit(f"no insert anchor: {url}")
    txt = bump_dates(txt)
    p.write_text(txt)
    changed.append(url)


def role_section(heading: str, body: str) -> str:
    return f'<section id="r397c-role"><h2>{heading}</h2>{body}</section>'


# ---------------------------------------------------------------- カニバリ10組
# 統一アンカー（主受けページへの文脈リンクはこの文言に統一する）
A = {
    "kankandoritsu": '<a href="/online-juku/kankandoritsu/">オンライン塾で関関同立を目指す（塾探しの主受けページ）</a>',
    "kankandoritsu_data": '<a href="/specialty/kankandoritsu/">関関同立 配点データ（4大学の配点と日程）</a>',
    "kankandoritsu_eigo": '<a href="/specialty/kankandoritsu-eigo/">関関同立英語の過去問対策（科目ページ）</a>',
    "nitto": '<a href="/online-juku/nittokomasen/">オンライン塾で日東駒専を目指す（塾探しの主受けページ）</a>',
    "seisei": '<a href="/online-juku/seiseimeigaku/">オンライン塾で成成明学獨國武を目指す（塾探しの主受けページ）</a>',
    "kyutei": '<a href="/online-juku/kyutei/">オンライン塾で旧帝大を目指す（塾探しの主受けページ）</a>',
    "daitoa": '<a href="/specialty/daitoa-teikoku/">大東亜帝国 併願の判断（主受けページ）</a>',
    "sankin": '<a href="/specialty/sankinkoryu/">産近甲龍 併願の判断（主受けページ）</a>',
    "sankin_taisaku": '<a href="/sankinkoryu-taisaku/">産近甲龍の科目別・大学別対策</a>',
    "sokei": '<a href="/online-juku/sokei/">オンライン塾で早慶を目指す（塾探しの主受けページ）</a>',
    "todai": '<a href="/online-juku/todai/">オンライン塾で東大を目指す（塾探しの主受けページ）</a>',
    "march_cmp": '<a href="/specialty/march/">MARCH塾はどこがいい？併願5大学の配点で選ぶ（比較判断の主受けページ）</a>',
    "march_form": '<a href="/online-juku/march/">オンライン塾でMARCHを目指す（受講形態の主受けページ）</a>',
    "igakubu": '<a href="/online-juku/igakubu/">オンライン塾で医学部を目指す（塾探しの主受けページ）</a>',
    "suisen": '<a href="/specialty/suisen/">推薦入試の塾（小論文・面接対策の主受けページ）</a>',
    "keisan": '<a href="/study-guides/keisan-miss-herasu/">計算ミスを減らす方法（方法全般の主受けページ）</a>',
}

# 1. 関関同立
insert_section("/specialty/kankandoritsu/", "g1-data", role_section(
    "このページの役割：配点確認はここ、塾探しは主受けページへ",
    f"<p>このページは関西大学・関西学院大学・同志社大学・立命館大学の配点と日程を並べて比べるためのデータページです。どの大学を第一志望にし、どの方式で受けるかを決める材料はここで確認してください。一方、「関関同立 塾」で指導先そのものを探している場合は、受講形態・担当範囲・進め方をまとめた{A['kankandoritsu']}が入口です。英語だけを詰めたい場合は{A['kankandoritsu_eigo']}で4大学の形式差を確認してください。ページを使い分けることで、配点の確認と塾の比較が混ざらなくなります。</p>"))
insert_section("/specialty/kankandoritsu-juku/", "g1-juku", role_section(
    "関関同立の塾探しは主受けページへ集約しています",
    f"<p>このページは4大学対策の指導内容を説明するページです。塾そのものの比較・受講形態・相談の入口は{A['kankandoritsu']}に集約しています。まず主受けページで全体像を確認し、配点の細部は{A['kankandoritsu_data']}、英語の形式差は{A['kankandoritsu_eigo']}へ進む順番が迷いません。志望校が1校に絞れている場合は、各大学の対策ページから科目別の進め方を確認してください。</p>"))
insert_section("/study-guides/kankandoritsu-juku-choosing/", "g1-choosing", role_section(
    "選び方の判断基準を読んだら、次は主受けページで実物を確認する",
    f"<p>このガイドは関関同立対策の塾を選ぶときの判断基準を整理した読み物です。基準に照らして黒田塾の受講形態や担当範囲を確認する場合は{A['kankandoritsu']}へ進んでください。4大学の配点を並べて併願の組み方を考える材料は{A['kankandoritsu_data']}にあります。判断基準・配点・受講形態の3つを分けて確認すると、比較の軸がぶれません。</p>"))
insert_section("/study-guides/kankandoritsu-eigo/", "g1-eigo-guide", role_section(
    "関関同立英語の対策本体は科目ページへ",
    f"<p>このガイドは4大学の英語の時間配分の考え方を扱います。形式差と配分を踏まえた対策の本体は{A['kankandoritsu_eigo']}に集約しています。時間配分の考え方を読んだうえで科目ページへ進むと、大学ごとの解く順番を自分の答案に当てはめやすくなります。塾探しが目的の場合は{A['kankandoritsu']}が入口です。</p>"))
insert_section("/specialty/kankandoritsu-eigo/", "g1-eigo", role_section(
    "英語の次に確認すること：配点と塾探しの入口",
    f"<p>このページは関関同立英語の形式差と配分の科目ページです。英語以外の科目を含めた4大学の配点は{A['kankandoritsu_data']}で並べて確認してください。指導先を探している場合は{A['kankandoritsu']}が主受けページです。科目対策・配点確認・塾探しを分けることで、次に読むページが一つに定まります。</p>"))
for slug, subj in [("kokugo", "国語"), ("sugaku", "数学"), ("nihonshi", "日本史"),
                   ("sekaishi", "世界史"), ("seikei", "政治経済"), ("shoronbun", "小論文")]:
    insert_section(f"/specialty/kankandoritsu-{slug}/", f"g1-{slug}", role_section(
        f"関関同立{subj}の次に確認すること",
        f"<p>このページは関関同立{subj}の科目ページです。4大学の配点と日程を並べて併願を組む場合は{A['kankandoritsu_data']}、指導先を探す場合は{A['kankandoritsu']}へ進んでください。科目の進め方はこのページ、大学の選び方は配点データ、塾の比較は主受けページ、と役割を分けています。</p>"))

# 2. 日東駒専・成成明学獨國武・旧帝大・大東亜帝国
insert_section("/specialty/nitto-komasen/", "g2-nitto", role_section(
    "このページの役割：併願の判断はここ、塾探しは主受けページへ",
    f"<p>このページは日東駒専4大学の方式差と併願の組み方を判断するためのページです。指導先そのものを探している場合は{A['nitto']}が入口です。併願の判断を先に済ませてから主受けページで受講形態を確認すると、基礎の精度をどこまで上げるべきかが科目ごとに決まります。</p>"))
insert_section("/online-juku/nittokomasen/", "g2-nitto-pillar", role_section(
    "併願の組み方は判断ページ、科目は科目ページへ",
    '<p>このページは日東駒専を目指すオンライン塾の主受けページです。4大学の方式差と併願の判断は<a href="/specialty/nitto-komasen/">日東駒専 併願の判断</a>、科目ごとの参考書の順番は各科目ページ（英語・国語・数学・日本史・世界史・政治経済・小論文）で確認してください。塾探し・併願判断・科目対策を分けて読むと、相談時に聞くべきことが整理できます。</p>'))
insert_section("/specialty/seisei-meigaku/", "g2-seisei", role_section(
    "このページの役割：併願の判断はここ、塾探しは主受けページへ",
    f"<p>このページは成成明学獨國武の方式と配点から第一志望を決めるための判断ページです。指導先を探している場合は{A['seisei']}が入口です。大学群の中でどこを軸にするかが決まると、科目ごとの到達目標も決まります。</p>"))
insert_section("/online-juku/seiseimeigaku/", "g2-seisei-pillar", role_section(
    "第一志望の決め方は判断ページ、科目は科目ページへ",
    '<p>このページは成成明学獨國武を目指すオンライン塾の主受けページです。方式と配点で第一志望を決める判断は<a href="/specialty/seisei-meigaku/">成成明学獨國武 併願の判断</a>、科目ごとの進め方は各科目ページで確認してください。</p>'))
insert_section("/specialty/kyutei/", "g2-kyutei", role_section(
    "このページの役割：配点確認はここ、塾探しは主受けページへ",
    f"<p>このページは旧帝大7大学の共通テストと二次試験の配分を並べるデータページです。指導先を探している場合は{A['kyutei']}が入口です。配分の違いを確認してから主受けページへ進むと、科目配分の相談が具体的になります。</p>"))
insert_section("/online-juku/kyutei/", "g2-kyutei-pillar", role_section(
    "7大学の配分はデータページで並べて確認する",
    '<p>このページは旧帝大を目指すオンライン塾の主受けページです。7大学の共通テストと二次配分は<a href="/specialty/kyutei/">旧帝大 配点データ</a>で並べて確認してください。大学ごとの対策は各大学のページへ進みます。</p>'))
insert_section("/specialty/daitoa-teikoku/", "g2-daitoa", role_section(
    "大東亜帝国の入口はこの判断ページです",
    "<p>大東亜帝国については、オンライン塾の専用ピラーではなくこの併願判断ページを主受けとしています。基礎を点に変える大学の選び方をここで決め、科目ごとの参考書の順番は各科目ページ（英語・国語・数学・日本史・世界史・政治経済・小論文）で確認してください。受講形態の相談は料金ページと公式LINEからどうぞ。</p>"))
for group, anchor_key, label in [("nitto-komasen", "nitto", "日東駒専"),
                                 ("seisei-meigaku", "seisei", "成成明学獨國武"),
                                 ("daitoa-teikoku", "daitoa", "大東亜帝国")]:
    for slug, subj in [("eigo", "英語"), ("kokugo", "国語"), ("sugaku", "数学"),
                       ("nihonshi", "日本史"), ("sekaishi", "世界史"),
                       ("seikei", "政治経済"), ("shoronbun", "小論文")]:
        insert_section(f"/specialty/{group}-{slug}/", f"g2-{group}-{slug}", role_section(
            f"{label}{subj}の次に確認すること",
            f"<p>このページは{label}{subj}の科目ページです。大学群全体の併願の組み方と指導先の確認は{A[anchor_key]}へ進んでください。科目の順番はこのページで決め、大学の選び方と塾の比較は主受けページで確認する形に役割を分けています。</p>"))

# 3. 産近甲龍
insert_section("/sankinkoryu-taisaku/", "g3-hub", role_section(
    "併願の判断は主受けページ、科目・大学別はこの配下へ",
    f"<p>このページは産近甲龍の科目別・大学別対策への入口です。方式の選び方と併願全体の判断は{A['sankin']}に集約しています。まず主受けページで受ける大学と方式を決め、そのうえで配下の科目別・大学別ページへ進む順番が効率的です。</p>"))
for slug, name in [("eigo", "英語"), ("kokugo", "国語"), ("sugaku", "数学"),
                   ("nihonshi", "日本史"), ("sekaishi", "世界史"), ("shoronbun", "小論文"),
                   ("keizai", "経済"), ("kinki", "近畿大学"), ("konan", "甲南大学"),
                   ("kyoto-sangyo", "京都産業大学"), ("ryukoku", "龍谷大学")]:
    insert_section(f"/sankinkoryu-taisaku/{slug}/", f"g3-{slug}", role_section(
        f"産近甲龍{name}の次に確認すること",
        f"<p>このページは産近甲龍の{name}に絞った対策ページです。併願全体の方式選びと標準問題の精度の考え方は{A['sankin']}、ほかの科目・大学への入口は{A['sankin_taisaku']}で確認してください。</p>"))

# 4. 早慶
insert_section("/specialty/waseda/", "g4-waseda", role_section(
    "早稲田単体の対策はここ、早慶全体の塾探しは主受けページへ",
    f"<p>このページは早稲田大学の学部別対策への入口です。早慶をまとめて比べる塾探しは{A['sokei']}に集約しています。慶應との併願を考える場合は主受けページから両大学の位置づけを確認し、学部が決まったらこの配下の学部ページで配点と形式を詰めてください。</p>"))
insert_section("/specialty/keio/", "g4-keio", role_section(
    "慶應単体の対策はここ、早慶全体の塾探しは主受けページへ",
    f"<p>このページは慶應義塾大学の学部別対策への入口です。早慶をまとめて比べる塾探しは{A['sokei']}に集約しています。早稲田との併願では科目配分の違いが効くため、主受けページで全体像を確認してから学部ページへ進んでください。</p>"))
insert_section("/online-juku/sokei/", "g4-pillar", role_section(
    "大学が決まったら学部ページへ：早稲田・慶應の入口",
    '<p>このページは早慶を目指すオンライン塾の主受けページです。志望が早稲田に寄っている場合は<a href="/specialty/waseda/">早稲田大学の学部別対策</a>、慶應に寄っている場合は<a href="/specialty/keio/">慶應義塾大学の学部別対策</a>へ進み、学部ごとの配点と形式を確認してください。</p>'))

# 5. 東大
insert_section("/specialty/todai/", "g5-todai", role_section(
    "東大対策の全体像はここ、塾探しは主受けページへ",
    f"<p>このページは東京大学対策の入口です。指導先そのものを探している場合は{A['todai']}が主受けページです。文系の科目配分の判断は<a href=\"/specialty/todai-bunkei/\">東大文系 科目配分の判断</a>、英語の参考書の順番は<a href=\"/specialty/todai-eigo/\">東大英語の参考書ルート</a>へ分けて確認してください。</p>"))
insert_section("/specialty/todai-bunkei/", "g5-bunkei", role_section(
    "科目配分を決めたら、塾探しは主受けページへ",
    f"<p>このページは東大文系4科目の配分の判断ページです。指導先を探す場合は{A['todai']}、英語の時間の使い方は<a href=\"/study-guides/todai-english-time-allocation/\">東大英語の時間配分と解く順番</a>、参考書の順番は<a href=\"/specialty/todai-eigo/\">東大英語の参考書ルート</a>で確認してください。</p>"))
insert_section("/specialty/todai-eigo/", "g5-eigo", role_section(
    "英語の順番の次は、時間配分と塾探しの入口へ",
    f"<p>このページは東大英語の参考書ルートです。本番120分の使い方は<a href=\"/study-guides/todai-english-time-allocation/\">東大英語の時間配分と解く順番</a>、指導先を探す場合は{A['todai']}へ進んでください。</p>"))
insert_section("/study-guides/todai-english-time-allocation/", "g5-time", role_section(
    "時間配分の次に読むページ：参考書の順番と塾探しの入口",
    f"<p>このガイドは東大英語120分の解く順番と時間配分に絞っています。参考書を積む順番は<a href=\"/specialty/todai-eigo/\">東大英語の参考書ルート</a>、文系全体の科目配分は<a href=\"/specialty/todai-bunkei/\">東大文系 科目配分の判断</a>、指導先を探す場合は{A['todai']}で確認してください。</p>"))

# 6. MARCH（比較判断＝/specialty/march/、受講形態＝/online-juku/march/ の二主受け）
insert_section("/specialty/march/", "g6-cmp", role_section(
    "このページの役割：比較判断はここ、受講形態は形態ページへ",
    f"<p>このページは「MARCHの塾はどこがいいか」という比較判断の主受けページです。オンラインで受ける形態そのものを確認する場合は{A['march_form']}へ進んでください。併願5大学の配点で頼む範囲を決める判断はこのページ、受講の形は形態ページ、と分けています。</p>"))
insert_section("/online-juku/march/", "g6-form", role_section(
    "このページの役割：受講形態はここ、比較判断は判断ページへ",
    f"<p>このページはオンライン塾でMARCHを目指す受講形態の主受けページです。塾の比較判断そのものは{A['march_cmp']}に集約しています。形態を確認したら判断ページで併願の組み方を決め、科目は各科目ページへ進んでください。</p>"))
for slug, subj in [("eigo", "英語"), ("kokugo", "国語"), ("sugaku", "数学"),
                   ("nihonshi", "日本史"), ("sekaishi", "世界史"),
                   ("seikei", "政治経済"), ("shoronbun", "小論文")]:
    insert_section(f"/specialty/march-{slug}/", f"g6-{slug}", role_section(
        f"MARCH{subj}の次に確認すること",
        f"<p>このページはMARCH{subj}の科目ページです。併願5大学の配点と比較判断は{A['march_cmp']}、オンライン受講の形態は{A['march_form']}で確認してください。</p>"))

# 7. 医学部
MED = "黒田塾の医学部対策は、対策可能ですが、二次試験の理科は除きます。"
insert_section("/specialty/igakubu-juku/", "g7-juku", role_section(
    "医学部の塾が必要かの判断と、塾探しの入口",
    f"<p>このページは医学部受験に塾が必要かという判断を扱います。指導先そのものを探している場合は{A['igakubu']}が主受けページです。国公立の配点は<a href=\"/specialty/igakubu-kokkouritsu/\">国公立医学部 配点データ</a>、私立の併願は<a href=\"/specialty/igakubu-shiritsu/\">私立医学部 併願の判断</a>、分担の決め方は<a href=\"/specialty/igakubu-buntan/\">医学部受験 分担の判断</a>へ分けて確認してください。{MED}</p>"))
insert_section("/specialty/igakubu-buntan/", "g7-buntan", role_section(
    "分担を決めたら、塾探しは主受けページへ",
    f"<p>このページは文系科目・面接と二次理科の分担を決める判断ページです。指導先を探す場合は{A['igakubu']}、配点の確認は<a href=\"/specialty/igakubu-kokkouritsu/\">国公立医学部 配点データ</a>と<a href=\"/specialty/igakubu-shiritsu/\">私立医学部 併願の判断</a>でどうぞ。{MED}</p>"))
insert_section("/specialty/igakubu-kokkouritsu/", "g7-kokko", role_section(
    "配点確認の次は、併願判断と塾探しの入口へ",
    f"<p>このページは国公立医学部の配点データです。私立との併願は<a href=\"/specialty/igakubu-shiritsu/\">私立医学部 併願の判断</a>、指導先を探す場合は{A['igakubu']}へ進んでください。{MED}</p>"))
insert_section("/specialty/igakubu-shiritsu/", "g7-shiritsu", role_section(
    "併願判断の次は、配点確認と塾探しの入口へ",
    f"<p>このページは私立医学部の併願判断です。国公立の配点は<a href=\"/specialty/igakubu-kokkouritsu/\">国公立医学部 配点データ</a>、指導先を探す場合は{A['igakubu']}へ進んでください。{MED}</p>"))
insert_section("/online-juku/igakubu/", "g7-pillar", role_section(
    "配点・併願・分担は判断ページへ分けて確認する",
    f"<p>このページはオンライン塾で医学部を目指す主受けページです。国公立の配点は<a href=\"/specialty/igakubu-kokkouritsu/\">国公立医学部 配点データ</a>、私立の併願は<a href=\"/specialty/igakubu-shiritsu/\">私立医学部 併願の判断</a>、塾が必要かの判断は<a href=\"/specialty/igakubu-juku/\">医学部の塾は必要か</a>で確認してください。{MED}</p>"))

# 8. 推薦
insert_section("/suisen/", "g8-list", role_section(
    "このページの役割：一覧はここ、対策の相談は主受けページへ",
    f"<p>このページは推薦・総合型の大学別一覧と出願時期の早見表です。小論文・面接対策の指導先を探している場合は{A['suisen']}が主受けページです。大学が決まったら一覧から各大学の方式ページへ進み、出願条件を確認してください。</p>"))
insert_section("/online-juku/suisen/", "g8-form", role_section(
    "受講形態はここ、対策全体の主受けは推薦ページへ",
    f"<p>このページはオンラインで総合型・学校推薦型選抜を受ける形態のページです。対策全体の主受けは{A['suisen']}、大学別の一覧は<a href=\"/suisen/\">推薦・総合型の大学別一覧</a>、公募推薦の出願判断は<a href=\"/specialty/kobo-suisen/\">公募推薦 出願の判断</a>で確認してください。</p>"))
insert_section("/specialty/kobo-suisen/", "g8-kobo", role_section(
    "公募推薦の出願判断の次は、対策の主受けページへ",
    f"<p>このページは公募推薦の評定と学力試験の両立条件を判断するページです。小論文・面接を含めた対策全体は{A['suisen']}、大学別の一覧は<a href=\"/suisen/\">推薦・総合型の大学別一覧</a>で確認してください。</p>"))
insert_section("/specialty/suisen/", "g8-main", role_section(
    "大学別の一覧と公募推薦の判断への入口",
    '<p>このページは推薦入試対策の主受けページです。大学別の方式と出願時期は<a href="/suisen/">推薦・総合型の大学別一覧</a>、公募推薦の出願判断は<a href="/specialty/kobo-suisen/">公募推薦 出願の判断</a>、オンライン受講の形態は<a href="/online-juku/suisen/">オンライン塾で総合型・学校推薦型選抜</a>へ分けて確認してください。</p>'))
SUISEN_UNIV = {
    "aoyama-gakuin": "青山学院大学", "chuo": "中央大学", "doshisha": "同志社大学",
    "hosei": "法政大学", "kansai": "関西大学", "keio": "慶應義塾大学",
    "kwansei-gakuin": "関西学院大学", "kyodai": "京都大学", "meiji": "明治大学",
    "rikkyo": "立教大学", "ritsumeikan": "立命館大学", "sophia": "上智大学",
    "tokyo-rika": "東京理科大学", "tsukuba": "筑波大学", "waseda": "早稲田大学",
}
for slug, name in SUISEN_UNIV.items():
    insert_section(f"/suisen/{slug}/", f"g8-{slug}", role_section(
        f"{name}の推薦・総合型：方式確認と対策の入口",
        f'<p>このページは{name}の推薦・総合型の方式確認用です。対策の本体は<a href="/specialty/{slug}-suisen/">{name}の推薦・総合型対策（科目・方式ページ）</a>に集約しています。小論文・面接を含めた指導先を探す場合は{A["suisen"]}、ほかの大学との比較は<a href="/suisen/">推薦・総合型の大学別一覧</a>で確認してください。方式名・出願条件は年度で変わるため、最終確認は大学公式の募集要項で行ってください。</p>'))

# 9. 大学別英語（学部別＝従属、大学単独＝主受け）
EIGO_PAIRS = [
    ("nihon-hogaku-eigo", "日大法学部", "nihon-eigo", "日大英語"),
    ("toyo-kokusai-eigo", "東洋国際学部", "toyo-eigo", "東洋英語"),
    ("komazawa-keiei-eigo", "駒澤経営学部", "komazawa-eigo", "駒澤英語"),
    ("meiji-gakuin-kokusai-eigo", "明治学院国際学部", "meiji-gakuin-eigo", "明治学院英語"),
    ("seikei-keizai-eigo", "成蹊経済学部", "seikei-eigo", "成蹊英語"),
    ("chuo-hogaku-eigo", "中央法学部", "chuo-eigo", "中央英語"),
    ("meiji-hogaku-eigo", "明治法学部", "meiji-eigo", "明治英語"),
    ("rikkyo-keiei-eigo", "立教経営学部", "rikkyo-eigo", "立教英語"),
    ("teikyo-keizai-eigo", "帝京経済学部", "teikyo-eigo", "帝京英語"),
    ("aoyama-kokusai-seikei-eigo", "青山学院国際政治経済学部", "aoyama-gakuin-eigo", "青山学院英語"),
    ("keio-hogaku-eigo", "慶應法学部", "keio-eigo", "慶應英語"),
    ("keio-keizai-eigo", "慶應経済学部", "keio-eigo", "慶應英語"),
    ("keio-sfc-eigo", "慶應SFC", "keio-eigo", "慶應英語"),
    ("waseda-seikei-eigo", "早稲田政経", "waseda-eigo", "早稲田英語"),
    ("waseda-shogaku-eigo", "早稲田商学部", "waseda-eigo", "早稲田英語"),
    ("waseda-kyoiku-eigo", "早稲田教育学部", "waseda-eigo", "早稲田英語"),
    ("waseda-kokusai-kyoyo-eigo", "早稲田国際教養学部", "waseda-eigo", "早稲田英語"),
    ("tsuda-gakugei-eigo", "津田塾学芸学部", "tsuda-eigo", "津田塾英語"),
    ("tokyo-joshi-gendai-kyoyo-eigo", "東京女子現代教養学部", "tokyo-joshi-eigo", "東京女子英語"),
    ("todai-bunkei-eigo", "東大文系", "todai-eigo", "東大英語"),
]
for sub, sub_name, main, main_name in EIGO_PAIRS:
    if not page_path(f"/specialty/{sub}/").exists() or not page_path(f"/specialty/{main}/").exists():
        print(f"skip missing pair {sub} -> {main}")
        continue
    insert_section(f"/specialty/{sub}/", f"g9-{sub}", role_section(
        f"{sub_name}英語と大学全体の英語対策の使い分け",
        f'<p>このページは{sub_name}の形式に絞った英語ページです。大学全体に共通する英語の土台と参考書の順番は<a href="/specialty/{main}/">{main_name}の参考書ルート（大学全体の主受けページ）</a>に集約しています。学部が未確定の段階では主受けページで土台を作り、学部が決まってからこのページで形式に寄せる順番が無駄がありません。</p>'))

# 10. 計算ミス
insert_section("/study-guides/sugaku-keisan-miss-herasu/", "g10-sub", role_section(
    "書き方の次は、方法全般の主受けページへ",
    f"<p>このページは数学の計算ミスを減らす「書き方」に絞っています。ミスの分類・見直しの手順・演習への組み込み方まで含めた方法全般は{A['keisan']}に集約しています。書き方を直してもミスが残る場合は、主受けページの分類で原因を特定してください。</p>"))
insert_section("/study-guides/keisan-miss-herasu/", "g10-main", role_section(
    "書き方だけを詰めたい場合は専用ページへ",
    '<p>このページは計算ミスを減らす方法全般の主受けページです。途中式の書き方・符号や分数の処理など「書く動作」だけを詰めたい場合は<a href="/study-guides/sugaku-keisan-miss-herasu/">数学の計算ミスを減らす書き方</a>へ進んでください。方法の全体像はこのページ、書き方の細部は専用ページ、と分けています。</p>'))

# ---------------------------------------------------------------- 薄いページ増強
# r388 第4節「薄さ＋低被リンク」上位から、本文3,000字未満・本文被リンク6件以下を優先。
# 各ページに固有の確認手順節＋関連内部リンクを追加する（定型文の複製はしない）。
THIN = {
 "sumaho-jikan-herasu": (
   "1週間だけ試す確認手順：記録は回数から見る",
   "<p>ルールを作ったら、まず1週間だけ「勉強の枠の間にスマホを確認した回数」を数えてください。時間の長さより回数のほうが減らしやすく、回数が減れば総時間も後から下がります。置き場所を別の部屋に変えた日と手元に置いた日で回数を比べると、意志の問題ではなく環境の問題だとはっきり分かります。</p><p>守れなかった日は、確認のきっかけ（通知・退屈・調べ物）を一言メモしてください。調べ物がきっかけなら辞書や参考書を手元に置く、退屈がきっかけなら問題の区切りで休憩を入れる、と対策が分かれます。関連する進め方は<a href=\"/study-guides/benkyo-tsuzukanai/\">勉強が続かない原因と対策</a>と<a href=\"/study-guides/suimin-jikan-benkyo/\">睡眠時間と勉強</a>も合わせて確認してください。</p>"),
 "anki-no-kihon": (
   "覚えられないときの切り分け：入力・保持・出力のどこか",
   "<p>暗記が進まないときは、原因を3つに分けてください。そもそも意味を理解せずに文字だけ写している（入力の問題）、復習の間隔が空きすぎて毎回初見になっている（保持の問題）、覚えたつもりでも問題形式になると出てこない（出力の問題）です。対策はそれぞれ違い、入力なら例文や図と結びつける、保持なら翌日・3日後・1週間後の短い確認を入れる、出力なら穴埋めや口頭再生で取り出す練習を増やします。</p><p>1回に覚える量は、翌日に8割思い出せる範囲に抑えるのが目安です。思い出せない量を増やすより、思い出せる量を確実に積むほうが結果的に速くなります。計画への組み込み方は<a href=\"/study-coaching/\">学習管理・コーチング</a>を確認してください。</p>"),
 "shakaijin-eiken-benkyo": (
   "申込前に決めること：受験回から逆算する4技能の配分",
   "<p>社会人の英検は、級を決める前に受験回を決めて逆算するほうが続きます。仕事の繁忙期と重なる回を避け、一次試験までの週数で割ると、1週間に必要な学習量が見えます。リーディングとリスニングは通勤などの固定枠、ライティングは週末にまとめて書いて添削を受ける、スピーキングは一次合格後に集中する、と技能ごとに置き場所を分けると崩れにくくなります。</p><p>級の選び方で迷う場合は、過去問のリーディングを時間無制限で解き、正答の手応えで一段下げるかどうかを判断してください。無理な級は不合格の繰り返しで学習自体が止まります。学び直し全体の進め方は<a href=\"/study-guides/manabinaoshi-chugaku-eigo/\">中学英語の学び直し</a>も参考になります。</p>"),
 "shakaijin-benkyo-jikan": (
   "固定枠が崩れた週の戻し方：借金を翌週に持ち越さない",
   "<p>仕事で固定枠が崩れた週は、不足分を翌週に上乗せしないでください。借金の返済計画はたいてい破綻し、学習そのものへの抵抗感だけが残ります。崩れた週は「最低限の1枠」だけ守って記録を途切れさせず、翌週から通常の枠に戻すのが現実的です。</p><p>枠の置き場所は、朝の出勤前・昼休み・帰宅直後の中から、会議や残業の影響を受けにくいものを選んでください。夜遅い枠は疲労で質が落ちやすいため、暗記や復習など軽い作業に回すと続きます。資格勉強との両立は<a href=\"/study-guides/shakaijin-shikaku-ryoritsu/\">社会人の資格勉強との両立</a>も確認してください。</p>"),
 "benkyo-tsuzukanai": (
   "続かない原因の記録法：やらなかった理由を3分類する",
   "<p>勉強が続かないときは、意志の弱さで片づけず、やらなかった日の理由を「時間がなかった」「何をやるか決まっていなかった」「始めるのが重かった」の3つに分けて1週間記録してください。時間が原因なら枠の置き場所、決まっていないなら前日に教材とページまで決める、重いなら最初の5分だけやる約束にする、と対策がそれぞれ違います。</p><p>特に「何をやるか決まっていない」は見落とされがちで、机に向かってから考える時間がそのまま離脱につながります。前日の終わりに翌日の1問目を指定しておくのが効きます。環境側の対策は<a href=\"/study-guides/sumaho-jikan-herasu/\">スマホの時間を減らす方法</a>も合わせてどうぞ。</p>"),
 "manabinaoshi-shakai": (
   "学び直しの入口の選び方：年表・地図・資料のどれから入るか",
   "<p>社会の学び直しは、教科書を最初から読み直すより、興味のある時代や地域から入るほうが続きます。歴史なら年表で流れをつかんでから出来事の因果を読む、地理なら地図と統計資料から地域の特徴を読む、という順番が基本です。用語の暗記から入ると、流れが見えないまま言葉だけが増えて挫折しやすくなります。</p><p>受験が目的でない学び直しでは、ニュースで見た地名や出来事を地図と年表で確認する習慣が、そのまま知識の定着になります。科目全体の戻し方は<a href=\"/study-guides/manabinaoshi-kokugo/\">国語の学び直し</a>や<a href=\"/study-guides/manabinaoshi-chugaku-sugaku/\">中学数学の学び直し</a>と並べて計画してください。</p>"),
 "shakaijin-toeic-benkyo": (
   "スコアが伸びない時期の点検：語彙・文法・処理速度の切り分け",
   "<p>TOEICの学習で伸びが止まったときは、模試の失点を「単語が分からなかった」「文法・構文が取れなかった」「時間内に処理できなかった」に分けて数えてください。語彙が原因なら頻出語の復習、構文が原因なら文の構造を取る練習、処理速度が原因なら時間を区切った演習と、打つ手が変わります。</p><p>社会人は学習時間が限られるため、教材を増やすより1冊を繰り返して失点の分類が変わるかを見るほうが効率的です。英検との並行を考える場合は<a href=\"/study-guides/shakaijin-eiken-benkyo/\">社会人の英検勉強</a>の級の選び方も確認してください。</p>"),
 "manabinaoshi-chugaku-sugaku": (
   "戻る範囲の決め方：計算・方程式・関数の順で診断する",
   "<p>中学数学の学び直しでは、最初に計算（分数・正負の数・文字式）が正確にできるかを確認してください。ここが不安定だと、方程式も関数も「分かっているのに答えが合わない」状態になります。計算が安定したら一次方程式・連立方程式、次に関数（比例・反比例・一次関数・二次関数）のグラフと式の対応へ進む順番が標準です。</p><p>図形は証明の書き方でつまずく人が多いため、合同条件などの用語と、根拠を並べる型を先に確認すると入りやすくなります。高校数学への接続を考える場合は、計算の正確さを<a href=\"/study-guides/keisan-miss-herasu/\">計算ミスを減らす方法</a>で先に固めてください。</p>"),
 "manabinaoshi-kokugo": (
   "読解の戻し方：段落ごとの一文要約から始める",
   "<p>国語の学び直しは、長文をいきなり解くより、段落ごとに「この段落は何を言っているか」を一文で書く練習から始めるのが有効です。要約が書けない段落は、指示語の指す内容か接続語の働きが取れていないことが多く、そこを特定できれば対策が絞れます。</p><p>漢字と語彙は、読解と並行して短い時間で毎日触れる形が定着します。古文・漢文まで戻る場合は、現代語訳を先に読んで内容をつかんでから原文に戻ると挫折が減ります。古文の主語の取り方は<a href=\"/study-guides/kobun-shugo-hakaku/\">古文の主語把握のコツ</a>を確認してください。</p>"),
 "manabinaoshi-chugaku-eigo": (
   "文法の戻し順：be動詞と一般動詞の区別が土台になる",
   "<p>中学英語の学び直しで最初に固めるのは、be動詞と一般動詞の区別と、疑問文・否定文の作り方です。ここが曖昧だと、過去形・進行形・受け身など後続の単元がすべて「暗記」に見えてしまいます。次に不定詞・動名詞・比較・関係代名詞へ進み、各単元で英作文を数問書くと定着が早まります。</p><p>単語は例文の中で覚える形にし、音読を組み合わせてください。社会人の学び直し全体の計画は<a href=\"/study-guides/shakaijin-benkyo-jikan/\">社会人の勉強時間の作り方</a>と合わせて立てると続きます。</p>"),
 "tsushinsei-screening-junbi": (
   "スクーリング当日の確認事項：出席条件と持ち物を前日に固める",
   "<p>通信制高校のスクーリングは、学校ごとに必要な出席日数と、欠席時の振替の扱いが違います。まず自分の在籍校の規定で、科目ごとの必要回数と、体調不良で欠席した場合の手続きを確認してください。当日はレポートや教科書など指定の持ち物があることが多く、前日に一覧で確認するのが安全です。</p><p>スクーリングの日程は大学受験の模試や出願時期と重なることがあるため、年間予定が出た時点で受験計画に組み込んでください。単位と評定の扱いは<a href=\"/study-guides/tsushinsei-tanni-hyotei/\">通信制高校の単位・評定</a>で確認できます。</p>"),
 "suimin-jikan-benkyo": (
   "夜型を朝型へ寄せる手順：一度に変えず起床時刻から固定する",
   "<p>睡眠と勉強の両立では、就寝時刻より起床時刻を先に固定するのが現実的です。起きる時刻が安定すると、眠くなる時刻も後からそろってきます。一度に2時間早めるのではなく、数日ごとに少しずつ寄せてください。休日に大きく寝だめすると月曜のリズムが崩れるため、平日との差は小さく保つのが目安です。</p><p>夜の学習は暗記の確認など軽い作業に回し、重い演習は頭の働く時間帯に置くと、睡眠を削らなくても量が確保できます。スマホの扱いは<a href=\"/study-guides/sumaho-jikan-herasu/\">スマホの時間を減らす方法</a>も合わせて確認してください。</p>"),
 "shakaijin-daigakuin-juken": (
   "研究計画書の骨格：問い・先行研究・方法の3点がそろうか",
   "<p>社会人の大学院受験では、研究計画書の出来が合否を大きく左右します。骨格は「何を明らかにしたいか（問い）」「すでに何が分かっているか（先行研究）」「どう調べるか（方法）」の3点です。実務経験は問いの動機として強みになりますが、経験談のままで終わらせず、検証可能な問いへ変換することが必要です。</p><p>英語と小論文は研究科ごとに形式が違うため、募集要項で試験科目と配分を先に確認してください。志望する研究室の教員の論文を数本読んでおくと、面接での受け答えも具体的になります。文章の構成の基礎は<a href=\"/study-guides/shoronbun-jikan-haibun/\">小論文の時間配分と構成の作り方</a>が参考になります。</p>"),
 "shakaijin-shikaku-ryoritsu": (
   "基礎科目と専門科目の配分：落とせない科目から固める",
   "<p>資格勉強と仕事の両立では、科目の配分を「合格に必要な最低点を落とせない科目」から決めてください。得意科目を伸ばすより、足切りや科目ごとの基準に引っかからない状態を作るほうが先です。基礎科目は短い固定枠で毎日触れ、専門科目は週末にまとめて演習する形が続きやすくなります。</p><p>試験日から逆算して、過去問演習に入る時期を先に決めておくことも重要です。インプットだけが進んで演習が直前になるのが、社会人の資格勉強で最も多い失敗です。時間の作り方は<a href=\"/study-guides/shakaijin-benkyo-jikan/\">社会人の勉強時間の作り方</a>を確認してください。</p>"),
 "kou3-natsu-benkyo": (
   "夏の終わりの点検：演習量ではなく復習の消化率を見る",
   "<p>高3の夏は演習量に目が向きがちですが、点検すべきは解いた問題の復習が消化できているかです。間違えた問題を分類し、同じ型で再び落としていないかを確認してください。復習が追いつかない量の演習は、解いた安心感だけが残ります。</p><p>志望校の過去問に入る時期は、基礎の穴が科目ごとに特定できてからで十分です。夏の後半に一度、科目ごとの到達度を並べて秋の配分を決め直してください。春からの流れは<a href=\"/study-guides/kou3-haru-benkyo/\">高3の春の勉強法</a>とつなげて確認できます。</p>"),
 "manabinaoshi-rika-kiso": (
   "理科基礎の選び方：計算の重さと暗記の重さで比べる",
   "<p>理科基礎4科目（物理基礎・化学基礎・生物基礎・地学基礎）の選び方は、得意不得意の印象より、計算の比重と暗記の比重で比べるほうが確実です。物理基礎と化学基礎は計算と法則の理解、生物基礎と地学基礎は用語と仕組みの理解が中心になります。志望校の指定科目がある場合は、まずその条件を確認してください。</p><p>学び直しの場合は、高校時代に触れた科目から戻ると入りが早くなります。1科目を短期間で一周してから2科目目に入る順番が、並行して薄く進めるより定着します。</p>"),
 "tsushinsei-tennyu-hennyu": (
   "転入・編入の手続きで先に確認する3点",
   "<p>通信制高校への転入・編入では、①前籍校で修得した単位がどこまで引き継がれるか、②卒業までに必要な残り単位と在籍期間、③レポートとスクーリングの年間日程、の3点を入学前に確認してください。単位の引き継ぎは学校の判断による部分があり、卒業時期の見通しが変わります。</p><p>大学受験を考えている場合は、卒業見込みの時期と出願資格の関係も合わせて確認が必要です。単位と評定の扱いは<a href=\"/study-guides/tsushinsei-tanni-hyotei/\">通信制高校の単位・評定</a>、推薦・総合型への接続は<a href=\"/study-guides/tsushinsei-sogogata-suisen/\">通信制高校から総合型・学校推薦型選抜</a>を確認してください。</p>"),
 "futoko-online-text-jugyo": (
   "テキスト中心の指導が合う条件と、合わない条件",
   "<p>通話なし・テキスト中心のオンライン授業は、声を出すことや顔を見せることへの負担が大きい時期に、学習の接点を切らさない方法として有効です。答案や質問を文字でやり取りするため、考える時間を自分のペースで取れるのも利点です。</p><p>一方、つまずきの原因をその場で掘り下げる対話や、口頭での説明練習が必要な場面では、通話や対面のほうが速いこともあります。形式は固定せず、状態に合わせて段階的に広げる前提で選んでください。不登校からの進学全体の進め方は<a href=\"/futoko/\">不登校の子の学習支援</a>で確認できます。医療・診断・療育の専門性は扱わず、学習支援の範囲で対応します。</p>"),
 "kou3-haru-benkyo": (
   "4〜6月の点検：模試の失点を科目配分の根拠にする",
   "<p>高3の春は、部活の引退や行事で学習量が不安定になる時期です。この時期の模試は点数そのものより、失点の内訳（基礎の穴・時間不足・ケアレスミス）を科目ごとに分けて、夏の配分の根拠にしてください。基礎の穴が特定できた科目から先に埋めるのが、夏の演習量を活かす前提になります。</p><p>過去問の開始条件は、志望校の形式を一度通して解ける基礎がそろったかどうかで判断します。早すぎる過去問は、解けない問題の確認で終わりがちです。夏の進め方は<a href=\"/study-guides/kou3-natsu-benkyo/\">高3の夏休みの勉強法</a>へつなげてください。</p>"),
 "tsushinsei-tanni-hyotei": (
   "評定の確認手順：推薦・総合型で使う前に学校へ聞くこと",
   "<p>通信制高校の単位と評定は、レポート・スクーリング・テストの組み合わせで決まる学校が多く、評定の付け方は学校ごとに違います。推薦・総合型選抜で評定を使う場合は、自分の評定がどの時点で確定し、出願書類にどう記載されるかを在籍校に確認してください。</p><p>卒業要件の単位数が満たせていても、推薦の出願条件（評定の基準や履修科目）を満たすとは限りません。志望校の募集要項と在籍校の規定を並べて確認するのが安全です。接続の進め方は<a href=\"/study-guides/tsushinsei-sogogata-suisen/\">通信制高校から総合型・学校推薦型選抜</a>を確認してください。</p>"),
 "tsushinsei-report-susumekata": (
   "レポートが滞る原因の切り分け：量・理解・提出管理",
   "<p>通信制高校のレポートが滞るときは、原因を「量が多い」「内容が分からない」「提出期限の管理ができていない」に分けてください。量が原因なら1日あたりの枚数を決めて前倒しする、分からないなら教科書の該当範囲と質問先を先に確認する、管理が原因なら締切を一覧にして週単位で確認する、と対策が分かれます。</p><p>受験勉強と並行する場合は、レポートの締切が集中する時期を先に把握し、その前後の受験学習を軽くしておくと両立しやすくなります。スクーリングの準備は<a href=\"/study-guides/tsushinsei-screening-junbi/\">通信制高校のスクーリング</a>も確認してください。</p>"),
 "futoko-kousotsu-nintei-daigaku": (
   "高卒認定から大学受験へ：出願資格の確認を最初に行う",
   "<p>不登校から高卒認定試験を経て大学受験を目指す場合、最初に確認すべきは志望校の出願資格です。高卒認定の合格で出願できる大学が大半ですが、方式によっては評定など別の条件が付くことがあります。募集要項で出願資格の欄を確認してから、受験科目の計画を立ててください。</p><p>高卒認定の科目は、すでに修得した単位による免除が使える場合があります。免除の可否は証明書類で確認が必要です。進学全体の支援の範囲は<a href=\"/futoko/\">不登校の子の学習支援</a>で確認できます。</p>"),
 "shoronbun-jikan-haibun": (
   "制限時間内の配分の決め方：構成に使う時間を先に確保する",
   "<p>小論文の時間配分は、書き始める前の構成に使う時間を先に確保するのが原則です。設問の要求（何を論じるか・字数・条件）を読み取り、主張と根拠の並びをメモしてから書き始めると、途中で論旨がぶれて書き直す事態を避けられます。字数が多いほど構成の比重は上がります。</p><p>練習では、制限時間のうち構成・執筆・見直しに実際に使った時間を記録してください。見直しの時間が毎回消える場合は、執筆速度ではなく構成の決定が遅いことが原因のことが多いです。添削を受ける場合は<a href=\"/pricing/\">料金・プランのページ</a>で単発添削の条件を確認してください。</p>"),
 "tsushinsei-sogogata-suisen": (
   "書類準備の逆算：評定・活動記録・志望理由書の順番",
   "<p>通信制高校から総合型・学校推薦型選抜を受ける場合、書類の準備は出願時期から逆算してください。評定の確定時期、活動記録として使える実績の整理、志望理由書の下書きと推敲は、それぞれ必要な期間が違います。特に志望理由書は、志望校の教育内容と自分の経験を結びつける作業に時間がかかります。</p><p>出願条件は大学・方式ごとに違うため、募集要項で評定基準や必要書類を確認してから計画を立ててください。対策全体の主受けは<a href=\"/specialty/suisen/\">推薦入試の塾（小論文・面接対策）</a>、単位と評定の扱いは<a href=\"/study-guides/tsushinsei-tanni-hyotei/\">通信制高校の単位・評定</a>で確認できます。</p>"),
 "kobun-shugo-hakaku": (
   "主語が取れないときの確認順：敬語・助動詞・省略の型",
   "<p>古文で主語が取れないときは、まず敬語の向きを確認してください。尊敬語は動作の主体が高い人物、謙譲語は動作の相手が高い人物を示すため、登場人物の上下関係から主語が絞れます。次に助動詞や助詞の省略の型、最後に前後の文脈の順で確認すると、感覚に頼らずに済みます。</p><p>主語を補いながら現代語訳を書く練習を数題続けると、省略の型が見えてきます。国語全体の戻し方は<a href=\"/study-guides/manabinaoshi-kokugo/\">国語の学び直し</a>、漢文は<a href=\"/study-guides/kanbun-yomikata-taisaku/\">漢文の読み方と対策</a>と並べて進めてください。</p>"),
 "kokugo-jikan-haibun": (
   "配分が崩れる原因の特定：解く順番と見切りの基準",
   "<p>国語の時間配分が崩れる主な原因は、解く順番が決まっていないことと、難しい設問で粘りすぎることです。評論・小説・古文・漢文のうち、自分の得点が安定する順番を模試で試して固定してください。見切りの基準は「本文の該当箇所が見つからないまま一定時間過ぎたら印を付けて次へ」と事前に決めるのが有効です。</p><p>配分の記録は、設問ごとの正誤と合わせて残すと、時間を使ったのに落とした設問が見えます。古文の主語の取り方は<a href=\"/study-guides/kobun-shugo-hakaku/\">古文の主語把握のコツ</a>を確認してください。</p>"),
 "kanbun-yomikata-taisaku": (
   "返り点の次に固めること：句法と漢字の読みの優先順",
   "<p>漢文対策は返り点の読み方を固めた後、頻出の句法（否定・疑問・反語・使役・受身など）と、漢字の読み・意味の取り違えやすいものを優先してください。句法が分かると、未知の文章でも文の骨格が取れるようになります。</p><p>書き下し文を作る練習は、読解の正確さを確認する手段として有効です。古文と並行する場合は<a href=\"/study-guides/kobun-shugo-hakaku/\">古文の主語把握のコツ</a>と合わせて、主語の省略への慣れを作ってください。</p>"),
 "nihonshi-sekaishi-erabikata": (
   "選択の判断材料：暗記の型と他科目との重なり",
   "<p>日本史と世界史の選択は、興味の有無だけでなく暗記の型で比べるのが現実的です。日本史は一つの国の流れを深く追う型、世界史は地域ごとの並行した流れを地図と結びつける型です。地理や政治経済との重なり、志望校の指定科目の有無も判断材料になります。</p><p>どちらを選んでも、通史の流れを先に作ってから用語を詰める順番は共通です。選択に迷う場合は、両方の教科書の目次と年表を見比べ、自分が流れを説明しやすいほうを選んでください。</p>"),
 "futoko-koukosei-benkyo": (
   "単位の確保と大学受験を分けて計画する",
   "<p>不登校の高校生の勉強では、卒業に必要な単位の確保と、大学受験の対策を分けて計画することが大切です。単位はレポートやスクーリングなど学校の規定に沿った作業、受験対策は志望校の科目に沿った学習で、必要な作業が違います。混ぜて考えると、どちらも進んでいない感覚だけが残ります。</p><p>まずは在籍校の規定で卒業要件と現在の修得状況を確認し、そのうえで受験科目の学習を小さな枠から始めてください。支援の範囲は<a href=\"/futoko/\">不登校の子の学習支援</a>で確認できます。医療・診断・療育の専門性は扱いません。</p>"),
 "futoko-chugakusei-benkyo": (
   "遅れの戻し方：学年ではなく単元のつながりで戻る",
   "<p>不登校の中学生の勉強は、学年の遅れをまとめて取り戻そうとせず、単元のつながりで戻るのが現実的です。数学なら計算から方程式へ、英語なら文法の土台から長文へ、という順番で、現在地を単元ごとに確認してください。教科ごとに進み具合が違うのが普通です。</p><p>高校受験への接続を考える場合は、内申の扱いと当日の学力検査の比重を、志望する高校の選抜方法で確認してください。支援の範囲は<a href=\"/futoko/\">不登校の子の学習支援</a>で確認できます。</p>"),
}
for slug, (heading, body) in THIN.items():
    insert_section(f"/study-guides/{slug}/", f"thin-{slug}",
                   f'<section id="r397c-thin"><h2>{heading}</h2>{body}</section>')

print(f"changed={len(changed)} skipped={len(skipped)}")
for u in changed:
    print(" ", u)
