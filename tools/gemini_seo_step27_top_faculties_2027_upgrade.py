#!/usr/bin/env python3
"""
Step 27 (主要21大学・全主力学部ページの2027年度仕様書準拠アップグレード＋/data/*-2027/双方向統合, idempotent):
- 27-A: Across all 21 flagship universities (早慶・MARCH・関関同立・上智・旧帝大・一橋・東京科学),
        upgrade every faculty page in /specialty/ with:
        - Clean 【2027年度】 front-loaded title & og:title (strictly <= 42 chars, 0 duplicates)
        - Spec-compliant 2027 Faculty Data & Strategy Section linking directly to:
          * Exact university 2027 data DB (/data/{univ}-2027/)
          * Auto-matched /kakomon-db/ faculty-subject pages
          * /nijishiken/{univ}/ (for national top 10) or /specialty/sokei-juku/ (for 早慶)
          * 4-axis verification checklist table (方式・配点 / 共テ利用 / 合格最低点推移 / 併願・穴場指標)
          * Empty 2027-02 exam review slot (速報枠) ready for Feb exam day
- 27-B: Wire all 21 /data/{univ}-2027/ pages reciprocally back to /specialty/{univ}/ and
        /nijishiken/{univ}/ (or /specialty/sokei-juku/) so link equity flows both ways.
Idempotent: running twice produces 0 diffs.
"""
import os
import pathlib
import re

ROOT = pathlib.Path("public")
SPEC = ROOT / "specialty"
DATA = ROOT / "data"
KAKO = ROOT / "kakomon-db"

# (prefixes_tuple, univ_name, data_slug, spec_hub, extra_hub_url, extra_hub_label, exam_date_label)
UNIV_CONFIGS = [
    (("waseda-",), "早稲田大学", "waseda-2027", "/specialty/waseda/", "/specialty/sokei-juku/", "早慶 塾 オンライン個別指導", "2027年2月中旬"),
    (("keio-",), "慶應義塾大学", "keio-2027", "/specialty/keio/", "/specialty/sokei-juku/", "早慶 塾 オンライン個別指導", "2027年2月中旬"),
    (("meiji-",), "明治大学", "meiji-2027", "/specialty/meiji/", "/online-juku/march/", "MARCH対策オンライン個別指導", "2027年2月上旬〜中旬"),
    (("aoyama-",), "青山学院大学", "aoyama-2027", "/specialty/aoyama-gakuin/", "/online-juku/march/", "MARCH対策オンライン個別指導", "2027年2月上旬〜中旬"),
    (("rikkyo-",), "立教大学", "rikkyo-2027", "/specialty/rikkyo/", "/online-juku/march/", "MARCH対策オンライン個別指導", "2027年2月上旬"),
    (("chuo-",), "中央大学", "chuo-2027", "/specialty/chuo/", "/online-juku/march/", "MARCH対策オンライン個別指導", "2027年2月上旬〜中旬"),
    (("hosei-",), "法政大学", "hosei-2027", "/specialty/hosei/", "/online-juku/march/", "MARCH対策オンライン個別指導", "2027年2月上旬〜中旬"),
    (("doshisha-",), "同志社大学", "doshisha-2027", "/specialty/doshisha/", "/online-juku/kankandoritsu/", "関関同立対策オンライン個別指導", "2027年2月上旬"),
    (("ritsumeikan-",), "立命館大学", "ritsumeikan-2027", "/specialty/ritsumeikan/", "/online-juku/kankandoritsu/", "関関同立対策オンライン個別指導", "2027年2月上旬"),
    (("kwansei-",), "関西学院大学", "kwansei-2027", "/specialty/kwansei-gakuin/", "/online-juku/kankandoritsu/", "関関同立対策オンライン個別指導", "2027年2月上旬"),
    (("kansai-",), "関西大学", "kansai-2027", "/specialty/kansai/", "/online-juku/kankandoritsu/", "関関同立対策オンライン個別指導", "2027年2月上旬"),
    (("sophia-",), "上智大学", "sophia-2027", "/specialty/sophia/", "/daigaku-juken/sankosho-route/level-betsu/", "レベル別 参考書ルート一覧", "2027年2月上旬"),
    (("todai-",), "東京大学", "todai-2027", "/specialty/todai/", "/nijishiken/todai/", "東京大学 2次試験対策【2027年度】", "2027年2月25日・26日"),
    (("kyodai-",), "京都大学", "kyodai-2027", "/specialty/kyodai/", "/nijishiken/kyodai/", "京都大学 2次試験対策【2027年度】", "2027年2月25日・26日"),
    (("hitotsubashi-",), "一橋大学", "hitotsubashi-2027", "/specialty/hitotsubashi/", "/nijishiken/hitotsubashi/", "一橋大学 2次試験対策【2027年度】", "2027年2月25日・26日"),
    (("tokyo-kagaku-",), "東京科学大学", "isct-2027", "/specialty/tokyo-kagaku/", "/nijishiken/tokyo-kagaku/", "東京科学大学 2次試験対策【2027年度】", "2027年2月25日・26日"),
    (("osaka-",), "大阪大学", "osaka-2027", "/specialty/osaka/", "/nijishiken/osaka/", "大阪大学 2次試験対策【2027年度】", "2027年2月25日・26日"),
    (("tohoku-",), "東北大学", "tohoku-2027", "/specialty/tohoku/", "/nijishiken/tohoku/", "東北大学 2次試験対策【2027年度】", "2027年2月25日・26日"),
    (("nagoya-",), "名古屋大学", "nagoya-2027", "/specialty/nagoya/", "/nijishiken/nagoya/", "名古屋大学 2次試験対策【2027年度】", "2027年2月25日・26日"),
    (("kyushu-",), "九州大学", "kyushu-2027", "/specialty/kyushu/", "/nijishiken/kyushu/", "九州大学 2次試験対策【2027年度】", "2027年2月25日・26日"),
    (("hokudai-",), "北海道大学", "hokudai-2027", "/specialty/hokudai/", "/nijishiken/hokudai/", "北海道大学 2次試験対策【2027年度】", "2027年2月25日・26日"),
]

# Non-faculty suffixes/substrings to skip (subject pages, parent hubs, prefecture, cost/parent advice, other univs)
SKIP_SUBSTRINGS = (
    "-eigo", "-sugaku", "-kokugo", "-shakai", "-nihonshi", "-sekaishi", "-chiri", "-shoronbun",
    "-suisen", "-kyotsu", "-hiyo", "-hiyou", "-oya-", "-hantai", "-juku", "-ken", "-fu",
    "meiji-gakuin", "osaka-kouritsu", "osaka-keizai", "osaka-ika", "osaka-kogyo", "osaka-shogyo",
    "osaka-gakuin", "osaka-kyoiku", "nagoya-shiritsu", "nagoya-gakuin", "nagoya-gaikokugo",
    "kyushu-okinawa", "tohoku-gakuin", "tohoku-fukushi", "kansai-gaikokugo", "kansai-ika",
    "chuo-gakuin", "todai-bunkei", "kyodai-juku",
)


def _replace_title_and_og(html: str, new_title: str) -> str:
    html = re.sub(r"<title>.*?</title>", f"<title>{new_title}</title>", html, count=1, flags=re.S)
    html = re.sub(r'(<meta[^>]+property="og:title"[^>]+content=")[^"]*(")', rf"\g<1>{new_title}\g<2>", html)
    html = re.sub(r'(<meta[^>]+content=")[^"]*("[^>]+property="og:title")', rf"\g<1>{new_title}\g<2>", html)
    return html


def main():
    # Collect all existing titles to prevent duplicates
    used_titles = set()
    for p in ROOT.rglob("*.html"):
        m = re.search(r"<title>(.*?)</title>", p.read_text(encoding="utf-8", errors="ignore"), re.S)
        if m:
            used_titles.add(m.group(1).strip())

    kako_dirs = sorted([d.name for d in KAKO.iterdir() if d.is_dir()]) if KAKO.is_dir() else []

    fac_wired = 0
    fac_titles_upgraded = 0
    data_wired = 0
    marker_fac = "<!-- gemini-step27-faculty:start -->"
    marker_data = "<!-- gemini-step27-data:start -->"

    for prefixes, univ_name, data_slug, spec_hub, extra_url, extra_label, exam_date in UNIV_CONFIGS:
        data_url = f"/data/{data_slug}/"
        data_exists = (DATA / data_slug / "index.html").is_file()

        # 27-A: Upgrade all matching faculty pages
        for d in sorted(SPEC.iterdir()):
            if not d.is_dir():
                continue
            slug = d.name
            if not any(slug.startswith(p) for p in prefixes):
                continue
            if any(bad in slug for bad in SKIP_SUBSTRINGS):
                continue
            fp = d / "index.html"
            if not fp.is_file():
                continue
            html = fp.read_text(encoding="utf-8")
            changed = False

            # Title upgrade: add 【2027年度】 cleanly if <= 42 chars and not already present
            m_t = re.search(r"<title>(.*?)</title>", html, re.S)
            if m_t:
                old_t = m_t.group(1).strip()
                if "2027" not in old_t:
                    base = old_t.split("｜")[0].strip()
                    if not base.endswith("対策"):
                        base = base + "対策"
                    cand = f"{base}｜配点・最低点から逆算【2027年度】"
                    if len(cand) > 42:
                        cand = f"{base}｜配点と勉強法【2027年度】"
                    if len(cand) <= 42 and cand not in used_titles:
                        used_titles.discard(old_t)
                        used_titles.add(cand)
                        html = _replace_title_and_og(html, cand)
                        fac_titles_upgraded += 1
                        changed = True

            if marker_fac not in html:
                # Auto-match /kakomon-db/ pages for this faculty
                matched_kako = [k for k in kako_dirs if k.startswith(slug + "-")][:4]
                kako_links_html = "".join(
                    f'<li><a href="/kakomon-db/{k}/">過去問DB：{k}</a></li>'
                    for k in matched_kako
                )
                data_cell = f'<a href="{data_url}">{univ_name} 2027年度データDB（配点・最低点・倍率）</a>' if data_exists else f'<a href="/data/">配点・最低点データDB一覧</a>'
                extra_cell = f'<a href="{extra_url}">{extra_label}</a>' if (ROOT / extra_url.strip("/") / "index.html").is_file() else f'<a href="{spec_hub}">{univ_name}総合ハブ</a>'
                block = (
                    f"\n{marker_fac}\n"
                    '<section class="card" data-gemini-step="27-faculty" style="margin:1.75rem 0;padding:1.25rem;border:1px solid #cbd5e1;border-radius:12px;background:#fff;">'
                    f'<h2 style="font-size:1.15rem;margin:0 0 .5rem;">【2027年度】配点・合格最低点・併願チェック表と速報枠</h2>'
                    '<div style="overflow-x:auto;margin:.6rem 0 1rem;"><table style="width:100%;border-collapse:collapse;background:#fff;font-size:.9rem;">'
                    '<thead><tr>'
                    '<th style="padding:.5rem .65rem;border:1px solid #cbd5e1;background:#f1f5f9;text-align:left;">確認項目</th>'
                    '<th style="padding:.5rem .65rem;border:1px solid #cbd5e1;background:#f1f5f9;text-align:left;">2027年度の確認先・逆算ポイント</th>'
                    '</tr></thead><tbody>'
                    f'<tr><td style="padding:.5rem .65rem;border:1px solid #cbd5e1;"><strong>1. 募集人員・配点・最低点推移</strong></td><td style="padding:.5rem .65rem;border:1px solid #cbd5e1;">{data_cell}（最新要項と照合）</td></tr>'
                    f'<tr><td style="padding:.5rem .65rem;border:1px solid #cbd5e1;"><strong>2. 共通テスト利用・ボーダー</strong></td><td style="padding:.5rem .65rem;border:1px solid #cbd5e1;"><a href="/data/kyotsu-heikinten/">共通テスト平均点・目標点データ</a> ／ <a href="/kyotsu/">共通テスト全科目対策</a></td></tr>'
                    f'<tr><td style="padding:.5rem .65rem;border:1px solid #cbd5e1;"><strong>3. 記述・小論文・数学比率</strong></td><td style="padding:.5rem .65rem;border:1px solid #cbd5e1;"><a href="/data/gyakubiki-kijutsu-hairitsu/">記述比率逆引きDB</a> ／ <a href="/data/gyakubiki-shoronbun-haiten/">小論文配点DB</a></td></tr>'
                    f'<tr><td style="padding:.5rem .65rem;border:1px solid #cbd5e1;"><strong>4. 大学全体・2次／専門対策</strong></td><td style="padding:.5rem .65rem;border:1px solid #cbd5e1;"><a href="{spec_hub}">{univ_name}総合ハブ</a> ／ {extra_cell}</td></tr>'
                    '</tbody></table></div>'
                    + (f'<ul style="margin:.4rem 0 .8rem 1.2rem;line-height:1.8;">{kako_links_html}</ul>' if kako_links_html else "")
                    + '<div style="margin:.8rem 0 0;padding:.85rem 1rem;border:1px dashed #64748b;border-radius:8px;background:#f8fafc;">'
                    f'<p style="margin:0;font-size:.9rem;line-height:1.65;"><strong>2027年度入試（{exam_date}）当日講評・速報枠</strong>：試験終了後、出題傾向・難易度変化と次年度受験生向けの逆算ポイントを本枠へ追記します。</p>'
                    '</div>'
                    '</section>\n<!-- gemini-step27-faculty:end -->\n'
                )
                idx = html.rfind("</main>")
                if idx != -1:
                    html = html[:idx] + block + html[idx:]
                    fac_wired += 1
                    changed = True

            if changed:
                fp.write_text(html, encoding="utf-8")

        # 27-B: Reciprocal link on /data/{univ}-2027/
        if data_exists:
            dfp = DATA / data_slug / "index.html"
            dtxt = dfp.read_text(encoding="utf-8")
            if marker_data not in dtxt:
                extra_link = f' ｜ <a href="{extra_url}">{extra_label}</a>' if (ROOT / extra_url.strip("/") / "index.html").is_file() else ""
                dblock = (
                    f"\n{marker_data}\n"
                    '<p data-gemini-step="27-data" style="margin:1.1rem 0;padding:.85rem 1rem;border-left:4px solid #0f172a;background:#f8fafc;font-size:.95rem;">'
                    f'対策ガイドへ：<a href="{spec_hub}">{univ_name} 学部別・科目別対策ハブ</a>{extra_link} ｜ '
                    '<a href="/tools/benkyo-keikaku/">無料・勉強計画自動生成ツール</a>'
                    '</p>\n<!-- gemini-step27-data:end -->\n'
                )
                didx = dtxt.rfind("</main>")
                if didx != -1:
                    dfp.write_text(dtxt[:didx] + dblock + dtxt[didx:], encoding="utf-8")
                    data_wired += 1

    print(
        f"Step 27 complete: faculties_upgraded={fac_wired}, faculty_titles_2027={fac_titles_upgraded}, "
        f"data_2027_pages_wired={data_wired}"
    )


if __name__ == "__main__":
    main()
