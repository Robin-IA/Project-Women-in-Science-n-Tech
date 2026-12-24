# A Torrent of Light

**A Torrent of Light: Women in Science and the Question Frankenstein Still
Asks** — women in science and technology, told from sources held in
Democracy's Library, the Internet Archive and Open Library, with every
source labeled by where it is held.

**Explorer:** not published yet. Two chapters are written and build; the
full outline (see [issue #8](https://github.com/Robin-IA/Project-Women-in-Science-n-Tech/issues/8))
is still being settled.

## What it is

Started as a side door off [`frankenstein-explorer-dev`](https://github.com/georgiawebgurl/frankenstein-explorer-dev),
whose three chapters (the science Mary Shelley knew; page to screen; Frankenstein
at 200 and after) turned up two places where women in science are easy to
name and source, but too large a digression to fold into that project:

1. **Chapter 1, Present but Marginal** — Jane Marcet, Caroline Herschel,
   Mary Somerville: present in Shelley's own era, marginal to it, and
   documented. Built.
2. **Chapter 2, The Question Doesn't Age** — Jennifer Doudna's own 2015
   congressional testimony on heritable gene editing, Joy Buolamwini and
   Timnit Gebru on facial recognition and AI bias. Built.

Two more chapters are proposed but not yet decided or built — a 20th-century
policy-history chapter and a literary-legacy chapter on women reading and
reclaiming the novel itself. See issue #8.

**Not US-only.** Unlike `frankenstein-explorer-dev` and
`federal-pandemic-record-covid19`, this explorer has no reason to confine
itself to US sources or US women. Scope is still to be decided; see
`CLAUDE.md`.

## Where it lives

Single repository, following the `women-in-nuclear-tech-story` model
(develop and publish from one repo, `main` branch, root folder) rather than
the three-repository split `frankenstein-explorer-dev` uses — that split is
for a project with a dev/public/mirror separation already in place; this one
does not have that yet and may never need it.

## Building it

```bash
pip install -r requirements.txt
python build/build.py
```

writes `index.html`, `chapter-1.html`, `chapter-2.html` and `about.html` from
`content/story.md` and `content/about.md`. To preview it locally:

```bash
python3 -m http.server 8000
```

then open http://localhost:8000/.

### The research

Every source cited in `content/story.md` was checked live against
`archive.org/advancedsearch.php`, the `archive.org/metadata` API, the
Wikidata API and `openlibrary.org` — see `content/roster.md` for the per-name
verification notes and what was dropped.

### Images

Public-domain or Creative-Commons-licensed photographs and portraits from
Wikimedia Commons, in `img/`, credited in their own captions in
`content/story.md` and listed again on the About page.

### Not yet built

A timeline, a glossary, a sources page, search, and ebook downloads — all
present in the
[Savannah River explorer](https://github.com/Robin-IA/savannah-river-plant-explorer-dev)
this one is modeled on.

## Credits

Developed by Robin Fay, Democracy's Library, Internet Archive, with
[Claude Code](https://claude.com/claude-code).

Feedback? Email info@archive.org with the subject *Democracy's Library
Explorer*.
