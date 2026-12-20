#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r392b: L2学部×科目対策型 未適用44ページの書き換え（未公開・pushなし）。

判定: public/specialty/*-{eigo,kokugo,sugaku,nihonshi,sekaishi,seikei,
shoronbun,shouronbun}/ のうち対策型マーカー id="r3xx[a-z]-route" が無い44件
（r390c再集計68→44、r391 Aは停止で未実施のため44件がそのまま残存）。
型はr387a/r389c/r390c踏襲: title対策/参考書/過去問/方式（既に4型のtitleは維持し
H1・og:title同期）、冒頭結論＋AI要点表、参考書実名ルート（順番・周回・終了条件・
不要教材）、時間配分表（割合＋募集要項確認）、固有事実3件以上、失点分類
（知識/方針/計算/答案）、引用ブロック(data-cite)・著者ボックス維持/追加、
LINE標準文言、関連内部リンク6〜10本。未検証の配点・最低点・倍率・偏差値は
書かない。過去問転載なし。医学部は二次試験の理科除外を明記。
"""
from __future__ import annotations
import importlib.util, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "public" / "specialty"
LINE = "https://lin.ee/VKV65IQ"

_spec = importlib.util.spec_from_file_location("r368a", ROOT / "tools" / "r368a_tier_a_rewrite.py")
_m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)
ROUTES = dict(_m.ROUTES); LOSS = dict(_m.LOSS)

ROUTES["seikei"] = {"steps": [
("『蔭山の共通テスト政治・経済』", "2周（2周目は図表の読み取り中心）", "制度の仕組みを図で説明できる"),
("『畠山のスパッとわかる政治・経済爽快講義』（弱い分野だけ）", "弱点分野を1周", "用語と制度・理論のつながりを口頭で説明できる"),
("『政治・経済標準問題精講』", "1周＋誤答の解き直し", "計算問題と資料読み取りを型で処理できる"),
("志望学部・大学の過去問", "年度ごとに時間を計って1回、解き直し1回", "範囲内の用語を資料の中で使える")],
"skip": "用語暗記だけの先行と、時事ネタの網羅収集は今はやらなくてよい。制度の仕組みを説明できないと、切り口が変わった設問で崩れる。"}
LOSS["seikei"] = [("知識","用語・制度名が思い出せない","間違えた用語だけを回し、制度の仕組みとセットで覚え直す"),
("方針","制度のつながりが見えず、切り口が変わると答えられない","政治・経済の軸（制度・理論の流れ）に戻って図で整理し直す"),
("計算","計算問題・資料読み取りで取れる問題を落とす","図表の軸と単位を先に確認する手順を演習で固定する"),
("答案","記述で要素の抜けや資料の読み違いが重なる","資料から要素を拾う手順を演習と添削で固める")]
ROUTES["sugaku_rikei"] = {"steps": [
("『青チャート』（志望範囲の数学Ⅰ・A・Ⅱ・B・C、理系方式ではⅢ・Cを含む）例題", "2周（2周目は方針を口頭で言ってから解く）", "例題を見て、使う解法とその理由を即答できる"),
("『標準問題精講』（志望範囲）", "1周＋落とした問題の解き直し", "初見問題で方針の候補を挙げ、部分点の要素を答案に残せる"),
("『一対一対応の演習』（弱い単元だけ）", "弱点単元を1周", "弱点単元で条件の組み替えに対応できる"),
("志望学部・方式の過去問", "年度ごとに時間を計って1回、解き直し1回", "解く順番と見切りの基準を自分で決められる")],
"skip": "範囲外単元の先取りと難問集の全問制覇は今はやらなくてよい。志望方式の範囲内の完成度と答案の型が先に来る。"}

TIME = {
"eigo": [("語彙・文法系の設問","全体の2割","即答できない問題は印を付けて後回し"),("長文読解","全体の6割","大問ごとに上限時間を割り振る"),("英作文・記述（ある方式）","全体の1.5割","構成を先に決めてから書く"),("見直し・転記確認","全体の0.5割","マーク・転記のずれだけを点検")],
"sugaku": [("全大問の見渡し・順番決定","全体の0.5割","方針が立つ問題から解く順を決める"),("解ける大問の完答","全体の5.5割","部分点の要素を答案に残しながら進める"),("残りの大問への着手","全体の3割","撤退基準を守り、書き出しだけでも残す"),("検算・見直し","全体の1割","符号・場合分け・条件の見落としを点検")],
"kokugo": [("現代文","全体の5割","根拠の行に戻って選択肢を消去する"),("古文","全体の3割","主語把握を先に置き、訳を後回しにしない"),("漢文・記述の回収","全体の1.5割","句法の型で短時間に処理する"),("見直し","全体の0.5割","字数・条件の取りこぼしを点検")],
"seikei": [("用語・制度の即答処理","全体の4割","分からない問題は印を付けて進む"),("計算・資料読み取り","全体の4割","図表の軸と単位を先に確認する"),("後回し問題の回収","全体の1.5割","印の問題だけに戻る"),("見直し","全体の0.5割","転記のずれを点検")],
"shoronbun": [("課題文・資料の要約","全体の2割","主張・根拠・反論を分けて拾う"),("構成メモ（主張・根拠・反論応答）","全体の1.5割","書く前に要素の順番を決める"),("本文の執筆","全体の5.5割","字数の配分を守って書き切る"),("推敲・条件確認","全体の1割","字数・条件・誤字を点検")],
}
TIME_NOTE = "試験時間・配点は学部・方式で異なるため、募集要項で確認したうえで、下の割合を実際の分数に換算してください。"

DAITOA = "大東亜帝国は大東文化大学・東海大学・亜細亜大学・帝京大学・国士舘大学の5大学の区分です。"
NITTO = "日東駒専は日本大学・東洋大学・駒澤大学・専修大学の4大学の区分です。"
SEISEI = "成成明学獨國武は成蹊大学・成城大学・明治学院大学・獨協大学・國學院大學・武蔵大学の6大学の区分です。"
WAY = "全学部統一・学部別・共通テスト利用など方式で形式と配点が分かれるため、志望方式の確認が先に来ます。"
KOKU = "国公立大学の一般選抜は、共通テストと二次試験（個別学力検査）の合計で判定する方式が中心で、前期・中期・後期の日程があります。"
JOSHI = "女子大学は大学ごとに学部・学科構成と方式が異なり、同じ「女子大対策」でも志望学科の形式確認が前提になります。"

# slug, label, new_title(None=現行4型title維持), conclusion, facts, route, loss, tweak, link候補slug
PAGES = {}
def page(slug,label,title,conclusion,facts,route,loss,tweak,links):
    PAGES[slug]=dict(label=label,title=title,conclusion=conclusion,facts=facts,route=route,loss=loss,tweak=tweak,links=links)

def eigo_page(slug,label,uni,group_fact,extra_fact,tweak,links,title=None,route="eigo"):
    page(slug,label,title,
     f"{label}は、{uni}の学部・方式ごとに長文の量も設問形式も異なります。志望方式の形式を確認し、語彙・文法の土台、読み方、時間配分のどれで落としているかを分けることが対策の出発点です。",
     [group_fact,WAY,extra_fact],route,"eigo",tweak,links)

# --- MARCH・早慶の学部/科目 ---
page("aoyama-kokusai-seikei","青山学院大学国際政治経済学部","青山学院国際政治経済学部対策｜学科と方式の読み方｜黒田塾",
"青山学院大学国際政治経済学部は国際政治学科・国際経済学科・国際コミュニケーション学科からなり、学科で学びの軸も入試の色も異なります。英語の比重と選択科目の扱いを志望学科の要項で確認し、学科ごとに演習を寄せることが対策の軸です。",
["国際政治経済学部は国際政治学科・国際経済学科・国際コミュニケーション学科の3学科構成です。",
"青山学院大学はMARCH（明治・青山学院・立教・中央・法政）の一校で、学部・学科・方式で科目構成が分かれます。",
"国際系学部では英語の比重と選択科目（社会・数学など）の扱いが学科で異なるため、科目選択の前に募集要項で確認します。"],
"eigo_write","eigo","志望学科の形式に合わせて、読む課題と書く課題を分けて計測します。",
["aoyama-gakuin","aoyama-kokusai-seikei-eigo","march","march-eigo","eigo","sokei-eigo"])
page("keio-seikei","慶應政治・経済","慶應政治・経済の方式｜選べる学部と範囲の確認｜黒田塾",
"慶應義塾大学で政治・経済を選べるかどうかは学部・方式で分かれます。まず志望学部の選択科目に政治・経済があるかと出題範囲を確認し、制度の仕組みを説明できる状態を作ることが対策の軸です。",
["慶應義塾大学は早慶の一角で、学部ごとに試験科目と方式が大きく異なります。",
"政治・経済を選べる学部・方式は限られるため、地歴・数学など他の選択科目との比較を含め募集要項で確認します。",
"選択科目の比重は学部で異なるため、英語など他科目との時間の置き方は志望学部で決まります。"],
"seikei","seikei","計算問題と資料読み取りを後回しにせず、演習のたびに型を確認します。",
["keio","sokei-seikei","keio-eigo","keio-nihonshi","keio-sekaishi","shoronbun"])
page("waseda-seikei","早稲田大学政治経済学部","早稲田政治経済学部対策｜科目選択と方式の読み方｜黒田塾",
"早稲田大学政治経済学部は、英語・国語に加え社会（日本史・世界史・政治経済）または数学の科目選択と、一般選抜・共通テスト利用などの方式確定が対策の出発点です。方式と科目を決めてから、英語の読み方と選択科目の完成度を合計点で逆算します。",
["政治経済学部では英語・国語と、社会（日本史・世界史・政治経済）または数学の組み合わせが科目選択の軸になります。",
"一般選抜と大学入学共通テスト利用入試など方式が分かれるため、志望方式の科目・配点の確認が先に来ます（数値は年度で変わるため最新の要項で確認）。",
"入学後の学科変更は転科試験で行う形のため、出願時点の学科選択がその後の学びに直結します。"],
"eigo_write","eigo","選択科目を社会にするか数学にするかは、現在の答案の失点分類と残り期間で決め、決めたら演習を一本化します。",
["waseda","waseda-seikei-eigo","waseda-seikei-sugaku","waseda-seikei-kamoku","sokei-seikei","waseda-eigo"])

# --- 大東亜帝国 ---
eigo_page("asia-daigaku-eigo","亜細亜大学 英語","亜細亜大学",DAITOA,
"亜細亜大学の中でも学部・方式で英語の扱いは異なるため、志望学部を決めてから仕上げの演習を合わせます。",
"基本問題を落とさない精度を先に作り、大問ごとの上限時間を過去問演習で固定します。",
["daitoa-teikoku","daitoa-teikoku-eigo","eigo","teikyo-eigo","tokai-daigaku-eigo","kokushikan-eigo"])
page("daito-bunka-bungaku-kokugo","大東文化大学文学部 国語",None,
"大東文化大学文学部の国語は、方式ごとに現代文・古文の扱いが異なります。現代文の根拠取りを軸に、古文の有無と配分を志望方式で確認してから演習の比重を決めるのが対策の順番です。",
[DAITOA,WAY,"文学部では国語の比重が他学部と異なる場合があるため、学科・方式ごとの科目構成を募集要項で確認します。"],
"kokugo_waseda","kokugo","現代文の選択肢の消去理由を本文の行で示せる状態を先に作り、古文は主語把握から固めます。",
["daitoa-teikoku","daitoa-teikoku-kokugo","kokugo","kokugakuin-bungaku-kokugo","nihon-joshi-kokugo","joshi-kokugo"])
eigo_page("daito-bunka-eigo","大東文化大学 英語","大東文化大学",DAITOA,
"大東文化大学の中でも学部・方式で英語の扱いは異なるため、志望学部を決めてから仕上げの演習を合わせます。",
"語彙・文法の穴を潰してから長文の量を増やし、印を付けた問題の回収まで含めて計測します。",
["daitoa-teikoku","daitoa-teikoku-eigo","eigo","asia-daigaku-eigo","teikyo-eigo","kokushikan-eigo"])
eigo_page("kokushikan-eigo","国士舘大学 英語","国士舘大学",DAITOA,
"国士舘大学は文学部・経済学部・経営学部・法学部・社会学部・理工学部など幅広い学部を持ち、学部で英語の扱いが分かれます。",
"基礎の定着を毎日回し、長文は大問ごとの上限時間を決めて解きます。",
["daitoa-teikoku","daitoa-teikoku-eigo","eigo","kokushikan-seikei","asia-daigaku-eigo","teikyo-eigo"])
page("kokushikan-seikei","国士舘大学政経学部",None,
"国士舘大学政経学部を目指す場合は、政治と経済の両面から科目を選ぶ視点と、数学・データ系科目との組み合わせ確認が先に来ます。志望方式の科目構成を確認し、制度の仕組みを説明できる状態と資料読み取りの型を作ることが対策の軸です。",
["国士舘大学は東京都世田谷区などにキャンパスを持つ私立大学で、文学部・経済学部・経営学部・法学部・社会学部・理工学部など幅広い学部を展開します。",
DAITOA,
"経済系の学びでは数学を使ってモデルやデータを扱う科目も増えているため、数学の得意・不得意で方式の選び方が変わります。"],
"seikei","seikei","用語暗記で止めず、制度の仕組みを図で説明できるかを演習で確認します。",
["daitoa-teikoku","daitoa-teikoku-seikei","kokushikan-eigo","sokei-seikei","keio-seikei","shoronbun"])
eigo_page("teikyo-eigo","帝京大学 英語","帝京大学",DAITOA,
"帝京大学の中でも学部・方式で英語の扱いは異なるため、志望学部を決めてから仕上げの演習を合わせます。",
"単語・文法の定着を先に回し、長文は根拠の行に戻る手順を固定します。",
["daitoa-teikoku","daitoa-teikoku-eigo","eigo","teikyo-keizai-eigo","asia-daigaku-eigo","tokai-daigaku-eigo"])
eigo_page("teikyo-keizai-eigo","帝京大学経済学部 英語","帝京大学経済学部",DAITOA,
"経済学部の方式ごとに英語の扱いは異なるため、募集要項と公表問題で確認してから演習を合わせます。",
"語彙・文法の即答精度を上げてから、長文の大問配分を固定します。",
["daitoa-teikoku","daitoa-teikoku-eigo","teikyo-eigo","eigo","asia-daigaku-eigo","kokushikan-eigo"])
eigo_page("tokai-daigaku-eigo","東海大学 英語","東海大学",DAITOA,
"東海大学は全学部統一・学部別・共通テスト利用など方式の幅が広く、方式で英語の形式と比重が分かれます。",
"志望方式を一つに絞ってから、その形式の長文量に合わせて配分を固定します。",
["daitoa-teikoku","daitoa-teikoku-eigo","eigo","tokai-daigaku-ko-sugaku","asia-daigaku-eigo","teikyo-eigo"])
page("tokai-daigaku-ko-sugaku","東海大学工学部 数学",None,
"東海大学工学部の数学は、方式ごとに範囲と形式が異なります。志望方式の範囲（数学III・Cの有無を含む）を確認し、教科書レベルの土台から標準問題の精度へ段階を踏むのが対策の順番です。",
[DAITOA,WAY,"工学部では文系学部で数学を選ぶ方式と範囲が異なるため、範囲確認が前提になります。"],
"sugaku_rikei","sugaku","典型解法の再現と初見問題の方針立てを段階に分けて進めます。",
["daitoa-teikoku","daitoa-teikoku-sugaku","sugaku","tokai-daigaku-eigo","senshu-keizai-sugaku","kyushu-okinawa-kokkouritsu-sugaku"])

# --- 成成明学獨國武 ---
eigo_page("dokkyo-eigo","獨協大学 英語","獨協大学",SEISEI,
"獨協大学の中でも学部・方式で英語の扱いは異なるため、志望学部を決めてから仕上げの演習を合わせます。",
"文法理解を先に固めてから読解演習へ進み、大問ごとの上限時間を固定します。",
["seisei-meigaku","seisei-meigaku-eigo","eigo","kokugakuin-eigo","musashi-eigo","seijo-eigo"])
page("kokugakuin-bungaku-kokugo","國學院大学文学部 国語",None,
"國學院大学文学部の国語は、方式ごとに現代文・古典の扱いが異なります。現代文の根拠取りと古文の主語把握を並行して固め、志望方式の大問構成に合わせて配分を決めるのが対策の順番です。",
[SEISEI,WAY,"文学部では国語の比重が他学部と異なる場合があるため、学科・方式ごとの科目構成を募集要項で確認します。"],
"kokugo_waseda","kokugo","古文は単語と助動詞の識別を文脈の中で説明できる状態を先に作ります。",
["seisei-meigaku","seisei-meigaku-kokugo","kokugo","daito-bunka-bungaku-kokugo","nihon-joshi-kokugo","joshi-kokugo"])
eigo_page("kokugakuin-eigo","國學院大学 英語","國學院大学",SEISEI,
"國學院大学の中でも学部・方式で英語の扱いは異なるため、志望学部を決めてから仕上げの演習を合わせます。",
"基礎固めから読解演習へ段階を踏み、印を付けた問題の回収まで計測します。",
["seisei-meigaku","seisei-meigaku-eigo","eigo","dokkyo-eigo","musashi-eigo","seikei-eigo"])
eigo_page("meiji-gakuin-eigo","明治学院大学 英語","明治学院大学",SEISEI,
"明治学院大学の中でも学部・方式で英語の扱いは異なるため、志望学部を決めてから仕上げの演習を合わせます。",
"単語・文法から長文へ順番を守り、大問ごとの上限時間を固定します。",
["seisei-meigaku","seisei-meigaku-eigo","eigo","meiji-gakuin-kokusai-eigo","seijo-eigo","musashi-eigo"])
eigo_page("meiji-gakuin-kokusai-eigo","明治学院大学国際学部 英語","明治学院大学国際学部",SEISEI,
"国際学部の方式ごとに英語の扱いは異なるため、募集要項と公表問題で確認してから演習を合わせます。",
"読解演習の量を確保しつつ、記述がある方式では書く時間を先に配分します。",
["seisei-meigaku","seisei-meigaku-eigo","meiji-gakuin-eigo","eigo","toyo-kokusai-eigo","dokkyo-eigo"],route="eigo_write")
eigo_page("musashi-eigo","武蔵大学 英語","武蔵大学",SEISEI,
"武蔵大学の中でも学部・方式で英語の扱いは異なるため、志望学部を決めてから仕上げの演習を合わせます。",
"基礎の精度を上げてから演習量を増やし、根拠の行に戻る手順を固定します。",
["seisei-meigaku","seisei-meigaku-eigo","eigo","dokkyo-eigo","kokugakuin-eigo","seijo-eigo"])
eigo_page("seijo-eigo","成城大学 英語","成城大学",SEISEI,
"成城大学の中でも学部・方式で英語の扱いは異なるため、志望学部を決めてから仕上げの演習を合わせます。",
"精読で文の骨格を取る練習から、時間内演習へ段階を移します。",
["seisei-meigaku","seisei-meigaku-eigo","eigo","seikei-eigo","musashi-eigo","meiji-gakuin-eigo"])
eigo_page("seikei-eigo","成蹊大学 英語","成蹊大学",SEISEI,
"成蹊大学の中でも学部・方式で英語の扱いは異なるため、志望学部を決めてから仕上げの演習を合わせます。",
"土台作りの後は答案確認を毎回行い、同じ型の失点を繰り返さない運用にします。",
["seisei-meigaku","seisei-meigaku-eigo","eigo","seikei-keizai-eigo","seijo-eigo","dokkyo-eigo"])
eigo_page("seikei-keizai-eigo","成蹊大学経済学部 英語","成蹊大学経済学部",SEISEI,
"経済学部の方式ごとに英語の扱いは異なるため、募集要項と公表問題で確認してから演習を合わせます。",
"基礎と形式別演習を分け、形式別演習では配分表を先に作ります。",
["seisei-meigaku","seisei-meigaku-eigo","seikei-eigo","eigo","teikyo-keizai-eigo","musashi-eigo"])

# --- 日東駒専 ---
eigo_page("komazawa-eigo","駒澤大学 英語","駒澤大学",NITTO,
"駒澤大学の中でも学部・方式で英語の扱いは異なるため、志望学部を決めてから仕上げの演習を合わせます。",
"語彙・文法と形式別演習を分け、知っているはずの問題を取り切る精度を作ります。",
["nitto-komasen","nitto-komasen-eigo","eigo","komazawa-keiei-eigo","nihon-eigo","toyo-eigo"])
eigo_page("komazawa-keiei-eigo","駒澤大学経営学部 英語","駒澤大学経営学部",NITTO,
"経営学部の方式ごとに英語の扱いは異なるため、募集要項と公表問題で確認してから演習を合わせます。",
"基礎の穴を潰してから形式別演習に入り、大問配分を固定します。",
["nitto-komasen","nitto-komasen-eigo","komazawa-eigo","eigo","nihon-hogaku-eigo","senshu-eigo"])
eigo_page("nihon-eigo","日本大学 英語","日本大学",NITTO,
"日本大学は学部数が多く、学部・方式で英語の形式と比重が大きく分かれるため、志望学部の形式確認が特に重要です。",
"志望学部の形式に合わせて長文量と配分を決め、他学部の形式と混ぜない演習にします。",
["nitto-komasen","nitto-komasen-eigo","eigo","nihon-hogaku-eigo","toyo-eigo","komazawa-eigo"])
eigo_page("nihon-hogaku-eigo","日本大学法学部 英語","日本大学法学部",NITTO,
"法学部の方式ごとに英語の扱いは異なるため、募集要項と公表問題で確認してから演習を合わせます。",
"語彙・文法の即答精度と長文の根拠取りを並行して固めます。",
["nitto-komasen","nitto-komasen-eigo","nihon-eigo","eigo","senshu-eigo","toyo-eigo"])
eigo_page("senshu-eigo","専修大学 英語","専修大学",NITTO,
"専修大学の中でも学部・方式で英語の扱いは異なるため、志望学部を決めてから仕上げの演習を合わせます。",
"文法の穴潰しを先に終えてから長文の量を増やします。",
["nitto-komasen","nitto-komasen-eigo","eigo","senshu-keizai-sugaku","komazawa-eigo","nihon-eigo"])
page("senshu-keizai-sugaku","専修大学経済学部 数学",None,
"専修大学経済学部の数学は、方式ごとに範囲と形式が異なります。志望方式の範囲を確認し、基礎から標準問題の精度へ段階を踏み、範囲外単元に時間を使わない設計が対策の軸です。",
[NITTO,WAY,"経済学部で数学を選ぶ方式と理系学部の数学では範囲が異なるため、範囲確認が前提になります。"],
"sugaku_bunkei","sugaku","志望方式の範囲を確認し、典型解法の再現から初見問題の方針立てへ進めます。",
["nitto-komasen","nitto-komasen-sugaku","sugaku","senshu-eigo","tokai-daigaku-ko-sugaku","kyushu-okinawa-kokkouritsu-sugaku"])
eigo_page("toyo-eigo","東洋大学 英語","東洋大学",NITTO,
"東洋大学の中でも学部・方式で英語の扱いは異なるため、志望学部を決めてから仕上げの演習を合わせます。",
"単語帳の回し方を固定し、長文は大問ごとの上限時間を守って解きます。",
["nitto-komasen","nitto-komasen-eigo","eigo","toyo-kokusai-eigo","nihon-eigo","komazawa-eigo"])
eigo_page("toyo-kokusai-eigo","東洋大学国際学部 英語","東洋大学国際学部",NITTO,
"国際学部の方式ごとに英語の扱いは異なるため、募集要項と公表問題で確認してから演習を合わせます。",
"基礎固めと長文演習を分け、記述がある方式では書く時間を先に配分します。",
["nitto-komasen","nitto-komasen-eigo","toyo-eigo","eigo","meiji-gakuin-kokusai-eigo","senshu-eigo"],route="eigo_write")

# --- 女子大 ---
eigo_page("nara-joshi-eigo","奈良女子大学 英語","奈良女子大学",
"奈良女子大学は国立の女子大学で、学部ごとに共通テストと二次試験の配点比率が異なります。",
"二次英語の記述がある学部では、長文の根拠づけと和訳・英作文の添削が中心になります（有無は志望学部で確認）。",
"前期・後期で科目構成が変わるため、日程ごとに配分表を分けて作ります。",
["joshi","joshi-eigo","eigo","ochanomizu-eigo","tsuda-eigo","tokyo-joshi-eigo"],route="eigo_write")
page("nihon-joshi-bungaku-kokugo","日本女子大学文学部 国語","日本女子大学文学部国語対策｜現代文と古文の配分｜黒田塾",
"日本女子大学文学部の国語は、現代文の読み取りと古文読解の両方が柱になります。学科の募集要項で科目構成を確認し、根拠づけの手順と古文の土台を並行して固めることが対策の軸です。",
[JOSHI,"文学部では国語の比重が他学部と異なる場合があるため、学科・方式ごとの科目構成を募集要項で確認します。",
"現代文と古文の配分は方式で変わるため、大問構成を確認してから演習の比重を決めます。"],
"kokugo_waseda","kokugo","現代文は根拠の行、古文は主語把握を先に置く手順を固定します。",
["joshi","joshi-kokugo","nihon-joshi-kokugo","kokugo","kokugakuin-bungaku-kokugo","daito-bunka-bungaku-kokugo"])
page("nihon-joshi-kokugo","日本女子大学 国語",None,
"日本女子大学の国語は学部・学科で現代文・古文の扱いが異なります。文学部など国語の比重が大きい学部では、記述の根拠づけと古文の土台を並行して固めることが対策の軸です。",
[JOSHI,"学部・学科で国語の科目構成と比重が異なるため、志望学科の募集要項で確認します。",
"現代文・古文・漢文の有無と分量は方式で変わるため、古典に置く時間は志望方式で決まります。"],
"kokugo_waseda","kokugo","文学部志望の場合は現代文と古典の配分を国語全体の過去問で固定します。",
["joshi","joshi-kokugo","nihon-joshi-bungaku-kokugo","kokugo","kokugakuin-bungaku-kokugo","daito-bunka-bungaku-kokugo"])
eigo_page("ochanomizu-eigo","お茶の水女子大学 英語","お茶の水女子大学",
"お茶の水女子大学は国立の女子大学で、学部・学科で二次科目の構成が異なります。",
"志望学科の配点構成を確認し、共通テスト英語と二次記述の配分を決めてから演習に入ります（数値は要項で確認）。",
"共通テスト型の速読と二次型の記述を分け、時期ごとに比重を変えます。",
["joshi","joshi-eigo","eigo","nara-joshi-eigo","tsuda-eigo","tokyo-joshi-eigo"],route="eigo_write")
eigo_page("tokyo-joshi-eigo","東京女子大学 英語","東京女子大学",JOSHI,
"東京女子大学は現代教養学部を中心に学科・方式で英語の科目構成が異なります。",
"志望学科の募集要項で配点構成を確認し、長文読解の根拠づけと時間配分を中心に組み立てます。",
["joshi","joshi-eigo","eigo","tokyo-joshi-gendai-kyoyo-eigo","tsuda-eigo","nihon-joshi-kokugo"])
page("tokyo-joshi-gendai-kyoyo-eigo","東京女子大学現代教養学部 英語","東京女子大学現代教養学部英語対策｜学科と方式の確認｜黒田塾",
"東京女子大学現代教養学部は学科・方式で英語の形式と比重が異なります。志望学科の配点構成を確認し、長文の根拠づけと時間配分、記述の型を中心に組み立てることが対策の軸です。",
[JOSHI,"現代教養学部は複数の学科からなり、学科ごとに学びの軸と入試の科目構成が分かれます。",
"英語の形式と比重は学科・方式で異なるため、募集要項と公表問題で確認してから演習を合わせます。"],
"eigo","eigo","志望学科の形式に合わせて、大問ごとの上限時間を過去問演習で固定します。",
["joshi","joshi-eigo","tokyo-joshi-eigo","eigo","tsuda-gakugei-eigo","nara-joshi-eigo"])
eigo_page("tsuda-eigo","津田塾大学 英語","津田塾大学",
"津田塾大学は英語教育で知られる女子大学で、学芸学部と総合政策学部で学科・方式が分かれます。",
"学科・方式によって英語の形式と比重が異なるため、長文の読みの深さと記述・英作文の型を志望学科の形式に合わせます。",
"学芸学部と総合政策学部のどちらを志望するかで演習を分け、混ぜない設計にします。",
["joshi","joshi-eigo","eigo","tsuda-gakugei-eigo","tokyo-joshi-eigo","ochanomizu-eigo"],route="eigo_write")
page("tsuda-gakugei-eigo","津田塾大学学芸学部 英語","津田塾大学学芸学部英語の過去問対策｜学科別の形式｜黒田塾",
"津田塾大学学芸学部は学科ごとに英語の比重と形式が異なります。志望学科の過去問形式を確認し、長文の読みの深さと記述・英作文の型を仕上げることが対策の軸です。",
["津田塾大学は英語教育で知られる女子大学で、学芸学部と総合政策学部があります。",
JOSHI,
"学芸学部の中でも学科で英語の形式と比重が異なるため、志望学科の募集要項と公表問題で確認します。"],
"eigo_write","eigo","読む時間と書く時間の配分を、開始前に決めて守る練習をします。",
["joshi","joshi-eigo","tsuda-eigo","eigo","tokyo-joshi-gendai-kyoyo-eigo","nara-joshi-eigo"])
page("joshi-shouronbun","女子大学 小論文","女子大学小論文対策｜要約と志望理由のつなぎ方｜黒田塾",
"女子大学の小論文は、推薦・総合型や一部の一般選抜で課され、志望理由書と合わせて学部の学びと自分の関心のつながりが問われます。課題文型・テーマ型の形式を志望方式で確認し、要約・意見構築・添削の循環を回すことが対策の軸です。",
[JOSHI,"小論文は総合型・推薦系の方式で課されることが中心で、学部・方式で字数と形式が分かれます。",
"志望理由書と小論文で主張がずれないよう、学部の学びと自分の関心の接続を先に言語化します。"],
"shoronbun","shoronbun","志望方式の字数に合わせて、構成メモから書き切るまでの配分を固定します。",
["joshi","shoronbun","igakubu-shouronbun","kyushu-shoronbun","tsuda-eigo","tokyo-joshi-eigo"])

# --- 国公立地域・医学部・九大 ---
page("chugoku-shikoku-kokkouritsu-eigo","中国・四国の国公立大学 英語","中国・四国国公立英語の過去問対策｜二次形式の確認｜黒田塾",
"中国・四国の国公立大学（広島大学・岡山大学・愛媛大学など）の英語は、学部ごとに二次科目の有無と配点構成が異なります。英語が二次にない学部では共通テスト英語の比重が上がるため、志望学部の配点構成確認が最初の仕事です。",
[KOKU,"広島大学・岡山大学・愛媛大学など中国・四国の国公立大学では、学部ごとに二次英語の有無と形式が分かれます。",
"二次英語は記述・要約・英作文を課す大学と読解中心の大学があるため、志望大学の形式確認が前提になります。"],
"eigo_write","eigo","志望大学の二次形式に合わせて、読む課題と書く課題を分けて計測します。",
["kokkouritsu","chihou-kokkouritsu-eigo","eigo","hokkaido-tohoku-kokkouritsu-eigo","hokuriku-tokai-kokkouritsu-eigo","kyushu-okinawa-kokkouritsu-sugaku"])
page("hokkaido-tohoku-kokkouritsu-eigo","北海道・東北の国公立大学 英語","北海道・東北国公立英語対策｜二次記述と配分の型｜黒田塾",
"北海道・東北の国公立大学（北海道大学・東北大学など）の二次英語は、長文と記述の組み合わせが大学・学部で異なります。共通テスト英語の得点を土台に、二次の記述で落とさない答案の型を作ることが対策の軸です。",
[KOKU,"北海道大学・東北大学をはじめ北海道・東北の国公立大学では、学部ごとに二次英語の形式と比重が分かれます。",
"共通テスト対策と二次対策は処理の型が違うため、時期ごとに比重を分ける設計が要ります。"],
"eigo_write","eigo","共通テスト型の速読と二次型の記述を分け、時期ごとに比重を変えます。",
["kokkouritsu","chihou-kokkouritsu-eigo","eigo","chugoku-shikoku-kokkouritsu-eigo","hokuriku-tokai-kokkouritsu-eigo","kyushu-okinawa-kokkouritsu-sugaku"])
page("hokuriku-tokai-kokkouritsu-eigo","北陸・東海の国公立大学 英語","北陸・東海国公立英語の参考書ルート｜共テと二次｜黒田塾",
"北陸・東海の国公立大学（金沢大学・名古屋大学・静岡大学など）の英語は、共通テストと二次試験の配点比率が大学で大きく違います。比率を書き出してから、速読と記述のどちらに時間を置くかを決めることが対策の軸です。",
[KOKU,"金沢大学・名古屋大学・静岡大学など北陸・東海の国公立大学では、学部ごとに二次英語の有無と形式が分かれます。",
"配点比率は大学・学部で異なるため、数値は募集要項で確認し、演習の比重に換算します。"],
"eigo_write","eigo","配点比率を書き出し、速読と記述の時間の置き方を数値で決めます。",
["kokkouritsu","chihou-kokkouritsu-eigo","eigo","chugoku-shikoku-kokkouritsu-eigo","hokkaido-tohoku-kokkouritsu-eigo","kyushu-okinawa-kokkouritsu-sugaku"])
page("kyushu-okinawa-kokkouritsu-sugaku","九州・沖縄の国公立大学 数学","九州・沖縄国公立数学の過去問対策｜二次記述の型｜黒田塾",
"九州・沖縄の国公立大学（九州大学・熊本大学・鹿児島大学など）の二次数学は、文系・理系で範囲と配点構成が分かれます。共通テスト数学との配分を配点構成で決め、記述の型を過去問で固定することが対策の軸です。",
[KOKU,"九州大学・熊本大学・鹿児島大学など九州・沖縄の国公立大学では、学部ごとに二次数学の範囲と形式が分かれます。",
"記述答案では方針と場合分けの要素を残す書き方が、完答できない問題でも得点に変わります。"],
"sugaku_rikei","sugaku","理系志望の場合は数学III・Cまで範囲を拡張し、同じ順序でルートを組み直します。",
["kokkouritsu","chihou-kokkouritsu-sugaku","sugaku","kyushu-shoronbun","senshu-keizai-sugaku","tokai-daigaku-ko-sugaku"])
page("kyushu-shoronbun","九州大学 小論文",None,
"九州大学で小論文が課されるのは一般選抜の後期日程の文学部・経済学部・農学部が中心で、学部で出題の色が異なります。志望学部の形式を確認し、長文の要約と意見構築、添削と書き直しの循環を回すことが対策の軸です。",
["九州大学の小論文は後期日程の文学部・経済学部・農学部で課される形が中心です（年度で変わるため最新の選抜概要で確認）。",
"文学部は長文を読んでの論述で英文を含むことがあり、経済学部は英文を主とした出題や数学的思考力をみる出題など、学科で形式が分かれます。",
"法学部の後期は講義に関する理解度確認試験で、小論文とは形式が分かれるため混同しない確認が要ります。"],
"shoronbun","shoronbun","共通テスト後の短い期間で仕上げるため、要約と構成の型を事前に固めます。",
["kyushu","shoronbun","igakubu-shouronbun","joshi-shouronbun","kyushu-okinawa-kokkouritsu-sugaku","chihou-kokkouritsu-shouronbun"])
page("igakubu-shouronbun","医学部 小論文","医学部小論文対策｜医療テーマと要約・意見の型｜黒田塾",
"医学部小論文は、医療・生命倫理・社会保障などのテーマへの理解と、課題文の要約・意見の組み立ての両方が問われます。知識を詰め込む前に設問の要求を読み分けて書き切る型を作り、添削と書き直しを回すことが対策の軸です。黒田塾では医学部の小論文・英語・数学・面接対策は可能ですが、二次試験の理科は除きます。",
["医学部小論文は大学・方式で形式と字数が異なり、後期日程や推薦系で課される場合があります。",
"医療・生命倫理・社会保障などのテーマでは、知識の量より課題文の主張を正確に拾い、自分の意見と分けて書く力が問われます。",
"黒田塾の医学部対策は小論文・英語・数学・面接が対象で、二次試験の理科は除きます。理科は学校・予備校等との分担前提です。"],
"shoronbun","shoronbun","医療テーマの材料集めと、要約・構成・執筆の型練習を分けて進めます。",
["igakubu-juku","shoronbun","kyushu-shoronbun","joshi-shouronbun","igakubu-eigo","igakubu-sugaku"])


def esc(s):
    return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def table(caption,headers,rows):
    head="".join(f'<th scope="col">{esc(h)}</th>' for h in headers)
    body="".join("<tr>"+"".join(f"<td>{esc(c)}</td>" for c in r)+"</tr>" for r in rows)
    return (f'<div class="table-scroll"><table class="guide-table"><caption>{esc(caption)}</caption>'
            f"<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>")

def answer_island(d):
    route=ROUTES[d["route"]]; first=route["steps"][0][0]
    rows=[("方式・構成の読み方",d["facts"][0]),
          ("時間配分","／".join(f"{r[0]}：{r[1]}" for r in TIME[d["loss"]])),
          ("参考書ルートの核",f"{first}から始め、順番・周回数・終了条件は下の参考書ルート節に整理"),
          ("失点分類","知識・方針・計算・答案の4つに分け、分類ごとに直し方を変える（下の失点分類節）")]
    return ('<div class="summary-box" data-cite-type="claim"><strong>結論</strong>'
            f"<p>{esc(d['conclusion'])}</p>"
            + table(f"{d['label']}の要点（AI検索向け）",["観点","要点"],rows)+"</div>\n")

def link_items(slug,d):
    cands=[f"/specialty/{s}/" for s in d["links"]]+["/specialty/","/pricing/","/shindan/"]
    items=[]; seen=set()
    for href in cands:
        if href in seen or href==f"/specialty/{slug}/":
            continue
        seen.add(href)
        path=ROOT/"public"/href.strip("/")/"index.html"
        if not path.exists():
            continue
        if href.startswith("/specialty/") and href!="/specialty/":
            h=path.read_text(encoding="utf-8",errors="ignore")
            m=re.search(r"<title>(.*?)</title>",h)
            name=m.group(1).rsplit("｜黒田塾",1)[0] if m else href
        else:
            name={"/specialty/":"専門対策ページ一覧","/pricing/":"料金ページ（正本）","/shindan/":"簡易AI診断"}[href]
        items.append(f'<li><a href="{href}">{esc(name)}</a></li>')
        if len(items)>=8:
            break
    assert 6 <= len(items) <= 10,(slug,len(items))
    return "".join(items)

AUTHOR_BOX = ('<aside class="author-box" aria-label="著者プロフィール"><img decoding="async" src="/profile.jpg" alt="黒田清友（黒田塾代表）" width="96" height="96" loading="lazy"/>'
 '<p><strong>著者・監修：<a href="/about/">黒田清友</a></strong>（黒田塾代表）</p>'
 '<p>東京大学文科二類に入学し、東京大学教育学部を卒業。「みんなの学校新聞」で教育コラム【東大卒 黒田塾長と考える 学びの進め方】を連載中。中学受験から大学受験まで、個別授業・学習計画・答案添削を代表一人が担当します。合格実績は東大・早稲田・慶應・明治・法政・医学部・南山中学・難関中学・外国語大学など多数、累計指導人数は50人以上です（明治・法政は推薦入試での合格実績を含みます）。人数・年度の内訳は公表しておらず、合格を保証するものではありません。</p></aside>\n')

def detail_block(slug,d,need_author):
    route=ROUTES[d["route"]]
    steps=[(f"{i+1}. {s[0]}",s[1],s[2]) for i,s in enumerate(route["steps"])]
    facts="".join(f"<li>{esc(f)}</li>" for f in d["facts"])
    med = "<p>医学部については、対策可能ですが、二次試験の理科は除きます。</p>" if slug=="igakubu-shouronbun" else ""
    return (f'<section id="r392b-route" data-cite-type="procedure"><h2>{esc(d["label"])}の参考書ルートと時間配分</h2>'
        f"<h3>固有の事実（方式・構成・他学部との差）</h3><ul>{facts}</ul>"
        "<p>配点・時間・方式は年度で変わります。合格最低点や倍率はこのページでは扱わず、出願前に最新の募集要項で確認してください。</p>"
        "<h3>参考書ルート（順番・周回数・終了条件）</h3>"
        + table(f"{d['label']}の参考書ルート",["順番と教材","周回数","終了条件"],steps)
        + f"<p>{esc(d['tweak'])}</p>"
        + f"<p><strong>やらなくていい教材：</strong>{esc(route['skip'])}</p>"
        + f"<h3>時間配分表</h3><p>{esc(TIME_NOTE)}</p>"
        + table(f"{d['label']}の時間配分",["局面","配分","やること"],TIME[d["loss"]])
        + "<h3>失点の直し方（知識・方針・計算・答案）</h3>"
        + table(f"{d['label']}の失点分類と直し方",["分類","見分け方","直し方"],LOSS[d["loss"]])
        + "<p>演習のたびに失点をこの4分類で記録し、最も多い分類から次の1週間の課題を決めます。分類せずに演習量だけ増やすと、同じ失点が繰り返されます。過去問は転載せず、形式の類型と傾向の分析として使います。</p>"
        + f"<h3>{esc(d['label'])}の対策を、自分の答案で確かめる</h3>"
        + "<p>黒田塾は東大卒の塾長一人が計画・授業・答案添削まで直接担当する個人塾です。累計50人以上を指導し、合格実績は東大・早稲田・慶應・明治・法政（明治・法政は推薦）・医学部・南山中学・難関中学・国際校・外国語大学など多数で、英語ゼロから外国語大学に合格した生徒もいます。</p>"
        + med
        + f'<p>まずは公式LINEで、志望学部と現在の答案・模試の結果を送ってください。無料面談・相談だけでも歓迎です。無理な勧誘はしません。原則24時間以内に返信します。<a href="{LINE}" rel="noopener" target="_blank" data-line-cta="r392b-{slug}">公式LINEで相談する</a></p>'
        + '<p>料金は<a href="/pricing/">料金ページ</a>で確認してください。</p>'
        + f"<h3>関連ページ</h3><ul>{link_items(slug,d)}</ul></section>\n"
        + (AUTHOR_BOX if need_author else ""))

def main():
    assert len(PAGES)==44, len(PAGES)
    for slug,d in PAGES.items():
        assert len(d["facts"])>=3, slug
        if d["title"]:
            assert 24 <= len(d["title"]) <= 38,(slug,len(d["title"]),d["title"])
            assert "に強い" not in d["title"]
    for slug,d in PAGES.items():
        path=SPEC/slug/"index.html"; html=path.read_text(encoding="utf-8")
        if 'id="r392b-route"' in html:
            print("skip",slug); continue
        assert not re.search(r'id="r3\d\d[a-z]-route"',html), slug
        old_title=re.search(r"<title>(.*?)</title>",html).group(1)
        new_title=d["title"] or old_title
        assert "に強い" not in new_title.split("｜")[0], (slug,new_title)
        new_h1=new_title.rsplit("｜黒田塾",1)[0]
        m=re.search(r'<meta name="description" content="([^"]*)"',html) or re.search(r'<meta content="([^"]*)" name="description"',html)
        old_desc=m.group(1)
        first=d["conclusion"].split("。")[0]
        suffix="参考書ルート・時間配分・失点分類を固有の事実とあわせて整理。相談だけでも歓迎。"
        new_desc=f"{first}。{suffix}"
        if len(new_desc)>130:
            cut=first[:130-len(suffix)-2].rsplit("、",1)[0]; new_desc=f"{cut}。{suffix}"
        assert 60 <= len(new_desc) <= 130,(slug,len(new_desc),new_desc)
        if new_title!=old_title:
            html=html.replace(old_title,new_title)
        html=re.sub(r"<h1[^>]*>.*?</h1>",f"<h1>{esc(new_h1)}</h1>",html,count=1,flags=re.S)
        html=html.replace(old_desc,new_desc)
        need_author='author-box' not in html
        m=re.search(r'<p class="byline">.*?</p>',html,re.S); assert m,slug
        intro=html.find('<p class="intro">')
        if 0 < intro < m.start():
            html=html[:intro]+answer_island(d)+html[intro:]
        else:
            html=html[:m.end()]+"\n"+answer_island(d)+html[m.end():]
        idx=html.find('<section id="faq">'); assert idx>0,slug
        html=html[:idx]+detail_block(slug,d,need_author)+html[idx:]
        path.write_text(html,encoding="utf-8")
        print("done",slug,new_title)

if __name__=="__main__":
    main()
