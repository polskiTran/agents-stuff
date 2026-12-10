# Q2 2026 trial-to-paid conversion by signup channel

## Chart type

A dot plot with confidence bands, laid out as a table-chart:

- **Rows:** one per channel, sorted by conversion rate.
- **Dot:** the channel's trial-to-paid rate.
- **Band:** the rate's 95% confidence range (Wilson score interval).
- **Right-hand columns:** the exact rate ("Converted") and the trial count.
- **All channels row:** 8.3%. Its rate is the dashed reference line that runs up through the plot.

Two channels are highlighted in blue: those whose whole 95% range sits above the all-channels rate. `chart.py` computes that rule from the data, so the highlight is not picked by hand. The title, subtitle (metric, dates, 30-day window), legend and footnote (interval method, source) let the chart stand on its own.

The output is 6.5 × 3.7 in at 300 dpi, sized for the memo's text column at 100%. Body text is 9 pt and the title is 12 pt.

Why not plain bars: bars of point estimates would make webinars' 17.9% look as solid as organic search's 8.8%. But webinars has 34× fewer trials. The bands show that difference in certainty.

## Takeaway

**Referral (13.2%) and partner webinars (17.9%) convert free trials to paid plans best.** They are the only channels that clearly beat the 8.3% average. Email, organic search and paid search sit near the average (7.6% to 9.0%). Social ads converts worst at 5.0%.

Caveat: partner webinars' lead rests on just 140 trials (25 paid), about 1% of Q2 trials. Its true rate could plausibly be anywhere from 12% to 25%. That overlaps Referral's 11% to 15%, so the data shows both channels beat the average but does not show that webinars beats referral.

## Data

`data/trial_conversion.csv`, from the signups and billing tables:

- `trials`: free trials started 1 Apr to 30 Jun 2026.
- `paid`: how many of those trials became a paid plan within 30 days of starting.

All channels: 1,214 paid of 14,690 trials.

Reproduce: `uv run --with matplotlib --with pandas python chart.py`
