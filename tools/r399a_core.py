#!/usr/bin/env python3
# r399a ウェーブA: 核心クエリ受けページの防衛・拡張（判断表・FAQ・文脈内部リンク集約）
# 公開・pushはしない。r397aで追加済みの判断表とは角度を変える（型の比較/時期別/併願別/リストの読み方）。
import json, re
from pathlib import Path
PUB = Path(__file__).resolve().parents[1] / "public"
LINE = ('<p>迷ったら、公式LINEの無料相談で現在地を送ってください。相談だけでも歓迎で、無理な勧誘はしません。'
        '原則24時間以内に返信します。<a href="https://lin.ee/VKV65IQ">公式LINEで無料相談する</a>／'
        '料金は<a href="/pricing/">料金・プラン（/pricing/）</a>が正本です。</p>')
JISSEKI = "合格実績は東大・早稲田・慶應・明治・法政・医学部・南山中学・難関中学・外国語大学など多数です（明治・法政は推薦入試での合格実績を含み、国際校への合格実績や、英語ゼロから外国語大学に合格した生徒の実績もあります）。"

def sec(h2, intro, caption, heads, rows, links):
    th = "".join(f'<th scope="col">{h}</th>' for h in heads)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return (f'<!-- r399a --><section id="r399a-judge"><h2>{h2}</h2><p>{intro}</p>'
            f'<div class="table-scroll"><table class="guide-table"><caption>{caption}</caption>'
            f'<thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'
            f'<p>{links}</p>{LINE}</section>')

PAGES = {
"online-juku/todai": dict(faq_anchor="<h2>東大対策についてよくある質問</h2>",
  section=sec("オンライン塾 東大は、現役東大生講師型と東大卒代表型で比べる",
    "「オンライン塾 東大」で候補を比べると、現役東大生が講師を務める家庭教師型と、東大卒の代表が計画から添削まで一貫して見る個人塾型が並びます。どちらが上かではなく、任せたい範囲で選ぶのが要点です。"+JISSEKI,
    "オンライン塾 東大：講師の型による比較軸（黒田塾の整理）",
    ["比べる点","現役東大生講師型で確認すること","黒田塾（東大卒代表型）の場合"],
    [["担当の固定","学期や試験期間で講師が替わらないか、交代時の申し送り","東京大学文科二類に入学し教育学部を卒業した代表・黒田清友が全回担当し、担当交代なし"],
     ["計画と添削の一貫性","週の計画を作る人と記述答案を見る人が同じか","共通テストと二次試験の配分、答案添削、過去問の復習を同じ担当者が一つの計画で見る"],
     ["科目のまたぎ方","科目ごとに講師が分かれる場合、全体の時間配分は誰が決めるか","英語・数学・国語・社会の配分を代表がまとめて調整する"],
     ["併願の設計","早慶・MARCH等との併願まで同じ目で見られるか","<a href=\"/online-juku/sokei/\">早慶</a>・<a href=\"/online-juku/march/\">MARCH</a>との併願配分も同じ計画で扱う"],
     ["料金の読み方","月額に加え入会金・教材費・講習費の総額","入塾金なし・月額24,000円〜（税込・月4セット）。正本は<a href=\"/pricing/\">/pricing/</a>"]],
    "型そのものの比較は<a href=\"/hikaku/online-juku-osusume/\">オンライン塾 おすすめの選び方</a>、大学受験全体の選び方は<a href=\"/hikaku/erabikata-daigaku/\">大学受験の塾の選び方</a>、黒田塾の良い点と悪い点は<a href=\"/review/\">黒田塾の評判・口コミ</a>にまとめています。"),
  faq=[("現役東大生の家庭教師と、東大卒の塾長が担当する塾はどちらがいいですか？",
        "任せたい範囲で決めてください。科目ごとの質問対応や身近なロールモデルを求めるなら現役東大生講師型、複数科目の時間配分と記述答案の添削を同じ担当者に一貫して見てほしいなら東大卒代表型が向いています。黒田塾は後者で、代表が計画・授業・答案添削を全回担当します。"),
       ("オンライン塾で東大を目指す場合、担当が替わる塾は避けた方がいいですか？",
        "替わること自体より、答案の記録と計画が次の担当者にどう引き継がれるかを確認してください。東大対策は記述答案の直し方の蓄積が効くため、記録が文章で残り、同じ基準で添削が返る体制かどうかが判断点です。")]),
"online-juku/sokei": dict(faq_anchor="<h2>早慶の対策についてよくある質問</h2>",
  section=sec("早慶 塾は、残り期間で任せる範囲が変わる",
    "「早慶 塾」「オンライン塾 早慶」で比べるときは、志望学部に加えて残り期間で任せる範囲を切り替えます。時期ごとに優先順位が違うため、同じ塾でも使い方が変わります。"+JISSEKI,
    "早慶 塾：残り期間別の任せる範囲（黒田塾の整理）",
    ["時期","先に固めること","塾に確認する点"],
    [["高2まで","英語の土台と、志望学部の科目・方式の把握","学部ごとの配点を見ながら土台作りの順番を組めるか"],
     ["高3の春〜夏","方式の確定と、共通科目の仕上げ順","<a href=\"/online-juku/march/\">MARCH</a>等との併願を含め、科目配分を一つの計画で見られるか"],
     ["高3の秋以降","過去問演習と、小論文・論述の添削の回転","答案が毎回同じ担当者に返り、直し方まで指示されるか"],
     ["直前期","出願校の最終確認と、答案の時間配分の微調整","単発の添削やスポット相談だけでも使えるか"]],
    "まだ塾を決めていない段階の整理は<a href=\"/study-guides/juku-toriaezu/\">とりあえず塾の探し始め方</a>、大学受験全体の判断軸は<a href=\"/hikaku/erabikata-daigaku/\">大学受験の塾の選び方</a>にまとめています。"),
  faq=[("早慶の塾は、高3の秋からでも間に合いますか？",
        "任せる範囲を絞れば使えます。秋以降は新しい講義を増やすより、志望学部の過去問演習と小論文・論述の添削を回し、答案の直し方を固める使い方が中心です。黒田塾では単発の答案添削だけでも利用できます。"),
       ("早慶専門塾でないと、早慶対策はできませんか？",
        "専門の看板より、志望学部の配点と方式に合わせて演習と添削を組み替えられるかが判断点です。黒田塾は早稲田・慶應の両方に合格実績があり、学部・方式ごとに計画と添削を設計します。")]),
"online-juku/march": dict(faq_anchor="<h2>MARCH受験の塾についてよくある質問</h2>",
  section=sec("オンライン塾 MARCHは、併願パターンで比べる",
    "「オンライン塾 MARCH」の選び方は、MARCH単願か、早慶・国公立・推薦との併願かで変わります。併願の形ごとに、塾に任せる範囲と確認点が違います。明治・法政は推薦入試での合格実績を含みます。",
    "オンライン塾 MARCH：併願パターン別の判断表（黒田塾の整理）",
    ["併願の形","先に固めること","塾に確認する点"],
    [["MARCH中心","志望大学・学部の方式と科目の確定","5大学の形式差に合わせた過去問演習と添削があるか"],
     ["早慶と併願","共通科目の仕上げ順と試験日程の重なり","<a href=\"/online-juku/sokei/\">早慶</a>との配分を一つの計画で見られるか"],
     ["国公立と併願","共通テストの科目配分と二次・私大対策の両立","共通テスト利用方式まで含めて方式を整理できるか"],
     ["推薦・総合型と併用","出願時期と書類・小論文の準備順","<a href=\"/online-juku/suisen/\">総合型・学校推薦型</a>と一般選抜を両立設計できるか"]],
    "大学受験のオンライン塾全体のおすすめの比べ方は<a href=\"/online-juku/osusume/\">大学受験 オンライン塾 おすすめ</a>、黒田塾の向き不向きは<a href=\"/review/\">黒田塾の評判・口コミ</a>で確認できます。"),
  faq=[("MARCHの塾は、5大学すべてに対応している塾がいいですか？",
        "対応校の数より、志望大学・学部の方式と配点に合わせて演習を組み替えられるかが判断点です。黒田塾は明治・青山学院・立教・中央・法政の各ページで学部ごとの科目と配点を確認でき、併願校を含めた計画を代表が全回担当します。"),
       ("オンライン塾でMARCHと早慶を併願できますか？",
        "できます。共通科目の仕上げ順と試験日程の重なりを先に整理し、大学ごとに形式を分けた演習を一つの週次計画で回す形が基本です。")]),
"online-juku/osusume": dict(
  section=sec("オンライン塾 おすすめ記事・ランキングの読み方",
    "「オンライン塾 おすすめ 大学受験」の検索結果は、比較記事やランキングが上位を占めます。順位をそのまま信じるのではなく、下の観点で記事の作りを確かめてから候補に加えるのが安全です。黒田塾のような個人塾は大手中心のリストに載らないこともあるため、型の条件で探し直す視点も持ってください。",
    "おすすめ記事・ランキングを読むときの確認点（黒田塾の整理）",
    ["確認点","見る場所","判断の仕方"],
    [["広告・PR表記","記事冒頭や各塾の紹介部分","広告を含む記事は、掲載順が編集判断だけとは限らない前提で読む"],
     ["料金の時点と内訳","料金表の注記","月額だけでなく入塾金・教材費・講習費まで足し、確認時点が新しいかを見る"],
     ["型の混在","比較表の指導形式欄","映像・学習管理・個別指導は役割が違うため、同じ順位で比べない"],
     ["担当と添削の有無","サポート内容の説明","計画を作る人と答案を見る人が同じか、担当が固定かを確認する"],
     ["公式情報との照合","各塾の公式サイト","料金と条件の正本は公式ページ。黒田塾は<a href=\"/pricing/\">/pricing/</a>が正本"]],
    "記事で候補を絞った後は、<a href=\"/hikaku/erabikata-daigaku/\">大学受験の塾の選び方</a>の判断軸で並べ直し、<a href=\"/review/\">黒田塾の評判・口コミ</a>のような悪い点も書いたページで向き不向きを確かめてください。"),
  faq=[("オンライン塾のおすすめ記事やランキングは、どう読めばいいですか？",
        "広告・PR表記の有無、料金の確認時点と内訳、指導形式（型）の違いを先に確かめてください。順位は候補を広げる材料として使い、最終判断は公式サイトの料金・条件と、相談・体験で担当と添削の返り方を確認して行うのが安全です。"),
       ("おすすめランキングに載っていない塾は、避けた方がいいですか？",
        "載っていないこと自体は品質の判断材料になりません。個人塾や小規模な塾は大手中心のリストの対象外になることがあります。担当の固定、計画と添削の一貫性、料金の総額といった条件で比べ直してください。")]),
"hikaku/erabikata-daigaku": dict(
  section=sec("大学受験の塾は、残り期間でも判断軸が変わる",
    "「大学受験 塾 おすすめ」「オンライン塾はどこがいいか」の答えは、志望校群に加えて残り期間でも変わります。時期ごとに、塾に任せる範囲と優先する判断軸を切り替えてください。",
    "残り期間別：大学受験の塾選びの判断軸（黒田塾の整理）",
    ["残り期間","優先する判断軸","避けたい選び方"],
    [["1年以上","土台作りの順番と、担当の固定","志望校未確定のまま全科目を契約する"],
     ["半年〜1年","方式の確定と科目配分の設計","講義の量だけで比べ、添削の有無を見ない"],
     ["3〜6か月","過去問演習と答案添削の回転","新しい教材を増やし、直し方の蓄積を作らない"],
     ["直前期","単発添削・スポット相談の使いやすさ","継続契約を前提にしか相談できない塾に絞る"]],
    "志望校群が決まっている場合は<a href=\"/online-juku/todai/\">東大</a>・<a href=\"/online-juku/sokei/\">早慶</a>・<a href=\"/online-juku/march/\">MARCH</a>の受けページ、まだ探し始めの段階なら<a href=\"/study-guides/juku-toriaezu/\">とりあえず塾の探し始め方</a>から進めてください。"),
  faq=[("大学受験の塾は、直前期からでも探して意味がありますか？",
        "あります。直前期は継続契約より、答案添削やスポット相談で答案の直し方と時間配分を固める使い方が中心です。黒田塾では単発の答案添削（1答案3,000円）とスポット相談（60分12,000円）だけでも利用できます。"),
       ("オンライン塾はどこがいいか、残り期間が短い場合はどう比べますか？",
        "講義の量より、答案がどれだけ速く、同じ担当者から返るかで比べてください。残り期間が短いほど、直し方の蓄積が合否に効きます。")]),
"hikaku/online-juku-osusume": dict(
  section=sec("オンライン塾 おすすめは、料金の総額の比べ方で差がつく",
    "「オンライン塾 おすすめ」「どこがいいか」を料金で比べるときは、月額の数字だけでは比べられません。下の内訳を同じ条件で足してから判断してください。黒田塾の料金は<a href=\"/pricing/\">/pricing/</a>が正本で、入塾金はありません。",
    "オンライン塾の料金総額の比べ方（黒田塾の整理）",
    ["内訳","確認の仕方","黒田塾の場合"],
    [["月額と回数","月何回・1回何分かをそろえて比べる","月額24,000円〜・税込・月4セット（正本は<a href=\"/pricing/\">/pricing/</a>）"],
     ["入塾金・初期費用","初月にだけかかる費用を足す","入塾金なし"],
     ["教材費・講習費","季節講習や教材の追加費用の有無","継続受講の料金体系は<a href=\"/pricing/\">/pricing/</a>に明示"],
     ["単発利用の可否","継続前に試せる入口があるか","単発添削1答案3,000円、スポット相談60分12,000円"],
     ["解約・休会条件","申し出期限と違約金の有無","相談時に条件を説明し、無理な勧誘はしない"]],
    "大学受験に絞った目的別の比べ方は<a href=\"/online-juku/osusume/\">大学受験 オンライン塾 おすすめ</a>、評判の確認は<a href=\"/review/\">黒田塾の評判・口コミ</a>と<a href=\"/hikaku/kuchikomi-yomikata/\">塾の口コミ・評判の読み方</a>をあわせてご覧ください。"),
  faq=[("オンライン塾のおすすめを料金で比べるとき、何を足せばいいですか？",
        "月額に加えて、入塾金・教材費・季節講習費・解約条件までを同じ期間で足してください。回数と1回の時間もそろえないと比べられません。黒田塾は入塾金なしで、料金の正本は/pricing/です。")]),
"review": dict(faq_anchor=None,
  section=sec("黒田塾の評判は、この順番で確かめる",
    "評判・口コミを探すときは、感想の数より確認できる情報の順番が大切です。"+JISSEKI+"人数・年度の内訳は公表しておらず、合格を保証するものではありません。",
    "黒田塾の評判を確認する順序（黒田塾の整理）",
    ["順番","確かめること","確認先"],
    [["1","料金と条件が公式に明示されているか","<a href=\"/pricing/\">料金・プラン（/pricing/）</a>"],
     ["2","担当が誰で、交代があるか","<a href=\"/about/\">講師紹介</a>（東大教育学部卒の代表が全回担当）"],
     ["3","悪い点・向いていない人が書かれているか","このページの「悪い点」と向き不向き"],
     ["4","口コミ一般の読み方を押さえる","<a href=\"/hikaku/kuchikomi-yomikata/\">塾の口コミ・評判の読み方</a>"],
     ["5","相談・体験で答案の返り方を見る","45分の無料相談（相談だけでも歓迎・無理な勧誘なし）"]],
    "他の塾と比べる場合は<a href=\"/hikaku/erabikata-daigaku/\">大学受験の塾の選び方</a>と<a href=\"/online-juku/osusume/\">大学受験 オンライン塾 おすすめ</a>の判断軸で並べ直してください。"),
  faq=[("黒田塾の評判を確認するとき、最初に何を見ればいいですか？",
        "料金と条件が公式に明示されているか（正本は/pricing/）、担当が誰で交代があるか、悪い点や向いていない人が書かれているかを順に確かめてください。そのうえで無料相談で答案の返り方を見ると、感想に頼らず判断できます。"),
       ("黒田塾は大手塾と比べて、どこが違いますか？",
        "大手より親身に寄り添う個人塾として、東大教育学部卒の代表が計画・授業・答案添削を全回一人で担当します。教室・自習室はなく、講師を替える選択肢もありません。その向き不向きをこのページで確認できます。")]),
"study-guides/juku-toriaezu": dict(
  section=sec("「塾 とりあえず」は、相談する人の立場で最初の一歩が変わる",
    "「塾 とりあえず」と探し始めた段階では、誰が相談するかで最初に整理することが変わります。志望校が決まっていなくても、下の立場に近い行から始められます。",
    "立場別：塾探しの最初の一歩（黒田塾の整理）",
    ["立場","最初に整理すること","次の受けページ"],
    [["保護者","目的・科目・予算の3つと、子どもの現在の困りごと","<a href=\"/online-juku/oya/\">保護者向けオンライン塾の案内</a>"],
     ["生徒本人","困っている科目と、答案を見てほしい範囲","<a href=\"/online-juku/osusume/\">大学受験 オンライン塾 おすすめ</a>"],
     ["志望校群が決まっている","学部の方式と配点、任せる範囲","<a href=\"/online-juku/todai/\">東大</a>・<a href=\"/online-juku/sokei/\">早慶</a>・<a href=\"/online-juku/march/\">MARCH</a>"],
     ["社会人の学び直し","目的と週に使える時間、戻る範囲","<a href=\"/online-juku/shakaijin/\">社会人・再受験</a>"],
     ["評判から確かめたい","悪い点と向き不向き、料金の正本","<a href=\"/review/\">黒田塾の評判・口コミ</a>"]],
    "比べ方の判断軸は<a href=\"/hikaku/erabikata-daigaku/\">大学受験の塾の選び方</a>にまとめています。"),
  faq=[("保護者様のみでも（お子さまの面談は保護者様同席が必須）、とりあえず塾の相談をしていいですか？",
        "構いません。目的・科目・予算と、子どもの現在の困りごとを整理するだけでも相談できます。黒田塾の無料相談は相談だけでも歓迎で、無理な勧誘はしません。"),
       ("「塾 とりあえず」で探し始めたら、最初に何を決めればいいですか？",
        "目的・科目・予算の3つを大まかに置いてください。志望校の最終決定は後で構いません。その3つが置ければ、候補を2〜3件に絞って相談で担当・添削・料金総額を確認できます。")]),
}

# ---- 文脈内部リンク集約: 弱い受けページへ、関連ページから文脈リンクを張る ----
RECV = {
 "osusume": ("/online-juku/osusume/", ["大学受験 オンライン塾 おすすめの比べ方","オンライン塾 おすすめ 大学受験の判断表","目的別にオンライン塾を比べるページ"]),
 "erabikata": ("/hikaku/erabikata-daigaku/", ["大学受験の塾の選び方","東大・早慶・MARCHで変わる塾の判断軸","大学受験 塾 おすすめの選び方"]),
 "review": ("/review/", ["黒田塾の評判・良い点と悪い点","黒田塾の向き不向きの確認","黒田塾の口コミの確認先"]),
 "toriaezu": ("/study-guides/juku-toriaezu/", ["とりあえず塾の探し始め方","塾探しで最初に決める3つ","探し始めの順番の整理"]),
 "hikaku_osusume": ("/hikaku/online-juku-osusume/", ["オンライン塾はどこがいいかの判断表","オンライン塾 おすすめの選び方","担当と仕組みで比べるオンライン塾"]),
}
# (page, topic clause, [receivers])
LINKS = [
 ("hikaku/coach-vs-kobetsu","学習管理型と個別指導型のどちらが合うか迷う場合",["osusume","erabikata"]),
 ("hikaku/eizo-ai-vs-1to1","映像・AI教材と1対1指導の役割分担を決めた後",["osusume","hikaku_osusume"]),
 ("hikaku/erabikata-checklist","チェックリストで候補を絞り込んだ後",["erabikata","review"]),
 ("hikaku/goukaku-jisseki-yomikata","合格実績の読み方を押さえたうえで塾を比べる場合",["review","erabikata"]),
 ("hikaku/heiyou-hiyo-sekkei","併用時の費用設計を考えるとき",["osusume","hikaku_osusume"]),
 ("hikaku/ichikamoku-juku","まず1科目から始めるかどうかを決める場合",["toriaezu","osusume"]),
 ("hikaku/juku-awanai","いまの塾が合わない理由を整理した後",["erabikata","toriaezu"]),
 ("hikaku/juku-hikaku-site","塾比較サイトの情報を読み解いた後",["osusume","review"]),
 ("hikaku/juku-kengaku-shitsumon","見学・相談で聞く質問を準備するとき",["erabikata","review"]),
 ("hikaku/juku-vs-yobiko","塾と予備校の使い分けを決めた後",["erabikata","osusume"]),
 ("hikaku/jukucho-chokusei-vs-haken","担当が固定かどうかを重視する場合",["review","hikaku_osusume"]),
 ("hikaku/kaiyaku-joken-kakunin","解約条件まで含めて料金を比べる場合",["hikaku_osusume","review"]),
 ("hikaku/kateikyoshi-juku","家庭教師と塾のどちらにするか迷う場合",["osusume","erabikata"]),
 ("hikaku/kobetsu-juku-osusume","個別指導塾のおすすめを型で比べ直す場合",["osusume","hikaku_osusume"]),
 ("hikaku/kobetsu-vs-shudan","個別と集団の向き不向きを整理した後",["erabikata","osusume"]),
 ("hikaku/kuchikomi-yomikata","口コミの読み方を押さえたうえで具体的に確かめる場合",["review","erabikata"]),
 ("hikaku/mensetsu-shitsumon","面談で聞く質問を用意するとき",["review","erabikata"]),
 ("hikaku/muryo-sodan-vs-taiken","無料相談と体験授業のどちらから入るか決める場合",["toriaezu","review"]),
 ("hikaku/online-demerit","オンライン塾のデメリットを確認した後",["hikaku_osusume","osusume"]),
 ("hikaku/online-erabikata","オンライン塾の選び方の基準を押さえた後",["osusume","erabikata"]),
 ("hikaku/online-vs-tsugaku","オンラインと通塾のどちらにするか決めた後",["osusume","hikaku_osusume"]),
 ("hikaku/oote-vs-kojinjuku","大手塾と個人塾の違いを整理した後",["review","erabikata"]),
 ("hikaku/taiken-go-handan","体験授業の後に判断するとき",["review","erabikata"]),
 ("hikaku/tanto-kotei-kotai","担当固定と交代制の違いを重視する場合",["review","hikaku_osusume"]),
 ("hikaku/yasui-online","料金の安さでオンライン塾を比べる場合",["hikaku_osusume","osusume"]),
 ("online-juku/erabikata","オンライン塾の選び方を確認した後",["osusume","erabikata"]),
 ("online-juku/hikaku","オンライン塾の型を比較した後",["osusume","erabikata"]),
 ("online-juku/hiyou","オンライン塾の費用の内訳を確認した後",["hikaku_osusume","osusume"]),
 ("online-juku/kobetsu","オンライン個別指導の形を確認した後",["osusume","review"]),
 ("online-juku/kou3-kara","高3からオンライン塾を始める場合",["osusume","erabikata"]),
 ("online-juku/oya","保護者の立場で塾を比べる場合",["review","toriaezu"]),
 ("online-juku/ronin","浪人生のオンライン塾の使い方を考える場合",["osusume","erabikata"]),
 ("nantonaku/toriaezu","とりあえず入塾する前に確かめることを押さえた後",["toriaezu","erabikata"]),
 ("nantonaku/mokuteki","塾に通う目的を言語化した後",["toriaezu","osusume"]),
 ("nantonaku/seiseki","成績が上がらない理由を整理した後",["toriaezu","erabikata"]),
 ("nantonaku/yameru-timing","塾をやめるタイミングを考えるとき",["toriaezu","review"]),
]
TEMPLATES = [
 "{topic}は、{links}もあわせて確認すると判断がぶれにくくなります。",
 "{topic}の次の一手として、{links}で条件を並べ直してみてください。",
 "{topic}は、{links}の判断軸と突き合わせると、任せる範囲が決めやすくなります。",
 "{topic}の整理が済んだら、{links}へ進むのが近道です。",
]

def add_faq_schema(s, faqs):
    def fix(m):
        try: d = json.loads(m.group(1))
        except Exception: return m.group(0)
        nodes = d.get("@graph", [d]) if isinstance(d, dict) else []
        changed = False
        for n in nodes:
            if isinstance(n, dict) and n.get("@type") == "FAQPage":
                ents = n.setdefault("mainEntity", [])
                names = [e.get("name") for e in ents]
                for q, a in faqs:
                    if q not in names:
                        ents.append({"@type":"Question","name":q,
                                     "acceptedAnswer":{"@type":"Answer","text":a}})
                        changed = True
        if not changed: return m.group(0)
        return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False, separators=(",",":")) + "</script>"
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix, s, flags=re.S)

def main():
    for path, spec in PAGES.items():
        f = PUB / path / "index.html"; s = f.read_text(encoding="utf-8")
        if "r399a-judge" in s:
            print(path, "skip"); continue
        body_at = s.find("</head>")
        anchor = spec.get("faq_anchor", "<h2>よくある質問</h2>")
        details = "".join(f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>'
                          for q, a in spec.get("faq", []))
        if anchor is None:  # review: FAQ detailsを新セクション内に入れる
            idx = s.find('<section aria-labelledby="r27-cta-title"', body_at)
            assert idx > body_at, path
            block = spec["section"][:-len("</section>")] + details + "</section>"
            s = s[:idx] + block + s[idx:]
        else:
            idx = s.find(anchor, body_at) if "faq_anchor" in spec else s.rfind(anchor)
            assert idx > body_at, (path, "anchor")
            s = s[:idx] + spec["section"] + s[idx:]
            idx = s.find(anchor, body_at) if "faq_anchor" in spec else s.rfind(anchor)
            end = s.find("</section>", idx); assert end > idx, (path, "faq end")
            s = s[:end] + details + s[end:]
        s = add_faq_schema(s, spec.get("faq", []))
        f.write_text(s, encoding="utf-8"); print(path, "ok faq+", len(spec.get("faq", [])))

    for i, (path, topic, recvs) in enumerate(LINKS):
        f = PUB / path / "index.html"; s = f.read_text(encoding="utf-8")
        if "r399a-links" in s:
            print(path, "links skip"); continue
        body_at = s.find("</head>")
        main = s[s.find("<main"):s.rfind("</main>")]
        parts = []
        for j, r in enumerate(recvs):
            url, variants = RECV[r]
            if f'href="{url}"' in main:
                continue
            parts.append(f'<a href="{url}">{variants[(i + j) % len(variants)]}</a>')
        if not parts:  # 既存リンクで埋まっている場合は評判・探し始めへ振り替える
            for r in ("review", "toriaezu", "hikaku_osusume"):
                url, variants = RECV[r]
                if f'href="{url}"' not in main:
                    parts.append(f'<a href="{url}">{variants[i % len(variants)]}</a>')
                if len(parts) >= 2:
                    break
        assert parts, (path, "no new link")
        sentence = TEMPLATES[i % len(TEMPLATES)].format(topic=topic, links="と".join(parts))
        block = f'<!-- r399a --><section id="r399a-links"><h2>次に確かめること</h2><p>{sentence}</p></section>'
        idx = s.rfind("<h2>よくある質問</h2>")
        if idx <= body_at:
            idx = s.find('<section id="author-profile"', body_at)
        if idx <= body_at:
            idx = s.rfind("</main>")
        assert idx > body_at, (path, "links anchor")
        s = s[:idx] + block + s[idx:]
        f.write_text(s, encoding="utf-8"); print(path, "links ok")

if __name__ == "__main__":
    main()
