"""Generate the notes hub, article pages and homepage selection."""

import argparse
from datetime import date
from html import escape
import json
from pathlib import Path
import re
from string import Template
from urllib.parse import urlsplit

from notes_markdown import render

ROOT = Path(__file__).resolve().parents[1]
PAGE = Template((ROOT / "scripts/templates/notes.html").read_text(encoding="utf-8"))
START, END = "<!-- notes:start -->", "<!-- notes:end -->"


def read_image_assets(folder, site_images, images, used):
    assets = {}
    for filename in sorted(used):
        dimensions = images[filename]
        if len(dimensions) != 2 or any(type(size) is not int or size <= 0 for size in dimensions):
            raise ValueError(f"图片尺寸无效：{filename}")
        draft_image = folder / "images" / filename
        image = draft_image if draft_image.is_file() else site_images / filename
        if image.resolve() != (site_images / filename).resolve():
            assets[f"images/{filename}"] = image.read_bytes()
        elif not image.is_file():
            raise ValueError(f"缺少图片：{image}")
    return assets


def load_notes(source, site):
    notes = []
    for path in sorted(source.glob("*/note.json")):
        slug = path.parent.name
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
            raise ValueError(f"无效的手记目录名：{slug}")
        meta = json.loads(path.read_text(encoding="utf-8"))
        for key in ("title", "series", "date", "description"):
            if not isinstance(meta[key], str) or not meta[key].strip():
                raise ValueError(f"{slug} 缺少有效的 {key}")
        date.fromisoformat(meta["date"] + "-01" if len(meta["date"]) == 7 else meta["date"])
        if not re.fullmatch(r"\d{4}-\d{2}(?:-\d{2})?", meta["date"]):
            raise ValueError(f"{slug} 的日期格式须为 YYYY-MM 或 YYYY-MM-DD")
        if "source_url" in meta:
            url = urlsplit(meta["source_url"])
            if url.scheme != "https" or not url.hostname:
                raise ValueError(f"{slug} 的原文出处须为 HTTPS 地址")
        images = meta.get("images", {})
        body, headings, used = render((path.parent / "article.md").read_text(encoding="utf-8"), images)
        assets = read_image_assets(path.parent, site / "notes" / slug / "images", images, used)
        notes.append(dict(meta, slug=slug, body=body, headings=headings, assets=assets))
    if not notes:
        raise ValueError(f"未找到手记：{source}")
    return sorted(notes, key=lambda note: (note["date"], note["slug"]), reverse=True)


def notes_page(title, description, main, root, article=False):
    return PAGE.substitute(
        title=escape(title),
        description=escape(description),
        main=main,
        root=root,
        current="" if article else ' aria-current="page"',
        og_type="article" if article else "website",
    )


def note_date(note):
    value = note["date"]
    return f'<time datetime="{value}">{value.replace("-", ".")}</time>'


def list_item(note, prefix="", show_series=False):
    series = f' <span aria-hidden="true">·</span> {escape(note["series"])}' if show_series else ""
    return f'''<li>
  <h3 class="editorial-title"><a href="{prefix}{note["slug"]}/">{escape(note["title"])}</a></h3>
  <p class="notes-meta">{note_date(note)}{series}</p>
</li>'''


def note_list(notes, prefix="", show_series=False):
    entries = "\n".join(list_item(note, prefix, show_series) for note in notes)
    return f'<ul class="note-list">\n{entries}\n</ul>'


def article_page(note, series_number, older, newer):
    title = escape(note["title"])
    series = escape(note["series"])
    toc_items = "".join(
        f'<li><a href="#{anchor}">{escape(label)}</a></li>' for anchor, label in note["headings"]
    )
    toc = f"<ol>{toc_items}</ol>" if toc_items else ""
    folded = f'<details class="note-toc note-toc-mobile"><summary>文章目录</summary>{toc}</details>' if toc else ""
    aside = f'<nav class="note-toc note-toc-aside" aria-label="文章目录"><p>文章目录</p>{toc}</nav>' if toc else ""
    neighbors = []
    for label, neighbor in (("上一篇", older), ("下一篇", newer)):
        if neighbor:
            neighbors.append(
                f'<a class="notes-link" href="../{neighbor["slug"]}/">{label} · {escape(neighbor["title"])}</a>'
            )
    adjacent = (
        '          <nav class="note-neighbors" aria-label="系列文章">' + "".join(neighbors) + "</nav>\n"
        if neighbors else ""
    )
    source_link = ""
    if source_url := note.get("source_url"):
        label = escape(note.get("source_name", "查看原文"))
        source_link = f'          <p class="notes-meta note-source">原文出处 · <a href="{escape(source_url)}">{label}</a></p>\n'
    main = f'''    <div class="note-reading-layout">
      <article class="notes-width">
        <header class="note-header">
          <a class="notes-link" href="../">← 成长手记</a>
          <h1 class="notes-heading">{title}</h1>
          <p class="notes-meta">{note_date(note)} <span aria-hidden="true">·</span> <a href="../#series-{series_number}">{series}</a></p>
        </header>
        {folded}
        <div class="note-prose">
{note["body"]}
        </div>
        <footer class="note-end">
{source_link}{adjacent}          <a class="notes-link" href="../">← 返回成长手记</a>
        </footer>
      </article>
      {aside}
    </div>'''
    return notes_page(note["title"], note["description"], main, "../../", article=True)


def generate(source, site):
    notes = load_notes(source, site)
    grouped = {}
    for note in notes:
        grouped.setdefault(note["series"], []).append(note)
    sections = []
    files = {}
    for number, (series, articles) in enumerate(grouped.items(), 1):
        sections.append(f'''      <section class="notes-series" aria-labelledby="series-{number}">
        <h2 class="editorial-title" id="series-{number}" tabindex="-1">{escape(series)}</h2>
{note_list(articles)}
      </section>''')
        for index, note in enumerate(articles):
            older = articles[index + 1] if index + 1 < len(articles) else None
            newer = articles[index - 1] if index else None
            directory = f'notes/{note["slug"]}'
            files[f"{directory}/index.html"] = article_page(note, number, older, newer)
            files.update({f"{directory}/{name}": data for name, data in note["assets"].items()})
    main = '''    <div class="notes-width notes-index">
      <h1 class="notes-heading">成长手记</h1>
''' + "\n".join(sections) + "\n    </div>"
    files["notes/index.html"] = notes_page("成长手记", "小院的成长手记与系列文章。", main, "../")

    home = (site / "index.html").read_text(encoding="utf-8")
    if home.count(START) != 1 or home.count(END) != 1 or home.index(START) > home.index(END):
        raise ValueError("首页须包含一对成长手记生成标记")
    before, rest = home.split(START)
    _, after = rest.split(END)
    selection = note_list(notes[:3], "notes/", show_series=True)
    files["index.html"] = (
        f"{before}{START}\n{selection}\n"
        f'        <a class="notes-link" href="notes/">全部手记 →</a>\n        {END}{after}'
    )
    for name, data in files.items():
        target = site / name
        target.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(data, bytes):
            target.write_bytes(data)
        else:
            target.write_text(data, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path, help="Markdown 文章集合")
    parser.add_argument("--site", required=True, type=Path, help="含首页的静态站点目录")
    arguments = parser.parse_args()
    try:
        generate(arguments.source, arguments.site)
    except (OSError, ValueError, TypeError, KeyError) as error:
        parser.exit(1, f"{error}\n")
