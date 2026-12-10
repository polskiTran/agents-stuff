---
name: data-deck
description: "Build a slide deck that reports data work: an analysis readout, an experiment result, a survey or insight presentation. Use when the deliverable is slides, presented live or sent to be read."
---

# Data deck

A deck is a data document cut into slides that a distracted reader takes in one at a time. That reader remembers the slide just before this one, and rarely the one before that. This skill builds the argument with `data-writing`, turns it into slides, and then checks them the way a cold reader meets them.

The deck design follows Akimasa Morihata's guide to research talks ([良い発表をするために](https://www.graco.c.u-tokyo.ac.jp/labs/morihata/presentation_memo.htm), 2019–2022, in Japanese), adapted from live talks to data decks. The guide fixes no visual style. It says there is no single right style, only clear mistakes, so any theme works within the constraints in step 5.

## Steps

### 1. Build the argument

Run `data-writing` steps 1 to 5: classify the document, frame it with its glossary, fill the methods block, plan the evidence, and write the confidence and caveats. The deck is built from these. Without them it is a set of charts.

Decide whether the deck will be presented, read, or both. Build every slide to read without the talk either way: a slide that needs the talk loses the reader who looked away for a moment, and most data decks get forwarded.

**Done when** the `data-writing` parts exist and the glossary has a term for every measure.

### 2. List the material, then set the budget

- List everything the deck could use: findings, figures, caveats, segment results, rejected comparisons. Leave the order for later.
- Set the slide count from the time, including the cover:

  | Length | Slides |
  | --- | --- |
  | about 10 minutes | minutes ÷ 1 to 1.5 |
  | 15 to 30 minutes | minutes ÷ 1 to 2 |
  | 60 minutes or more | minutes ÷ 1.5 to 3 |

  For a deck that will only be read, use the time the reader will give it. Every slide earns at least 30 seconds.
- Split the count across parts before writing any slide, for example: intro 15 to 20%, setup (question, methods, limits) 20 to 25%, findings 40 to 50%, close 10 to 15%. A part's slide count is the number of messages it can carry.

**Done when** every part has a slide count and the counts sum to the budget.

### 3. Write one message per slide

Write only titles first: one sentence per slide, following the title rule in `data-writing`'s [copy.md](../data-writing/copy.md). Read the titles alone, top to bottom. They should make the whole argument.

Then check the list in this order. The order is the priority:

1. **Time.** The total and each part fit the budget.
2. **Purpose.** The deck carries what this type of document must convey (`data-writing` step 1).
3. **One path.** Each slide follows from the slide directly before it, never from one further back. Connections run forward ("and so"). Save a turn ("but") for the point that matters, and say on the slide before it that a turn is coming.
4. **Concrete.** One running example carries the deck, and a specific case beats an exact but abstract statement.
5. **Difficulty.** Start from what every reader accepts, reach something new, and drop back to easier ground right after each hard slide.
6. **Tension.** At most three hard slides in a row, then a lighter one.

**Done when** each check passes, or the slide list has changed until it does.

### 4. Place the fixed slides

- **Cover.** A title the presenter could explain in plain words in 30 seconds, and a line saying what was asked and for whom.
- **Intro, one or two slides.** It carries the whole summary: the recommendation, the key numbers with their uncertainty, and the confidence label. A reader who stops here knows the answer.
- **No agenda slide after the cover.** When the structure needs stating, put it as content at the end of the intro.
- **Methods and limits come before the first finding,** as `data-writing` orders them.
- **The last slide is the recommendation:** the action, the risk that remains, and what would change the conclusion. It stays on screen during questions, so it is not a thank-you slide.
- **Material that was cut** goes into the limits or the close, a "covered elsewhere" line, or appendix slides for questions. Or it is left out.

**Done when** the cover, intro, methods, limits and closing slides are in the list, and every cut item has a place or a decision to leave it out.

### 5. Build the slides

- Each slide reads without the talk: a full-sentence title, axis and unit labels, and one line saying what the figure shows.
- Every number the title or the slide text cites appears on the figure beside its mark. Every colour is named on the slide, by a label beside its mark or by a legend, never only in the speaker notes. A chart with many marks, such as one row per carrier, labels each row's value or shows them in a column beside it.
- Each figure makes one comparison. Build each chart with the `data-visualization` skill, for the slide medium.
- A slide that needs more than about two minutes holds too much. Cut content before splitting the slide.
- Size every piece of text to read easily from the back row. Leave out text the reader does not need to read.
- Any theme works within these constraints:
  - Meaning never rides on colour alone. Each coloured element also has a word label.
  - Colours that must be told apart differ in lightness as well as hue, so they survive colour blindness and a washed-out projector.
  - Foreground colours are dark enough to survive a weak projector (no yellow or light purple text), and coloured backgrounds stay light enough not to turn black.
  - One typeface per kind of content (headings, body, numbers, code), the same everywhere.
  - Animation only to fold two slides into one, or for a point the room is already watching.

**Done when** every slide is built and passes these rules.

### 6. Run the copy pass

Run the copy pass in `data-writing`'s [copy.md](../data-writing/copy.md) on all slide text and speaker notes, with a fresh reader.

**Done when** copy.md's criterion is met.

### 7. Run a cold read

Morihata sets his slides aside for at least a night, so he forgets why he made them, then presents them. Where a slide is hard to present, he fixes the slide rather than practising the talk. Here a fresh agent stands in for the rested presenter.

1. Give a fresh agent the slide text in order (titles, body, labels, notes) and nothing else.
2. Ask it for:
   - the argument restated in two sentences from the titles alone;
   - each slide it could not follow from the slide just before it;
   - each figure it could not read without the notes;
   - each slide that would take more than two minutes to explain;
   - each number that disagrees with another slide, or that the slides give no way to recompute;
   - each term whose meaning changes between slides without the slide saying so.
3. Fix the slides it names. When a fix changes the slide list, run the cold read once more.

**Done when** the restatement matches the decision and answer in the frame, and every slide it named is fixed or has a logged reason.

### 8. Check the render and hand off

- Look at every slide as rendered, or, when you cannot see it, estimate each slide's height from its line count. Fix any slide that runs past its margins.
- Hand over the deck with the open `[NEEDS]` items, the cold-read result, and what you could not check.

**Done when** no slide overflows, and the hand-off names what was not checked.
