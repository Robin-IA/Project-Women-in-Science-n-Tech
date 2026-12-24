#!/usr/bin/env python3
"""Build index.html and chapter-N.html from content/story.md."""
import re
from pathlib import Path

try:
    import markdown
except ImportError:
    raise SystemExit("Needs the 'markdown' package: pip install -r requirements.txt")

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
OUT = ROOT

TITLE = "A Torrent of Light"
SUBTITLE = "Women in Science and the Question Frankenstein Still Asks"

NAV = """
<nav>
  <a href="index.html">Home</a>
  <a href="about.html">About</a>
</nav>
"""

BANNER = f"""
<header>
  <p class="org-links">
    <a href="https://archive.org/">Internet Archive</a> &middot;
    <a href="https://archive.org/details/democracys-library">Democracy's Library</a>
  </p>
  <div class="title-block">
    <h1>{TITLE}</h1>
    <p class="subtitle">{SUBTITLE}</p>
  </div>
  {NAV}
</header>
"""


def page(title, body, active=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{title} — {TITLE}</title>
<link rel="stylesheet" href="style.css" />
</head>
<body>
{BANNER}
<main>
{body}
</main>
<footer>
<p>A Democracy's Library story from the Internet Archive. Developed by Robin Fay, Democracy's Library, with <a href="https://claude.com/claude-code">Claude Code</a>.</p>
</footer>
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


def main():
    story_md = (CONTENT / "story.md").read_text(encoding="utf-8")
    chapters = split_chapters(story_md)

    md = markdown.Markdown(extensions=["extra"])

    # Chapter pages
    for ch in chapters:
        md.reset()
        html = md.convert(ch["md"])
        html = fix_image_paths(html, depth=0)
        nav_links = []
        if ch["num"] > 1:
            nav_links.append(f'<a href="chapter-{ch["num"]-1}.html">&larr; Previous</a>')
        if any(c["num"] == ch["num"] + 1 for c in chapters):
            nav_links.append(f'<a href="chapter-{ch["num"]+1}.html">Next &rarr;</a>')
        body = f'<h2>Chapter {ch["num"]}: {ch["title"]}</h2>\n{html}\n<p class="chapter-nav">{" &middot; ".join(nav_links)}</p>'
        out_path = OUT / f"chapter-{ch['num']}.html"
        out_path.write_text(page(f"Chapter {ch['num']}", body), encoding="utf-8")
        print(f"wrote {out_path.relative_to(ROOT)}")

    # Home page: chapter list
    items = "\n".join(
        f'<li><a href="chapter-{c["num"]}.html">Chapter {c["num"]}: {c["title"]}</a></li>'
        for c in chapters
    )
    home_body = f"""
<p class="lede">Women in science and technology, read against the two
centuries of the one question Mary Shelley's <em>Frankenstein</em> keeps
being used to ask: who answers for an unchecked creation?</p>
<ol class="chapter-list">
{items}
</ol>
<p><a href="https://github.com/Robin-IA/Project-Women-in-Science-n-Tech/issues/8">The full story outline</a>
is still being settled — this site currently builds the two chapters that
are sourced and written.</p>
"""
    (OUT / "index.html").write_text(page("Home", home_body), encoding="utf-8")
    print("wrote index.html")

    # About page (static for now)
    about_md = (CONTENT / "about.md").read_text(encoding="utf-8")
    md.reset()
    about_html = md.convert(about_md)
    (OUT / "about.html").write_text(page("About", about_html), encoding="utf-8")
    print("wrote about.html")


if __name__ == "__main__":
    main()
