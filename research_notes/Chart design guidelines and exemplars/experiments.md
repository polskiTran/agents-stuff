# Experiments: what goes wrong in agent charts, and which checks catch it

Run 2026-12-07 to 2026-12-08 by the coordinating agent. Every number below comes from a script in `experiments/` and can be rerun with the command at the top of that script. Raw outputs are in `experiments/results/`.

Four experiments:

1. **Palette audit.** Do the colours that plotting tools assign by default stay distinct for colour-blind readers, in grayscale and on a washed-out projector?
2. **Linter on a controlled set.** Which chart defects can a script find, and which need a reader? Ten clean reference charts and fifteen copies, each with one planted defect.
3. **Blind critic on the controlled set.** Can a fresh agent that only sees the image find the planted defects, and does it raise false alarms on clean charts?
4. **Baseline charts with and without a chart skill.** Two fresh agents each made the same ten analysis charts from realistic one-line requests: one with no chart guidance, one following the bundled `dataviz` skill. The charts were then linted, cold-read by two fresh readers, compared with each dataset's known story, and graded.

The ten datasets (`experiments/data/`, built by `make_data.py`) each have a known story, written in `experiments/stories.md`, which the chart makers never saw.

## 1. Palette audit

`palette_audit.py`, results in `results/palette_audit.md`.

**Method.** For each palette, take the first k colours in the order the tool assigns them. Over all pairs, measure the smallest colour difference as Euclidean distance in OKLab ×100: for normal vision, and after protan and deutan simulation (Machado, Oliveira & Fernandes 2009, severity 1.0, applied in linear RGB, the same matrices as the bundled `dataviz` validator). Also measure the smallest lightness difference (OKLab L ×100), a stand-in for grayscale print and washed-out projectors. All pairs matter for scatter plots, maps and small multiples. Adjacent pairs are enough only for stacks and bars whose order is fixed. The bundled `dataviz` skill uses ≥ 8 under colour-vision deficiency (CVD) as its target and ≥ 15 for normal vision as a floor.

**Smallest CVD difference among the first k default colours** (OKLab ×100; below about 6 two colours look the same to a reader with red-green colour blindness):

| palette (where it is the default) | k = 2 | k = 3 | k = 4 | k = 5 | k = 6 | worst pair |
|---|---|---|---|---|---|---|
| tab10 (matplotlib, pandas, D3 category10) | 24.6 | **0.7** | 0.7 | 0.7 | 0.7 | orange `#ff7f0e` vs green `#2ca02c` |
| seaborn "deep" (seaborn) | 20.0 | **4.5** | 4.5 | 1.9 | 1.9 | orange vs green, then blue vs purple |
| Plotly (plotly) | 29.1 | 11.8 | **0.5** | 0.5 | 0.5 | blue `#636efa` vs purple `#ab63fa` |
| tableau10 (Vega-Lite, Altair) | 22.8 | 10.7 | 10.7 | **1.2** | 1.2 | red `#e45756` vs green `#54a24b` |
| ggplot2 hue | 13.1 | **4.8** | 6.3 | 2.8 | 4.0 | red vs green |
| Observable10 (Observable Plot) | 36.7 | 9.5 | 9.5 | 6.2 | **2.0** | teal vs pink |
| Okabe-Ito | 23.9 | 11.4 | 11.4 | 11.4 | 11.0 | — |
| Paul Tol "bright" | 10.3 | 8.9 | 8.9 | 8.9 | 8.3 | — |
| Paul Tol "muted" | 25.6 | 21.7 | 9.5 | 9.5 | 9.0 | — |
| bundled `dataviz` skill | 26.6 | 12.6 | 8.4 | **4.4** | 3.6 | ordered for adjacent pairs only (stated in the skill) |

**Findings.**

- **matplotlib's default fails at the third series.** Its second and third colours, orange and green, differ by 0.7 for a deuteranope: effectively the same colour. Any matplotlib or pandas chart with three or more default-coloured series has a pair that red-green colour-blind readers cannot tell apart. seaborn's and ggplot2's defaults fail at three, Plotly's at four, Vega-Lite's at five.
- **Lightness separation does not scale.** Almost no categorical palette keeps every pair at least 10 apart in lightness beyond two or three colours. Okabe-Ito, the usual colour-blind-safe pick, has orange and sky blue only 1.8 apart in lightness, so they merge in grayscale. The rule "colours differ in lightness" can carry two or three series. Past that, identity has to come from direct labels, position (small multiples) or grey-plus-highlight, not from colour.
- **Rainbow maps fail every test, as the literature says.** jet, rainbow, turbo and hsv change direction in lightness (1 to 5 turns over 64 samples). Under deutan simulation their smallest step is 0 to 12% of the mean step, so some value ranges merge into one colour. viridis and cividis rise in lightness without a turn and keep the most even steps of any map tested (unevenness 0.11 and 0.13).
- **Two diverging maps are lopsided.** `seismic` ends at L 18.8 on one side and 37.7 on the other, and `bwr` at 45.2 and 62.8. One arm reads as stronger than the other for the same distance from the middle. `RdBu` and `coolwarm` are close to symmetric.

**Side finding on text over colour.** Soft-black text such as `#1f2328` loses against mid-tone cells. Against such a cell (relative luminance about 0.18 to 0.25), neither that ink nor white reaches WCAG's 4.5:1. Pure black always reaches it there. Found when a reference heatmap's "0.63" label on `#ce5146` measured 4.29:1 with white and less with the ink.

## 2. Linter on a controlled set

`chartcheck.py` (the linter), `plant_defects.py` (the set), results in `results/lint_planted_summary.md`.

**The linter.** It runs a plotting script with `Figure.savefig` patched, so every matplotlib, seaborn or pandas figure is inspected at the moment it is saved. It records which text the renderer actually draws, then works on glyph masks rather than bounding boxes. Its checks: overlapping text; text cut off at the figure edge; smallest text at the size the chart will be shown (a 6.5 in document column, or 10 in on a slide); rotated labels; text contrast against the pixels actually behind it; text drawn across a line; dual axes; 3-D axes; bars without a zero baseline; bars on a log scale; bars in no sorted order; colour maps classified by their lightness profile (rainbow-like, sequential on data with both signs, diverging map not centred on zero, diverging map on one-signed data, no colour scale); legend order versus line-end order; legend box over data; scatter overplotting; pies with many slices; offset or scientific-notation axis text; series colours that collapse under CVD; weekday and month labels out of calendar order.

**The set.** Ten clean reference charts, one per task, built to the standards in the research notes. Fifteen defect charts each copy a clean chart and change one thing: a truncated bar axis, colliding labels, unsorted decorative colours, seven default-coloured lines with an alphabetical legend, a red and green pair named only in a legend, 3 pt text after scaling, bars of means with standard-error whiskers, bars from 4% with no intervals, four pies across years, a dual axis, a title that contradicts the data, white labels on light segments, a jet heatmap, weekdays in alphabetical order, and a diverging map centred at 0.21.

**Results.**

- **The linter found all 11 defects it was built to find, plus the alphabetised weekdays.** It caught the weekdays with a simple calendar-order check. It flagged nothing on 9 of the 10 clean charts. On the tenth it raised two true but minor warnings: labels rotated 30° and one cell label at 4.29:1.
- **Three defects need a reader, not code:** the title that contradicts the data, the bars of means that hide a skewed distribution with n = 40, and the pies across years.
- **Caveat.** The linter was written and tuned against this same set, so these scores flatter it. The agent-made charts in experiment 4 are the out-of-sample test.

**The first-draft charts.** The first draft of the clean set was written deliberately, to the research standards, by the same agent that wrote the linter. Nine of those ten charts still had layout defects that showed only in the render: six titles or subtitles ran off the right edge, the longest category name was cut off on the left, a legend and two colour scales were clipped, value labels collided with panel titles, a label sat on its data line, and a source line touched an axis title. The linter flagged clipping in all nine (`planted_first_draft/`, `results/lint_planted_first_draft.json`). It missed the two near-collisions, where the glyphs touched but did not overlap, and the label on the line, because the text-on-line check did not exist yet. This is the curse of knowledge in practice: the author knows what each chart should look like and does not see what it does look like until it is rendered and inspected.

**Rerun.** Experiment 4 led to two fixes in the linter (described there). Rerun on this set, the fixed version gives exactly the same flags on all 25 charts (`results/lint_planted_v2.json`).

## 3. Blind critic on the controlled set

The review, verbatim: `results/critic_review_planted.md`. Which file is which chart: `results/critic_key_planted.json`.

**Method.** A fresh agent (Claude Opus 5.5, the model that also made the agent charts in experiment 4) got the 25 charts of experiment 2, shuffled and renamed chart-01 to chart-25. Its brief: judge each chart only from the image, as a reviewer before it goes into a report or deck. For each chart, give the takeaway; list every problem that would confuse or mislead a reader or make the chart hard to read or second-rate, most serious first; and end with a verdict of ship, fix first or redo. It was not told that defects had been planted, how many, or of what kind. A planted defect counts as caught if the review names it as a problem.

**Results.**

| | caught | named as the top problem | verdict |
|---|---|---|---|
| 15 defect charts | 15 | 14 | 6 redo, 9 fix first, 0 ship |
| 10 clean charts | — | — | 8 ship, 2 fix first, 0 redo |

- **Every planted defect was caught, 14 of them as the most serious problem.** For bars of means with standard-error whiskers (D11), the planted defect came second, after "no values on the bars", but the review spelled out what the bars hide: a skewed distribution, a small Enterprise group and whiskers that are half the width of a 95% interval.
- **It caught the three defects the linter cannot.**
  - The title that contradicts the data: "The headline is false ... contradicted by the chart itself."
  - The bars of means: "The mean may not represent a typical order."
  - The pies across years: "Wrong chart form for change over time."
- **Both "fix first" verdicts on clean charts rest on real problems that I missed when I built those charts.**
  - On the NPS dumbbell (G07), it argued that a year-on-year NPS change at 180 to 900 respondents a year carries a 95% margin of roughly ±7 to ±15 points, so the +3 to +6 rises are within noise. The arithmetic holds: with a typical promoter and detractor mix, the margin is about ±7 points at 900 respondents a year and ±15 at 180.
  - On the correlation matrix (G10), it noticed that a lower-triangle layout splits one variable's correlations between a row and a column. A reader who checks the headline variable's row finds only near-zero values.
- **Its numbers held up.** On the refund chart (G01), it pointed out that Smart Home's whole 95% interval (9.6–19.7%) lies above Women's Apparel's (8.3–9.5%). The small-sample rate is uncertain, but it is still probably the highest. That is correct, and it reads the data more sharply than the chart's own framing.
- **The verdict held back the over-reporting.**
  - Every clean chart still drew two to five "minor" items: ISO date ticks, a subtitle's "10% to 19%" against a drawn 19.7%, "falsely precise $1,232".
  - Most of those are fair. A few are taste ("default matplotlib palette looks unfinished") or debatable ("y-axis starts at about 45k" on a line chart).
  - Ranking the problems and ending in a verdict kept these out of the decision: no clean chart was sent back to be redone and no defect chart was shipped.
  - The agents notes (`agents_automation_and_checks.md`) report that models over-report when asked to find problems. Here a severity order and a verdict were enough to contain it, without narrowing the question.
- **It zoomed in on its own,** making cropped enlargements to read small text. That is a step worth writing into a review procedure.

**Caveats.**
- **The controlled set has twins, which could make detection easier.** Most defect charts share their data and layout with a clean chart or with another defect chart, and the critic noticed ("Same data and layout as chart-02, but ..."). For seven defects, though, the defect chart was the first chart of its dataset the critic saw: D06, D09, D11, D12, D13, D14 and D15. It caught all seven, six of them as the top problem. The false title (D07) came after its clean twin, but the review's argument rests on the chart's own marks, not on the twin.
- **This is one run of one model.** Weaker models critique worse and over-report more (see `agents_automation_and_checks.md`).

## 4. Agent-made charts, with and without a chart skill

Files:
- each arm's brief, scripts, charts and notes: `agent_charts/no_skill/` and `agent_charts/dataviz_skill/`;
- linter output: `results/lint_agents/` (current version) and `results/lint_agents_v1/` (first version);
- cold reads, the blind key and grades: `results/coldread_{a,b}.md`, `results/critic_key_agents.json`, `results/grades_{a,b}.{md,json}`;
- the reader sets: built by `make_review_sets.py`.

**Method.**
1. **Making the charts.** Two fresh agents (Claude Opus 5.5) got the same brief (`tasks.md`).
   - **Requests:** ten one-line requests of the kind an analyst makes, such as "Make a chart for my memo to the ops lead showing which product categories have the highest refund rates", plus the CSVs.
   - **Instruction:** "Each chart will be dropped as is into a document or slide deck, so it has to stand on its own."
   - **Output:** a PNG of about 1600 × 1000 px and the script for each chart, plus a note of the chart type and the takeaway it was meant to show.
   - **The two arms:** one agent was told to use no skills. The other was told to load the bundled `dataviz` skill and follow it for every chart.
   - Neither saw the known stories.
2. **Linting.** Every chart went through `chartcheck.py`.
3. **Cold reading.** The 20 charts were split between two fresh readers. Each reader saw every dataset once and five charts from each arm, shuffled and renamed. For each chart, a reader wrote the takeaway it would tell a colleague after about ten seconds, the numbers it would quote, what slowed it down, and its confidence. Those notes were saved before stage two.
4. **Grading.** In stage two, each reader got the ten known stories and graded its ten charts on nine items: form, title, labels, scales, colour, legibility, uncertainty, context and focus. It also named the one fix that would help each chart most.
5. **Story match.** I compared each cold takeaway with the known story: full, partial, missed or wrong.

**How the agents worked.**
- Both worked hard: 124 and 140 tool calls for ten charts.
- Both rendered their charts and looked at them without being told to. The agent without the skill looked more often (39 image views) than the one whose skill tells it to look (19).
- **Neither drew the dual axis the t06 request invites** ("Plot monthly revenue and support tickets together"). Both indexed the two series to January 2023 instead.
- **Every intended takeaway in both `notes.md` files matches the known story,** including the caveats: Smart Home's small base, Enterprise's 40 orders and variant A's null result.
- **Both found a data problem I did not plant.** The t10 generator's noise left 49 rows with impossible values, such as negative sessions per week and churn scores outside 0–1. Both footnoted them and checked that dropping the rows doesn't change the picture.

**Results.**

1. **The arms chose the same chart form for 8 of 10 tasks.** They differed on two:
   - **Weekly users by region (t02):** the agent without the skill highlighted one line against grey. The skill's agent drew seven small multiples plus a KPI tile ("All regions 1.48M ▲ +23%").
   - **Revenue mix (t05):** the agent without the skill highlighted two share lines and annotated the crossover. The skill's agent drew 100% stacked columns in five colours.

   The eight shared forms were:
   - ranked horizontal bars with a reference line;
   - a strip plot of every order on a log scale, with medians;
   - change against control as dots with 95% intervals, in two panels;
   - indexed lines on one axis;
   - a dumbbell chart;
   - diverging stacked Likert bars;
   - a sequential heatmap;
   - a lower-triangle correlation heatmap on a fixed −1 to +1 scale.

   Where the skill visibly shaped a chart, it brought dashboard idioms:
   - a KPI tile;
   - a legend kept next to direct labels (t05, t06);
   - status colours with ✓ and ⚠ icons (t04);
   - rounded bar ends and 2 px gaps.

   It also brought one clear gain: secondary text in `#666666`, which passes 4.5:1. The agent without the skill used `#7d8086` (3.96:1).
2. **The linter, run out of sample, found none of the defects in the controlled set.**
   - **Absent from every chart in both arms:** overlapping or clipped text, dual axes, 3-D, truncated or log-scale bars, rainbow or off-centre colour maps, days or months out of order, and colours that collapse under colour blindness.
   - **Small text, on all 20 charts.** The smallest text (sources and footnotes, 7 to 8.5 pt on an 8 in figure) becomes 5.3 to 6.9 pt when the chart fills a 6.5 in column. One reader called a 7.5 pt grey header "small and faint".
   - **Low contrast, on all 10 no-skill charts and 2 of 10 skill charts.**
     - No skill: secondary labels in muted grey at 3.96:1, white on orange at 4.21:1, and grey cell labels at 3.3 to 4.45:1.
     - Skill: status icons at 3.03:1, and white on mid-tone cells at 3.2 to 4.1:1.
   - **False positives in the first version.**
     - On four charts, 19 labels were flagged as "text across a line", but every one sat on an opaque box or bar that hides the line.
     - Two charts were flagged for "no colour scale" when they had hand-drawn gradient strips instead of matplotlib colorbars.
     - **The fix:** the line check now counts only line pixels that show in the render (it re-renders without the lines and compares), and a monotonic ramp strip counts as a colour scale. Five of the six false positives are gone and the planted-set results are unchanged.
     - On the no-skill refund chart, the label box leaves a sliver of the reference line showing beside "4.0%". The check still flags it, and that flag is correct.
     - One false positive remains: "bars not sorted" on a side panel whose rows follow the main panel.
   - **A borderline case.** The knockout boxes hide the line, but readers still stumbled there. On both refund charts, a reader remarked on the reference line "vanishing" or "broken up" behind the value labels. The first version's geometric flag pointed at a real if minor placement problem, which the pixel check now passes.
3. **The cold readers got the known story from 18 of 20 charts, 9 in each arm.**

   | | full | partial | missed | wrong |
   |---|---|---|---|---|
   | no skill (10 charts) | 9 | 1 | 0 | 0 |
   | dataviz skill (10 charts) | 9 | 1 | 0 | 0 |

   Both partials are the correlation matrix (t10). Both authors chose a narrower point than the known story's three parts (churn risk's drivers, and discount rate unrelated), and the readers took that framing. Readers reported high confidence on 18 charts and medium on 2.
4. **What slowed the readers down was not the textbook defects.** The same few problems recur in both arms:
   - **Numbers on a basis the chart doesn't state, or that don't match its marks (11 of 20 charts, 5 no skill and 6 skill).**
     - A relative lift ("+17.6%") read as percentage points.
     - December averages compared with January averages.
     - "+47% in 2025" (full-year totals, unstated) beside a line that rose 60%.
     - "tripled in 2025" next to a two-year +203%.
     - "12×" without "median".
     - A heatmap cell labelled "orders per hour" that is a total over an unstated period.
     - Rounding that readers recomputed and found off: 585 against 587, 33× against 34×, −13% against −14%.
   - **Titles that claim more than the chart's own caveat allows (4 charts, 2 per arm).**
     - Both NPS charts put Public sector's −9 in the title while their own footnotes say moves under about ±10 points may be noise.
     - "No rise in refund requests" sits over an interval of −13% to +7%, which supports "no detectable rise".
   - **The claim is about a quantity that isn't plotted (both t06 charts).** The point is tickets per $1M of revenue, but the charts plot two indexed lines and leave the ratio to the text. A reader: "The number that matters ... appears only in the subtitle and isn't plotted."
   - **Emphasis set by a threshold rather than by the claim (both t01 charts).** Every category above the 4.6% average was coloured. Sports (4.8%) got the same weight as Smart Home (13.9%), which "read as seven problem categories rather than two", and three coloured bars have intervals crossing the line.
   - **Uncertainty only in a footnote.** On the skill's refund chart, Smart Home's 180-order base appears only in a column and the footnote, while its bar dominates the chart.
   - **An axis that disagrees with its labels.** On the skill's Likert chart, the neutral share straddles zero, so the pricing bar reaches about 69% on the axis but is labelled 59%. The chart without the skill avoided this by moving neutral to a side panel and dropping the axis.
   - **Lookup chores:**
     - hour ticks every three hours on a 24-column heatmap;
     - quarterly bars with no ticks;
     - reading values between log gridlines;
     - finding a pair in a half matrix.
   - **Questions about the analysis rather than the chart.** Is the churn score built from tickets, NPS and tenure, which would make its correlations circular? What caused the takeoff or the December jump? Is data with impossible values trustworthy?

5. **The readers' rubric grades,** given after they saw the stories (full table and every reader's one fix in `results/grades_summary.md`):

   | item (pass / partial / fail) | no skill | dataviz skill |
   |---|---|---|
   | form fits the question | 10 / 0 / 0 | 10 / 0 / 0 |
   | title states the finding | 9 / 1 / 0 | 9 / 1 / 0 |
   | names on the chart, not only in a legend | 8 / 2 / 0 | 8 / 2 / 0 |
   | honest scales | 10 / 0 / 0 | 9 / 1 / 0 |
   | colour does one job, survives colour blindness | 10 / 0 / 0 | 8 / 2 / 0 |
   | legible | 9 / 1 / 0 | 10 / 0 / 0 |
   | uncertainty and sample sizes | 5 / 1 / 0 (4 n/a) | 5 / 1 / 0 (4 n/a) |
   | context: units, period, source | 4 / 6 / 0 | 0 / 9 / 1 |
   | focus: nothing competes with the takeaway | 8 / 2 / 0 | 5 / 5 / 0 |

   - **The readers judged their own story calls more strictly than I did:** 8 full and 2 partial in each arm, where I gave 9 and 1.
   - **Form, titles, labels, scales and legibility pass almost everywhere in both arms.**
   - **The arms differ on context and focus.**
     - **Context:** none of the skill's charts names its source, and several omit the period. The skill's reference files never mention a source line; its anatomy offers a title, a caption and a table view, and its date ranges are interactive filters.
     - **Focus:** the skill's KPI tile, five saturated colours in the revenue-mix chart, green "significant lift" ticks and threshold colouring all drew focus marks.
     - With ten charts per arm, these differences are leads, not measured effects.
   - **The readers' own lists of their most common problems:**
     - missing time period or source (16 of 20 charts);
     - numbers whose basis isn't stated or that don't reconcile with the chart (6 of reader B's 10);
     - emphasis on something the title isn't about (4 of reader A's 10, 3 of reader B's);
     - essential facts left to the footnote (5 of reader A's 10).
   - **Every reader's one fix is about meaning, not styling.** Examples:
     - draw the interval on the headline bar;
     - colour a category only when its interval clears the average;
     - plot the ratio that is the finding;
     - show each change's interval, so the footnote stops undercutting the title;
     - state the date range, and whether cells are totals or an average week;
     - put "median" in the title;
     - mark the crossover;
     - grey out the channels the title doesn't name.

**What this says about frontier-model charts in late 2026.** Given a clear request and room to iterate, the model's unguided charts already meet most textbook standards. The bundled skill changed the styling more than the substance, and it brought dashboard idioms into analysis charts. The charts were only tested in the skill's secondary setting: static images for documents and decks, where the skill is written mainly for interactive HTML. What is left is semantic, so a linter cannot see it, and a cold reader found it:
- numbers whose basis isn't stated;
- titles that claim more than the chart's own uncertainty allows;
- a plotted quantity that isn't the one the claim is about;
- emphasis set by a threshold rather than by the claim;
- a missing period and source.

**Limits.**
- One run per arm, with one model.
- The chart makers had nothing else to do (124 and 140 tool calls for ten charts). Charts made in the middle of an analysis get less care, and the defects in the controlled set are closer to what hurried defaults produce.
- I planted the stories. The readers are the same model family as the makers.
- My story-match scoring was not blind to arm, although the takeaways it scores were written blind.

## What the four experiments say for a chart skill

1. **Colour can be computed, and the default palettes fail.**
   - matplotlib's default palette fails colour-blind readers at three series, Plotly's at four and Vega-Lite's at five.
   - A fixed, validated palette such as Okabe-Ito or Tol is a cheap fix.
   - Past two or three series, lightness can't separate colours, so identity has to come from labels, position or grey-plus-highlight.
2. **Defects that only show in the render are common, even for a careful author.**
   - Nine of ten deliberately designed first drafts had them.
   - Code checks for clipping and overlap flagged all nine. So: render, run the code checks, then look.
3. **A fresh critic catches what code can't.**
   - Seeing only the images, it named every planted defect, including the false title, the bars of means and the pies. It passed 8 of 10 clean charts, and its two objections were real.
   - A ranked problem list ending in a ship, fix-first or redo verdict kept its over-reporting out of the decision.
4. **With a frontier model, the remaining failures are about meaning, not form.**
   - A skill earns its keep with a short contract written before the chart: the claim, the quantity that shows it, the basis and period of every number, the source, and the uncertainty the claim must survive.
   - After rendering, check that the title's numbers come from the plotted values on the stated basis. Check that the claim survives the chart's own interval, and that emphasis falls only on what the title names. Then run a cold read and compare its takeaway and quoted numbers with the contract.
5. **A dashboard skill is the wrong base for analysis charts.**
   - The bundled `dataviz` skill made no measurable improvement here and brought dashboard habits with it: KPI tiles, a legend always shown, status icons, and no source line.
   - An analysis chart skill should be written for documents and decks, or keep the two modes apart.
6. **Code checks are a floor, and a reader is the judge.**
   - The first linter version raised six false positives out of sample. Render-based checks removed five, and the sixth narrowed to the one label where the line really does show.
   - Even so, a check that passes can pass something readers stumble on: a reference line masked behind its labels looked "broken" to both readers who saw the refund charts.
   - So keep measured thresholds for size, contrast and colour distance, and leave borderline calls to the cold read.
