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
Library's `search_collection` scope expression. The Chapter 1 sources below
are not tagged DL. The Chapter 2 congressional hearing is: its collection
includes `USGovernmentDocuments`, which is in that expression directly.

## Chapter 1 roster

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

## Chapter 1 dropped (this pass)

| Name | Why dropped |
|---|---|
| Ada Lovelace | Born 1815, three years old when *Frankenstein* was published; her mathematical and computing work (1830s–40s) postdates the novel by decades. Belongs to a different chapter of this explorer, or a different explorer, not this one. |
| Mary Anning | Fossil-hunter, active and publishing finds in this exact period (1810s–20s) and a strong fit on dates. Not yet checked against archive.org/Open Library this pass — carried forward as a candidate for the next pass. |
| Any contemporary woman chemist specifically | Searched this pass for a woman publishing original (not popularizing) chemistry in Britain in Shelley's own years; found none with a sourceable trail. Marcet's book is popularization, not original research — the chapter should say this rather than imply otherwise. |

## Chapter 2 roster

Checked live against the same four platforms on December 23, 2026, plus a
direct Democracy's Library scope search (`advancedsearch.php` restricted
to DL's `search_collection` expression) for primary sources, which is how
the Doudna hearing below was found.

| Name | QID | Why she is sourceable |
|---|---|---|
| Jennifer Doudna | [Q56068](https://www.wikidata.org/wiki/Q56068) | **Testified in person** before the House Science, Space, and Technology Committee, 2015-06-16, on "The Science and Ethics of Genetically Engineered Human DNA" — a primary source already in Democracy's Library: [`gov.gpo.fdsys.CHRG-114hhrg97564`](https://archive.org/details/gov.gpo.fdsys.CHRG-114hhrg97564) (`USGovernmentDocuments`, open access). This replaces the news coverage the resources doc behind [frankenstein-explorer-dev#9](https://github.com/georgiawebgurl/frankenstein-explorer-dev/issues/9) cited. [OL7396886A](https://openlibrary.org/authors/OL7396886A), 14 works. |
| Emmanuelle Charpentier | [Q17280087](https://www.wikidata.org/wiki/Q17280087) | Co-discoverer of CRISPR-Cas9 with Doudna, 2020 Nobel in Chemistry. Not a witness at the hearing above (Doudna testified alone for this side of the science) — no DL primary source found for Charpentier specifically this pass. |
| Elizabeth McNally | [Q90465686](https://www.wikidata.org/wiki/Q90465686) | New this pass: co-witness at the same 2015 hearing, Professor of Genetic Medicine at Northwestern — a second voice in the same primary source, not yet in the resources doc. |
| Joy Buolamwini | [Q31359093](https://www.wikidata.org/wiki/Q31359093) | "Gender Shades" (2018) on facial-recognition bias; Algorithmic Justice League. Several C-SPAN recordings of her talking about *Unmasking AI* are on archive.org in full view (e.g. [`CSPAN2_20231218_051000_Joy_Buolamwini_Unmasking_AI`](https://archive.org/details/CSPAN2_20231218_051000_Joy_Buolamwini_Unmasking_AI)) — her own words, on the record, rather than a news summary of them. Not yet checked against DL's own scope. [OL12926754A](https://openlibrary.org/authors/OL12926754A). |
| Timnit Gebru | [Q59753117](https://www.wikidata.org/wiki/Q59753117) | Co-led Google's Ethical AI team; co-author of "On the Dangers of Stochastic Parrots" (2021), on archive.org at [`stochastic-parrots-3442188.3445922`](https://archive.org/details/stochastic-parrots-3442188.3445922) and [`2021-bender-parrots_202610`](https://archive.org/details/2021-bender-parrots_202610) — her own paper, not a secondary account of it. Not yet checked against DL's own scope. [OL14997397A](https://openlibrary.org/authors/OL14997397A). |

### Why this changes the chapter's honest framing

The resources doc flagged that none of these five have, as far as checked,
invoked *Frankenstein* by name, so any connection drawn is editorial. That
still holds — but the Doudna hearing changes what the chapter can claim
*about her*: not "she might say this evokes Frankenstein" but "she sat
before Congress and argued, on the record, over whether a specific
heritable-genome edit should be allowed." That is Victor's own question,
asked in a government hearing room, by one of the people who made the
tool possible — a stronger anchor than the editorial framing alone.

### Chapter 2 not yet done

- Charpentier has no DL or archive.org primary source found this pass —
  carried forward, not dropped; a Nobel co-discoverer earns another look.
- The Senate's 2002 "Women in Science and Technology" hearing
  ([`gov.gpo.fdsys.CHRG-107shrg91728`](https://archive.org/details/gov.gpo.fdsys.CHRG-107shrg91728))
  surfaced in the same DL search but fits an institutional-access angle
  closer to Chapter 1's theme than to this chapter's gene-editing/AI-ethics
  one — left out of this roster pending a decision on whether it is a third
  chapter or belongs with Chapter 1.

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

**Chapter 2 — The Question Doesn't Age** (fits [issue #2](https://github.com/Robin-IA/Project-Women-in-Science-n-Tech/issues/2)):

1. **The hearing room:** the 2015 House hearing itself — Doudna, McNally
   and Kahn testifying together on whether heritable human-genome editing
   should proceed, and how. The chapter's primary-source spine.
2. **Jennifer Doudna:** CRISPR, the Nobel, and her own public call for a
   pause on heritable edits — drawn from the hearing record, not news
   coverage of her.
3. **Joy Buolamwini & Timnit Gebru:** the same Victor-Frankenstein
   question — who answers for an unchecked creation — asked of facial
   recognition and large language models instead of a genome. Flag plainly
   that neither has invoked the novel by name; the parallel is this
   chapter's own framing.
4. **Close:** state the throughline without overclaiming it — a chapter
   that pairs a congressional hearing with a facial-recognition audit and
   a paper on language-model risk is arguing that Frankenstein's question
   recurs, not that any of these five said so themselves.

Scaffolded this pass: both chapters' rosters and outlines. No prose
written yet; no bio pages built for either chapter.
