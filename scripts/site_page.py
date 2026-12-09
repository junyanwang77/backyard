"""Render the shared shell for secondary pages."""

from html import escape
from pathlib import Path
from string import Template

TEMPLATE = Template(
    (Path(__file__).resolve().parent / "templates/page.html").read_text(encoding="utf-8")
)


def site_page(title, description, main, root, page_class, *, notes_current=False, article=False):
    return TEMPLATE.substitute(
        title=escape(title),
        description=escape(description),
        main=main,
        root=root,
        page_class=page_class,
        current=' aria-current="page"' if notes_current else "",
        og_type="article" if article else "website",
    )
