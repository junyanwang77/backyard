"""Render the Markdown conventions used by the notes collection."""

from html import escape
import re
from urllib.parse import urlsplit

IMAGE = re.compile(r"!\[([^\]]+)\]\(images/([a-z0-9-]+\.[a-z0-9]+)\)")
LINK = re.compile(r"\[([^\]]+)\]\(([^\s()]+)\)")
INLINE = re.compile(
    r"`([^`]+)`|\*\*([^*]+)\*\*|\*([^*]+)\*|\[\^([\w-]+)\]|"
    + LINK.pattern
)
LIST = re.compile(r"^(?:([0-9]+)\.|-) (.+)$")
HEADING = re.compile(r"^(#{2,3}) (.+)$")
FOOTNOTE = re.compile(r"^\[\^([\w-]+)\]: (.+)$")
TABLE_RULE = re.compile(r":?-{3,}:?")


def render(markdown, images):
    headings, used_images, references, definitions = [], set(), {}, {}
    output, paragraph = [], []

    def inline(source, allow_footnotes=True):
        parts, end = [], 0
        for match in INLINE.finditer(source):
            parts.append(escape(source[end:match.start()]))
            code, bold, emphasis, footnote, label, url = match.groups()
            if code is not None:
                parts.append(f"<code>{escape(code)}</code>")
            elif bold is not None:
                parts.append(f"<strong>{escape(bold)}</strong>")
            elif emphasis is not None:
                parts.append(f"<em>{escape(emphasis)}</em>")
            elif footnote is not None:
                if not allow_footnotes:
                    raise ValueError("脚注引用只能放在正文中")
                refs = references.setdefault(footnote, [])
                ref = f"ref-{footnote}-{len(refs) + 1}"
                refs.append(ref)
                number = list(references).index(footnote) + 1
                parts.append(f'<sup><a id="{ref}" href="#fn-{footnote}">[{number}]</a></sup>')
            else:
                parsed = urlsplit(url)
                if not (
                    url.startswith("#")
                    or (parsed.scheme in {"https", "http"} and parsed.netloc)
                ):
                    raise ValueError(f"链接须使用 HTTP(S) 或页内锚点：{url}")
                parts.append(f'<a href="{escape(url)}">{escape(label)}</a>')
            end = match.end()
        parts.append(escape(source[end:]))
        return "".join(parts)

    def flush():
        if paragraph:
            output.append(f"<p>{inline(' '.join(paragraph))}</p>")
            paragraph.clear()

    def scroll_region(content, label):
        return f'<div class="note-scroll" role="region" tabindex="0" aria-label="{label}">{content}</div>'

    def table_cells(line):
        return [cell.strip() for cell in line.strip().strip("|").split("|")]

    lines = markdown.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        i += 1
        if not line.strip():
            flush()
        elif match := HEADING.fullmatch(line):
            flush()
            level, title = len(match[1]), match[2]
            anchor = f"section-{len(headings) + 1}" if level == 2 else ""
            if anchor:
                headings.append((anchor, title))
            attributes = f' id="{anchor}" tabindex="-1"' if anchor else ""
            output.append(f'<h{level} class="editorial-title"{attributes}>{inline(title, False)}</h{level}>')
        elif match := IMAGE.fullmatch(line):
            flush()
            alt, filename = match.groups()
            width, height = images[filename]
            used_images.add(filename)
            output.append(
                f'<figure><img src="images/{filename}" alt="{escape(alt)}" '
                f'width="{width}" height="{height}" loading="lazy" decoding="async"></figure>'
            )
        elif line.lstrip().startswith("!["):
            raise ValueError("图片须独占一行，并引用当前文章的 images/ 文件")
        elif match := LIST.fullmatch(line):
            flush()
            ordered = match[1] is not None
            tag = "ol" if ordered else "ul"
            start = f' start="{int(match[1])}"' if ordered and int(match[1]) != 1 else ""
            output.append(f"<{tag}{start}>")
            while match:
                output.append(f"<li>{inline(match[2])}</li>")
                following = LIST.fullmatch(lines[i]) if i < len(lines) else None
                match = following if following and (following[1] is not None) == ordered else None
                if match:
                    i += 1
            output.append(f"</{tag}>")
        elif line.startswith("```"):
            flush()
            code = []
            while i < len(lines) and lines[i] != "```":
                code.append(lines[i])
                i += 1
            if i == len(lines):
                raise ValueError("代码块缺少结束围栏")
            i += 1
            output.append(scroll_region("<pre><code>" + escape("\n".join(code)) + "</code></pre>", "代码块"))
        elif (
            line.startswith("|") and i < len(lines) and lines[i].startswith("|")
            and all(TABLE_RULE.fullmatch(cell) for cell in table_cells(lines[i]))
        ):
            flush()
            columns = table_cells(line)
            if len(table_cells(lines[i])) != len(columns):
                raise ValueError("表格表头与分隔行的列数不一致")
            i += 1
            head = "".join(f'<th scope="col">{inline(cell)}</th>' for cell in columns)
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = table_cells(lines[i])
                if len(cells) != len(columns):
                    raise ValueError("表格的列数不一致")
                rows.append("<tr>" + "".join(f"<td>{inline(cell)}</td>" for cell in cells) + "</tr>")
                i += 1
            output.append(scroll_region(
                f"<table><thead><tr>{head}</tr></thead><tbody>{''.join(rows)}</tbody></table>", "文章表格"
            ))
        elif match := FOOTNOTE.fullmatch(line):
            flush()
            if match[1] in definitions:
                raise ValueError(f"脚注重复：{match[1]}")
            definitions[match[1]] = match[2]
        elif line.startswith("> "):
            flush()
            quote = [line[2:]]
            while i < len(lines) and lines[i].startswith("> "):
                quote.append(lines[i][2:])
                i += 1
            output.append(f"<blockquote><p>{inline(' '.join(quote))}</p></blockquote>")
        else:
            paragraph.append(line)
    flush()

    if definitions.keys() != references.keys():
        raise ValueError("每条脚注都需要定义和引用")
    if references:
        output.append('<section class="note-footnotes" aria-label="脚注"><ol>')
        for key, refs in references.items():
            backs = " ".join(
                f'<a href="#{ref}" aria-label="返回第 {index} 处引用">↩</a>'
                for index, ref in enumerate(refs, 1)
            )
            output.append(f'<li id="fn-{key}" tabindex="-1">{inline(definitions[key], False)} {backs}</li>')
        output.append("</ol></section>")

    return "\n".join(output), headings, used_images
