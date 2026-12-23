# Roster

Checked live against `archive.org/advancedsearch.php`, the `archive.org/metadata`
API, the Wikidata API and `openlibrary.org/search/authors.json` on
December 23, 2026. Only names with a sourceable primary or biographical
trail on those platforms are included; everyone else is listed under
Dropped, with why.

**Note on Wayback:** this research pass did not check `web.archive.org`.
That is a real gap, not a judgment that none exists; it is tracked as a
`source-gap` issue, same as the sibling `women-in-nuclear-tech-story`
explorer's open item. A source counts as **DL** (Democracy's Library) only
if its archive.org identifier's metadata collection matches Democracy's
Library's `search_collection` scope expression; none of the sources below
is tagged DL yet — none has been checked against that expression this pass.

## Included

| Name | QID | Why she is sourceable |
|---|---|---|
| Jane Marcet | [Q433093](https://www.wikidata.org/wiki/Q433093) | *Conversations on Chemistry* — 16 British editions, shaped by the same Humphry Davy lectures Shelley drew on for Frankenstein's Waldman — is on archive.org in full view, no access restriction: [`conversationson01marcgoog`](https://archive.org/details/conversationson01marcgoog) (vol. 1, 1853 printing) and [`conversationson02marcgoog`](https://archive.org/details/conversationson02marcgoog) (vol. 2). [OL8177875A](https://openlibrary.org/authors/OL8177875A), 14 works. |
| Caroline Herschel | [Q76948](https://www.wikidata.org/wiki/Q76948) | Her own 1787 paper is on archive.org in full view: [`bim_eighteenth-century_an-account-of-a-new-come_herschel-caroline-lucre_1787`](https://archive.org/details/bim_eighteenth-century_an-account-of-a-new-come_herschel-caroline-lucre_1787), "An account of a new comet," read at the Royal Society Nov. 9, 1786 — a primary source in her own name, the same years as the novel. Her niece-in-law's 1876 *Memoir and Correspondence of Caroline Herschel* is also open: [`memoircorrespond00hers`](https://archive.org/details/memoircorrespond00hers). A 2013 biography, *Caroline Herschel: Priestess of the New Heavens*, is controlled digital lending: [`carolineherschel0000hosk`](https://archive.org/details/carolineherschel0000hosk). [OL2515589A](https://openlibrary.org/authors/OL2515589A), 8 works. |
| Mary Somerville | [Q268702](https://www.wikidata.org/wiki/Q268702) | Her daughter's 1874 *Personal Recollections, from Early Life to Old Age, of Mary Somerville* is on archive.org in full view: [`personalrecollec00someiala`](https://archive.org/details/personalrecollec00someiala). Covers her 1826 paper on the magnetizing power of solar rays — the first woman's experimental paper read to the Royal Society besides Herschel's astronomy — eight years after *Frankenstein*. [OL1962981A](https://openlibrary.org/authors/OL1962981A), 32 works. |

### Why these three, together

None of the three appear in Shelley's own letters or diaries (checked in
the resources doc behind [frankenstein-explorer-dev#9](https://github.com/georgiawebgurl/frankenstein-explorer-dev/issues/9),
not re-checked this pass). The chapter's honest claim is narrower than "Shelley
knew them": it is that women were doing and publishing science in her
exact years, against a documented lack of institutional access, and that
the one place they appeared in numbers alongside her — Humphry Davy's
public chemistry lectures — is the same science the novel draws on for
Victor's own education. Marcet is the closest living thread to that claim
(same lectures, same circle); Herschel and Somerville establish that
"present but marginal" was a real pattern, not one woman's exception.

## Dropped (this pass)

| Name | Why dropped |
|---|---|
| Ada Lovelace | Born 1815, three years old when *Frankenstein* was published; her mathematical and computing work (1830s–40s) postdates the novel by decades. Belongs to a different chapter of this explorer, or a different explorer, not this one. |
| Mary Anning | Fossil-hunter, active and publishing finds in this exact period (1810s–20s) and a strong fit on dates. Not yet checked against archive.org/Open Library this pass — carried forward as a candidate for the next pass. |
| Any contemporary woman chemist specifically | Searched this pass for a woman publishing original (not popularizing) chemistry in Britain in Shelley's own years; found none with a sourceable trail. Marcet's book is popularization, not original research — the chapter should say this rather than imply otherwise. |

## Chapter structure this roster builds toward

**Chapter 1 — Present but Marginal** (fits [issue #1](https://github.com/Robin-IA/Project-Women-in-Science-n-Tech/issues/1)):

1. **The lecture hall:** Humphry Davy's public chemistry lectures, the
   women who filled them, and the Davy/Waldman connection to *Frankenstein*
   — the frame, not news to this chapter, but the hinge the three women
   below hang from.
2. **Jane Marcet:** popularizing the same chemistry Shelley drew on, to a
   readership of women Davy's lectures had created.
3. **Caroline Herschel:** publishing astronomy under her own name in
   exactly these years — the comet paper is the primary-source anchor.
4. **Mary Somerville:** the 1826 Royal Society paper, arriving just after
   the novel, as where this story's "present but marginal" starts to
   change.
5. **Close:** no formal bar existed, access was resisted anyway, and women
   had no British higher education until 1848 — state this plainly rather
   than letting the three successes imply otherwise.

Scaffolded this pass: the roster and chapter outline only. No prose
written yet; no bio pages built. Chapter 2 (issue #2) is untouched.
