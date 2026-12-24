**A Torrent of Light** tells the stories of women in science and
technology, from Mary Shelley's own era through the fields *Frankenstein*
is still invoked about today, told from sources held in Democracy's
Library, the Internet Archive and Open Library, with every source labeled
by where it is held.

An experiment of Democracy's Library at the Internet Archive — not an
official publication of any government, university or institution whose
material it discusses.

**Dates covered:** 1787 (Caroline Herschel's comet paper) through 2024,
the most recent scholarship cited. **Topics covered:** women's own
scientific and technical work in the fields *Frankenstein* represents —
chemistry, astronomy, DNA structure, genetics, gene editing, and AI
fairness — not a general history of women in STEM.

Primary and near-primary sources matter here because the usual account of
several of these fields credits only the men in the room: the record this
project draws on is often the only place a woman's own contribution is
read in her own words, rather than a secondary summary of it.

**On Wikipedia:** it was consulted throughout research — for dates,
spellings, and a first orientation to each woman's life and work — but it
is not cited as a source for any claim in the text, and does not appear in
the [Sources](sources.html) roster of held citations. Where a fact traced
back to Wikipedia mattered to the story, it was verified against a
primary or archival source instead, and that source is what is cited.

## Where it comes from

This explorer grew out of a question raised while researching a sibling
project, *frankenstein-explorer-dev*: whether the women present in Mary
Shelley's own scientific moment, and the women working today in the
fields the novel is invoked about, belonged in that project's three
chapters or earned an explorer of their own. The decision was to give
them their own.

## How it is built

- `content/story.md` is the source of truth for the chapters; `content/roster.md`
  records which women were included, which were dropped, and why.
- `build/build.py`, written in Python 3 with the `markdown` package, reads
  `content/` and writes `index.html`, `chapter-N.html`, `sources.html` and
  `about.html` (`pip install -r requirements.txt`).
- Images are public-domain or Creative-Commons-licensed photographs and
  portraits from Wikimedia Commons, credited in their own captions.
- `build/make_epub.py` and `build/make_pdf.py` build the downloadable
  EPUB and PDF editions on the [Book Download](read.html) page from the
  same chapters, with every citation moved to a Sources section at the
  end, matching the site.
- **What is left out, so far:** a timeline, a glossary and search — all
  present in the Savannah River explorer this one is modeled on. Further
  theses and dissertations are still being worked through.

## Credits

Developed by Robin Fay, Democracy's Library, Internet Archive, with
[Claude Code](https://claude.com/claude-code).

Sourced from the [Internet Archive](https://archive.org/) and
[Democracy's Library](https://archive.org/details/democracys-library).

Feedback? [Email us](mailto:info@archive.org?subject=Democracy%27s%20Library%20Explorer).
