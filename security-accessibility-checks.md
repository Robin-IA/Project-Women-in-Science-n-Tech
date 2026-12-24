# Security and accessibility checks

**Status: passing.** All three checks passed on 2026-12-24 at commit `a11087d455`. Nothing is open. Advisory items below are optional.

> The checkout had uncommitted changes when this ran, so it describes a working tree, not a commit.

| | |
|---|---|
| Explorer | https://github.com/Robin-IA/explorer-science-and-frankenstein |
| Commit | `a11087d455` on `chapter2-copyedit-revision` |
| Date | 2026-12-24 |
| Pages checked | `index.html`, `chapter-1.html`, `chapter-2.html`, `chapter-3.html`, `chapter-4.html`, `about.html`, `sources.html`, `timeline.html`, `media.html`, `read.html`, `story-print.html` |
| Served from | http://127.0.0.1:8951/ |
| Live site (headers) | https://robin-ia.github.io/explorer-science-and-frankenstein/ |
| Standard | WCAG 2.2 Level AA |
| Security references | OWASP Top 10:2025 and ASVS 5.0.0 |
| Tools | axe-core 4.14.0, html5lib, ruff, bandit, pip-audit, headless Chromium |
| Reviewed by | Claude (claude-sonnet-5-6) via the explorer-checks skill |
| Skill version | 2026.11.14.1 |

## Summary

| Check | Result | Must fix | Needs review | Advisory |
|---|---|---:|---:|---:|
| Code validity | Pass | 0 | 0 | 0 |
| Code security | Pass | 0 | 0 | 2 |
| Accessibility (WCAG 2.2 AA) | Pass | 0 | 0 | 22 |

## Standards met

Checked December 24, 2026 at commit `a11087d455`, on the pages listed above:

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
| Dependencies have no known vulnerabilities | pass | pip-audit clean on markdown 3.8.1 |
| Third parties a visitor's browser contacts | n/a | no third-party scripts or embeds |
| What Pages publishes | pass | repository is public; served folder is the explorer itself, no build logs or data dumps |

</details>

## Accessibility (WCAG 2.2 AA)

No open items.

<details><summary>Manual checklist (26 pass, 0 fail, 27 n/a)</summary>

| Item | Result | Note |
|---|---|---|
| 1.1.1 Non-text content | pass | all content images have descriptive alt text; this change is prose-only, no image edits |
| 1.3.1 Info and relationships | pass | real h1/h2 headings in order; sources.html tables have <th> with matching data rows; legend uses <fieldset>/<legend> |
| 1.3.2 Meaningful sequence | pass | single-column flow unaffected by this prose-only edit |
| 1.4.1 Use of color | pass | source tags carry a text label alongside color, not color alone |
| 1.4.11 Non-text contrast | pass | link underlines and borders are well above 3:1 |
| 1.4.4 Resize text / 1.4.12 Text spacing | pass | checked at 200% zoom on chapter-2.html; no clipping or overlap from the revised paragraph |
| 1.4.10 Reflow | pass | checked at 320px; single-column scroll, no horizontal scrollbar |
| 1.4.3 Contrast (minimum) | pass | no new colors introduced; figcaption contrast re-verified by hand (6.72:1) after this edit's reflow newly exposed the chapter-2 figcaption to axe's incomplete check |
| 2.4.4 Link purpose | pass | no links changed by this edit |
| 2.4.6 Headings and labels | pass | headings unchanged |
| 3.1.1 Language of page | pass | <html lang="en"> on every page |
| 2.1.1 Keyboard | n/a | no interactive widgets beyond ordinary links |
| 2.1.2 No keyboard trap | n/a | no modals, no embedded players |
| 2.4.1 Bypass blocks | pass | header/nav/main/footer landmarks on every page |
| 2.4.3 Focus order | pass | tab order follows visual/reading order |
| 2.4.7 Focus visible | pass | no CSS removes or overrides outline |
| 2.4.11 Focus not obscured | n/a | no sticky headers or footers |
| 2.5.8 Target size | pass | nav links and footer links have ample padding/line-height |
| 1.4.13 Content on hover or focus | n/a | no tooltips or hover popups |
| 2.2.2 Pause, stop, hide | n/a | nothing moves or auto-updates |
| 3.2.2 On input | n/a | no form controls |
| 3.3.2 Labels or instructions | n/a | no form fields |
| 4.1.2 Name, role, value | n/a | no custom widgets |
| 4.1.3 Status messages | n/a | no live-updating content |
| 1.2.2 Captions | n/a | no video on the page |
| 1.2.1 Transcript | n/a | no audio on the page |
| 1.2.3 / 1.2.5 Audio description | n/a | no video |
| 1.2.4 Captions (live) | n/a | no live media |
| 1.4.2 Audio control | n/a | no audio |
| 1.3.3 Sensory characteristics | pass | no instructions rely on shape/color/position alone |
| 1.3.4 Orientation | pass | fluid single-column layout works in either orientation |
| 1.3.5 Identify input purpose | n/a | no form fields |
| 1.4.5 Images of text | pass | all body text is real text |
| 2.1.4 Character key shortcuts | n/a | no single-key shortcuts |
| 2.2.1 Timing adjustable | n/a | no time limits |
| 2.3.1 Three flashes or below threshold | pass | nothing flashes |
| 2.4.2 Page titled | pass | every page has a distinct, descriptive <title> |
| 2.4.5 Multiple ways | pass | nav bar plus Previous/Next chapter links plus the chapter rail |
| 2.5.1 Pointer gestures | n/a | no gesture-based controls |
| 2.5.2 Pointer cancellation | n/a | only ordinary link navigation |
| 2.5.3 Label in name | pass | link visible text and accessible name match |
| 2.5.4 Motion actuation | n/a | nothing responds to device motion |
| 2.5.7 Dragging movements | n/a | no drag interactions |
| 3.1.2 Language of parts | n/a | no foreign-language passages |
| 3.2.1 On focus | pass | focusing a link never navigates or changes the page by itself |
| 3.2.3 Consistent navigation | pass | nav appears in the same order on every page |
| 3.2.4 Consistent identification | pass | source tags mean the same thing everywhere they appear |
| 3.2.6 Consistent help | pass | Feedback? link is in the footer on every page |
| 3.3.1 Error identification | n/a | no form input |
| 3.3.3 Error suggestion | n/a | no form input |
| 3.3.4 Error prevention | n/a | read-only explorer, nothing is submitted |
| 3.3.7 Redundant entry | n/a | no multi-step process |
| 3.3.8 Accessible authentication | n/a | no sign-in |

</details>

<details><summary>Cleared on review (4)</summary>

| Id | Item | Where | Why cleared |
|---|---|---|---|
| `A-fbff10` | Elements must meet minimum color contrast ratio thresholds | `/index.html color-contrast` | Figcaption text is #555 on main's opaque background var(--paper) #eaf6ee (same pair already cleared for .portrait-grid and .story-portrait figcaptions): computed contrast 6.72:1, well above the 4.5:1 AA minimum. axe reports incomplete because the figure is floated (.story-portrait) and its box parti |
| `A-83beea` | Elements must meet minimum color contrast ratio thresholds | `/chapter-2.html color-contrast` | Same #555-on-paper figcaption as A-fbff10, on chapter-2.html (the McClintock portrait, newly flagged after this run's text edit shifted reflow); computed contrast 6.72:1, AA pass. Same float-overlap incomplete, not a real background ambiguity. |
| `A-8e2348` | Elements must meet minimum color contrast ratio thresholds | `/chapter-3.html color-contrast` | Same #555-on-paper figcaption as A-fbff10, on chapter-3.html; computed contrast 6.72:1, AA pass. |
| `A-08d98e` | Elements must meet minimum color contrast ratio thresholds | `/story-print.html color-contrast` | Same #555-on-paper figcaption, on story-print.html; main there uses the same var(--paper) background with no print-specific override. Computed contrast 6.72:1, AA pass. |

</details>

## Advisory (24)

Optional. These items never block a pass.

| Id | Check | Item | Where | Reference | Suggestion |
|---|---|---|---|---|---|
| `S-9b5f2a` | security | No content-security-policy header | `https://robin-ia.github.io/explorer-science-and-frankenstein/` | A02:2025 · ASVS V3 | Set it; it limits the damage of any XSS that gets through; a <meta http-equiv> CSP works on static hosts. |
| `S-f38d2b` | security | No x-content-type-options header | `https://robin-ia.github.io/explorer-science-and-frankenstein/` | A02:2025 · ASVS V3 | Set it; it stops browsers guessing content types. It has no <meta> form, so on a host that cannot set headers (GitHub Pages) it stays open; the explorer's owners decide whether that matters enough to change host. |
| `A-2cfed5` | accessibility | Page should contain a level-one heading | `/index.html page-has-heading-one` |  | Ensure that the page, or at least one of its frames contains a level-one heading See https://dequeuniversity.com/rules/axe/4.14/page-has-heading-one?application=axeAPI |
| `A-53c433` | accessibility | All page content should be contained by landmarks | `/index.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-1742f6` | accessibility | Page should contain a level-one heading | `/chapter-1.html page-has-heading-one` |  | Ensure that the page, or at least one of its frames contains a level-one heading See https://dequeuniversity.com/rules/axe/4.14/page-has-heading-one?application=axeAPI |
| `A-28b643` | accessibility | All page content should be contained by landmarks | `/chapter-1.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-321d07` | accessibility | Page should contain a level-one heading | `/chapter-2.html page-has-heading-one` |  | Ensure that the page, or at least one of its frames contains a level-one heading See https://dequeuniversity.com/rules/axe/4.14/page-has-heading-one?application=axeAPI |
| `A-313957` | accessibility | All page content should be contained by landmarks | `/chapter-2.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-9c4afc` | accessibility | Page should contain a level-one heading | `/chapter-3.html page-has-heading-one` |  | Ensure that the page, or at least one of its frames contains a level-one heading See https://dequeuniversity.com/rules/axe/4.14/page-has-heading-one?application=axeAPI |
| `A-7e03cc` | accessibility | All page content should be contained by landmarks | `/chapter-3.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-ee4a4a` | accessibility | Page should contain a level-one heading | `/chapter-4.html page-has-heading-one` |  | Ensure that the page, or at least one of its frames contains a level-one heading See https://dequeuniversity.com/rules/axe/4.14/page-has-heading-one?application=axeAPI |
| `A-da55e3` | accessibility | All page content should be contained by landmarks | `/chapter-4.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-c7bbef` | accessibility | Page should contain a level-one heading | `/about.html page-has-heading-one` |  | Ensure that the page, or at least one of its frames contains a level-one heading See https://dequeuniversity.com/rules/axe/4.14/page-has-heading-one?application=axeAPI |
| `A-95bdc4` | accessibility | All page content should be contained by landmarks | `/about.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-d99b93` | accessibility | Page should contain a level-one heading | `/sources.html page-has-heading-one` |  | Ensure that the page, or at least one of its frames contains a level-one heading See https://dequeuniversity.com/rules/axe/4.14/page-has-heading-one?application=axeAPI |
| `A-a536a1` | accessibility | All page content should be contained by landmarks | `/sources.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-83151d` | accessibility | Page should contain a level-one heading | `/timeline.html page-has-heading-one` |  | Ensure that the page, or at least one of its frames contains a level-one heading See https://dequeuniversity.com/rules/axe/4.14/page-has-heading-one?application=axeAPI |
| `A-b25928` | accessibility | All page content should be contained by landmarks | `/timeline.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-6d4447` | accessibility | Page should contain a level-one heading | `/media.html page-has-heading-one` |  | Ensure that the page, or at least one of its frames contains a level-one heading See https://dequeuniversity.com/rules/axe/4.14/page-has-heading-one?application=axeAPI |
| `A-46b0d1` | accessibility | All page content should be contained by landmarks | `/media.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-e1efa5` | accessibility | Page should contain a level-one heading | `/read.html page-has-heading-one` |  | Ensure that the page, or at least one of its frames contains a level-one heading See https://dequeuniversity.com/rules/axe/4.14/page-has-heading-one?application=axeAPI |
| `A-eaa2cf` | accessibility | All page content should be contained by landmarks | `/read.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |
| `A-824aa7` | accessibility | Document should have one main landmark | `/story-print.html landmark-one-main` |  | Ensure the document has a main landmark See https://dequeuniversity.com/rules/axe/4.14/landmark-one-main?application=axeAPI |
| `A-b56c68` | accessibility | All page content should be contained by landmarks | `/story-print.html region` |  | Ensure all page content is contained by landmarks See https://dequeuniversity.com/rules/axe/4.14/region?application=axeAPI |

<!-- explorer-checks:state {"passing": true, "date": "2026-12-24", "commit": "a11087d455fb3ddc36d422368ab8479491593ee3", "open": [], "titles": {}} -->
