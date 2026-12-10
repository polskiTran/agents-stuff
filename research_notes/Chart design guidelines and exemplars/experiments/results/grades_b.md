# Grades: review-2b

## chart-01.png

- **Dataset:** 3 (order values by segment)
- **Story:** full. The medians ($37 / $99 / $1,232), the 40-order enterprise caveat and the wide enterprise spread all came through. The skew only came through implicitly, via the medians and log scale.
- **Rubric:**
  1. form: pass
  2. title: pass (though 1,232 ÷ 37 ≈ 33, not the stated 34×)
  3. labels: pass
  4. scales: pass (log scale stated in the subtitle)
  5. colour: pass
  6. legible: pass
  7. uncertainty: pass (n per segment, and every order is drawn)
  8. context: partial — no time period or source
  9. focus: pass
- **Fix:** Add the date range and data source to the footnote.

## chart-02.png

- **Dataset:** 8 (survey statements)
- **Story:** full. Pricing as the outlier, with 59% disagreeing, was the first thing I took away. One detail is blurred: the chart rounds "trust" to 50% (its segments sum to 51), so you can't see that five statements have majority agreement.
- **Rubric:**
  1. form: pass
  2. title: pass
  3. labels: partial — the four agreement levels are named only in the legend (it's ordered to match the bars, so it costs little)
  4. scales: pass
  5. colour: pass
  6. legible: pass
  7. uncertainty: pass (1,240 respondents)
  8. context: partial — no survey date, which matters for "new pricing"; the source is a bare file name
  9. focus: pass
- **Fix:** Say in the subtitle when the survey ran relative to the pricing change.

## chart-03.png

- **Dataset:** 4 (A/B test)
- **Story:** full. B wins, A does nothing, and C breaks the refund guardrail. The chart gives only relative changes (+17.6%, +35%), so the absolute moves (+0.7 points, refunds 1.45% → 1.95%) never appear.
- **Rubric:**
  1. form: pass
  2. title: pass ("no rise" is really "no detectable rise", since the interval runs −13% to +7%)
  3. labels: pass
  4. scales: pass
  5. colour: pass
  6. legible: pass
  7. uncertainty: pass
  8. context: partial — no test dates, and nothing says the change is relative rather than percentage points
  9. focus: pass
- **Fix:** Label the axis "relative change vs control" and print the absolute rates beside the relative ones (e.g. B's conversion 4.19% → 4.92%, C's refunds 1.45% → 1.95%).

## chart-04.png

- **Dataset:** 2 (weekly active users by region)
- **Story:** full. The tripling during 2025, the flat North America and the slow other regions all came through. "Now third-largest" only came through as "catching South Asia".
- **Rubric:**
  1. form: pass
  2. title: pass
  3. labels: pass
  4. scales: pass (zero baseline)
  5. colour: pass
  6. legible: pass
  7. uncertainty: n/a
  8. context: pass
  9. focus: pass (though the +203% beside the line is a two-year change while the title says "in 2025")
- **Fix:** Label Southeast Asia's 2025 move (about 70k → 210k, now third-largest) instead of the two-year change, so the number matches the title.

## chart-05.png

- **Dataset:** 5 (revenue by channel)
- **Story:** full. Social's rise from 5% to 22% and paid search's fall from 33% to 18% are the title and came through word for word.
- **Rubric:**
  1. form: pass (the two story series sit on the fixed top and bottom edges)
  2. title: pass
  3. labels: pass
  4. scales: pass
  5. colour: partial — five equally strong hues. Simulated deuteranopia turns Paid search and Email into near-identical greys (ΔE00 ≈ 5) and Direct and Affiliates into similar olives (≈ 8); stack position and the right-hand labels rescue it
  6. legible: pass
  7. uncertainty: n/a
  8. context: partial — no source
  9. focus: partial — Direct's big orange block is the heaviest shape on the chart, and the three middle channels pull as hard as the two in the title
- **Fix:** Grey out Direct, Email and Affiliates so only Social and Paid search carry colour. That fixes the focus and the colour-blind clashes together.

## chart-06.png

- **Dataset:** 9 (orders by day and hour)
- **Story:** partial. Both peaks came through, but "nights near zero" didn't. The colour ramp starts at light blue rather than white, so near-empty night cells read as low but real traffic.
- **Rubric:**
  1. form: pass
  2. title: pass
  3. labels: pass (hour ticks only every three hours, so the peak hours have to be counted)
  4. scales: pass
  5. colour: pass
  6. legible: pass
  7. uncertainty: n/a
  8. context: fail — no date range or source, and the key says "orders per hour" while the footnote says each cell counts every order in its slot
  9. focus: pass
- **Fix:** State the date range (and source) and relabel the key as total orders in the slot over that range.

## chart-07.png

- **Dataset:** 1 (refund rates by category)
- **Story:** full. Smart Home's 13.9% on only 180 orders and Women's Apparel's 8.9% on a large base both came through.
- **Rubric:**
  1. form: pass
  2. title: pass
  3. labels: pass
  4. scales: pass (bars from zero)
  5. colour: pass
  6. legible: pass (the 4.6% line is broken behind the 4.3%, 4.0% and 3.2% labels; busy but readable)
  7. uncertainty: pass (refunds / orders for every bar; Smart Home's interval is in the footnote)
  8. context: partial — no time period or source
  9. focus: partial — seven blue bars spread the emphasis beyond the two categories the title names, and the thin-base Smart Home bar dominates
- **Fix:** Draw Smart Home's 10–20% interval on its bar, so its thin base shows where the eye lands instead of only in the footnote.

## chart-08.png

- **Dataset:** 6 (revenue and support tickets)
- **Story:** full. Tickets moved in step with revenue through 2024, then tickets per $1M climbed from about 411 to 587.
- **Rubric:**
  1. form: pass
  2. title: pass
  3. labels: pass
  4. scales: pass (indexed to 100 on a single axis)
  5. colour: pass
  6. legible: pass
  7. uncertainty: n/a
  8. context: partial — no source, and the subtitle doesn't say what its 47% and 20% compare (they fit full-year totals; Dec to Dec, the lines show about +70% and +20%)
  9. focus: pass
- **Fix:** Make the subtitle's 47% and 20% match the lines (Dec 2024 → Dec 2025), or say they compare full-year totals.

## chart-09.png

- **Dataset:** 7 (NPS by segment)
- **Story:** full. Eight segments up 3–6 points, Enterprise EMEA −12 and Public sector −9.
- **Rubric:**
  1. form: pass
  2. title: pass
  3. labels: partial — which dot is 2024 and which is 2025 is only in the key, and the value labels swap sides on the two falling rows
  4. scales: pass
  5. colour: pass
  6. legible: pass
  7. uncertainty: partial — respondent counts and a ±10-point rule of thumb are given, but no intervals, and by that rule the title's −9 Public sector drop could be noise
  8. context: pass
  9. focus: pass
- **Fix:** Show an interval on each change so readers can see which moves are real. As it stands, the footnote undercuts half the title.

## chart-10.png

- **Dataset:** 10 (customer metric correlations)
- **Story:** partial. "Discount is unrelated" and the support / NPS / churn links came through. The tenure–spend–sessions cluster didn't (only the side panel mentions it), and the churn-only title had me reading support tickets through churn rather than as going with lower NPS.
- **Rubric:**
  1. form: pass
  2. title: pass
  3. labels: pass (the column names sit on the diagonal: unusual, and it took a second look)
  4. scales: pass
  5. colour: pass
  6. legible: pass
  7. uncertainty: pass (n = 1,200), though the robustness check skips the 32 out-of-range churn scores
  8. context: partial — no date for the customer snapshot
  9. focus: partial — the strongest cell (tenure–spend +0.71) isn't about churn, and churn's values are split across a row and a column
- **Fix:** Pull churn risk's correlations into one sorted strip beside the matrix (support tickets +0.63 down to discount −0.02), so the title's comparison can be read in one place.

## Most common problems

1. **Missing context (8 of 10).** The time period and/or source is missing on charts 01, 02, 03, 05, 06, 07, 08 and 10. Chart-06 has neither and a mislabelled unit.
2. **Numbers whose basis isn't stated or that don't reconcile with the chart (6 of 10).** Relative change vs percentage points (03), a two-year label under an "in 2025" title (04), 47% and 20% where the lines show about +70% and +20% (08), "orders per hour" for slot totals (06), 34× where the medians give 33× (01), and segments summing to 51 under a 50% total (02).
3. **Emphasis on things the title isn't about (3 of 10).** All five channels are fully saturated (05), seven blue bars serve a two-category title (07), and the strongest cell isn't about churn (10).
