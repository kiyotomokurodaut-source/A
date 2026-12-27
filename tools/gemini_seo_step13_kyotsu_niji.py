#!/usr/bin/env python3
"""Step 13 (共通テスト全教科 ＋ 国公立二次試験 抜本SEO/AIO/CVR強化, idempotent):
- 13-A: Enhance all 37 共通テスト cluster pages (`/kyotsu/` 13 + `/kyotsu-taisaku/` 12
        + `/kyotsu-daimon/` 12) + 5 理科基礎/共テ主要 `/study-guides/` pages with:
        (1) full 12-subject horizontal link mesh (英語・数学・現代文・古文・漢文・
            日本史・世界史・地理・公共倫理・公共政経・理科/理科基礎・情報I),
        (2) 3 free tools + `/juku/toriaezu-juku/` links,
        (3) page-specific prefilled official LINE (@670gzfpd) CTA.
- 13-B: Add reverse links from `/data/kyotsu-heikinten/` to all 12 `/kyotsu/` subject
        pages + `/study-guides/kyotsu-rika-kiso/`.
- 13-C: Enhance all 47 国公立二次試験・記述添削 cluster pages (`/kokuritsu-koryaku/` 20
        + `/kijutsu/` 14 + 東大/京大/一橋/東京科学大 科目別 `/specialty/` 10
        + `/online-juku/kokkoritsu/`, `/online-juku/kyutei/`, `/online-juku/tensaku/`)
        with a unified 国公立二次・記述添削 navigation mesh (東大・京大・一橋国語/社会/数学/英語・
        東京科学大・旧帝大・記述添削の型), single-essay correction (1答案3,000円) &
        45-min free consultation LINE CTA, and explicit note that 大学二次試験の理科は対象外.
- 13-D: Register `/kokuritsu-koryaku/`, `/kijutsu/`, `/kyotsu-taisaku/`, `/kyotsu-daimon/`,
        and `/study-guides/kyotsu-rika-kiso/` in `build.py` (`llms.txt` < 50,000B).
"""
import pathlib
import re
import urllib.parse

ROOT = pathlib.Path("public")
BUILD_PY = pathlib.Path("build.py")

KYOTSU_SUBJECT_LINKS = (
    '<a href="/kyotsu/">共通テスト12科目一覧</a> ／ '
    '<a href="/kyotsu/eigo/">英語</a> ／ '
    '<a href="/kyotsu/suugaku/">数学（ⅠA・ⅡBC）</a> ／ '
    '<a href="/kyotsu/gendaibun/">現代文</a> ／ '
    '<a href="/kyotsu/kobun/">古文</a> ／ '
    '<a href="/kyotsu/kanbun/">漢文</a> ／ '
    '<a href="/kyotsu/nihonshi/">日本史</a> ／ '
    '<a href="/kyotsu/sekaishi/">世界史</a> ／ '
    '<a href="/kyotsu/chiri/">地理</a> ／ '
    '<a href="/kyotsu/rinri/">公共・倫理</a> ／ '
    '<a href="/kyotsu/seikei/">公共・政治経済</a> ／ '
    '<a href="/kyotsu/rika/">理科</a> ／ '
    '<a href="/study-guides/kyotsu-rika-kiso/">理科基礎</a> ／ '
    '<a href="/kyotsu/joho/">情報Ⅰ</a>'
)

NIJI_LINKS = (
    '<a href="/specialty/todai/">東大二次</a>（'
    '<a href="/specialty/todai-eigo/">英語</a>・'
    '<a href="/specialty/todai-sugaku/">数学</a>・'
    '<a href="/specialty/todai-kokugo/">国語</a>） ／ '
    '<a href="/specialty/kyodai/">京大二次</a>（<a href="/online-juku/kyodai/">京大コース</a>） ／ '
    '<a href="/kokuritsu-koryaku/hitotsubashi-kokugo/">一橋国語</a>・'
    '<a href="/kokuritsu-koryaku/hitotsubashi-shakai/">一橋社会</a>・'
    '<a href="/kokuritsu-koryaku/hitotsubashi-sugaku/">一橋数学</a>・'
    '<a href="/kokuritsu-koryaku/hitotsubashi-eigo/">一橋英語</a> ／ '
    '<a href="/kokuritsu-koryaku/isct-sugaku/">東京科学大数学</a>・'
    '<a href="/kokuritsu-koryaku/isct-eigo/">東京科学大英語</a> ／ '
    '<a href="/kokuritsu-koryaku/">旧帝大・難関国公立攻略一覧</a> ／ '
    '<a href="/kijutsu/">記述・論述の型（全14テーマ）</a> ／ '
    '<a href="/online-juku/kokkoritsu/">国公立合格コース</a> ／ '
    '<a href="/online-juku/tensaku/">記述添削専門コース</a>'
)


def _page_title(txt: str, fallback: str) -> str:
    m = re.search(r"<title>(.*?)</title>", txt, re.S)
    if not m:
        return fallback
    t = re.sub(r"\s+", " ", m.group(1)).strip()
    return t.split("｜")[0].strip() or fallback


def step13a_kyotsu_cluster() -> int:
    targets = []
    for d in ("kyotsu", "kyotsu-taisaku", "kyotsu-daimon"):
        targets.extend(sorted((ROOT / d).rglob("index.html")))
    for extra in (
        "study-guides/kyotsu-rika-kiso/index.html",
        "study-guides/kyotsu-rika/index.html",
        "study-guides/rika-kiso-juku/index.html",
        "study-guides/rika-kiso-erabikata/index.html",
        "study-guides/manabinaoshi-rika-kiso/index.html",
    ):
        fp = ROOT / extra
        if fp.exists():
            targets.append(fp)

    updated = 0
    for fp in targets:
        orig = fp.read_text(encoding="utf-8")
        if 'id="kyotsu-subject-hub-nav"' in orig:
            continue
        rel = "/" + str(fp.relative_to(ROOT)).replace("index.html", "")
        short_title = _page_title(orig, "共通テスト対策")
        is_rika = "rika" in rel
        rika_note = (
            "※黒田塾では共通テスト・大学受験基礎の理科まで対応しています（大学二次試験の理科は対象外）。"
            if is_rika
            else "英語・数学・国語・地歴公民・共通テスト理科基礎まで、志望校の配点から逆算して1対1で対策します（大学二次試験の理科は対象外）。"
        )
        msg = urllib.parse.quote(
            f"「{short_title}」のページを見ました。志望校と共通テストの目標点・現状を伝えるので、対策の順番を相談したいです。［サイト:{rel}］"
        )
        block = (
            '<section id="kyotsu-subject-hub-nav">'
            '<h2>共通テスト全教科の対策・平均点データ・無料ツール</h2>'
            f'<p class="s58-island">{rika_note}</p>'
            f'<p>他教科の共通テスト対策：{KYOTSU_SUBJECT_LINKS}</p>'
            '<ul>'
            '<li><a href="/data/kyotsu-heikinten/">共通テスト平均点 2026・2025年度の科目別比較（CSV/JSON対応）</a>：目標点と配点バランスを確認</li>'
            '<li><a href="/tools/benkyo-keikaku/">大学受験の勉強計画表を自動作成（無料ツール）</a>：本番日から週別・日別配分を逆算</li>'
            '<li><a href="/daigaku-juken/sankosho-route/level-betsu/">志望校別参考書ルート（24分野・印刷用ガイド）</a>：共テ〜二次までの順番を整理</li>'
            '<li><a href="/kyotsu-taisaku/">共通テスト対策（文系数学・国語・情報Ⅰ・地歴選択）</a> ／ <a href="/kyotsu-daimon/">大問別の解き方</a> ／ <a href="/kokuritsu-koryaku/">国公立二次試験の大学・科目別攻略</a></li>'
            '<li><a href="/juku/toriaezu-juku/">とりあえず塾を探している人へ（入塾金0円・45分無料相談）</a></li>'
            '</ul>'
            f'<p>共通テストの配点設計や科目別の伸び悩みは、'
            f'<a href="https://line.me/R/oaMessage/%40670gzfpd/?{msg}" target="_blank" rel="noopener" data-line-cta="kyotsu-{rel.strip("/").replace("/", "-")}">公式LINE（@670gzfpd）で無料相談する</a>'
            '（45分無料面談・テキスト相談のみOK・原則24時間以内に代表の黒田が返信）からそのままご相談ください。</p>'
            '</section>'
        )
        if "</main>" in orig:
            fp.write_text(orig.replace("</main>", block + "\n</main>", 1), encoding="utf-8")
            updated += 1
    return updated


def step13b_heikinten_reverse_links() -> int:
    fp = ROOT / "data/kyotsu-heikinten/index.html"
    if not fp.exists():
        return 0
    orig = fp.read_text(encoding="utf-8")
    if 'id="kyotsu-all-subjects-links"' in orig:
        return 0
    block = (
        '<section class="ks-pane" id="kyotsu-all-subjects-links">'
        '<h2>共通テスト全教科の対策ページ（英語・数学・国語・社会・理科基礎・情報Ⅰ）</h2>'
        '<p>平均点の推移を確認したら、各教科の時間配分と大問別の解き方をあわせて確認できます。</p>'
        f'<div class="ks-links">{KYOTSU_SUBJECT_LINKS.replace(" ／ ", "")}'
        '<a href="/kyotsu-taisaku/">共テ科目別対策</a>'
        '<a href="/kyotsu-daimon/">共テ大問別攻略</a>'
        '<a href="/kokuritsu-koryaku/">国公立二次試験攻略</a>'
        '</div></section>'
    )
    if "</main>" in orig:
        fp.write_text(orig.replace("</main>", block + "\n</main>", 1), encoding="utf-8")
        return 1
    return 0


def step13c_kokuritsu_niji_cluster() -> int:
    targets = []
    for d in ("kokuritsu-koryaku", "kijutsu"):
        targets.extend(sorted((ROOT / d).rglob("index.html")))
    for extra in (
        "specialty/todai-eigo/index.html",
        "specialty/todai-sugaku/index.html",
        "specialty/todai-kokugo/index.html",
        "specialty/todai-bunkei/index.html",
        "specialty/todai-bunkei-eigo/index.html",
        "specialty/kyodai-keizai-sugaku/index.html",
        "specialty/hitotsubashi-shogaku-sugaku/index.html",
        "specialty/hitotsubashi-shoronbun/index.html",
        "specialty/tokyo-kagaku-sugaku/index.html",
        "specialty/kyodai-juku/index.html",
        "online-juku/kokkoritsu/index.html",
        "online-juku/kyutei/index.html",
        "online-juku/tensaku/index.html",
    ):
        fp = ROOT / extra
        if fp.exists():
            targets.append(fp)

    updated = 0
    for fp in targets:
        orig = fp.read_text(encoding="utf-8")
        if 'id="kokuritsu-niji-hub-nav"' in orig:
            continue
        rel = "/" + str(fp.relative_to(ROOT)).replace("index.html", "")
        short_title = _page_title(orig, "国公立二次試験対策")
        msg = urllib.parse.quote(
            f"「{short_title}」のページを見ました。志望大学・学部と今の記述答案の課題を伝えるので、二次試験対策・添削の進め方を相談したいです。［サイト:{rel}］"
        )
        block = (
            '<section id="kokuritsu-niji-hub-nav">'
            '<h2>国公立二次試験（東大・京大・一橋・東京科学大・旧帝大）の記述対策・答案添削</h2>'
            '<p class="s58-island">東大教育学部卒の代表・黒田清友が、英語・数学・国語・地歴論述・小論文の二次記述答案を1対1で直接添削します（大学二次試験の理科は対象外）。単発添削1答案3,000円から試せます。</p>'
            f'<p>難関国公立の二次対策ハブ：{NIJI_LINKS}</p>'
            '<ul>'
            '<li><a href="/daigaku-juken/sankosho-route/level-betsu/">志望校別参考書ルート（旧帝大・東京一工対応・24分野）</a>：二次記述までの参考書と終了条件</li>'
            '<li><a href="/tools/benkyo-keikaku/">大学受験の勉強計画表を自動作成（無料ツール）</a>：共テ〜二次本番までの逆算スケジュール</li>'
            '<li><a href="/data/kyotsu-heikinten/">共通テスト平均点 2026・2025年度の科目別比較</a> ／ <a href="/kyotsu/">共通テスト全12科目対策</a></li>'
            '<li><a href="/juku/toriaezu-juku/">とりあえず塾を探している人へ（入塾金0円・季節講習別建てなし・45分無料相談）</a></li>'
            '</ul>'
            f'<p>過去問の添削や二次配点に合わせた計画づくりは、'
            f'<a href="https://line.me/R/oaMessage/%40670gzfpd/?{msg}" target="_blank" rel="noopener" data-line-cta="niji-{rel.strip("/").replace("/", "-")}">公式LINE（@670gzfpd）で無料相談する</a>'
            '（答案の写真を送っての相談も可・無理な勧誘なし・原則24時間以内に返信）からご相談ください。</p>'
            '</section>'
        )
        if "</main>" in orig:
            fp.write_text(orig.replace("</main>", block + "\n</main>", 1), encoding="utf-8")
            updated += 1
    return updated


def step13d_update_build_llms() -> int:
    orig = BUILD_PY.read_text(encoding="utf-8")
    txt = orig
    if "/kokuritsu-koryaku/" in txt and "国公立二次・共テ全教科" in txt:
        return 0

    old_line = (
        '            f"- [テーマ別・大学別ガイド一覧]({SITE}/site-map/): '
        '英検・共テ利用、中高一貫、宅浪・一浪、推薦・小論文・面接、2027年度データほか（全URLはllms-full.txt）。",\n'
    )
    new_lines = (
        '            f"- [国公立二次・共テ全教科]({SITE}/kokuritsu-koryaku/): '
        '東大・京大・一橋国語/社会/数学/英語・東京科学・旧帝大、記述（/kijutsu/）、共テ（/kyotsu-taisaku/・/kyotsu-daimon/・/study-guides/kyotsu-rika-kiso/）。",\n'
        '            f"- [全一覧]({SITE}/site-map/): 英検・推薦・小論文ほか（全URLはllms-full.txt）。",\n'
    )
    assert old_line in txt, "old_line not found in build.py"
    txt = txt.replace(old_line, new_lines, 1)
    BUILD_PY.write_text(txt, encoding="utf-8")
    return 1


def main() -> None:
    c_a = step13a_kyotsu_cluster()
    c_b = step13b_heikinten_reverse_links()
    c_c = step13c_kokuritsu_niji_cluster()
    c_d = step13d_update_build_llms()
    print(f"Step 13 (kyotsu={c_a}, heikinten_rev={c_b}, kokuritsu_niji={c_c}, build_llms={c_d})")


if __name__ == "__main__":
    main()
