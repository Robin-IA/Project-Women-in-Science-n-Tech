# Explorer validation report

| | |
|---|---|
| Explorer | A Torrent of Light |
| Live URL | https://robin-ia.github.io/explorer-science-and-frankenstein/ |
| Repository | https://github.com/Robin-IA/explorer-science-and-frankenstein |
| Commit | `ef95720` on `explorer-checks` |
| Date | 2026-12-24 |
| Checker versions | explorer-design-checker (design), explorer-checks skill 2026.11.14.1 (accessibility/security/validity) |
| Pages checked | `./`, `./about.html`, `./sources.html`, `./chapter-1.html`, `./chapter-2.html`, `./chapter-3.html` |

## Summary

| Category | Must-fix | Filed as issues |
|---|---:|---:|
| Accessibility | 0 | — |
| Security | 0 | — |
| Code validity | 0 | — |
| Best practices: missing element | 0 | — |

All four categories pass as of this commit. Two findings were fixed on this branch; see Findings below.

## Findings

| What | Category | Where | Status |
|---|---|---|---|
| `markdown==3.7` has a known vulnerability, PYSEC-2026-89 | Security (OWASP A03:2025 · ASVS V15) | `requirements.txt` | Fixed, commit `bb0f8ad` |
| `.n` legend spans and `.tag-wp` were below 4.5:1 contrast | Accessibility (WCAG 1.4.3) | `style.css` | Fixed, commit `c75f0f8` |
| `FOOTER = f"""..."""` had no f-string expressions (ruff F541) | Best practices: missing element (`practice:last-updated` advisory) | `build/build.py` | Fixed, commit `9c5c5f5` |

No issues were filed in either repository; all three findings were small enough to fix directly on this branch, per the user's instruction to run the checker and publish.

## Looked at, not failing

**Code validity.** HTML parses clean on all six pages; no duplicate ids. The project has no automated test suite beyond the build script itself, which was run and its output inspected. All internal links (nav, chapter Previous/Next, sources.html citations) resolve to files present in the repository. The page loads with no JavaScript at all — confirmed by `grep -l "<script" *.html` returning nothing — so there are no console errors or failed requests to check.

**Security.** No credentials anywhere in the repository (grepped for secret/password/api_key/token). No mixed content: every external link is `https:`. The only dependency, `markdown`, is now pinned to a version with no known CVE. bandit found nothing to report (there is almost no Python beyond the static-site generator, and it reads only local files it is told to read). GitHub Pages publishes the repository root as-is, which holds only the site itself — no build logs, no data dumps, no `.env`.

**Accessibility.** Checked at 320px width (reflow) and 200% zoom (text resize) in the browser pane on `index.html` and `sources.html`: clean single-column layout, no horizontal scroll, no clipping. Landmarks (`header`, `nav`, `main`, `footer`) appear exactly once per page. Every content image has descriptive alt text, not a filename. `<html lang="en">` is present throughout. Focus order follows reading order; no CSS removes the browser's default focus ring. Source tags (DL/WB/IA/OL/ETD/EXT/WP) carry a text label, not color alone, and mean the same thing on every page they appear.

Two real axe-core failures were found and fixed (see Findings): the `.n` legend spans and the `.tag-wp` badge were both using `#777`, which falls just short of 4.5:1 against their backgrounds. Both now use `#595959`, computed (not eyeballed) at 7.0:1 against both the page background and white text.

## Not decided, for the owners

- **Telling Mark Graham / Wayback Labs**: the owner (Robin) chose "not yet" during the design check; this is still open and is the owner's call.
- **The accessibility-statement page note** (step 8 of `/explorer-checks`): not yet added, pending the owner's choice of position (top/bottom/self-paste) — see the next message for that ask.

## Could not check

- No npm or JavaScript dependency surface exists on this explorer, so there was nothing for `pip-audit`'s JS-equivalent tooling to check; this is not a gap, just not applicable.
- No live-URL check was run against the GitHub Pages URL in this pass — the checks ran against the local checkout only. Re-running against the live URL after merge (per the skill's step 4 of "how to publish") will confirm visitors see the same clean result.
