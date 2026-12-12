#!/usr/bin/env python3
"""r172: d122/第68・69弾統合時の古いスナップショット混入で巻き戻った
見出し改革タイトル8ページ分を、公開済み正本 76075b61 の値へ外科的に復旧する。

対象（title と dateModified のみ巻き戻り、description・H1 は不変であることを検証済み）:
  area, daigaku-juken/online, futoko, hattatsu,
  specialty/hongo-sanchome, specialty/icu, specialty/kyutei, specialty/nitto-komasen

意図的な変更（d122 の /online-tutoring/、第69弾-2 の重複大学5組）は対象に含めない。
冪等：既に復旧済みのページは変更しない。
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
BASE = "76075b61"
PAGES = [
    "area",
    "daigaku-juken/online",
    "futoko",
    "hattatsu",
    "specialty/hongo-sanchome",
    "specialty/icu",
    "specialty/kyutei",
    "specialty/nitto-komasen",
]


def git_show(path: str) -> str:
    return subprocess.run(
        ["git", "show", f"{BASE}:{path}"],
        capture_output=True, text=True, cwd=ROOT, check=True,
    ).stdout


def get_title(html: str) -> str:
    m = re.search(r"<title>([^<]*)</title>", html)
    return m.group(1) if m else ""


def get_datmod(html: str) -> str:
    m = re.search(r'"dateModified":"([^"]*)"', html)
    return m.group(1) if m else ""


def main() -> int:
    changed = []
    for page in PAGES:
        rel_html = f"public/{page}/index.html"
        rel_md = f"public/{page}/index.md"
        old_html = git_show(rel_html)
        old_title, old_dm = get_title(old_html), get_datmod(old_html)

        p = PUBLIC / page / "index.html"
        html = p.read_text(encoding="utf-8")
        new_title, new_dm = get_title(html), get_datmod(html)
        m_cur_lm = re.search(r'content="([^"]*)" name="last-modified"', html)
        m_old_lm_pre = re.search(r'content="([^"]*)" name="last-modified"', old_html)
        if (new_title == old_title and new_dm == old_dm
                and (not m_old_lm_pre or (m_cur_lm and m_cur_lm.group(1) == m_old_lm_pre.group(1)))):
            print(f"skip (already restored): {page}")
            continue
        if new_title != old_title:
            n = html.count(new_title)
            html = html.replace(new_title, old_title)
            print(f"{page}: title x{n} restored")
        if old_dm and new_dm and new_dm != old_dm:
            html = html.replace(f'"dateModified":"{new_dm}"', f'"dateModified":"{old_dm}"')
            print(f"{page}: dateModified {new_dm} -> {old_dm}")
        # meta last-modified は属性順が2通りあるため、現在値によらず正本値へ寄せる
        m_old_lm = re.search(r'content="([^"]*)" name="last-modified"', old_html)
        if m_old_lm:
            html, cnt = re.subn(
                r'content="[^"]*" name="last-modified"',
                f'content="{m_old_lm.group(1)}" name="last-modified"',
                html, count=1,
            )
            if cnt:
                print(f"{page}: meta last-modified -> {m_old_lm.group(1)}")
        p.write_text(html, encoding="utf-8")
        changed.append(rel_html)

        # index.md ミラー（frontmatter の title / updated）
        old_md = git_show(rel_md)
        pm = PUBLIC / page / "index.md"
        md = pm.read_text(encoding="utf-8")
        m_old_t = re.search(r'^title: "([^"]*)"', old_md, re.M)
        m_old_u = re.search(r'^updated: "([^"]*)"', old_md, re.M)
        if m_old_t:
            md, cnt = re.subn(r'^title: "[^"]*"', f'title: "{m_old_t.group(1)}"', md, count=1, flags=re.M)
            if cnt:
                print(f"{page}: md title restored")
        if m_old_u:
            md, cnt = re.subn(r'^updated: "[^"]*"', f'updated: "{m_old_u.group(1)}"', md, count=1, flags=re.M)
            if cnt:
                print(f"{page}: md updated restored")
        pm.write_text(md, encoding="utf-8")
        changed.append(rel_md)

    print(f"changed files: {len(changed)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
