#!/usr/bin/env python3
"""r409: Todai pillar seasonal checklist, osusume contextual links, unique sections for 4 suisen pages. Idempotent."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
STD = "相談だけでも歓迎・無理な勧誘はしない・原則24時間以内に返信します。"

def add(path, marker, html):
    p = ROOT / path
    t = p.read_text(encoding="utf-8")
    if marker in t:
        return False
    assert "</main>" in t, path
    p.write_text(t.replace("</main>", html + "\n</main>", 1), encoding="utf-8")
    return True

changed = []

# A: Todai pillar - post-common-test checklist (no unverified scores/dates beyond general sequence)
if add("online-juku/todai/index.html", "r409-todai-after-kyotsu",
 f"""<section id="r409-todai-after-kyotsu"><h2>共通テスト後は、自己採点で決めず二次試験の答案で判断する</h2>
<p>東大志望でオンライン塾を探している場合、共通テストの後は自己採点の数字だけで出願や対策を決めないことが大切です。まず出願先の募集要項で足切りや選抜の扱いを確認し、次に二次試験の過去問で「知識不足で止まるのか、方針は立つが計算や答案表現で落とすのか」を切り分けます。黒田塾（大学受験・オンライン）では、東大卒の代表・黒田清友が答案と週次計画を直接見て、この切り分けから始めます。</p>
<ul><li>募集要項で出願先と日程を再確認する</li><li>過去問1年分を本番時間で解き、失点を知識・方針・計算・答案表現に分ける</li><li>残り期間は新しい教材を広げず、失点の多い分類から順に潰す</li><li>迷う場合は<a href="/online-juku/osusume/">オンライン塾のおすすめの選び方</a>と<a href="/pricing/">料金ページ</a>を確認してから相談する</li></ul>
<p>{STD} 料金は面談のみ月額20,000円、面談＋授業は週1回55,000円・週2回90,000円・週3回120,000円（税込・月4回セット、授業1回60分）です。無料面談は、小中高生の場合は保護者の方の同席をお願いしています。</p>
<p><a href="/shindan/">簡易AI診断で現在地を確認する</a> ／ <a href="https://lin.ee/VKV65IQ">無料相談を申し込む</a></p></section>"""):
    changed.append("todai")

# C: unique sections for 4 suisen pages (location/general facts only, no scores)
uniq = {
 "specialty/shimane-suisen/index.html": ("島根大学", "松江市", "宍道湖・松江城のある県庁所在地にキャンパスを置く国立大学で、中国・山陰地方から進学を考える受験生にも選ばれています。地方国立大の推薦・総合型では、地元の高校生活や地域と関わる活動を、志望理由の中でどう学びへつなげるかが問われやすいため、活動の羅列ではなく学びたい分野との接続を先に整理します。"),
 "specialty/yamagata-suisen/index.html": ("山形大学", "山形市", "東北地方の県庁所在地にキャンパスを置く国立大学で、東北各地から進学を考える受験生に選ばれています。推薦・総合型では、東北の地域課題や地元での経験を志望分野へどうつなげるかを具体化できるかが差になりやすいため、経験の大きさではなく学びへの接続の明確さで準備します。"),
 "specialty/tottori-suisen/index.html": ("鳥取大学", "鳥取市", "鳥取砂丘で知られる県庁所在地にキャンパスを置く国立大学で、山陰地方から進学を考える受験生に選ばれています。推薦・総合型では、少人数の地域で積んだ経験を志望分野の学びへどうつなげるかが問われやすいため、活動量ではなく接続の論理を先に固めます。"),
 "specialty/yamaguchi-suisen/index.html": ("山口大学", "山口市", "県庁所在地の山口市にキャンパスを置く国立大学で、中国地方から進学を考える受験生に選ばれています。推薦・総合型では、地元での学びや活動を大学で深めたい分野へどうつなげるかが問われやすいため、志望理由を分野の言葉で書き直すところから準備します。"),
}
for path,(univ,city,body) in uniq.items():
    if add(path, "r409-suisen-unique",
     f"""<section id="r409-suisen-unique"><h2>{univ}の推薦・総合型で、地域と学びのつながりをどう書くか</h2><p>{body}</p><p>方式・日程・必要書類は学部や募集単位で異なるため、必ず{univ}の募集要項で確認してください。黒田塾（大学受験・オンライン）では、代表の黒田清友が志望理由書と面接の準備を一人で担当します。{STD}</p><p><a href="/shindan/">簡易AI診断で現在地を確認する</a> ／ <a href="/pricing/">料金を確認する</a> ／ <a href="https://lin.ee/VKV65IQ">無料相談を申し込む</a></p></section>"""):
        changed.append(path)

# B: contextual links to /online-juku/osusume/ from relevant pages (only if no r409 marker)
targets = [
 "online-juku/sokei/index.html","online-juku/march/index.html","online-juku/kyodai/index.html",
 "hikaku/erabikata-daigaku/index.html","pricing/index.html","shindan/index.html",
 "specialty/todai/index.html","online-juku/index.html","juku/index.html","for-parents/index.html",
]
for rel in targets:
    if add(rel, "r409-osusume-link",
     f"""<section id="r409-osusume-link"><h2>オンライン塾を比べる前に、選び方の基準を確認する</h2><p>塾名の人気だけで決めると、授業の形や担当の仕組みが自分の課題と合わないことがあります。料金・担当が変わらないか・添削や面談があるかを同じ基準で比べる方法は、<a href="/online-juku/osusume/">オンライン塾のおすすめと選び方（大学受験）</a>にまとめています。黒田塾（大学受験・オンライン）は代表の黒田清友が一人で担当し、料金は<a href="/pricing/">料金ページ</a>が正本です。{STD}</p><p><a href="https://lin.ee/VKV65IQ">無料相談を申し込む</a></p></section>"""):
        changed.append(rel)

print("changed", len(changed), changed)
