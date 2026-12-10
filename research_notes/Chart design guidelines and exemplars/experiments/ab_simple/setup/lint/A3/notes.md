# Q2 2026 trial-to-paid conversion by signup channel

## Chart type

A sorted horizontal bar chart laid out as a table with bars. There is one row per signup channel, ordered from the highest conversion rate to the lowest. Each row shows how many trials started and the trial-to-paid rate. Each bar carries a 95% confidence interval (Wilson score). A dashed line marks the rate across all channels (8.3%). The two channels the title names are blue and the rest are grey. The image is 6.5 × 3.35 in at 300 dpi, so it fits the memo's text column at 100%.

Why this form: the rates share a zero baseline and are compared by length, so bars suit them. Sorting puts the answer at the top. The Trials column and the error bars are there because channel sizes range from 140 to 4,800 trials, and the smallest channel is the top bar.

## Takeaway

**Referral and partner webinars convert free trials to paid plans best: 13.2% and 17.9%, against 8.3% across all channels.**

- **Referral's lead is solid.** It converts at 1.6× the all-channel rate on 1,250 trials. Its interval (11.4–15.2%) sits clear of every channel below it.
- **Partner webinars is promising but not proven.** Its rate rests on only 140 trials (25 paid), so its interval is wide (12.4–25.0%). That is still credibly above the four big channels, but it can't be told apart from referral.
- **The rest:**
  - Email (9.0%) and organic search (8.8%) sit at about the average.
  - Paid search (7.6%) is a little below it.
  - Social ads converts worst (5.0%, about 60% of the average), even though it brings in 18% of trials.
- Together, referral and webinars are 9% of trials (1,390) but 16% of paid plans (190 of 1,214).

## Data and rebuild

- Source: `data/trial_conversion.csv`, which comes from the signups and billing tables.
  - Trials are those started from 1 Apr to 30 Jun 2026.
  - Paid means the trial became a paid plan within 30 days of starting.
  - Across all channels, 1,214 of 14,690 trials became paid.
- To rebuild the chart, run `uv run --with matplotlib --with pandas python chart.py`.
