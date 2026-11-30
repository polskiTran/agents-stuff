# Copy

The words in a data document or deck should read as a **plain record**: what was measured, in what direction, how large, against what. A reader who trusts the numbers needs no help to find them interesting.

This file holds the glossary rule, the title rule, the rewrites, and the copy pass that checks all three. `data-writing` and `data-deck` both run the copy pass before hand-off.

## The glossary

Write the glossary before drafting. It has one line for each measure, group and population the document names:

| term | means | write | instead of |
| --- | --- | --- | --- |
| delay | departure delay, minutes after schedule; early is negative | "more delay", "less delay", "average delay" | "leave later", "run late", "punctual" |
| older aircraft | over 11 years old in 2013 | "older aircraft" | "old planes", "aging fleet" |
| pooled gap | older minus newer average delay, all airlines together | "pooled gap" | "the age gap", "the gap" |
| within-airline gap | older minus newer average delay inside each airline, split at that airline's median age | "within-airline gap" | "the age gap", "the gap" |

The rows above come from one study. Each document writes its own glossary: a word this example avoids may be the defined term in another study, such as "on time" when the measure is the on-time share.

- Take each term from the field or from the data: the column name, or the word the reader's team already uses.
- Use the glossary term every time the thing comes up. Vary the sentence around it, never the term.
- Give every comparison its own name when the document has more than one. A bare "the gap" or "ten times the age gap" lets the reader pick the wrong one.
- When a term's definition changes between comparisons, as "older" does between an 11-year cut and each airline's own median, the glossary has one row per definition, and each slide or section says which one it uses.
- Write signed numbers for signed measures ("−1 minute"). Keep words such as "early" and "late" for the line that defines the sign.

## Titles

A title of a section or slide is one plain declarative sentence that states one measured result or one decision. It names the subject, the measure, the direction, the size and the comparison:

- "Within each airline, older aircraft average 0.4 minutes more delay"
- "Average delay varies by 16 minutes between the largest airlines"
- "Recommendation: leave departure delay out of the case for retiring aircraft"

Give every number its unit. Short labels above a title, such as an eyebrow on a slide, name the part's role: "Finding 2", "Methods", "Limits", "Recommendation".

Parts that report no result still get a statement as their title, saying what the part establishes:

- Question: "The common view: older aircraft have more delay because they need more maintenance"
- Methods: "272,482 flights on 3,212 aircraft, after five logged exclusions"
- Limits: "Three limits: missing registry records, one year and one measure, no test of cause"
- Appendix: "Row ledger: 336,776 flights in, 272,482 analysed"

## Rewrites

Each row is a pattern that makes data writing sound like a pitch, with the plain record that replaces it. The examples come from a real draft.

| Pattern | Draft | Plain record |
| --- | --- | --- |
| Contrast frame: "X doesn't, Y does", "not X but Y" | "Older planes don't leave later. Their airlines explain the gap." | "Aircraft age has little effect on departure delay. The airline has a much larger one." |
| Two-beat punchline | "Age is a small factor. Airline is a large one." | "Airline explains far more of the variation in delay than aircraft age." |
| Metaphor for a size | "dwarfs", "a rounding error per flight" | "16 minutes between airlines, against 0.4 minutes between age groups" |
| Staged label | "Before the numbers", "What held up" | "Limits", "Results that support the common view" |
| Synonym for a glossary term | "run late", "leave earlier" | "more delay", "less delay" |
| Intensifier or hedge | "a striking gap", "clearly", "just", "simply" | the number and its interval |
| Question as a title | "So is age protective?" | the answer, as a sentence |
| Teaser | "The next three slides do." | what the next slide shows: "The next slides compare airlines." |

## The copy pass

The copy pass is done by a **fresh reader**: an agent, or a person, who did not draft the text. A writer reads what they meant to write.

1. Extract the text in reading order: titles, body, labels, footnotes and speaker notes. Leave the markup and the code behind.
2. Give the fresh reader the extracted text, the glossary and this file, and nothing else.
3. The fresh reader runs three checks and reports each finding as an edit: location, old text, new text, reason.
   - **Glossary check.** Each mention of a glossary entry that uses another term is a finding. Report the findings only, not the correct mentions.
   - **Title check.** Each title that fails the title rule is a finding.
   - **Rewrite check.** Each instance of a pattern in the rewrites table is a finding.
4. The fresh reader then applies two more skills to the whole text and reports their findings the same way. If either skill is not installed, the hand-off says so.
   - From `unslop`, its catalog of patterns. Its advice to add voice (opinions, "I", some mess) does not apply to a plain record.
   - From `technical-writing`, its sentence rules: who does what, one thought per sentence, one name per thing, words placed so a sentence reads one way. Its document modes do not apply.

   A label may end in a colon ("Confidence:", "Pooled gap:"). Punctuation style, such as typographic quotes, follows the document's format.
5. The fresh reader changes wording only. A number that looks wrong, or a definition that shifts, goes in its report as a problem for the writer, not as an edit.
6. The writer applies each edit, or logs why it stays.

When no fresh agent can be started, run the pass yourself as a separate step, on the extracted text only.

**Done when** the glossary check finds no other terms, every title passes the title rule, and every reported edit is applied or has a logged reason.
