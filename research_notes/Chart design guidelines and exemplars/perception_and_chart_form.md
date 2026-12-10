# Perception and chart form: empirical evidence for choosing, building and checking charts

Research notes for a data-skills pack skill that makes a coding agent choose, build and check charts. Compiled 2026-12-08 from sources read in this session. Every number comes from the source named beside it, with section, figure, table or page. Each source note states how much was read (full text, named sections, abstract only, or secondary report). Quotes are limited to a few words; the rest is paraphrase.

**Scope.** How accurately and quickly people read chart forms and encodings, which comparisons a layout makes easy or hard, and how axes, scales and aspect ratio change what readers conclude. Left to other researchers: titles, annotation and text; uncertainty visualization; misleading charts as a topic (axis truncation appears here only because the brief listed it under axes and scales); colour and accessibility; canonical books and process frameworks; style guides and chart choosers; exemplary charts; automated design, linting and LLM chart generation. Where a source's advice strays into those areas it is flagged, not developed.

**Layout.** Sections 1–7 follow the brief's questions. Each opens with a Takeaway, then per-source notes under "Design standards it sets", "Checks a skill could enforce" and "Numbers worth keeping", then Inferences (my reasoning, not the sources') and Gaps. The Synthesis turns this into counted, checkable rules and lists disagreements and weakened classic claims. "Not read" lists sources not accessed or seen only as an abstract.

**Recency.** Work from 2022–2026 is tagged *recent*. Four recent papers were read in full or in part (McColeman et al. 2022; Xiong et al. 2022; Long & Kay 2024; Batziakoudi et al. 2025). One more was seen as an abstract only (Davis et al. 2024), and two 2026 arXiv papers were seen as titles only.

## 1. Encoding accuracy

### Takeaway
- For reading and comparing individual values, position on a common, aligned scale was the most accurate encoding in every study here that measured it (Heer & Bostock 2010; Talbot et al. 2014; Kim & Heer 2018, averaged over tasks; McColeman et al. 2022). Length comes next. Area is poor, and comparing two near-square rectangles is the worst case (Heer & Bostock 2010).
- Layout matters as much as channel. Separating two bars adds about 0.8 percentage points (pp) of absolute error, and misaligning them (stacked bars) adds about 1.2 pp. Two touching segments of one stacked bar are misjudged by about 7.4 pp on average (Talbot et al. 2014).
- Pies are not read by angle. Readers use area (and arc length), angle-only versions are the worst variant, and a donut is as accurate as a pie (Skau & Kosara 2016; Kosara 2019). Pies are still worse than bars for comparing single parts, but they beat bars when the question is about sums of parts (Spence & Lewandowsky 1991).
- The classic ranking is a default, not a law. When people recalled values, the number of marks and the values themselves mattered about ten times more than the channel, and the ranking changed with the number of marks (McColeman et al. 2022, *recent*). An abstract-only 2024 study reports that some individuals deviate credibly from the population ranking (Davis et al. 2024; see Not read).

### Cited Findings

#### Heer & Bostock (2010), "Crowdsourcing Graphical Perception", CHI — [author PDF](https://idl.cs.washington.edu/files/2010-MTurk-CHI.pdf) (full text read)
What it did: replicated Cleveland & McGill's proportional-judgment tasks on Mechanical Turk (position on a common scale, position on non-aligned scales, length; plus angle as a pie and circular area as bubbles), then extended to rectangles/treemaps, gridline contrast, and chart height/gridline spacing.

**Design standards it sets**
- The Cleveland & McGill order holds on the web: position on a common scale beats length; angle and area are both clearly worse than position, and area is worse than angle (Exp. 1A, Results). Angle was *not* worse than length, contrary to theory (Exp. 1A).
- Rectangle area (treemaps, cartograms) is as poorly judged as circle area; comparing two squares is the worst case, consistent with readers comparing side lengths as a proxy for area (Exp. 1B, Fig. 5).
- Light gridlines help value reading: accuracy improves with gridlines, and an alpha of about 0.2 is a "safe" default (Exp. 2 and 3; Findings).
- There is little accuracy gain from making a chart taller than about 80 px for a 0–100 scale, but 40 px is clearly too small (Exp. 3).

**Checks a skill could enforce**
- If the comparison the chart exists for is encoded as area (bubbles, treemap tiles, proportional symbols), flag it: either re-encode as position/length or print the values.
- Rendered plot-area height ≥ 80 px for any chart whose values must be read against an axis (Exp. 3).
- Gridline spacing on screen ≥ 8 px (Exp. 3: "at least 8 pixels").
- Gridlines present but light (alpha around 0.2, or an equivalently light grey) when readers must read values.

**Numbers worth keeping**
- Exp. 1A: 7 judgment types × 10 charts = 70 HITs, N = 50 per chart, $0.05 per judgment; only 14 of 3,481 "which is smaller" checks were wrong (0.4%). Error = log2(|judged − true| + 1/8), midmeans (Exp. 1A, Results; Figs. 3–4).
- A pilot without a qualification test produced over 10% unusable responses (Exp. 1A, Method).
- Exp. 1B: 2 displays × 9 aspect-ratio pairs × 6 replications = 108 HITs, N = 24 each, $0.02; aspect ratio effect p < 0.05; 1:1 pairs worst; rectangle vs treemap no significant difference; squarified treemaps average aspect ratio 1.04 (SD 0.28) over 1,000 generated layouts (Exp. 1B).
- Exp. 2: gridline alpha depended on plot density (F(3,2413) = 3.49, p = 0.015) but not background (p = 0.779); results corroborate alpha = 0.2.
- Exp. 3: chart heights 40/80/160/320 px; 40 px gave significantly more error (p < 0.001), no difference among the others; gridline spacing of 10 vs 20 units and 50 vs 100 units did not differ (p = 0.887, p = 0.905); error rose steeply at 40 px height with 10-unit spacing.

#### Talbot, Setlur & Anand (2014), "Four Experiments on the Perception of Bar Charts", IEEE InfoVis/TVCG 20(12) — [PDF copy](https://datavis.cs.columbia.edu/files/papers/talbot%20-%204%20experiments.pdf); [Tableau page](https://tableau.com/research/publications/four-experiments-perception-bar-charts) (full text read)
What it did: four within-subject MTurk experiments (50 participants each) that pull apart *why* some Cleveland & McGill bar configurations are harder: separation vs distractors, aligned vs unaligned stacked bars, divided bars, and the shape of error vs true percent. Reports effect sizes in percentage points (pp) of absolute error with bootstrapped 95% CIs.

**Design standards it sets**
- Bars that must be compared should be next to each other: separation alone raises error (Exp. 1). Sorting, reference lines or bringing bars together are the suggested remedies (Exp. 1, Discussion).
- Comparisons against short bars are much harder when bars are separated; do not let the key comparison involve tiny bars far apart (Exp. 1).
- Comparisons of unaligned segments (any stacked segment above the bottom one) are clearly worse than aligned ones, and other stacked segments around them add further error (Exp. 2).
- Two segments in the same stack, touching each other, get misread as a part-to-whole ratio (e.g., 30 vs 60 read nearer 33% than 50%); a gap or an intervening segment reduces this bias (Exp. 3, Discussion; Conclusion).
- Readers round (many answer in multiples of 5); errors are smallest near 0%, 50% and 100% (Exp. 4).

**Checks a skill could enforce**
- For each claim the chart is meant to support, identify the two marks compared: are they on a common baseline and adjacent (or sorted next to each other)? If not, re-arrange or add a direct-difference view.
- In stacked bars, only the baseline segment is aligned. If the stated finding relies on a non-baseline segment, change form (grouped bars, small multiples, or plot the series alone).
- If adjacent stacked segments are meant to be compared with each other (not to the whole), add a visible gap between them.

**Numbers worth keeping**
- Separation effect (adjacent vs separated, incl. distractors): 0.81 [0.59, 1.03] pp; separation alone (195 px apart): 0.70 [0.46, 0.99] pp; short distractors: 0.07 [−0.30, 0.43]; tall distractors: 0.28 [−0.04, 0.58] (§3.1.2, Figs. 3–4). Prior estimates: ~0.6 (Heer & Bostock) to ~1 pp (Cleveland & McGill).
- Reference bar 125 px vs 250 px: +0.74 [0.22, 1.29] pp; vs 375 px: +0.88 [0.41, 1.4] pp (§3.1.2, Fig. 5).
- Tall distractors raise error over none by 0.42 [0.23, 0.64] pp across adjacent and separated tasks (Fig. 6).
- Unalignment effect in stacked bars: 1.16 [0.80, 1.61] pp (Heer & Bostock 1.2; Cleveland & McGill ~2.0); unalignment alone 0.84 [0.59, 1.1]; stacked distractors add 0.50 [0.14, 0.91] (§3.2.2, Figs. 8–9).
- Marking dot in middle of the bar lowers error by 0.18 [0.04, 0.33] pp (Fig. 10) — enough to possibly reorder Cleveland & McGill's ranking of aligned-stacked vs separated bars (§3.2 Discussion).
- Divided (same-stack) bars: absolute error 7.38 [6.65, 8.23] pp (Heer & Bostock 4.7; Cleveland & McGill 6.6); one intervening bar makes it 0.87 [0.47, 1.3] pp easier (§3.3.2; Figs. 12–13).
- Exp. 4: true percents 1–100, reference bar 350–400 px; small percents overestimated, large ones underestimated; error function roughly symmetric around 50% (Fig. 15).

#### Skau & Kosara (2016), "Arcs, Angles, or Areas: Individual Data Encodings in Pie and Donut Charts", EuroVis/CGF 35(3) — [author PDF](https://media.eagereyes.org/papers/2016/Skau-EuroVis-2016.pdf) (full text read)
What it did: two MTurk studies. Study 1 isolated pie cues (full pie, donut, arc-only, angle-only for pie and donut, area-only); Study 2 varied donut hole size. Task: "What percentage of the whole is indicated?" for two-segment charts.

**Design standards it sets**
- Angle is the *least* useful pie cue; angle-only charts were far worse than pie, donut, arc-only or area-only (Study 1, Table 1).
- A donut is as accurate as a pie; hole size does not matter except for a very thin ring (Study 2, Table 2).
- Do not vary slice radius (decorative or data-driven); avoid nested donuts and radial bar charts, because readers rely on arc length and area (§5 recommendations).
- Exploded pies probably hurt summing of segments (§5).
- Both pies and donuts remain less accurate than bar charts (§5).

**Checks a skill could enforce**
- Pie/donut slices share one centre and one radius; no exploded slices when parts must be summed; no nested rings or radial bars for quantitative comparison.
- Donut ring thickness not near-outline (the 97%-inner-radius ring was the only worse variant).

**Numbers worth keeping**
- Study 1: 102 MTurk recruits, 92 analysed; 6 chart types × 8 = 48 judgments; values 3–97. Mean log2 error ± 95% CI: pie 1.032 ±0.138; donut 1.000 ±0.137; arc 1.294 ±0.128; angle (pie) 1.967 ±0.167; angle (donut) 2.279 ±0.157; area 1.306 ±0.125 (Table 1; F(5,4650) = 121.955, p < 0.001).
- Angle-only charts led to about 10% "opposite segment" answers vs about 3% for others (§3.1).
- Error grows with segment size for all but angle-only charts (Fig. 7).
- Study 2: 117 recruited, 96 completed; inner radius 0/20/40/60/80/97%; mean log error 1.327, 1.162, 1.289, 1.333, 1.257, 1.553 (Table 2; F(5,5754) = 4.37, p < 0.001); only the thinnest ring was worse.

#### Kosara (2019), "Evidence for Area as the Primary Visual Cue in Pie Charts", IEEE VIS short paper — [PDF](https://tableau.com/sites/default/files/2023-01/VIS-Short-3DPies.pdf) (full text read)
What it did: preregistered study (osf.io/7y842) using parallel-projected 3D pies, where projection distorts angle and arc length by large factors but leaves area share unchanged; participants matched the value on a 2D reference pie.

**Design standards it sets**
- Readers decode pies mainly by area, not angle (Abstract; §4). The "pies are read by angle" belief traces to self-reports in Eells (1926) (§2).
- 3D tilt hurts: steep viewing angles (30°, 15°) raise error; a 60° tilt did not differ from 2D (§4.3, Fig. 6). Slices pointing to the sides are read worse; front slices are underestimated (Fig. 7).

**Checks a skill could enforce**
- No 3D or perspective pies (or any 3D for quantitative marks).

**Numbers worth keeping**
- 80 Prolific participants, 90 trials each (7,200 responses); 4 view angles × 3 body heights × 3 value ranges × 3 rotations (§3).
- Model fit (main study): MAE area 2.2, angle 4.4, arc length 5.9; RMSE 3.2, 6.2, 8.4; AIC area 96,377 vs angle 98,329 (Table 1). Angle-model MAE about 2× and arc-model about 2.7× the area model (§4.2).
- 2.8% (204 of 7,200) responses were for the wrong slice (§4.2). View-angle effect on absolute error F(3,2269) = 67.66 (§4.3).
- Projection range for a 30° slice at 15° view: projected angle 8°–92° (Fig. 1).

#### McColeman, Yang, Brady & Franconeri (2022), "Rethinking the Ranks of Visual Channels", IEEE TVCG 28(1) (VIS 2021) — [PDF](https://bradylab.ucsd.edu/pdfs/McColemanEtAl2021.pdf); [arXiv](https://arxiv.org/abs/2107.11367) (abstract, methods, discussion, conclusion read) — *recent challenge to the classic ranking*
What it did: participants saw 2, 4 or 8 values briefly, then redrew them from memory, across six channels: bar position, line position, luminance (heat map), area (bubbles), length (misaligned bars) and angle; Bayesian multilevel model of bias, precision and error.

**Design standards it sets**
- The two-value ratio ranking did not hold for this reproduction task, even with 2 marks, and the new ranking changed with the number of marks (Abstract; Fig. 8).
- The number of marks and the values themselves mattered roughly an order of magnitude more than the channel; every channel was worse at 8 marks than at 4 (Abstract). Small values were systematically overestimated.
- Tentative guidance (authors say firm guidelines would be premature): bar position and length gave less bias and smaller error; angle degraded fastest as marks increased; luminance was most stable across mark counts; line position was surprisingly poor for reproducing values (§6 Implications).

**Checks a skill could enforce**
- Do not justify a chart choice by the channel ranking alone; state the task (read a value, compare two, see a trend, remember a pattern) and the number of marks.
- If readers must remember or compare many individual values, keep the number of marks the reader must hold small, or label key values.

**Numbers worth keeping**
- 30 + 29 undergraduate participants; 28,602 reproduced values; 2, 4, 8 marks; 13–15 trials per block (§3.3, §3.6).
- 4 marks is around typical visual working-memory capacity; 8 exceeds it (§3.2).


#### Spence & Lewandowsky (1991), "Displaying Proportions and Percentages", Applied Cognitive Psychology 5:61–77 — [scanned copy](https://classes.engineering.wustl.edu/cse557/spring2017/readings/displaying-proportions); [DOI](https://doi.org/10.1002/acp.2350050106) (summary, method, Experiments 1 and 4, general discussion read from page images, pp. 61–67, 73–75)
What it did: four lab experiments with statistically unsophisticated University of Toronto participants. Displays: pie chart, horizontal divided bar, vertical bar chart, and (Exps. 2–4) a table; 4–7 components summing to 100%. Two-alternative forced choice: "Which is larger, A or B?", "A or B+C?", "A+B or C+D?", under time limits (1.5, 3, 6 s; 1 s in Exp. 4).

**Design standards it sets**
- For simple comparisons of two parts, bars were slightly better than pies (about 3 percentage points in Exps. 3–4; about 6 in Exp. 2) (p. 74 Discussion).
- For comparisons of *combinations* of parts (A+B vs C+D), pies beat bars, and both charts beat tables (Exp. 4; Fig. 5; General Discussion p. 75).
- Graphs beat tables except for the simplest comparisons; the data do not support preferring tables for small datasets (p. 74).
- When the parts to compare are colour-coded, the number of components (4 vs 7) stopped mattering: earlier "more components = worse" effects came from searching for labelled parts, so highlighting the parts to compare helps (Exp. 4 Discussion).
- The authors conclude the traditional prejudice against pies is "misguided" for these part-to-whole tasks (Summary).

**Checks a skill could enforce**
- Part-to-whole chart whose question involves summing parts (e.g., "are A and B together more than half?"): a pie or a single stacked bar is acceptable; for comparing individual parts, use bars.
- Highlight (colour) the parts the reader must compare when there are many components.

**Numbers worth keeping**
- Exp. 1: 30 participants (3 task groups × 10), 3 displays × 3 component counts (4, 5, 7) × 3 deadlines (1.5, 3.0, 6.0 s) × 7 replications = 189 trials; responses slower than 1.5 s after offset counted as errors (1.9%–3.2%) (pp. 66–67).
- Exp. 4: 11 participants, 1.0 s exposure, colour-coded components: table 75% correct vs pie 86% and bar 84%; task means 88%, 82%, 76% from simplest to most complex; display × task interaction F(4,40) = 5.20, p < .01; Fisher LSD 8.2 points (p. 74).
- Percentages sampled from 5–60, with compared items differing by at least 1 point (p. 64–65).

#### Simkin & Hastie (1987), "An Information-Processing Analysis of Graph Perception", JASA 82(398):454–465 — *not read directly; described here only through Spence & Lewandowsky (1991, p. 75)*
- As summarised by Spence & Lewandowsky: readers use elementary routines — anchoring (e.g., mentally dividing a pie at 25/50/75%), scanning from the anchor, projection (a reference line from one bar top to another), and superimposition (mentally moving parts together). Their data showed pie-slice estimates are more accurate and faster near anchor values (25%, 50%).
- Skill use (tentative, secondary source): values near 25/50/75% are easiest to read off pies; gridlines or reference lines support the "projection" routine in bar charts.

### Inferences
- Make "put the measure the reader must compare on position against a shared baseline" the default encoding rule. The evidence is strongest for reading single values and comparing pairs. It is weaker for overview, averaging and pattern tasks (section 2).
- A poor layout (separated, unaligned or same-stack comparisons) costs about as much as a worse channel. A skill therefore needs an *arrangement* check as well as a *channel* check.
- A blanket "no pie charts" rule is not supported. The evidence supports a narrower rule. Use a pie or donut only for part-to-whole data when the question is about shares or sums of shares; the studies cover 2–7 parts. Never use 3D, exploded, varied-radius, nested or radial-bar variants. Use bars when individual parts must be ranked or compared.
- Squarified treemaps produce near-square tiles, which is the worst case for comparing areas. Use them for overview only, and print the values if tiles must be compared.
- The chart-size floor from Heer & Bostock (plot height of at least 80 px) matters mainly for sparklines and inline charts. Typical report charts pass it.

### Gaps
- The Cleveland & McGill originals (1984, 1985, 1986) were not read. Their numbers appear here only as Heer & Bostock (2010) and Talbot et al. (2014) report them.
- Simkin & Hastie (1987) appears only through Spence & Lewandowsky (1991).
- Davis et al. (2024) was seen as an abstract only. These notes cannot say which encodings individuals deviate on, or how often.
- Most studies here measure accuracy with no time pressure. Evidence on speed is thinner (Spence & Lewandowsky 1991; Javed et al. 2010; Kim & Heer 2018).

## 2. Task and data distribution

### Takeaway
- The best chart depends on what the reader must do. No form won every task in any of the task-by-chart studies read: Saket et al. (2018) tested 5 charts on 10 tasks, Albers et al. (2014) 8 time-series designs on 6 tasks, and Kim & Heer (2018) 12 encodings on 4 tasks.
- Position wins for reading and comparing single values. Tasks about aggregates (an average, a spread, the big picture) can favour encodings that let values blend, such as colour intensity or size, or designs that draw the aggregate directly. Albers et al. (2014) and Kim & Heer (2018) found this in experiments, Bertini et al. (2020) argue it, and Franconeri et al. (2021) review it.
- Features of the data change the answer. More categories and more overlapping points made colour-coded scatterplots worse for comparing group averages. A secondary quantity shown as mark size slowed reading of the main quantity (Kim & Heer 2018).
- People prefer familiar charts (tables, bars) even where those are not the best performers (Saket et al. 2018).

### Cited Findings

#### Saket, Endert & Demiralp (2018), "Task-Based Effectiveness of Basic Visualizations", IEEE TVCG — [arXiv PDF](https://arxiv.org/pdf/1709.08546) (abstract, results overview, discussion and guidelines read)
What it did: MTurk experiment (203 recruited, 180 analysed, 18 per task) comparing table, line chart, bar chart, scatterplot and pie chart on ten analysis tasks (retrieve value, filter, derived value, extremum, sort/order, range, anomalies, clusters, correlation, distribution), small datasets of 5–34 points, two datasets; time, accuracy and preference.

**Design standards it sets**
- No chart wins every task; effectiveness varies significantly with task (Abstract; §6 "No One Size Fits All").
- Aggregated over tasks, bar charts were fastest and most accurate; line charts had the lowest aggregate accuracy and speed but were best for correlation and distribution tasks (§5 overview).
- Pie charts matched bars and tables for retrieve, range, order, filter, extremum, derived and cluster tasks, but were worse for correlation, anomalies and distribution (§5; §6).
- Authors' guidelines: bars for clusters (G1); line charts for correlations (G2); scatterplots for anomalies (G3); avoid line charts when readers must read an exact value, partly because ticks were at fixed intervals (G4); avoid tables and pies for correlation (G5) (§6.3).
- Preferences track performance but not perfectly; people prefer familiar charts (tables, bars) even where they are not best (§6 "User Preferences").

**Checks a skill could enforce**
- Before choosing a form, the skill names the reader's task from a fixed list (retrieve, compare, rank, extremum, distribution, correlation, anomaly, cluster, trend) and justifies the form against it.
- If exact values must be read from a line chart, add point markers with labels or gridlines at the data positions, or use a table.

**Numbers worth keeping**
- 5 chart types × 10 tasks × 2 datasets; 5–34 data points; 180 analysed participants (§3–4).



#### Bertini, Correll & Franconeri (2020), "Why Shouldn't All Charts Be Scatter Plots? Beyond Precision-Driven Visualizations", IEEE VIS 2020 (short) — [arXiv PDF](https://arxiv.org/pdf/2008.11310) (full text read; position paper, no new experiment)
What it argues: the "position is best, so plot everything as dots" view rests on three weak premises: that two-value ratio accuracy is a good measure of perceptual precision; that perceptual precision is a good measure of a chart's usefulness; and that usefulness for communicating data is all a chart is for.

**Design standards it sets**
- Channel rankings should not be used alone to pick a chart; other perceptual tasks (seeing the big picture, trends, outliers, clusters) can favour "less precise" forms. Their example: for a 6 × 12 grid of values, a dot plot is the worst for the big picture, bars are better (redundant length/area), lines add slope cues, and a heat map is best for overview (§2, Fig. 2; Table 1 lists other perceptual tasks).
- Keep the ranking as a tool, not a law (Conclusion).

**Checks a skill could enforce**
- The chart choice record names the primary task; "position is most accurate" is acceptable as a reason only when the task is reading or comparing individual values.

**Numbers worth keeping**
- None (argument paper).

#### Albers, Correll & Gleicher (2014), "Task-Driven Evaluation of Aggregation in Time Series Visualization", CHI 2014 — [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC4204486/) (read through a fetch tool's extraction of the PMC full text; per-design accuracy values are in Fig. 4 and were not available as text)
What it did: MTurk, between-subjects by design; 360 participants in the main experiments (582 recruited incl. pilots); 8 time-series designs (line graph, modified stock chart, box plot, composite line+monthly-mean bars, colorfield, colour stock chart, colour weaving, event striping) × 6 aggregate tasks (point tasks: maxima, minima, range; summary tasks: averaging, spread, outliers); 32 scored stimuli each, shown 20 s.

**Design standards it sets**
- Match the design to the task: no encoding won every task (Discussion).
- Position designs were better for range; all colour designs were worse than position designs for range (Results: Range).
- For averaging, designs that explicitly show the monthly summary (composite line + mean bars, box plots, colour stock chart) or colour weaving did best (Results: Averaging).
- A raw line graph was the weakest position design for minima (Results: Minima).
- Showing the aggregate explicitly helps only if you know in advance which statistic the reader needs (Discussion: mapping variables).

**Checks a skill could enforce**
- If the reader's question is about an aggregate (monthly average, spread, outliers) of a long time series, compute and draw that aggregate explicitly rather than relying on readers to average a raw line by eye.

**Numbers worth keeping**
- Encoding main effects: maxima F(7,2016) = 45.8; minima F(7,1984) = 59.1; range F(7,1984) = 59.3; averaging F(7,1984) = 22.6; spread F(6,1736) = 36.8; outliers F(5,1488) = 28.3 (all p < .0001) (Results).
- Per-group n: 64 for maxima/minima/range/averaging, 56 spread, 48 outliers; $1.00 pay (Methods).


#### Kim & Heer (2018), "Assessing Effects of Task and Data Distribution on the Effectiveness of Visual Encodings", EuroVis/CGF 37(3) — [author PDF](https://idl.cs.washington.edu/files/2018-TaskDataEffectiveness-EuroVis.pdf) (abstract, tasks, results and data-effects sections read)
What it did: 1,943 MTurk participants; 12 encodings of a 3-field dataset (one category N, two quantities Q1 and Q2) using x, y, colour, size and faceting (row); 4 tasks: read a value, compare two values (value tasks), find the category holding the maximum, compare category averages (summary tasks); real datasets stratified by number of categories, records per category, and entropy.

**Design standards it sets**
- Averaged over tasks, putting the main quantity on position was best and agreed with the classic APT ranking (§4.1).
- But rankings changed with task: size encodings of the main quantity did well for summary tasks; colour encodings ranked in the top group for comparing averages (§4.2.2–4.2.3).
- A secondary quantity on size slowed reading of the main quantity on position (by at least 1.13×), more than putting the secondary quantity on colour: a size channel acts as a distractor (§4.1.2, §4.2.4).
- Faceted small multiples were accurate but slower, partly because readers had to scroll to see all panels (§4.1.1).
- Coloured scatterplots (category as hue) were good for comparing individual points but got worse for summary tasks as the number of categories or points grew and points occluded each other (Abstract; §4.3.1).

**Checks a skill could enforce**
- Colour-coded scatterplot with many categories or heavy overlap, used to compare group averages: flag; add the group means explicitly, facet, or switch to a dot/interval plot of group summaries.
- A secondary quantity mapped to point size on a chart whose main message is read from position: flag as a likely distractor; prefer colour or a separate panel.
- Faceted output must fit on one screen/page without scrolling.

**Numbers worth keeping**
- 1,943 participants; 12 encodings × 4 tasks (§3.5).
- Q2:size encodings ≥1.13× slower than Q2:colour on value tasks (p < 0.01) (§4.2.4).

### Inferences
- A chart-choosing skill should make the agent declare the reader's task before it picks a form. A short fixed list covers the tasks these studies tested: read a value, compare values, find an extreme, rank, compare aggregates, see a trend, see a distribution, judge a correlation, find anomalies or clusters.
- Map tasks to forms as defaults only:
  - value tasks: position on a common scale (bars, dot plots);
  - aggregate tasks: draw the aggregate itself (means, bands, a difference line), or use an encoding that pools values (a heat map);
  - relationship tasks: a scatterplot (section 5).
- When the task is unknown, pick the form that does reasonably well across tasks. Bars were best on aggregate in Saket et al.
- Saket et al. recommend line charts for correlation tasks. Kay & Heer (2016, section 5) put line charts in the lowest group for telling correlation strengths apart. The two studies used different tasks and measures. A scatterplot remains the safe default because it sat in the top group for both positive and negative correlation.

### Gaps
- Szafir et al. (2016) on ensemble coding was not obtained. Claims about averaging by intensity rest on Albers et al. (2014), Kim & Heer (2018) and the summary in Franconeri et al. (2021).
- The per-design accuracy figures in Albers et al. (2014) are only in Fig. 4, which could not be read as text. Kim & Heer's per-encoding rankings are also in figures.
- None of these studies used the large, messy datasets typical of analysis notebooks. Saket et al. used 5–34 points.

## 3. Comparison and arrangement

### Takeaway
- Layout decides which comparison readers make, not only how well they make it. Shown the same grouped-bar data, people drew different takeaways from overlaid, adjacent, vertically juxtaposed and stacked arrangements. Expert designers often guessed wrong about which arrangement suits which comparison (Xiong et al. 2022).
- Things to be compared should be close together, aligned and visually grouped:
  - Separating bars costs accuracy (Talbot et al. 2014).
  - Overlaid and mirrored layouts beat ordinary side-by-side small multiples for spotting the biggest change, and vertically stacked small multiples were worst (Ondov et al. 2018).
  - Connecting lines are the strongest grouping cue, then nearness, then shared colour or shape (Franconeri et al. 2021).
- Comparisons are slow and happen one at a time. A 12-bar chart holds 66 pairwise comparisons, and each takes a few hundred milliseconds. The designer must pick the comparison that matters and make it easy (Franconeri et al. 2021).
- For several time series, one shared chart is fastest for comparing values at the same time point. Small multiples win when the comparison spans the chart or there are many series (Javed et al. 2010).
- When the message is a relationship (a difference, a ratio), drawing that relationship directly saves the reader work, at some cost in context (Gleicher 2018). For two steep lines, plot the difference itself (Franconeri et al. 2021).

### Cited Findings

#### Ondov, Jardine, Elmqvist & Franconeri (2018), "Face to Face: Evaluating Visual Comparison", IEEE InfoVis/TVCG — [author PDF](https://cs.au.dk/~elm/pdf/face2face.pdf) (full text read)
What it did: crowdsourced staircase experiments (200 non-expert participants in total) comparing two data series laid out as stacked small multiples (common baseline), adjacent small multiples, mirror-symmetric small multiples, overlaid (superposed) charts, and animated transitions. Tasks: find the item that changed most (MAX DELTA) in bar, slope and donut charts; pick the more correlated pair of series (bar charts). Note: it did not test an explicit-difference chart.

**Design standards it sets**
- Superposition (overlay) beats standard juxtaposed small multiples for spotting the largest change, in line with prior advice (overlaid > adjacent > stacked) (§5).
- Mirror-symmetric small multiples beat ordinary side-by-side ones for bar charts in both tasks (§5.3, Exp. 2).
- Animation between the two states was best for spotting the biggest mover in bars and donuts, but gave no help for judging correlation; overlay was best for slopes (§5).
- There is no single best arrangement; the best layout depends on the task and the mark type (§6 Implications).

**Checks a skill could enforce**
- When the analysis question is "what changed most between A and B", put A and B in the same plot space (overlay, or slope chart) or plot the difference; do not leave it to two separate panels stacked vertically.
- When two juxtaposed bar panels must be compared, align them so they share an axis and, for two-way comparisons, consider mirroring them back to back.

**Numbers worth keeping**
- Bar MAX DELTA: arrangement effect F(2.98,137.23) = 103.23, ηp² = 0.69; animated better than overlaid (t(46) = 3.42, p = .001); mirrored better than horizontal (t(46) = 2.73) and vertical (t(46) = 4.82) small multiples (§5.3).
- Floor effect for bars: final-trial accuracy stacked 57%, adjacent 61%, mirrored 64% (titers 0.68, 0.64, 0.59, near the 0.75 cap) vs animated 74.6% (titer 0.35); cap reached on 28% of stacked, 15% adjacent, 6% mirrored, 5% overlaid, 0% animated trials (§5.4).
- Slopes: overlaid better than animated (t(45) = 10.13, p < .001) (Exp. 1B).
- Correlation task: to be reliably chosen over a pair with r = 0.20, the target pair needed r ≈ 0.70 when mirrored, 0.75 adjacent, 0.82 stacked (Exp. 2).

#### Javed, McDonnel & Elmqvist (2010), "Graphical Perception of Multiple Time Series", IEEE InfoVis/TVCG 16(6) — [author PDF](https://cs.au.dk/~elm/pdf/multilinevis.pdf) (full text read)
What it did: lab study, 16 engineering students, 216 trials each, comparing shared-space charts (one line chart with all series; braided graph) with split-space charts (small multiples; horizon graphs) for 2, 4 or 8 series at 48, 96 or 192 px total height, on three tasks: maximum at a given time (local), largest overall increase (slope), and comparing values at different time points per series (dispersed discrimination).

**Design standards it sets**
- One shared line chart is fastest when the comparison is local (same time point, values close together on screen) (§7).
- Small multiples (split space) are faster when the comparison spans a large visual distance, and they scale better as the number of series grows (§7; informal follow-up with up to 16 series).
- Simple line charts and small multiples were the most versatile; horizon graphs were slowest for the simple maximum task (§7.1–7.2).
- More series lowered correctness and raised time; less vertical space lowered correctness but not speed (a speed-accuracy trade-off) (§7).

**Checks a skill could enforce**
- Count series in one line chart. If many series overlap and the task is not a same-time comparison, switch to small multiples with a shared y scale (the study tested up to 8 in the main experiment).
- Small multiples for time series use identical y scales (the study used the same scale across panels).

**Numbers worth keeping**
- Design: 4 techniques × 3 series counts (2, 4, 8) × 3 heights (48, 96, 192 px) × 3 tasks = 108 conditions × 2 repetitions (§4.8).
- Visualization type did not affect correctness; number of series affected time (p ≤ 0.001); total chart size had no significant effect on time (§5, Tables 2–3).


#### Xiong, Setlur, Bach, Lin, Koh & Franconeri (2022), "Visual Arrangements of Bar Charts Influence Comparisons in Viewer Takeaways", IEEE TVCG (VIS 2021) — [arXiv PDF](https://arxiv.org/pdf/2108.06370) (methods, results, guidelines read)
What it did: 74 Prolific participants typed (and sketched) their takeaways from grouped bar charts (two groups × three elements) shown in four arrangements — vertically juxtaposed, adjacent (side-by-side groups), overlaid, stacked; takeaways were coded into 12 comparison types. A second study asked 45 visualization experts which arrangement they would use for each comparison.

**Design standards it sets**
- The arrangement changes *which* comparison people make: viewers compare bars that are aligned and close together (§5 Discussion; §7 Design Guidelines).
- Overlaid bars prompt "compare one bar to all others" (extremes, rankings) and "compare totals across elements"; vertical and adjacent arrangements prompt comparisons within one group (§5; Table 2).
- Expert intuitions about which arrangement serves which comparison were often wrong (§6): check arrangements against the intended takeaway rather than trusting a designer's instinct.
- Pair the arrangement with a caption that names the intended comparison (§7) — (captions are another researcher's area; noted only as the authors' advice).

**Checks a skill could enforce**
- Write the intended comparison as a sentence ("in each market, A vs B"; "which market sold most overall") before plotting; then verify the two (or more) things to be compared are adjacent and share an aligned baseline in the chosen arrangement.
- If the intended takeaway is "which single value is the largest/smallest", prefer an arrangement where all bars share one baseline (overlaid/grouped in one panel) rather than separate panels.

**Numbers worth keeping**
- Arrangement affected comparison type, χ² = 132.25, p < 0.001; overlaid favoured C3 (p = 0.001) and C4 (p = 0.037); vertical favoured C9 (p = 0.017); adjacent favoured C12 (p = 0.013); adjacent least likely to give C3 (p = 0.002) (§5 results).
- The most common takeaway type (one-to-one, across group, same element) did not differ by arrangement (§5).


#### Franconeri, Padilla, Shah, Zacks & Hullman (2021), "The Science of Visual Data Communication: What Works", Psychological Science in the Public Interest 22(3):110–161 — [PDF copy](https://data.europa.eu/sites/default/files/course/1.1_ScienceOfVisualDataCommunication.FranconeriEtAl2021.pdf); [DOI](https://doi.org/10.1177/15291006211051956) (review; abstract, perception/comparison/axis/grouping/convention sections and "Summary of Key Guidelines" read; uncertainty and risk sections skipped as out of scope)
What it is: a 50-page review of perception and graph-comprehension evidence written for non-specialists. Its core model: the visual system extracts global statistics (means, extremes, outliers) from a display at a glance, but comparisons between particular subsets are made one at a time and slowly.

**Design standards it sets**
- Position is the most precise channel for reading ratios; length, area, angle and intensity follow, but that ranking comes from one task (two-value ratio judgments) and does not always carry over to other tasks (sections "Visual channels are ranked by their perceptual accuracy" and "Design for perceptual accuracy across tasks").
- For judging an average across many values, intensity (heat map) beats position; for picking out particular values, position is far better (citing Albers et al. 2014; Correll et al. 2012).
- Comparisons are serial: viewers manage only a handful per second; a 12-bar chart already has 66 pairwise comparisons. So decide which comparison matters and make it easy (section "Vision Is Sluggish for Comparisons").
- Use grouping cues to control what gets compared; in rough order of strength: connecting lines, spatial proximity, then similar colour or shape (Fig. 8). Which variable is connected by lines in a line graph changes what readers can answer (citing Shah & Carpenter 1995).
- Highlight and annotate the single most important comparison; designers suffer a "curse of knowledge" and overestimate what others see (Fig. 11; Summary).
- Distortions to avoid: non-zero axes inflate differences; map data to circle *area*, not diameter; vertical gaps between two steep lines are hard to judge (plot the difference directly, as a "difference wave"); never encode intensity on top of varying intensity; nominal categories drawn as bar lengths "feel" metric; 3D projection distorts (Figs. 2–4, 18).
- Axis range: no blanket zero rule; consider the practically relevant range; the review relays Witt (2019)'s mean ± 0.75 SD option for standardized effects (section on axis truncation).
- Bars invite discrete comparisons, lines invite trends (citing Zacks & Tversky 1999); the intended message matters more than the data type (section "Respect associations...").
- Replace legends with direct labels where possible (citing Lohse 1993); avoid animation in most communication contexts (Summary).
- Visualize data with histograms and scatterplots before trusting summary statistics (Summary, citing Anscombe-style examples).
- Embellishments distract if unrelated to the data but related ones can help memory and engagement (Summary).

**Checks a skill could enforce**
- Count marks and the comparisons the chart demands; if more than a few comparisons are needed to see the point, highlight the key one (colour, annotation) or split the chart.
- The things to be compared are connected by a line or placed next to each other; things not to be compared are separated.
- Two steep series whose *gap* is the message: also plot the difference series.
- Bubbles/proportional symbols: radius ∝ sqrt(value) (area-true). Check the code: `s=` in matplotlib scatter is area in points², so pass a value proportional to the data, not its square; in D3, use `scaleSqrt` for radius.
- Up means more on y; larger values to the right on x; darker means more on light backgrounds.
- Legend count: if a legend maps more than a few series, prefer direct labels at line ends.

**Numbers worth keeping**
- Pandey et al. (2015) as reported here: zero-baseline vs truncated bar ratings ~1.5 vs 2.8 on a 1–5 scale (axis section).
- 93% of viewers doing a hard comparison task on blue dots failed to notice a dinosaur formed by green dots (section on capacity limits, Fig. 7).
- 12 bars → 66 pairwise comparisons; comparisons take "a few hundreds of milliseconds" each (same section).


#### Gleicher (2018), "Considerations for Visualizing Comparison", IEEE TVCG 24(1) (InfoVis 2017) — [NSF PAR PDF](https://par.nsf.gov/servlets/purl/10062070) (abstract and design-strategy sections read). Stands in here for Gleicher et al. (2011), "Visual comparison for information visualization", Information Visualization 10(4):289–309, whose full text was not obtained; the 2018 paper restates the 2011 taxonomy.
What it is: a framework, not an experiment. Comparison designs are juxtaposition (side by side), superposition (same space), and explicit encoding (draw the relationship, e.g., the difference), often combined (§6, Fig. 2).

**Design standards it sets**
- Explicit encoding (plotting the difference/ratio) needs the relationship to be known in advance and can strip context; superposition needs items similar enough to share a space and clutters with many items; juxtaposition puts the work of comparing on the viewer and scales badly for close comparisons (§6).
- Neither superposition nor juxtaposition scales to many items without a strategy (scan, select a subset, or summarise) (§5–6).
- With juxtaposition, identical layouts and scales reduce the viewer's burden; a shared reference item helps (§6).

**Checks a skill could enforce**
- For every comparison chart, record which of the three designs is used and why; if the message is the difference itself, add an explicit difference view.
- Juxtaposed panels share axis scales and layout order; a common reference (baseline series or line) appears in each panel when useful.

### Inferences
- The most useful gate in this area has four steps:
  1. Write the intended comparison as a sentence before plotting.
  2. List the marks that sentence involves.
  3. Check that those marks are adjacent, share an aligned baseline, and are grouped by a line, by nearness or by colour.
  4. Check that marks not meant to be compared are visually separated.
- Overlay two to a few series of the same kind. Switch to small multiples with shared scales when the series are many, overlap heavily, or must be compared at different x positions. The evidence tested up to 8 series (Javed et al. 2010), so any threshold above that is a judgement call.
- Animation helped people find the largest change in Ondov et al., but the PSPI review advises against animation in most communication settings. For static reports, overlay the series or plot the difference instead.
- Stacked bars support comparisons of totals and of the bottom segment only. Comparing any other segment needs a different arrangement.

### Gaps
- Zacks & Tversky (1999), on bars for discrete comparisons and lines for trends, was not read. It appears here only through Franconeri et al. (2021).
- Gleicher et al. (2011) was not read. Its taxonomy is taken from Gleicher (2018).
- Ondov et al. did not test charts that plot the difference directly. No experiment read here measures how much that helps.
- No direct evidence on legends versus direct labels was read. That topic belongs to another researcher; Franconeri et al. cite Lohse (1993).

## 4. Axes, scales and aspect ratio

### Takeaway
- The y-axis range changes how large a difference feels, in bar and line charts alike (Correll et al. 2020; Witt 2019).
  - Truncated bar charts inflated judged differences for 83.5% of participants across five studies; warnings only shrank the effect (Yang et al. 2021).
  - Broken-axis symbols and faded bar bottoms did not help (Correll et al. 2020).
- The reader's task matters. For judging gaps between bars, truncation did not reduce accuracy. For judging ratios or percent change, truncation that reverses the visual order of the ratios hurt badly (Long & Kay 2024, *recent*).
- The sources do not agree on whether bars must start at zero (see Synthesis, D1). They all agree the range should be chosen on purpose. Auto-fitted ranges make most effects look big; full 0–100 ranges make most look null or small (Witt 2019).
- Slope comparisons are not most accurate at 45° ("banking"). Wider-than-tall plots and a visible horizontal baseline help (Talbot et al. 2012). A series with structure at several time scales needs more than one aspect ratio (Heer & Agrawala 2006).
- A linear axis cannot show values more than about three orders of magnitude apart. Participants found ratios hard to read on log scales. Designs that show the power of ten and the leading digits by position did as well as or better than log bars (Batziakoudi et al. 2025, *recent*).
- No empirical source on dual y-axes was read (see Gaps).

### Cited Findings

#### Correll, Bertini & Franconeri (2020), "Truncating the Y-Axis: Threat or Menace?", CHI 2020 — [arXiv PDF](https://arxiv.org/pdf/1907.02035) (full text read)
What it did: three crowdsourced experiments rating "perceived severity" of a change (1–5 scale) while varying where the y-axis starts (0%, 25%, 50% of the range), chart type (bar vs line), question framing, and two "truncation warning" designs for bars (broken-axis glyph; gradient-faded bars). Experiment 3 also asked for the first and last values.

**Design standards it sets**
- Truncation inflates the felt size of a difference in both bar and line charts; chart type made no significant difference (Exp. 1). So "lines may be truncated, bars may not" is not supported as a perception claim.
- Broken-axis marks and faded bar bottoms did not reduce the inflation (Exp. 2–3): signalling truncation is not a fix.
- The bias is visual magnification, not misreading: people read the trend correctly but still felt it was bigger (Exp. 3).
- The authors reject a blanket "always include zero" rule: the designer chooses the axis range and so must decide what size of effect is meaningful and set the range to show it honestly (Discussion).
- Odd axis starts (e.g., 25%) make individual values harder to read; 50% gives easier anchors (Exp. 3).

**Checks a skill could enforce**
- For every chart with a non-zero y-axis start, record the reason in the code (comment) and the meaningful effect size it is scaled to show. (Whether bars may ever be truncated is disputed across sources; see Synthesis, D1.)
- Do not rely on axis-break glyphs to "excuse" a truncated bar chart.
- Pick axis start points that make round anchors (0, or a round number), not arbitrary values.

**Numbers worth keeping**
- Exp. 1: 40 participants; truncation level effect F(2,76) = 89, p < 0.0001; all three levels differed; bar vs line no effect (F(1,38) = 0.5, p = 0.50); framing effect tiny (−0.07 on the 1–5 scale vs +0.36 for starting at 25% instead of 0%). 78% answered the graph-literacy truncation item correctly; 45% mentioned axis manipulation unprompted.
- Exp. 2: 32 participants; no significant difference among standard, broken-axis and gradient bars (F(2,60) = 3.1, p = 0.05; post hoc n.s.).
- Exp. 3: 25 participants; severity still differed by truncation (F(1,20) = 11, p = 0.003); trend-estimate error unaffected (p = 0.96); value-estimate error higher when the axis began at 25% (F(1,20) = 8.3, p = 0.009).

#### Yang, Vargas Restrepo, Stanley & Marsh (2021), "Truncating Bar Graphs Persistently Misleads Viewers", J. Applied Research in Memory and Cognition 10(2):298–311 — [PDF copy](https://www.gwern.net/doc/psychology/cognitive-bias/2021-yang-4.pdf); [DOI](https://doi.org/10.1016/j.jarmac.2020.10.002) (full text read)
What it did: five studies (MTurk adults; Study 5 PhD students) rating how different two bars looked (1–7) for 20 zero-based and 20 truncated bar graphs (truncated graphs at a Graph Discrepancy Index of 500); tested explanatory warnings, a 1-day delay, graph literacy and quantitative training.

**Design standards it sets**
- Truncated bar charts make differences look bigger for most people, and a warning given just before viewing only shrinks the effect; it does not remove it (Studies 2–4).
- Self-rated graph literacy did not predict who is fooled; quantitative PhD students were slightly more resistant only without a warning (Abstract; General Discussion).
- The authors' rule: do not truncate bar axes; the zero rule is specific to bars, and line graphs or dot plots may be truncated because they do not encode value as length (General Discussion, "To Truncate or Not to Truncate"). When small differences matter, use another format than bars.

**Checks a skill could enforce**
- Bar (and area/column) charts: y-domain includes 0 and bars start at 0. Hard fail otherwise.
- If the meaningful difference is small relative to the values, switch from bars to dots/lines with a fitted range, or plot the difference itself.

**Numbers worth keeping**
- 83.5% of participants across the five studies showed the truncation effect; Cohen's d range 0.48–1.26 (General Discussion).
- Study 1: N = 24, d = 1.26 [0.63, 1.90]. Study 2 (all warned): N = 109, d = 0.54 [0.27, 0.82]; 85% (93/109) still showed the effect. Study 3: N = 119, d = 0.52 [0.26, 0.78]. Study 4: N = 157 (1-day delay), d = 0.53 [0.31, 0.76]. Study 5: 165 PhD students, d = 1.05 [0.82, 1.28] and 0.48 [0.32, 0.63] (results sections).

#### Long & Kay (2024), "To Cut or Not To Cut? A Systematic Exploration of Y-axis Truncation", CHI 2024 — [PDF](https://mucollective.northwestern.edu/files/2024-to_cut_or_not.pdf) (full text read) — *recent*
What it did: Prolific experiment (136 collected, 122 analysed) on grouped bar charts with four tasks: compare gaps, estimate a gap, compare ratios (percentage change), estimate a ratio; truncation was none, "monotonic" (keeps the ordering of the data relation) or "non-monotonic" (reverses the visual relation relative to the data).

**Design standards it sets**
- For judging differences (gaps) between bar lengths, truncation did not affect accuracy (Abstract; Conclusion).
- For judging relative growth (ratios/percent change), truncation that flips the visual ordering badly hurts accuracy; truncation that keeps the ordering performs like no truncation (Abstract).
- If the task is known and is about gaps, truncating to show the meaningful effect size is defensible; if the task is ratios or unknown, do not truncate a static chart (§6.1.4).

**Checks a skill could enforce**
- Before truncating a bar axis, compute whether any ratio/percent-change ordering between bars flips visually; if yes, do not truncate.
- Tie the axis decision to the stated reader task in code comments ("task: compare gaps" vs "task: compare growth rates").

**Numbers worth keeping**
- 122 analysed participants (11 failed attention checks), median completion 17 min; 4 practice + 42 test trials (§4–5).


#### Witt (2019), "Graph Construction: An Empirical Investigation on Setting the Range of the Y-Axis", Meta-Psychology 3, MP.2018.895 — [PDF](https://open.lnu.se/index.php/metapsychology/article/view/895/2084) (full text read)
What it did: 57 college students across 5 experiments judged the size of a group difference (null, small, medium, big) from bar graphs (Exps. 1–3, Exp. 3 with error bars) and line graphs (Exps. 4–5), each plotted three ways: full range (0–100), minimal range (just fits the data) and a "standardized" range centred on the grand mean (±0.5 to ±1 SD). Effect sizes were d = 0–0.8. Sensitivity = slope of judged vs actual effect size; bias = intercept.

**Design standards it sets**
- Make the visual size of an effect match its real size: sensitivity was best and bias smallest with a y-range of about 1–2 SD (Abstract; Results).
- Minimal (auto-fitted) ranges make most effects look big; full ranges make most look null or small (Results).
- Recommendation for fields with standardized effects: centre on the grand mean and extend about 0.75 SD each way (total ≈ 1.5 SD); never less than 1 SD; widen to include error bars and very large effects; keep scales consistent across related graphs; state the range in SD units in the caption (Discussion).
- Note the conflict: Witt's standardized range was applied to bar graphs too (Exps. 1–3, i.e., truncated bars), whereas Yang et al. (2021) and others insist bars start at zero.

**Checks a skill could enforce**
- Flag software-default "fit to data" y-ranges on charts whose message is the size of a difference; set the range deliberately and record why.
- For group-mean comparisons in standardized-effect fields (and only for dot/line forms if following the bar-zero rule), check y-range ≥ 1 SD of the outcome and around 1.5 SD.
- Related panels share a y-range.

**Numbers worth keeping**
- With the full range, participants called almost all effects (86%) null or small; with the minimal range, effects of d = 0.10–0.80 were called big on 49% of trials (Results).
- Standardized ranges per experiment: 2, 1.4, 1.2, 1.4 and 1 SD (Table 1).

#### Talbot, Gerth & Hanrahan (2012), "An Empirical Model of Slope Ratio Comparisons", IEEE InfoVis/TVCG 18(12) — [PDF](https://tableau.com/sites/default/files/2023-01/infovis2012-talbot-modelratiocomparisons.pdf) (abstract, methods, results, discussion read) — *weakens "bank to 45°"*
What it did: replicated and extended Cleveland et al.'s slope-ratio experiments (pilot with 8 PhD students, 1,176 responses; Exp. 1 model fit; Exp. 2 with 20 participants, 2,940 responses, with vs without a visible baseline under each line).

**Design standards it sets**
- Slope-ratio errors are generally *not* minimised at 45° (Abstract; §6.4). People use two strategies (compare angles, or compare heights), and the angle strategy makes large errors for steep lines.
- So flatter, wider aspect ratios than banking-to-45° methods are generally preferable for comparing slopes; their model picks consistently wider plots (§7.3).
- A visible baseline (horizontal reference) sharply reduced angle-judgment error at shallow angles (Fig. 8).
- Aspect-ratio choice has no simple rule yet (§9).

**Checks a skill could enforce**
- For line charts where rates of change must be compared, avoid tall, narrow plots; default to a wider-than-tall panel and check that the steepest segments are not near-vertical.
- Keep a visible horizontal reference (zero line or gridlines) in line charts whose slopes matter.

**Numbers worth keeping**
- The unexplained angle-error term implies a 2–4° angular misperception producing ~20% deviation in ratio estimates (§7).
- Angle model R² = 0.690 (Exp. 1).

#### Talbot, Gerth & Hanrahan (2011), "Arc Length-Based Aspect Ratio Selection", IEEE InfoVis/TVCG 17(12) — [PDF](https://tableau.com/sites/default/files/2023-01/infovis2011-talbot-arclengthbanking.pdf) (abstract and discussion read; algorithm paper without a user study)
- Proposes choosing the aspect ratio that minimises the curve's arc length at constant plot area; it is parameterization- and scale-invariant and gives a compromise near the geometric mean of earlier banking methods (Abstract; §5).
- The authors state they give no perceptual reasons to prefer their method; aspect-ratio "correctness" lacks a perceptual theory (§5 Discussion).
- Skill use: a deterministic, code-checkable default (compute arc-length-minimising aspect ratio), but not evidence-backed beyond its derivation.

#### Heer & Agrawala (2006), "Multi-Scale Banking to 45 Degrees", IEEE InfoVis/TVCG 12(5) — [author PDF](https://homes.cs.washington.edu/~jheer/files/2006-Banking-InfoVis.pdf) (abstract and background read; algorithm paper, no user study)
- Restates Cleveland et al.'s experimental basis: slope ratios of two segments are judged best when their orientation resolution is maximised, which for two segments occurs when the mid-angle is 45° (§2).
- Adds alternative banking criteria and multi-scale banking: trends at different frequency scales (e.g., long-run trend vs seasonal cycle) need different aspect ratios, so one chart per scale may be needed (Abstract).
- Skill use: when a series has structure at several time scales, a single aspect ratio cannot serve all; show a wide overview plus a zoomed or aggregated panel. Note Talbot et al. (2012) later found 45° is not where slope errors are smallest.


#### Batziakoudi, Cabric, Rey & Fekete (2025), "Lost in Magnitudes: Exploring Visualization Designs for Large Value Ranges", CHI 2025 — [arXiv PDF](https://arxiv.org/pdf/2404.15150) (abstract, study design, result discussion read) — *recent*
What it did: built a design space for values spanning several orders of magnitude (mantissa × 10^exponent), derived guidelines, then ran a crowdsourced test (150 collected, 132 analysed) of linear bar charts, log-scale bar charts, scale-stacked bars and two new designs (EplusM: a piecewise-linear "exponent plus mantissa" axis; Facet: one row per order of magnitude) on value retrieval, difference estimation and ratio estimation.

**Design standards it sets**
- A linear axis cannot show values more than about three orders of magnitude apart on a screen-sized chart (§2).
- Designs that encode both exponent and mantissa by position (EplusM, Facet) matched or beat log bars and scale-stacked bars on error, time and confidence, especially for ratio comparisons of values of similar or neighbouring magnitude (Result Discussion).
- Participants reported difficulty estimating ratios on log scales; linear bars did poorly in most tasks (Result Discussion).
- Evaluate per task: value retrieval showed little difference between designs; ratio estimation showed the largest differences (Result Discussion).
- Note on measurement: log relative error favours log-scale charts, which may explain conflicting earlier results (Result Discussion).

**Checks a skill could enforce**
- Data range check: if max/min of a plotted positive quantity exceeds ~10³, a linear axis will hide small values; choose log, or an exponent-plus-mantissa/faceted design, and label ticks with plain numbers (1k, 1M) rather than exponents.
- If a log axis is used for an audience expected to read ratios or differences, add value labels or tick marks at each power of ten with intermediate ticks.

**Numbers worth keeping**
- 132 participants analysed (10 failed attention checks, 3 missing trials, 4 low performance, 1 technical), median ~31 minutes (§6.5.2).

### Inferences
- One rule satisfies all four truncation sources at once:
  - Bars, columns and filled areas start at zero.
  - For dots and lines, choose the range from the smallest effect that matters, record that reason in the code, and keep related panels on the same range.
  - If a small difference is the point, switch from bars to dots or lines, or plot the difference itself.
- Make time-series panels wider than tall by default, and check that the steepest segments are not near vertical. Keep a zero line or light gridlines as a baseline.
- Use a log axis when values span more than about 10³, or when multiplicative change is the message. Label ticks as plain numbers (1k, 10k, 1M). If the audience must read ratios, consider one facet per order of magnitude.
- Treat arc-length and banking algorithms as fixed defaults, not proven optima. Their authors say aspect-ratio choice lacks a perceptual theory (Talbot et al. 2011).

### Gaps
- Dual y-axes (two variables on two scales): no study was read. Isenberg et al. (2011) concerns one dataset shown at two resolutions, and only its abstract was seen. Charts that cut out the zoomed region next to the full view did best; charts that overlay the two views should generally be avoided.
- Studies of how well people understand log scales (Menge et al. 2018; Romano et al. 2020) were not read.
- The original banking experiments (Cleveland, McGill & McGill 1988) were not read. They appear only through Heer & Agrawala (2006) and Talbot et al. (2012).
- Witt's standardized-range rule was tested with 57 students, on bar and line graphs only.

## 5. Distributions and raw data

### Takeaway
- Bar charts of means mislead in two ways:
  - Readers judge values inside the bar as more likely to be in the data than values equally far above it (Newman & Scholl 2012).
  - Bars hide outliers, bimodality, tiny samples and pairing (Weissgerber et al. 2015).
- These bars are common. In 2014 physiology papers, 85.6% used bar graphs for continuous data, and the median smallest group had 4 observations (Weissgerber et al. 2015).
- During analysis, a single default chart can hide data flaws (Correll et al. 2019):
  - Histogram bins from Sturges' rule hid gaps that doubling the bin count revealed.
  - Density plots were the most robust single view.
  - Dot plots need low opacity.
- For relationships between two variables, the scatterplot is the safest default. Stacked bar, area and line charts were among the worst for judging correlation (Kay & Heer 2016).

### Cited Findings

#### Newman & Scholl (2012), "Bar graphs depicting averages are perceptually misinterpreted: The within-the-bar bias", Psychonomic Bulletin & Review 19:601–607 — [author PDF](https://perception.yale.edu/papers/12-Newman-Scholl-PBR.pdf) (full text read)
What it did: six experiments (over 1,200 participants in total; students, community adults, online samples) showed a bar depicting a mean, then asked how likely a test value was to belong to the underlying data (9-point scale).

**Design standards it sets**
- People judge values inside a bar of means as more likely than values equally far from the mean outside the bar, as if the bar "contains" the data (Abstract). Holds with and without error bars, for rising and falling bars, from memory and while looking (Abstract; Exps. 1–5).
- The bias can shift decisions (Exp. 6) (General discussion).
- Authors' recommendation: show means as points, or show the distributions themselves; reserve bars for inherently one-sided quantities such as counts (General discussion).

**Checks a skill could enforce**
- If a bar's height is a mean (or median) of individual observations, replace it with a point estimate plus the raw data or a distribution view; bars are allowed for counts, sums and other quantities measured from zero.

**Numbers worth keeping**
- Exp. 1: inside-bar point rated 5.05 (SD 2.97) vs outside 3.00 (SD 2.87), t(74) = 3.06, p = 0.003.
- Exp. 4 (bar visible during judgment, 259 online participants): bias persisted, F(1,255) = 8.24, p = 0.004, smaller in size; Exp. 5 (both points rated, 201 participants): 73% rated the two equidistant points equally, but the other 27% still favoured the within-bar point (Exps. 4–5).

#### Correll, Li, Kindlmann & Scheidegger (2019), "Looks Good To Me: Visualizations As Sanity Checks", IEEE TVCG 25(1) (InfoVis 2018) — [preprint PDF](https://tableau.com/sites/default/files/2023-01/preprint_0.pdf) (full text read)
What it did: showed that histograms, density plots and dot plots can hide data-quality flaws (gaps/missing data, spikes/extra modes, outliers) depending on bin count, bandwidth and opacity; ran a lineup study (one flawed chart among 20; chance = 1/20) with 32 Prolific participants (30 analysed).

**Design standards it sets**
- No single distribution chart, or single parameter setting, reveals every data flaw (§6 Discussion).
- Default parameters hide flaws: Sturges' rule bins (7 here) hid gaps; doubling to 14 bins raised gap detection about five-fold (§5.3). The authors do not recommend Sturges' rule for sanity-check histograms; Freedman–Diaconis gave 13 bins for the same data (§6 Histograms).
- Density plots were the most robust overall, but oversmoothing (large bandwidth, e.g., Silverman's rule) hides gaps and modes while helping show outlier clusters (§6 Density Plots).
- Dot plots need low opacity to avoid overplotting turning into solid bands (§6 Dot plots).
- More "liberal" settings (more bins, smaller bandwidth, lower opacity) usually helped, except for outliers (§5.3).

**Checks a skill could enforce**
- In the analysis phase, plot each key distribution at least twice: a fine-grained view (many bins or small bandwidth, or a dot/strip plot at low opacity) and a smoothed view; never rely on one default histogram.
- Flag histograms built with Sturges' rule or fewer bins than Freedman–Diaconis would give.
- Flag dot/strip plots of many points drawn at full opacity.

**Numbers worth keeping**
- Overall flaw-detection accuracy 48.6% [46.1, 51.2] vs 5% chance; individuals ranged 11%–85%; mean response 10.9 s (§5.3).
- By flaw: spikes 58.8%, outliers 48.6%, gaps 38.6% (§5.3).
- By chart: density 56.8%, dot plot 48.3%, histogram 40.9%; density best for outliers (64.3% vs 39.8% histograms, 41.7% dot plots); histograms worst for gaps (25.5% vs 43.5% density, 46.8% dot plots) (§5.3).
- Gap detection: 7 bins ≈ 7% (near chance) vs 14 bins 36% (§5.3). Flaw sizes 10, 15 or 20 of 50 points; tested ranges: 3–50 bins, KDE bandwidth 0.1–0.25, dot radius 10–25 px, opacity 0.2–1.0 (§4–5).

#### Kay & Heer (2016), "Beyond Weber's Law: A Second Look at Ranking Visualizations of Correlation", IEEE TVCG 22(1) (InfoVis 2015) — [author PDF](https://idl.cs.washington.edu/files/2015-BeyondWebersLaw-InfoVis.pdf) (abstract, results, discussion read)
What it did: re-analysed Harrison et al.'s (2014) data on how precisely people discriminate correlations (just-noticeable differences, JNDs) across nine chart types and correlation direction, keeping the data Harrison et al. had dropped, using a Bayesian censored log-linear model with individual differences.

**Design standards it sets**
- Scatterplots are the safest default for showing a relationship between two variables: in the top group for both positive and negative correlations and with low person-to-person variation (Abstract; §7 Results; Fig. 9).
- Parallel coordinates work for negative but not equally for positive correlation (§7).
- Stacked bar, area and line charts fall in the lowest groups for judging correlation, some indistinguishable from chance (Fig. 8).
- Rankings of chart types should be partial (groups with credible differences), not strict orderings (§7).
- Weber's law fit is questionable; a log-linear model predicted better (Abstract; §8).

**Checks a skill could enforce**
- When the analysis question is "how are X and Y related", the primary chart is a scatterplot of X vs Y, not two series in stacked or dual charts.

**Numbers worth keeping**
- Each successive group in the partial ranking had at least about 1.5× better precision (lower JND) than the group below; the high-precision group was about 1.5–2× more precise than the medium group (§7; Fig. 8).
- The underlying data covered r = 0.3 to 0.8 only (§8).


#### Weissgerber, Milic, Winham & Garovic (2015), "Beyond Bar and Line Graphs: Time for a New Data Presentation Paradigm", PLOS Biology 13(4):e1002128 — [article](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.1002128) (read through a fetch tool's extraction of the full HTML)
What it did: systematic review of all 703 original research articles published January–March 2014 in the top 25% of physiology journals, plus worked examples of what bar graphs hide.

**Design standards it sets**
- Bar graphs (and mean ± error line graphs) of continuous data hide the distribution: very different datasets (outliers, bimodality, tiny n) produce the same bars (Fig. 1).
- Bars of paired/repeated data hide whether individuals changed consistently; show each subject's pair connected (Fig. 2).
- SE bars shrink with n and make group differences look bigger than SD bars (Fig. 3).
- For small samples, show every data point (univariate scatter/dot plots); summary statistics are not meaningful with a handful of observations (Recommendations).

**Checks a skill could enforce**
- Any chart of a continuous outcome by group with n per group below roughly the range the review found typical (median 4–10) must show individual points.
- Repeated-measures designs: lines connect each unit's observations.
- Every error bar's meaning (SD, SE, CI) and every group's n are stated (error-bar semantics overlap the uncertainty researcher's area; kept here only as a check).

**Numbers worth keeping**
- 85.6% of papers used at least one bar graph for continuous data; of those bar graphs, 77.6% showed mean ± SE and 15.3% mean ± SD (Results).
- Only 13.4% included a univariate scatterplot, 5.3% a box plot, 8.0% a histogram (Results).
- Median minimum group size per figure 4 (IQR 3–6); median maximum 10 (IQR 6–15); 75% of papers had a minimum group size of 2–6 (S2 Fig; Discussion).

### Inferences
- Gate for reporting: a chart of a continuous outcome by group shows the observations (small n) or their distribution (large n), with the mean as a point. Bars are kept for counts, sums and other quantities measured from zero.
- Gate for analysis:
  - Each key variable gets at least two distribution views with different smoothing: fine bins or a small bandwidth, plus a smoothed view.
  - Histogram bin counts are checked against the Freedman–Diaconis rule, not left at a Sturges default.
  - Dense point plots use partial opacity.
- Repeated measures: draw one line per unit across conditions.

### Gaps
- Matejka & Fitzmaurice (2017), Anscombe (1973) and Allen et al. (2019, raincloud plots) were not read.
- Rensink & Baldridge (2010) and Harrison et al. (2014) were not read directly. Harrison's data appear only through Kay & Heer's reanalysis, which covered r = 0.3 to 0.8 only.
- No study read compares box plots, violin plots, strip plots and raincloud plots for lay readers.
- The rule "with about 10 or fewer observations per group, show every point" is my threshold, drawn from the group sizes Weissgerber's survey found typical. No study tested that cut-off.

## 6. Minimalism versus embellishment

### Takeaway
- This question was not researched in this session. None of the primary studies was read: Bateman et al. 2010; Borkin et al. 2013; Haroz, Kosara & Franconeri 2015; Inbar, Tractinsky & Meyer 2007. Nor was any 2020–2026 replication. The only evidence in these notes is one line from a review: decoration unrelated to the data distracts, while decoration related to it can help memory and engagement (Franconeri et al. 2021, Summary).

### Cited Findings
- Franconeri et al. (2021), PSPI: see the source note in section 3. It is a secondary source for this question.

### Inferences
- Without the primary studies, the skill should neither ban nor require decoration on perceptual grounds. A defensible interim rule, from the review's summary: any decoration must relate to the data, and must not cover or crowd the marks used for comparison.

### Gaps
- All primary sources for this question are listed under Not read.

## 7. Recent work, 2022–2026

### Takeaway
- The recent papers read refine the classic results rather than overturn them. They shift the unit of advice from the channel alone to channel × task × number of marks × arrangement:
  - McColeman et al. (2022): the ranking built on ratio judgments did not hold when people recalled values, and the number of marks mattered most (section 1).
  - Xiong et al. (2022): arrangement steers which comparison people make, and experts' intuitions were often wrong (section 3).
  - Long & Kay (2024): truncation harms ratio judgments when it visually reverses their order, but not judgments of gaps (section 4).
  - Batziakoudi et al. (2025): for large value ranges, designs that show the power of ten and the leading digits by position beat log-scale bars on ratio tasks (section 4).
  - Davis et al. (2024, abstract only): individual readers can deviate credibly from the population ranking of encodings.
- Two 2026 arXiv papers turned up in searches but were not read: "Marks, Channels, and Dead Ends: Stop Running Graphical Perception Studies and Start Modeling Visualizations as Images" (arXiv 2608.07834) and "The Whole Warps the Parts: Attentional Certainty Modulates Ensemble-Induced Bias in Visualizations" (arXiv 2611.22885). Only their titles were seen, and nothing is claimed here about their findings.

### Gaps
- No systematic search of the VIS, CHI or EuroVis 2025–2026 proceedings was done. Recent coverage is limited to the papers above.

## Synthesis

### A. Recurring rules, with supporting sources
Counts include only sources read in this session, in full or in part. Abstract-only and secondary mentions are not counted. Each rule ends with a check that can run on the chart's code or on the rendered image.

**R1. Put the quantity the reader must compare on position along a common, aligned scale.**
- Sources (7): Heer & Bostock 2010; Talbot et al. 2014; Spence & Lewandowsky 1991 (single-part comparisons); Saket et al. 2018 (bars best across tasks); Kim & Heer 2018 (best when averaged over tasks); McColeman et al. 2022; Franconeri et al. 2021.
- Check (code): the field the chart's claim is about maps to x or y, not to size, colour, angle or area. Bars share one baseline. In stacked bars, the claim concerns only the bottom segment or the total.
- Limit: shown for reading and comparing values, not for overview or averaging tasks (see R2).

**R2. Choose the form from a declared reader task, not from the channel ranking alone.**
- Sources (10): Saket et al. 2018; Albers et al. 2014; Kim & Heer 2018; Bertini et al. 2020; Javed et al. 2010; Ondov et al. 2018; McColeman et al. 2022; Long & Kay 2024; Batziakoudi et al. 2025; Franconeri et al. 2021.
- Check (chart spec): the spec names one task from a fixed list (section 2, Inferences), and the form is on the allowed list for that task.

**R3. Put compared marks next to each other, aligned and grouped. Keep marks that are not meant to be compared apart.**
- Sources (6): Talbot et al. 2014; Ondov et al. 2018; Javed et al. 2010; Xiong et al. 2022; Gleicher 2018; Franconeri et al. 2021.
- Check (render or code): the marks named in the comparison sentence are in the same panel, next to each other (or sorted together), and share a baseline. A before/after comparison is overlaid, drawn as a slope chart, or plotted as a difference. It is not split across vertically stacked panels.

**R4. Pick the one comparison that matters, make it the easiest to see, and highlight it when there are many marks.**
- Sources (4): Franconeri et al. 2021; Spence & Lewandowsky 1991 (colour-coding the compared parts removed the cost of having more parts); Xiong et al. 2022; McColeman et al. 2022 (recall worsened with more marks; about 4 marks is typical working-memory capacity).
- Check (render): count the marks. If the reader must remember more than about 4 individual values, label or highlight them. If the claim rests on one comparison among many marks, that comparison is visually emphasised. (How to annotate is another researcher's area.)

**R5. When the message is a relationship (a difference, a ratio, an aggregate), draw it directly.**
- Sources (3): Gleicher 2018; Albers et al. 2014; Franconeri et al. 2021.
- Check (code): a claim about the difference between two series comes with a plotted difference series. A claim about the average or spread of a long series comes with that statistic drawn.

**R6. Avoid area, angle-only and 3D encodings for precise comparison. If area is used, make area, not radius, proportional to the value.**
- Sources (5): Heer & Bostock 2010; Skau & Kosara 2016; Kosara 2019; McColeman et al. 2022 (angle degraded fastest as marks increased); Franconeri et al. 2021.
- Check (code):
  - No 3D projection or perspective.
  - Bubble radius uses a square-root scale (`d3.scaleSqrt`; in matplotlib, `s` is an area, so make it proportional to the value).
  - Pie slices share one radius.
  - Treemap tiles that must be compared carry value labels.

**R7. Pies and donuts are acceptable for shares of a whole and sums of shares. Use bars to rank or compare single parts.**
- Sources (5): Spence & Lewandowsky 1991; Skau & Kosara 2016; Kosara 2019; Saket et al. 2018; Heer & Bostock 2010 (angle was not worse than length).
- Check (code): the values sum to a meaningful whole. No exploded, nested, 3D, varied-radius or hairline-ring variants. If the task is to rank or compare parts, use bars. The evidence covers 2–7 parts.

**R8. Truncating the value axis makes differences look bigger. Warnings, labels and axis-break symbols do not undo this.**
- Sources (5): Correll et al. 2020; Yang et al. 2021; Witt 2019; Long & Kay 2024 (for ratio judgments when truncation reverses their visual order); Franconeri et al. 2021.
- Check (code): read the y-domain minimum.
  - Bars, columns and areas whose minimum is not 0 fail. This is the conservative choice; see D1.
  - Lines and dots with a non-zero minimum need a recorded reason.

**R9. Set the axis range on purpose, against the size of effect that matters. Never leave it to auto-fit when the message is "how big".**
- Sources (4): Witt 2019; Correll et al. 2020; Long & Kay 2024; Franconeri et al. 2021.
- Check (code): an explicit domain is set, not the library's autoscale, on any chart whose claim is a magnitude. For standardized effects, Witt suggests a range of at least 1 SD, ideally about 1.5 SD centred on the grand mean.

**R10. Panels meant to be compared share scales, order and layout.**
- Sources (4): Gleicher 2018; Witt 2019; Ondov et al. 2018 (aligned and mirrored panels); Javed et al. 2010 (used one scale across panels as a design choice, not a tested factor).
- Check (code): shared or fixed axis scales across panels (`sharey=True`, fixed facet scales) and the same category order. Facets fit on one screen or page without scrolling (Kim & Heer 2018).

**R11. With few series and same-time comparisons, use one shared chart. With many series, or comparisons across the chart, use small multiples.**
- Sources (4): Javed et al. 2010; Kim & Heer 2018; Ondov et al. 2018; Gleicher 2018.
- Check (code or render): count series per panel and estimate overlap. Switch to small multiples when lines cross heavily or the task is not a same-x comparison. The tested range was 2–8 series.

**R12. For continuous data, show means as points with the raw data or the distribution, not as bars. Keep bars for counts and sums.**
- Sources (2): Newman & Scholl 2012; Weissgerber et al. 2015.
- Check (code): if a bar's height is a mean or median of observations, fail. Replace it with a point plus the individual observations (small n) or a distribution view (large n). Draw repeated measures as one line per unit.

**R13. During analysis, look at each distribution at more than one setting.**
- Sources (3): Correll et al. 2019; Weissgerber et al. 2015; Franconeri et al. 2021.
- Check (code):
  - The histogram has at least as many bins as the Freedman–Diaconis rule gives; Sturges' rule is not used.
  - There are at least two views with different smoothing.
  - Dense dot or strip plots have opacity below 1.

**R14. Show a relationship between two quantities as a scatterplot.**
- Sources (2): Kay & Heer 2016; Franconeri et al. 2021. Saket et al. 2018 differs (D5).
- Check (code): a claim about how X relates to Y comes with a scatterplot of X against Y. It does not rely on two series in stacked, area or separate charts.

**R15. For comparing slopes, use wider-than-tall plots with a visible baseline. If a series has structure at several time scales, use more than one panel.**
- Sources (3): Talbot et al. 2012; Heer & Agrawala 2006; Franconeri et al. 2021 (gaps between steep lines are hard to judge).
- Check (render): time-series panels are wider than tall, and a zero line or gridlines are present. Measure the rendered segment angles and flag near-vertical ones. The cut-off is a judgement call: the evidence shows steep lines are judged worse, not where to draw the line.

**R16. When readers must read values, include light gridlines and give the chart enough height.**
- Sources (3): Heer & Bostock 2010; Talbot et al. 2012 (a baseline reduced error at shallow angles); Saket et al. 2018 (exact values were hard to read from line charts with ticks at fixed intervals).
- Check (render): gridlines are present but light (alpha about 0.2, or a similarly light grey). Plot height is at least 80 px, and gridlines are at least 8 px apart.

**Rules resting on a single source.** These are worth keeping but weaker:
- Values spanning more than about 10³ should not go on a linear axis. Use a log axis, or a faceted or power-of-ten-plus-digits design, with ticks labelled as plain numbers (Batziakoudi et al. 2025).
- A secondary quantity shown as mark size distracts from the main quantity on position. Prefer colour or a separate panel (Kim & Heer 2018).
- Two touching segments in one stack get read as a part-to-whole ratio. If they are meant to be compared with each other, separate them with a gap (Talbot et al. 2014).
- Odd axis starting points (such as 25% of the range) make values harder to read. Start at round anchors (Correll et al. 2020).

### B. Disagreements
**D1. Must bar axes start at zero?** Four positions:
- Always (Yang et al. 2021). Truncated bars mislead most viewers, warnings do not fix it, and lines or dots should be used instead when small differences matter.
- No blanket rule (Correll et al. 2020). Bars and lines were equally affected, so the "bars no, lines yes" split is not a perceptual finding. The designer must choose a range that shows the meaningful effect.
- Standardized range, bars included (Witt 2019): centre on the grand mean and extend ±0.75 SD. Witt's Exps. 1–3 used bar graphs, and Franconeri et al. (2021) relay this option.
- It depends on the task (Long & Kay 2024). Gap judgments were not harmed; ratio judgments were harmed when truncation reversed their visual order.
- Resolution for the skill: zero-based bars are safe under all four positions. The live question is lines and dots, and there all four allow a deliberate, justified range.

**D2. Is the channel ranking a law?**
- The population ordering is supported by Heer & Bostock 2010, Talbot et al. 2014, and Kim & Heer 2018 (averaged over tasks).
- It is qualified or contradicted elsewhere:
  - Angle was not worse than length (Heer & Bostock 2010).
  - Pies are read by area (Skau & Kosara 2016; Kosara 2019).
  - The ranking shifts with task (Saket et al. 2018; Albers et al. 2014; Kim & Heer 2018; Bertini et al. 2020) and with the number of marks (McColeman et al. 2022).
  - A small marker dot inside the bars might reorder two of Cleveland & McGill's configurations (Talbot et al. 2014).
  - Individuals deviate from the population ranking (Davis et al. 2024, abstract only).

**D3. Pie charts.**
- Against: bars are more accurate for comparing single parts (Spence & Lewandowsky 1991; Skau & Kosara 2016), and pies are poor for correlation, anomaly and distribution tasks (Saket et al. 2018).
- For: pies are better for judging sums of parts (Spence & Lewandowsky 1991), and they matched bars and tables on several value tasks (Saket et al. 2018).
- The sources split by task rather than truly conflict.

**D4. Overlay, side by side, or animate?**
- Overlaid, mirrored and animated layouts were best for spotting the biggest change (Ondov et al. 2018).
- A shared chart was best only for comparisons at the same time point (Javed et al. 2010), and overlays clutter as items multiply (Gleicher 2018).
- Animation won Ondov's change task, yet the PSPI review advises against it in most communication (Franconeri et al. 2021).
- These are consistent once the task and the number of series are fixed.

**D5. Line charts for correlation.** Saket et al. (2018) recommend line charts for correlation tasks. Kay & Heer (2016) put line charts in the lowest groups for telling correlation strengths apart. The tasks and measures differ.

**D6. Weber's law for perceiving correlation.** Kay & Heer (2016) found that a log-linear model predicts discrimination better than the Weber's-law fits of earlier work (Rensink & Baldridge 2010; Harrison et al. 2014, neither read here).

**D7. Chart size.**
- Heer & Bostock (2010): a 40 px chart was clearly worse, with no gain beyond 80 px.
- Javed et al. (2010): total chart size did not affect time, but less vertical space lowered correctness.
- The two fit together: small charts cost accuracy, not speed.

### C. Classic claims weakened or overturned
- **"Pies are read by angle."** Overturned for the stimuli tested: area is the main cue (Skau & Kosara 2016; Kosara 2019). Kosara traces the angle belief to self-reports in Eells (1926).
- **"Angle is worse than length."** Not found by Heer & Bostock (2010).
- **"Never use pies."** Weakened (Spence & Lewandowsky 1991; Skau & Kosara 2016; Saket et al. 2018). Bars remain more accurate for single parts.
- **"Bank to 45°."** Weakened: slope-ratio error is generally not lowest at 45°, and wider plots do better (Talbot et al. 2012).
- **"Position is always best."** Qualified by task (Albers et al. 2014; Kim & Heer 2018; Saket et al. 2018; Bertini et al. 2020) and by the number of marks (McColeman et al. 2022).
- **"Truncated lines are fine, truncated bars are not, because of how people see them."** Correll et al. (2020) found no perceptual difference between bars and lines. Yang et al. (2021) keep the bar rule on the grounds that bars encode value as length.
- **"Axis-break symbols or warnings fix truncation."** Not supported (Correll et al. 2020; Yang et al. 2021).
- **"Graph-literate readers are not fooled."** Not supported. Self-rated graph literacy did not predict who was misled, and quantitative PhD students resisted only slightly, and only without a warning (Yang et al. 2021).
- **"Tables beat graphs for small datasets."** Not supported (Spence & Lewandowsky 1991).
- **"Charts can be strictly ranked for correlation, following Weber's law."** Kay & Heer (2016) support only partial rankings and found a log-linear model fits better.
- **"Default histogram bins are fine for checking data."** Sturges' rule hid gaps (Correll et al. 2019).

### D. How strong is this evidence?
- Most experiments used crowdworkers or students, simple synthetic stimuli, and one task at a time.
- The size of effects varies. Layout effects on a single judgment are small (about 1 pp for separation or misalignment) but systematic. Truncation effects are large (Cohen's d 0.48–1.26 in Yang et al. 2021).
- Few studies used data the size and messiness of an analysis notebook.
- Several rules rest on a single study (listed after R16).
- Embellishment and dual y-axes are not covered (section 6; section 4, Gaps).

### E. Suggested "Done when" gates for the skill
**Chosen when:**
- A reader task is declared from the fixed list (R2).
- The intended comparison is written as one sentence (R3, R4).
- The form is allowed for that task (R2, R7, R12, R14).

**Built when (code checks):**
- The main measure is on x or y (R1).
- There is no 3D, and any area encoding uses a square-root radius (R6).
- Bars start at zero (R8).
- Lines and dots have an explicit y-domain, with a recorded reason if it does not start at zero (R9).
- Panels share scales and order (R10).
- Means are shown as points with their data (R12).
- Relationships are scatterplots (R14).
- A range wider than 10³ gets a log or faceted scale (single-source rule).

**Checked when (on the rendered chart):**
- The compared marks are adjacent, aligned and grouped (R3).
- The key comparison stands out when there are many marks (R4).
- A difference is drawn when the difference is the message (R5).
- Series count and overlap are acceptable, or small multiples are used (R11).
- Time-series panels are wider than tall, with no near-vertical segments (R15).
- Gridlines are light, plot height is at least 80 px, and gridlines are at least 8 px apart (R16).
- Facets fit without scrolling (R10).

**Analysis views done when:**
- Each key variable has two distribution views at different settings.
- Histogram bins are at least the Freedman–Diaconis count.
- Dense point plots use partial opacity (R13).

## Not read
These sources were not accessed, or were seen only as an abstract, a search-result summary or a title. Nothing in these notes relies on them except where a note is marked "secondary" or "abstract only".

**Encoding accuracy**
- Cleveland & McGill (1984), JASA 79. Two copies failed (connection refused; timeout). Its numbers appear only as relayed by Heer & Bostock (2010) and Talbot et al. (2014).
- Cleveland & McGill (1985), Science 229. The PubMed page was behind a cookie wall.
- Cleveland & McGill (1986). Not obtained.
- Simkin & Hastie (1987), JASA 82. Secondary only, through Spence & Lewandowsky (1991, p. 75).
- Davis, Pu, Ding, Hall, Bonilla, Feng, Kay & Harrison (2024), "The Risks of Ranking: Revisiting Graphical Perception to Model Individual Differences in Visualization Performance", IEEE TVCG 30(3):1756–1771. Abstract only, through a search tool's summary; the [arXiv PDF](https://arxiv.org/pdf/2212.10533) exceeded the fetch size limit. Per the abstract, a Bayesian multilevel replication of Cleveland & McGill's comparison experiment finds that some individuals' accuracy patterns deviate credibly from the canonical ranking.

**Task and data**
- Szafir, Haroz, Gleicher & Franconeri (2016), "Four types of ensemble coding in data visualizations", Journal of Vision 16(5):11. The journal site and the university repository returned 403. It is mentioned only through Franconeri et al. (2021).

**Comparison and arrangement**
- Zacks & Tversky (1999), "Bars and lines". The manuscript link returned 404 and the publisher copy is paywalled. Secondary only, through Franconeri et al. (2021).
- Gleicher et al. (2011), "Visual comparison for information visualization", Information Visualization 10(4). The open-access link served Gleicher (2018) instead; the 2011 taxonomy is taken from that restatement.

**Axes and scales**
- Cleveland, McGill & McGill (1988), the original banking study. Seen only through Heer & Agrawala (2006) and Talbot et al. (2012).
- Isenberg, Bezerianos, Dragicevic & Fekete (2011), "A Study on Dual-Scale Data Charts", IEEE TVCG 17(12):2469–2478. Abstract only, through a search tool's summary of the [HAL record](https://inria.hal.science/inria-00638535); the lri.fr copy redirected. Per the abstract, cut-out charts that place the zoomed region next to the full view did best, and overlaid views should generally be avoided. This concerns one dataset at two resolutions, not dual y-axes.
- Menge et al. (2018) and Romano et al. (2020) on log scales. Not reached.
- Dual y-axes for two variables: no empirical study was found or read.

**Distributions and raw data**
- Anscombe (1973) and Matejka & Fitzmaurice (2017). Not reached.
- Allen et al. (2019), raincloud plots. The Wellcome Open Research page rendered empty; PMC was not tried.
- Rensink & Baldridge (2010) and Harrison et al. (2014). Not read directly; Harrison's data appear only through Kay & Heer's (2016) reanalysis.

**Minimalism versus embellishment**
- Bateman et al. (2010); Borkin et al. (2013); Haroz, Kosara & Franconeri (2015); Inbar, Tractinsky & Meyer (2007). Not reached, and no 2020–2026 replications were searched for.

**Recent work seen as titles only (2026, arXiv)**
- "Marks, Channels, and Dead Ends: Stop Running Graphical Perception Studies and Start Modeling Visualizations as Images", [arXiv 2608.07834](https://arxiv.org/pdf/2608.07834).
- "The Whole Warps the Parts: Attentional Certainty Modulates Ensemble-Induced Bias in Visualizations", [arXiv 2611.22885](https://arxiv.org/pdf/2611.22885).

**Cited only as relayed by Franconeri et al. (2021); originals not read**
- Pandey et al. (2015) on truncated bars.
- Shah & Carpenter (1995) on which variable a line connects.
- Lohse (1993) on legends.
- Correll et al. (2012) on averaging by colour.

**Read in part, or through a fetch tool's extraction rather than the raw text** (details in each source note)
- Read in part: Saket et al. 2018; Kim & Heer 2018; McColeman et al. 2022; Xiong et al. 2022; Gleicher 2018; Kay & Heer 2016; Talbot et al. 2011 and 2012; Heer & Agrawala 2006; Batziakoudi et al. 2025.
- Franconeri et al. 2021: the uncertainty and risk sections were skipped as out of scope.
- Spence & Lewandowsky 1991: pp. 61–67 and 73–75 only; Experiments 2–3 are known only through the discussion.
- Albers et al. 2014 and Weissgerber et al. 2015: read through a fetch tool's extraction. Albers' per-design values in Fig. 4 were not available.

