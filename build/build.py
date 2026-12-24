#!/usr/bin/env python3
"""Build index.html and chapter-N.html from content/story.md."""
import re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

try:
    import markdown
except ImportError:
    raise SystemExit("Needs the 'markdown' package: pip install -r requirements.txt")

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
OUT = ROOT

TITLE = "A Torrent of Light"
SUBTITLE = "Women in Science and the Question Frankenstein Still Asks"

CHAPTER_NAV_TITLES = {
    1: "Marginal",
    2: "Principle of Life",
    3: "Doesn't Age",
    4: "Unchecked Creation",
}


def nav_html(chapters, active):
    def link(href, label, key):
        current = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{current}>{label}</a>'

    links = [link("index.html", "Home", "home")]
    for ch in chapters:
        short = CHAPTER_NAV_TITLES.get(ch["num"], ch["title"])
        links.append(link(f'chapter-{ch["num"]}.html', f'{ch["num"]}: {short}', f'chapter-{ch["num"]}'))
    links.append(link("sources.html", "Sources", "sources"))
    links.append(link("about.html", "About", "about"))
    links.append(link("read.html", "Book Download", "read"))
    return "<nav>\n  " + "\n  ".join(links) + "\n</nav>"

TAG_NAMES = {
    "DL": "Democracy's Library",
    "WB": "Wayback Machine",
    "IA": "Internet Archive",
    "OL": "Open Library",
    "ETD": "Theses & Dissertations (Internet Archive)",
    "EXT": "Held elsewhere",
}

def banner(nav):
    return f"""
<header>
  <p class="org-links">
    <a href="https://archive.org/">Internet Archive</a> &middot;
    <a href="https://archive.org/details/democracys-library">Democracy's Library</a>
  </p>
  <div class="title-block">
    <h1>{TITLE}</h1>
    <p class="subtitle">{SUBTITLE}</p>
  </div>
  {nav}
</header>
"""


DESCRIPTION = (
    "Women in science and technology, from Mary Shelley's own era through "
    "the fields Frankenstein is still invoked about today, told from "
    "sources held in Democracy's Library, the Internet Archive and Open "
    "Library."
)

LAST_UPDATED = ""  # set once per build, in main()

FOOTER = """
<footer>
<p class="logos">
  <a class="logo-ia" href="https://archive.org/"><span class="logo-ia-badge"><img src="img/internet-archive.png" alt="Internet Archive" width="40" height="40" /></span></a>
  <a class="logo-dl" href="https://archive.org/details/democracys-library"><img src="img/democracys-library.png" alt="Democracy's Library" width="56" height="56" /></a>
</p>
<p>An experiment of Democracy's Library at the Internet Archive — not an
official publication of any government, university or institution whose
material it discusses.</p>
<p>Sourced from the <a href="https://archive.org/">Internet Archive</a>,
part of <a href="https://archive.org/details/democracys-library">Democracy's
Library</a>.</p>
<p>Feedback? <a href="mailto:info@archive.org?subject=Democracy%27s%20Library%20Explorer">Email us</a></p>
<p><a href="about.html">About</a></p>
<p>{LAST_UPDATED}</p>
<!-- explorer-checks:note -->
<p class="explorer-checks-note" style="font-size:clamp(0.8333rem, 0.875em, 1rem);margin:1em 0 0">
  Meets WCAG 2.2 Level AA accessibility (and WCAG 2.1 AA and 2.0 AA), checked
  <time datetime="2026-12-24">December 24, 2026</time> by automated tests and manual review.
</p>
<!-- /explorer-checks:note -->
</footer>
"""


def page(title, body, nav):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="description" content="{DESCRIPTION}" />
<title>{title} — {TITLE}</title>
<link rel="stylesheet" href="style.css" />
</head>
<body>
{banner(nav)}
<main>
{body}
</main>
{FOOTER.replace("{LAST_UPDATED}", LAST_UPDATED)}
</body>
</html>
"""


def split_chapters(md_text):
    """Split story.md on top-level '# Chapter N: Title' headers."""
    parts = re.split(r"^# (Chapter \d+: .+)$", md_text, flags=re.M)
    chapters = []
    # parts[0] is anything before the first header (should be empty)
    for i in range(1, len(parts), 2):
        heading = parts[i]
        body_md = parts[i + 1].strip()
        num_match = re.match(r"Chapter (\d+): (.+)", heading)
        num, title = num_match.group(1), num_match.group(2)
        chapters.append({"num": int(num), "title": title, "md": body_md})
    return chapters


def fix_image_paths(html, depth):
    """Chapter pages live at the root, same depth as img/, so ../img/ -> img/."""
    return html.replace('src="../img/', 'src="img/')


def extract_citations(chapters):
    """Pull every tagged citation link, e.g. [IA: Title](url), out of each chapter."""
    pattern = re.compile(r"\[(" + "|".join(TAG_NAMES) + r"):?\s*([^\]]*)\]\(([^)]+)\)")
    citations = []
    for ch in chapters:
        for m in pattern.finditer(ch["md"]):
            tag, label, url = m.group(1), m.group(2).strip(), m.group(3)
            citations.append({"chapter": ch["num"], "tag": tag, "label": label or url, "url": url})
    return citations


IMAGE_CAPTION_RE = re.compile(
    r"!\[(.*?)\]\(\.\./img/[^)]+\)\n\*(.*?)\*", re.S
)
COMMONS_LINK_RE = re.compile(r"\[Wikimedia Commons\]\(([^)]+)\)")


def extract_image_credits(chapters):
    """Pull every image caption crediting Wikimedia Commons out of each chapter."""
    credits = []
    for ch in chapters:
        for alt, caption in IMAGE_CAPTION_RE.findall(ch["md"]):
            commons_match = COMMONS_LINK_RE.search(caption)
            if commons_match:
                credits.append({"chapter": ch["num"], "alt": alt, "url": commons_match.group(1)})
    return credits


EPIGRAPH_CITATION_LINE_RE = re.compile(
    r"^> \(\[(?:" + "|".join(TAG_NAMES) + r"):?[^\]]*\]\([^)]+\)\)\n?", re.M
)
INLINE_CITATION_RE = re.compile(
    r"\s*\(\[(?:" + "|".join(TAG_NAMES) + r"):?\s*[^\]]*\]\([^)]+\)\)"
)


def strip_citations(md_text):
    """Remove inline [TAG: ...](url) citations from rendered prose; every
    citation is still tracked and listed on the Sources page."""
    text = EPIGRAPH_CITATION_LINE_RE.sub("", md_text)
    text = INLINE_CITATION_RE.sub("", text)
    return text


def build_sources_page(chapters, md):
    citations = extract_citations(chapters)
    counts = {tag: 0 for tag in TAG_NAMES}
    for c in citations:
        counts[c["tag"]] += 1

    legend_items = "\n".join(
        f'<li><span class="tag tag-{tag.lower()}">{tag}</span> {name} '
        f'<span class="n">({counts[tag]})</span></li>'
        for tag, name in TAG_NAMES.items()
    )
    legend = f"""
<fieldset class="legend">
<legend>Held in</legend>
<ul class="legend-list">
{legend_items}
</ul>
</fieldset>
"""

    rows = "\n".join(
        f'<tr><td>Chapter {c["chapter"]}</td>'
        f'<td><span class="tag tag-{c["tag"].lower()}">{c["tag"]}</span></td>'
        f'<td><a href="{c["url"]}">{md.convert(c["label"]).replace("<p>", "").replace("</p>", "")}</a></td></tr>'
        for c in citations
    )

    image_credits = extract_image_credits(chapters)
    image_rows = "\n".join(
        f'<tr><td>Chapter {c["chapter"]}</td>'
        f'<td><a href="{c["url"]}">{c["alt"]}</a></td></tr>'
        for c in image_credits
    )

    body = f"""
<p class="lede">Sources:</p>
{legend}
<table class="sources-table">
<thead><tr><th>Chapter</th><th>Held in</th><th>Source</th></tr></thead>
<tbody>
{rows}
</tbody>
</table>
<h2>Images, via Wikimedia Commons</h2>
<p>Portraits and prints used as illustrations, not cited as evidence for any
claim in the text. Each links to its file page on Commons, where the
license and original source are recorded.</p>
<table class="sources-table">
<thead><tr><th>Chapter</th><th>Image</th></tr></thead>
<tbody>
{image_rows}
</tbody>
</table>
<h2>Consulted, not cited</h2>
<p>Wikipedia was used for orientation and fact-checking during research, as
general background rather than as a source for any specific claim — see
the <a href="about.html">About page</a> for how it was used.</p>
"""
    return body


def main():
    global LAST_UPDATED
    now = datetime.now(ZoneInfo("America/Los_Angeles"))
    offset = now.strftime("%z")
    offset = offset[:3] + ":" + offset[3:]
    LAST_UPDATED = (
        f'Last updated <time datetime="{now.strftime("%Y-%m-%dT%H:%M")}{offset}">'
        f'{now.strftime("%B %-d, %Y, %-I:%M %p %Z")}</time>'
    )

    story_md = (CONTENT / "story.md").read_text(encoding="utf-8")
    chapters = split_chapters(story_md)

    md = markdown.Markdown(extensions=["extra"])

    # Chapter pages
    for ch in chapters:
        md.reset()
        html = md.convert(strip_citations(ch["md"]))
        html = fix_image_paths(html, depth=0)
        nav_links = []
        if ch["num"] > 1:
            nav_links.append(f'<a href="chapter-{ch["num"]-1}.html">&larr; Previous</a>')
        if any(c["num"] == ch["num"] + 1 for c in chapters):
            nav_links.append(f'<a href="chapter-{ch["num"]+1}.html">Next &rarr;</a>')
        body = f'<h2>Chapter {ch["num"]}: {ch["title"]}</h2>\n{html}\n<p class="chapter-nav">{" &middot; ".join(nav_links)}</p>'
        out_path = OUT / f"chapter-{ch['num']}.html"
        chapter_nav = nav_html(chapters, f'chapter-{ch["num"]}')
        out_path.write_text(page(f"Chapter {ch['num']}", body, chapter_nav), encoding="utf-8")
        print(f"wrote {out_path.relative_to(ROOT)}")

    # Home page: chapter list
    items = "\n".join(
        f'<li><a href="chapter-{c["num"]}.html">Chapter {c["num"]}: {c["title"]}</a></li>'
        for c in chapters
    )
    home_body = f"""
<blockquote class="epigraph">
<p>&ldquo;Life and death appeared to me ideal bounds, which I should first
break through, and pour a torrent of light into our dark world. A new
species would bless me as its creator and source.&rdquo;</p>
<p>&mdash; Victor Frankenstein, Ch. 4, in Mary Shelley's <em>Frankenstein; or, The Modern Prometheus</em></p>
</blockquote>
<p><img alt="A tinted frame from Edison Studios' 1910 Frankenstein, showing the creature taking shape in flame and smoke" src="img/edison-1910-creation.jpg" />
<em>Edison Studios, <cite>Frankenstein</cite>, 1910, dir. J. Searle Dawley — the
first screen adaptation, and the earliest surviving one. Public domain (never
copyright-renewed), from
<a href="https://archive.org/details/frankestein-1910-j.-searle-dawley_202103">the Internet Archive</a>.</em></p>
<p class="lede">Women in science and technology: an exploration of two centuries
of experimentation and discovery, against the one question Mary Shelley's
<em>Frankenstein</em> asks throughout — who answers for unchecked
creation?</p>
<ol class="chapter-list">
{items}
</ol>
"""
    (OUT / "index.html").write_text(page("Home", home_body, nav_html(chapters, "home")), encoding="utf-8")
    print("wrote index.html")

    # Sources page: legend + every tagged citation
    sources_body = build_sources_page(chapters, md)
    (OUT / "sources.html").write_text(
        page("Sources", sources_body, nav_html(chapters, "sources")), encoding="utf-8"
    )
    print("wrote sources.html")

    # About page (static for now)
    about_md = (CONTENT / "about.md").read_text(encoding="utf-8")
    md.reset()
    about_html = md.convert(about_md)
    (OUT / "about.html").write_text(page("About", about_html, nav_html(chapters, "about")), encoding="utf-8")
    print("wrote about.html")

    # Book download page
    read_body = """
<p class="lede">All four chapters as one ebook, with images and citations,
to download as an EPUB or a PDF.</p>
<p class="read-actions">
  <a class="read-btn" href="books/a-torrent-of-light.epub" download>Download the EPUB</a>
  <a class="read-btn" href="books/a-torrent-of-light.pdf" download>Download the PDF</a>
</p>
"""
    (OUT / "read.html").write_text(page("Book Download", read_body, nav_html(chapters, "read")), encoding="utf-8")
    print("wrote read.html")

    # Print/ebook edition: every chapter on one page, citations visible only
    # in its own Sources section at the end, matching the website.
    print_sections = []
    for ch in chapters:
        md.reset()
        html = md.convert(strip_citations(ch["md"]))
        html = fix_image_paths(html, depth=0)
        print_sections.append(
            f'<section class="print-chapter" id="chapter-{ch["num"]}">\n'
            f'<h1>Chapter {ch["num"]}: {ch["title"]}</h1>\n{html}\n</section>'
        )
    toc_items = "\n".join(
        f'<li><a href="#chapter-{c["num"]}">Chapter {c["num"]}: {c["title"]}</a></li>' for c in chapters
    )
    print_title = f"""
<section class="print-title">
<h1>{TITLE}</h1>
<p class="print-lede">{SUBTITLE}</p>
<blockquote class="epigraph">
<p>&ldquo;Life and death appeared to me ideal bounds, which I should first
break through, and pour a torrent of light into our dark world. A new
species would bless me as its creator and source.&rdquo;</p>
<p>&mdash; Victor Frankenstein, Ch. 4, in Mary Shelley's <em>Frankenstein; or, The Modern Prometheus</em></p>
</blockquote>
<p>A Democracy's Library story from the Internet Archive.</p>
<nav class="print-toc"><ol>
{toc_items}
<li><a href="#print-sources">Sources</a></li>
</ol></nav>
</section>
"""
    print_sources = f'<section class="print-chapter" id="print-sources">\n<h1>Sources</h1>\n{sources_body}\n</section>'
    story_print_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{TITLE} — Print Edition</title>
<link rel="stylesheet" href="style.css" />
<link rel="stylesheet" href="print.css" />
</head>
<body class="print-book">
{print_title}
{"".join(print_sections)}
{print_sources}
</body>
</html>
"""
    (OUT / "story-print.html").write_text(story_print_html, encoding="utf-8")
    print("wrote story-print.html")


if __name__ == "__main__":
    main()
