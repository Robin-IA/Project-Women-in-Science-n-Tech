# Explorer design checks

**Checked December 24, 2026** for Robin-IA/explorer-science-and-frankenstein against the explorer best practices ([internetarchivecanada/Documentation-Explorer-Best-Practices](https://github.com/internetarchivecanada/Documentation-Explorer-Best-Practices)).

**Status: open items.** 1 missing. 13 to look at by eye. 0 optional to decide.

**This report covers the design elements only.** Accessibility, security and code validity are in their own report, [security-accessibility-checks.md](security-accessibility-checks.md).

## Basis

| | Item | Detail |
|---|---|---|
| look | Best-practices guide | changed since these checks were written: README.md (now 1804658, 2026-11-14); docs/explorer-elements.md (now 1804658, 2026-11-14). Read the change and update check_design.py if a requirement moved. |

## Repository

| | Item | Detail |
|---|---|---|
| pass | Repository description | Women in science and technology, read against the two centuries of the one question Mary Shelley's Frankenstein keeps being used to ask. |
| pass | Topic labels | democracys-library, explorers |
| pass | Public | public |
| pass | GitHub Pages | https://robin-ia.github.io/explorer-science-and-frankenstein/ |
| pass | Website link on the repository | https://robin-ia.github.io/explorer-science-and-frankenstein/ |
| pass | README: what it does | heading “what it is” |
| pass | README: how it was built | heading “not yet built” |
| look | README: how to use it | no section; required only for a tool |

## Requirements on the page

| | Item | Detail |
|---|---|---|
| pass | Title: <title> | Home — A Torrent of Light |
| pass | Title: visible <h1> | A Torrent of Light |
| pass | Brief description | Women in science and technology, from Mary Shelley's own era through the fields Frankenste… |
| pass | About page | about.html |
| look | About: source of materials | names internet archive, democracy's library: check it says where the items come from |
| look | About: dates covered | mentions 1787, 1818, 2024, 2026: check these are the dates the material covers |
| look | About: topics covered | if applicable: read the About page |
| look | About: when the numbers were taken | no “numbers are from <date>” found: needed if the page shows counts |
| look | About: what is left out | …ted in their own captions. What is left out, so far: a timeline, a glossary, s…: check it covers what a reader would expect |
| pass | Link to the Internet Archive | https://archive.org/ |
| look | Links to the collections | 1 link(s), e.g. https://archive.org/details/democracys-library: check every source collection is linked |
| pass | Internet Archive logo | alt “Internet Archive” |
| pass | Feedback? mailto | info@archive.org, subject “Democracy's Library Explorer” |
| pass | Nothing about the code on the page | no GitHub mention or link |
| look | About: what it is written in | …dropped, and why. build/build.py , written in Python 3 with the markdown package…: check it names the language and tools |
| pass | No security or validity claims | none on the page |
| look | Accessibility statement | none yet: the accessibility checker adds it once it passes; repeat it on the About page |
| pass | Last updated | footer <time datetime="2026-12-24T04:08-08:00"> |
| pass | Democracy's Library logo | alt “Democracy's Library” |
| FAIL | Accessibility and security report | no security-accessibility-checks.md: run /explorer-checks |

## Optional elements

| | Item | Detail |
|---|---|---|
| look | Disclaimer | …Library at the Internet Archive — not an official publication of any government, uni…: check it reads right |
| look | Source credit in the footer | footer links https://archive.org/details/democracys-library: check it reads right |
| skip | See also | declined: no related explorer to link yet |
| look | Why the archive matters | …this project draws on is often the only place a woman's own contribution is read…: check it reads right |
| skip | Wayback Labs listing | declined: not yet; owner will decide later |

Decisions about optional elements are in `explorer-design.json`.
