"""Make the downloadable EPUB of the whole story.

Run after build/build.py, which writes the chapter markdown this reads
directly from content/story.md (no other build artifact is needed):

    python build/make_epub.py

Pure Python (the 'markdown' package only, same as build.py) — no pandoc
or other external binary. Writes a self-contained EPUB 3, one XHTML file
per chapter plus a Sources section, with every image embedded and every
citation link kept, matching what the Sources page lists.
"""
import re
import sys
import uuid
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build import (  # noqa: E402
    CONTENT, TITLE, SUBTITLE,
    split_chapters, strip_citations, extract_citations,
)

try:
    import markdown
except ImportError:
    raise SystemExit("Needs the 'markdown' package: pip install -r requirements.txt")

OUT = ROOT / "books" / "a-torrent-of-light.epub"
IMG_DIR = ROOT / "img"

META = {
    "title": TITLE,
    "creator": "Democracy's Library, Internet Archive",
    "publisher": "Democracy's Library, Internet Archive",
    "lang": "en",
    "description": (
        "Women in science and technology, from Mary Shelley's own era "
        "through the fields Frankenstein is still invoked about today, "
        "told from sources held in Democracy's Library, the Internet "
        "Archive and Open Library."
    ),
}

IMAGE_REF_RE = re.compile(r'!\[(.*?)\]\(\.\./img/([^)]+)\)')


def chapter_images(md_text):
    """Every ../img/<file> referenced in a chapter's markdown, in order."""
    seen = []
    for _alt, fname in IMAGE_REF_RE.findall(md_text):
        if fname not in seen:
            seen.append(fname)
    return seen


def xhtml_doc(title, body_html):
    return f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en">
<head>
<meta charset="utf-8" />
<title>{title}</title>
<link rel="stylesheet" type="text/css" href="css/epub.css" />
</head>
<body>
{body_html}
</body>
</html>
"""


EPUB_CSS = """
body { font-family: Georgia, "Times New Roman", serif; line-height: 1.5; margin: 1em; }
h1 { font-size: 1.5em; }
h2 { font-size: 1.2em; margin-top: 1.5em; }
blockquote { font-style: italic; border-left: 3px solid #14532d; padding-left: 1em; margin-left: 0; }
img { max-width: 100%; height: auto; display: block; margin: 1em auto; }
img + em { display: block; font-size: 0.85em; color: #555; margin-bottom: 1em; }
table { border-collapse: collapse; width: 100%; font-size: 0.85em; }
td, th { border: 1px solid #ccc; padding: 0.3em 0.5em; text-align: left; }
.tag { font-weight: bold; }
"""


def build_sources_section(chapters, md):
    citations = extract_citations(chapters)
    rows = "\n".join(
        f'<tr><td>Chapter {c["chapter"]}</td>'
        f'<td>{c["tag"]}</td>'
        f'<td><a href="{c["url"]}">{md.convert(c["label"]).replace("<p>", "").replace("</p>", "")}</a></td></tr>'
        for c in citations
    )
    return f"""<h1>Sources</h1>
<p>Every source cited in this book, tagged by where it is held.</p>
<table>
<thead><tr><th>Chapter</th><th>Held in</th><th>Source</th></tr></thead>
<tbody>
{rows}
</tbody>
</table>
"""


def main():
    story_md = (CONTENT / "story.md").read_text(encoding="utf-8")
    chapters = split_chapters(story_md)
    md = markdown.Markdown(extensions=["extra"], output_format="xhtml")

    used_images = set()
    chapter_files = []

    # Title page
    title_body = f"""<section epub:type="titlepage">
<h1>{TITLE}</h1>
<p><em>{SUBTITLE}</em></p>
<blockquote>
<p>&#8220;Life and death appeared to me ideal bounds, which I should first
break through, and pour a torrent of light into our dark world. A new
species would bless me as its creator and source.&#8221;</p>
<p>&#8212; Victor Frankenstein, Ch. 4, in Mary Shelley's <em>Frankenstein; or, The Modern Prometheus</em></p>
</blockquote>
<p>A Democracy's Library story from the Internet Archive.</p>
</section>
"""

    for ch in chapters:
        md.reset()
        html = md.convert(strip_citations(ch["md"]))
        for fname in chapter_images(ch["md"]):
            html = html.replace(f'src="../img/{fname}"', f'src="images/{fname}"')
            used_images.add(fname)
        chapter_html = f'<h1>Chapter {ch["num"]}: {ch["title"]}</h1>\n{html}'
        chapter_files.append((f'chapter-{ch["num"]}.xhtml', f'Chapter {ch["num"]}: {ch["title"]}', chapter_html))

    sources_html = build_sources_section(chapters, md)

    # Assemble the zip
    OUT.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(OUT, "w") as z:
        z.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml", """<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
<rootfiles>
<rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>
</rootfiles>
</container>
""")
        z.writestr("OEBPS/css/epub.css", EPUB_CSS)
        z.writestr("OEBPS/title.xhtml", xhtml_doc(TITLE, title_body))
        for fname, chtitle, chtml in chapter_files:
            z.writestr(f"OEBPS/{fname}", xhtml_doc(chtitle, chtml))
        z.writestr("OEBPS/sources.xhtml", xhtml_doc("Sources", sources_html))
        for fname in sorted(used_images):
            src = IMG_DIR / fname
            if src.exists():
                z.write(src, f"OEBPS/images/{fname}")

        manifest = [
            '<item id="css" href="css/epub.css" media-type="text/css"/>',
            '<item id="title" href="title.xhtml" media-type="application/xhtml+xml"/>',
        ]
        spine = ['<itemref idref="title"/>']
        nav_li = ['<li><a href="title.xhtml">Title Page</a></li>']
        for fname, chtitle, _ in chapter_files:
            item_id = fname.replace(".xhtml", "")
            manifest.append(f'<item id="{item_id}" href="{fname}" media-type="application/xhtml+xml"/>')
            spine.append(f'<itemref idref="{item_id}"/>')
            nav_li.append(f'<li><a href="{fname}">{chtitle}</a></li>')
        manifest.append('<item id="sources" href="sources.xhtml" media-type="application/xhtml+xml"/>')
        spine.append('<itemref idref="sources"/>')
        nav_li.append('<li><a href="sources.xhtml">Sources</a></li>')
        for fname in sorted(used_images):
            item_id = "img-" + re.sub(r"[^a-zA-Z0-9]", "-", fname)
            media = "image/jpeg" if fname.lower().endswith((".jpg", ".jpeg")) else "image/png"
            manifest.append(f'<item id="{item_id}" href="images/{fname}" media-type="{media}"/>')
        manifest.append('<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>')

        nav_xhtml = f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops">
<head><meta charset="utf-8" /><title>Contents</title></head>
<body>
<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>
{"".join(nav_li)}
</ol></nav>
</body>
</html>
"""
        z.writestr("OEBPS/nav.xhtml", nav_xhtml)

        book_id = f"urn:uuid:{uuid.uuid5(uuid.NAMESPACE_URL, 'https://robin-ia.github.io/explorer-science-and-frankenstein/')}"
        now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        content_opf = f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" unique-identifier="book-id" version="3.0">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="book-id">{book_id}</dc:identifier>
<dc:title>{META["title"]}</dc:title>
<dc:creator>{META["creator"]}</dc:creator>
<dc:publisher>{META["publisher"]}</dc:publisher>
<dc:language>{META["lang"]}</dc:language>
<dc:description>{META["description"]}</dc:description>
<meta property="dcterms:modified">{now}</meta>
</metadata>
<manifest>
{"".join(manifest)}
</manifest>
<spine>
{"".join(spine)}
</spine>
</package>
"""
        z.writestr("OEBPS/content.opf", content_opf)

    print("wrote", OUT.name, round(OUT.stat().st_size / 1e6, 1), "MB")


if __name__ == "__main__":
    main()
