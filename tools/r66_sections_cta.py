#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r66: CTA cards on pricing/online-tutoring/todai-english + H2 sections for todai-english time & joho-1."""
import pathlib
from urllib.parse import quote
ROOT = pathlib.Path(__file__).resolve().parents[1]
PUB = ROOT / "public"
OA = "https://line.me/R/oaMessage/%40670gzfpd/?"
FIVE = "通話なしでOK／無理な勧誘なし／返信は原則24時間以内／送信文面は入力済みです／相談だけでもOKです。"
def oa(msg): return OA + quote(msg, safe="")
def once(t, old, new, label):
    n=t.count(old)
    if n!=1: raise SystemExit(f"[NG] {label}: anchor {n}")
    return t.replace(old,new,1)
def cta_section(sid, msg):
    return (f'<section id="{sid}"><div class="cta-box"><h2>LINEで相談する（文面は入力済みです）</h2>'
            f'<p>押すと、次の文面が入力された状態でLINEが開きます。内容を確認してから送信してください。</p>'
            f'<p class="r66-line-msg">送信される文面：「{msg}」</p>'
            f'<a class="btn btn-line" href="{oa(msg)}" target="_blank" rel="noopener">無料相談を申し込む</a>'
            f'<p>{FIVE}</p></div></section>')
def add_before_mainend(path, block, label):
    p=PUB/path; t=p.read_text(encoding="utf-8")
    if "r66-" in t: raise SystemExit(f"[NG] {label}: already r66")
    t=once(t,"</main>",block+"</main>",label); p.write_text(t,encoding="utf-8"); print(label,"ok")

# H2 section: todai english time allocation - conclusion-first
sec1=('<section id="r66-todai-time-ketsuron"><h2>東大英語の時間配分は、120分を先に区切ってから解く順番を決める</h2>'
"<p>東大英語の時間配分は、解きながら考えるのではなく、開始前に120分を大問ごとに区切り、各区切りの開始時刻をメモしてから解き始めることが結論です。</p>"
"<p>区切り方は、得意・不得意で配分そのものを大きく変えるより、まず標準の配分例で演習し、記録が残った大問だけを5分単位で前後に動かします。途中で1つの大問に引きずられた場合は、次の大問の開始時刻を守ることを優先し、未完の問題は印を付けて後回しにします。配分の見直しは感覚ではなく、演習ごとの開始・終了時刻の記録に基づいて行います。具体的な配分例と直し方は、この記事の配分例の節とあわせて確認してください。</p></section>")
add_before_mainend("study-guides/todai-english-time-allocation/index.html", sec1, "todai-time")

# H2 section: joho-1 study method
sec2=('<section id="r66-joho-benkyoho"><h2>情報Iの勉強法は、用語・仕組み・プログラミングを分けて回す</h2>'
"<p>情報Iの勉強法は、範囲を一括で暗記するのではなく、用語の確認、仕組みの理解、プログラミングやデータ活用の演習を分けて回すことが結論です。</p>"
"<p>進め方は、①教科書範囲の用語を、説明文を自分の言葉で言い換えられるかで点検する、②ネットワークや情報システムなどの仕組みは、図の流れを順番に説明できるかで確認する、③共通テスト形式の問題では、資料やプログラムの読み取りに時間をかけ、知識問題と読み取り問題を分けて復習する、の3段階です。出題範囲や形式の詳細は大学入試センターの公表資料が正本であり、学校の授業進度に合わせて戻る単元を決めます。</p></section>")
add_before_mainend("study-guides/joho-1-taisaku/index.html", sec2, "joho")

# CTA cards
add_before_mainend("pricing/index.html", cta_section("r66-cta-pricing","無料相談を希望します。料金プランについて、学年と志望校を送るので相談したいです。"), "pricing-cta")
add_before_mainend("online-tutoring/index.html", cta_section("r66-cta-online","無料相談を希望します。オンライン個別指導について、学年と志望校を送るので相談したいです。"), "online-cta")
add_before_mainend("study-guides/todai-english-time-allocation/index.html", cta_section("r66-cta-todai-eigo","無料相談を希望します。東大英語の時間配分について、現在の演習状況を送るので相談したいです。"), "todai-eigo-cta")
print("r66 done")
