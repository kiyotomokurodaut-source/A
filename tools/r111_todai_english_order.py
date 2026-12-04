"""r111: 東大英語の中心ページ組み直し（構成案 todai-english-rebuild-plan-2026-12-04）。冪等。

- /study-guides/todai-english-time-allocation/ を再構成する：
  節A「解く順番は序盤の頭の状態から決める」新設、配分表を理由つき新配分に差し替え、
  節C「リスニングの下読みは選んで読む」・節D「第5問と第1問Bの読み方」新設、
  失敗節に解き順の失敗2件を追加、FAQに2問追加（FAQPage JSON-LDも同期）。
- /study-guides/todai-listening/ の先読み節へ「選んで読む下読み」の小節を追加。
- 文章は全て黒田塾のオリジナル。未検証数値の新規主張なし。料金・実績の変更なし。
"""
import pathlib
import re

P = pathlib.Path(__file__).resolve().parent.parent / "public"
MARK = "order-design"

OLD_DESC = ("東大英語の時間配分を、試験開始からの経過時刻つきの配表で示します。"
            "全体確認3分・英作文15分・要約12分・和訳10分・リスニング30分・長文18分。"
            "大問ごとに次へ進む時刻を決める手順まで解説。")
NEW_DESC = ("東大英語の時間配分を、解く順番の理由とともに、試験開始からの経過時刻つきの"
            "配分表で示します。和訳から入り、推敲で伸びる英作文・要約は中盤へ。"
            "リスニングの下読みの選び方と長文の読み方まで解説。")
assert 60 <= len(NEW_DESC) <= 130, len(NEW_DESC)

SECTION_A = (
    '<section id="order-design"><h2>解く順番は「序盤の頭の状態」から決める</h2>'
    '<p>東大英語の解き順は、得意な順ではなく、序盤に飛びつきにくい順に設計します。'
    '失点の振れ幅が小さい和訳で入り、推敲で伸びる要約と英作文は中盤に置き、'
    '長文は後半にまとめて読むのが基本形です。</p>'
    '<p>試験の序盤は、早く答えを出したい気持ちが強く、根拠の確認が浅くなりがちです。'
    '本文を最後まで読む前に「これが答えだ」と決めてしまうと、後から根拠の弱さに気づいても、'
    '序盤に使った時間は戻りません。</p>'
    '<p>だから序盤に置くのは、判断がぶれにくく、間違えても傷の小さい設問です。'
    '和訳は、構文と語彙が取れれば答案の形が安定し、得点の振れ幅が比較的小さいため、'
    '入り口に向いています。</p>'
    '<p>逆に、要約と英作文は、書き上げた後に読み返して直すほど答案が良くなる設問です。'
    '推敲の時間を確保できる中盤に置き、終盤に追い込まれて推敲なしで出す事態を避けます。'
    '要約には、答案は書けるのに内容の取り違えで大きく落とす型もあるため、'
    '落ち着いて取り組める位置に置く意味もあります。</p>'
    '<p>順番は、次の配分表とセットで初めて機能します。順番だけを決めても、'
    '各大問を離れる時刻がなければ、1つの大問の引きずりが全体に広がります。</p></section>\n'
)

NEW_TABLE_SECTION_HEAD = (
    '<section id="time-example"><h2>合計120分の配分例（解く順番と、その理由）</h2>'
    '<p>時間はすべて試験開始からの経過分数です。たとえば「開始後11分」は、'
    '和訳を始めてから11分ではなく、<strong>試験開始から11分</strong>を意味します。'
    '各行には、その順番に置く理由もあわせて書きました。'
    '理由が分かれば、自分の得意・不得意に合わせて並べ替えられます。</p>'
    '<div class="table-scroll" role="region" aria-label="東大英語の時間配分例" tabindex="0">'
    '<table class="guide-table"><caption>説明用の配分例。リスニングと見直しを含め合計120分。</caption>'
    '<thead><tr><th scope="col">経過時間</th><th scope="col">作業</th><th scope="col">割り当て</th>'
    '<th scope="col">この順番に置く理由</th></tr></thead><tbody>'
    '<tr data-duration="2"><th scope="row">開始後0～2分</th><td>全体確認＋英作文のお題を確認</td><td>2分</td>'
    '<td>英作文の構想を、他の大問を解く間も頭の片隅で温め始めるため</td></tr>'
    '<tr data-duration="9"><th scope="row">開始後2～11分</th><td>和訳（第4問B）</td><td>9分</td>'
    '<td>難度が安定し、序盤の飛びつきによる失点の振れ幅が小さいため</td></tr>'
    '<tr data-duration="12"><th scope="row">開始後11～23分</th><td>英作文（第2問）</td><td>12分</td>'
    '<td>温めてきた構想を使い、推敲の時間まで確保するため</td></tr>'
    '<tr data-duration="13"><th scope="row">開始後23～36分</th><td>日本語要約（第1問A）</td><td>13分</td>'
    '<td>得点の見通しが立った中盤で、下書きと清書、推敲に時間を使うため</td></tr>'
    '<tr data-duration="4"><th scope="row">開始後36～40分</th><td>誤り指摘（第4問A）</td><td>4分</td>'
    '<td>文法・語法の型で判断できる箇所から確かめる。途中まででよく、残りは最後に戻るため</td></tr>'
    '<tr data-duration="5"><th scope="row">開始後40～45分</th><td>リスニングの下読み</td><td>5分</td>'
    '<td>後述の「選んで読む」手順で、聞く対象を先に決めるため</td></tr>'
    '<tr data-duration="30"><th scope="row">開始後45～75分</th><td>リスニング（第3問）</td><td>30分</td>'
    '<td>固定枠。放送中は聞くことに集中し、聞きながら解かないため</td></tr>'
    '<tr data-duration="25"><th scope="row">開始後75～100分</th><td>長文読解（第5問）</td><td>25分</td>'
    '<td>先に内容一致の選択肢を眺め、話題と登場人物を押さえてから読むため</td></tr>'
    '<tr data-duration="18"><th scope="row">開始後100～118分</th><td>長文読解（第1問B）</td><td>18分</td>'
    '<td>全文を通読してから設問を解くため</td></tr>'
    '<tr data-duration="2"><th scope="row">開始後118～120分</th><td>見直し・確認</td><td>2分</td>'
    '<td>マークと解答欄を確認し、誤り指摘（第4問A）の残りがあればここで埋めるため</td></tr>'
    '</tbody><tfoot><tr><th colspan="2" scope="row">合計</th><td colspan="2">120分</td></tr></tfoot>'
    '</table></div>'
)

SECTION_C = (
    '<section id="listening-skim"><h2>リスニングの下読みは「選んで読む」</h2>'
    '<p>下読みでは、設問文は全部読みますが、選択肢は全部を読まず、差が出る部分だけを比べます。'
    '数字が焦点の設問だけは選択肢を全部読み、読み上げられる数字を待ち構えます。</p>'
    '<ol><li><strong>設問文は全部読む。</strong>「何を・なぜ・いくつ」といった疑問詞に印を付け、'
    '聞く対象を先に決めます。</li>'
    '<li><strong>選択肢は差分だけを見る。</strong>選択肢同士で共通する言い回しは区切って読み飛ばし、'
    '数字・固有名詞・否定・程度など、差が出る部分だけを比べます。</li>'
    '<li><strong>数字の設問だけは全部読む。</strong>数字は話の流れや前後の文脈からは復元できません。'
    '「どの数字が読み上げられるか」を待ち構える構えが必要です。</li>'
    '<li><strong>放送中は、聞きながら解かない。</strong>放送中は聞くことに集中し、'
    '判断は放送の合間と終了直後に回します。放送中に他の大問へ手を出すことはせず、'
    '誤り指摘（第4問A）の残りは、最後の確認の時間で埋めます。</li></ol>'
    '<p>先読みの型の詳しい手順は、<a href="/study-guides/todai-listening/">東大リスニング対策</a>の'
    '「先読みの型」の節にまとめています。この配分表では、下読みに開始後40～45分の5分を充てています。</p>'
    '</section>\n'
)

SECTION_D = (
    '<section id="reading-q5-q1b"><h2>第5問と第1問Bは、読み方を先に決めておく</h2>'
    '<p>第5問は、本文の前に末尾の内容一致の選択肢を眺めて話題を押さえてから読みます。'
    '第1問Bは、設問を解きながら読むのではなく、全文を通読してから設問に答えます。</p>'
    '<h3>第5問：選択肢から地図を持って本文に入る</h3>'
    '<p>読み始める前に、末尾の内容一致問題の選択肢を通覧し、話題と、物語文なら登場人物の顔ぶれを'
    '押さえます。選択肢を覚える必要はありません。「何についての話か」という地図を持って本文に入ることで、'
    '初読で迷う時間が減り、内容の保持も安定します。</p>'
    '<h3>第1問B：全文を通読してから設問を解く</h3>'
    '<p>設問の周辺だけを探して部分的に読む解き方は、易しい年では速く見えます。しかし難度が上がると'
    '根拠の取り違えが増え、結局は読み直しに時間がかかります。まず全文を通読して全体の流れを押さえ、'
    'それから設問に答える進め方を基本にしてください。</p></section>\n'
)

FAIL_ADD = (
    '<h3>要約（第1問A）から解き始める</h3>'
    '<p>要約は、答案自体は書けても、内容の取り違えで大きく落とす型がある設問です。'
    '序盤の焦りと重なると、取り違えに気づく余裕がなくなります。'
    '得点の見通しが立った中盤に置く設計にしてください。</p>'
    '<h3>推敲で伸びる設問を最後に回す</h3>'
    '<p>要約と英作文は、読み返して直すほど答案が良くなります。最後に回すと推敲の時間が消え、'
    '伸ばせるはずの点を取り切れません。中盤に置くのは、その時間を守るための設計です。</p>'
)

FAQ_Q1 = "東大英語は、大問の順番どおりに解くべきですか？"
FAQ_A1 = ("解く順番は自由で、番号どおりである必要はありません。ただし、序盤は答えに飛びつきやすいこと、"
          "要約・英作文は推敲で伸びることを考えて、順番は先に設計しておくべきです。"
          "このページの配分表では、和訳から入り、英作文・要約を中盤に置く順番を示しています。")
FAQ_Q2 = "リスニングの選択肢は、全部読むべきですか？"
FAQ_A2 = ("下読みの時間では、設問文は全部読みますが、選択肢は全部を読む必要はありません。"
          "選択肢同士で共通する部分は読み飛ばし、数字・固有名詞・否定・程度など、差が出る部分だけを比べてください。"
          "例外は、数字が焦点の設問です。その設問だけは選択肢を全部読み、どの数字が読み上げられるかを待ち構えます。")

LISTENING_ADD = (
    '<h3>下読みは「選んで読む」：全部を読む時間はない</h3>'
    '<p>現行形式の選択肢は量が多く、下読みの時間内に全文を丁寧に読み切ることはできません。'
    '読み方は3つに分けます。設問文は全部読み、疑問詞に印を付けて聞く対象を決める。'
    '選択肢は、選択肢同士で共通する言い回しを区切って読み飛ばし、数字・固有名詞・否定・程度など、'
    '差が出る部分だけを比べる。数字が焦点の設問だけは例外で、選択肢を全部読み、'
    '「どの数字が読み上げられるか」を待ち構えます。数字は話の流れからは復元できないためです。</p>'
    '<p>あわせて、放送中は聞きながら解かないことも原則にします。放送中は聞くことに集中し、'
    '判断は放送の合間に回してください。下読み5分を含む本番の配分の置き方は、'
    '<a href="/study-guides/todai-english-time-allocation/">東大英語の時間配分</a>の配分表にまとめています。</p>'
)


def rep(s, old, new, label, count=1):
    n = s.count(old)
    if n == 0:
        raise SystemExit(f"anchor not found: {label}")
    if count is not None and n != count:
        raise SystemExit(f"anchor count {n} != {count}: {label}")
    return s.replace(old, new)


def main():
    f = P / "study-guides/todai-english-time-allocation/index.html"
    s = f.read_text()
    if MARK in s:
        print("skip time-allocation (already r111)")
    else:
        # 1. description（meta/og/twitter/JSON-LD の同一文字列を一括）
        n = s.count(OLD_DESC)
        assert n >= 4, f"desc occurrences {n}"
        s = s.replace(OLD_DESC, NEW_DESC)
        # 2. intro
        s = rep(s,
                '予定のずれに気づきやすくなります。</p>',
                '予定のずれに気づきやすくなります。さらに、どの順番で解くかも、'
                '序盤の焦りと推敲に必要な時間を考えて、先に決めておきます。</p>',
                "intro")
        # 3. summary-box
        s = rep(s,
                '<li>演習記録から自分の配分へ直し、失敗の型を3つに絞って防ぐ</li>',
                '<li>解く順番は、序盤に飛びつきにくい順に設計する（和訳から入り、推敲で伸びる設問は中盤へ）</li>'
                '<li>演習記録から自分の配分へ直し、解き順の失敗を防ぐ</li>',
                "summary-box")
        # 4. 節A を time-example の直前に新設
        s = rep(s, '<section id="time-example">', SECTION_A + '<section id="time-example">', "section A")
        # 5. 配分表を理由つき新配分に差し替え（見出し〜表の閉じまで）
        s2, nsub = re.subn(r'<section id="time-example">.*?</table></div>',
                           lambda m: NEW_TABLE_SECTION_HEAD, s, count=1, flags=re.S)
        assert nsub == 1, "table replace failed"
        s = s2
        # 6. 節C・節D を time-adjustment の直前に新設
        s = rep(s, '<section id="time-adjustment">',
                SECTION_C + SECTION_D + '<section id="time-adjustment">', "sections C/D")
        # 7. time-adjustment に並べ替え判断の一段落を追加
        s = rep(s,
                '語彙・構文・論理・表現の復習へ戻します。</p></section>',
                '語彙・構文・論理・表現の復習へ戻します。</p>'
                '<p>順番や配分を並べ替えるときは、気分ではなく理由で判断します。'
                '序盤の飛びつきで失点の振れ幅が大きい設問か、推敲で伸びる設問か、動かせない固定枠か。'
                'この3点で見れば、自分の得意・不得意に合わせた並べ替えができます。</p></section>',
                "adjustment note")
        # 8. 失敗節：見出し変更＋解き順の失敗2件を追加
        s = rep(s, '<h2>時間配分で起きやすい三つの失敗</h2>', '<h2>時間配分で起きやすい失敗</h2>', "fail h2")
        s = rep(s,
                'へ原因別に戻してください。</p></section>',
                'へ原因別に戻してください。</p>' + FAIL_ADD + '</section>',
                "fail add")
        # 9. FAQ（画面）に2問追加
        s = rep(s,
                '配分の直し方を一緒に確認しています。</p></section><!-- r31:related-guides:start -->',
                '配分の直し方を一緒に確認しています。</p>'
                f'<h3>{FAQ_Q1}</h3><p>{FAQ_A1}</p>'
                f'<h3>{FAQ_Q2}</h3><p>{FAQ_A2}</p>'
                '</section><!-- r31:related-guides:start -->',
                "faq visible")
        # 10. FAQPage JSON-LD に2問追加（画面と一致）
        import json
        q1 = json.dumps({"@type": "Question", "name": FAQ_Q1,
                         "acceptedAnswer": {"@type": "Answer", "text": FAQ_A1}},
                        ensure_ascii=False, separators=(",", ":"))
        q2 = json.dumps({"@type": "Question", "name": FAQ_Q2,
                         "acceptedAnswer": {"@type": "Answer", "text": FAQ_A2}},
                        ensure_ascii=False, separators=(",", ":"))
        s = rep(s,
                '配分の直し方を一緒に確認しています。"}}]',
                '配分の直し方を一緒に確認しています。"}},' + q1 + ',' + q2 + ']',
                "faq jsonld")
        # 11. 更新日を 2026-12-04 にそろえる
        s = rep(s, '<time datetime="2026-11-29">2026年11月29日</time>',
                '<time datetime="2026-12-04">2026年12月4日</time>', "byline date")
        s = rep(s, 'content="2026-11-29" name="last-modified"',
                'content="2026-12-04" name="last-modified"', "last-modified")
        s = s.replace('"dateModified":"2026-11-29"', '"dateModified":"2026-12-04"')
        f.write_text(s)
        print("updated time-allocation")

    g = P / "study-guides/todai-listening/index.html"
    t = g.read_text()
    if "下読みは「選んで読む」" in t:
        print("skip listening (already r111)")
    else:
        t = rep(t,
                '先読みで比較の焦点を先に決めることが、この型の直接の対策になります。</p></section>',
                '先読みで比較の焦点を先に決めることが、この型の直接の対策になります。</p>'
                + LISTENING_ADD + '</section>',
                "listening skim")
        t = t.replace('<time datetime="2026-11-29">2026年11月29日</time>',
                      '<time datetime="2026-12-04">2026年12月4日</time>')
        t = t.replace('content="2026-11-30" name="last-modified"',
                      'content="2026-12-04" name="last-modified"')
        t = t.replace('"dateModified":"2026-11-30"', '"dateModified":"2026-12-04"')
        g.write_text(t)
        print("updated listening")


if __name__ == "__main__":
    main()
