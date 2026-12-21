#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第98弾: deep #121/#122/#123/#124 の機械的修復（冪等・--check対応）。

  * 長すぎる title（表示幅66超）を短い形へ差し替え
  * H1 と title 主題語（3文字n-gram）が一致しないページの title を差し替え
  * 120字超の description を文末で切り詰め（≤120字）
  * 同一ページ内の重複 H2「関連ページ」の2回目を「関連ページ（あわせて読みたい）」に
  * /specialty/shoronbun/ の重複ブロック（r71-cta-shoronbun-2 〜 r31:hub-guides 前）を除去
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

TITLE_FIX = {
    "/daigaku-juken/sankosho-route/keio-hogaku-eigo/": "慶應義塾大学 法学部 英語の参考書ルート｜黒田塾",
    "/daigaku-juken/sankosho-route/keio-keizai-sugaku/": "慶應義塾大学 経済学部 数学の参考書ルート｜黒田塾",
    "/daigaku-juken/sankosho-route/keio-shogaku-eigo/": "慶應義塾大学 商学部 英語の参考書ルート｜黒田塾",
    "/daigaku-juken/sankosho-route/meiji-seikei-eigo/": "明治大学 政治経済学部 英語の参考書ルート｜黒田塾",
    "/daigaku-juken/sankosho-route/todai-bunkei-eigo/": "東京大学 文科 英語の参考書ルート｜黒田塾",
    "/daigaku-juken/sankosho-route/waseda-hogaku-eigo/": "早稲田大学 法学部 英語の参考書ルート｜黒田塾",
    "/daigaku-juken/sankosho-route/waseda-kokusai-kyoyo-eigo/": "早稲田大学 国際教養学部 英語の参考書ルート｜黒田塾",
    "/daigaku-juken/sankosho-route/waseda-seikei-eigo/": "早稲田大学 政治経済学部 英語の参考書ルート｜黒田塾",
    "/nagare/teichaku-check/": "定着チェックの仕組み｜週次面談・答案添削・解き直し｜黒田塾",
    "/specialty/chukyo-keizai/": "中京大経済学部の過去問対策｜方式確認から配分まで｜黒田塾",
    "/specialty/daito-bunka-eigo/": "大東文化大英語の参考書ルート｜仕上げの順番と方式｜黒田塾",
    "/specialty/ferris-joshi-gakuin-daigaku-kokusai-koryu/": "フェリス女学院大国際交流学部の方式｜英語比重の確認｜黒田塾",
    "/specialty/fukuoka-kyoiku-kyoiku/": "福岡教育大教育学部の過去問対策｜二次科目の配分｜黒田塾",
    "/specialty/hokkaido-kyoiku-kyoiku/": "北海道教育大教育学部対策｜キャンパスと科目構成｜黒田塾",
    "/specialty/hyogo-kyoiku-gakko-kyoiku/": "兵庫教育大学校教育学部の方式｜小論文・面接の組み立て｜黒田塾",
    "/specialty/jissen-joshi-bungaku/": "実践女子大文学部の参考書ルート｜国語と英語の精読｜黒田塾",
    "/specialty/kanto-gakuin-daigaku-hogaku/": "関東学院大法学部の参考書ルート｜論述の土台｜黒田塾",
    "/specialty/kitakyushu-shiritsu-daigaku-keizai/": "北九州市立大経済学部の過去問対策｜共テと二次の配分｜黒田塾",
    "/specialty/kyoto-kyoiku-kyoiku/": "京都教育大教育学部の過去問対策｜共テと二次の組み立て｜黒田塾",
    "/specialty/miyagi-kyoiku-kyoiku/": "宮城教育大教育学部の参考書ルート｜課程・専攻の確認｜黒田塾",
    "/specialty/nara-joshi-eigo/": "奈良女子大英語の参考書ルート｜前期・後期の科目構成｜黒田塾",
    "/specialty/osaka-kyoiku-kyoiku/": "大阪教育大教育学部の参考書ルート｜二次科目の確認｜黒田塾",
    "/specialty/saitama-kenritsu-daigaku-hoken-iryo-fukushi/": "埼玉県立大保健医療福祉学部対策｜黒田塾の個別指導",
    "/specialty/showa-joshi-global-business/": "昭和女子大学グローバルビジネス学部対策｜黒田塾",
    "/specialty/showa-joshi-ningen-bunka/": "昭和女子大人間文化学部の過去問対策｜選択科目の配分｜黒田塾",
    "/specialty/tokai-daigaku-keizai/": "東海大政治経済学部の過去問対策｜全学部統一と一般選抜｜黒田塾",
    "/study-guides/juken-fuan-support/": "受験期の不安への学習支援｜塾にできること・できないこと｜黒田塾",
    "/study-guides/kokugo-juku/": "国語 塾は根拠の示し方と記述添削で決まる｜黒田塾",
    "/suisen/sogogata-sekkei/": "総合型選抜の3要素と一般入試の並行設計｜自己理解と大学研究｜黒田塾",
    # H1 3-gram 不一致（#123）の修正
    "/area/tokyo-taimen/": "都内で対面もできるオンライン塾｜東大卒塾長が個別指導｜黒田塾",
    "/specialty/kokugo/": "国語に強い塾｜現代文・古文・漢文を東大卒が個別指導｜黒田塾",
    "/specialty/suisen/": "学校推薦型選抜の塾｜推薦入試の小論文と面接対策｜黒田塾",
    "/study-guides/anki-no-kihon/": "暗記は思い出す間隔で決まる｜覚えられない原因と復習の作り方｜黒田塾",
    "/study-guides/eigo-chobun-yomenai/": "英語長文は止まる場所を切り分けて対策する｜黒田塾",
    "/study-guides/eiken-suisen-nyushi/": "英検の使い方は方式の確認から｜推薦・総合型で使う方法｜黒田塾",
    "/study-guides/heigan-kamoku-kyotsu-sekkei/": "併願の要は対策科目の総数｜黒田塾",
    "/study-guides/jishu-kanri/": "自習の管理は計画・記録・面談で回す｜自習管理の対策｜黒田塾",
    "/study-guides/juken-benkyo-1nichi-nanjikan/": "勉強時間は距離から逆算する｜受験勉強は1日何時間やればよいか",
    "/study-guides/kanbun-yomikata-taisaku/": "漢文は句法の整理で得点を安定させる｜漢文の読み方と対策の進め方",
    "/study-guides/kobun-shugo-hakaku/": "古文は敬語と助動詞で主語を追う｜主語把握のコツ｜黒田塾",
    "/study-guides/kou2-suisen-junbi/": "高2の推薦準備は評定と記録の積み上げから｜黒田塾",
    "/study-guides/shiritsu-heigan-nankou/": "併願校数は過去問演習の配分で決める｜黒田塾",
    "/study-guides/shiritsu-naniwari-goukaku-kangaekata/": "私立の何割は配点に換算して判断する｜黒田塾",
    "/study-guides/soten-yomikata/": "素点は換算・調整と分けて読む｜素点の読み方と確認手順｜黒田塾",
    "/study-guides/suimin-jikan-benkyo/": "睡眠は勉強の枠を決める前提｜睡眠時間と勉強の両立｜黒田塾",
    "/study-guides/tanki-daigaku-heigan-sekkei/": "短大併願は編入学まで含めた進路設計で決める｜黒田塾",
}

DUP_H2_PAGES = [
    "/hikaku/online-juku-osusume/", "/study-guides/hyotei-3-5-suisen/",
    "/study-guides/keio-keizai-sugaku-vs-chireki/", "/study-guides/kokuritsu-suisen-ippan-heigan/",
    "/study-guides/mensetsu-suisen-taisaku/", "/study-guides/seiseki-sagatta/",
    "/study-guides/shiken-jikan-haibun-senryaku/", "/study-guides/suisen-sengan-heigan/",
]


DESC_OVERRIDE = {
    "/university-exam/": "大学受験対策なら黒田塾。東大教育学部卒の黒田清友が、志望校から逆算した学習計画と英語・数学・国語・社会・小論文の指導、答案添削を担当。累計指導50名以上、45分の無料相談。",
}


def path_of(url: str) -> Path:
    return PUBLIC / url.strip("/") / "index.html"


def set_title(raw: str, new: str) -> str:
    m = re.search(r"<title>.*?</title>", raw, re.S)
    if not m:
        return raw
    if m.group(0) == f"<title>{new}</title>":
        return raw
    out = raw[:m.start()] + f"<title>{new}</title>" + raw[m.end():]
    # og:title / twitter:title も揃える
    old_title = m.group(0)[len("<title>"):-len("</title>")]
    out = out.replace(f'content="{old_title}" property="og:title"', f'content="{new}" property="og:title"')
    out = out.replace(f'content="{old_title}" name="twitter:title"', f'content="{new}" name="twitter:title"')
    out = out.replace(f'property="og:title" content="{old_title}"', f'property="og:title" content="{new}"')
    out = out.replace(f'name="twitter:title" content="{old_title}"', f'name="twitter:title" content="{new}"')
    return out


def trim_desc(raw: str) -> str:
    m = re.search(r'<meta content="([^"]*)" name="description"/>', raw)
    if not m:
        m = re.search(r'<meta name="description" content="([^"]*)"/>', raw)
    if not m:
        return raw
    desc = m.group(1)
    if len(desc) <= 120:
        return raw
    # 文単位で落とす
    parts = re.split(r"(?<=。)", desc)
    out = ""
    for p in parts:
        if len(out) + len(p) <= 120:
            out += p
        else:
            break
    if len(out) < 50:
        out = desc[:119] + "…"
    if out == desc:
        out = desc[:119] + "…"
    new = raw.replace(m.group(0), m.group(0).replace(desc, out), 1)
    new = new.replace(f'content="{desc}" property="og:description"', f'content="{out}" property="og:description"')
    new = new.replace(f'content="{desc}" name="twitter:description"', f'content="{out}" name="twitter:description"')
    new = new.replace(f'property="og:description" content="{desc}"', f'property="og:description" content="{out}"')
    new = new.replace(f'name="twitter:description" content="{desc}"', f'name="twitter:description" content="{out}"')
    return new


def fix_dup_h2(raw: str) -> str:
    idx = [m.start() for m in re.finditer(r"<h2>関連ページ</h2>", raw)]
    if len(idx) < 2:
        return raw
    pos = idx[1]
    return raw[:pos] + "<h2>関連ページ（あわせて読みたい）</h2>" + raw[pos + len("<h2>関連ページ</h2>"):]


def fix_shoronbun(raw: str) -> str:
    i = raw.find('<section id="r71-cta-shoronbun-2">')
    if i < 0:
        return raw
    j = raw.find("<!-- r31:hub-guides:start -->", i)
    if j < 0:
        return raw
    return raw[:i] + raw[j:]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changed = []
    for url, title in TITLE_FIX.items():
        p = path_of(url)
        if not p.is_file():
            print("missing", url)
            continue
        raw = p.read_text(encoding="utf-8")
        new = set_title(raw, title)
        if new != raw:
            changed.append(url)
            if not args.check:
                p.write_text(new, encoding="utf-8")
    for url in DUP_H2_PAGES:
        p = path_of(url)
        raw = p.read_text(encoding="utf-8")
        new = fix_dup_h2(raw)
        if new != raw:
            changed.append(url)
            if not args.check:
                p.write_text(new, encoding="utf-8")
    p = path_of("/specialty/shoronbun/")
    raw = p.read_text(encoding="utf-8")
    new = fix_shoronbun(raw)
    if new != raw:
        changed.append("/specialty/shoronbun/")
        if not args.check:
            p.write_text(new, encoding="utf-8")
    for url, desc in DESC_OVERRIDE.items():
        p = path_of(url)
        raw = p.read_text(encoding="utf-8")
        m = re.search(r'<meta content="([^"]*)" name="description"/>', raw) or re.search(r'<meta name="description" content="([^"]*)"/>', raw)
        if m and m.group(1) != desc:
            old = m.group(1)
            new = raw.replace(m.group(0), m.group(0).replace(old, desc), 1)
            new = new.replace(f'content="{old}" property="og:description"', f'content="{desc}" property="og:description"')
            new = new.replace(f'content="{old}" name="twitter:description"', f'content="{desc}" name="twitter:description"')
            new = new.replace(f'property="og:description" content="{old}"', f'property="og:description" content="{desc}"')
            new = new.replace(f'name="twitter:description" content="{old}"', f'name="twitter:description" content="{desc}"')
            if new != raw:
                changed.append(url)
                if not args.check:
                    p.write_text(new, encoding="utf-8")
    # descriptions: 全ページ
    for p in sorted(PUBLIC.rglob("index.html")):
        raw = p.read_text(encoding="utf-8")
        new = trim_desc(raw)
        if new != raw:
            changed.append(str(p.relative_to(PUBLIC)))
            if not args.check:
                p.write_text(new, encoding="utf-8")
    print(f"s98_quality: changed {len(changed)} files")
    if args.check and changed:
        print("\n".join(changed[:20]))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
