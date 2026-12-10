---
name: data-visualization
description: "Choose, build and check a chart that reports data work, so a reader takes away its claim and reads its numbers on the right basis. Use when an analysis, memo, readout or deck needs a chart, or when reviewing a chart before it ships."
---

# Data visualization

A reader gives a chart a few seconds. They take away the comparison it makes most visible, and they read the numbers in its title on whatever basis they assume.

Agents already draw competent charts. In testing, the form and the scales were right on almost every chart, with or without a chart skill. What went wrong was meaning:
- numbers sat on an unstated basis (11 of 20 charts);
- the period or source was missing (16 of 20);
- titles claimed more than the chart's own interval allowed;
- colour fell on marks the claim did not name;
- one claim was about a ratio the chart never plotted.

So this skill writes down what the chart must say before any code, as a **contract**. Then it checks the **render** against the contract: with code first, then with a **cold read** by a reader who sees only the image.

## Two rules that hold at every step

- **Trace every number.** Each number in the chart's text is formatted in the chart script from the data the chart draws. The chart states each number's **basis**: the unit; percent or percentage points; mean, median or total; per what; over which period; on what n.
- **Judge the render.** Run every check on the image at the size the reader will see it. You know what the chart is meant to say, so you see that in it. In testing, nine of ten carefully built first drafts had defects that showed only in the render.

## Steps

### 1. Write the contract

Write it as the docstring of the chart script, so it travels with the chart:

```python
"""Chart contract
reader:      the ops lead, in a memo; document column, 6.5 in
question:    which product categories have the highest refund rates?
claim:       Smart Home has the highest refund rate, 13.9%, on only 180 orders
comparison:  each category's refund rate against the all-category rate, 4.6%
quantity:    refund rate by category: orders refunded within 30 days / orders
basis:       % of orders; n orders per category; 95% Wilson intervals; Q3 2025
source:      orders and refunds tables, 1 Jul to 30 Sep 2025
uncertainty: Smart Home's interval, 9.6 to 19.7%, clears every other category's
emphasis:    Smart Home
form:        (step 2)
"""
```

- **claim** is one sentence that states a finding, by the title rule in `data-writing`'s [copy.md](../data-writing/copy.md). It becomes the title. When `data-writing` step 4 listed the figure, the figure's sentence is the claim. A chart made for lookup gets a descriptive title, and its claim reads "none: reference".
- **quantity** is the quantity the claim is about. A claim about a ratio, a gap or a change plots that ratio, gap or change.
- **uncertainty** says whether the claim survives its interval. When it does not, rewrite the claim: "no detectable rise" in place of "no rise", or name only the groups whose intervals clear.
- **emphasis** lists the marks the claim names, and only those. A mark that crosses a threshold, such as "above average", earns colour only when its interval clears the threshold.
- With a frozen `study-plan.md`, a chart that compares the outcome across arms or segments waits for the freeze, as `study-design`'s blind line requires.

**Done when** every field but form is filled from the data, the claim survives its uncertainty, and emphasis names only what the claim names.

### 2. Choose the form

Look up the contract's comparison in [forms.md](forms.md). For each kind of comparison it gives the form, the least data the form needs, and the failure it invites. When the reader needs exact values, or the chart makes no claim, a table serves better than any chart.

Fill the form field with the form and the strongest alternative you rejected, with the reason: "sorted horizontal bars with intervals and a reference line; not a table, because the claim is about which bar stands out".

**Done when** the form field names the form and the rejected alternative, and the data meets the form's minimum.

### 3. Build it

Write one script that reads the data and saves the chart, with the defaults in [style.md](style.md):

- **Size.** Set the figure to its final width: 6.5 in for a document column, 10 in for a slide's content area. Then the point sizes in the script are the sizes the reader sees.
  - In matplotlib: `plt.subplots(figsize=(6.5, 4), layout="constrained")`, then `fig.savefig(path, dpi=200)`.
  - Leave out `bbox_inches="tight"`, because it changes the final size.
- **Words.** Write the title from the claim, a subtitle with the measure, unit, basis and period, and a source line, and place them with style.md's `frame`. Format every number in them from a variable.
- **Colour.** Draw every mark in grey first, then colour only the marks in the emphasis field.
- **Uncertainty.** Draw it on the marks the claim rests on.

**Done when** the script runs in one pass from the data to the image, and every result number in the chart's text is formatted from a variable.

### 4. Check the render

1. **Run the linter bundled with this skill:**

   ```bash
   uv run --with pandas <this skill's folder>/chartcheck.py chart.py --medium doc
   ```

   - **Options:** add a `--with` for each package the chart script imports, and use `--medium slide` for a slide.
   - **What it does:** it runs the script, inspects every figure the script saves as it is drawn, and exits non-zero on any fail.
   - **What fails:**
     - overlapping or clipped text;
     - text too small at the final size;
     - low contrast;
     - a bar axis that skips zero;
     - tick labels rounded off their ticks, such as 0%, 2%, 5%, 8% on steps of 2.5;
     - two value scales on one plot;
     - a rainbow or off-centre colour map;
     - colours that merge for colour-blind readers;
     - months or weekdays out of order.
   - **Libraries:** it covers matplotlib, seaborn and pandas. For any other library, export the image at its final size and check the same list by eye.
2. **Look at the image.** Look at it whole, then zoom into every crowded area. Your eye should land first on the contract's comparison.
3. **Run the contract checks:**
   - List every number in the rendered text with its basis and the value the script computed. Each number matches its mark at the same rounding, and the chart states its basis.
   - The claim survives the interval drawn on the chart.
   - Colour and annotations fall only on the marks in the emphasis field.
   - The chart plots the contract's quantity.
   - The unit, the period and the source are on the chart.
   - When the claim rests on a time window, re-render with the window widened, and again with the last period dropped. When it rests on a total, check the rate, and the reverse. If the claim changes, the title names the window or the measure.

**Done when** the linter exits 0, every warning is fixed or has its reason added to the contract, and every contract check passes.

### 5. Run a cold read

You know what the chart is meant to say, so a fresh reader judges it: an agent or a person who has not seen the script, the contract or the data.

1. Give the fresh reader the image files and this brief, and nothing else:

   > These charts go into a [document or deck] for [reader]. Look at each one as that reader would. For each chart, write:
   > 1. **Takeaway:** what you would tell a colleague after ten seconds.
   > 2. **Numbers:** each number you would quote, and what you take it to measure: the unit; percent or percentage points; mean, median or total; per what; which period.
   > 3. **Slowed down by:** anything you had to work out, recompute or hunt for.
   > 4. **Problems:** anything that would confuse or mislead this reader, or make the chart hard to read, most serious first.
   > 5. **Verdict:** ship, fix first, or redo.

2. Compare each answer with the chart's contract:
   - the takeaway states the claim, not a different or narrower one;
   - each quoted number carries the contract's basis.

   Each mismatch, and each problem ranked above minor, is a **finding**.

Keep the ranking and the verdict. When asked only to find problems, models report problems on almost every chart. A ranked list that ends in a verdict keeps the minor items out of the decision.

When no fresh reader is available, say so in the hand-off: the chart has not been cold-read.

**Done when** every chart has a verdict, and every finding is written down beside its chart.

### 6. Fix at the earliest broken step

Trace each finding to the earliest step it comes from, and fix it there:
- a wrong or narrower claim goes back to step 1;
- a wrong form goes back to step 2;
- a styling problem goes back to step 3.

Then run steps 4 and 5 again, with a new fresh reader. Gains from rounds of render and review flatten after about three, so after the third round, hand off what is still open.

**Done when** every verdict is ship and every takeaway matches its claim, or three rounds are done and the open findings go into the hand-off.

### 7. Hand off

- The image at its final size: PNG at 200 dpi, or SVG or PDF when the document takes vector images.
- The script, with its contract.
- The plotted data as a CSV beside the image.
- Alt text: the claim and two or three key numbers, formatted from the data.
- A note on each choice a reader may question: a cropped or log axis, excluded rows, smoothing.
- The cold-read verdict, the open findings, and what was not checked.

**Done when** each item exists, or the hand-off says why it does not.

## Shorter paths

- **A look for yourself while analysing:** steps 3 and 4.1 only.
  - A look that compares the outcome across arms or segments is logged in `analysis-log.md` as a look. Under a frozen plan, it waits for the freeze.
  - Before anyone else sees the chart, start at step 1.
- **Reviewing a chart someone else made:** run step 5 on the image first. Then write the contract the chart implies, and run the contract checks in step 4.
- **Several charts for one document or deck:**
  1. Write every contract first. Their claims, read top to bottom, should make the argument, as `data-writing` step 4 asks.
  2. Build them all.
  3. Give every image to one fresh reader, in one cold read.

## Sources

- **The contract** follows the chart contract in OpenAI's [visualize-data](https://github.com/openai/plugins/blob/main/plugins/data-analytics/skills/visualize-data/SKILL.md) skill.
- **Fixing at the earliest broken step** follows Munzner's [nested model](https://www.cs.ubc.ca/labs/imager/tr/2009/NestedModel/NestedModel.pdf).
- **Text, axis and colour defaults** follow the ONS [chart guidance](https://service-manual.ons.gov.uk/data-visualisation/guidance/chart-text) and Paul Tol's [colour schemes](https://sronpersonalpages.nl/~pault/).
- **The failure list, the thresholds and the cold-read brief** come from experiments. In them, agents made, linted and cold-read charts with and without a chart skill.
