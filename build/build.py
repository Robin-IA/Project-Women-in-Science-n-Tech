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
SUBTITLE = "Women Who Shaped Science"
ORG_TAGLINE = "A Democracy's Library story from the Internet Archive"

TOPBAR_NAV = [
    ("index.html", "Story", "story"),
    ("timeline.html", "Timeline", "timeline"),
    ("media.html", "In the Media", "media"),
    ("read.html", "Ebook Download", "read"),
]


def nav_html(active):
    def link(href, label, key):
        current = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{current}>{label}</a>'

    links = [link(href, label, key) for href, label, key in TOPBAR_NAV]
    return '<nav class="tabs">\n  ' + "\n  ".join(links) + "\n</nav>"


CHAPTER_INFO = []  # [(num, title), ...], set once in main()


def chapter_rail_html(active):
    """active: 0 for the Story/home page, a chapter number, or None elsewhere."""
    def link(href, label, key):
        current = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{current}>{label}</a>'

    story_link = link("index.html", "Story", 0)
    chapter_items = "\n    ".join(
        f'<li>{link(f"chapter-{n}.html", f"Chapter {n}: {title}", n)}</li>'
        for n, title in CHAPTER_INFO
    )
    return (
        '<nav class="chapter-rail" aria-label="Chapters">\n'
        "  <p>In this story</p>\n"
        f"  {story_link}\n"
        f"  <ul>\n    {chapter_items}\n  </ul>\n"
        "</nav>"
    )

TAG_NAMES = {
    "DL": "Democracy's Library",
    "WB": "Wayback Machine",
    "IA": "Internet Archive",
    "OL": "Open Library",
    "ETD": "Theses & Dissertations (Internet Archive)",
    "EXT": "Held elsewhere",
}

def banner(nav, rail):
    return f"""
<header class="topbar">
  <div class="topbar-row">
    <p class="topbar-title">{TITLE}: {SUBTITLE}</p>
    <p class="topbar-logos">
      <a class="logo-ia" href="https://archive.org/"><span class="logo-ia-badge"><img src="img/internet-archive.png" alt="Internet Archive" width="32" height="32" /></span></a>
      <a class="logo-dl" href="https://archive.org/details/democracys-library"><img src="img/democracys-library.png" alt="Democracy's Library" width="32" height="32" /></a>
    </p>
  </div>
</header>
<div class="tabstrip">
  {nav}
</div>
{rail}
<div class="hero">
  <p class="hero-tagline">{ORG_TAGLINE}</p>
</div>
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
<p>An experiment of Democracy's Library at the Internet Archive — not an
official publication of any government, university or institution whose
material it discusses. Sourced from the <a href="https://archive.org/">Internet Archive</a>,
part of <a href="https://archive.org/details/democracys-library">Democracy's
Library</a>.</p>
<p>Feedback? <a href="mailto:info@archive.org?subject=Democracy%27s%20Library%20Explorer">Email us</a></p>
<p><a href="about.html">About</a> &middot; <a href="sources.html">Sources</a></p>
<!-- explorer-checks:note -->
<p class="explorer-checks-note" style="font-size:clamp(0.8333rem, 0.875em, 1rem);margin:0.4rem 0 0">
  Meets WCAG 2.2 Level AA accessibility (and WCAG 2.1 AA and 2.0 AA), checked
  <time datetime="2026-12-24">December 24, 2026</time> by automated tests and manual review.
</p>
<!-- /explorer-checks:note -->
<p>{LAST_UPDATED}</p>
</footer>
"""


def page(title, body, nav, rail=None):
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
{banner(nav, rail if rail is not None else chapter_rail_html(None))}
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
FIGURE_CAPTION_RE = re.compile(
    r'<figure class="story-portrait"[^>]*>\s*<img src="\.\./img/[^"]+" alt="(.*?)">'
    r".*?<figcaption[^>]*>(.*?)</figcaption>",
    re.S,
)
COMMONS_LINK_RE = re.compile(r"\[Wikimedia Commons\]\(((?:[^()]|\([^()]*\))*)\)")


def extract_image_credits(chapters):
    """Pull every image caption crediting Wikimedia Commons out of each chapter,
    whether written as inline markdown or as a <figure>/<figcaption> block."""
    credits = []
    for ch in chapters:
        matches = [(m.start(), m.group(1), m.group(2)) for m in IMAGE_CAPTION_RE.finditer(ch["md"])]
        matches += [(m.start(), m.group(1), m.group(2)) for m in FIGURE_CAPTION_RE.finditer(ch["md"])]
        for _, alt, caption in sorted(matches, key=lambda m: m[0]):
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


PORTRAIT_GRID = [
    ("img/jane-marcet.jpg", "An 1832 printing of Jane Marcet's engraved portrait", "Jane Marcet", ""),
    ("img/caroline-herschel.jpg", "An 1829 oil portrait of Caroline Herschel", "Caroline Herschel", "crop-herschel"),
    ("img/mary-somerville.jpg", "An 1844 portrait of Mary Somerville", "Mary Somerville", ""),
    ("img/rosalind-franklin.jpg", "A photograph of Rosalind Franklin", "Rosalind Franklin", ""),
    ("img/barbara-mcclintock.jpg", "A 1947 photograph of Barbara McClintock in her laboratory", "Barbara McClintock", ""),
    ("img/charpentier.jpg", "Emmanuelle Charpentier, co-discoverer of CRISPR-Cas9 gene editing", "Emmanuelle Charpentier", "crop-charpentier"),
    ("img/doudna.jpg", "Jennifer Doudna, co-discoverer of CRISPR-Cas9 gene editing", "Jennifer Doudna", "crop-doudna"),
    ("img/joy-buolamwini.jpg", "Joy Buolamwini speaking at Wikimania 2018", "Joy Buolamwini", "crop-buolamwini"),
    ("img/timnit-gebru.jpg", "Timnit Gebru speaking at TechCrunch Disrupt San Francisco, 2018", "Timnit Gebru", "crop-gebru"),
]

# One slide per chapter; chapter 3 embeds the portrait grid itself rather
# than a single image.
CHAPTER_SLIDE_IMAGES = {
    1: ("img/barbara-mcclintock.jpg", "A 1947 photograph of Barbara McClintock in her laboratory", "A scientist at her bench"),
    2: ("img/edison-1910-creation.jpg", "A tinted frame from Edison Studios' 1910 Frankenstein, showing the creature taking shape in flame and smoke", "The moment of creation, as the first screen Frankenstein imagined it in 1910"),
    4: ("img/joy-buolamwini.jpg", "Joy Buolamwini speaking at Wikimania 2018", "Joy Buolamwini, whose research exposed what unchecked AI gets wrong"),
}

SLIDESHOW_CREDITS = [
    ("Barbara McClintock", "Smithsonian Institution/Science Service, restored by Adam Cuerden, public domain", "https://commons.wikimedia.org/wiki/File:Barbara_McClintock_(1902-1992)_shown_in_her_laboratory_in_1947.jpg"),
    ("Edison creation scene, 1910", "public domain (never copyright-renewed)", "https://archive.org/details/frankestein-1910-j.-searle-dawley_202103"),
    ("Emmanuelle Charpentier", "Bianca Fioretti, Hallbauer &amp; Fioretti, CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Emmanuelle_Charpentier.jpg"),
    ("Jennifer Doudna", "Duncan Hull / The Royal Society, CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Professor_Jennifer_Doudna_ForMemRS_(cropped).jpg"),
    ("Joy Buolamwini", "Niccol\u00f2 Caranti, CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Joy_Buolamwini_-_Wikimania_2018_01.jpg"),
    ("Jane Marcet", "Edgar Fahs Smith Collection, University of Pennsylvania, public domain", "https://commons.wikimedia.org/wiki/File:Marcet_Jane.jpg"),
    ("Caroline Herschel", "public domain", "https://commons.wikimedia.org/wiki/File:1829_Melchior_Gommar_Tieleman,_%C3%96lgem%C3%A4lde_Caroline_Herschel_Hannover.tif"),
    ("Mary Somerville", "public domain", "https://commons.wikimedia.org/wiki/File:Mary_Somerville_1844_portrait.jpg"),
    ("Rosalind Franklin", "CSHL, CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Rosalind-franklin-in-paris.jpg"),
    ("Timnit Gebru", "TechCrunch, CC BY 2.0", "https://commons.wikimedia.org/wiki/File:Timnit_Gebru_crop.jpg"),
]


def build_portrait_grid():
    figs = "\n".join(
        f'<figure class="{crop}"><img alt="{alt}" src="{src}" /><figcaption>{name}</figcaption></figure>'
        for src, alt, name, crop in PORTRAIT_GRID
    )
    return f'<div class="portrait-grid">\n{figs}\n</div>'


def build_home_slideshow(chapters):
    """A no-JS, CSS-scroll-snap carousel: one slide per chapter, each linking
    to it. Chapter 3's slide is the grid of featured women. Every slide
    stays reachable and operable by keyboard/Tab alone, nothing
    auto-advances, and each slide announces its own position."""
    total = len(chapters)

    def nav(n):
        prev_n = total if n == 1 else n - 1
        next_n = 1 if n == total else n + 1
        return (
            f'<p class="slide-nav"><span class="slide-position">{n} of {total}</span>'
            f' &middot; <a href="#slide-{prev_n}">&larr; Previous slide</a>'
            f' &middot; <a href="#slide-{next_n}">Next slide &rarr;</a></p>'
        )

    slides = []
    for i, ch in enumerate(chapters):
        n = i + 1
        label = f"{n} of {total}: Chapter {ch['num']}"
        if ch["num"] == 3:
            media = build_portrait_grid()
        else:
            src, alt, caption = CHAPTER_SLIDE_IMAGES[ch["num"]]
            media = f'<div class="slide-media"><img alt="{alt}" src="{src}" /></div>\n<p class="slide-caption-media">{caption}</p>'
        slides.append(f"""<div class="slide" id="slide-{n}" tabindex="-1" role="group" aria-roledescription="slide" aria-label="{label}">
{media}
<div class="slide-body">
<p class="slide-caption"><a href="chapter-{ch['num']}.html">Chapter {ch['num']}: {ch['title']}</a></p>
{nav(n)}
</div>
</div>""")

    slideshow = f"""
<section class="slideshow" aria-label="One image per chapter, in pictures" aria-roledescription="carousel">
<div class="slideshow-track">
{chr(10).join(slides)}
</div>
</section>
"""
    return slideshow


def build_image_list():
    legend_items = "\n".join(
        f'<li>{name}: <a href="{url}">{credit}</a></li>' for name, credit, url in SLIDESHOW_CREDITS
    )
    return f"""
<h2>Images List</h2>
<p>Images used in the home page slideshow.</p>
<ul class="legend-list legend-row">
{legend_items}
</ul>
"""


def main():
    global LAST_UPDATED, CHAPTER_INFO
    now = datetime.now(ZoneInfo("America/Los_Angeles"))
    offset = now.strftime("%z")
    offset = offset[:3] + ":" + offset[3:]
    LAST_UPDATED = (
        f'Last updated <time datetime="{now.strftime("%Y-%m-%dT%H:%M")}{offset}">'
        f'{now.strftime("%B %-d, %Y, %-I:%M %p %Z")}</time>'
    )

    story_md = (CONTENT / "story.md").read_text(encoding="utf-8")
    chapters = split_chapters(story_md)
    CHAPTER_INFO = [(c["num"], c["title"]) for c in chapters]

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
        chapter_nav = nav_html(None)
        out_path.write_text(
            page(f"Chapter {ch['num']}", body, chapter_nav, chapter_rail_html(ch["num"])),
            encoding="utf-8",
        )
        print(f"wrote {out_path.relative_to(ROOT)}")

    # Home page: chapter list
    items = "\n".join(
        f'<li><a href="chapter-{c["num"]}.html">Chapter {c["num"]}: {c["title"]}</a></li>'
        for c in chapters
    )
    slideshow = build_home_slideshow(chapters)
    home_body = f"""
<figure class="story-portrait epigraph-cover">
<img src="img/frankenstein-1818-titlepage.jpg" alt="Title page of the 1818 first edition of Frankenstein">
<figcaption>Title page, 1818 first edition. Public domain, via <a href="https://commons.wikimedia.org/wiki/File:Frankenstein_1818_edition_title_page.jpg">Wikimedia Commons</a>.</figcaption>
</figure>
<blockquote class="epigraph">
<p>&ldquo;Life and death appeared to me ideal bounds, which I should first
break through, and pour a torrent of light into our dark world. A new
species would bless me as its creator and source.&rdquo;</p>
<p>&mdash; Victor Frankenstein, Ch. 4, in Mary Shelley's <em>Frankenstein; or, The Modern Prometheus</em></p>
</blockquote>
<p class="lede">Women in science and technology: an exploration of two centuries
of experimentation and discovery, against one of the questions that Mary
Shelley's <em>Frankenstein</em> asks throughout — who answers for
unchecked creation?</p>
{slideshow}
<ol class="chapter-list">
{items}
</ol>
"""
    (OUT / "index.html").write_text(
        page("Home", home_body, nav_html("story"), chapter_rail_html(0)), encoding="utf-8"
    )
    print("wrote index.html")

    # Sources page: legend + every tagged citation
    sources_body = build_sources_page(chapters, md)
    (OUT / "sources.html").write_text(
        page("Sources", sources_body, nav_html(None)), encoding="utf-8"
    )
    print("wrote sources.html")

    # About page (static for now), plus the slideshow's image credits
    about_md = (CONTENT / "about.md").read_text(encoding="utf-8")
    md.reset()
    about_html = md.convert(about_md) + build_image_list()
    (OUT / "about.html").write_text(page("About", about_html, nav_html(None)), encoding="utf-8")
    print("wrote about.html")

    # Coming-soon stub pages for the new nav items
    for slug, nav_key, label in (("timeline", "timeline", "Timeline"), ("media", "media", "In the Media")):
        stub_body = f"""
<p class="lede">{label} is coming soon.</p>
<p>This project is still being built out. In the meantime, start with the
<a href="index.html">story</a>.</p>
"""
        (OUT / f"{slug}.html").write_text(page(label, stub_body, nav_html(nav_key)), encoding="utf-8")
        print(f"wrote {slug}.html")

    # Book download page
    read_body = """
<p class="lede">All four chapters as one ebook, with images and citations,
to download as an EPUB or a PDF.</p>
<p class="read-actions">
  <a class="read-btn" href="books/a-torrent-of-light.epub" download>Download the EPUB</a>
  <a class="read-btn" href="books/a-torrent-of-light.pdf" download>Download the PDF</a>
</p>
"""
    (OUT / "read.html").write_text(page("Book Download", read_body, nav_html("read")), encoding="utf-8")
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
