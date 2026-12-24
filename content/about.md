**A Torrent of Light** tells the stories of women in science and
technology, from Mary Shelley's own era through the fields *Frankenstein*
is still invoked about today, told from sources held in Democracy's
Library, the Internet Archive and Open Library, with every source labeled
by where it is held.

## Where it comes from

This explorer grew out of a question about
[`frankenstein-explorer-dev`](https://github.com/georgiawebgurl/frankenstein-explorer-dev):
whether the women present in Mary Shelley's own scientific moment, and the
women working today in the fields the novel is invoked about, belonged in
that project's three chapters or earned an explorer of their own. See
[frankenstein-explorer-dev#9](https://github.com/georgiawebgurl/frankenstein-explorer-dev/issues/9)
for that decision.

## How it is built

- `content/story.md` is the source of truth for the chapters; `content/roster.md`
  records which women were included, which were dropped, and why.
- `build/build.py` reads `content/` and writes `index.html`, `chapter-N.html`
  and `about.html`. It needs Python 3 and the `markdown` package
  (`pip install -r requirements.txt`).
- Images are public-domain or Creative-Commons-licensed photographs and
  portraits from Wikimedia Commons, credited in their own captions.
- Not yet built: a timeline, a glossary, a sources page, search, and ebook
  downloads — all present in the
  [Savannah River explorer](https://github.com/Robin-IA/savannah-river-plant-explorer-dev)
  this one is modeled on.

## Credits

Developed by Robin Fay, Democracy's Library, Internet Archive, with
[Claude Code](https://claude.com/claude-code).

Feedback? Email info@archive.org with the subject *Democracy's Library
Explorer*.
