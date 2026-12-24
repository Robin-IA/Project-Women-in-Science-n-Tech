# Security and accessibility checks

**Status: passing.** All three checks passed on 2026-12-24 at commit `79ecb22207`. Nothing is open. Advisory items below are optional.

> The checkout had uncommitted changes when this ran, so it describes a working tree, not a commit.

| | |
|---|---|
| Explorer | https://github.com/Robin-IA/explorer-science-and-frankenstein |
| Commit | `79ecb22207` on `explorer-checks` |
| Date | 2026-12-24 |
| Pages checked | `./`, `./about.html`, `./sources.html`, `./chapter-1.html`, `./chapter-2.html`, `./chapter-3.html` |
| Served from | repository root, served locally |
| Standard | WCAG 2.2 Level AA |
| Security references | OWASP Top 10:2025 and ASVS 5.0.0 |
| Tools | axe-core 4.14.0, html5lib, ruff, bandit, pip-audit, headless Chromium |
| Reviewed by | Claude (claude-sonnet-5-6) via the explorer-checks skill |
| Skill version | 2026.11.14.1 |

## Summary

| Check | Result | Must fix | Needs review | Advisory |
|---|---|---:|---:|---:|
| Code validity | Pass | 0 | 0 | 0 |
| Code security | Pass | 0 | 0 | 0 |
| Accessibility (WCAG 2.2 AA) | Pass | 0 | 0 | 0 |

## Standards met

Checked December 24, 2026 at commit `79ecb22207`, on the pages listed above:

- **WCAG 2.2 Level AA**: every Level A and AA success criterion, by automated tests and a manual review of each criterion (checklists under each check below).
- **WCAG 2.1 Level AA** and **WCAG 2.0 Level AA**, which WCAG 2.2 includes. 4.1.1 Parsing, dropped from 2.2 but still in 2.0 and 2.1, is covered by the code validity check (no HTML parse errors, no duplicate ids).
- These are the web content requirements of **Section 508** (US federal; WCAG 2.0 AA) and **EN 301 549** clause 9 (WCAG 2.1 AA).
- Security was checked against the OWASP Top 10:2025 risks and ASVS 5.0.0 chapters that apply to an explorer; each finding and checklist item names its category. That is not an ASVS verification at any level.

## What a pass means

Each check combines automated tools with a review of the code and pages against a written checklist. A pass means neither found anything open on the date and commit above. The standards are met as far as those checks can establish: it is a self-assessment, not third-party certification. Automated testing finds a minority of accessibility barriers. Testing with people who use assistive technology is still worth doing, and a change to the explorer needs a re-run.

## Code validity

No open items.

## Code security

No open items.

<details><summary>Manual checklist (5 pass, 0 fail, 5 n/a)</summary>

| Item | Result | Note |
|---|---|---|
| No secrets | pass | no credentials; grep for secret/password/api_key/token found none; no .env or config files |
| Untrusted data is escaped | n/a | static site, no JavaScript at all; no runtime sinks |
| URLs from data are safe | n/a | all links are hand-written in content/story.md and about.md, not built from harvested data |
| Harvested data is validated | n/a | no harvest pipeline; content is hand-researched prose |
| Third-party code is pinned | n/a | no CDN scripts, no JavaScript |
| No mixed content | pass | every external link is https: |
| Dependencies are pinned and maintained | pass | requirements.txt pins markdown==3.8.1 exactly; no workflow actions |
| Dependencies have no known vulnerabilities | pass | pip-audit flagged markdown 3.7 (PYSEC-2026-89, S-dd1880); fixed by upgrading to 3.8.1, rebuilt and verified output |
| Third parties a visitor's browser contacts | n/a | no third-party scripts or embeds; images are served from the explorer's own img/ |
| What Pages publishes | pass | repository is public; served folder is the explorer itself, no build logs or data dumps |

</details>

## Accessibility (WCAG 2.2 AA)

No open items.

<details><summary>Manual checklist (26 pass, 0 fail, 27 n/a)</summary>

| Item | Result | Note |
|---|---|---|
| 1.1.1 Non-text content | pass | every content image has descriptive alt text (not filenames); logos have alt naming the org |
| 1.3.1 Info and relationships | pass | real h1/h2 headings in order; sources.html table has <th>; legend uses <fieldset>/<legend> |
| 1.3.2 Meaningful sequence | pass | single-column flow, no reordering layout |
| 1.4.1 Use of color | pass | source tags carry a text label (DL/WB/IA/...) alongside color, not color alone |
| 1.4.11 Non-text contrast | pass | link underlines and borders are well above 3:1; no custom focus ring to check beyond the browser default |
| 1.4.4 Resize text / 1.4.12 Text spacing | pass | checked at 200% zoom in the browser pane; no clipping or overlap |
| 1.4.10 Reflow | pass | checked at 320px width on index.html and sources.html; single-column scroll, no horizontal scrollbar, table wraps cleanly |
| 1.4.3 Contrast (minimum) | pass | axe found two failures, both fixed: the .n count spans in the sources.html legend were 4.36:1 against #fdfcf9 (A-a9a20c), darkened #777 to #595959 (7.0:1); .tag-wp white-on-#777 was 4.47:1, darkened background to #595959 (7.0:1 white on it). Re-ran axe clean. |
| 2.4.4 Link purpose | pass | every link's text names its destination (source titles, 'Previous'/'Next', 'Email us'); no bare 'click here' |
| 2.4.6 Headings and labels | pass | headings describe their section; fieldset legend reads 'Held in' |
| 3.1.1 Language of page | pass | <html lang="en"> on every page; content is English throughout |
| 2.1.1 Keyboard | n/a | no interactive widgets beyond ordinary links |
| 2.1.2 No keyboard trap | n/a | no modals, no embedded players |
| 2.4.1 Bypass blocks | pass | header/nav/main/footer landmarks on every page let a screen reader jump directly to main |
| 2.4.3 Focus order | pass | tab order follows visual/reading order: nav, then content, then footer |
| 2.4.7 Focus visible | pass | no CSS removes or overrides outline; browser default focus ring shows on every link |
| 2.4.11 Focus not obscured | n/a | no sticky headers or footers |
| 2.5.8 Target size | pass | nav links and footer links have ample padding/line-height; no small icon buttons |
| 1.4.13 Content on hover or focus | n/a | no tooltips or hover popups |
| 2.2.2 Pause, stop, hide | n/a | nothing moves or auto-updates |
| 3.2.2 On input | n/a | no form controls |
| 3.3.2 Labels or instructions | n/a | no form fields |
| 4.1.2 Name, role, value | n/a | no custom widgets |
| 4.1.3 Status messages | n/a | no live-updating content |
| 1.2.2 Captions | n/a | no video on the page (C-SPAN/MIT items are cited, not embedded) |
| 1.2.1 Transcript | n/a | no audio on the page |
| 1.2.3 / 1.2.5 Audio description | n/a | no video |
| 1.2.4 Captions (live) | n/a | no live media |
| 1.4.2 Audio control | n/a | no audio |
| 1.3.3 Sensory characteristics | pass | no instructions rely on shape/color/position alone |
| 1.3.4 Orientation | pass | fluid single-column layout works in either orientation |
| 1.3.5 Identify input purpose | n/a | no form fields asking for visitor details |
| 1.4.5 Images of text | pass | all body text is real text; images are photographs/portraits, not text-as-image, except the two org logos (excepted) |
| 2.1.4 Character key shortcuts | n/a | no single-key shortcuts |
| 2.2.1 Timing adjustable | n/a | no time limits |
| 2.3.1 Three flashes or below threshold | pass | nothing flashes |
| 2.4.2 Page titled | pass | every page has a distinct, descriptive <title> |
| 2.4.5 Multiple ways | pass | nav bar plus Previous/Next chapter links plus the home page's chapter list |
| 2.5.1 Pointer gestures | n/a | no gesture-based controls |
| 2.5.2 Pointer cancellation | n/a | only ordinary link navigation |
| 2.5.3 Label in name | pass | link visible text and accessible name match (plain text links, no icon-only controls) |
| 2.5.4 Motion actuation | n/a | nothing responds to device motion |
| 2.5.7 Dragging movements | n/a | no drag interactions |
| 3.1.2 Language of parts | n/a | no foreign-language passages; quoted Frankenstein text is English |
| 3.2.1 On focus | pass | focusing a link never navigates or changes the page by itself |
| 3.2.3 Consistent navigation | pass | Home/Sources/About nav appears in the same order on every page |
| 3.2.4 Consistent identification | pass | source tags (DL/WB/IA/OL/ETD/EXT/WP) mean the same thing everywhere they appear |
| 3.2.6 Consistent help | pass | Feedback? link is in the footer on every page |
| 3.3.1 Error identification | n/a | no form input to err on |
| 3.3.3 Error suggestion | n/a | no form input |
| 3.3.4 Error prevention | n/a | read-only explorer, nothing is submitted |
| 3.3.7 Redundant entry | n/a | no multi-step process |
| 3.3.8 Accessible authentication | n/a | no sign-in |

</details>

<!-- explorer-checks:state {"passing": true, "date": "2026-12-24", "commit": "79ecb22207307383f28ac92d578860e1314453ce", "open": [], "titles": {}} -->
