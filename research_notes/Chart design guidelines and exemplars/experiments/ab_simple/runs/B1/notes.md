# Trial-to-paid rate by signup channel, Q2 2026

## Chart type

Sorted horizontal bar chart of the trial-to-paid rate for each signup channel, with:
- 95% Wilson confidence intervals drawn as error bars;
- a dashed reference line at the all-channel rate;
- referral and partner webinars in blue (the two channels the title names), the rest in grey.

Not a dot plot on a cropped axis: the rates sit near zero (5 to 18%), so a bar's length reads as its rate. Not a table: the point is which two bars stand clear of the rest.

## Takeaway

Referral converts 13.2% of its trials to a paid plan within 30 days, against 8.3% across all channels. That rate rests on 1,250 trials, and its whole 95% interval (11.4 to 15.2%) sits above 8.3%.

Partner webinars' rate is higher, 17.9%, but it rests on 140 trials (25 paid). Its interval (12.4 to 25.0%) also sits wholly above 8.3%, and both channels clear every other channel's interval. The two intervals overlap, so the data cannot say whether webinars convert better than referral.

Title on the chart: "Referral's trial-to-paid rate is 13.2%, against 8.3% overall; partner webinars, 17.9% on 140 trials".

## Files

- `chart.png`: 6.5 x 4.4 in at 200 dpi (1300 x 880 px), sized for the memo's 6.5 in column. Insert it at 100% width.
- `chart.py`: the script, with the chart contract as its docstring. Run: `uv run --with matplotlib --with pandas python chart.py`.
- `chart_data.csv`: the plotted data (trials, paid, rate, CI low and high, in %), written by the script.

## Alt text

Bar chart of the share of free trials that became a paid plan within 30 days, by signup channel, for trials started 1 Apr to 30 Jun 2026. Referral converts 13.2% of 1,250 trials and partner webinars 17.9% of 140, against 8.3% across all channels; social ads is lowest at 5.0%. The 95% confidence intervals of the top two overlap each other but clear every other channel.

## Choices a reader may question

- **Axis:** linear, from zero, ending at 26.5%, just past the widest error bar. No rows are excluded.
- **Intervals:** Wilson rather than the normal approximation, because webinars have 25 conversions in 140 trials.
- **Reference line:** the pooled rate, 1,214 paid of 14,690 trials, so it is weighted by trials. It is not the mean of the six channel rates (10.2%). It includes each channel itself. Against all other channels, referral's gap is 5.4 points rather than 4.9; the direction is the same.
- **Rate, not count:** by count of paid plans, the order changes. Organic search brings the most (422, 35% of 1,214), paid search 296, and webinars the fewest (25, 2%). The title names the measure, so it cannot be read as a count.
- **Title order:** the title leads with referral, the better-supported rate, and gives webinars' rate with its base. CIs are printed only under the two rates the title names.

## Checks

- **Linter:** the skill's `chartcheck.py --medium doc` exits 0, with no fails and no warnings.
- **Contract checks:** pass.
  - Every number in the chart's text is formatted from the data and matches its mark at one decimal.
  - The claim survives the drawn intervals.
  - Colour falls only on the two named channels.
  - The unit, the period and the source are on the chart.
  - The script asserts that both named channels' intervals clear 8.3% and every other channel's interval, so a data change that breaks the claim stops the build.

## Cold read: three rounds, each by a fresh reader who saw only the image

In all three rounds the reader's takeaway matched the claim, and every number they quoted carried the right basis (pooled, % of trials, Q2 2026 trials, 30 days).

| Round | Title | Verdict | Changed after it |
| --- | --- | --- | --- |
| 1 | "Partner webinars and referral convert 17.9% and 13.2% of trials to paid, against 8.3% overall" | fix first | title reordered to lead with referral; paid counts added to each row; CI printed under the two named rates; "error bars" and "within 30 days of starting" in the subtitle |
| 2 | "Referral and partner webinars convert 13.2% and 17.9% of trials to paid, against 8.3% overall" | fix first | claim rewritten so webinars' rate carries its base and is not given equal billing |
| 3 | the current title | fix first (small, text-only) | none: the skill hands off after three rounds |

## Open findings from round 3, most serious first

These suggested fixes have not been applied or cold-read.

1. **Webinars carry the same visual weight as referral:** same blue, bold label, top row and title, though their rate rests on 25 conversions. The caveat is only implied by "on 140 trials". Suggested fix: give the interval in the title in place of the base, as a plain record does: "Referral's trial-to-paid rate is 13.2%, against 8.3% overall; partner webinars 17.9%, CI 12.4 to 25.0%" (15 words).
2. **The colour rule is not explained.** The reader asked why email, at 9.0%, is grey. Suggested fix: add to the subtitle "Blue: channels whose whole CI is above the all-channel rate."
3. **The area around the 8.3% line is crowded.** The grey channels' error-bar ends meet the line there, and their CIs are not printed. Paid search's upper end, 8.5%, sits just right of the line. The claim does not rest on these channels, and `chart_data.csv` has their intervals.
4. **Social ads is not called out.** All three readers raised it: 5.0% on 2,700 trials, with its CI (4.2 to 5.9%) wholly below 8.3%. It is left out on purpose, because the chart answers "which channels convert best". Suggest one sentence in the memo's text.
5. **Volume is shown as text, not visually.** Round 2 raised this. Where paid plans come from is a different question; a second chart would answer it.

## Not checked

- **Window sensitivity:** the CSV has one row per channel and no dates, so the chart could not be re-rendered with the window widened or the last period dropped.
- **Complete 30-day window:** the trial-to-paid rate assumes conversions were counted through 30 Jul 2026, so late-June trials had their full 30 days. The CSV cannot confirm this.
- **The memo's own template:** the chart has not been viewed in it. The script uses Helvetica Neue and falls back to Helvetica, Arial, then DejaVu Sans. Another font changes text widths, so re-run the linter if it is rendered on another machine.
