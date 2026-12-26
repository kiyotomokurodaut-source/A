#!/usr/bin/env python3
"""r505: 合格最低点データが無い医学部6校の専用ページ新規作成。

対象は r504 の棚卸しで「専用ページが無い」と判明した6校：
国際医療福祉大学・杏林大学・東京女子医科大学・東北医科薬科大学・
獨協医科大学・聖マリアンナ医科大学。いずれも入試マップ・データセット
（anaba-dataset.csv）に合格最低点の値が無い（志願者等の行のみ）。

r501〜r503と同じ方式：帝京大学医学部ページ（/specialty/teikyo-igaku/）を
雛形に、大学固有の差分を差し替えて6ページを生成する。ただし本波では
合格最低点の分析節は作らない。代わりに、データセットに実在する検証済み
項目（志願者数・合格者数・実質倍率、いずれも出典種別＝公式）を使った
「入試データの節」を作り、合格最低点については「公式に公表されていない」
旨を節内とFAQで明記する。データセットに無い項目は一切書かない。

冪等：既存ディレクトリがあるページ、既存リンクがある配線先はスキップする。
リンク配線：医学部ハブ2件（igakubu-shiritsu / igakubu-juku）＋ r501〜r503
新規10ページの same-level節へ相互リンクを追加する。
"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
TEMPLATE = (PUB / "specialty" / "teikyo-igaku" / "index.html").read_text(encoding="utf-8")
TODAY = "2026-12-26"
TODAY_JP = "2026年12月26日"

# 既存の私立医学部専用ページ（r503の ALL_NEW + MED_SIBLINGS を統合）
MED_SIBLINGS = [
    ("kanazawa-ika", "金沢医科大学医学部対策"),
    ("kawasaki-ika", "川崎医科大学医学部対策"),
    ("aichi-ika", "愛知医科大学医学部対策"),
    ("fujita-ika", "藤田医科大学医学部対策"),
    ("kansai-ika", "関西医科大学医学部対策"),
    ("iwate-ika", "岩手医科大学医学部対策"),
    ("saitama-ika", "埼玉医科大学医学部対策"),
    ("toho-igaku", "東邦大学医学部対策"),
    ("hyogo-ika", "兵庫医科大学医学部対策"),
    ("osaka-ika-yakka", "大阪医科薬科大学医学部対策"),
    ("kitasato-igaku", "北里大学医学部対策"),
    ("teikyo-igaku", "帝京大学医学部対策"),
    ("tokyo-ika", "東京医科大学医学部対策"),
    ("juntendo-igaku", "順天堂大学医学部対策"),
    ("jikei-igaku", "東京慈恵会医科大学医学部対策"),
    ("showa-igaku", "昭和医科大学医学部対策"),
    ("nihon-ika-igaku", "日本医科大学医学部対策"),
    ("fukuoka-daigaku-igaku", "福岡大学医学部対策"),
]

CONFIGS = [
    {
        "slug": "kokusai-iryo-fukushi-igaku",
        "name": "国際医療福祉大学",
        "full": "国際医療福祉大学医学部",
        "pref": "千葉県",
        "region_word": "関東",
        "pref_page": "/specialty/chiba/",
        "pref_label": "千葉県の大学受験対策",
        "region_page": "/specialty/kanto-chiho/",
        "region_label": "関東地方の大学受験対策",
        "official": "https://www.iuhw.ac.jp/",
        "source_label": "国際医療福祉大学公式「2026年度入学試験集計表【医学部】」",
        "source_url": "https://narita.iuhw.ac.jp/gakubu/igakubu/admission/assets/admission2026.pdf",
        "source_link_text": "公式PDF",
        "campus_answer": "国際医療福祉大学医学部は千葉県に置かれています。学年ごとの学ぶ場所（キャンパス）は最新の大学案内と公式サイトで確認してください。",
        "heigan_q": "国際医療福祉大学医学部と関東の他の私立医学部を併願できますか？",
        # 大学本部は栃木県のため、r371a節の「○○は千葉県の私立大学です」という
        # 置換結果を、医学部についての正確な表現へ後修正する
        "univ_loc_fix": (
            "国際医療福祉大学は千葉県の私立大学です",
            "国際医療福祉大学の医学部は千葉県に置かれています",
        ),
        "data_intro": (
            "国際医療福祉大学は、入学試験集計表を公式に公表しています。このページでは医学部医学科の一般選抜の値を扱います。"
            "合格最低点は公式資料に記載がなく、公表されているのは一次選考合格者の平均点（率72.6%）のみです。"
            "平均点は最低点ではないため、このページでは合格最低点の分析は行わず、志願者・合格者・倍率のデータだけを扱います。"
            "一次選考は英語・数学・理科2科目です。"
        ),
        "data_caption": "国際医療福祉大学 医学部医学科 一般選抜の志願者・合格者・実質倍率（2026年度・公式公表値。合格最低点は公式に公表されていない）",
        "data_row": ("医学部 医学科（一般選抜）", "2,802人", "310人", "9.04倍"),
        "data_reading_h": "読み方：合格最低点が公表されていないため、目標は倍率と過去問の得点推移で置く",
        "data_reading": (
            "一般選抜の志願者は2,802人、正規合格者は310人（補欠候補者271人は含まない）で、実質倍率は9.04倍（志願者÷正規合格者の計算値）です。"
            "合格最低点は公式に公表されていないため、「何点取ればよいか」は公表値では分かりません。"
            "公表されている一次選考合格者平均点（率72.6%）は合格者の平均であり、最低点ではありません。"
            "目標設定は、過去問演習での得点推移と模試の判定を組み合わせて行う必要があります。"
        ),
        "data_priorities": [
            "合格最低点が公表されていない前提で、過去問演習の得点推移を記録し、目標は一次選考合格者の平均点水準を安定して超える方向に置く",
            "一次選考は英語・数学・理科2科目のため、1科目の失点を他の科目で補える配分になっていないか面談で確認する",
            "正規合格者310人とは別に補欠候補者271人が公表されているため、補欠・繰上りの扱いも含めて出願計画を立てる",
        ],
        "data_faqs": [
            (
                "国際医療福祉大学医学部の合格最低点は公表されていますか？",
                "公表されていません。公式「2026年度入学試験集計表【医学部】」に合格最低点の記載はなく、公表されているのは一次選考合格者の平均点（率72.6%）のみです。平均点は最低点とは異なるため、このページでは合格最低点の値は扱いません。",
            ),
            (
                "国際医療福祉大学医学部の倍率はどのくらいですか？",
                "2026年度一般選抜では、志願者2,802人に対して正規合格者310人で、実質倍率は9.04倍（志願者÷正規合格者の計算値）です（国際医療福祉大学公式「2026年度入学試験集計表【医学部】」による）。補欠候補者271人は正規合格者に含まれていません。",
            ),
            (
                "国際医療福祉大学医学部の一次選考の科目は何ですか？",
                "英語・数学・理科2科目です（国際医療福祉大学公式「2026年度入学試験集計表【医学部】」に基づく入試マップ・データセットによる）。配点や日程は出願年度の募集要項で確認してください。",
            ),
        ],
    },
    {
        "slug": "kyorin-igaku",
        "name": "杏林大学",
        "full": "杏林大学医学部",
        "pref": "東京都",
        "region_word": "首都圏",
        "pref_page": "/specialty/tokyo/",
        "pref_label": "東京都の大学受験対策",
        "region_page": "/specialty/kanto-chiho/",
        "region_label": "関東地方の大学受験対策",
        "official": "https://www.kyorin-u.ac.jp/",
        "source_label": "杏林大学公式「2026年度入試結果」",
        "source_url": "https://www.kyorin-u.ac.jp/univ/center/nyugaku/pdf/2026_nyushi_kekka.pdf",
        "source_link_text": "公式PDF",
        "campus_answer": "杏林大学医学部は東京都に置かれています。学年ごとの学ぶ場所（キャンパス）は最新の大学案内と公式サイトで確認してください。",
        "heigan_q": "杏林大学医学部と首都圏の他の私立医学部を併願できますか？",
        "data_intro": (
            "杏林大学は、入試結果を公式に公表しています。このページでは医学部医学科の一般選抜の値を扱います。"
            "配点・合格最低点は公式「2026年度入試結果」で「非公開」と明記されており、公表されていません。"
            "このページでは合格最低点の分析は行わず、志願者・合格者・倍率のデータだけを扱います。"
            "一次科目は英語・数学・理科2科目です。"
        ),
        "data_caption": "杏林大学 医学部医学科 一般選抜の志願者・合格者・実質倍率（2026年度・公式公表値。配点・合格最低点は公式に非公開）",
        "data_row": ("医学部 医学科（一般選抜）", "1,990人", "192人", "10.36倍"),
        "data_reading_h": "読み方：合格最低点が非公開のため、目標は倍率と過去問の得点推移で置く",
        "data_reading": (
            "一般選抜の志願者は1,990人、合格者は192人（正規合格者、地域枠を含む）で、実質倍率は10.36倍（志願者÷合格者の計算値）です。"
            "配点・合格最低点は公式に非公開のため、「何点取ればよいか」は公表値では分かりません。"
            "目標設定は、過去問演習での得点推移と模試の判定を組み合わせて行う必要があります。"
        ),
        "data_priorities": [
            "合格最低点が非公開の前提で、過去問演習の得点推移を記録し、科目ごとの失点傾向を面談で確認する",
            "一次科目は英語・数学・理科2科目のため、1科目の失点を他の科目で補える配分になっていないか確認する",
            "合格者192人には地域枠が含まれるため、出願する枠の条件を募集要項で先に確認する",
        ],
        "data_faqs": [
            (
                "杏林大学医学部の合格最低点は公表されていますか？",
                "公表されていません。杏林大学公式「2026年度入試結果」では、配点・合格最低点は「非公開」と明記されています。このページでは合格最低点の値は扱いません。",
            ),
            (
                "杏林大学医学部の倍率はどのくらいですか？",
                "2026年度一般選抜では、志願者1,990人に対して合格者192人（正規合格者、地域枠を含む）で、実質倍率は10.36倍（志願者÷合格者の計算値）です（杏林大学公式「2026年度入試結果」による）。",
            ),
            (
                "杏林大学医学部の一次試験の科目は何ですか？",
                "英語・数学・理科2科目です（杏林大学公式「2026年度入試結果」に基づく入試マップ・データセットによる）。配点は非公開のため、出願年度の募集要項で確認してください。",
            ),
        ],
    },
    {
        "slug": "tokyo-joshi-ika",
        "name": "東京女子医科大学",
        "full": "東京女子医科大学医学部",
        "pref": "東京都",
        "region_word": "首都圏",
        "pref_page": "/specialty/tokyo/",
        "pref_label": "東京都の大学受験対策",
        "region_page": "/specialty/kanto-chiho/",
        "region_label": "関東地方の大学受験対策",
        "official": "https://www.twmu.ac.jp/",
        "source_label": "東京女子医科大学公式「令和8年度 医学部一般選抜 合格発表」",
        "source_url": "https://www.twmu.ac.jp/upimg/files/R8ippan2ji_result.pdf",
        "source_link_text": "公式PDF",
        "campus_answer": "東京女子医科大学医学部は東京都に置かれています。学年ごとの学ぶ場所（キャンパス）は最新の大学案内と公式サイトで確認してください。",
        "heigan_q": "東京女子医科大学医学部と首都圏の他の私立医学部を併願できますか？",
        "data_intro": (
            "東京女子医科大学は、一般選抜の合格発表資料を公式に公表しています。このページでは医学部医学科の一般選抜の値を扱います。"
            "合格最低点は公式資料で確認できず、公表されていません。"
            "このページでは合格最低点の分析は行わず、志願者・合格者・倍率のデータだけを扱います。"
            "一次科目は数学・英語・理科2科目の計4科目で、配点合計は400点です。"
        ),
        "data_caption": "東京女子医科大学 医学部医学科 一般選抜の志願者・合格者・実質倍率（2026年度・公式公表値。合格最低点は公式に公表されていない）",
        "data_row": ("医学部 医学科（一般選抜）", "1,110人", "77人", "14.42倍"),
        "data_reading_h": "読み方：合格最低点が公表されていないため、満点400点の配分と倍率から目標を置く",
        "data_reading": (
            "一般選抜の志願者は1,110人、正規合格者は77人で、実質倍率は14.42倍（志願者÷正規合格者の計算値）です。"
            "一次試験の配点合計は400点（数学・英語・理科2科目の計4科目）ですが、合格最低点は公式に公表されていないため、「何点取ればよいか」は公表値では分かりません。"
            "目標設定は、過去問演習での得点推移と模試の判定を組み合わせて行う必要があります。"
        ),
        "data_priorities": [
            "合格最低点が公表されていない前提で、400点満点の一次試験について過去問演習の得点推移を記録し、科目別の目標配分を面談で決める",
            "正規合格者77人と合格者規模が小さいため、併願校の日程が重ならない組み立てを先に固める",
            "一次通過後に二次試験があるため、面接などの準備も学力試験の演習と並行して進める",
        ],
        "data_faqs": [
            (
                "東京女子医科大学医学部の合格最低点は公表されていますか？",
                "公表されていません。公式「令和8年度 医学部一般選抜 合格発表」では合格最低点は確認できず、このページでは合格最低点の値は扱いません。一次試験の配点合計は400点です。",
            ),
            (
                "東京女子医科大学医学部の倍率はどのくらいですか？",
                "2026年度一般選抜では、志願者1,110人に対して正規合格者77人で、実質倍率は14.42倍（志願者÷正規合格者の計算値）です（東京女子医科大学公式「令和8年度 医学部一般選抜 合格発表」による）。",
            ),
            (
                "東京女子医科大学医学部の一次試験の科目と配点は何ですか？",
                "数学・英語・理科2科目の計4科目で、配点合計は400点です（東京女子医科大学公式資料に基づく入試マップ・データセットによる）。科目ごとの配点や日程は出願年度の募集要項で確認してください。",
            ),
        ],
    },
    {
        "slug": "tohoku-ika-yakka",
        "name": "東北医科薬科大学",
        "full": "東北医科薬科大学医学部",
        "pref": "宮城県",
        "region_word": "東北",
        "pref_page": "/specialty/miyagi/",
        "pref_label": "宮城県の大学受験対策",
        "region_page": "/specialty/tohoku-chiho/",
        "region_label": "東北地方の大学受験対策",
        "official": "https://www.tohoku-mpu.ac.jp/",
        "source_label": "東北医科薬科大学公式「令和8年度入学者選抜状況」",
        "source_url": "https://www.tohoku-mpu.ac.jp/wp/wp-content/uploads/2026/05/8418ec8527ff477e071ab9593a1987ab.pdf",
        "source_link_text": "公式PDF",
        "campus_answer": "東北医科薬科大学医学部は宮城県に置かれています。学年ごとの学ぶ場所（キャンパス）は最新の大学案内と公式サイトで確認してください。",
        "heigan_q": "東北医科薬科大学医学部と東北の他の私立医学部を併願できますか？",
        "data_intro": (
            "東北医科薬科大学は、入学者選抜状況を公式に公表しています。このページでは医学部医学科の一般選抜の値を扱います。"
            "合格最低点・平均点は公式に公表されていません。"
            "このページでは合格最低点の分析は行わず、志願者・合格者・倍率のデータだけを扱います。"
            "一次試験は数学・外国語（英語）・理科2科目です。"
        ),
        "data_caption": "東北医科薬科大学 医学部医学科 一般選抜の志願者・合格者・実質倍率（2026年度・公式公表値。合格最低点・平均点は公式に公表されていない）",
        "data_row": ("医学部 医学科（一般選抜）", "1,762人", "226人", "7.80倍"),
        "data_reading_h": "読み方：合格最低点・平均点が公表されていないため、目標は倍率と過去問の得点推移で置く",
        "data_reading": (
            "一般選抜の志願者は1,762人、合格者は226人（正規・繰上の内訳は公式資料に記載なし）で、実質倍率は7.80倍（志願者÷合格者の計算値）です。"
            "合格最低点・平均点は公式に公表されていないため、「何点取ればよいか」は公表値では分かりません。"
            "目標設定は、過去問演習での得点推移と模試の判定を組み合わせて行う必要があります。"
        ),
        "data_priorities": [
            "合格最低点が公表されていない前提で、過去問演習の得点推移を記録し、科目ごとの失点傾向を面談で確認する",
            "一次試験は数学・外国語（英語）・理科2科目のため、1科目の失点を他の科目で補える配分になっていないか確認する",
            "合格者226人は正規・繰上の内訳が公表されていないため、繰上りの可能性も含めて併願の日程を組む",
        ],
        "data_faqs": [
            (
                "東北医科薬科大学医学部の合格最低点は公表されていますか？",
                "公表されていません。東北医科薬科大学公式「令和8年度入学者選抜状況」では、合格最低点・平均点は公表されていません。このページでは合格最低点の値は扱いません。",
            ),
            (
                "東北医科薬科大学医学部の倍率はどのくらいですか？",
                "2026年度一般選抜では、志願者1,762人に対して合格者226人で、実質倍率は7.80倍（志願者÷合格者の計算値）です。合格者226人は正規・繰上の内訳が公式資料に記載されていません（東北医科薬科大学公式「令和8年度入学者選抜状況」による）。",
            ),
            (
                "東北医科薬科大学医学部の一次試験の科目は何ですか？",
                "数学・外国語（英語）・理科2科目です（東北医科薬科大学公式資料に基づく入試マップ・データセットによる）。配点や日程は出願年度の募集要項で確認してください。",
            ),
        ],
    },
    {
        "slug": "dokkyo-ika",
        "name": "獨協医科大学",
        "full": "獨協医科大学医学部",
        "pref": "栃木県",
        "region_word": "関東",
        "pref_page": "/specialty/tochigi/",
        "pref_label": "栃木県の大学受験対策",
        "region_page": "/specialty/kanto-chiho/",
        "region_label": "関東地方の大学受験対策",
        "official": "https://www.dokkyomed.ac.jp/",
        "source_label": "獨協医科大学公式「令和8年度入学者選抜結果」",
        "source_url": "https://www.dokkyomed.ac.jp/files/dusm/jyuken/past-result/result_r08.pdf?v=230199f92a43fd6f7394ba5717b9b40a",
        "source_link_text": "公式PDF",
        "campus_answer": "獨協医科大学医学部は栃木県に置かれています。学年ごとの学ぶ場所（キャンパス）は最新の大学案内と公式サイトで確認してください。",
        "heigan_q": "獨協医科大学医学部と関東の他の私立医学部を併願できますか？",
        "data_intro": (
            "獨協医科大学は、入学者選抜結果を公式に公表しています。このページでは医学部医学科の一般選抜（前期）の値を扱います。"
            "合格最低点は公式資料に記載がなく、公表されていません。"
            "このページでは合格最低点の分析は行わず、志願者・合格者・倍率のデータだけを扱います。"
            "科目は外国語・数学・理科2科目です（2027年度学生募集要項で確認）。"
        ),
        "data_caption": "獨協医科大学 医学部医学科 一般選抜（前期）の志願者・合格者・実質倍率（2026年度・公式公表値。合格最低点は公式に公表されていない）",
        "data_row": ("医学部 医学科（一般選抜・前期）", "5,346人", "103人", "51.90倍"),
        "data_reading_h": "読み方：合格最低点が公表されていないため、高い倍率を前提に目標を置く",
        "data_reading": (
            "一般選抜（前期）の志願者は5,346人、合格者は103人（正規・繰上の内訳は公式資料に明記なし）で、実質倍率は51.90倍（志願者÷合格者の計算値）と高くなっています。"
            "合格最低点は公式に公表されていないため、「何点取ればよいか」は公表値では分かりません。"
            "倍率が高い分、目標設定は過去問演習での得点推移と模試の判定を組み合わせ、余裕を持って行う必要があります。"
        ),
        "data_priorities": [
            "合格最低点が公表されていない前提で、過去問演習の得点推移を記録し、科目ごとの失点傾向を面談で確認する",
            "科目は外国語・数学・理科2科目のため、1科目の失点を他の科目で補える配分になっていないか確認する",
            "実質倍率51.90倍と高いため、併願校の日程が重ならない組み立てと合わせて計画する",
        ],
        "data_faqs": [
            (
                "獨協医科大学医学部の合格最低点は公表されていますか？",
                "公表されていません。獨協医科大学公式「令和8年度入学者選抜結果」には合格最低点の記載がありません。このページでは合格最低点の値は扱いません。",
            ),
            (
                "獨協医科大学医学部の倍率はどのくらいですか？",
                "2026年度一般選抜（前期）では、志願者5,346人に対して合格者103人で、実質倍率は51.90倍（志願者÷合格者の計算値）です。合格者103人は正規・繰上の内訳が公式資料に明記されていません（獨協医科大学公式「令和8年度入学者選抜結果」による）。",
            ),
            (
                "獨協医科大学医学部の試験科目は何ですか？",
                "外国語・数学・理科2科目です（2027年度学生募集要項で確認、入試マップ・データセットによる）。配点や日程は出願年度の募集要項で確認してください。",
            ),
        ],
    },
    {
        "slug": "sei-marianna-ika",
        "name": "聖マリアンナ医科大学",
        "full": "聖マリアンナ医科大学医学部",
        "pref": "神奈川県",
        "region_word": "関東",
        "pref_page": "/specialty/kanagawa/",
        "pref_label": "神奈川県の大学受験対策",
        "region_page": "/specialty/kanto-chiho/",
        "region_label": "関東地方の大学受験対策",
        "official": "https://www.marianna-u.ac.jp/",
        "source_label": "聖マリアンナ医科大学公式「入試データ」",
        "source_url": "http://www.marianna-u.ac.jp/univ/ent_info/ent_data.html",
        "source_link_text": "公式ページ",
        "campus_answer": "聖マリアンナ医科大学医学部は神奈川県に置かれています。学年ごとの学ぶ場所（キャンパス）は最新の大学案内と公式サイトで確認してください。",
        "heigan_q": "聖マリアンナ医科大学医学部と関東の他の私立医学部を併願できますか？",
        "data_intro": (
            "聖マリアンナ医科大学は、入試データを公式に公表しています。このページでは医学部医学科の一般選抜（前期）の値を扱います。"
            "繰上合格者及び点数に関する項目は非公表と公式に明記されており、合格最低点は確認できません。"
            "このページでは合格最低点の分析は行わず、志願者・合格者・倍率のデータだけを扱います。"
            "科目は英語・数学・理科2科目です（2027年度要項で確認）。"
        ),
        "data_caption": "聖マリアンナ医科大学 医学部医学科 一般選抜（前期）の志願者・合格者・実質倍率（2026年度・公式公表値。点数に関する項目は公式に非公表）",
        "data_row": ("医学部 医学科（一般選抜・前期）", "3,007人", "75人", "40.09倍"),
        "data_reading_h": "読み方：点数が非公表のため、目標は倍率と過去問の得点推移で置く",
        "data_reading": (
            "一般選抜（前期）の志願者は3,007人、合格者は75人（第2次合格者数）で、実質倍率は40.09倍（志願者÷第2次合格者数の計算値）と高くなっています。"
            "繰上合格者及び点数に関する項目は非公表のため、「何点取ればよいか」は公表値では分かりません。"
            "目標設定は、過去問演習での得点推移と模試の判定を組み合わせて行う必要があります。"
        ),
        "data_priorities": [
            "合格最低点が非公表の前提で、過去問演習の得点推移を記録し、科目ごとの失点傾向を面談で確認する",
            "科目は英語・数学・理科2科目のため、1科目の失点を他の科目で補える配分になっていないか確認する",
            "実質倍率40.09倍と高く、繰上合格者は非公表のため、正規合格を前提に併願の日程を組む",
        ],
        "data_faqs": [
            (
                "聖マリアンナ医科大学医学部の合格最低点は公表されていますか？",
                "公表されていません。聖マリアンナ医科大学公式「入試データ」では、繰上合格者及び点数に関する項目は非公表と明記されており、合格最低点は確認できません。このページでは合格最低点の値は扱いません。",
            ),
            (
                "聖マリアンナ医科大学医学部の倍率はどのくらいですか？",
                "2026年度一般選抜（前期）では、志願者3,007人に対して合格者75人（第2次合格者数）で、実質倍率は40.09倍（志願者÷第2次合格者数の計算値）です（聖マリアンナ医科大学公式「入試データ」による）。",
            ),
            (
                "聖マリアンナ医科大学医学部の試験科目は何ですか？",
                "英語・数学・理科2科目です（2027年度要項で確認、入試マップ・データセットによる）。配点や日程は出願年度の募集要項で確認してください。",
            ),
        ],
    },
]

ALL_NEW = [(c["slug"], c["full"] + "対策") for c in CONFIGS]


def must_replace(text: str, old: str, new: str, label: str) -> str:
    if old not in text:
        raise SystemExit(f"[r505] replacement target not found: {label}: {old[:60]}")
    return text.replace(old, new)


def base_faqs() -> list[tuple[str, str]]:
    """帝京ページのJSON-LDからFAQを取り出す。"""
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', TEMPLATE, re.S)
    graph = json.loads(m.group(1))["@graph"]
    for node in graph:
        if node.get("@type") == "FAQPage":
            return [(q["name"], q["acceptedAnswer"]["text"]) for q in node["mainEntity"]]
    raise SystemExit("[r505] FAQPage node not found in template")


BASE_FAQS = base_faqs()
assert len(BASE_FAQS) == 15, len(BASE_FAQS)


def build_faqs(cfg) -> list[tuple[str, str]]:
    faqs = []
    for i, (q, a) in enumerate(BASE_FAQS[:12]):
        q = q.replace("帝京大学医学部", cfg["full"]).replace("帝京大学", cfg["name"])
        a = a.replace("帝京大学医学部", cfg["full"]).replace("帝京大学", cfg["name"])
        if i == 9:  # どこで学びますか
            a = cfg["campus_answer"]
        if i == 11:  # 他の私立医学部と併願
            q = cfg["heigan_q"]
        faqs.append((q, a))
    faqs.extend(cfg["data_faqs"])
    return faqs


def data_section(cfg) -> str:
    row = cfg["data_row"]
    prios = "\n".join(
        f"<tr><td>{i}</td><td>{p}</td></tr>" for i, p in enumerate(cfg["data_priorities"], 1)
    )
    return f"""<section id="r505-data-{cfg['slug']}"><h2>{cfg['full']}の入試データ：志願者・合格者・倍率の見方（2026年度）</h2>
<p>{cfg['data_intro']}</p>
<div class="table-scroll"><table class="guide-table"><caption>{cfg['data_caption']}</caption><thead><tr><th>学部・学科（方式）</th><th>志願者</th><th>合格者</th><th>実質倍率</th></tr></thead><tbody>
<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td><td>{row[3]}</td></tr>
</tbody></table></div>
<h3>{cfg['data_reading_h']}</h3>
<p>{cfg['data_reading']}</p>
<h3>対策の優先順位</h3>
<div class="table-scroll"><table class="guide-table"><thead><tr><th>順番</th><th>決めること</th></tr></thead><tbody>
{prios}
</tbody></table></div>
<p>{cfg['full']}の方式選びや、合格最低点が公表されていない前提での目標設定で迷っている{cfg['full']}志望の方へ。大手より、親身に寄り添う個人塾として、代表が直接答案と計画を見ます。まずは<a href="https://lin.ee/VKV65IQ">公式LINEの無料相談</a>へどうぞ。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>
<p><small>出典：{cfg['source_label']}（<a href="{cfg['source_url']}">{cfg['source_link_text']}</a>）。実質倍率は志願者÷合格者の計算値です。合格最低点は公式に公表されていないため、このページでは扱っていません。配点・科目・日程は年度で変わるため、出願年度の募集要項で必ず確認してください。</small></p>
</section>"""


def faq_section_html(faqs) -> str:
    items = "".join(
        f'<details class="answer-box"><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs
    )
    return f'<section id="faq"><h2>よくある質問</h2>{items}</section>'


def faq_jsonld(cfg, faqs) -> str:
    node = {
        "@type": "FAQPage",
        "@id": f"https://kurodaschool.jp/specialty/{cfg['slug']}/#faq",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faqs
        ],
    }
    return json.dumps(node, ensure_ascii=False, separators=(",", ":"))


def same_level_section(cfg) -> str:
    items = [x for x in ALL_NEW if x[0] != cfg["slug"]] + MED_SIBLINGS
    lis = "".join(f'<li><a href="/specialty/{s}/">{label}</a></li>' for s, label in items)
    return (
        '<section class="same-level-links"><h2>ほかの私立医学部の対策ページも見る</h2>'
        "<p>併願や比較の候補として、私立医学部の他大学の対策ページも確認できます。科目・配点・日程の重なりを見比べると、併願の組み立てがしやすくなります。</p>"
        f"<ul>{lis}</ul>"
        '<p><a href="/specialty/igakubu-shiritsu/">私立医学部の対策をまとめて見る</a></p>'
        "<p>比較で迷ったら黒田塾に問い合わせてください。公式LINEで志望校名を送っていただければ、東大卒の塾長が配点と現在の成績から併願の組み方を整理します。相談だけでも歓迎で、無理な勧誘はしません。原則24時間以内に返信します。</p>"
        f'<p><a class="btn btn-line" data-line-cta="specialty-{cfg["slug"]}-samelevel" href="https://lin.ee/VKV65IQ" rel="noopener" target="_blank">無料相談を申し込む</a></p></section>'
    )


def build_page(cfg) -> str:
    html = TEMPLATE
    faqs = build_faqs(cfg)

    # 大学固有の本文差し替え（全体置換より先）
    html = must_replace(
        html,
        "帝京大学医学部は東京都板橋区の板橋キャンパスに置かれた私立大学の医学部です。医療系の学部が集まるキャンパスで学ぶ環境を大学案内で確認し、",
        f"{cfg['full']}は{cfg['pref']}に置かれた私立大学の医学部です。学ぶ環境を大学案内で確認し、",
        "haiten-plan campus",
    )
    html, n = re.subn(
        r'<li><strong>学部構成の中での位置：</strong>.*?</li>',
        (
            "<li><strong>学部構成の中での位置：</strong>"
            f"{cfg['full']}は、医師を目指す6年一貫の医学教育を扱う学部です。"
            "他の理系学部とは異なり、面接や適性確認を含む選抜構造になることが多い点が特徴です。</li>"
        ).replace("\\", "\\\\"),
        html,
        flags=re.S,
    )
    assert n == 1, "faculty bullet"
    html = must_replace(
        html,
        "帝京大学は東京都の私立大学です",
        f"{cfg['name']}は{cfg['pref']}の私立大学です",
        "prefecture phrase",
    )
    if "univ_loc_fix" in cfg:
        old, new = cfg["univ_loc_fix"]
        html = must_replace(html, old, new, "univ location fix")
    if cfg["region_word"] != "首都圏":
        html = must_replace(html, "首都圏の私立医学部の複数日程", f"{cfg['region_word']}の私立医学部の複数日程", "intro region")
    # 地域リンク（sec-6・jump-links）
    html = html.replace(
        '<a href="/specialty/tokyo/">東京都の大学受験対策</a>',
        f'<a href="{cfg["pref_page"]}">{cfg["pref_label"]}</a>',
    )
    html = html.replace(
        '<a href="/specialty/kanto-chiho/">関東地方の大学受験対策</a>',
        f'<a href="{cfg["region_page"]}">{cfg["region_label"]}</a>',
    )
    assert f'href="{cfg["pref_page"]}"' in html, f"pref link missing: {cfg['slug']}"
    assert f'href="{cfg["region_page"]}"' in html, f"region link missing: {cfg['slug']}"
    # jump-links 末尾（帝京文学部）と r367a 節（帝京一般・文学部）
    html = must_replace(
        html,
        '<a href="/specialty/teikyo-bungaku/">帝京大学文学部対策｜東大卒塾長が直接指導</a>',
        '<a href="/specialty/igakubu-shiritsu/">私立医学部の対策</a>',
        "jump-links tail",
    )
    html = must_replace(
        html,
        '<li><a href="/specialty/teikyo/">帝京大学に強い塾</a></li>',
        '<li><a href="/specialty/igakubu-shiritsu/">私立医学部の対策</a></li>',
        "r367a parent",
    )
    sib_lis = "".join(
        f'<li><a href="/specialty/{s}/">{label}</a></li>' for s, label in ALL_NEW if s != cfg["slug"]
    )
    html = must_replace(
        html,
        "<h3>同じ大学の学部・科目ページを見比べる</h3><ul>"
        '<li><a href="/specialty/teikyo-bungaku/">帝京大学文学部対策</a></li></ul>',
        f"<h3>ほかの私立医学部のページを見比べる</h3><ul>{sib_lis}</ul>",
        "r367a siblings",
    )
    # タイトル（「○○大学医学部対策なら黒田塾」の型）
    html = must_replace(
        html,
        "帝京大学医学部対策（ていきょうだい・面接）｜東大卒の塾長｜黒田塾",
        f"{cfg['full']}対策なら黒田塾",
        "title",
    )

    # 全体置換（URL・公式サイト・大学名・日付）
    html = html.replace("teikyo-igaku", cfg["slug"])
    html = html.replace("https://www.teikyo-u.ac.jp/", cfg["official"])
    html = html.replace("帝京大学医学部", cfg["full"])
    html = html.replace("帝京大学", cfg["name"])
    html = html.replace("2026-12-20", TODAY).replace("2026-12-23", TODAY)
    html = html.replace("2026年12月20日", TODAY_JP).replace("2026年12月23日", TODAY_JP)
    assert "帝京" not in html, f"leftover 帝京 in {cfg['slug']}"

    # 出典節への追加
    src_anchor = (
        f'<li><a href="{cfg["official"]}" target="_blank" rel="noopener">'
        f'{cfg["full"]} 公式サイト（募集要項・入試情報）</a></li>'
    )
    html = must_replace(
        html,
        src_anchor,
        src_anchor
        + f'<li><a href="{cfg["source_url"]}" target="_blank" rel="noopener">{cfg["source_label"]}</a></li>',
        "sources add",
    )

    # 入試データ節（帝京の r497 分析節を差し替え。本波では合格最低点の分析節は作らない）
    html, n = re.subn(
        r'<section id="r497-analysis-[a-z0-9-]+">.*?</section>',
        data_section(cfg).replace("\\", "\\\\"),
        html,
        flags=re.S,
    )
    assert n == 1, "data section"

    # FAQ（可視節とJSON-LDを同じリストから再生成）
    html, n = re.subn(
        r'<section id="faq">.*?</section>',
        faq_section_html(faqs).replace("\\", "\\\\"),
        html,
        flags=re.S,
    )
    assert n == 1, "faq section"
    html, n = re.subn(
        r'\{"@type":"FAQPage".*?\]\}',
        faq_jsonld(cfg, faqs).replace("\\", "\\\\"),
        html,
        flags=re.S,
    )
    assert n == 1, "faq jsonld"

    # same-level-links 節の差し替え
    html, n = re.subn(
        r'<section class="same-level-links">.*?</section>',
        same_level_section(cfg).replace("\\", "\\\\"),
        html,
        flags=re.S,
    )
    assert n == 1, "same-level section"

    # r27 中盤CTAのLINEメッセージURLを再生成
    msg = (
        f"「{cfg['full']} 対策｜東大卒塾長が直接指導｜黒田塾」のページを読みました。"
        "学年・志望校・いまの成績を送るので、何から手をつけるか相談したいです。"
        f"［サイト:/specialty/{cfg['slug']}/］"
    )
    line_url = "https://line.me/R/oaMessage/%40670gzfpd/?" + quote(msg, safe="")
    html, n = re.subn(r'https://line\.me/R/oaMessage/[^"]*', line_url, html)
    assert n == 1, "line message url"
    return html


def wire_hub(path: Path, anchor: str, items: list[tuple[str, str]]) -> bool:
    text = path.read_text(encoding="utf-8")
    add = "".join(
        f'<li><a href="/specialty/{s}/">{label}</a></li>'
        for s, label in items
        if f'href="/specialty/{s}/"' not in text
    )
    if not add:
        return False
    if anchor not in text:
        raise SystemExit(f"[r505] hub anchor not found in {path}: {anchor[:60]}")
    text = text.replace(anchor, anchor + add, 1)
    path.write_text(text, encoding="utf-8")
    return True


def wire_sibling_page(path: Path, items: list[tuple[str, str]]) -> bool:
    """r501〜r503新規ページの same-level 一覧末尾へ r505 の新規ページを追加する（相互リンク）。"""
    text = path.read_text(encoding="utf-8")
    m = re.search(r'<section class="same-level-links">.*?</section>', text, re.S)
    if not m:
        raise SystemExit(f"[r505] same-level section not found in {path}")
    section = m.group(0)
    add = "".join(
        f'<li><a href="/specialty/{s}/">{label}</a></li>'
        for s, label in items
        if f'href="/specialty/{s}/"' not in section
    )
    if not add:
        return False
    idx = section.rfind("</ul>")
    if idx < 0:
        raise SystemExit(f"[r505] sibling list end not found in {path}")
    new_section = section[:idx] + add + section[idx:]
    text = text.replace(section, new_section, 1)
    path.write_text(text, encoding="utf-8")
    return True


def main() -> int:
    created = []
    for cfg in CONFIGS:
        d = PUB / "specialty" / cfg["slug"]
        if d.exists():
            print(f"skip (exists): {cfg['slug']}")
            continue
        html = build_page(cfg)
        d.mkdir(parents=True)
        (d / "index.html").write_text(html, encoding="utf-8")
        created.append(cfg["slug"])
        print(f"created: /specialty/{cfg['slug']}/")

    hub_items = [(c["slug"], c["full"] + " 対策") for c in CONFIGS]
    hub_anchor = '<li><a href="/specialty/fujita-ika/">藤田医科大学医学部 対策</a></li>'
    changed = []
    if wire_hub(PUB / "specialty" / "igakubu-shiritsu" / "index.html", hub_anchor, hub_items):
        changed.append("igakubu-shiritsu")
    if wire_hub(PUB / "specialty" / "igakubu-juku" / "index.html", hub_anchor, hub_items):
        changed.append("igakubu-juku")
    print("hubs updated:", changed)

    sib_items = [(c["slug"], c["full"] + "対策") for c in CONFIGS]
    sib_changed = []
    for slug in (
        "toho-igaku", "hyogo-ika", "osaka-ika-yakka",
        "kansai-ika", "iwate-ika", "saitama-ika",
        "kanazawa-ika", "kawasaki-ika", "aichi-ika", "fujita-ika",
    ):
        if wire_sibling_page(PUB / "specialty" / slug / "index.html", sib_items):
            sib_changed.append(slug)
    print("sibling pages updated:", sib_changed)
    print("created pages:", created)
    return 0


if __name__ == "__main__":
    sys.exit(main())
