#!/usr/bin/env python3
"""
Step 20:
- Wire all remaining unwired /study-guides/ pages (589 pages -> 100% of 603 covered)
  with topic-aware internal link mesh (especially 72 kyotsu-* guides -> /kyotsu/ + 12 subjects)
  + 3 free tools + prefilled LINE CTA.
- Wire all remaining unwired /specialty/ pages (471 pages -> 100% of 1,416 covered)
  with university-group-aware internal link mesh (日東駒専・産近甲龍・地方国公立・早慶MARCH関関同立横断・愛愛名中・大東亜帝国等)
  + 3 free tools + prefilled LINE CTA.
Idempotent: running twice produces 0 diffs.
"""
import os
import re
from urllib.parse import quote

PUB = "public"
MARKER_START = "<!-- gemini-step20:start -->"
MARKER_END = "<!-- gemini-step20:end -->"
MAIN_RE = re.compile(r"<main\b[^>]*>(.*?)</main>", re.S)

def exists_url(u: str) -> bool:
    p = os.path.join(PUB, u.strip("/"), "index.html")
    return os.path.isfile(p)

def extract_title(html: str) -> str:
    m = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S)
    if m:
        t = re.sub(r"<[^>]+>", "", m.group(1)).strip()
        if t:
            return t[:45]
    m = re.search(r"<title>(.*?)</title>", html, re.S)
    if m:
        return m.group(1).split("｜")[0].split("|")[0].strip()[:45]
    return "受験対策"

def kyotsu_subject_link(slug: str):
    s = slug.lower()
    if any(k in s for k in ("eigo", "reading", "listening", "english")):
        return ("/kyotsu/eigo/", "共通テスト英語の攻略法")
    if any(k in s for k in ("math", "sugaku", "suugaku", "1a", "2b", "2bc")):
        return ("/kyotsu/suugaku/", "共通テスト数学の攻略法")
    if any(k in s for k in ("gendaibun",)):
        return ("/kyotsu/gendaibun/", "共通テスト現代文の攻略法")
    if any(k in s for k in ("kobun",)):
        return ("/kyotsu/kobun/", "共通テスト古文の攻略法")
    if any(k in s for k in ("kanbun",)):
        return ("/kyotsu/kanbun/", "共通テスト漢文の攻略法")
    if any(k in s for k in ("kokugo",)):
        return ("/kyotsu/gendaibun/", "共通テスト現代文・国語対策")
    if any(k in s for k in ("nihonshi",)):
        return ("/kyotsu/nihonshi/", "共通テスト日本史の攻略法")
    if any(k in s for k in ("sekaishi",)):
        return ("/kyotsu/sekaishi/", "共通テスト世界史の攻略法")
    if any(k in s for k in ("chiri",)):
        return ("/kyotsu/chiri/", "共通テスト地理の攻略法")
    if any(k in s for k in ("rika", "butsuri", "kagaku", "seibutsu", "chigaku")):
        return ("/kyotsu/rika/", "共通テスト理科基礎の攻略法")
    if any(k in s for k in ("joho", "jouhou")):
        return ("/kyotsu/joho/", "共通テスト情報Iの攻略法")
    if any(k in s for k in ("rinri",)):
        return ("/kyotsu/rinri/", "共通テスト倫理の攻略法")
    if any(k in s for k in ("seikei", "kokyo", "koukyou", "shakai")):
        return ("/kyotsu/seikei/", "共通テスト公共・政治経済の攻略法")
    return None

def build_block(heading: str, lead: str, links: list, note: str, line_msg: str, self_url: str) -> str:
    dedup = []
    seen = set()
    for url, label in links:
        if url == self_url or url in seen or not exists_url(url):
            continue
        seen.add(url)
        dedup.append((url, label))
    items_html = "".join(
        f'<li><a href="{u}">{lbl}</a></li>' for u, lbl in dedup[:6]
    )
    line_url = f"https://lin.ee/VKV65IQ?text={quote(line_msg)}"
    note_html = f"<p style=\"font-size:.9rem;color:#475569;margin:.5rem 0 0;\">{note}</p>" if note else ""
    return (
        f"\n{MARKER_START}\n"
        f'<section class="card" data-gemini-step="20" style="margin:2rem 0;padding:1.25rem;border:1px solid #e2e8f0;border-radius:12px;background:#f8fafc;">'
        f'<h2 style="font-size:1.15rem;margin:0 0 .5rem;">{heading}</h2>'
        f'<p style="margin:0 0 .75rem;">{lead}</p>'
        f'<ul style="margin:0 0 .9rem 1.2rem;padding:0;line-height:1.8;">{items_html}</ul>'
        f'<p style="margin:.75rem 0 0;"><a class="btn btn-dark" href="{line_url}" target="_blank" rel="noopener">公式LINEで45分無料相談を予約する</a> '
        f'<a href="/pricing/" style="margin-left:.75rem;">料金・プランを確認する</a></p>'
        f"{note_html}"
        f"</section>\n{MARKER_END}\n"
    )

def plan_study_guide(slug: str, title: str, self_url: str) -> str:
    s = slug.lower()
    if s.startswith("kyotsu") or "kyotsu" in s:
        links = [
            ("/kyotsu/", "共通テスト全12科目対策ハブ（英数国社・理科基礎・情報I）"),
            ("/data/kyotsu-heikinten/", "共通テスト平均点・目標点データ一覧"),
            ("/tools/benkyo-keikaku/", "無料・志望校別 勉強計画自動生成ツール"),
            ("/daigaku-juken/sankosho-route/level-betsu/", "レベル別 参考書ルート一覧"),
            ("/kokuritsu-koryaku/", "国公立二次試験・記述対策ガイド"),
        ]
        subj = kyotsu_subject_link(s)
        if subj:
            links.insert(1, subj)
        return build_block(
            "共通テスト対策を本番の得点につなげる関連ガイド・無料ツール",
            "科目ごとの弱点分析と残り日数の配分をセットで進めると、共通テストの得点効率が上がります。",
            links,
            "黒田塾の対応科目は英語・数学・国語・社会・小論文・面接、および中学受験・高校受験・大学受験基礎科目の理科です（大学二次試験の理科は対象外）。",
            f"「{title}」を読みました。共通テストの科目別対策と勉強計画について45分無料相談を希望します。",
            self_url,
        )
    if any(k in s for k in ("todai", "kyodai", "hitotsubashi", "niji", "kokuritsu", "kijutsu")):
        links = [
            ("/kokuritsu-koryaku/", "国公立二次試験・記述対策ハブ"),
            ("/kijutsu/", "記述・論述添削の進め方ガイド"),
            ("/specialty/todai/", "東大受験対策ハブ"),
            ("/specialty/kyodai/", "京大受験対策ハブ"),
            ("/tools/benkyo-keikaku/", "無料・志望校別 勉強計画自動生成ツール"),
            ("/daigaku-juken/sankosho-route/level-betsu/", "レベル別 参考書ルート一覧"),
        ]
        return build_block(
            "国公立二次試験・記述力を伸ばす関連ガイドと無料ツール",
            "二次試験は過去問の添削と失点パターンの修正が鍵になります。計画作成とあわせて活用してください。",
            links,
            "※大学二次試験の理科は対象外です（英語・数学・国語・社会・小論文・面接に対応）。",
            f"「{title}」を読みました。国公立二次試験の対策方針について45分無料相談を希望します。",
            self_url,
        )
    if any(k in s for k in ("march", "sokei", "waseda", "keio", "kankandoritsu")):
        links = [
            ("/online-juku/sokei/", "早慶（早稲田・慶應）対策オンライン個別指導"),
            ("/online-juku/march/", "MARCH対策オンライン個別指導"),
            ("/online-juku/kankandoritsu/", "関関同立対策オンライン個別指導"),
            ("/daigaku-juken/sankosho-route/level-betsu/", "レベル別 参考書ルート一覧"),
            ("/tools/benkyo-keikaku/", "無料・志望校別 勉強計画自動生成ツール"),
            ("/juku/toriaezu-juku/", "とりあえず塾に入る前に確認したいチェックリスト"),
        ]
        return build_block(
            "難関私大（早慶・MARCH・関関同立）対策の関連ガイド・無料ツール",
            "学部ごとの出題傾向に合わせた参考書ルートと過去問演習の順序を整理できます。",
            links,
            "",
            f"「{title}」を読みました。難関私大の対策と学習計画について45分無料相談を希望します。",
            self_url,
        )
    if any(k in s for k in ("chugaku", "chuugaku")):
        links = [
            ("/chugaku-juken/", "中学受験対策ハブ"),
            ("/tools/benkyo-keikaku/", "無料・勉強計画自動生成ツール"),
            ("/juku/toriaezu-juku/", "塾選び・転塾前に確認したいチェックリスト"),
            ("/pricing/", "黒田塾の料金・プラン（入塾金・季節講習別建てなし）"),
        ]
        return build_block(
            "中学受験の学習計画・塾選びに役立つ関連ページ",
            "お子さまの現在の定着状況に合わせて、無理のない週間スケジュールを組み立てましょう。",
            links,
            "小中学生の45分無料面談は保護者の同席をお願いしています。",
            f"「{title}」を読みました。中学受験の学習方針について45分無料相談を希望します。",
            self_url,
        )
    if any(k in s for k in ("koukou", "koko")):
        links = [
            ("/koko-juken/", "高校受験対策ハブ"),
            ("/tools/benkyo-keikaku/", "無料・勉強計画自動生成ツール"),
            ("/juku/toriaezu-juku/", "塾選び・転塾前に確認したいチェックリスト"),
            ("/pricing/", "黒田塾の料金・プラン（入塾金・季節講習別建てなし）"),
        ]
        return build_block(
            "高校受験の内申・過去問対策に役立つ関連ページ",
            "英数国社理（高校受験範囲）の基礎固めから志望校別の過去問演習まで整理できます。",
            links,
            "中学生の45分無料面談は保護者の同席をお願いしています。",
            f"「{title}」を読みました。高校受験の対策について45分無料相談を希望します。",
            self_url,
        )
    if any(k in s for k in ("futoko", "tsushinsei", "hattatsu")):
        links = [
            ("/futoko/", "不登校からの学習支援・受験再開ガイド"),
            ("/tools/benkyo-keikaku/", "無料・自分のペースで組める勉強計画ツール"),
            ("/pricing/", "黒田塾の料金・プラン（面談のみ月20,000円〜）"),
            ("/juku/toriaezu-juku/", "塾選びで迷ったときの整理ガイド"),
        ]
        return build_block(
            "自分のペースで学び直すための関連ガイド",
            "黒田塾では学習支援・個別指導の範囲で、現在の学力と生活リズムに合わせた学習計画を一緒に設計します。",
            links,
            "※医療・診断・療育ではなく、学習支援・個別指導の範囲でのサポートです。小中高生の無料面談は保護者同席をお願いしています。",
            f"「{title}」を読みました。学習再開の進め方について45分無料相談を希望します。",
            self_url,
        )
    if any(k in s for k in ("suisen", "sogogata", "shoronbun", "mensetsu")):
        links = [
            ("/suisen/", "総合型選抜・学校推薦型選抜対策ハブ"),
            ("/suisen-taisaku/", "推薦入試の志望理由書・小論文・面接対策"),
            ("/kijutsu/", "小論文・記述添削の進め方ガイド"),
            ("/tools/benkyo-keikaku/", "無料・勉強計画自動生成ツール"),
            ("/heigan-senryaku/", "推薦と一般選抜の併願戦略ガイド"),
        ]
        return build_block(
            "総合型・学校推薦型選抜と一般併願の関連ガイド",
            "志望理由書・小論文・面接対策と一般選抜の基礎固めを両立するためのページをまとめています。",
            links,
            "",
            f"「{title}」を読みました。推薦・小論文対策について45分無料相談を希望します。",
            self_url,
        )
    links = [
        ("/tools/benkyo-keikaku/", "無料・志望校別 勉強計画自動生成ツール"),
        ("/daigaku-juken/sankosho-route/level-betsu/", "レベル別 参考書ルート一覧"),
        ("/kyotsu/", "共通テスト全12科目対策ハブ"),
        ("/kokuritsu-koryaku/", "国公立二次試験・記述対策ハブ"),
        ("/data/kyotsu-heikinten/", "共通テスト平均点・目標点データ"),
        ("/juku/toriaezu-juku/", "とりあえず塾に入る前に確認したいチェックリスト"),
    ]
    return build_block(
        "学習計画づくりと受験対策を進める関連ガイド・無料ツール",
        "今の課題に合う教材選びと週間計画の設計を、無料ツールとあわせて進められます。",
        links,
        "",
        f"「{title}」を読みました。勉強の進め方と学習計画について45分無料相談を希望します。",
        self_url,
    )

def plan_specialty(slug: str, title: str, self_url: str) -> str:
    s = slug.lower()
    if any(s.startswith(p) for p in ("nihon-", "toyo-", "komazawa-", "senshu-", "nitto")):
        links = [
            ("/specialty/nitto-komasen/", "日東駒専対策ハブ"),
            ("/daigaku-juken/sankosho-route/level-betsu/", "レベル別 参考書ルート一覧"),
            ("/kyotsu/", "共通テスト利用・全科目対策ハブ"),
            ("/tools/benkyo-keikaku/", "無料・志望校別 勉強計画自動生成ツール"),
            ("/heigan-senryaku/", "併願戦略・受験校の組み方ガイド"),
        ]
        return build_block(
            "日東駒専・併願校の合格に向けた関連ガイドと無料ツール",
            "標準レベルの基礎を固めつつ、学部別の出題形式と共通テスト利用を組み合わせた戦略を確認できます。",
            links,
            "",
            f"「{title}」を読みました。志望校の対策と学習計画について45分無料相談を希望します。",
            self_url,
        )
    if any(s.startswith(p) for p in ("kyoto-sangyo", "kindai-", "konan-", "ryukoku-", "sankinkoryu")):
        links = [
            ("/sankinkoryu-taisaku/", "産近甲龍対策ハブ"),
            ("/online-juku/kankandoritsu/", "関関同立対策オンライン個別指導"),
            ("/daigaku-juken/sankosho-route/level-betsu/", "レベル別 参考書ルート一覧"),
            ("/tools/benkyo-keikaku/", "無料・志望校別 勉強計画自動生成ツール"),
            ("/kyotsu/", "共通テスト全12科目対策ハブ"),
        ]
        return build_block(
            "産近甲龍・関西私大の受験対策に役立つ関連ガイド",
            "公募推薦・一般選抜・共通テスト利用の配分と参考書ルートを整理できます。",
            links,
            "",
            f"「{title}」を読みました。関西私大の受験対策について45分無料相談を希望します。",
            self_url,
        )
    if any(s.startswith(p) for p in ("saitama-", "shizuoka-", "hyogo-", "yokohama-", "tokyo-gaikokugo", "tokyo-noko", "tokyo-gaku", "nara-", "chihou-", "hokkaido-", "kyutei-")):
        links = [
            ("/kokuritsu-koryaku/", "国公立二次試験・記述対策ハブ"),
            ("/kyotsu/", "共通テスト全12科目対策ハブ"),
            ("/data/kyotsu-heikinten/", "共通テスト平均点・ボーダーデータ"),
            ("/kijutsu/", "記述・論述添削の進め方ガイド"),
            ("/tools/benkyo-keikaku/", "無料・志望校別 勉強計画自動生成ツール"),
            ("/daigaku-juken/sankosho-route/level-betsu/", "レベル別 参考書ルート一覧"),
        ]
        return build_block(
            "国公立大学の共通テスト＋二次試験対策 関連ガイド",
            "共通テストの得点率確保と二次記述の添削をバランスよく進めるためのガイドと無料ツールです。",
            links,
            "※大学二次試験の理科は対象外です（英語・数学・国語・社会・小論文・面接、および共通テスト理科基礎に対応）。",
            f"「{title}」を読みました。国公立大学の共通テスト・二次対策について45分無料相談を希望します。",
            self_url,
        )
    if any(s.startswith(p) for p in ("sokei-", "march-", "kankandoritsu-")):
        links = [
            ("/online-juku/sokei/", "早慶対策オンライン個別指導"),
            ("/online-juku/march/", "MARCH対策オンライン個別指導"),
            ("/online-juku/kankandoritsu/", "関関同立対策オンライン個別指導"),
            ("/daigaku-juken/sankosho-route/level-betsu/", "レベル別 参考書ルート一覧"),
            ("/tools/benkyo-keikaku/", "無料・志望校別 勉強計画自動生成ツール"),
            ("/kyotsu/", "共通テスト全12科目対策ハブ"),
        ]
        return build_block(
            "難関私大（早慶・MARCH・関関同立）対策の関連ガイド・無料ツール",
            "志望大学群の過去問演習と参考書ルートを、現在の学力から逆算して設計できます。",
            links,
            "",
            f"「{title}」を読みました。難関私大の対策方針について45分無料相談を希望します。",
            self_url,
        )
    links = [
        ("/daigaku-juken/sankosho-route/level-betsu/", "レベル別 参考書ルート一覧"),
        ("/tools/benkyo-keikaku/", "無料・志望校別 勉強計画自動生成ツール"),
        ("/kyotsu/", "共通テスト全12科目対策ハブ"),
        ("/heigan-senryaku/", "併願戦略・受験校の組み方ガイド"),
        ("/juku/toriaezu-juku/", "とりあえず塾に入る前に確認したいチェックリスト"),
    ]
    return build_block(
        "志望校合格に向けた学習計画・関連ガイド",
        "出題傾向に合わせた教材選定と日々の学習スケジュールを、無料ツールとあわせて整理できます。",
        links,
        "",
        f"「{title}」を読みました。志望校対策と学習計画について45分無料相談を希望します。",
        self_url,
    )

def process_dir(subdir: str, planner):
    updated = 0
    skipped = 0
    base = os.path.join(PUB, subdir)
    for root, _, files in os.walk(base):
        if "index.html" not in files:
            continue
        p = os.path.join(root, "index.html")
        rel = os.path.relpath(root, base)
        slug = "" if rel == "." else rel.replace(os.sep, "/")
        self_url = f"/{subdir}/" if not slug else f"/{subdir}/{slug}/"
        with open(p, "r", encoding="utf-8") as f:
            html = f.read()
        m = MAIN_RE.search(html)
        if not m:
            skipped += 1
            continue
        body = m.group(1)
        if MARKER_START in html or "data-gemini-" in body or "gemini-" in body or "/tools/benkyo-keikaku/" in body:
            skipped += 1
            continue
        title = extract_title(html)
        block = planner(slug, title, self_url)
        idx = html.rfind("</main>")
        if idx == -1:
            skipped += 1
            continue
        new_html = html[:idx] + block + html[idx:]
        with open(p, "w", encoding="utf-8") as f:
            f.write(new_html)
        updated += 1
    return updated, skipped

def main():
    u_sg, s_sg = process_dir("study-guides", plan_study_guide)
    u_sp, s_sp = process_dir("specialty", plan_specialty)
    print(f"Step 20 complete: study-guides updated={u_sg} (skipped={s_sg}), specialty updated={u_sp} (skipped={s_sp})")

if __name__ == "__main__":
    main()
