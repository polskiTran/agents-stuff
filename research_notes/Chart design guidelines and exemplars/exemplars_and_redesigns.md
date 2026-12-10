# Chart exemplars, before-and-after redesigns, and instructive failures

Notes for the chart skill in the data-skills pack. Every entry was checked on 2026-12-07/08 against the linked page, read from its public URL. Descriptions are paraphrases; numbers are the sources' own. Where the original chart sits behind a paywall or refuses automated reading, the entry rests on a named write-up that describes it, and says so. Pages that could not be read are listed at the end under "Not read".

Link check, 2026-12-08: all 58 links cited as sources returned HTTP 200 to a plain request. The only links in this file that did not return 200 are listed under "Not read": the Economist Medium post (timed out), two FlowingData posts, the Netflix post and the FT article (403), and an old Cochrane URL (404).

Each exemplar gives: publisher and date, chart form, the one comparison it makes, then **What it shows**, **Moves to copy**, and **Reproducible as a static chart?** Move tags in square brackets feed the counts in the synthesis.

Tag key: [TITLE] title or headline states the finding. [LABEL] direct labels or text annotations used as the key instead of a legend. [HIGHLIGHT] one series highlighted, the rest muted. [ANNOTATE] annotation of the key point, event or range. [ORDER] deliberate ordering of categories or panels. [SCALE] scale or transform chosen for the question (log, index, per cent of baseline, per capita, shares). [REFERENCE] reference line or baseline (zero, average, no effect, expected value, doubling time). [UNCERTAINTY] intervals, bands or ranges drawn. [RAW] raw data or the full distribution shown, not only a summary. [MULTIPLES] small multiples or panels. [COLOUR] colour with one consistent meaning (party, role, year, probability). [SOURCE] source or method stated with the chart. [DECLUTTER] removing backgrounds, markers, grids or an unneeded encoding.

---

## Excellent published charts, by chart job

### Takeaway

The charts that critics and practitioners hold up are mostly plain forms (line, dot, bar, heatmap, interval plot) made excellent by one or two deliberate moves: a scale that matches the question (log for growth, index or per cent of a baseline for unlike units), a drawn baseline that defines "normal", visible uncertainty, raw data instead of a bare average, or one highlighted series against muted context. All 25 exemplars below can be rebuilt as static charts with standard tools except the reader-prediction step of "You Draw It".

### Cited Findings

#### Change over time

**1. FT coronavirus trajectory chart (the "hairy chart")**: John Burn-Murdoch, Financial Times, March 2020 onward. Form: multi-line chart, log y-axis, x-axis aligned to an outbreak milestone. Comparison: how fast each country's deaths grew, read by slope. The FT original is paywalled and was not read; this entry rests on Eye magazine, Dezeen and Datawrapper.
- **What it shows.** Deaths (or cases) by country, with the x-axis counting days since a milestone (10 deaths in the original, later 3 average daily deaths) instead of calendar dates, so outbreaks that began at different times line up. The y-axis is logarithmic, so countries are compared by the slope of their lines — [Eye magazine, Paul Kahn, 2021](https://www.eyemagazine.com/feature/article/the-pandemic-that-launched-a-thousand-visualisations). The interactive version (early May 2020) drew every country as a grey hairline, lit up the US and UK by default, and let readers pick four more countries and switch scale, start date and per-capita values — [Eye](https://www.eyemagazine.com/feature/article/the-pandemic-that-launched-a-thousand-visualisations). The first chart was a rough R plot made for a colleague. It then moved to R plus Illustrator, and after a couple of weeks of 30 to 60 minutes of nightly hand-tuning, to d3, so that labels and annotations placed themselves on each update — [Dezeen interview, 19 May 2020](https://www.dezeen.com/2020/05/19/coronavirus-data-visulations-financial-times-interview-john-burn-murdoch/). The first version showed cumulative deaths. Daily new cases and deaths were added as the story shifted, and the cumulative charts were kept because readers asked for them back — [Dezeen](https://www.dezeen.com/2020/05/19/coronavirus-data-visulations-financial-times-interview-john-burn-murdoch/). Datawrapper called the FT's log-scale chart "an excellent one, with great annotations" — [Datawrapper, 12 Mar 2020](https://www.datawrapper.de/blog/weekly-chart-coronavirus-growth).
- **Moves to copy.** Align series on a common starting event when the question is "how fast after it began". Use a log scale when the question is growth rate. Draw all units in grey for context and highlight two to four. Annotate. Script the chart so it can be refreshed without hand edits. [SCALE] [HIGHLIGHT] [ANNOTATE]
- **Reproducible as a static chart?** Yes: a line chart with log y, x = days since threshold, grey context lines and a few coloured lines, in matplotlib or ggplot2. The sources do not say how the FT labelled its highlighted lines, so do not cite this chart as evidence for end labels.

**2. Warming stripes**: Ed Hawkins, Climate Lab Book, 22 May 2018. Form: a single row of coloured stripes, one per year. Comparison: each year's temperature against the location's own range.
- **What it shows.** Each stripe is one year's temperature, ordered from the earliest data to the present. Everything else is removed so the change reads at a glance. Each graphic has its own colour range, for example 1.35°C for the global stripes, and 7.6°C (dark blue) to 10.8°C (dark red) for Central England 1772–2017, with a data link under each — [Climate Lab Book](https://www.climate-lab-book.ac.uk/2018/warming-stripes/). A reader comment on the post asks what the neutral colour stands for — [same page](https://www.climate-lab-book.ac.uk/2018/warming-stripes/).
- **Moves to copy.** For a lay audience with one message, strip out everything that does not carry it. Use a diverging blue-to-red scale for cold-to-warm. Link the data. [DECLUTTER] [COLOUR] [SOURCE]
- **Caution for an analysis skill.** Colour ranges are set per location, so colours cannot be compared across graphics. No value can be read off, and the baseline is not on the chart. Pair it with a labelled anomaly chart.
- **Reproducible as a static chart?** Yes, trivially (a one-row heatmap with a diverging palette).

**3. CBC tourism rank chart**: Roberto Rocha, CBC, June 2018, analysed in a Datawrapper Weekly Chart, 20 Dec 2018. Form: rank line chart (bump chart). Comparison: China's rank among countries sending tourists to Canada, over time.
- **What it shows.** Rocha first tried a RAWGraphs bump chart that also encoded quantity as line width. It came out cluttered, so he dropped quantity, showed rank only, and drew curved lines. China's line is red and carries the single statement. Datawrapper praises it as a visual hierarchy that leads the eye — [Datawrapper](https://www.datawrapper.de/blog/weeklychart-rankchart).
- **Moves to copy.** One coloured line for the story, the other lines left for exploration. Remove an encoding that does not serve the point. [HIGHLIGHT] [DECLUTTER]
- **Reproducible as a static chart?** Yes. Put rank 1 at the top (see failure 7, the Irish Times rank chart, for the cost of not doing so).

**4. "The most common baby names are far less common these days"**: Lisa Charlotte Muth, Datawrapper Weekly Chart, 26 Jun 2023. Form: area charts of the share of births given the top names, boys and girls. Comparison: how concentrated names are, then and now.
- **What it shows.** In 1880 every 12th US boy was named John and every 14th girl Mary. Today you would need about two hundred babies to meet one Olivia or one Liam. Girls' top names peak more steeply and fade faster. The data are from the US Social Security Administration, which drops names with fewer than five occurrences, so total births are needed to compute shares — [Datawrapper](https://www.datawrapper.de/blog/the-most-common-baby-names-are-far-less-common).
- **Moves to copy.** The headline states the finding. Translate shares into "one in N" people. Plot shares, not counts, so the growth in births does not mislead. [TITLE] [SCALE]
- **Reproducible as a static chart?** Yes.

**5. NYT drug overdose deaths, 1980–2016**: The Upshot, New York Times, June 2017, described in Datawrapper's "In defense of simple charts" (Lisa Charlotte Muth, 26 Jul 2021). Form: single line chart. Comparison: deaths over time. The NYT page was not read.
- **What it shows.** Kevin Quealy showed it at OpenVisConf 2018 as a simple line chart whose data took months to gather and had never been charted before — [Datawrapper](https://www.datawrapper.de/blog/in-defense-of-simple-charts). Muth argues that simple charts become engaging through interesting data and good design (titles, arrows, on-chart explanations) rather than unusual forms — [same](https://www.datawrapper.de/blog/in-defense-of-simple-charts).
- **Moves to copy.** When the data are new and important, use the plainest form.
- **Reproducible as a static chart?** Yes.

**6. COVID deaths on a log scale with doubling-time guide lines**: Lisa Charlotte Muth, Datawrapper, 12 and 19 Mar 2020. Form: log-scale line chart with helper lines, plus a table. Comparison: each country's growth against fixed doubling times.
- **What it shows.** Countries' deaths on a log scale with helper lines for doubling every N days. She switched the chart from confirmed cases to deaths because testing differed widely between countries — [Datawrapper, 12 Mar 2020](https://www.datawrapper.de/blog/weekly-chart-coronavirus-growth). A follow-up table showed doubling times changing; South Korea went from doubling every 2 days to every 65 days. The post gives the formula — [Datawrapper, 19 Mar 2020](https://www.datawrapper.de/blog/weekly-chart-coronavirus-doublingtimes).
- **Moves to copy.** Reference lines that translate slope into plain meaning ("doubles every 2 days"). Choose the measure least distorted by differences in measurement. [SCALE] [REFERENCE]
- **Reproducible as a static chart?** Yes.

**7. Reading a log scale: arrivals in New Zealand**: Datawrapper Weekly Chart, 31 May 2018. Form: monthly line chart, linear then log. Comparison: relative change across decades.
- **What it shows.** On the log scale the Second World War collapse in arrivals becomes visible: 40 visitors in April 1942, against 1,310 three years earlier. Two shaded ranges of equal height both mark 33-fold increases (the post-war recovery, which took ten years, and the growth from 1952 to 1984), and the wartime drop is almost as deep — [Datawrapper](https://www.datawrapper.de/blog/weeklychart-logscale).
- **Moves to copy.** On a log chart, annotate a range with its multiplier so readers learn how to read it. [SCALE] [ANNOTATE]
- **Reproducible as a static chart?** Yes.

#### Deviation from a baseline

**8. Excess mortality P-scores**: Our World in Data, page read December 2026. Form: line chart of per cent deviation from expected deaths, by country. Comparison: reported deaths against projected deaths.
- **What it shows.** Excess deaths are reported minus projected deaths. The projection is Karlinsky and Kobak's World Mortality Dataset model, a regression fitted on 2015–2019 deaths for each region that captures season and trend. OWID moved away from a 2015–2019 average baseline because an average misses rising deaths in growing, ageing populations, and keeps the old charts linked. The P-score, the per cent difference, makes countries comparable. Notes explain that countries define reporting weeks differently — [OWID](https://ourworldindata.org/excess-mortality-covid).
- **Moves to copy.** Define the baseline in words beside the chart. Use per cent deviation to compare units of different size. Say when and why the baseline changed, and keep the old version reachable. [REFERENCE] [SCALE] [SOURCE]
- **Reproducible as a static chart?** Yes.

**9. New York City weekly deaths against normal**: Simon, Datawrapper Weekly Chart, 28 May 2020. Form: line chart of weekly deaths with the past-years average. Comparison: 2020 deaths against the average of previous years; the gap is excess mortality.
- **What it shows.** NYC's weekly deaths against the weekly average of past years. The data come from the NYT's public repository, and the country charts from the Human Mortality Database's short-term mortality series. The R scripts are shared — [Datawrapper](https://www.datawrapper.de/blog/weekly-chart-covid19-excess-mortality).
- **Moves to copy.** Draw the expected line on the same axis as the actual line. Name the sources and share the processing code. [REFERENCE] [SOURCE]
- **Reproducible as a static chart?** Yes.

**10. The jobs gap (EPI chart, presented by Pew)**: Pew Research Center "Chart of the Week", 6 Jun 2014. Form: line chart against a counterfactual. Comparison: actual payroll jobs against the jobs needed to restore the pre-recession employment-to-population ratio. The chart image itself was not examined; Pew describes it.
- **What it shows.** Payroll jobs had just passed the January 2008 peak (138,463,000 against 138,365,000). But there were about 15 million more working-age people, and the EPI chart showed the economy still about 7 million jobs short of the pre-recession employment rate — [Pew](https://www.pewresearch.org/fact-tank/2014/06/06/chart-of-the-week-how-u-s-regained-all-its-lost-jobs-but-still-fell-behind/).
- **Moves to copy.** The right baseline is often a counterfactual that grows (here, with population), not the old peak. [REFERENCE]
- **Reproducible as a static chart?** Yes.

#### Ranking and comparison across groups

**11. Opt-in polls against probability panels**: Mercer, Kennedy and Keeter, Pew Research Center, 5 Mar 2024. Form: dot plots. Comparison: the same question estimated by opt-in polls and by probability-based panels, group by group.
- **What it shows.** Two dot plots. Their alt text states each finding: earlier studies of "bogus respondents" show large errors among young people, and the two kinds of survey give very different results on young adults' views of the Holocaust and abortion. An example from the text: 12% of under-30 opt-in respondents claimed to be licensed to operate a nuclear submarine, and 24% of opt-in respondents identifying as Hispanic did — [Pew](https://www.pewresearch.org/short-reads/2024/03/05/online-opt-in-polls-can-produce-misleading-results-especially-for-young-people-and-hispanic-adults/).
- **Moves to copy.** A dot plot with two dots per group is the cleanest way to compare two estimates across many groups. Write the chart's description as a finding. (Only the alt text was checked, not the visible title, so this is not counted under [TITLE].)
- **Reproducible as a static chart?** Yes.

**12. Knife crime by police force, The Times**: Ryan Watts, The Times, 2018, analysed in a Datawrapper Weekly Chart, 17 Jan 2019. Form: column-style chart with an average line, built from a scatterplot. Comparison: each police force against the average.
- **What it shows.** A reporter asked for a horizontal average line so readers could see which forces were over or under it. Watts built the chart from a scatterplot with custom shapes to meet a deadline. Datawrapper rebuilt it as an arrow plot and named the trade-off: the original keeps all the data in one screen but hides force names behind hover — [Datawrapper](https://www.datawrapper.de/blog/weekly-chart-range-plot-the-times-ryan-watts).
- **Moves to copy.** A reference line at the average turns a ranking into above and below. Use an arrow plot for change between two dates. [REFERENCE]
- **Reproducible as a static chart?** Yes. A static version should label every force directly.

#### Distribution

**13. Raincloud plots**: Allen and co-authors, Wellcome Open Research, 2019 (version 2, 2021). Form: half-violin density, jittered raw points and a box plot. Comparison: distributions across conditions, raw points included.
- **What it shows.** Figure 1 reproduces a "Boxplots vs. Barplots" example: two simulated groups, each with mean 50, SD 25 and 1,000 observations. A bar with standard-error whiskers makes them look the same, though one group is drawn from an exponential distribution. The paper lists the criticisms of mean barplots: they are easily distorted by cropping the y-axis, hide the data, mislead about the size of differences, and hide differences in distribution. Rainclouds show raw data, density and summary statistics together. Code is given for R, Python and Matlab, and version 2 adds the R package raincloudplots — [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC6480976/).
- **Moves to copy.** Show raw data and shape next to the summary. Do not use bars with error bars alone for continuous outcomes. [RAW] [UNCERTAINTY]
- **Reproducible as a static chart?** Yes (ggdist, ptitprince or seaborn).

**14. Life expectancy beeswarm**: Linus, Datawrapper Weekly Chart, 4 Jun 2026. Form: beeswarm by country and sex. Comparison: the spread of life expectancy across countries, women against men.
- **What it shows.** Life expectancy ranges from 53.4 years (men in Chad) to 88.6 (women in Monaco). Women live longer everywhere, but the gap varies, from almost 12 years in Russia to 3 in Norway. The post warns that vertical position carries no value. The offsets were computed with R's beeswarm package — [Datawrapper](https://www.datawrapper.de/blog/life-expectancy-beeswarm-plot).
- **Moves to copy.** One dot per unit, so clusters and outliers show. Tell the reader which axis is meaningless. [RAW]
- **Reproducible as a static chart?** Yes (seaborn swarmplot, ggbeeswarm).

**15. Distribution lines from ZEIT Online and Mint**: Datawrapper Weekly Chart, 6 Dec 2018, on charts by Elena Erdmann (ZEIT Online) and by Pramit Bhattacharya with Tadit Kundu (Mint). Form: one line per distribution. Comparison: how a distribution's shape shifts across years or groups.
- **What it shows.** ZEIT: births per 1,000 women by the mother's age, one curve per year from 1972 (dark green) to 2016 (red). The peak moves to older ages: for every 1,000 women aged 22 there were 122 births in 1972 and 32 in 2016. These are absolute numbers, so the areas differ. Mint: shares of people by age at first intercourse, by sex and education, so each curve has the same area. The less educated have taller, narrower peaks — [Datawrapper](https://www.datawrapper.de/blog/weeklychart-distribution).
- **Moves to copy.** Colour years sequentially. Choose absolute or relative distributions on purpose. Show the whole distribution, not the average. [COLOUR] [RAW] [SCALE]
- **Reproducible as a static chart?** Yes.

#### Correlation

**16. "You Draw It": family income and college**: The Upshot, New York Times, May 2015 (date from the original URL; page not read), described in its Online Journalism Awards entry. Form: line chart that the reader draws before seeing the data. Comparison: college enrolment against parents' income percentile.
- **What it shows.** The real relationship is close to a straight line: each percentile up the income distribution makes enrolment about 0.7 percentage point more likely, all the way up. Readers drew a guess before the reveal. Hundreds of thousands did, and many were wrong — [Online Journalism Awards](https://awards.journalists.org/entries/the-upshot-inequality/).
- **Moves to copy.** Have the reader predict before showing, then compare the guess with reality.
- **Reproducible as a static chart?** Partly. The line and a typical wrong guess can be drawn statically; the prediction step cannot.

#### Uncertainty

**17. Bank of England fan chart**: Britton, Fisher and Whitley, Bank of England Quarterly Bulletin, 1998 Q1. Form: central line with nested probability bands. Comparison: possible inflation paths across the forecast horizon.
- **What it shows.** From February 1993 to February 1996 the Bank published a central projection with one blue band built from average past forecast errors, which the outturn was expected to fall inside just over half the time. Readers often took the band as hard upper and lower bounds. Since February 1996 the forecast has been shown as a probability distribution. A deep red central band, which contains the central projection, has a 10% chance of containing inflation, and each pair of lighter bands adds 10 points, out to 90%. The bands widen and the colour fades with the horizon, and a two-piece normal distribution allows skewed risks — [Bank of England](https://www.bankofengland.co.uk/quarterly-bulletin/1998/q1/the-inflation-report-projections-understanding-the-fan-chart), [full article PDF](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/1998/the-inflation-report-projections-understanding-the-fan-chart).
- **Moves to copy.** Show graded probability bands, not one hard-edged band. Let the bands widen with the horizon. Allow asymmetric risk. [UNCERTAINTY] [COLOUR]
- **Reproducible as a static chart?** Yes (stacked fill-between of quantiles).

**18. The Cochrane logo forest plot**: Cochrane, 10 Dec 2020. Form: forest plot. Comparison: each trial's effect, and the pooled effect, against "no difference".
- **What it shows.** Each horizontal line is one study's result. The diamond is the combined result. Because the diamond sits left of the vertical no-difference line, the treatment (antenatal steroids) reduces neonatal death. The logo is the forest plot of the evidence available in 1982. Today there are too many trials to fit as lines, but the diamond would sit in the same place — [Cochrane](https://www.cochrane.org/about-us/news/featured-review-antenatal-corticosteroids-accelerating-fetal-lung-maturation-women-risk-preterm).
- **Moves to copy.** One row per estimate with its interval. A different shape for the pooled estimate. A reference line at no effect. [UNCERTAINTY] [REFERENCE]
- **Reproducible as a static chart?** Yes.

**19. Coefficient plots instead of regression tables**: Kastellec and Leoni, *Perspectives on Politics* 5(4), December 2007. Form: dot-and-whisker plots. Comparison: estimates and their confidence intervals across variables or models. Only the abstract was read; the full text is paywalled.
- **What it shows.** They document that political scientists use tables far more than graphs. They turn published tables, both descriptive and regression results, into graphs, and argue that regression graphs put point estimates and confidence intervals first — [Cambridge abstract](https://doi.org/10.1017/S1537592707072209). Their replication site, tables2graphs.com, now shows an expired-domain page.
- **Moves to copy.** Replace a regression table with a dot-and-whisker plot. [UNCERTAINTY]
- **Reproducible as a static chart?** Yes.

**20. The Economist's excess-deaths estimates with 95% ranges**: The Economist (model by Sondre Ulvund Solstad), 2021 onward, repository README. Form: estimates with ranges (the tracker chart was not read). Comparison: estimated against reported deaths, by country.
- **What it shows.** The README says limited data often allow only a very wide range of plausible values, that focusing on central estimates would mislead unless ranges are narrow, and that the 95% range should be reported. The model code and data are public — [GitHub](https://github.com/TheEconomist/covid-19-the-economist-global-excess-deaths-model).
- **Moves to copy.** Report and draw the range, not only the point estimate. Publish the method. [UNCERTAINTY] [SOURCE]
- **Reproducible as a static chart?** Yes.

**21. Three ideas for better poll charts**: Simon, Datawrapper Weekly Chart, 1 Jul 2021. Form: poll bars with margins of error, split bars by pollster, poll trends with annotations. Comparison: party support, with its uncertainty and its disagreement between pollsters.
- **What it shows.** First, show the margin of error, about plus or minus 2 to 3 points for German samples of 1,000 to 3,000. Second, show several pollsters (split bars), because pollsters differ. Third, show polls over time with campaign events annotated — [Datawrapper](https://www.datawrapper.de/blog/visualizing-election-polls).
- **Moves to copy.** Put uncertainty on every estimate. Show disagreement between sources. Annotate events. [UNCERTAINTY] [ANNOTATE]
- **Reproducible as a static chart?** Yes.

#### Experiment results

**22. Pfizer-BioNTech vaccine trial, Figure 3**: Polack and others, *New England Journal of Medicine*, published online 10 Dec 2020. Form: cumulative incidence curves for vaccine and placebo, with an inset. Comparison: Covid-19 cases over time after the first dose, by arm.
- **What it shows.** 43,548 participants were randomised. From 7 days after dose 2 there were 8 cases in the vaccine group and 162 in the placebo group (95% efficacy). Figure 3 plots cumulative incidence from the first dose: the curves separate about 12 days after dose 1. Each symbol is a case on its onset day, and filled symbols are severe cases. An inset enlarges the y-axis through day 21. Efficacy between the doses was 52% (39 against 82 cases) — [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC7745181/).
- **Moves to copy.** Plot both arms over time, not only the final number, so the reader sees when the effect starts. Use an inset to zoom on the early period. Mark severe events. State the effect with its interval. [UNCERTAINTY] [ANNOTATE]
- **Reproducible as a static chart?** Yes (step plot).

**23. Spotify: decisions with many metrics**: Mårten Schultzberg, Spotify Engineering, March 2024. Form: decision matrix, and a line chart of power against the number of guardrail metrics. Comparison: how the chance of a correct "ship" decision falls as metrics are added.
- **What it shows.** Figure 1 lays out the four possible decisions (ship or not, against effect or no effect) with the intended rate for each, the correct ones in green. Figure 2 shows that if each guardrail test has 80% power, the chance that all pass together falls below 40% with 5 guardrails and to about 11% with 10, assuming independent metrics — [Spotify Engineering](https://engineering.atspotify.com/2024/3/risk-aware-product-decisions-in-a-b-tests-with-multiple-metrics).
- **Moves to copy.** Chart the consequences of the decision rule before the test runs. Use colour for correct against incorrect decisions. [COLOUR]
- **Reproducible as a static chart?** Yes.
- Netflix's "What is an A/B Test?" figures could not be read here (403); see Not read.

#### Small multiples

**24. WSJ, "Battling Infectious Diseases in the 20th Century: The Impact of Vaccines"**: Tynan DeBold and Dov Friedman, Wall Street Journal, 2015. The WSJ page was not read; this entry rests on Project Tycho and Randal Olson. Form: a set of heatmaps (states by years), one per disease. Comparison: cases per 100,000 before and after each vaccine.
- **What it shows.** Seven diseases (measles, hepatitis A, mumps, pertussis, polio, rubella, smallpox) across all 50 states and DC over 70-some years, with the vaccine's introduction marked. The data are from Project Tycho — [Project Tycho](https://www.tycho.pitt.edu/featured-works/featured-work/13). Olson's critique: the colours run through much of the rainbow at irregular intervals, a poor fit for a continuous rate; much of the gradient becomes indistinguishable under a red-green colour-blindness simulation; and state detail distracts from the message — [Olson, March 2016](https://www.randalolson.com/2016/03/04/revisiting-the-vaccine-visualizations/).
- **Moves to copy.** The same layout across a set. A vertical line for the intervention. A rate per 100,000, not counts. Avoid a rainbow palette for continuous values. [MULTIPLES] [REFERENCE] [SCALE]
- **Reproducible as a static chart?** Yes, with a sequential palette.

#### Other: scale and axis choices

**25. Population by altitude, remade**: Datawrapper Weekly Chart, 24 May 2018, remaking a chart by Bill Rankin. Form: line chart of world population by elevation. Comparison: how many people live at each altitude.
- **What it shows.** Rankin used a log scale to give room to the low altitudes where most people live. Datawrapper chose a linear scale to show the long tail (about 13% of people live above 1,000 m), and wrote that log scales are never intuitive: here they trade the overall picture for detail. In an update to the post, Francis Gagnon flipped the axis order, because the climb at the end of the curve suggested many people live at high altitude when the opposite is true — [Datawrapper](https://www.datawrapper.de/blog/weeklychart-scatterplotlinechart).
- **Moves to copy.** Name the scale trade-off. Pick an axis order that matches what the shape suggests. [SCALE]
- **Reproducible as a static chart?** Yes.

### Inferences
- Excellence in analysis charts comes mostly from choosing the comparison (scale, baseline, alignment) rather than from a rare chart form. At least 21 of the 25 entries use a common form (line, area, dot, bar, heatmap, interval or forest plot, beeswarm). The exceptions are the warming stripes, the raincloud plot, "You Draw It", and the Economist ranges, whose form was not seen.
- "What counts as normal?" is a design decision that the best examples write onto the chart: OWID's projected baseline, the NYC past-years average, EPI's population-adjusted jobs need, the forest plot's no-effect line, and the Times' average line.
- For uncertainty there is a small, reusable set of forms: graded bands (Bank of England), intervals per estimate (Cochrane, Kastellec and Leoni), ranges reported alongside points (The Economist), and both arms over time (NEJM). A skill can default to these.
- Simple and plain are context-dependent. The warming stripes drop all axes and values, which suits public persuasion but not analysis. The skill should treat stripes-style minimalism as a presentation variant, not a default.
- Every exemplar except the reader-prediction step of "You Draw It" is reproducible statically with matplotlib, seaborn, ggplot2 or Vega-Lite.

### Gaps
- Correlation and part-to-whole are thin. The verified part-to-whole examples are redesign "afters" (redesigns 2, 6 and 10 below). No major-publisher scatterplot exemplar could be read: The Economist's 2011 corruption and development scatter, and Gapminder-style charts, sit behind blocks or paywalls.
- No published ECDF exemplar from a business or tech source was found in the time available.
- FT, NYT, Economist, Bloomberg, WSJ and Washington Post originals could not be read directly (paywall or bot-blocking). Entries 1, 5, 16 and 24 rest on write-ups.
- Award winners: the 2024 Information is Beautiful Awards golds were listed, including Reuters' "The world's hunger watchdog warned of catastrophe in Sudan. Famine struck anyway." and Moody's "Office Vacancies Data Story" — [IIB 2024 winners](https://www.informationisbeautifulawards.com/news/680-announcing-the-2024-winners) — but their chart designs were not read, so they are not catalogued. Searches for Malofiej and SND winners returned nothing usable.
- "How the Recession Reshaped the Economy, in 255 Charts" (NYT, June 2014): only the credits (Jeremy Ashkenas and Alicia Parlapiano) and the data (total jobs per industry over ten years) were confirmed — [Gizmodo](https://gizmodo.com/what-the-recession-did-to-255-different-industries-in-1586737228). Its layout could not be verified, so it is not catalogued.
- The NYT Learning Network's "What's Going On in This Graph?" was not read (nytimes.com blocks automated reading).

---

## Before-and-after redesigns

### Takeaway

The redesigns that teach the most change one thing at a time, and the change is usually about meaning rather than looks: annotate in words what the axis or index means, colour by a real category (party, role), reorder panels to follow cause and effect, swap a dual axis or a muddle of lines for panels, or change the scale or measure. Several "afters" are more complex than the "befores". The rule the redesigners apply is fit to the message, not minimalism.

### Cited Findings

**1. Presidential approval ratings**: Gregor Aisch for DIE ZEIT, Datawrapper "Fix my chart", 25 Mar 2026 — [Datawrapper](https://www.datawrapper.de/blog/fix-my-chart-approval-ratings).
- **Before.** A yellow line of raw approval ratings, a blue line of each president's average, and red and blue background stripes for party. Blue meant two things, and yellow meant nothing.
- **After.** The background was removed and the lines themselves coloured by party. The averages were drawn in party colours, which also removed the "steps" look. The raw lines were pushed back and the averages thickened, to show readers where to look. All presidents were labelled in small type (a "wimmelbild" chart, packed with detail for readers who explore), and annotations for key events (two wars, Watergate, 9/11) were put back.
- **Why.** Too many colours with clashing meanings, and two sets of lines competing for attention. [COLOUR] [DECLUTTER] [HIGHLIGHT] [LABEL] [ANNOTATE]

**2. Bridge conditions: donuts into bars**: Rose Mintzer-Sweeney, Datawrapper "Fix my chart", 14 May 2025 — [Datawrapper](https://www.datawrapper.de/blog/fix-my-chart-donuts-into-bars).
- **Before.** One donut per US state showing bridges in poor, fair and good condition, in stoplight colours. All the donuts looked alike.
- **After.** A table of mini bar charts on a common 0–100 scale, searchable and sortable, sorted by "poor" by default, with a softer, less saturated stoplight palette.
- **Why.** When the data show no overall pattern, help each reader find their own row and compare along a common scale. A shared 0–100 scale lets readers compare across rows and down columns. [SCALE] [ORDER] [COLOUR]

**3. Employment at a record high: explaining an index**: Rose Mintzer-Sweeney, Datawrapper "Fix my chart", 8 May 2024 — [Datawrapper](https://www.datawrapper.de/blog/fix-my-chart-y-axis).
- **Before.** An indexed chart of OECD employment rates that test readers misread; they thought every country now had the same rate.
- **After.** The zero baseline labelled in words ("Employment as of Q3 2023"), axis values explained in words ("-5% from 2023"), and every axis label and tooltip written as a negative percentage.
- **Why.** An index relative to the latest value is unfamiliar, so the chart has to say in words what zero means. [ANNOTATE] [SCALE]

**4. India since independence: sequential panels**: Rose Mintzer-Sweeney, Datawrapper "Fix my chart", 30 Sep 2024 — [Datawrapper](https://www.datawrapper.de/blog/fix-my-chart-sequential-storytelling).
- **Before.** Population, life expectancy, child mortality and fertility in one multiple-line chart. It showed "two up, two down" without the scale of change or how the trends connect.
- **After.** Panels in one row, read like a comic strip, reordered so falling fertility is offset by gains in infant mortality and life expectancy. Orange marks trends that reduce population, green those that increase it. Text annotations carry the narrative.
- **Why.** Linked trends need a reading order. [MULTIPLES] [ORDER] [COLOUR] [ANNOTATE]

**5. Berlin bike thefts: let simple data speak**: Rose Mintzer-Sweeney, Datawrapper "Fix my chart", 13 Dec 2024 — [Datawrapper](https://www.datawrapper.de/blog/fix-my-chart-simple-data).
- **Before.** Reported against solved bike thefts, where the stark gap did not stand out.
- **After.** Text annotations act as a direct colour key and stress the gap. Restatements of the data (only 5% solved) sit on the chart; added context goes in the subtitle or footnote. Contrast is raised and the grid toned down.
- **Why.** Clear data need emphasis, not decoration. [LABEL] [DECLUTTER]

**6. Bike sales in Germany: dual axis against small multiples against index**: Lisa Charlotte Muth, Datawrapper Weekly Chart, 23 Jul 2026 — [Datawrapper](https://www.datawrapper.de/blog/why-i-changed-my-mind-on-dual-axis-charts).
- **The three versions.** (a) A dual-axis chart, with stacked columns of bikes sold (regular and e-bikes, 0–5.1 million) and a line for sales value (0–7.4 billion euros). It shows that bikes sold were the same in 2017 and 2025 (3.8 million) while value more than doubled, and that more than every second bike sold in 2025 was an e-bike. (b) Small-multiple lines: more room for annotations and a comic-strip story, and the fall in regular bikes is clearer, but peaks are harder to compare and shares are lost. (c) An indexed chart: four lines, no shares and no absolute values.
- **Verdict.** Dual axis and small multiples both "win" for this data. Muth changed her 2018 view after a well-designed May 2022 FT dual-axis chart by John Burn-Murdoch, and cites Toph Tucker's point that unnormalised lines keep absolute levels as landmarks.
- **Why it matters for the skill.** Dual axes are acceptable when the units truly differ and both levels matter. The alternatives each lose something specific, and the post names what. [MULTIPLES] [SCALE] [ANNOTATE]

**7. Ireland's Olympic medal ranks**: Lisa Charlotte Muth, Datawrapper Weekly Chart, 15 Aug 2024 — [Datawrapper](https://www.datawrapper.de/blog/irish-times-chart-redesigned-olympics).
- **Before.** An Irish Times chart with the top ranks at the bottom, so 2024 looked worse than 2016, and an impossible rank of "0". A researcher on Twitter called it how not to present information.
- **After.** Rank 1 moved to the top and the data corrected (Ireland won no medals in 2004, and ranked 64th, not 63rd, in 2008). She then tried adding other nations, a longer history and a share-of-medal-winning-nations measure, which showed Ireland's best ever result (top 25%), but concluded that the more complex chart was not worth the reading effort. The simple fixed chart tells the story.
- **Why.** Follow the reader's expectation for rank (1 at top), check the data, and stop when the simple fix carries the story. [ORDER] [SCALE]

**8. A spurious-correlation chart remade as an index**: Lisa Charlotte Muth, Datawrapper Weekly Chart, 10 May 2018 — [Datawrapper](https://www.datawrapper.de/blog/weeklychart-indexcharts).
- **Before.** A Spurious Correlations dual-axis chart of the US marriage rate (8–10 per 1,000) and car sales (5–9 million).
- **After.** Both series indexed to 100 in 1999 on one axis, with the calculation explained step by step.
- **Why.** An index shows relative change on one honest axis. [SCALE]

**9. Four ways to compare carbon emissions**: Jack (developer), Datawrapper Weekly Chart, 6 Jul 2023 — [Datawrapper](https://www.datawrapper.de/blog/four-ways-compare-emissions).
- **Before.** A Reddit map titled with the claim that China emits more CO2 than the entire Western hemisphere, based on one year's production-based totals.
- **After.** Four maps from Our World in Data data: total emissions (China over twice the US in 2020); per capita (Qatar 33.6 tonnes); cumulative since 1750 (the US more than the next five combined); and consumption-based.
- **Why.** The measure, not the chart type, decides the message. This is a compact, checkable stand-in for FlowingData's "One Dataset, Visualized 25 Ways", which could not be read. [SCALE]

**10. Insurance claim settlement: a line chart becomes a combo chart**: Alex Velez, Storytelling with Data, 17 Nov 2021 — [SWD](https://www.storytellingwithdata.com/blog/2021/11/17/a-combo-chart-makeover).
- **Before.** A line chart with markers, data labels, tiny type, unexplained acronyms and an unclear legend and title.
- **After.** First the acronyms were spelled out and the title made specific. Then the three process steps became a stacked area, in process order and one blue hue, with the total as a black line. The gap between the sum of the steps and the total (idle time) is highlighted.
- **Why.** The steps have a natural order, which a line chart cannot keep, and the story was the part-to-whole gap. "Never rule a graph type out." [TITLE] [COLOUR] [ORDER] [DECLUTTER] [ANNOTATE]

**11. A 15-series trade forecast**: Mike Cisneros, Storytelling with Data, 4 Aug 2025 — [SWD](https://www.storytellingwithdata.com/blog/my-favorite-makeover-that-didnt-make-the-book).
- **Before.** One slide with 15 overlapping series in mixed colours and markers, acronyms, and a long legend that did not separate export from import models.
- **After.** A sequence of slides, one idea each. The pre-election baseline forecast is kept as a reference line, the range of revised models is a grey band, and single models are highlighted with annotations explaining what each assumes. For readers who will not see the talk, a one-page summary with two focused charts, direct text annotations, colour tying text to chart, and a bold takeaway.
- **Why.** Do not show everything at once; build the story in layers. [UNCERTAINTY] [REFERENCE] [HIGHLIGHT] [ANNOTATE] [TITLE]

**12. UK employment and unemployment: drop the dual axis**: ONS Digital blog, 3 Jul 2019 — [ONS](https://digitalblog.ons.gov.uk/2019/07/03/dueling-with-axis-the-problems-with-dual-axis-charts/).
- **Before.** A dual-axis chart of the employment and unemployment rates, 2006–2018. It invites false readings such as "unemployment exceeded employment around 2008".
- **After.** Either one axis with annotation of the 2008 recession, or two charts with their own scales in one figure.
- **Why.** Shared canvas invites comparisons the scales do not support. [ANNOTATE] [MULTIPLES]

**13. WSJ vaccine heatmaps remade**: Randal Olson, March 2016 — [Olson](https://www.randalolson.com/2016/03/04/revisiting-the-vaccine-visualizations/).
- **Before.** The WSJ heatmaps (exemplar 24) with a rainbow-like palette.
- **After.** Four alternatives: a sequential single-hue palette, which survives colour-blindness simulation; a line chart with one light line per state plus a median, which he calls messy; small multiples per state on a shared time axis, which reveal state stories such as South Dakota's decline before the vaccine; and the median across states with bootstrapped 95% bands, showing a rise from the 1940s, a fall after the 1955 polio vaccine, and near-elimination in the 1960s.
- **Why.** The form should follow the story. Heatmaps suit broad patterns; lines and small multiples suit specific values. [COLOUR] [MULTIPLES] [UNCERTAINTY]

**14. Bank of England: from one shaded band to the fan chart**: Bank of England Quarterly Bulletin, 1998 Q1 — [Bank of England](https://www.bankofengland.co.uk/quarterly-bulletin/1998/q1/the-inflation-report-projections-understanding-the-fan-chart).
- **Before (1993–96).** A central projection with one blue band, often misread as hard bounds.
- **After (from February 1996).** Graded probability bands in 10-point steps out to 90%, darkest at the centre, widening and fading with the horizon, and skewable (exemplar 17).
- **Why.** Readers fixed on a precise central line and misread the band. [UNCERTAINTY] [COLOUR]

The failures section below adds five more before-and-after pairs, where a critic or the publisher redrew the chart: the Florida gun deaths flip, Georgia's reissued chart, the zero-baseline Fox redraw, PolitiFact's redrawn Planned Parenthood chart, and the movie-budget scatter.

### Inferences
- The most frequent change is adding words on the chart: annotations or verbal axis explanations appear in 7 of 14 afters, or 8 counting the direct text key in redesign 5. Next come a change of scale or measure (6) and colour tied to a real category (6).
- Dual-axis charts are the most common "before" (redesigns 6, 8 and 12, plus failure 4). The fixes differ: index, panels, or a single axis. The 2026 Datawrapper post is the most balanced statement of when a dual axis is acceptable.
- Several afters add complexity on purpose (redesigns 1, 6 and 10), so a skill rule like "simplify" would be wrong. A better rule: each element must have one meaning, and the reader must know where to look first.
- Redesign 7 shows a stopping rule: once the simple fix tells the story, more context can make the chart worse.
- Almost every after is a static chart built in Datawrapper, Excel or PowerPoint, so an agent with matplotlib or ggplot2 can reproduce all of them. The only exception is the searchable table in redesign 2, which needs interactivity; a static sorted version works.

### Gaps
- **The Economist, "Mistakes, we've drawn a few"** (Sarah Leo, March 2019): the Medium page refused automated reading, as did the FlowingData and Boing Boing write-ups. Search snippets mention a truncated scale and a dual-axis chart of the US trade deficit and manufacturing employment redrawn with bars anchored to the axis, but none of this could be verified, so it is not catalogued.
- FlowingData's "One Dataset, Visualized 25 Ways" (Nathan Yau, January 2017) returned 403. Search snippets say it uses WHO life expectancy data by country, 2000–2015, but that is unverified.
- FT Chart Doctor columns: only the FT's GitHub repository of sample files was reached — [GitHub](https://github.com/Financial-Times/chart-doctor). The columns themselves were not read.
- Junk Charts (Kaiser Fung), Makeover Monday, the SWD challenge archive and the JMP measles remakes (403) were not read.

---

## Instructive failures

### Takeaway

Public chart failures cluster around a few broken reader expectations: up means more, time runs left to right in order, bar length is proportional to value, two lines on one canvas share a scale, and a cone or band means what readers think it means. The rest are failures of analysis shown as a chart: sampling on the outcome, a trend resting on one noisy point, or an embedding read as geometry. Each one maps to a check an agent can run before publishing.

### Cited Findings

**1. "Gun deaths in Florida" with an inverted y-axis**: Christine Chan, Reuters, 2014. The rule: up means more.
- **What happened.** The y-axis ran from 0 at the top to 800 at the bottom, so the rise in deaths after the 2005 "Stand Your Ground" law looked like a fall. Lisa Wade wrote that most people see a huge fall-off, and that the proper conclusion is that gun deaths rose sharply. She showed a flipped version next to the original — [Pacific Standard, reprinting Sociological Images](https://psmag.com/news/mislead-charts-stand-ground-laws-gun-deaths-79726/). Deaths were 521 in 2005, 740 in 2006 and 825 in 2007. Chan said she prefers showing deaths "in negative terms", and named as her inspiration a graphic of the Iraq death toll with an inverted axis and blood-like red "dribble" lines. Kaiser Fung wrote that there should be a high bar against running counter to convention. Live Science found no evidence of intent to mislead — [Live Science](https://www.livescience.com/45083-misleading-gun-death-chart.html).
- **Lesson and fix.** Keep the reader's conventions (up means more). An inversion that works in an art piece fails in a news chart without overwhelming cues. The fix is to flip the axis.

**2. Georgia's COVID chart with dates out of order**: Georgia Department of Public Health, 10 May 2020. The rule: time runs left to right in order.
- **What happened.** A bar chart of new cases in the five worst-hit counties. Within each date the counties were sorted by cases, and the dates themselves were out of order (April 28 before April 27; May 7, April 26 and May 3 side by side), so it looked like a steady decline. The governor's spokeswoman said the chart was meant to show descending values and apologised; the health department blamed an error in how dates were sorted. By Monday the chart was redrawn chronologically with each county in a fixed position, and later recent days were shaded as preliminary because counts lag by about two weeks — [Route Fifty](https://www.route-fifty.com/management/2020/05/officials-apologize-retool-coronavirus-graph-after-backlash/165478/).
- **Lesson and fix.** Never sort a time axis by value. Keep each series in the same position and colour across groups. Mark incomplete recent data.

**3. Fox Business top tax rate bars**: 2012. The rule: bars start at zero.
- **What happened.** Two bars compared the current 35% top rate with 39.6% if the Bush tax cuts expired, on an axis starting at 34%. Media Matters redrew it on a realistic scale — [Media Matters](https://www.mediamatters.org/fox-business/dishonest-fox-chart-bush-tax-cut-edition). Cole Nussbaumer Knaflic worked out that the drawn heights (1 against 5.6) show a 460% increase where the real increase is 13%. The axis was also unlabelled and on the right, the last thing the eye reaches. She adds that line charts may use a non-zero baseline if the reader is told — [Storytelling with Data, September 2012](https://www.storytellingwithdata.com/blog/2012/09/bar-charts-must-have-zero-baseline).
- **Lesson and fix.** Bar length must be proportional to value. If a natural baseline matters, plot full bars and draw the baseline as a labelled line.

**4. Dual axes that invent a crossing or a link**: two cases. The rule: series on one canvas must share a scale, or the chart must make clear they do not.
- **Planned Parenthood services, 2015.** A chart from Americans United for Life, shown by Rep. Jason Chaffetz at a hearing on 29 Sep 2015, drew cancer screenings and prevention services (in millions, on one scale) and abortions (in hundreds of thousands, on another) as two lines that crossed, with large arrowheads and unlabelled axes. On one scale, abortions were roughly flat and screenings and prevention services were still about three times as many in 2013. Experts tied the decline in screenings mainly to changed Pap smear guidelines. PolitiFact rated it Pants on Fire and published a redrawn chart — [PolitiFact, Linda Qiu, 1 Oct 2015](https://www.politifact.com/factchecks/2015/oct/01/jason-chaffetz/chart-shown-planned-parenthood-hearing-misleading/).
- **Spurious Correlations.** Tyler Vigen's site plots pairs of unrelated yearly series on two y-axes so they track closely, for example Google searches for "batman" against the number of security guards in Oklahoma, 2004–2022 — [Tyler Vigen](https://www.tylervigen.com/spurious-correlations). Datawrapper redrew one such pair as an index on one axis — [Datawrapper](https://www.datawrapper.de/blog/weeklychart-indexcharts). The ONS showed the same trap with real employment data, where a dual axis invites "unemployment exceeded employment" — [ONS](https://digitalblog.ons.gov.uk/2019/07/03/dueling-with-axis-the-problems-with-dual-axis-charts/).
- **Lesson and fix.** Plot same-unit series on one axis. For different units, index, use panels, or label both axes clearly and say why. Two trending series will often track each other, so do not let a dual axis imply a link.

**5. Log scales in COVID charts**: 2020, a debate rather than a single failure. The rule: match the scale to the question and the audience, and say which scale is in use.
- **The case for.** The FT used a log y-axis because it shows rates of change, and later added a switch between scales — [Eye](https://www.eyemagazine.com/feature/article/the-pandemic-that-launched-a-thousand-visualisations). Datawrapper explained log reading (equal distances mean equal per cent change) and added doubling-time guides — [Datawrapper, 2018](https://www.datawrapper.de/blog/weeklychart-logscale), [Datawrapper, 2020](https://www.datawrapper.de/blog/weekly-chart-coronavirus-growth).
- **The case against.** An LSE experiment (Romano, Sotis, Dominioni and Guidi, 19 May 2020; 2,000 US residents) found that 40.66% of the log-scale group answered a basic question about the chart correctly, against 83.79% of the linear group. Those shown the log chart reported less worry and different policy preferences, and the authors called for linear scales in media and government charts — [LSE COVID-19 blog](https://blogs.lse.ac.uk/covid19/2020/05/19/the-public-doesnt-understand-logarithmic-graphs-often-used-to-portray-covid-19/). (Perception research is covered by another researcher; this is cited only as the public debate.)
- **Lesson and fix.** Use log for growth-rate questions with readers who can read it. Label it as log, annotate a multiplier or doubling lines, and offer a linear view for general audiences.

**6. Irish Times Olympic ranks**: August 2024. The rules: rank 1 goes at the top, and check the data — [Datawrapper](https://www.datawrapper.de/blog/irish-times-chart-redesigned-olympics).
- **What happened.** The top ranks sat at the bottom, so Ireland's best result looked like a decline. The chart showed an impossible rank of "0". There were also data errors: no medals in 2004, and 64th, not 63rd, in 2008. (Redesign 7 above.)
- **Lesson and fix.** Put rank 1 at the top. Check that every value is possible. Verify against a second source.

**7. "Higher budgets, more success" from top-grossing films only**: Lisa Charlotte Muth, Datawrapper, 6 May 2021. The rule: do not sample on the outcome — [Datawrapper](https://www.datawrapper.de/blog/higher-budget-more-successful-movies).
- **What happened.** A newsletter's scatter of the 50 top-grossing films of 2019 was used to argue that bigger budgets bring success. It shows only that hits had big budgets. Remade with all 92 films of 2019 with budgets over $20m, 22 flopped. Since 2000 every fourth film over $20m lost money, while none of the 68 films over $200m failed to gross its production budget. The post's subtitle states the finding: only very expensive films fail occasionally, and extremely expensive ones do not.
- **Lesson and fix.** A scatter of selected winners cannot show a cause. Plot the full population, and put the finding in the title.

**8. The hurricane "cone of uncertainty"**: John McCall, Datawrapper, 19 Sep 2019. The rule: say what an uncertainty shape means, and show the quantity people decide on — [Datawrapper](https://www.datawrapper.de/blog/hurricane-cones-vs-storm-surge-and-wind-maps).
- **What happened.** The National Hurricane Center's cone encloses the probable track of the storm's centre, sized so that two-thirds of the past five years' forecast errors fall inside. It does not show the storm's size, and hazards can occur outside it. The post cites Alberto Cairo's NYT article on how widely the cone is misread. Wind-speed probability and storm-surge maps answer the "leave or stay" question better.
- **Lesson and fix.** Label what the band covers ("2 in 3 chance the centre stays inside"). Chart the outcome people act on.

**9. The young men and women ideology gap**: John Burn-Murdoch, Financial Times, 26 Jan 2024. Contested, not a settled failure. The rule: a striking trend in small subgroups needs uncertainty and a robustness check.
- **The chart.** A widely shared set of charts showing young women becoming more liberal while young men did not, in the US, UK, Germany and South Korea, among others — [Burn-Murdoch's thread](https://threadreaderapp.com/thread/1750849189834022932.html).
- **The challenges.** Allen Downey, using General Social Survey data, argues that the apparent growth of the gap depends on a 2022 data point that is almost certainly wrong, and that dropping it and smoothing moderately shows no growth. He notes that Burn-Murdoch explained the figure uses Gallup data backfilled with GSS — [Downey](https://allendowney.github.io/ProbablyOverthinkingIt/ideology_gap.html). A Berkeley replication with the Cooperative Election Study found young women more liberal than young men, but no growing gap through 2022 (about 7 points in 2022). It notes questions raised about sample sizes, and that odd-year estimates are noisy — [Berkeley Initiative for Young Americans, February 2024](https://youngamericans.berkeley.edu/2024/02/are-the-ideologies-of-young-women-and-young-men-in-the-us-diverging/).
- **Lesson and fix.** For subgroup trends, show intervals or sample sizes. Test whether the finding survives dropping the last point, other smoothing, or another survey, and say so.

**10. Reading t-SNE plots as maps**: Wattenberg, Viégas and Johnson, Distill, 2016. The rule: do not read geometry the method does not preserve — [Distill](https://distill.pub/2016/misread-tsne/).
- **What happened.** The essay's sections set out the traps: hyperparameters really matter, cluster sizes mean nothing, distances between clusters may mean nothing, random noise does not always look random, and topology can need more than one plot. It shows the same data at several perplexity values.
- **Lesson and fix.** When charting an embedding, show several parameter settings and say in the caption that sizes and gaps are not meaningful.

### Inferences
- Failures 1 to 4 and 6 break a reader convention about direction, order, length or shared scale. A pre-publish check of these conventions would catch all five. Failures 7, 9 and 10 are analysis errors that the chart made persuasive. The skill needs a data check (selection, noisy endpoints, method artefacts) alongside the visual check.
- Intent is often unknowable (failure 1) or disputed (failure 2). The skill should judge what the reader will see, not what the maker meant.
- The fixes are cheap: flip an axis, sort by date, start at zero, use one axis or panels, label the band. That supports making these hard rules rather than suggestions.

### Gaps
- The Reuters original (failure 1) and Business Insider's corrected version were not read. The 2014 year comes from search listings and the context of the Live Science article.
- Media Matters' page did not show a date in the text read; the September 2012 date is the SWD post's.
- Other candidates not verified: the Economist's own "Mistakes" list, Fox's 193% pie chart, FlowingData's Fox posts (403), and the 2016 NYT election needle.

---

## Synthesis: moves that recur, with counts

Counted only where the source text says the move is used. "Exemplars" means the 25 catalogued charts; "redesign afters" means the 14 redesigned charts.

| Move | Exemplars (of 25) | Which | Redesign afters (of 14) | Which |
|---|---|---|---|---|
| Scale or measure chosen for the question (log, index, per cent of baseline, shares, rate per 100,000) | 8 | 1, 4, 6, 7, 8, 15, 24, 25 | 6 | 2, 3, 6, 7, 8, 9 |
| Reference line or baseline drawn (expected value, average, no effect, doubling time, counterfactual) | 7 | 6, 8, 9, 10, 12, 18, 24 | 1 | 11 |
| Uncertainty drawn (bands, intervals, ranges) | 7 | 13, 17, 18, 19, 20, 21, 22 | 3 | 11, 13, 14 |
| Annotation of the key point, event or range | 4 | 1, 7, 21, 22 | 7 | 1, 3, 4, 6, 10, 11, 12 |
| Raw data or the full distribution shown | 3 | 13, 14, 15 | 0 | none |
| Colour with one consistent meaning | 4 | 2, 15, 17, 23 | 6 | 1, 2, 4, 10, 13, 14 |
| Source or method stated with the chart | 4 | 2, 8, 9, 20 | 0 | none |
| One series highlighted, the rest muted | 2 | 1, 3 | 2 | 1, 11 |
| Decluttering (backgrounds, markers, grids, an unneeded encoding) | 2 | 2, 3 | 3 | 1, 5, 10 |
| Small multiples or panels | 1 | 24 | 4 | 4, 6, 12, 13 |
| Deliberate order of categories or panels | 0 | none | 4 | 2, 4, 7, 10 |
| Title states the finding | 1 | 4 | 2 | 10, 11 |
| Direct labels or text as the key instead of a legend | 0 | none | 2 | 1, 5 |

How to read the counts:
- Exemplars are chosen by chart job, so job-specific moves are over-represented. Uncertainty bands appear because there is an uncertainty section. Count across jobs instead: choosing the scale or measure (8) and drawing a reference line (7) cut across jobs, appearing in change over time, deviation, ranking and small multiples.
- Titles, direct labels and ordering are under-counted among exemplars. Most write-ups describe what a chart shows, not its titling or labelling, and several originals could not be seen. In redesigns, where authors list each change, annotation and words on the chart become the most common move (7 of 14).

Rule-to-example map for the skill. Each rule points at the strongest verified example.
- Pick the scale that answers the question, and name it: exemplars 1, 6, 7 and 25; failure 5.
- Draw what "normal" is: exemplars 8, 9, 10 and 18; redesign 3.
- Bars start at zero; lines may not, if stated: failure 3.
- Up means more, rank 1 at the top, time in order: failures 1, 2 and 6.
- No unlabelled dual axes; prefer an index or panels, and accept a dual axis only for truly different units: redesigns 6, 8 and 12; failure 4.
- Show uncertainty, and say what the band means: exemplars 17, 18, 20, 21 and 22; failure 8; redesign 14.
- Show the distribution, not only the mean: exemplars 13, 14 and 15.
- Highlight one series and mute the rest: exemplars 1 and 3; redesign 1.
- Colour means one thing: redesigns 1 and 4; avoid a rainbow for continuous values (exemplar 24).
- Words on the chart carry the meaning: redesigns 1, 3, 5 and 10.
- Use panels in a reading order for linked trends: redesigns 4 and 6.
- Check the data and the sample before trusting the picture: failures 6, 7 and 9.
- Stop when the simple version tells the story: redesign 7; Datawrapper's "In defense of simple charts" (exemplar 5).

---

## Not read

Pages that could not be accessed in this session (bot-blocked, paywalled, script-rendered or dead). Archive copies were not used to get around blocks.

- The Economist, "Mistakes, we've drawn a few" (Sarah Leo, 2019), https://medium.economist.com/mistakes-weve-drawn-a-few-8cdd8a42d368: the fetch tool refused the domain and a plain request timed out. Write-ups at FlowingData (https://flowingdata.com/2019/03/29/remaking-charts-from-the-economist-by-a-journalist-at-the-economist/) returned 403 and Boing Boing returned 403.
- FlowingData, "One Dataset, Visualized 25 Ways" (2017), https://flowingdata.com/2017/01/24/one-dataset-visualized-25-ways/: 403. FlowingData's Fox News chart post (2012): 403.
- Nightingale interview, "How John Burn-Murdoch's Influential Dataviz Helped The World Understand Coronavirus" (Medium): 403. The WEF Q&A with Burn-Murdoch and the Significance magazine interviews: 403.
- Netflix Tech Blog, "What is an A/B Test?", https://netflixtechblog.com/what-is-an-a-b-test-b08cc1b57962: 403. (The repo's data-writing/moves.md describes its Figures 3 and 4 from an earlier session; not re-verified here.)
- Airbnb, "Experiments at Airbnb" (Medium): 403. Booking.com's and Lyft's Medium-hosted posts were not tried for the same reason.
- NYT: "How the Recession Reshaped the Economy, in 255 Charts" (2014), "You Draw It" (2015), "87,000 Missing Deaths" (2020), the drug overdose chart (2017), and the Learning Network's "What's Going On in This Graph?": nytimes.com returned 403.
- Bloomberg, "What's Really Warming the World?" (2015): 403.
- The Economist, "Corrosive corruption" (2011) and the excess-deaths tracker: 403 or paywall. Only the GitHub README was read.
- WSJ, "Battling Infectious Diseases in the 20th Century" (graphics.wsj.com): the fetch tool refused the domain. Described from Project Tycho and Olson.
- FT originals (the coronavirus tracker, the May 2022 dual-axis chart at https://www.ft.com/content/f2d72f42-af5f-4922-8fcb-f50a32f37afc, the January 2024 gender-divide column, Chart Doctor columns): paywalled, not attempted.
- JMP Community, "Measles Heat Map Remakes" (Xan Gregg): 403.
- Quartz, "The most misleading charts of 2015, fixed": 403.
- showyourstripes.info: loads, but the content is script-rendered and no text was readable. The 2018 Climate Lab Book post was used instead.
- Wellcome Open Research raincloud article page: no readable text. The PMC copy was used.
- The Pudding, "Film Dialogue" (2017): the text was read, but the charts are script-rendered and not described in the text, so it was dropped.
- Opportunity Insights press page on "You Draw It": 403.
- tables2graphs.com (Kastellec and Leoni replication code): the domain has expired.
- Cochrane "our logo" page (https://www.cochrane.org/about-us/our-logo): 404. The Cochrane news item on the antenatal steroids review was used.
- The LSE blog at the first URL tried: 404. The correct URL, cited above, was read.
- Reuters, "The world's hunger watchdog warned of catastrophe in Sudan. Famine struck anyway." (IIB 2024 gold): only the awards listing was read, not the graphic.
- Malofiej and SND award pages: no usable search results.
- Junk Charts posts on the Florida chart and on redesigns: not fetched. Kaiser Fung is quoted only through Live Science.
