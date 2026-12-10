# Trial-to-paid rate by signup channel, Q2 2026

## Chart type

Sorted horizontal bar chart of the trial-to-paid rate by signup channel. Each bar has a 95% confidence interval (Wilson), and a dashed reference line marks the all-channel rate. The two channels the claim names are blue; the rest are grey. Each row label carries the channel's trials and paid plans.

- Not a table: the claim is about which two bars stand clear of the rest.
- Not dots on a cropped axis: the rates sit near zero, and a bar's length from zero is the rate.

## Takeaway

Partner webinars and referral convert free trials to paid plans at the highest rates: 17.9% of 140 trials and 13.2% of 1,250. Both intervals sit above every other channel's (the next highest upper end is email's, 10.4%), and above the 8.3% all-channel rate.

The 4.7-point gap between the two is not statistically significant (pooled two-proportion z = 1.5, p = 0.13), so the chart does not rank webinars above referral. Referral's rate rests on nine times as many trials.

Title on the chart: "Partner webinars and referral convert best: 17.9% of 140 trials and 13.2% of 1,250".

## Files

- `chart.png`: 6.5 × 4.4 in at 200 dpi, sized for the memo's text column. Drop it in at 100%.
- `chart.py`: reads `data/trial_conversion.csv` and writes the chart. The chart contract is its docstring. Run it with `uv run --with matplotlib --with pandas python chart.py`.
- `chart_data.csv`: the plotted rates and interval ends, plus the all-channel row.

## Alt text

Bar chart of the trial-to-paid rate by signup channel, trials started 1 Apr to 30 Jun 2026. Partner webinars and referral convert best: 17.9% of 140 trials and 13.2% of 1,250, against 8.3% across all channels. Partner webinars' 95% interval runs 12.4 to 25.0%; social ads is lowest at 5.0%.

## Choices a reader may question

- **Rate, not volume.** By paid plans, the order changes: organic search leads with 422 and partner webinars is last with 25. That is why the title names the rate ("17.9% of 140 trials").
- **The 8.3% all-channel rate is pooled:** 1,214 paid plans out of 14,690 trials. It is not the average of the six channel rates, which would be 10.3%.
- **Social ads is not highlighted,** even though it is detectably the lowest (5.0%, interval 4.2 to 5.9%). The question was which channels convert best. If the memo needs that point, its text can carry it.
- **The source line says the last 30-day windows closed 30 Jul 2026.** That date follows from your definition of `paid` (within 30 days of starting) and the last start date. It is not a data pull date; see "Not checked".

## Cold read

Three rounds, each with a fresh reader who saw only the image. In every round, the reader's takeaway matched the claim, and every number they quoted had the right basis.

| Round | Verdict | Main finding | Fix |
| --- | --- | --- | --- |
| 1 | fix first | The title gave 17.9% as firmly as 13.2%, in the reverse of the chart's order. Nothing said whether late-June trials had their full 30 days. | Title rewritten in chart order, with each channel's trials. Paid counts added to the row labels. 30-day window date added. Intervals drawn over the reference line. |
| 2 | ship | A skimming reader may still conclude that webinars converts best. | Subtitle sentence added saying the two can't be ranked. |
| 3 | fix first | The new subtitle sentence dropped a noun ("intervals"). | Sentence replaced with the test result, which the script computes and checks. |

**The final subtitle wording was changed after round 3 and was not cold-read again.**

Open findings:

1. **A ten-second reader may still quote "webinars converts best, at 17.9%".** The tie is stated in the grey subtitle, not in the title. All three readers caught it themselves, but each flagged the risk. The memo text next to the chart can say it again.
2. **The 17.9% label is far from its bar.** It sits past its whisker near the 25% gridline. Readers took a moment to confirm it labels the bar, but none misread it.
3. **Email, organic search and paid search all have intervals that cross the 8.3% line.** The chart doesn't say so in words, and readers had to zoom to see it. Annotating those channels would put text on marks the claim doesn't name.
4. **Secondary text is 8 pt, and the source line is 7 pt** (the style guide's document sizes). That is fine in print but small if the memo is read on a laptop at page width.

## Not checked

- **Data pull date.** The CSV doesn't record when it was pulled. If it was before 30 Jul 2026, late-June trials hadn't had their full 30 days, and every rate is understated by a different amount per channel.
- **Round trial counts.** All the counts are round (140; 1,250; 1,900; 4,800; 3,900; 2,700), while the paid counts are not. If the export rounded them, the rates shift slightly. Webinars could move from 17.4% to 18.5% if 140 is rounded to the nearest 10. The claim holds either way.
- **Other time windows.** The data holds one total per channel for the quarter, so the claim couldn't be re-checked on a wider window or with June dropped.
