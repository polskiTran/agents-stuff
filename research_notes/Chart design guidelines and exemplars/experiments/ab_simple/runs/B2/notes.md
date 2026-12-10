# Trial conversion by signup channel, Q2 2026

## Chart type

A sorted horizontal bar chart. Each bar is one signup channel's trial conversion: the share of free trials started 1 Apr to 30 Jun 2026 that became a paid plan within 30 days of starting.
- Black lines are 95% confidence intervals.
- A dashed line marks the overall rate.
- The two channels the takeaway names are blue, and the rest are grey.

## Takeaway

Partner webinars and referral convert the highest share of trials to paid: 17.9% of 140 trials and 13.2% of 1,250 trials.
- Both intervals sit above every other channel's interval and above the 8.3% overall rate. Partner webinars runs 12.4 to 25.0%, referral 11.4 to 15.2%, and the highest other upper bound is email's 10.4%.
- The two intervals overlap each other, so the data do not say which of the two converts better.
- The partner webinar rate rests on 25 paid trials.

## Alt text

`chart.py` prints this from the same variables as the chart:

> Bar chart of the share of free trials started 1 Apr to 30 Jun 2026 that became a paid plan within 30 days, by signup channel. Partner webinars (17.9% of 140 trials) and referral (13.2% of 1,250) convert best: their 95% intervals overlap each other and sit above every other channel's. The overall rate is 8.3%; social ads is lowest at 5.0%.

## Choices a reader may question

- **Rate, not count.**
  - Ranked by paid customers, the order changes. Organic search brought in 422 of the 1,214 paid trials, paid search 296, and partner webinars 25 (2.1%).
  - The title states the measure as a share of trials, and each row prints its trials and paid counts.
  - If the memo argues for moving budget, say this in the text.
- **Intervals.**
  - These are 95% Wilson intervals for a proportion. They treat each channel's Q2 trials as a sample of how that channel converts.
  - I used Wilson because one channel has only 25 conversions.
  - If partner webinar trials came from a few events, the real uncertainty is wider than drawn.
- **Overall rate.** It is pooled across all six channels (1,214 paid of 14,690 trials), so it is weighted by trials. It is not the mean of the six channel rates, which is 10.2%.
- **Colour.** Email (9.0%) and organic search (8.8%) sit above the overall line, but their intervals include 8.3%, so they stay grey. The subtitle says what blue means.
- **Social ads.** At 5.0% (4.2 to 5.9%), it is the only channel clearly below the overall rate. It is not highlighted, because the chart answers which channels convert best. If the memo needs this point, give it its own sentence.
- **Labels.** Each value sits inside the base of its bar, because the interval lines cross the bar ends. The axis runs to 30% only to hold the partner webinar interval label, and its ticks stop at 25%.
- **30-day window.**
  - The brief defines paid as becoming a paid plan within 30 days of starting.
  - The last window closed 30 Jul 2026, so I treated the counts as complete.
  - I could not check when the data was pulled.

## Checks and cold read

- **Linter.** The skill's `chartcheck.py --medium doc` gives 0 fail and 0 warn.
- **Number check.** Every number on the chart traces to `data/trial_conversion.csv` at one-decimal rounding.
- **Built-in asserts.** The script stops if the claim stops holding, or if the two named intervals stop overlapping.
- **Cold read.** Three rounds, each by a new reader who saw only the image. All three said ship, and each round's takeaway matched the claim.
  - **Round 1 findings, all fixed:**
    - The title led with its least certain number. It now gives each named channel's trial count.
    - Nothing showed that the 30-day window had closed. The source line now says so.
    - The chart showed rates without volume. Each row now prints its paid count.
    - Blue was not explained. The subtitle now explains it.
    - The 5.0% label crowded the dashed line, and the source text was small.
  - **Round 2 findings, all fixed:**
    - The chart did not say that partner webinars and referral cannot be told apart. The subtitle now says their intervals overlap.
    - The 17.9% label floated far from its bar. Values moved into the bars, and the two named intervals print their ends.
    - The count labels were 7.5 pt. They are now 8 pt.
    - The dashed line hid interval ends near 8.3%. It is now drawn under the intervals.
  - **Round 3, all minor and still open:**
    1. Someone skimming may still quote 17.9% as a firm figure. The reader suggested putting the 12 to 25% range in the title. I left it out: the title would pass 15 words, and the range is printed beside the bar.
    2. "Black lines" next to "the two blue intervals" read as a contradiction. After round 3 I changed it to "Those on the blue bars overlap". I checked the new wording with the linter and on the render, but no fresh reader has seen it.
    3. The grey intervals have no printed ends. Email, organic search and paid search all include 8.3%, which the reader has to judge by eye.
    4. The text looks small next to 10 to 11 pt memo body text. The subtitle, ticks and counts are 8 pt and the source is 7.5 pt at the final size, which meets the skill's minimum sizes.

## Not checked

- **Time window.** Only Q2 totals were given, so I could not widen the window or drop the last month.
- **Webinar events.** I could not check whether the 140 partner webinar trials cluster in a few events.
- **Pull date.** I could not check when the billing data was pulled.

## Files

- `chart.png`: 6.5 × 4.5 in at 200 dpi (1300 × 900 px), for the 6.5 in column.
- `chart.py`: the script, with the chart contract as its docstring. Run it with `uv run --with matplotlib --with pandas python chart.py`.
- `chart_data.csv`: the plotted rates and interval ends, in %.
