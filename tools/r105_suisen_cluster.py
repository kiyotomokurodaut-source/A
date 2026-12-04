"""r105: 推薦・志望理由書クラスタ相互リンク完成。冪等。
目標KW #62 志望理由書 書き方 / #36 志望理由書 添削 / 評定平均・校内選考・推薦不合格系
点検で欠落を確認した接続のみ補完し、8ページ相互リンクを全接続にする。
各節は H2直下結論文の Answer Island 形式。料金・実績・未検証数値の新規主張なし。
"""
import pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "public"
SR = '<a href="/study-guides/shibou-riyusho/">志望理由書の書き方</a>'
RE = '<a href="/study-guides/shibou-riyusho-reibun/">志望理由書の例文の読み方</a>'
TE = '<a href="/study-guides/shibou-riyusho-tensaku/">志望理由書の添削</a>'
HY = '<a href="/study-guides/hyotei-heikin/">評定平均の上げ方と計算</a>'
KO = '<a href="/study-guides/kounai-senko/">校内選考の基準と通らない場合</a>'
FU = '<a href="/study-guides/suisen-fugoukaku/">推薦で不合格だった場合の進め方</a>'
SO = '<a href="/specialty/sogogata/">総合型選抜対策</a>'
SU = '<a href="/specialty/suisen/">学校推薦型選抜対策</a>'
TAIL = '進め方に不安がある場合は、相談だけでも歓迎です。無理な勧誘はしません。</p></section>'
SECTIONS = {
    "study-guides/shibou-riyusho-reibun": (
        '<section class="r105-section"><h2>例文は、評定・校内選考・不合格時の進め方と並べて読む</h2>'
        '<p>例文の型だけを真似ても、評定平均の条件や校内選考の基準を満たさなければ出願まで進みません。条件側を先に確認してから例文を使うと、手戻りが減ります。</p>'
        f'<p>評定は「{HY}」、校内選考は「{KO}」、結果が合わなかった場合は「{FU}」で確認し、例文の使い方を自分の条件に合わせてください。{TAIL}'
    ),
    "study-guides/shibou-riyusho-tensaku": (
        '<section class="r105-section"><h2>添削は、評定の条件確認と不合格時の備えまで含めて受ける</h2>'
        '<p>文章の添削だけでは、出願資格である評定平均や、推薦で進めなかった場合の一般選抜への切り替えまで決まりません。条件と備えを並べて確認すると、添削の優先順位が明確になります。</p>'
        f'<p>評定は「{HY}」、備えは「{FU}」で確認し、添削で直す順番を決めてください。{TAIL}'
    ),
    "study-guides/hyotei-heikin": (
        '<section class="r105-section"><h2>評定平均は、例文・添削・校内選考とセットで対策する</h2>'
        '<p>評定平均を上げる計画だけでは、志望理由書の完成度や校内選考の通過までは決まりません。書類側の準備と並行すると、推薦全体の見通しが立ちます。</p>'
        f'<p>書類は「{RE}」と「{TE}」、選考は「{KO}」、結果への備えは「{FU}」で確認し、評定対策と並べて進めてください。{TAIL}'
    ),
    "study-guides/kounai-senko": (
        '<section class="r105-section"><h2>校内選考対策は、例文と添削の準備を前倒しする</h2>'
        '<p>校内選考の基準を満たしても、志望理由書が未完成では期限に間に合いません。選考結果を待たずに例文の読み方と添削の準備を進めると、通過直後から動けます。</p>'
        f'<p>準備は「{RE}」と「{TE}」で確認し、選考の進め方と並行してください。{TAIL}'
    ),
    "study-guides/suisen-fugoukaku": (
        '<section class="r105-section"><h2>推薦で進めなかった場合は、例文・添削・評定の弱点から切り替える</h2>'
        '<p>不合格の原因を書類・評定・選考のどこかに切り分けてから一般選抜へ切り替えると、同じ弱点を次の出願に持ち込まずに済みます。</p>'
        f'<p>書類は「{RE}」と「{TE}」、評定は「{HY}」、選考は「{KO}」で振り返り、切り替えの順番を決めてください。{TAIL}'
    ),
    "specialty/sogogata": (
        '<section class="r105-section"><h2>総合型選抜は、例文の読み方と添削の順番で差がつく</h2>'
        '<p>総合型選抜の志望理由書は、例文を写すのではなく自分の活動に合わせて直す過程で完成度が上がります。添削を受ける順番を先に決めると、期限前の混み合いを避けられます。</p>'
        f'<p>進め方は「{RE}」と「{TE}」で確認し、総合型の準備に組み込んでください。{TAIL}'
    ),
    "specialty/suisen": (
        '<section class="r105-section"><h2>学校推薦型選抜は、例文と添削を校内選考の前に揃える</h2>'
        '<p>学校推薦型選抜では校内選考の後に書類を慌てて作ると、添削を受ける時間が残りません。例文の読み方と添削の流れを先に把握しておくと、選考通過後すぐに提出準備に入れます。</p>'
        f'<p>準備は「{RE}」と「{TE}」で確認し、推薦の進め方と並べて進めてください。{TAIL}'
    ),
}
for rel, html in SECTIONS.items():
    f = P / rel / "index.html"
    if not f.exists():
        print("missing", rel); continue
    s = f.read_text()
    if "r105-section" in s:
        print("skip (already)", rel); continue
    i = s.find('<section id="faq"')
    if i < 0:
        i = s.find('<section class="faq"')
    if i < 0:
        print("no anchor", rel); continue
    f.write_text(s[:i] + html + s[i:])
    print("added r105 section", rel)
