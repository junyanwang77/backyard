"""Generate the homepage timeline and yearly archive from one Markdown file."""

import argparse
from datetime import date
from html import escape
from itertools import groupby
from pathlib import Path
import re

from site_page import site_page

CATEGORIES = {"里程碑", "功能更新", "体验优化", "内容更新", "设计探索", "作品进展"}
ENTRY = re.compile(r"(\d{4}-\d{2}(?:-\d{2})?) · ([^·]+) · (.+)")
START, END = "<!-- updates:start -->", "<!-- updates:end -->"
SPROUT = (
    '<svg class="updates-sprout" viewBox="0 0 64 64" aria-hidden="true" focusable="false">'
    '<g fill="none" stroke="currentColor" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M32 49V35c0-8 4-14 11-19M33 38c-3-7-8-11-15-13"/>'
    '<path d="M34 30c-2-8 3-15 14-17 0 10-5 16-14 17ZM31 38c-10 0-16-5-17-15 10 0 16 5 17 15ZM24 49h16"/>'
    '</g></svg>'
)


def load_updates(source):
    heading, *sections = re.split(r"^## ", source.read_text(encoding="utf-8").strip(), flags=re.M)
    if heading.strip() != "# 小院近况" or not sections:
        raise ValueError("近况 Markdown 须以「# 小院近况」开头，并包含至少一条近况")
    entries = []
    for index, section in enumerate(sections, 1):
        lines = [line.strip() for line in section.splitlines() if line.strip()]
        match = ENTRY.fullmatch(lines[0]) if lines else None
        if not match or len(lines) != 2:
            raise ValueError(f"第 {index} 条近况须包含日期、分类、标题和一行说明")
        day, category, title = match.groups()
        if category not in CATEGORIES:
            raise ValueError(f"第 {index} 条近况的分类无效")
        date.fromisoformat(day + "-01" if len(day) == 7 else day)
        entries.append((day, category, title, lines[1]))
    return sorted(entries, key=lambda entry: entry[0], reverse=True)


def timeline(entries):
    rows = []
    for day, category, title, summary in entries:
        rows.append(f'''          <li class="updates-event">
            <p class="updates-meta"><time datetime="{day}">{day.replace("-", ".")}</time> <span aria-hidden="true">·</span> {category}</p>
            <h3 class="updates-event-title">{escape(title)}</h3>
            <p class="updates-summary">{escape(summary)}</p>
          </li>''')
    return '<ol class="updates-timeline" role="list">\n' + "\n".join(rows) + "\n        </ol>"


def panel_header(level):
    return f'''      <header class="updates-header">
        <{level} class="updates-heading" id="updates-title">{SPROUT}小院近况</{level}>
        <p class="updates-motto">慢慢生长</p>
      </header>'''


def generate(source, site):
    entries = load_updates(source)
    home = site / "index.html"
    html = home.read_text(encoding="utf-8")
    if html.count(START) != 1 or html.count(END) != 1 or html.index(START) > html.index(END):
        raise ValueError("首页须包含一对小院近况生成标记")
    before, rest = html.split(START)
    _, after = rest.split(END)
    panel = f'''    <section class="card updates-panel updates-home" aria-labelledby="updates-title">
{panel_header("h2")}
        {timeline(entries[:5])}
      <div class="updates-footer">
        <a href="updates/">查看全部近况 <span aria-hidden="true">→</span></a>
      </div>
    </section>'''

    years = []
    for year, group in groupby(entries, key=lambda entry: entry[0][:4]):
        years.append(f'''      <section class="updates-year" aria-labelledby="updates-{year}">
        <h2 class="updates-year-title" id="updates-{year}">{year} 年</h2>
        {timeline(group)}
      </section>''')
    archive = (
        '    <div class="card updates-panel">\n' + panel_header("h1") + "\n"
        + "\n".join(years) + '''
      <div class="updates-footer">
        <a href="../#updates-title"><span aria-hidden="true">←</span> 返回首页近况</a>
      </div>
    </div>'''
    )
    archive_html = site_page(
        "小院近况", "按年份回看小院的作品、手记和日常变化。",
        archive, "../", "updates-page", page_path="/updates/",
    )
    archive_path = site / "updates/index.html"
    archive_path.parent.mkdir(parents=True, exist_ok=True)
    archive_path.write_text(archive_html, encoding="utf-8")
    home.write_text(f"{before}{START}\n{panel}\n    {END}{after}", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path, help="近况 Markdown 文件")
    parser.add_argument("--site", required=True, type=Path, help="含首页的静态站点目录")
    args = parser.parse_args()
    try:
        generate(args.source, args.site)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
