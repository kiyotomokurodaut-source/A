#!/usr/bin/env python3
"""r212: クラスタ14 P2未着手残り4件への専用節追加（冪等）。
- 受験当日 送迎 保護者 → /study-guides/parents-kyotsu-exam-day/
- 受験生 体調管理 親 → /study-guides/parents-kyotsu-6-weeks/
- 受験 費用 節約 保護者 → /study-guides/juku-dai-takai-tomobataraki/
- 兄弟 受験 費用 保護者 → /pricing/
特定大学の制度・金額、実績・統計・体験談・医療的診断記述は含まない。
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "r212-section"
FAQ = '<section id="faq">'
QUESTIONS = '<section id="questions">'

S1 = (
 '<section class="r212-section" id="r212-sogei"><h2>受験当日の送迎は必要か：会場までの行き方を事前に決め、当日は「送るかどうか」より到着時刻を優先する</h2>'
 '<p>受験当日に保護者が送迎するかどうかは、会場までの距離・乗り換えの分かりやすさ・本人が一人で向かうことに慣れているかで決めてください。送迎する場合も会場の目の前まで付き添う必要はなく、最寄り駅や会場近くの分かりやすい場所までで十分なことが多くなります。大切なのは、当日の朝に迷わないよう、出発時刻・経路・遅延したときの代替経路を前日までに本人と共有しておくことです。試験開始に間に合う余裕を持った到着を前提に逆算し、送迎の有無自体を当日に話し合う材料にしないでください。会場や集合の扱いは大学ごとに異なるため、受験票と募集要項の案内で確認してください。当日の段取りで迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S2 = (
 '<section class="r212-section" id="r212-taicho"><h2>受験生の体調管理で親ができること：新しいことを始めず、睡眠と食事のリズムを守る側に回る</h2>'
 '<p>直前期の体調管理で保護者が担えるのは、治療や特別な対策ではなく、普段の生活リズムを崩さないための環境づくりです。起床と就寝の時刻を試験当日の動きに寄せてそろえる、食事の時間と量を急に変えない、勉強の合間の休憩が取れるよう声をかける、といった当たり前のことを安定させる方が、本人の負担は小さくなります。体調が悪い日は無理に計画どおり進めず、その日は軽い確認に切り替えて翌日以降に振り替える判断を、本人と一緒に決めてください。症状が続く場合は医療機関への相談を優先し、学習計画の側は後から組み直せます。直前期の進め方で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S3 = (
 '<section class="r212-section" id="r212-hiyo-setsuyaku"><h2>受験費用を節約したい保護者へ：削る順番は「重複」からで、必要な指導を最後まで残す</h2>'
 '<p>受験費用を抑えたいときは、まず支出を月額・年間・受験料や交通費などの一時費用に分けて全体像をそろえてください。そのうえで削る順番は、同じ目的の教材や講座の重複、使っていないサービス、成果につながっていない追加費用からが基本です。逆に、現在の弱点を直接扱う指導や過去問演習の時間まで削ると、後から取り戻す費用と時間が大きくなりがちです。無料で使える教材や学校の支援で代替できる部分は代替し、残す支出は「何のために払うか」を家族で説明できるものに絞ってください。費用の見通しや削る順番で迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
S4 = (
 '<section class="r212-section" id="r212-kyodai-hiyo"><h2>兄弟で受験が重なるときの費用計画：1人分をそのまま2倍にせず、時期の重なりで見る</h2>'
 '<p>兄弟で受験期が重なるご家庭では、費用を1人分の単純な2倍で見積もるのではなく、月々の指導料が重なる期間と、受験料・入学金などの一時費用が集中する時期を分けて見てください。先に全体の上限を決め、その中で各学年の優先順位（受験学年を優先し、下の学年は基礎と習慣を維持する等）を家族で共有しておくと、途中で慌てて削る判断が減ります。黒田塾の料金はこのページの月額プランと単発メニューが正本で、兄弟向けの別料金は設けていません。重なる時期の進め方や費用の見通しで迷う場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
)
TARGETS = [
 ("public/study-guides/parents-kyotsu-exam-day/index.html", [S1], FAQ),
 ("public/study-guides/parents-kyotsu-6-weeks/index.html", [S2], FAQ),
 ("public/study-guides/juku-dai-takai-tomobataraki/index.html", [S3], FAQ),
 ("public/pricing/index.html", [S4], QUESTIONS),
]
def main():
    check = "--check" in sys.argv
    changed = 0
    for rel, sections, anchor in TARGETS:
        p = ROOT / rel
        html = p.read_text(encoding="utf-8")
        if MARK in html:
            continue
        if html.count(anchor) != 1:
            raise SystemExit(f"anchor count != 1 in {rel}: {html.count(anchor)}")
        if check:
            print(f"pending: {rel}"); changed += 1; continue
        p.write_text(html.replace(anchor, "".join(sections) + anchor, 1), encoding="utf-8")
        print(f"updated: {rel}"); changed += 1
    print(f"changes: {changed}")
if __name__ == "__main__":
    main()
