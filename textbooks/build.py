#!/usr/bin/env python3
"""真髄シリーズ 30冊を LuaLaTeX で組版し、監査（audit.py）まで行う。

使い方:  python3 textbooks/build.py [book_id ...]
"""
import subprocess, sys, shutil, pathlib, concurrent.futures as cf

ROOT = pathlib.Path(__file__).resolve().parent
BUILD = ROOT / "_build"
PDF = ROOT / "pdf"

# id, 書名, 大学, 科目, 体系講義ファイル
BOOKS = [
    ("todai-physics",    "東大物理の真髄",        "東京大学",           "物理",     "physics"),
    ("todai-chemistry",  "東大化学の真髄",        "東京大学",           "化学",     "chemistry"),
    ("todai-biology",    "東大生物の真髄",        "東京大学",           "生物",     "biology"),
    ("kyodai-english",   "京大英語の真髄",        "京都大学",           "英語",     "english"),
    ("kyodai-physics",   "京大物理の真髄",        "京都大学",           "物理",     "physics"),
    ("kyodai-chemistry", "京大化学の真髄",        "京都大学",           "化学",     "chemistry"),
    ("kyodai-biology",   "京大生物の真髄",        "京都大学",           "生物",     "biology"),
    ("kyodai-jhistory",  "京大日本史の真髄",      "京都大学",           "日本史",   "jhistory"),
    ("hitotsubashi-english",  "一橋大学英語の真髄",   "一橋大学",       "英語",     "english"),
    ("hitotsubashi-jhistory", "一橋大学日本史の真髄", "一橋大学",       "日本史",   "jhistory"),
    ("hitotsubashi-whistory", "一橋大学世界史の真髄", "一橋大学",       "世界史",   "whistory"),
    ("handai-english",   "阪大英語の真髄",        "大阪大学",           "英語",     "english"),
    ("handai-physics",   "阪大物理の真髄",        "大阪大学",           "物理",     "physics"),
    ("handai-chemistry", "阪大化学の真髄",        "大阪大学",           "化学",     "chemistry"),
    ("meidai-english",   "名大英語の真髄",        "名古屋大学",         "英語",     "english"),
    ("meidai-physics",   "名大物理の真髄",        "名古屋大学",         "物理",     "physics"),
    ("meidai-chemistry", "名大化学の真髄",        "名古屋大学",         "化学",     "chemistry"),
    ("tohoku-english",   "東北大英語の真髄",      "東北大学",           "英語",     "english"),
    ("tohoku-physics",   "東北大物理の真髄",      "東北大学",           "物理",     "physics"),
    ("tohoku-chemistry", "東北大化学の真髄",      "東北大学",           "化学",     "chemistry"),
    ("waseda-math",      "早稲田理系数学の真髄",  "早稲田大学（理工系）", "数学",   "math"),
    ("waseda-physics",   "早稲田物理の真髄",      "早稲田大学（理工系）", "物理",   "physics"),
    ("waseda-chemistry", "早稲田化学の真髄",      "早稲田大学（理工系）", "化学",   "chemistry"),
    ("keio-math",        "慶應理系数学の真髄",    "慶應義塾大学（理工・医）", "数学", "math"),
    ("keio-physics",     "慶應物理の真髄",        "慶應義塾大学（理工・医）", "物理", "physics"),
    ("keio-chemistry",   "慶應化学の真髄",        "慶應義塾大学（理工・医）", "化学", "chemistry"),
    ("keio-essay",       "慶應小論文の真髄",      "慶應義塾大学",       "小論文",   "essay"),
    ("tus-math",         "東京理科大数学の真髄",  "東京理科大学",       "数学",     "math"),
    ("med-math",         "国公立医学部数学の真髄", "国公立大学医学部",  "数学",     "math"),
    ("med-english",      "国公立医学部英語の真髄", "国公立大学医学部",  "英語",     "english"),
]

TEMPLATE = r"""\documentclass[a4paper,11pt,openany]{ltjsbook}
\usepackage{shinzui}
\SetBook{%(title)s}{%(univ)s}{%(subject)s}{No.%(no)02d}
\hypersetup{pdftitle={%(title)s},pdfsubject={%(univ)s %(subject)s}}
\begin{document}
\MakeCover
\frontmatter
\input{common/intro}
\tableofcontents
\mainmatter
\input{books/%(id)s}
\appendix
\input{common/checklist-%(core)s}
\end{document}
"""

def build(entry, no):
    bid, title, univ, subject, core = entry
    BUILD.mkdir(exist_ok=True)
    tex = BUILD / f"{bid}.tex"
    tex.write_text(TEMPLATE % dict(id=bid, title=title, univ=univ, subject=subject, core=core, no=no), encoding="utf-8")
    env = dict(**__import__("os").environ, TEXINPUTS=f"{ROOT}//:")
    for _ in range(3):  # 目次・LastPage 解決のため3回
        r = subprocess.run(["lualatex", "-interaction=nonstopmode", "-halt-on-error", f"-output-directory={BUILD}", str(tex)],
                           cwd=ROOT, env=env, capture_output=True, text=True, errors="replace")
        if r.returncode != 0:
            return bid, False, r.stdout[-2500:]
    shutil.copy(BUILD / f"{bid}.pdf", PDF / f"{bid}.pdf")
    return bid, True, ""

def main():
    want = set(sys.argv[1:])
    PDF.mkdir(exist_ok=True)
    jobs = [(e, i + 1) for i, e in enumerate(BOOKS) if not want or e[0] in want]
    ok = True
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        for bid, good, log in ex.map(lambda a: build(*a), jobs):
            print(("OK   " if good else "FAIL ") + bid)
            if not good:
                ok = False
                print(log)
    if ok:
        r = subprocess.run([sys.executable, str(ROOT / "audit.py")] + sorted(want))
        ok = r.returncode == 0
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
