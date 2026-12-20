(function(){
"use strict";
var LINE_URL='https://lin.ee/VKV65IQ';
var DRIVE_TANGO='https://drive.google.com/file/d/19DpoTJKQ1YeLE2oNYiVmFKXTxthqVqC_/view?usp=drivesdk';
var BOOTH='https://kurodajuku.booth.pm/';
var SUBJECTS=[
 {id:'english',name:'英語'},{id:'math',name:'数学'},{id:'modern',name:'現代文'},
 {id:'kobun',name:'古文'},{id:'kanbun',name:'漢文'},{id:'jhistory',name:'日本史'},
 {id:'whistory',name:'世界史'},{id:'geography',name:'地理'},{id:'civics',name:'公共・政治経済'},
 {id:'essay',name:'小論文'},{id:'general',name:'特定の教科ではなく、進め方全般'}
];
var SUBJECT_NAME={};SUBJECTS.forEach(function(s){SUBJECT_NAME[s.id]=s.name;});
var LEVELS=[
 {v:0,label:'基礎が抜けている',desc:'教科書レベル・基本問題から不安がある'},
 {v:1,label:'標準問題で詰まる',desc:'基礎は分かるが、入試の標準レベルで手が止まる'},
 {v:2,label:'応用で伸びない',desc:'標準問題は解けるが、志望校レベルで得点が伸びない'}
];
var GRADE_LABEL={g1:'高校1年生',g2:'高校2年生',g3:'高校3年生',gr:'浪人・既卒',gj:'中学生',gp:'保護者（子どもの相談）'};
var TARGET_LABEL={t1:'最難関国公立（東大・京大・医学部など）',t2:'難関国公立（旧帝大・一橋・東京科学大など）',t3:'早慶・上智・東京理科大学',t4:'MARCH・関関同立',t5:'日東駒専・産近甲龍など',t6:'その他の大学',t0:'まだ決まっていない'};
var HOURS_LABEL={h1:'1時間未満',h2:'1〜2時間',h3:'2〜4時間',h4:'4時間以上'};
var PERIOD_LABEL={p1:'1年以上ある',p2:'半年〜1年',p3:'3〜6か月',p4:'3か月未満（直前期）'};
var WORRY_LABEL={w1:'計画の立て方',w2:'継続できない・サボってしまう',w3:'復習の方法',w4:'何から手をつければいいか分からない',w5:'模試の活かし方',w0:'特になし'};
var LEVEL_LABEL={0:'基礎が抜けている',1:'標準問題で詰まる',2:'応用で伸びない'};

var state={grade:null,target:(prefill&&prefill.level)?prefill.level:null,subjects:[],levels:{},hours:null,period:null,worries:[]};
var idx=0;
var root=document.getElementById('sd-root');
var resultEl=document.getElementById('sd-result');
var bar=document.getElementById('sd-bar');
var labelEl=document.getElementById('sd-step-label');
var qEl=document.getElementById('sd-question');
var hintEl=document.getElementById('sd-hint');
var optEl=document.getElementById('sd-options');
var backBtn=document.getElementById('sd-back');
var nextBtn=document.getElementById('sd-next');
if(!root||!resultEl)return;

/* ---------- /shindan/?target= プリフィル（志望校ページからの遷移） ----------
   既存ページの /shindan/?target= リンクを全走査した対応表のみを受け付ける。
   未知の値は無視して従来動作。表示は対応表の固定文字列だけを使い、
   URLの生値はDOMへ入れない（XSS対策）。 */
var TARGET_PREFILL={
 'heigan-nittei-kasanari':{label:'併願 試験日 重なる',level:null},
 'heigan-suberidome-suijun':{label:'滑り止め 水準 決め方',level:null},
 'heigan-nyugaku-tetsuzuki-kigen':{label:'併願 入学手続き 期限 延納',level:null},
 'heigan-kenteiryo-yosan':{label:'併願 検定料 何校 予算',level:null},
 'heigan-kamoku-kyotsu-sekkei':{label:'併願 科目 共通 設計',level:null},
 'anaba-gakubu-mitsukekata':{label:'穴場学部 見つけ方',level:null},
 'shingakubu-nyushi-yomikata':{label:'新設学部 入試 狙い目',level:null},
 'yakan-gakubu-nyushi-erabikata':{label:'夜間学部 入試 選び方',level:null},
 'tanki-daigaku-heigan-sekkei':{label:'短大 併願 大学',level:null},
 'hoshiki-kamokusuu-sukunai-erabikata':{label:'入試方式 科目数 少ない',level:null},
 'kakomon-1nenbun-jikan':{label:'過去問 1年分 何時間',level:null},
 'juken-benkyo-1nichi-nanjikan':{label:'受験勉強 1日 何時間 高3',level:null},
 'shiritsu-naniwari-goukaku-kangaekata':{label:'私立大学 何割で合格',level:null},
 'shutsugan-mae-kakomon-maniawanai':{label:'出願前 過去問 終わらない',level:null},
 'shiboukou-henkou-itsumade':{label:'志望校変更 いつまで',level:null},
 'moshi-hantei-agaranai-shiboukou':{label:'模試 判定 上がらない 志望校',level:null},
 'nyushi-henkou-kamoku-henko-taisaku':{label:'入試 科目変更 対策',level:null},
 'nyushi-henkou-haiten-henko-yomikata':{label:'入試 配点変更 読み方',level:null},
 'nyushi-henkou-teiin-henko-mikata':{label:'入試 定員変更 見方',level:null},
 'gakubu-saiben-nyushi-kakunin':{label:'学部再編 入試 確認',level:null},
 'eigo-chobun-yomenai':{label:'英語 長文 読めない',level:null},
 'eigo-jiyu-eisakubun':{label:'自由英作文 書き方',level:null},
 'sugaku-keisan-miss-herasu':{label:'数学 計算ミス 減らす',level:null},
 'kokugo-gendaibun-tensu':{label:'現代文 点数 上がらない',level:null},
 'kobun-shugo-hakaku':{label:'古文 主語 把握',level:null},
 'kanbun-yomikata-taisaku':{label:'漢文 読み方 対策',level:null},
 'nihonshi-ronjutsu-taisaku':{label:'日本史 論述 対策',level:null},
 'sekaishi-ronjutsu-taisaku':{label:'世界史 論述 対策',level:null},
 'nihonshi-sekaishi-erabikata':{label:'日本史 世界史 どちら',level:null},
 'eigo-listening-taisaku':{label:'英語 リスニング 対策',level:null},
 'sugaku-bunya-junban':{label:'数学 分野 順番 勉強',level:null},
 'kokugo-jikan-haibun':{label:'国語 時間配分',level:null},
 'shoronbun-jikan-haibun':{label:'小論文 時間配分',level:null},
 'hogosha-juku-erabi-shippai':{label:'保護者 塾選び 失敗',level:null},
 'kokuritsu-suisen-ippan-heigan':{label:'国公立 推薦 一般選抜 併願',level:null},
 'sogogata-kokuritsu-heigan':{label:'総合型選抜 国公立 併願',level:null},
 'suisen-sengan-heigan':{label:'推薦 専願 併願 違い',level:null},
 'kobo-suisen-ippan-heigan':{label:'公募推薦 一般選抜 併願',level:null},
 'chiho-kokuritsu-suisen':{label:'地方国公立 推薦 総合型',level:null},
 'joshi-dai-suisen-heigan':{label:'女子大 推薦 総合型 併願',level:null},
 'hogaku-eigo-taisaku':{label:'法学部 英語 対策',level:null},
 'keizai-gakubu-sugaku':{label:'経済学部 数学 必要か',level:null},
 'bungaku-kobun-taisaku':{label:'文学部 古文 対策',level:null},
 'kyoiku-gakubu-shoronbun':{label:'教育学部 小論文 対策',level:null},
 'kokusai-gakubu-eigo-kentei':{label:'国際学部 英語検定 利用',level:null},
 'shakai-gakubu-shoronbun':{label:'社会学部 小論文 対策',level:null},
 'hyotei-3-5-suisen':{label:'評定平均 3.5 推薦',level:null},
 'eiken-suisen-nyushi':{label:'英検 推薦入試 利用',level:null},
 'shibou-riyusho-keizai-gakubu':{label:'志望理由書 経済学部',level:null},
 'kou3-aki-suisen-junbi':{label:'高3 秋 推薦 準備',level:null},
 'kou2-suisen-junbi':{label:'高2 推薦 総合型 準備',level:null},
 'suisen-shorui-kakikata':{label:'推薦 書類 書き方',level:null},
 'sogogata-shorui-kakikata':{label:'総合型選抜 書類 書き方',level:null},
 'mensetsu-suisen-taisaku':{label:'推薦 面接 対策',level:null},
 'nyushi-hoshiki-erabikata':{label:'入試方式の選び方',level:null},
 'kyotsu-riyo-kamokusuu-erabikata':{label:'共通テスト利用 科目数',level:null},
 'shiritsu-2kamoku-juken':{label:'私立大学 2科目受験',level:null},
 'tokui-kamoku-jushi-nyushi':{label:'得意科目重視方式',level:null},
 'eigo-gaibu-kansan-mikata':{label:'英語外部試験 換算方式',level:null},
 'march-nittokomasen-heigan':{label:'MARCH 日東駒専 併願',level:null},
 'seiseimeigaku-heigan':{label:'成成明学獨國武 併願',level:null},
 'kokuritsu-zenki-koki-shiritsu-heigan':{label:'国公立 前期後期 私立併願',level:null},
 'shiritsu-heigan-nankou':{label:'私立大学 併願 何校',level:null},
 'kango-gakubu-heigan':{label:'看護学部 併願',level:null},
 'nyushi-henkoten-kakunin-houhou':{label:'入試変更点 確認方法',level:null},
 'waseda-nyushi-henkoten-kakunin':{label:'早稲田大学 入試変更点',level:null},
 'keio-nyushi-henkoten-kakunin':{label:'慶應義塾大学 入試変更点',level:null},
 'march-nyushi-henkoten-kakunin':{label:'MARCH 入試変更点',level:null},
 'kokuritsu-nyushi-henkoten-kakunin':{label:'国公立大学 入試変更点',level:null},
 'kakomon-nannenbun-yarubeki':{label:'過去問 何年分',level:null},
 'kakomon-tensuu-kiroku-houhou':{label:'過去問 点数 記録',level:null},
 'chokuzen-1kagetsu-yuusenjunni':{label:'直前期1か月 優先順位',level:null},
 'shutsugan-miss-boshi-checklist':{label:'出願ミス 防止 チェックリスト',level:null},
 'goukaku-saiteiten-mikata':{label:'合格最低点 見方',level:null},
 'waseda-sho-sugaku-vs-chireki':{label:'早稲田商 数学型 地歴公民型',level:null},
 'keio-keizai-sugaku-vs-chireki':{label:'慶應経済 数学型 地歴型',level:null},
 'keio-sho-a-vs-b':{label:'慶應商 A方式 B方式',level:null},
 'march-sugaku-juken-gakubu':{label:'MARCH 数学受験できる学部',level:null},
 'march-kyotsu-riyo-to-ippan':{label:'MARCH 共通テスト利用 一般 併願',level:null},
 'kankandoritsu-sankinkoryu-heigan':{label:'関関同立 産近甲龍 併願',level:null},
 'sokei-heigan-kumikata':{label:'早慶併願 組み方',level:null},
 'kyotsu-riyo-vs-ippan':{label:'共通テスト利用 一般 どちらが受かりやすい',level:null},
 'kyotsu-riyo-nankou':{label:'共通テスト利用 何校出願',level:null},
 'zen-gakubu-nittei-vs-gakubu-betsu':{label:'全学部日程 学部別日程 どちら',level:null},
 'shiritsu-bunkei-sugaku-sentaku':{label:'私立文系 数学選択 有利',level:null},
 'kakomon-daimon1-dake':{label:'過去問 大問1だけ 解く',level:null},
 'juken-maniawanai-yuusenjun':{label:'大学受験 間に合わない 優先順位',level:null},
 'naniwari-toreba-gokaku':{label:'何割取れば合格 考え方',level:null},
 'chokuzen-suteru-mondai':{label:'直前期 捨てる問題 決め方',level:null},
 'kakomon-fukushu-jikan':{label:'過去問 復習 何倍 時間',level:null},
 'kakomon-tokinaoshi-kankaku':{label:'過去問 解き直し 何日後',level:null},
 'moshi-to-kakomon-yuusen':{label:'模試 過去問 どちらを優先',level:null},
 'shiken-jikan-haibun-senryaku':{label:'試験 時間配分 決め方',level:null},
 'sugaku-bubunten-nerai':{label:'数学 部分点 狙い方',level:null},
 'sankosho-owaranai-yuusen':{label:'参考書 終わらない 優先順位',level:null},
 'online-juku-osusume':{label:'オンライン塾 おすすめ',level:null},
 'kobetsu-juku-osusume':{label:'個別指導塾 おすすめ',level:null},
 'online-kateikyoshi-osusume':{label:'オンライン家庭教師 おすすめ',level:null},
 'kateikyoshi-ryoukin':{label:'家庭教師 料金 相場',level:null},
 'juku-dai-souba':{label:'塾代 相場',level:null},
 'nyujukukin':{label:'入塾金 相場',level:null},
 'oote-vs-kojin':{label:'大手塾と個人塾の違い',level:null},
 'shudan-juku':{label:'集団塾 おすすめ',level:null},
 'juku-hikaku-site':{label:'塾 比較サイト 使い方',level:null},
 'juku-kengaku':{label:'塾見学 質問リスト',level:null},
 'kou1-juku':{label:'高1 塾',level:null},
 'kou2-juku':{label:'高2 塾',level:null},
 'kou3-juku':{label:'高3 塾',level:null},
 'chu3-juku':{label:'中3 塾',level:null},
 'shogakusei-juku':{label:'小学生 塾',level:null},
 'haruki-koshu':{label:'春期講習',level:null},
 'natsuki-koshu':{label:'夏期講習 塾',level:null},
 'juken-chokuzen':{label:'受験直前 塾',level:null},
 'juken-go':{label:'受験後 勉強',level:null},
 'gokaku-go':{label:'合格後 入学前 勉強',level:null},
 'hensachi-35':{label:'偏差値35',level:null},
 'hensachi-40':{label:'偏差値40',level:null},
 'hensachi-60':{label:'偏差値60',level:null},
 'd-hantei':{label:'D判定',level:null},
 'c-hantei':{label:'C判定',level:null},
 'dokugaku-genkai':{label:'独学の限界',level:null},
 'benkyoho-wakaranai':{label:'勉強法が分からない',level:null},
 'game-ryoritsu':{label:'ゲームと勉強の両立',level:null},
 'bukatsu-juku':{label:'部活と塾の両立',level:null},
 'kodomo-iyagaru':{label:'子どもが塾を嫌がる',level:null},
 'seiseki-sagatta':{label:'塾で成績が下がった',level:null},
 'joho-1-juku':{label:'情報Ⅰ 塾',level:null},
 'kokugo-juku':{label:'国語 塾',level:null},
 'rika-kiso-juku':{label:'理科基礎 塾',level:null},
 'mensetsu-juku':{label:'面接対策 塾',level:null},
 'katsudo-houkokusho':{label:'活動報告書 書き方',level:null},
 'sogogata-presentation':{label:'総合型選抜 プレゼンテーション',level:null},
 'shakaijin-juku':{label:'社会人 塾',level:null},
 'manabinaoshi-juku':{label:'学び直し 塾',level:null},
 'teiki-test-juku':{label:'定期テスト 塾',level:null},
 'naishin-ten-juku':{label:'内申点 塾',level:null},
 'futoko-juku-erabi':{label:'不登校 塾選び',level:null},
 'tsushinsei-juku-erabi':{label:'通信制高校 塾選び',level:null},
 'chuugakusei-juku':{label:'中学生 塾',level:null},
 'sapporo-online-juku':{label:'札幌 オンライン塾',level:null},
 'sendai-online-juku':{label:'仙台 オンライン塾',level:null},
 'yokohama-online-juku':{label:'横浜 オンライン塾',level:null},
 'nagoya-online-juku':{label:'名古屋 オンライン塾',level:null},
 'kyoto-online-juku':{label:'京都 オンライン塾',level:null},
 'kobe-online-juku':{label:'神戸 オンライン塾',level:null},
 'hiroshima-online-juku':{label:'広島 オンライン塾',level:null},
 'fukuoka-online-juku':{label:'福岡 オンライン塾',level:null},
 'aoyama-keizai':{label:'青山学院大学経済学部',level:'t4'},
 'chuo-keizai':{label:'中央大学経済学部',level:'t4'},
 'doshisha-keizai':{label:'同志社大学経済学部',level:'t4'},
 'hosei-hogaku':{label:'法政大学法学部',level:'t4'},
 'meiji-hogaku':{label:'明治大学法学部',level:'t4'},
 'meiji-keiei':{label:'明治大学経営学部',level:'t4'},
 'rikkyo-bungaku':{label:'立教大学文学部',level:'t4'},
 'ritsumeikan-keiei':{label:'立命館大学経営学部',level:'t4'},
 'hitotsubashi-shoronbun':{label:'一橋大学小論文',level:null},
 'icu-shoronbun':{label:'ICU小論文',level:null},
 'kobe-shoronbun':{label:'神戸大学小論文',level:null},
 'kyushu-shoronbun':{label:'九州大学小論文',level:null},
 'osaka-kouritsu-shoronbun':{label:'大阪公立大学小論文',level:null},
 'sophia-shoronbun':{label:'上智大学小論文',level:null},
 'tsukuba-shoronbun':{label:'筑波大学小論文',level:null},
 'yokohama-kokuritsu-shoronbun':{label:'横浜国立大学小論文',level:null},
 'aoyama-kokusai-seikei':{label:'青山学院大学国際政治経済学部',level:'t4'},
 'chuo-hogaku':{label:'中央大学法学部',level:'t4'},
 'doshisha-shogaku':{label:'同志社大学商学部',level:'t4'},
 'hosei-keizai':{label:'法政大学経済学部',level:'t4'},
 'meiji-seikei':{label:'明治大学政治経済学部',level:'t4'},
 'rikkyo-keiei':{label:'立教大学経営学部',level:'t4'},
 'sophia-gaikokugo':{label:'上智大学外国語学部',level:'t3'},
 'sophia-sogo-ningen':{label:'上智大学総合人間科学部',level:'t3'},
 'igakubu-heigan':{label:'医学部併願',level:null},
 'joshi-dai-heigan':{label:'女子大学併願',level:null},
 'kokuritsu-shiritsu-heigan':{label:'国公立・私立併願',level:null},
 'kyotsu-tokuten-ichiran':{label:'共通テスト得点率・志望校相談',level:null},
 'march-heigan':{label:'MARCH併願',level:'t4'},
 'sokei-march-heigan':{label:'早慶・MARCH併願',level:null},
 'sophia-march-heigan':{label:'上智・MARCH併願',level:null},
 'teidai-chiho-heigan':{label:'旧帝大・地方国公立併願',level:null},
 'sokei-sugaku':{label:'早慶数学対策',level:'t3'},
 'sokei-kokugo':{label:'早慶国語対策',level:'t3'},
 'sokei-gendaibun':{label:'早慶現代文対策',level:'t3'},
 'sokei-kobun':{label:'早慶古文対策',level:'t3'},
 'sokei-kanbun':{label:'早慶漢文対策',level:'t3'},
 'sokei-nihonshi':{label:'早慶日本史対策',level:'t3'},
 'sokei-sekaishi':{label:'早慶世界史対策',level:'t3'},
 'sokei-seikei':{label:'早慶政治経済対策',level:'t3'},
 'sokei-shoronbun':{label:'早慶小論文対策',level:'t3'},
 'waseda-sugaku':{label:'早稲田数学対策',level:'t3'},
 'waseda-kokugo':{label:'早稲田国語対策',level:'t3'},
 'waseda-nihonshi':{label:'早稲田日本史対策',level:'t3'},
 'waseda-sekaishi':{label:'早稲田世界史対策',level:'t3'},
 'waseda-seikei-kamoku':{label:'早稲田政治経済対策',level:'t3'},
 'waseda-shoronbun':{label:'早稲田小論文対策',level:'t3'},
 'keio-eigo':{label:'慶應英語対策',level:'t3'},
 'keio-sugaku':{label:'慶應数学対策',level:'t3'},
 'keio-kokugo':{label:'慶應国語対策',level:'t3'},
 'keio-nihonshi':{label:'慶應日本史対策',level:'t3'},
 'keio-sekaishi':{label:'慶應世界史対策',level:'t3'},
 'keio-seikei':{label:'慶應政治経済対策',level:'t3'},
 'tokyo-ichi-juku':{label:'東京一科志望',level:'t1'},
 'kyutei-eigo':{label:'旧帝大英語志望',level:'t2'},
 'kyutei-sugaku':{label:'旧帝大数学志望',level:'t2'},
 'kyutei-kokugo':{label:'旧帝大国語志望',level:'t2'},
 'kyutei-shoronbun':{label:'旧帝大小論文志望',level:'t2'},
 'tokyo-ichi-eigo':{label:'東京一科英語志望',level:'t1'},
 'tokyo-ichi-sugaku':{label:'東京一科数学志望',level:'t1'},
 'tokyo-ichi-shoronbun':{label:'東京一科小論文志望',level:'t1'},
 'todai-eigo':{label:'東大英語志望',level:'t1'},
 'todai-sugaku':{label:'東大数学志望',level:'t1'},
 'osaka-eigo':{label:'阪大英語志望',level:'t2'},
 'nagoya-sugaku':{label:'名大数学志望',level:'t2'},
 'tohoku-eigo':{label:'東北大学英語志望',level:'t2'},
 'hokudai-sugaku':{label:'北大数学志望',level:'t2'},
 'kyushu-eigo':{label:'九大英語志望',level:'t2'},
 'tokyo-kagaku-sugaku':{label:'東京科学大数学志望',level:'t1'},
 'todai-bunkei-eigo':{label:'東大文系英語志望',level:'t1'},
 'kyodai-keizai-sugaku':{label:'京大経済学部数学志望',level:'t1'},
 'hitotsubashi-shogaku-sugaku':{label:'一橋商学部数学志望',level:'t1'},
 'osaka-ko-sugaku':{label:'阪大工学部数学志望',level:'t2'},
 'nagoya-igaku-eigo':{label:'名大医学部英語志望',level:'t2'},
 'march-sugaku':{label:'MARCH 数学',level:'t4'},
 'march-kokugo':{label:'MARCH 国語',level:'t4'},
 'march-nihonshi':{label:'MARCH 日本史',level:'t4'},
 'march-sekaishi':{label:'MARCH 世界史',level:'t4'},
 'march-seikei':{label:'MARCH 政治・経済',level:'t4'},
 'march-shoronbun':{label:'MARCH 小論文',level:'t4'},
 'kankandoritsu-sugaku':{label:'関関同立 数学',level:'t4'},
 'kankandoritsu-kokugo':{label:'関関同立 国語',level:'t4'},
 'kankandoritsu-nihonshi':{label:'関関同立 日本史',level:'t4'},
 'kankandoritsu-sekaishi':{label:'関関同立 世界史',level:'t4'},
 'kankandoritsu-seikei':{label:'関関同立 政治・経済',level:'t4'},
 'kankandoritsu-shoronbun':{label:'関関同立 小論文',level:'t4'},
 'kankandoritsu-eigo':{label:'関関同立 英語',level:'t4'},
 'meiji-eigo':{label:'明治大学 英語',level:'t4'},
 'rikkyo-eigo':{label:'立教大学 英語',level:'t4'},
 'chuo-eigo':{label:'中央大学 英語',level:'t4'},
 'hosei-eigo':{label:'法政大学 英語',level:'t4'},
 'aoyama-gakuin-eigo':{label:'青山学院大学 英語',level:'t4'},
 'meiji-sugaku':{label:'明治大学 数学',level:'t4'},
 'chuo-sugaku':{label:'中央大学 数学',level:'t4'},
 'hosei-sugaku':{label:'法政大学 数学',level:'t4'},
 'doshisha-sugaku':{label:'同志社大学 数学',level:'t4'},
 'meiji-hogaku-eigo':{label:'明治大学法学部 英語',level:'t4'},
 'chuo-hogaku-eigo':{label:'中央大学法学部 英語',level:'t4'},
 'rikkyo-keiei-eigo':{label:'立教大学経営学部 英語',level:'t4'},
 'aoyama-kokusai-seikei-eigo':{label:'青山学院大学国際政治経済学部 英語',level:'t4'},
 'doshisha-hogaku-eigo':{label:'同志社大学法学部 英語',level:'t4'},
 'ritsumeikan-kokusai-kankei-eigo':{label:'立命館大学国際関係学部 英語',level:'t4'},
 'nitto-komasen':{label:'日東駒専',level:'t5'},
 'seisei-meigaku':{label:'成成明学獨國武',level:null},
 'daitoa-teikoku':{label:'大東亜帝国',level:'t5'},
 'nitto-komasen-eigo':{label:'日東駒専 英語',level:'t5'},
 'nitto-komasen-sugaku':{label:'日東駒専 数学',level:'t5'},
 'nitto-komasen-kokugo':{label:'日東駒専 国語',level:'t5'},
 'nitto-komasen-nihonshi':{label:'日東駒専 日本史',level:'t5'},
 'nitto-komasen-sekaishi':{label:'日東駒専 世界史',level:'t5'},
 'nitto-komasen-seikei':{label:'日東駒専 政治経済',level:'t5'},
 'nitto-komasen-shoronbun':{label:'日東駒専 小論文',level:'t5'},
 'seisei-meigaku-eigo':{label:'成成明学獨國武 英語',level:null},
 'seisei-meigaku-sugaku':{label:'成成明学獨國武 数学',level:null},
 'seisei-meigaku-kokugo':{label:'成成明学獨國武 国語',level:null},
 'seisei-meigaku-nihonshi':{label:'成成明学獨國武 日本史',level:null},
 'seisei-meigaku-sekaishi':{label:'成成明学獨國武 世界史',level:null},
 'seisei-meigaku-seikei':{label:'成成明学獨國武 政治経済',level:null},
 'seisei-meigaku-shoronbun':{label:'成成明学獨國武 小論文',level:null},
 'daitoa-teikoku-eigo':{label:'大東亜帝国 英語',level:'t5'},
 'daitoa-teikoku-sugaku':{label:'大東亜帝国 数学',level:'t5'},
 'daitoa-teikoku-kokugo':{label:'大東亜帝国 国語',level:'t5'},
 'daitoa-teikoku-nihonshi':{label:'大東亜帝国 日本史',level:'t5'},
 'daitoa-teikoku-sekaishi':{label:'大東亜帝国 世界史',level:'t5'},
 'daitoa-teikoku-seikei':{label:'大東亜帝国 政治経済',level:'t5'},
 'daitoa-teikoku-shoronbun':{label:'大東亜帝国 小論文',level:'t5'},
 'nihon-eigo':{label:'日本大学英語',level:'t5'},
 'toyo-eigo':{label:'東洋大学英語',level:'t5'},
 'komazawa-eigo':{label:'駒澤大学英語',level:'t5'},
 'senshu-eigo':{label:'専修大学英語',level:'t5'},
 'seikei-eigo':{label:'成蹊大学英語',level:null},
 'seijo-eigo':{label:'成城大学英語',level:null},
 'meiji-gakuin-eigo':{label:'明治学院大学英語',level:null},
 'dokkyo-eigo':{label:'獨協大学英語',level:null},
 'kokugakuin-eigo':{label:'國學院大學英語',level:null},
 'musashi-eigo':{label:'武蔵大学英語',level:null},
 'daito-bunka-eigo':{label:'大東文化大学英語',level:'t5'},
 'tokai-daigaku-eigo':{label:'東海大学英語',level:'t5'},
 'asia-daigaku-eigo':{label:'亜細亜大学英語',level:'t5'},
 'teikyo-eigo':{label:'帝京大学英語',level:'t5'},
 'kokushikan-eigo':{label:'国士舘大学英語',level:'t5'},
 'nihon-hogaku-eigo':{label:'日大法学部 英語',level:'t5'},
 'toyo-kokusai-eigo':{label:'東洋国際学部 英語',level:'t5'},
 'komazawa-keiei-eigo':{label:'駒澤経営学部 英語',level:'t5'},
 'senshu-keizai-sugaku':{label:'専修経済学部 数学',level:'t5'},
 'seikei-keizai-eigo':{label:'成蹊経済学部 英語',level:null},
 'meiji-gakuin-kokusai-eigo':{label:'明治学院国際学部 英語',level:null},
 'kokugakuin-bungaku-kokugo':{label:'國學院文学部 国語',level:null},
 'tokai-daigaku-ko-sugaku':{label:'東海工学部 数学',level:'t5'},
 'teikyo-keizai-eigo':{label:'帝京経済学部 英語',level:'t5'},
 'daito-bunka-bungaku-kokugo':{label:'大東文化文学部 国語',level:'t5'},
 'hokkaido-tohoku-kokkouritsu-juku':{label:'北海道・東北の国公立大学',level:null},
 'kanto-koshinetsu-kokkouritsu-juku':{label:'関東・甲信越の国公立大学',level:null},
 'hokuriku-tokai-kokkouritsu-juku':{label:'北陸・東海の国公立大学',level:null},
 'kinki-kokkouritsu-juku':{label:'近畿地方の国公立大学',level:null},
 'chugoku-shikoku-kokkouritsu-juku':{label:'中国・四国の国公立大学',level:null},
 'kyushu-okinawa-kokkouritsu-juku':{label:'九州・沖縄の国公立大学',level:null},
 'igakubu-eigo':{label:'医学部英語',level:null},
 'igakubu-sugaku':{label:'医学部数学',level:null},
 'igakubu-shouronbun':{label:'医学部小論文',level:null},
 'igakubu-mensetsu':{label:'医学部面接',level:null},
 'joshi-eigo':{label:'女子大学英語',level:null},
 'joshi-kokugo':{label:'女子大学国語',level:null},
 'joshi-shouronbun':{label:'女子大学小論文',level:null},
 'chihou-kokkouritsu-eigo':{label:'地方国公立大学英語',level:null},
 'chihou-kokkouritsu-sugaku':{label:'地方国公立大学数学',level:null},
 'chihou-kokkouritsu-shouronbun':{label:'地方国公立大学小論文',level:null},
 'hokkaido-tohoku-kokkouritsu-eigo':{label:'北海道・東北の国公立大学英語',level:null},
 'kanto-koshinetsu-kokkouritsu-sugaku':{label:'関東・甲信越の国公立大学数学',level:null},
 'hokuriku-tokai-kokkouritsu-eigo':{label:'北陸・東海の国公立大学英語',level:null},
 'kinki-kokkouritsu-sugaku':{label:'近畿地方の国公立大学数学',level:null},
 'chugoku-shikoku-kokkouritsu-eigo':{label:'中国・四国の国公立大学英語',level:null},
 'kyushu-okinawa-kokkouritsu-sugaku':{label:'九州・沖縄の国公立大学数学',level:null},
 'kobe-eigo':{label:'神戸大学英語',level:null},
 'osaka-kouritsu-sugaku':{label:'大阪公立大学数学',level:null},
 'chiba-eigo':{label:'千葉大学英語',level:null},
 'tsukuba-sugaku':{label:'筑波大学数学',level:null},
 'hiroshima-eigo':{label:'広島大学英語',level:null},
 'okayama-sugaku':{label:'岡山大学数学',level:null},
 'kanazawa-eigo':{label:'金沢大学英語',level:null},
 'kumamoto-sugaku':{label:'熊本大学数学',level:null},
 'tsuda-eigo':{label:'津田塾大学英語',level:null},
 'tokyo-joshi-eigo':{label:'東京女子大学英語',level:null},
 'nihon-joshi-kokugo':{label:'日本女子大学国語',level:null},
 'nara-joshi-eigo':{label:'奈良女子大学英語',level:null},
 'ochanomizu-eigo':{label:'お茶の水女子大学英語',level:null},
 'kobe-igaku-eigo':{label:'神戸大学医学部英語',level:null},
 'chiba-igaku-sugaku':{label:'千葉大学医学部数学',level:null},
 'hiroshima-igaku-eigo':{label:'広島大学医学部英語',level:null},
 'okayama-igaku-mensetsu':{label:'岡山大学医学部面接',level:null},
 'osaka-kouritsu-igaku-sugaku':{label:'大阪公立大学医学部数学',level:null},
 'tsuda-gakugei-eigo':{label:'津田塾大学学芸学部英語',level:null},
 'nihon-joshi-bungaku-kokugo':{label:'日本女子大学文学部国語',level:null},
 'tokyo-joshi-gendai-kyoyo-eigo':{label:'東京女子大学現代教養学部英語',level:null},
 'kokusai-kyoyo-daigaku':{label:'国際教養大学',level:'t6'},
 'sapporo-shiritsu-daigaku':{label:'札幌市立大学',level:'t6'},
 'aomori-koritsu-daigaku':{label:'青森公立大学',level:'t6'},
 'iwate-kenritsu-daigaku':{label:'岩手県立大学',level:'t6'},
 'akita-kenritsu-daigaku':{label:'秋田県立大学',level:'t6'},
 'saitama-kenritsu-daigaku':{label:'埼玉県立大学',level:'t6'},
 'kanagawa-kenritsu-hoken-fukushi-daigaku':{label:'神奈川県立保健福祉大学',level:'t6'},
 'niigata-kenritsu-daigaku':{label:'新潟県立大学',level:'t6'},
 'yamanashi-kenritsu-daigaku':{label:'山梨県立大学',level:'t6'},
 'nagano-kenritsu-daigaku':{label:'長野県立大学',level:'t6'},
 'shizuoka-bunka-geijutsu-daigaku':{label:'静岡文化芸術大学',level:'t6'},
 'shiga-kenritsu-daigaku':{label:'滋賀県立大学',level:'t6'},
 'fukuchiyama-koritsu-daigaku':{label:'福知山公立大学',level:'t6'},
 'kobe-shi-gaikokugo-daigaku':{label:'神戸市外国語大学',level:'t6'},
 'nara-kenritsu-daigaku':{label:'奈良県立大学',level:'t6'},
 'shimane-kenritsu-daigaku':{label:'島根県立大学',level:'t6'},
 'okayama-kenritsu-daigaku':{label:'岡山県立大学',level:'t6'},
 'kenritsu-hiroshima-daigaku':{label:'県立広島大学',level:'t6'},
 'hiroshima-shiritsu-daigaku':{label:'広島市立大学',level:'t6'},
 'yamaguchi-kenritsu-daigaku':{label:'山口県立大学',level:'t6'},
 'fukuoka-joshi-daigaku':{label:'福岡女子大学',level:'t6'},
 'nagasaki-kenritsu-daigaku':{label:'長崎県立大学',level:'t6'},
 'kumamoto-kenritsu-daigaku':{label:'熊本県立大学',level:'t6'},
 'miyazaki-koritsu-daigaku':{label:'宮崎公立大学',level:'t6'},
 'meio-daigaku':{label:'名桜大学',level:'t6'},
 'ferris-joshi-gakuin-daigaku':{label:'フェリス女学院大学',level:'t6'},
 'seishin-joshi-daigaku':{label:'聖心女子大学',level:'t6'},
 'seisen-joshi-daigaku':{label:'清泉女子大学',level:'t6'},
 'tokyo-kasei-daigaku':{label:'東京家政大学',level:'t6'},
 'toyo-eiwa-jogakuin-daigaku':{label:'東洋英和女学院大学',level:'t6'},
 'keisen-jogakuen-daigaku':{label:'恵泉女学園大学',level:'t6'},
 'joshi-eiyo-daigaku':{label:'女子栄養大学',level:'t6'},
 'sagami-joshi-daigaku':{label:'相模女子大学',level:'t6'},
 'kamakura-joshi-daigaku':{label:'鎌倉女子大学',level:'t6'},
 'kanto-gakuin-daigaku':{label:'関東学院大学',level:'t6'},
 'reitaku-daigaku':{label:'麗澤大学',level:'t6'},
 'josai-daigaku':{label:'城西大学',level:'t6'},
 'kanagawa-koka-daigaku':{label:'神奈川工科大学',level:'t6'},
 'kokusai-kyoyo-daigaku-kokusai-kyoyo':{label:'国際教養大学国際教養学部',level:'t6'},
 'sapporo-shiritsu-daigaku-kango':{label:'札幌市立大学看護学部',level:'t6'},
 'iwate-kenritsu-daigaku-software-joho':{label:'岩手県立大学ソフトウェア情報学部',level:'t6'},
 'saitama-kenritsu-daigaku-hoken-iryo-fukushi':{label:'埼玉県立大学保健医療福祉学部',level:'t6'},
 'niigata-kenritsu-daigaku-kokusai-chiiki':{label:'新潟県立大学国際地域学部',level:'t6'},
 'nagano-kenritsu-daigaku-global-management':{label:'長野県立大学グローバルマネジメント学部',level:'t6'},
 'kobe-shi-gaikokugo-daigaku-gaikokugo':{label:'神戸市外国語大学外国語学部',level:'t6'},
 'kenritsu-hiroshima-daigaku-chiiki-sosei':{label:'県立広島大学地域創生学部',level:'t6'},
 'fukuoka-joshi-daigaku-kokusai-bunri':{label:'福岡女子大学国際文理学部',level:'t6'},
 'nagasaki-kenritsu-daigaku-keiei':{label:'長崎県立大学経営学部',level:'t6'},
 'ferris-joshi-gakuin-daigaku-kokusai-koryu':{label:'フェリス女学院大学国際交流学部',level:'t6'},
 'tokyo-kasei-daigaku-eiyo':{label:'東京家政大学栄養学部',level:'t6'},
 'joshi-eiyo-daigaku-eiyo':{label:'女子栄養大学栄養学部',level:'t6'},
 'kanto-gakuin-daigaku-hogaku':{label:'関東学院大学法学部',level:'t6'},
};
var prefill=null;
try{
 var tp=new URLSearchParams(window.location.search).get('target');
 if(tp&&Object.prototype.hasOwnProperty.call(TARGET_PREFILL,tp))prefill=TARGET_PREFILL[tp];
}catch(e){}
if(prefill){
 if(prefill.level)state.target=prefill.level;
 var banner=document.createElement('p');
 banner.className='sd-prefill';
 banner.textContent='「'+prefill.label+'」のページからお越しですね。志望先を診断に反映します。質問への回答をもとに、次の一手を案内します。';
 root.parentNode.insertBefore(banner,root);
}

function buildSteps(){
 var steps=[
  {key:'grade',type:'single',q:'学年を教えてください',hint:'保護者の方は「保護者（子どもの相談）」を選んでください。',options:[
   {v:'g1',label:'高校1年生'},{v:'g2',label:'高校2年生'},{v:'g3',label:'高校3年生'},{v:'gr',label:'浪人・既卒'},{v:'gj',label:'中学生'},{v:'gp',label:'保護者（子どもの相談）'}]},
  {key:'target',type:'single',q:'志望校・目標のレベルは？',hint:'今の成績ではなく、目指す先で選んでください。',options:[
   {v:'t1',label:'最難関国公立（東大・京大・医学部など）'},
   {v:'t2',label:'難関国公立（旧帝大・一橋・東京科学大など）'},
   {v:'t3',label:'早慶・上智・東京理科大学'},
   {v:'t4',label:'MARCH・関関同立'},
   {v:'t5',label:'日東駒専・産近甲龍など'},
   {v:'t6',label:'その他の大学'},
   {v:'t0',label:'まだ決まっていない'}]},
  {key:'subjects',type:'multi',q:'困っている教科はどれですか？',hint:'当てはまるものをすべて選んでください（複数選択可）。教科そのものではなく進め方で困っている場合は「特定の教科ではなく、進め方全般」を選んでください。',options:SUBJECTS.map(function(s){return {v:s.id,label:s.name};})}
 ];
 state.subjects.filter(function(id){return id!=='general';}).forEach(function(id){
  steps.push({key:'level:'+id,type:'single',subject:id,q:'「'+SUBJECT_NAME[id]+'」の理解度はどの段階ですか？',hint:'模試や普段の演習の感覚で、いちばん近いものを選んでください。',options:LEVELS.map(function(l){return {v:l.v,label:l.label+'｜'+l.desc};})});
 });
 steps.push({key:'hours',type:'single',q:'平日、勉強に使える時間はどれくらいですか？',hint:'学校や部活を除いた、自習に使える時間の目安です。',options:[
  {v:'h1',label:'1時間未満'},{v:'h2',label:'1〜2時間'},{v:'h3',label:'2〜4時間'},{v:'h4',label:'4時間以上'}]});
 steps.push({key:'period',type:'single',q:'入試（本番）までの期間は？',hint:'共通テストや一般入試など、目標の本番までの期間です。',options:[
  {v:'p1',label:'1年以上ある'},{v:'p2',label:'半年〜1年'},{v:'p3',label:'3〜6か月'},{v:'p4',label:'3か月未満（直前期）'}]});
 steps.push({key:'worries',type:'multi',q:'勉強の進め方で困っていることは？',hint:'当てはまるものをすべて選んでください（複数選択可）。',options:[
  {v:'w1',label:'計画の立て方（何をいつやるか）'},
  {v:'w2',label:'継続できない・サボってしまう'},
  {v:'w3',label:'復習の方法が分からない'},
  {v:'w4',label:'何から手をつければいいか分からない'},
  {v:'w5',label:'模試の活かし方'},
  {v:'w0',label:'特になし'}]});
 return steps;
}
function getAnswer(step){
 if(step.key==='subjects')return state.subjects;
 if(step.key==='worries')return state.worries;
 if(step.key.indexOf('level:')===0)return (step.subject in state.levels)?[state.levels[step.subject]]:[];
 return state[step.key]?[state[step.key]]:[];
}
function setAnswer(step,v){
 var i;
 if(step.key==='subjects'){
  if(v==='general'){state.subjects=(state.subjects.indexOf('general')>=0)?[]:['general'];}
  else{state.subjects=state.subjects.filter(function(x){return x!=='general';});
   i=state.subjects.indexOf(v);if(i>=0)state.subjects.splice(i,1);else state.subjects.push(v);}
  Object.keys(state.levels).forEach(function(k){if(state.subjects.indexOf(k)<0)delete state.levels[k];});
 }else if(step.key==='worries'){
  if(v==='w0'){state.worries=(state.worries.indexOf('w0')>=0)?[]:['w0'];}
  else{state.worries=state.worries.filter(function(x){return x!=='w0';});
   i=state.worries.indexOf(v);if(i>=0)state.worries.splice(i,1);else state.worries.push(v);}
 }else if(step.key.indexOf('level:')===0){state.levels[step.subject]=v;}
 else{state[step.key]=v;}
}
function render(){
 var steps=buildSteps();
 if(idx>=steps.length){showResult();return;}
 var step=steps[idx];
 bar.style.width=Math.round(idx/steps.length*100)+'%';
 labelEl.textContent='質問 '+(idx+1)+' / '+steps.length;
 qEl.textContent=step.q;
 hintEl.textContent=step.hint||'';
 optEl.innerHTML='';
 var ans=getAnswer(step);
 step.options.forEach(function(o){
  var b=document.createElement('button');
  b.type='button';b.className='sd-opt';b.textContent=o.label;
  b.setAttribute('aria-pressed',ans.indexOf(o.v)>=0?'true':'false');
  b.addEventListener('click',function(){
   if(step.type==='single'){setAnswer(step,o.v);idx++;render();}
   else{setAnswer(step,o.v);render();}
  });
  optEl.appendChild(b);
 });
 backBtn.style.visibility=(idx===0)?'hidden':'visible';
 nextBtn.style.display=(step.type==='multi')?'':'none';
 nextBtn.disabled=(ans.length===0);
}
backBtn.addEventListener('click',function(){if(idx>0){idx--;render();}});
nextBtn.addEventListener('click',function(){var steps=buildSteps();if(idx<steps.length&&getAnswer(steps[idx]).length>0){idx++;render();}});

/* ---------- おすすめ教材の組み立て ---------- */
function recSubject(name,usage){
 return {tag:name,title:'完全対策講座「'+name+'」',price:'20,000円（税込・買い切り）',why:'高校の基礎から入試レベルまでを1科目分にまとめた科目別PDF教材です。目次と対応範囲を確認してから選べます。',usage:usage,url:'/materials/',cta:'教材プランで見る'};
}
function recEnglish(sev){
 var out=[];
 var U={
  0:['単語帳は1日20語。翌日と1週間後に、訳を隠して思い出せたか確認する','教材は最初の単元から順に進め、例題は解説を閉じて自分で解き直す','週の終わりに、解けなかった問題だけを集めてもう一度解く'],
  1:['標準演習を1日1単元。解けなかった理由を「単語・文法・読み方」に分けて記録する','長文は週2回、時間を測って解き、根拠に線を引きながら読む','間違えた問題は翌日と1週間後に解き直す'],
  2:['志望校の形式に合わせた演習を週2〜3回。時間配分を先に決めてから解く','失点は「読み違い・時間不足・知識不足」に分類し、弱い単元だけ教材に戻る','月1回は本番と同じ形式・時間で通し演習をする']};
 if(sev===0){
  out.push({tag:'英語・まずここから',title:'理解する英単語帳1200＋α 改訂版（全文無料）',price:'無料',why:'語彙が不足したままだと、長文演習を増やしても得点に結びつきません。まず単語の土台を作ります。',usage:U[0],url:DRIVE_TANGO,cta:'無料で受け取る'});
  out.push({tag:'英語・土台固め',title:'完全対策講座「英語」',price:'20,000円（税込・買い切り）',why:'単語と並行して、英文の読み方そのものを基礎から体系的に固める教材です。',usage:U[0],url:'/materials/',cta:'教材プランで見る'});
 }else if(sev===1){
  out.push({tag:'英語',title:'完全対策講座「英語」',price:'20,000円（税込・買い切り）',why:'基礎はあるのに標準問題で詰まる段階では、読み方の手順を体系化するのが近道です。',usage:U[1],url:'/materials/',cta:'教材プランで見る'});
  out.push({tag:'英語・語彙の維持',title:'理解する英単語帳1200＋α 改訂版（全文無料）',price:'無料',why:'演習と並行して、語彙の抜けを埋め続けます。',usage:['1日20語を目安に、思い出せなかった語だけを翌日に持ち越す'],url:DRIVE_TANGO,cta:'無料で受け取る'});
 }else{
  out.push({tag:'英語',title:'完全対策講座「英語」',price:'20,000円（税込・買い切り）',why:'志望校レベルで伸ばすには、失点の分類と弱点単元の補強を往復させる進め方が合います。',usage:U[2],url:'/materials/',cta:'教材プランで見る'});
  out.push({tag:'英語・志望校対策',title:'英語の専門対策ページ',price:'個別指導の案内',why:'志望校の出題形式に合わせた対策の進め方をまとめています。',usage:['志望校の過去問で、形式ごとの失点傾向を確認する'],url:'/specialty/eigo/',cta:'専門対策を見る'});
 }
 return out;
}
function recMath(sev){
 var out=[];
 var tb=null;
 if(state.target==='t1')tb={title:'東大文系数学 最短突破',price:'9,990円（税込）',url:'https://kurodajuku.booth.pm/items/9212696'};
 else if(state.target==='t3')tb={title:'早慶文系数学 最短突破',price:'4,990円（税込）',url:'https://kurodajuku.booth.pm/items/9212679'};
 else if(state.target==='t4')tb={title:'MARCH文系数学 最短突破',price:'3,990円（税込）',url:'https://kurodajuku.booth.pm/items/9212636'};
 var U={
  0:['入口の確認で、抜けている単元を先に特定する','例題は「なぜその式を使うのか」を自分の言葉で説明してから解き直す','単元ごとに、見ずに解けるかを確認問題でチェックする'],
  1:['単元ごとに「方針を選ぶ理由」をノートに1行残す','解けなかった問題は翌日・1週間後・1か月後に解き直す','週1回は時間を測って演習する'],
  2:['志望校の出題形式で演習し、答案の書き方まで確認する','失点を「方針ミス・計算ミス・時間配分」に分類する','弱い単元だけ、体系教材に戻って補強する']};
 if(sev===0){
  out.push({tag:'数学・基礎から',title:'高校文系数学 最短習得',price:'14,990円（税込）',why:'数学I・A・II・B・Cの主要領域を基礎から学び直す教材です。入口診断で現在地を確認してから進めます。',usage:U[0],url:'https://kurodajuku.booth.pm/items/9212713',cta:'BOOTHで見る'});
  if(tb)out.push({tag:'数学・基礎の次',title:tb.title,price:tb.price,why:'基礎が固まったら、志望校レベルの演習に切り替えます。',usage:U[1],url:tb.url,cta:'BOOTHで見る'});
 }else{
  if(tb)out.push({tag:'数学・志望校別',title:tb.title,price:tb.price,why:'志望校の出題に絞った文系数学の演習教材です。',usage:U[sev],url:tb.url,cta:'BOOTHで見る'});
  out.push({tag:'数学・体系固め',title:'完全対策講座「数学」',price:'20,000円（税込・買い切り）',why:'単元を横断して体系的に学ぶ教材です。理系・国公立志望の方はこちらが対応範囲です（BOOTHの文系数学シリーズは文系向け）。',usage:U[sev],url:'/materials/',cta:'教材プランで見る'});
 }
 return out;
}
var KOKUGO_USAGE={
 modern:['設問を先に確認し、根拠を探しながら本文を読む','選択肢は「本文のどこが根拠か」を言えてから選ぶ','解き直しでは、間違えた理由を「読み違い・根拠の取り違え・時間不足」に分ける'],
 kobun:['文法と単語の基礎を先に固めてから読解に入る','短い文から、品詞分解→解釈の順で進める','訳した文章は翌日にもう一度訳し直す'],
 kanbun:['頻出の句形を先に覚え、短文で確認する','書き下し文を作ってから解釈する','句形は例文ごと覚えると定着しやすい']};
var SOCIAL_USAGE=['まず全体の流れを通読し、因果関係を自分の言葉で説明する','用語は隠して思い出せるかを確認しながら覚える','演習では「なぜその出来事が起きたか」まで答える'];
var ESSAY_REC={tag:'小論文',title:'小論文は、教材より「型と添削」が効きます',price:'案内ページで確認',why:'小論文は知識より、構成の型と添削の往復で伸びる科目です。専門対策ページで進め方を案内し、継続受講では答案添削に対応しています。',usage:['まず「主張→理由→具体例→結論」の型で1本書き切る','書いた答案は必ず他者の目で確認し、直した理由を残す','週1本のペースで、同じ型を別のテーマで書き直す'],url:'/specialty/shoronbun/',cta:'小論文の専門対策を見る'};
var MOCK_NOTE_REC={tag:'模試の活かし方',title:'note「模試の見直し方」',price:'980円（税込）',why:'模試は受けた後の見直しで学力に変わります。失点の分類から次の課題を決める手順をまとめています。',usage:['模試の翌日に失点を原因別に分類する','直す順番を決め、1週間以内に同じ形式の問題で確認する'],url:'https://note.com/iris_ruins/n/n275ac1bab7eb',cta:'noteで見る'};
function recGeneral(){
 var out=[];
 out.push({tag:'進め方・無料',title:'学習ガイド「一週間の勉強時間を組み立てる」',price:'無料',why:'計画が続かない原因の多くは、時間の見積もりと「終わりの条件」の曖昧さです。まず1週間の設計から直します。',usage:['1週間に使える時間を先に書き出す','科目ごとに「どこまでやれば終わりか」を決めて配置する','週末に15分だけ振り返り、翌週の計画を組み替える'],url:'/study-guides/weekly-study-plan/',cta:'ガイドを読む'});
 if(state.grade==='g1'||state.grade==='g2'){
  out.push({tag:'進め方',title:'note「定期テストと内申点」',price:'1,480円（税込）',why:'高1・高2は、定期テストと内申の積み上げが受験の土台になります。',usage:['テスト2週間前からの逆算表を作る','提出物と小テストを先に固定し、残り時間で演習を回す'],url:'https://note.com/iris_ruins/n/nd0cd401aeb31',cta:'noteで見る'});
 }
 out.push(MOCK_NOTE_REC);
 return out;
}
function buildRecs(){
 var recs=[];
 state.subjects.forEach(function(id){
  if(id==='english')recs=recs.concat(recEnglish(state.levels.english));
  else if(id==='math')recs=recs.concat(recMath(state.levels.math));
  else if(id==='modern')recs.push(recSubject('現代文',KOKUGO_USAGE.modern));
  else if(id==='kobun')recs.push(recSubject('古文',KOKUGO_USAGE.kobun));
  else if(id==='kanbun')recs.push(recSubject('漢文',KOKUGO_USAGE.kanbun));
  else if(id==='jhistory')recs.push(recSubject('日本史',SOCIAL_USAGE));
  else if(id==='whistory')recs.push(recSubject('世界史',SOCIAL_USAGE));
  else if(id==='geography')recs.push(recSubject('地理',SOCIAL_USAGE));
  else if(id==='civics')recs.push(recSubject('公共・政治経済',SOCIAL_USAGE));
  else if(id==='essay')recs.push(ESSAY_REC);
  else if(id==='general')recs=recs.concat(recGeneral());
 });
 if(state.worries.indexOf('w5')>=0&&state.subjects.indexOf('general')<0)recs.push(MOCK_NOTE_REC);
 return recs.slice(0,7);
}
function computeType(){
 var subs=state.subjects.filter(function(x){return x!=='general';});
 var sevs=subs.map(function(id){return state.levels[id];});
 var hasF=sevs.indexOf(0)>=0,hasA=sevs.indexOf(2)>=0;
 var onlyGeneral=(state.subjects.length===1&&state.subjects[0]==='general');
 if(state.period==='p4')return {type:'直前仕上げタイプ',desc:'本番まで3か月を切っています。新しい教材を広げるより、出る形式での演習と失点の分類に時間を寄せる時期です。'};
 if(onlyGeneral)return {type:'学習設計タイプ',desc:'教科そのものより、計画・継続・復習の仕組み側に課題があります。仕組みを先に直すと、同じ勉強時間でも成果が変わります。'};
 if(hasF)return {type:'基礎立て直しタイプ',desc:'一部の教科で基礎の抜けが全体の足を引っ張っています。応用演習を増やす前に、抜けている単元に戻るのが結果的に近道です。'};
 if(hasA)return {type:'実戦力アップタイプ',desc:'基礎と標準は固まっています。あとは志望校の形式に合わせた演習と、失点の分類・補強の往復で得点に変える段階です。'};
 return {type:'標準固めタイプ',desc:'基礎はできているのに、入試の標準レベルで止まっている状態です。読み方・解き方の「手順」を体系化すると抜けやすい段階です。'};
}
function primaryNext(){
 var subs=state.subjects.filter(function(x){return x!=='general';});
 var fCount=subs.filter(function(id){return state.levels[id]===0;}).length;
 var score=0;
 if(state.period==='p4')score+=3;else if(state.period==='p3')score+=2;
 if(fCount>=2)score+=2;else if(fCount===1)score+=1;
 if(state.worries.indexOf('w4')>=0)score+=1;
 if(state.grade==='g3'||state.grade==='gr')score+=1;
 if(state.subjects.indexOf('general')>=0)score+=1;
 if(score>=3)return 'diagnosis';
 if(state.subjects.length===1&&state.subjects[0]==='general')return 'line';
 if(state.worries.indexOf('w1')>=0)return 'line';
 return 'materials';
}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');}
function showResult(){
 var t=computeType();
 var recs=buildRecs();
 var primary=primaryNext();
 var html='';
 html+='<div class="sd-type"><p class="sd-step-label">簡易AI診断の結果</p><p class="sd-type-name">あなたは「'+esc(t.type)+'」です</p><p>'+esc(t.desc)+'</p>';
 if(prefill)html+='<p>志望先：「'+esc(prefill.label)+'」として診断しています。結果をLINEで相談する際も、この志望先を文面に入れて送れます。</p>';
 if(state.hours==='h1')html+='<p>使える時間が1日1時間未満のため、科目と単元を絞る前提で案内しています。広げるより、1つを確実に終わらせる設計が合います。</p>';
 if(state.period==='p3')html+='<p>本番まで3〜6か月です。基礎の補強と実戦演習の配分を、月単位で決めて進める時期です。</p>';
 if(state.worries.indexOf('w3')>=0)html+='<p>復習の進め方については、どの教材でも「翌日・1週間後にもう一度解く」サイクルを先に固定してください。教材の使い方にも、この前提で復習のタイミングを入れています。</p>';
 html+='</div>';
 html+='<h2>あなたに合う教材と使い方</h2>';
 recs.forEach(function(r){
  html+='<article class="sd-rec"><span class="sd-tag">'+esc(r.tag)+'</span><h3>'+esc(r.title)+'　<span class="sd-price">'+esc(r.price)+'</span></h3><p>'+esc(r.why)+'</p><p><strong>使い方（AIからの案内）</strong></p><ol class="sd-usage">';
  r.usage.forEach(function(u){html+='<li>'+esc(u)+'</li>';});
  html+='</ol><p><a class="btn" href="'+r.url+'"'+(r.url.indexOf('http')===0?' target="_blank" rel="noopener"':'')+'>'+esc(r.cta)+' →</a></p></article>';
 });
 html+='<h2>次の一歩は、3つから選べます</h2><div class="sd-next-grid">';
 var cards={
  materials:{title:'教材で自分で進める',body:'診断結果の教材から始める進め方です。進める順番と復習のタイミングは、上の「使い方」のとおりに進めてください。',links:'<a class="btn btn-dark" href="'+BOOTH+'" target="_blank" rel="noopener">BOOTHで教材を見る</a> <a class="btn" href="/study-guides/materials-catalog/">教材カタログ</a>'},
  line:{title:'LINEで相談する',body:'結果を見ながら、黒田に直接相談できます。「この教材で合っているか」「順番はこれでいいか」といった確認だけでも構いません。無料相談には原則24時間以内に返信します。',links:'<a class="btn btn-line" href="'+LINE_URL+'" target="_blank" rel="noopener">無料相談を申し込む</a>'},
  diagnosis:{title:'無料受験戦略診断（45分）',body:'志望校までの計画を固めたい場合は、45分の無料面談で現在地と優先課題を確定します。入塾は必須ではありません。',links:'<a class="btn btn-dark" href="/contact/">無料診断を申し込む</a>'}
 };
 ['materials','line','diagnosis'].forEach(function(k){
  var c=cards[k];
  html+='<div class="sd-next'+(primary===k?' rec':'')+'">'+(primary===k?'<span class="sd-rec-badge">あなたへのおすすめ</span>':'')+'<h3>'+c.title+'</h3><p>'+c.body+'</p><p>'+c.links+'</p></div>';
 });
 html+='</div>';
 var names=state.subjects.map(function(id){return SUBJECT_NAME[id];}).join('・');
 var msg='簡易AI診断を受けました。'+(prefill?'志望先は「'+prefill.label+'」です。':'')+'タイプは「'+t.type+'」、困っているのは '+names+' です。相談したいです。';
 html+='<div class="cta-box r63-line-card"><h3>診断結果を文面に入れて、LINEで相談する</h3><p>押すと、次の文面が入力された状態でLINEが開きます。内容を確認してから送信してください。結果をコピーして貼る必要はありません。</p><p class="r63-line-msg">送信される文面：「'+esc(msg)+'」</p><p><a class="btn btn-line" href="https://line.me/R/oaMessage/%40670gzfpd/?'+encodeURIComponent(msg)+'" target="_blank" rel="noopener">無料相談を申し込む</a></p><p>通話なしでOK／無理な勧誘なし／返信は原則24時間以内／送信文面は入力済みです／相談だけでもOKです。</p></div>';
 var recap=[];
 recap.push('学年：'+(GRADE_LABEL[state.grade]||''));
 recap.push('志望校：'+(TARGET_LABEL[state.target]||''));
 if(prefill)recap.push('志望先（遷移元ページ）：'+prefill.label);
 state.subjects.forEach(function(id){
  if(id==='general')recap.push('困っていること：進め方全般');
  else recap.push('困っている教科：'+SUBJECT_NAME[id]+'（'+(LEVEL_LABEL[state.levels[id]]||'')+'）');
 });
 recap.push('学習時間：'+(HOURS_LABEL[state.hours]||''));
 recap.push('本番まで：'+(PERIOD_LABEL[state.period]||''));
 recap.push('進め方の悩み：'+state.worries.map(function(w){return WORRY_LABEL[w];}).join('・'));
 html+='<p class="sd-recap">回答内容：'+esc(recap.join(' ／ '))+'</p>';
 html+='<p class="sd-disclaimer">この診断は、回答内容にもとづく簡易的な目安です。合格や得点を保証するものではありません。正確な優先順位は、模試の結果や実際の答案を見ながら、無料の受験戦略診断で確認できます。</p>';
 html+='<p class="sd-actions"><button class="btn" type="button" id="sd-copy" data-ga-event="result_copy" data-ga-tool="shindan">結果をコピー</button> <button class="btn" type="button" id="sd-print" data-ga-event="result_print" data-ga-tool="shindan">結果を印刷</button></p>';
 html+='<p><button class="btn" id="sd-restart" type="button">診断をやり直す</button></p>';
 resultEl.innerHTML=html;
 root.hidden=true;
 resultEl.hidden=false;
 document.getElementById('sd-restart').addEventListener('click',function(){
  state={grade:null,target:null,subjects:[],levels:{},hours:null,period:null,worries:[]};
  idx=0;resultEl.hidden=true;root.hidden=false;render();
  root.scrollIntoView({behavior:'smooth',block:'start'});
 });
 document.getElementById('sd-copy').addEventListener('click',function(){
  var text='簡易AI診断の結果\nタイプ：'+t.type+'\n'+recap.join('\n')+'\n（黒田塾 https://kurodaschool.jp/shindan/）';
  var done=function(){var b=document.getElementById('sd-copy');if(b){b.textContent='コピーしました';setTimeout(function(){b.textContent='結果をコピー';},2000);}};
  if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(text).then(done,function(){});}
  else{var ta=document.createElement('textarea');ta.value=text;document.body.appendChild(ta);ta.select();try{document.execCommand('copy');done();}catch(e){}document.body.removeChild(ta);}
 });
 document.getElementById('sd-print').addEventListener('click',function(){window.print();});
 // 計測用（結果の分類だけを渡す。回答内容・学年は送らない）
 try{document.dispatchEvent(new CustomEvent('ks:diagnosis-complete',{detail:{tool:'shindan',result:t.type}}));}catch(e){}
 resultEl.scrollIntoView({behavior:'smooth',block:'start'});
}
render();
})();
