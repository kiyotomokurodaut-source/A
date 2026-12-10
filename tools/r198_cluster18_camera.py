#!/usr/bin/env python3
"""r198: クラスタ18 P2「オンライン塾 講師 顔出し」への専用節追加（冪等）。
<section id="faq"> の直前に挿入。内容は /online-tutoring/ 既存記載の事実のみ
（映す中心は教材と答案の手元、生活空間全体の共有は不要、テキストのみでも可、
カメラの範囲と方法は受講前の相談で決める）。講師の顔出しの有無は書かない。
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r198-section"
ANCHOR = '<section id="faq">'
SECTION = (
 '<section class="r198-section" id="r198-camera"><h2>オンライン授業でカメラに映す範囲：顔出しと手元の考え方</h2>'
 '<p>オンライン授業でカメラに映す中心は、教材と答案の手元です。式や英文、書き直した箇所を講師と一緒に確認するために手元を映しますが、生活空間全体を共有する必要はありません。映す範囲と方法は受講前の相談で決めるため、カメラの置き方や背景が気になる場合は、その時点で相談してください。通話が難しい場合は、テキストのみでも相談・指導を進められます。</p>'
 '<p>授業の進め方自体は対面と変えず、画面共有で答案を一緒に見て、指摘は文章で残します。機材は手元のパソコン・タブレット・スマートフォンで足りるかを先に確認し、特別な機材は求めません。相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
TARGET = "public/online-tutoring/index.html"
def main():
    check = "--check" in sys.argv
    p = ROOT / TARGET
    html = p.read_text(encoding="utf-8")
    if MARK in html:
        print("changes: 0"); return
    if html.count(ANCHOR) != 1:
        raise SystemExit(f"anchor count != 1: {html.count(ANCHOR)}")
    if check:
        print(f"pending: {TARGET}"); print("changes: 1"); return
    p.write_text(html.replace(ANCHOR, SECTION + ANCHOR, 1), encoding="utf-8")
    print(f"updated: {TARGET}"); print("changes: 1")
if __name__ == "__main__":
    main()
