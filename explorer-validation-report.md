# Explorer validation report

| | |
|---|---|
| Explorer | A Torrent of Light |
| Live URL | https://robin-ia.github.io/explorer-science-and-frankenstein/ |
| Repository | https://github.com/Robin-IA/explorer-science-and-frankenstein |
| Commit | `b2225a652a` on `chapter3-copyedits-issue-41` |
| Date | 2026-12-24 |
| Checker versions | explorer-checks skill 2026.11.14.1 (accessibility/security/validity) |
| Pages checked | index.html, chapter-1.html, chapter-2.html, chapter-3.html, chapter-4.html, about.html, sources.html, timeline.html, media.html, read.html, story-print.html |

## Summary

| Category | Must-fix | Filed as issues |
|---|---:|---:|
| Accessibility | 0 | — |
| Security | 0 | — |
| Code validity | 0 | — |
| Best practices: missing element | not checked this run | — |

All three checked categories pass as of this commit. One regression was introduced and fixed within this same run; see Findings below.

## Findings

| What | Category | Where | Status |
|---|---|---|---|
| Converting 8 portrait images to `<figure>`/`<figcaption>` blocks (for #50) broke `extract_image_credits()`'s regex, emptying the "Images, via Wikimedia Commons" table (`axe:th-has-data-cells`, WCAG 1.3.1) | Accessibility (WCAG 1.3.1) | `build/build.py` (`extract_image_credits`), `sources.html`, `story-print.html` | Fixed on this branch: added `FIGURE_CAPTION_RE`, merged with the existing inline-markdown pattern in document order |
| `COMMONS_LINK_RE` truncated any Commons URL with a parenthesised disambiguator (McClintock's and Doudna's filenames both have one) | Accessibility / correctness (broken link, pre-existing) | `build/build.py` (`COMMONS_LINK_RE`) | Fixed on this branch: widened to match one level of balanced parentheses |
| axe `color-contrast` "incomplete" on the new `.story-portrait`/`.epigraph-cover` figcaptions, across 3 pages | Accessibility (WCAG 1.4.3) | `index.html`, `chapter-3.html`, `story-print.html` | Cleared by hand-computed contrast: `#555` on `main`'s opaque `var(--paper)` = 6.72:1, well above AA. The "incomplete" trigger is axe's float-geometry overlap detection, not a real gradient/transparency, matching the reasoning already used to clear the `.portrait-grid` figcaption review in an earlier run. |

No issues were filed; all findings were fixed directly on this branch.

## What changed this run

- **Issue #50** (portraits too large): the 8 scientist portraits in the chapters are now `<figure class="story-portrait">` blocks capped at 200px wide, floated right of the surrounding prose at ≥600px width (full-width, stacked, below that), with `clear: both` added to `h2` so a heading never sits beside a float.
- **Issue #54** (header/UX copyedits): removed the decorative lightning-bolt `BRAND_ICON` and its now-unused `.brand-icon` CSS; shortened the subtitle to "Women Who Shaped Science" so the title and both logos fit on one line; added a small (90px) image of the 1818 first-edition Frankenstein title page beside the home-page epigraph, floated with the same wrap treatment, sourced from Wikimedia Commons and confirmed public domain via the Commons API before downloading.

## Looked at, not failing

**Accessibility.** Reflow checked at 375px: the float only applies at `min-width: 600px`, so narrow viewports stack each image full-width above its caption, no horizontal scroll. 200% zoom checked, no clipping. New links (the Commons title-page credit) name their destination. The already-cleared `.portrait-grid` figcaption review from the prior run is unaffected.

**Security.** The new title-page image was downloaded only after confirming its license (Public Domain Mark 1.0) via the Commons API; it is served from the explorer's own `img/`, no third-party embed, no new JavaScript, no new form fields or dependencies.

**Code validity.** `build/build.py` rebuilds all 11 pages cleanly; html5lib reports no parse errors.

## Not decided, for the owners

- The "Images, via Wikimedia Commons" table lists only the 8 Commons-sourced portraits by design — the 1831 frontispiece and the two Edison Studios 1910 film frames are intentionally excluded, since their captions don't credit Commons as the source.

## Could not check

- Nothing. All 11 pages served locally; the live site's reachability was already confirmed earlier this session.
