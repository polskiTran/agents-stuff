# Grades: review-2a

## chart-01.png

- **Dataset:** 1 (refund rates by category)
- **Story:** full. My takeaway named women's apparel (8.9% on 9,400 orders) as the solid finding and said Smart Home's 13.9% rests on only 180 orders.
- **Rubric:**
  1. form: pass
  2. title: pass
  3. labels: pass
  4. scales: pass
  5. colour: pass
  6. legible: partial (the gray bars' value labels sit on the 4.6% line and blank it out)
  7. uncertainty: pass
  8. context: partial (no time period)
  9. focus: partial (orange means "point estimate above 4.6%", so Sports and Furniture, whose intervals straddle the line, share the highlight with the real outliers)
- **Fix:** Colour a category orange only when its 95% interval clears the 4.6% average, so the highlight lands only on categories that are reliably high.

## chart-02.png

- **Dataset:** 7 (NPS by segment)
- **Story:** full. I had both drops (-12, -9) and the +3 to +6 gains. My extra caveat, that only Enterprise EMEA's drop clears noise, came from the chart's footnote and doesn't contradict the story.
- **Rubric:**
  1. form: pass
  2. title: pass
  3. labels: partial (2024 and 2025 dots are told apart only by the legend; the right-hand number column helps)
  4. scales: pass
  5. colour: pass
  6. legible: pass
  7. uncertainty: partial (the footnote gives only a 204-807 respondent range and a 9-14 point threshold, with no per-segment intervals, and its verdict that Public sector's -9 is noise doesn't show in the title)
  8. context: partial (no source)
  9. focus: pass
- **Fix:** Show each segment's change with its own 95% interval, so the chart itself shows which moves are real; today a footnote undercuts the title.

## chart-03.png

- **Dataset:** 9 (orders by day and hour)
- **Story:** full. I had the weekday 12-2 pm peak, the Sunday 7-10 pm peak and near-zero nights.
- **Rubric:**
  1. form: pass
  2. title: pass
  3. labels: pass
  4. scales: pass
  5. colour: pass
  6. legible: pass
  7. uncertainty: n/a (counts, not a sample)
  8. context: partial (no date range, so I can't tell a single week from an average)
  9. focus: pass
- **Fix:** State the date range and whether cells are totals or an average week, so readers know whether 435 is one busy Sunday or a regular pattern.

## chart-04.png

- **Dataset:** 3 (order values by segment)
- **Story:** partial. I had the medians ($37, $99, $1,232) and Enterprise's 40 orders, but my takeaway left out the right skew and Enterprise's very wide spread; those only made it into my notes.
- **Rubric:**
  1. form: pass
  2. title: partial ("12x" and "3x" are median ratios but the title doesn't say so, and 3x is really 2.7x)
  3. labels: pass
  4. scales: pass
  5. colour: pass
  6. legible: pass
  7. uncertainty: pass
  8. context: partial (no time period)
  9. focus: pass
- **Fix:** Say "median" in the title and name the spread, e.g. "The median Enterprise order ($1,232) is 12x SMB's, but its 40 orders range from about $150 to $10k".

## chart-05.png

- **Dataset:** 8 (survey statements)
- **Story:** full. I had majority agreement on the other statements and pricing as the outlier, with 59% disagreeing.
- **Rubric:**
  1. form: pass
  2. title: pass
  3. labels: partial (the five response levels, including strongly vs somewhat, are named only in the legend; the end labels carry the totals)
  4. scales: partial (the axis includes half the neutral share, so pricing's 59% disagree bar reaches about 69% on the axis)
  5. colour: pass
  6. legible: pass
  7. uncertainty: pass
  8. context: partial (no survey date or source)
  9. focus: pass
- **Fix:** Move "Neither" into its own column at the side, so the disagree and agree bars start at zero and the axis matches the labels.

## chart-06.png

- **Dataset:** 4 (A/B test)
- **Story:** full. I had B winning with no change in refunds, A showing nothing and C breaching the guardrail, though in relative terms (+18%, +35%); I got the 0.7-point lift only by working it out from the footnote.
- **Rubric:**
  1. form: pass
  2. title: pass
  3. labels: pass
  4. scales: pass
  5. colour: partial (the green and red status colours clash under red-green colour blindness; the text labels and icons rescue it)
  6. legible: pass
  7. uncertainty: pass
  8. context: partial (no test dates or source)
  9. focus: partial (C's green "Significant lift" reads as a second winner until you reach its red guardrail)
- **Fix:** Draw the guardrail limit on the refund panel, so readers can see what "breached" means and how close A comes.

## chart-07.png

- **Dataset:** 5 (revenue by channel)
- **Story:** full. I had Social rising from 5% to 22% and Paid search falling from 33% to 18%.
- **Rubric:**
  1. form: pass
  2. title: pass
  3. labels: pass
  4. scales: pass
  5. colour: pass
  6. legible: pass
  7. uncertainty: n/a (actual revenue, not a sample)
  8. context: pass
  9. focus: pass
- **Fix:** Mark the Q3 2025 crossover with a dot and a quarter label, and point the annotation at it, so finding it doesn't take tick-counting.

## chart-08.png

- **Dataset:** 2 (weekly active users by region)
- **Story:** full. I had Southeast Asia tripling from early 2025 and North America still the largest but flat (-4%). I didn't mention that Southeast Asia is now third or that the rest grew slowly.
- **Rubric:**
  1. form: pass
  2. title: pass
  3. labels: pass
  4. scales: pass
  5. colour: pass
  6. legible: pass
  7. uncertainty: n/a (user counts, not a sample)
  8. context: partial (no source)
  9. focus: partial (the oversized 1.48M total is the loudest thing on the page, though the story is Southeast Asia)
- **Fix:** Shrink the 1.48M total tile (or move it below the panels) so Southeast Asia's panel is the first thing the eye lands on.

## chart-09.png

- **Dataset:** 10 (customer metric correlations)
- **Story:** partial. I had churn's links to tickets, NPS and tenure, and discount's lack of links, but I missed the tenure-spend-sessions cluster and didn't state the tickets-NPS link (-0.56).
- **Rubric:**
  1. form: pass
  2. title: partial (it covers churn only; the strongest link, tenure-spend at 0.71, and the engagement cluster go unmentioned)
  3. labels: pass
  4. scales: pass
  5. colour: pass
  6. legible: pass
  7. uncertainty: pass
  8. context: partial (no source, and no date beyond "last 90 days" for support tickets)
  9. focus: partial (the darkest cell, tenure-spend 0.71 at top left, draws the eye first but isn't in the title)
- **Fix:** Retitle to cover both blocks, e.g. "Tenure, spend and sessions rise together; more support tickets go with lower NPS and higher churn risk".

## chart-10.png

- **Dataset:** 6 (revenue and support tickets)
- **Story:** full. I had tickets moving in step with revenue through 2024 and tickets per $1M climbing from about 410 to 587 in 2025.
- **Rubric:**
  1. form: pass
  2. title: pass
  3. labels: pass
  4. scales: pass
  5. colour: pass
  6. legible: pass
  7. uncertainty: n/a (actual counts, not a sample)
  8. context: pass
  9. focus: pass
- **Fix:** Plot tickets per $1M of revenue as a small panel under the index lines, since that ratio is the finding and it appears only in the subtitle.

## Most common problems

1. **Missing context (8 of 10).** Charts 01, 03, 04, 05, 06 and 09 have no time period; charts 02, 05, 06, 08 and 09 have no source. Only 07 and 10 give units, period and source.
2. **Emphasis off the takeaway (4 of 10).** The loudest element isn't the story: seven orange bars where two matter (01), C's green "win" (06), the giant 1.48M tile (08), and the darkest matrix cell, which the title skips (09).
3. **Essential facts left to the footnote or subtitle (5 of 10).** I had to read the small print to get the story right in five charts: the noise verdict that undercuts the title (02), why the axis disagrees with the labels (05), the base rates behind the relative lifts (06), what the headline figures measure (08), and the tickets-per-$1M ratio that is the actual finding (10). This comes from my cold-read notes, not from a single rubric line.
