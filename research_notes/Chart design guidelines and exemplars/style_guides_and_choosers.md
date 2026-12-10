# Chart style guides and chart choosers: the checkable rules professional chart makers follow

Scope: newsroom, statistical-agency and design-system chart style guides, plus chart choosers. Read in this session (7–8 Dec 2026). Every rule below was read directly in the source named, unless marked "via fetch summary" (a page read through a summarising fetch tool, not line by line) or "inference". Out of scope (other researchers): perception experiments, title/uncertainty/deception research, colour science and accessibility standards (but each guide's own colour rules are recorded), canonical books, exemplar charts, automated linting.

Status: complete. Structure: Q1 source-by-source notes (each under "Design standards it sets", "Checks a skill could enforce", "Numbers worth keeping"); Q2 chart choosers; Q3 cross-guide table, recurring numbers, disagreements, and the "Not read" list at the very end.

## Q1. What concrete rules does each guide set? (source-by-source notes)

### Takeaway
The public guides that set real numbers are few: the ONS service manual (pixel-level type, stroke and colour specs, plus counts for gridlines, colours, panels, title words and annotation length), the Urban Institute guide (type sizes, widths, palettes, series caps), the Economist's 2017 style guide (widths, point sizes, stroke weights, colour order) and the BBC's bbplot theme (sizes, colours, export size, baseline). Everything else — FT, Datawrapper, RSS, the UK Analysis Function, Pew, the design systems and the academic "ten rules" papers — mostly sets qualitative rules with a few caps (series, colours, slices, panels). The rules they share are simple and checkable: bars from zero, units and source always present, message-first title with a descriptive subtitle, direct labels, one highlight colour against grey, sorted bars, light value-axis gridlines with an emphasised zero line, shared scales in small multiples, no 3D, no rotated text, and tight caps on series and colours (about 4–5).

### Cited Findings

#### 1. Financial Times: Visual Vocabulary poster and GitHub repo
Sources: poster PDF [Visual-vocabulary-en.pdf](https://github.com/Financial-Times/chart-doctor/blob/main/visual-vocabulary/Visual-vocabulary-en.pdf) (footer: "© Financial Times 2016-2019", CC BY-SA 4.0; credits Alan Smith, Chris Campbell, Ian Bott, Liz Faunce, Graham Parrish, Billy Ehrenberg-Shannon, Paul McCallum, Martin Stabe; "Inspired by the Graphic Continuum by Jon Schwabish and Severino Ribecca"); [repo README](https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary) (last commit to the chart-doctor repo: 12 Mar 2024, checked via GitHub API). The FT has not published a public house chart style sheet that I could find; the poster is a chooser with embedded rules, not a style guide.

Design standards it sets
- Choose a chart by the data relationship that matters most in the story; nine families: Deviation, Correlation, Ranking, Distribution, Change over Time, Magnitude, Part-to-whole, Spatial, Flow. The poster says the list is "not meant to be exhaustive, nor a wizard" (poster, "Designing with data" box).
- Column/bar for magnitude: "Must always start at 0 on the axis" (poster, Magnitude > Column).
- Lollipop: "does not have to start at zero (but preferable)" (Magnitude > Lollipop).
- Line: "the standard way to show a changing time series"; if data are irregular, consider markers (Change over Time > Line).
- Column for time series: "usually best with only one series of data at a time" (Change over Time > Column).
- Paired column: "can become tricky to read with more than 2 series" (Magnitude > Paired column).
- Frequency polygons: "Like a regular line chart, best limited to a maximum of 3 or 4 datasets" (Distribution > Frequency polygons) — the only place the poster puts a number on line count.
- Histogram: keep the gaps between columns small (Distribution > Histogram).
- Stacked column/bar: hard to read "with more than a few components"; area chart: "Use with care" because change in components is hard to see; pie: hard to compare segment sizes accurately (Part-to-whole; Change over Time).
- Slope: only if the data can be reduced to 2 or 3 points without losing the story.
- Isotype/pictogram: "use only with whole numbers (do not slice off an arm to represent a decimal)".
- Choropleth: "should always be rates rather than totals" with a sensible base geography; proportional symbols for totals (Spatial).
- Correlation: warn that readers assume causation "unless you tell them otherwise" (Correlation header).
- Ranking: "Don't be afraid to highlight the points of interest" (Ranking header). Bump charts: for large datasets group lines with colour.
- Radar and parallel coordinates: order the variables so they make sense to the reader; parallel coordinates "usually benefits from highlighting values".
- Line + column (an amount as columns, a rate as a line) is listed as a legitimate chart under Correlation and Change over Time; the README links two "be careful with dual axis" readings.
- Dot density maps: annotate the patterns the reader should see.

Checks a skill could enforce
- Bar/column/area value axis includes 0 (hard rule); lollipop/dot axes may be cropped.
- Line or frequency-polygon chart with more than 4 series: flag (FT's only stated count is 3–4).
- Grouped (paired) bars with more than 2 series: flag.
- Column chart over time with more than 1 series: flag as "usually" worse than a line.
- Choropleth encoding raw counts (not a rate or ratio): flag.
- Pictogram/isotype showing fractional units: flag.
- Chart choice can be audited by asking which of the nine relationships the title claims and whether the chart type sits in that family.

Numbers worth keeping
- 9 relationship families; frequency polygons/lines best at max 3–4 series; paired columns max 2 series; slope charts 2–3 points.

#### 2. The Economist: visual style guide, version 1.2 (updated 4 May 2017)
Source: "The Economist visual styleguide, Version 1.2 // Updated 4 May 2017", 25 pages, formerly at design-system.economist.com/documents/CHARTstyleguide_20170505.pdf; that URL now redirects to the design-system landing page, so I read the [Wayback Machine copy](https://web.archive.org/web/2019/https://design-system.economist.com/documents/CHARTstyleguide_20170505.pdf). It is nine years old; the current Economist chart style may differ (see Gaps).

Design standards it sets
- Anatomy (pp. 3, 6): red tag at top left; short headline in Econ Sans bold; descriptive subtitle in Econ Sans Condensed regular; "Where possible, put units and date information on a second line at smaller font size" (p. 6); source line at 75% black (p. 3); white background, no margins (2017 redesign, p. 3); y-axis numbers sit at the right; examples show headline titles that are puns or claims ("Where Tokyo leads", "The real deal") with a literal subtitle ("Ten-year government-bond yields, %").
- Type roles (p. 5): Econ Sans bold for headlines and oversize numbers ("use rarely"); Condensed medium for top-level labels, panel headings and coloured text; Condensed regular for subtitle and standard labelling; Condensed light for axis labels and source text.
- Footnote symbol order (p. 5): * † ‡ § ** †† ‡‡ §§.
- Panels (p. 3): 24pt spacer between panels; a short marker line above each panel heading.
- Leader-page charts (p. 8): "simplified as much as possible, with minimal grid lines and tick-mark labelling"; the emphasis is a clear overall message "rather than identifying values for every data point".
- Colour (pp. 11–12, 15): Econ Red #E3120B (brand tag); chart palette blue #006BA2, cyan #3EBCD2, green #379A8B, yellow #EBB434, olive #B4BA39, purple #9A607F, gold #D1B07C, red #DB444B, grey #758D99, each with an "equal lightness" 6-step scale. Standard colour order for lines (p. 15, read from the page image): 1 dark blue, 2 cyan, 3 mustard, 4 dark red, 5 teal, 6 mauve; a separate "high contrast alternatives" set.
- Line charts (p. 15) show a fixed colour order for 1 to 6 lines but state no maximum. Thermometer charts (dot/tick range plots, p. 17): the charting tool "will plot up to 6 colours but any more than 4 categories is probably too many and you should have a rethink"; "dot terminals" are the alternative "when lines are unclear". Thermometer colour order differs from the line order (cyan, dark red, mustard, blue, teal, mauve).
- Stacked bars (p. 14): swap colours for more than 4 categories; "Use grey for 'other' / 'dont know'"; with few categories, remove tick marks and label each segment; if categories form groups, reinforce with colour.
- Scatter (p. 18): subtitle summarises the chart and units go on axis labels; same weight and colour for x and y ticks; "use black for zero baseline only"; a highlight dot labels outliers; 50% opacity fill for bubbles; axis lines may be broken so they do not hide labels; on big scatters add explanatory labels; if colour categories are hard to tell apart, highlight the most important part instead.
- Pie/doughnut (p. 20): "Use with caution. Should probably be abandoned in favour of stacked bar if over 4 categories."
- Double scales (p. 21): useful for correlation and space, "But they can also be confusing/misleading"; avoid breaking the scales; if plotting above and below zero "make the zero lines align"; avoid mixing disparate measures "to force visual correlation"; avoid index value + inverted scale and misaligned baselines; if these rules cannot be met, split into panels or index the variables; colour the y-axis labels to match their series.
- Broken scales (p. 25): allowed on line, thermometer and scatter charts, not needed on indexed, negative or inverted scales; "DON'T BREAK SCALE ON BAR/COLUMN CHARTS - USE THERMOMETER INSTEAD".
- Highlighting (p. 25): colour for highlights central to the message; "neutral style" for secondary information such as estimates; highlight labels mark specific dates on the axis.
- Timelines and mobile (pp. 23–24): grey timeline labels when colour already categorises the data; dotted leader lines for labels on bar charts; on mobile rotate a timeline to run vertically, or compress it and list numbered labels below.

Checks a skill could enforce
- Bar/column: value axis starts at 0 and is never broken.
- More than 4 categories in a thermometer/dot chart, more than 4 pie slices, or more than 4 stacked categories: flag. (The guide sets no line-count cap; 6 colours is the tool's ceiling.)
- "Other"/"don't know" categories are grey.
- Zero baseline drawn darker (black) than gridlines; no other line uses the baseline style.
- Dual-axis chart: zero lines aligned; both axes span comparable proportional ranges; axis tick labels coloured like their series.
- Units and period appear in the subtitle (or on axis labels for scatters), not only in the source.
- Footnote markers follow * † ‡ § order.

Numbers worth keeping (pp. 4–9)
- Widths: 1 column 160pt (web 290px); 2 columns 332pt (web 595px); 3 columns 504pt; leader 117pt wide × 83.5pt fixed height (web 207px high); special-report widths 117/160/245/332pt. Web charts are built at print size and exported at 179.22% (leaders at 247.86%).
- Type (print, standard chart, p. 6): headline Econ Sans bold 9.5/11pt; subtitle Condensed regular 8/9.5pt; labels Condensed medium or light 7.5/9pt; axis labels Condensed light 7pt; source Condensed light 6.5pt at 75% black.
- Strokes (p. 6): gridlines 0.5pt; tick marks 0.4pt with heights 5/3/2pt.
- Panels: 24pt gap. Number boxes (p. 22): 12pt high, 6pt horizontal padding, minimum 6pt from box edge.
- Line colours: 1 to 6 in a fixed order (p. 15); 4 categories as the practical maximum for thermometer charts, and pies/stacked bars switch strategy above 4 (pp. 14, 17, 20).

#### 3. The Economist: Sarah Leo, "Mistakes, we've drawn a few" (27 Mar 2019)
Source: [Medium, The Economist](https://medium.economist.com/mistakes-weve-drawn-a-few-8cdd8a42d368), read via a Wayback copy dated 29 Apr 2020 (the live page refused automated fetches). Published 27 Mar 2019. The Economist publishes "around 40 charts" a week. Seven mistakes in three groups: misleading, confusing, failing to make a point.

Design standards it sets
- Truncating the scale (misleading): show every bar in full; the bar of interest was cut off, which hid its size and inflated the others. Same chart: three unexplained shades of orange/red were used to separate groups.
- Cherry-picking dual-axis scales (misleading): both scales fell 3 units, but one was a 14% fall and the other 7%; fix by setting ranges that show comparable proportional change. Lesson: "if two series follow each other too closely", check the scales.
- Wrong method (misleading): noisy individual polls joined by a line looked erratic; plot the polls as points with a smoothed trend. When a line chart does not start at zero, leave space under the lowest point; she cites Francis Gagnon's rule of leaving at least 33% of the plot area free.
- "Mind-stretch" too far (confusing): a dual-axis chart combining an all-negative and an all-positive series with different baselines; fix by splitting into two charts.
- Confusing colour (confusing): a change of colour "often implies a categorical change"; keep one colour, lower the opacity of unlabelled points, and use type (bold for the focus country, italics for the average) to pick out items.
- Too much detail (no point): ten coloured stacked series; keep only the countries the text mentions and pool the rest into "Others".
- Lots of data, not enough space: if the chart cannot fit, cut data or show an average.

Checks a skill could enforce
- Bars: no truncation; every bar drawn in full.
- Line chart with a non-zero baseline: at least about a third of the plot height free below the lowest data point.
- Dual axes: compare the percentage change each axis spans; flag if they differ much (her example: 14% vs 7%).
- Colour difference without a category difference: flag (for example, "labelled" points coloured differently).
- Highlighted series should match what the text discusses; everything else pooled as "Other" or greyed.

Numbers worth keeping
- 33% minimum free space under a truncated line chart (Gagnon, as cited); about 40 charts a week.

#### 4. BBC Visual and Data Journalism: bbplot package and R cookbook
Sources: [bbplot `bbc_style.R`](https://github.com/bbc/bbplot/blob/master/R/bbc_style.R) and [`finalise_plot.R`](https://github.com/bbc/bbplot/blob/master/R/finalise_plot.R) (source code read in full); [cookbook source `index.Rmd`](https://github.com/bbc/rcookbook/blob/master/index.Rmd) (published at [bbc.github.io/rcookbook](https://bbc.github.io/rcookbook/)). Last commits: bbplot 7 Feb 2019, rcookbook 24 Jan 2019 (GitHub API). Old, but it is the BBC's published house theme.

Design standards it sets
- Theme (`bbc_style()`): Helvetica throughout; title 28 bold #222222; subtitle 22 with 9pt top and bottom margin; no caption in the theme (the source goes in a footer); legend at top, left-aligned, no legend title, no key background, legend text 18 #222222; no axis titles; axis text 18 #222222; no axis ticks; no axis lines; no minor gridlines; major y gridlines only, colour #cbcbcb; no x gridlines; blank panel background; facet strip text 22, left-aligned, white strip.
- Footer (`finalise_plot()`): left-aligns title, subtitle and caption; draws a full-width rule above the footer; "Source: …" text at font size 16 at bottom left; logo at bottom right; default export 640 × 450 px.
- Baseline: "our design style ... is to add a vertical or horizontal baseline to our charts": `geom_hline(yintercept = 0, size = 1, colour = "#333333")` on line, bar, histogram and area examples.
- Lines `size = 1`; example colours #1380A1 (blue), #FAAB18 (amber), #990000, #588300; single-series bars all one colour (#1380A1).
- Titles: short claims ("Reunion is highest", "We're living longer", "Asia's rapid growth"), subtitles state the measure and period ("% of population by life expectancy band, 2007"); units on the last tick label ("80 years") instead of an axis title.
- Legends: "it's better to label data directly with text annotations"; if a legend stays, reverse it to match the order of stacked bars.
- Annotations: `geom_label` with no border, colour #555555, Helvetica, size 6; leader lines and curved arrows `size = 0.5` in #555555.
- Horizontal bars: swap to vertical (x) gridlines.
- Small multiples: "It's always best to use the same y axis scale across small multiples, to avoid misleading"; free scales only when needed.
- Number formats: thousands separator ","; "%" suffix; "2bn" style abbreviations on ticks.

Checks a skill could enforce
- Title and subtitle present and left-aligned; no axis titles (units live in subtitle or tick labels).
- Exactly one family of gridlines (y for columns/lines, x for horizontal bars); no minor gridlines; no ticks; no axis lines.
- Zero baseline present and darker/heavier than gridlines (#333333, size 1 vs #cbcbcb).
- Legend at top or absent; direct labels preferred.
- Source line present at bottom left.
- Facets share the y scale unless a free scale is justified.

Numbers worth keeping
- Title 28 / subtitle 22 / axis and legend text 18 / facet titles 22 / source 16 (ggplot points); export 640 × 450 px; gridline #cbcbcb; baseline #333333 at size 1; line size 1; annotation lines 0.5.

#### 5. Urban Institute Data Visualization Style Guide
Source: [urbaninstitute.github.io/graphics-styleguide](https://urbaninstitute.github.io/graphics-styleguide/), "Last updated: August 27, 2025" (via fetch summary of the full page).

Design standards it sets
- Typography (Chart Typography and Sizing): Lato (Arial fallback). Title Lato Black, title case; subtitle Lato Italic, sentence case; axis titles, axis labels and data labels Lato Regular; legend Lato Regular; source and notes Lato Regular; all text inside a figure in sentence case.
- Chart parts: titles short and left-aligned, an active title that draws a conclusion where possible; mention the unit once, in the subtitle or the y-axis label; subtitles carry time period, frequency, units, geography; every figure has a source; notes define acronyms ("FPL = federal poverty level"); asterisks only for significance levels.
- Legend: across the top between the subtitle and the y-axis label, entries in the order of the data; prefer direct labels and drop the legend when possible. Data labels sit next to their data and use the chart's units.
- Colour: main colours cyan, grey, black; yellow and magenta secondary, for highlighting; one group: avoid grey (it "loses focus"); two groups: avoid blue-and-red except for political data; do not use blue for men and pink for women; eight groups is "really too many"; diverging palettes have a labelled centre; same colour for the same group across charts; highlight with pink or yellow, the rest blue, black or grey; contrast aims at WCAG 2.0 AA (4.5:1 normal text, 3:1 large text).
- Best practices ("absolutes"): bar value axes start at zero; avoid dual axes except temperature conversions and Pareto charts; pies fewer than 5 slices; avoid 7 or more categories or series; avoid 3-D; use log scales with care; small multiples use the same type, shape, size and scale, with scales that "start and end at the same values"; order panels meaningfully; reference lines at their exact position.
- Chart types: bars — start at zero, bar width about twice the gap, one colour when all bars measure one variable, with data labels drop the value axis and gridlines, right-align horizontal-bar category labels; stacked bars — no more than 5–6 series; dot plots — at most two dots per group, arrow for direction; line charts — label directly, no markers on long series (circles if markers), at most 5–6 lines, grey thin context lines with a slightly thicker coloured highlight, legend at top in line order; sparklines — mark first, last, high and/or low; slope charts — two points only; area charts — start at zero, round intervals of 1, 2, 5 or 10, abbreviate dates ('90); pies — clockwise from 12 o'clock, largest to smallest, label slices directly, totals 100%, pool small values into "other"; waffles — 10×10 grid, one unit = one percentage point; scatter — circles, best-fit line "only slightly darker than the gridlines"; bubbles sized by area; heatmaps sorted logically; box plots define the whiskers; fan charts darkest at the centre; choropleths — blue sequential ramp, diverging for +/− change with a labelled midpoint.
- Accessibility: alt text for web charts, about 160 characters or less, without "picture of".

Checks a skill could enforce
- Bar/area value axis at 0; line ≤ 6 series; stacked bar ≤ 6 series; pie < 5 slices; any chart with ≥ 7 categories/series flagged.
- Legend, if present, sits above the plot and its order matches the data order.
- Unit stated exactly once (subtitle or y-axis title).
- Horizontal bar labels right-aligned; bars wider than the gaps (≈ 2:1).
- Grouped dot plot: ≤ 2 dots per row.
- Waffle: 100 cells; bubbles scaled by area.
- Text in sentence case except the title.

Numbers worth keeping (Chart Typography and Sizing; Colour; Chart Examples)
- Title 12pt PDF / 20px web; subtitle 10pt / 16px; legend 9.5pt / 14px; axis titles, axis labels, data labels 8.5pt / 12px; source and notes 8pt / 11px; figure number 8pt / 11px.
- Full-width chart 760px web or 6.25 in PDF; half-width PDF 3.13 in.
- Palettes (8 steps each, light to dark). Cyan ramp #CFE8F3 … #1696D2 … #062635; main highlight magenta #EC008B, yellow #FDBF11; diverging order #CA5800, #FDBF11, #FDD870, #FFF2CF, #CFE8F3, #73BFE2, #1696D2, #0A4C6A.
- Max series: lines 5–6; stacked 5–6; pie < 5; categories < 7; 8 groups "really too many". Bar width ≈ 2 × gap. Alt text ≈ 160 characters.

#### 6. UK Office for National Statistics (ONS) Service Manual: data visualisation
Sources (all under [service-manual.ons.gov.uk/data-visualisation](https://service-manual.ons.gov.uk/data-visualisation); no page shows a last-updated date; some pages are marked BETA; all via fetch summary): [Chart text](https://service-manual.ons.gov.uk/data-visualisation/guidance/chart-text), [Axes and gridlines](https://service-manual.ons.gov.uk/data-visualisation/guidance/axes-and-gridlines), [Annotations](https://service-manual.ons.gov.uk/data-visualisation/guidance/annotations), [Ordering in charts](https://service-manual.ons.gov.uk/data-visualisation/guidance/ordering-in-charts), [Chart typography](https://service-manual.ons.gov.uk/data-visualisation/build-specifications/typography), [Chart elements](https://service-manual.ons.gov.uk/data-visualisation/build-specifications/chart-elements), [Using colours in charts](https://service-manual.ons.gov.uk/data-visualisation/colours/using-colours-in-charts), [Line chart](https://service-manual.ons.gov.uk/data-visualisation/chart-types/line-chart), [Bar chart](https://service-manual.ons.gov.uk/data-visualisation/chart-types/bar-charts), [Pie and doughnut](https://service-manual.ons.gov.uk/data-visualisation/chart-types/pie-and-doughnut-charts), [Small multiples](https://service-manual.ons.gov.uk/data-visualisation/chart-types/small-multiple-charts). The most numerically complete public guide found.

Design standards it sets
- Titles (Chart text): 15 words or fewer, front-loaded, active voice, sentence case, describe the main trend; "If the trend in the title is not the most prominent visual trend", change the data or the chart type; bulletins use "Figure X:"; interactive tools may use an "Explore …" title.
- Subtitles: statistical measure, geographic coverage, time period, in that order, comma-separated, not repeating the title.
- Source directly after the chart: "[Name of publication or source of data] from [Name of organisation]". Footnotes short, chart-specific, never cross-referenced.
- Axis titles show the unit, kept short ("Percentage of adults", "£ million"); not needed for category or date axes. Put % and currency symbols on tick labels; other units only in the axis title or subtitle.
- Dates: four-digit years; months in full where possible (short forms allowed except June and July); Q1–Q4 allowed.
- Axes: bar and area charts "should always start at zero"; line charts and scatter plots may start above zero (data 92–100 → start at 90) but start at zero if the trend stays clear (data 2.5–9.5 → start at 0); leave a gap of about one quarter to one third of the chart between the axis start and the lowest point; extend the axis to the next gridline; with negative values include at least one gridline below and one above zero; same scale for comparable charts; avoid log scales except odds ratios (log base 2); avoid dual axes; time runs left to right (oldest at top if vertical); categories on the vertical axis.
- Gridlines: every numeric axis has gridlines except time axes (ticks, no gridlines); categorical axes have neither ticks nor gridlines; zero line emphasised (index charts: emphasise 100; a non-zero axis start is not emphasised); round intervals (0, 5, 10 … or 0, 250, 500 …; not 0, 7, 14); label every gridline; no unlabelled minor gridlines.
- Annotations: around 50 characters (10–12 words), one sentence, close to the data, with white space; line and range annotations always carry text; essential information also in the main text.
- Ordering: sort categories by value, highest first, never alphabetically, unless there is a natural order (age, income bands); totals first, "other" and "did not answer" last; women before men; older periods before newer; stacked segments in the same order in every bar; small multiples sorted by one chosen value and kept in the same order across sets.
- Colour: one colour (Ocean blue) when there are no categories; "Always use five colours or fewer" for categories; never reuse a colour within a chart; highlight orange #f39431 with the blues and greens, grey for less important categories; chart colours meet 3:1 contrast; text below 4.5:1 only for large text; darker text versions of light colours for labels; same colour for the same category across a release.
- Line charts: avoid markers unless few points, irregular intervals or flow data; leave gaps for missing data; stepped lines for values that change at discrete points; 5 or fewer points → consider a column chart; add context lines (average, previous year).
- Bar charts: horizontal by default, columns for time series; "always start from zero"; if a non-zero start is needed use a dot plot; largest to smallest.
- Pies: ideally 3 or 4 categories, avoid more than 6; clockwise from 12 o'clock, largest first, "other" last; label directly, legend only when space is tight (mobile); never for rates, incomplete wholes or totals above 100%; do not compare several pies (use stacked bars).
- Small multiples: same x and y scales in every panel (index the data if magnitudes differ); 12 panels or fewer; context in every panel (a reference line or all series in grey behind); annotation labels only on the first panel.

Checks a skill could enforce
- Title word count ≤ 15; subtitle has measure, place, period; source line pattern present.
- Bar/area axis includes 0; truncated line axis leaves 25–33% of the plot below the lowest point.
- 6–10 labelled gridlines on desktop, 3–6 on mobile; round tick steps; no minor gridlines; no gridlines on time or category axes.
- Zero gridline heavier/darker than other gridlines.
- Categorical colours ≤ 5, none repeated; colours meet 3:1 against the background.
- Bars sorted by value unless the category is ordinal; "Other" last.
- Pie ≤ 6 slices (aim 3–4), starts at 12 o'clock, clockwise, descending.
- Small multiples ≤ 12 panels, shared scales.
- Annotation text ≤ ~50 characters.
- Alt text 100–200 characters, pattern "A [chart type] showing that [title]."

Numbers worth keeping (Chart typography; Chart elements; Colours)
- Font: "Open Sans", Helvetica, Arial; default text #222222; minimum 14px (12px in small multiples).
- Title 700 weight 20px/26px; subtitle 600 16px; source 400 16px #707071; axis titles and numeric axis labels 14px #707071; category labels, legend and annotations 14px #414042; direct labels 600 weight 14px (line labels in the series colour).
- Zero gridline 1.5px #B3B3B3; other gridlines and ticks 1px #D9D9D9; dashed guidelines 1px, 2px dash/2px gap; reference line 2px dashed 4/4 #B3B3B3; arrows 1px #414042; range shading #ECECEC.
- Legend above the chart, left-aligned, horizontal, wrapping; swatches: 12px circle, 20px × 3px line.
- Scatter symbol order: circle, square, triangle, diamond.
- Categorical palette: #206095, #a8bd3a, #871a5b, #f66068, #05341a, #27a0cc, #003c57, #22d0b6, #746cb1; highlight #f39431.
- Counts: ≤ 5 colours; ≤ 12 panels; pie 3–4 ideal, ≤ 6; title ≤ 15 words; annotation ≈ 50 characters; alt text 100–200 characters; gridlines 6–10 desktop / 3–6 mobile; truncated-axis gap 1/4–1/3.

#### 7. UK Government Analysis Function: "Data visualisation: charts"
Source: [analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/), published 19 May 2022 (no later update date shown; some embedded examples dated 2023). Via fetch summary.

Design standards it sets
- Titles: at least one; best practice is two, a headline title plus a statistical subtitle stating data, geography and period; "Figure n" prefix; titles and source text belong in the web page body, not baked into the image.
- Source: "[publication, survey or other source] from the [organisation]", linked; a data download link under each chart, with file type and size.
- Fonts: sans serif; no minimum size set.
- Lines: no fixed thickness, but "Very thin lines are hard to see"; avoid unnecessary markers.
- Gridlines: maximum of ten, "fewer, lighter gridlines" preferred, light grey; avoid "thick or dark gridlines".
- Axis lines: a y-axis line is optional, needed only where the axis is broken; then the x-axis line matches gridlines and the y-axis and break symbol are darker.
- Zero: "Do not break the numerical axis on bar charts"; line charts may break the y-axis "when necessary", shown with a break symbol, starting at a rounded number, and mentioned in alt text.
- Aspect ratio: keep line charts "reasonably neutral" so change looks neither extreme nor flat; chart no wider or narrower than the surrounding text.
- Tick labels: right-align y-axis values; thousands commas (121,576); horizontal text only (transpose the chart or change units if labels do not fit); continuous axes label the ticks, categorical axes label between ticks.
- Legends: avoid unless necessary; label lines directly at the right-hand end in black or dark grey text (colour text only when lines are very close); if a legend is unavoidable, match its order to the data; pies: no key, label the slices.
- Ordering: rank bars by value unless there is a natural order; stacks most to least important, then rank bars by the first segment; pie slices ranked by size, starting at 12 o'clock.
- Highlight: a "focus chart" with one coloured series and the others light grey when the story is one series against the group.
- Bar spacing: gaps narrower than a bar; gaps between clusters wider than a bar.
- Annotations: only if they help the story, concise, near the data, black or dark grey sans serif, also in the alt text.
- Avoid 3D, shadows, patterns, textures, shaded backgrounds. Add reference points (target, average) where important.
- Small multiples: same y-axis scale in every panel; label the y-axis once per row.
- Dual axes: "In general, we do not recommend using dual axis charts"; use separate charts.
- Time series: always highlight discontinuities; never join points across a missing value, not even with a dotted line.
- Accessibility: every chart needs a text alternative (data table and/or description of the message) not repeating the title.

Checks a skill could enforce
- ≤ 10 gridlines, light grey; no dark or heavy gridlines; no 3D/shadow/pattern fills.
- No rotated tick labels.
- Y tick labels right-aligned; thousands separators on numbers ≥ 1,000.
- Bar gaps < bar width; cluster gaps > bar width.
- Line count ≤ 4; pie ≤ 5 categories (value labels only if ≤ 4); stacked bar ≤ 4 segments; clustered bars ≤ 4 per cluster (2 best).
- Missing values left as gaps (no interpolated or dashed bridges).
- Small multiples share the y scale.

Numbers worth keeping
- Gridlines ≤ 10; lines ≤ 4; pie ≤ 5 (labels ≤ 4); stacked segments ≤ 4; clustered bars ≤ 4 (2 best).

#### 8. Royal Statistical Society: "Best Practices for Data Visualisation" (Krause, Rennie, Tarran)
Sources: [guide home](https://royal-statistical-society.github.io/datavisguide/), [Principles and elements](https://royal-statistical-society.github.io/datavisguide/docs/principles.html), [Styling for accessibility](https://royal-statistical-society.github.io/datavisguide/docs/styling.html), [Styling for RSS publications](https://royal-statistical-society.github.io/datavisguide/docs/tools.html), [Choosing a visualisation type](https://royal-statistical-society.github.io/datavisguide/docs/choosing.html), [About](https://royal-statistical-society.github.io/datavisguide/about.html). Authors Andreas Krause, Nicola Rennie, Brian Tarran; pages show "Copyright © 2024"; DOI 10.5281/zenodo.10600718; no update date shown. Via fetch summary.

Design standards it sets
- Purpose first: visualisations "must serve a purpose"; choose a chart by data type (From Data to Viz) or by relationship (FT Visual Vocabulary), adjusted to the audience's graph literacy (Choosing).
- Layout: to compare y-values put panels side by side with a shared y-axis; to compare x-values stack them; matrix layouts only when panels are unrelated or space forces it (Principles > Layout).
- Aspect ratio: 1:1 default; square when both axes share units (observed vs predicted) with identical ranges.
- Lines connect points only when there is an inherent order; ordered groups get ordered line styles.
- Points: with thousands of points use open circles or small filled symbols; jitter overlapping discrete values.
- Colour must have a purpose; shades of grey for ordered quantities.
- Axes: start at 0 "unless there is a good reason not to"; no negative axis range or ticks if there are no negative values; ratios on a log axis symmetric around no-change, with a reference line, ticks labelled as ratios ("1/4"); offset bar baselines exaggerate differences.
- Legends must not cover data; put them in the margin or a note, or label directly; labels must not overlap.
- Orientation: ordered bar data as horizontal bars sorted highest to lowest; time left to right; horizontal boxplots for long labels.
- Remove chart junk; one shared y-axis for a row of panels; reference lines x = 0, y = 0, y = x where useful; change-from-baseline axes symmetric around zero; avoid 3D.
- Tables: if a bar chart needs value labels, consider a table; right-align numbers; consistent digits per column; avoid needless precision.
- Accessibility styling: text "at least 12pt" for print and web, at least 36pt in presentations; "a maximum of two different font families"; avoid serif fonts in online images; minimise italics and upper case; choose fonts where I, l and 1 differ; minimise the number of colours; check with a colour-blindness simulator; colours must stay distinct in greyscale; never rely on colour alone; "maximum of 3 or 4 annotations per chart" (citing ONS).
- RSS publications: white or transparent background (`theme_minimal()`/`theme_bw()`, not ggplot's grey); title left-aligned; legend frameless; 300 dpi; PDF/EPS preferred for resizing.

Checks a skill could enforce
- Axis includes 0 unless justified; no negative ticks when data are all positive.
- Lines only on ordered x (time, dose, ordinal); unordered categories drawn as points/bars.
- Legend does not overlap data; labels do not overlap each other.
- Font size ≥ 12pt at final print/web size, ≥ 36pt on slides; ≤ 2 font families.
- Greyscale rendering keeps series distinguishable.
- ≤ 4 annotations.
- Observed-vs-predicted plots square with equal ranges and a y = x line.

Numbers worth keeping
- Fonts ≥ 12pt (≥ 36pt slides); ≤ 2 families; ≤ 3–4 annotations; aspect 1:1 default; 300 dpi.
- Significance column widths: Notebook 45/93/140/188 mm; Features 60/124/188 mm; JRSS-A text area 136 × 217 mm. Qualitative palette (signif_qual) #3fa535, #f4c100, #009cc4, #f07d00.

#### 9. Datawrapper Academy and blog (Lisa Charlotte Muth and others)
Sources: [What to consider when creating line charts](https://www.datawrapper.de/blog/line-charts) (Muth, 22 Jan 2018); [What to consider when using text in data visualizations](https://www.datawrapper.de/blog/text-in-data-visualizations) (Muth, 28 Sep 2022); [Which fonts to use for your charts and tables](https://www.datawrapper.de/blog/fonts-for-data-visualization) (Muth, 12 Sep 2022); [What to consider when creating dual-axis charts](https://www.datawrapper.de/blog/dual-axis-charts-guide) (Muth, 23 Jul 2026); [Why our column and bar charts start at zero (or below)](https://www.datawrapper.de/academy/why-our-column-and-bar-charts-start-at-zero) (last updated 23 Mar 2021); [Why I changed my mind on dual-axis charts](https://www.datawrapper.de/blog/why-i-changed-my-mind-on-dual-axis-charts) (Muth, 23 Jul 2026). All via fetch summary. Datawrapper's chart-type guide (2025) is covered in Q2.

Design standards it sets
- Zero: the tool will not let a bar or column value axis start above zero ("deceptive and misleading"); use a dot plot or range plot (no filled bar, so readers do not expect zero) or a line chart for ordered categories; line charts and dot plots "can but don't need to start at zero" (Academy, zero). For lines: add the zero baseline when data come close to zero; extend to 100% for shares near 100% (line charts post).
- Line charts: only for change over time; few values at regular intervals → columns (values that "fill up from zero" such as sales suit columns; steadily changing stocks such as population suit lines); emphasise key series with colour, width or dashes, grey for the rest; markers usually unnecessary; label lines yourself in the line colour, falling back to a colour key above the chart when too narrow; add comparison series (average, other countries); highlight ranges for projections; use honest interpolation (plain "Curved", not natural/cardinal splines).
- Text: colloquial, message-carrying titles, no jargon such as "median" in titles for general readers; precise definitions in the description or small grey notes; units in the description, axis labels, tooltips and annotations; no "in millions" multipliers — use 20k / 20m / 20b formats; label directly, drop the colour key; avoid rotated axis labels (switch to a bar chart if labels are long); annotate outliers and causes; on mobile hide minor annotations or move them below; sans serif, regular weight, sentence case, text "above 12px" in near-black; at most two annotation text levels (e.g. "a 12px gray and a 14px black"); biggest, boldest, darkest text for the most important information; left- or right-align, do not centre text longer than about 10 words; do not add needless decimals (22.42% → 22.4%; 12,831 → 12.8k); exact values go to tooltips, data downloads or the text.
- Fonts: sans serif for charts (serif acceptable for headlines); lining figures, and tabular figures for most charts; bold only for emphasis (titles, a few words); avoid thin, very narrow or very wide fonts; "everything below 12px will likely be too small"; Datawrapper's default annotation text is 14px Roboto; uppercase sparingly, with extra letter-spacing (examples 0.08–0.3em from WSJ, Reuters, Bloomberg); recommended free fonts Roboto, Lato, Open Sans, Source Sans Pro, Noto Sans.
- Dual axes (2026): Muth wrote against them in 2018; in July 2026 she says she changed her mind after a readable FT dual-axis chart by John Burn-Murdoch (2022) and Toph Tucker's argument that some readers are "navigating a space" (seeing what one series did when the other moved). Datawrapper now ships dual-axis charts with rules: use only for different units (°C/°F and Pareto charts are good cases); never for the same unit with overlapping ranges; "If you start one axis at zero, start the other one at zero, too"; make both axes grow at the same rate; line crossings mean nothing, so avoid them; mix chart types (line on columns); name both measures and units in the title or description; colour tick labels like their series ("Use the same color for a data series as for its tick (and axis) labels"); keep to one line on stacked columns or two lines on simple columns; label peaks, valleys, first and last values; alternatives: small multiples, indexed charts, split bars, tables.

Checks a skill could enforce
- Bar/column axis min ≤ 0 (hard); line axis: if min data within some margin of 0, include 0; share data near 100% → axis to 100%.
- No rotated tick labels; long category labels → horizontal bars.
- Text ≥ 12px; ≤ 2 text styles for annotations; sentence case.
- Number labels: no more decimals than needed; abbreviations k/m/b instead of "in millions" axis titles.
- Dual axis: both zero or neither; tick label colour = series colour; ≤ 2 lines per side.
- Tabular lining numerals in tables/axes (check font features).

Numbers worth keeping
- 12px minimum, 14px default annotation; two annotation text levels (12px grey, 14px black); centred text ≤ ~10 words; dual-axis ≤ 1 line on stacked columns or ≤ 2 lines on simple columns.

#### 10. Rougier, Droettboom & Bourne (2014), "Ten Simple Rules for Better Figures", PLoS Computational Biology
Source: [PLoS Comput Biol 10(9): e1003833](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003833), published 11 Sep 2014 (via fetch summary).

Design standards it sets
- The ten rules: know your audience; identify your message; adapt the figure to the medium; captions are not optional; do not trust the defaults; use colour effectively; do not mislead the reader; avoid chartjunk; message trumps beauty; get the right tool.
- Medium (rule 3): slides need thicker lines, bigger points and text, strong contrast, and no vertical text; journal figures may carry more detail.
- Defaults (rule 5): library defaults are "good enough for any plot but they are best for none"; tune fonts, sizes, colours, ticks, markers.
- Colour (rule 6): use colour only with a reason, keep the rest grey or black ("Is there any reason this plot is blue and not black?"); avoid rainbow/jet; match sequential/diverging/qualitative maps to the data.
- Misleading (rule 7): size circles by area (radius scaling makes 30 vs 10 look far bigger than 3:1); a truncated axis (80–100) exaggerates; avoid pies and 3D for comparisons.
- Chartjunk (rule 8): remove useless gridlines, coloured backgrounds, redundant labels; split seven overlapping series into seven panels; reduce ticks (their example keeps three x ticks); a grey band is justified only when it marks a meaningful range.

Checks a skill could enforce
- Non-default styling applied (a chart that is pure library default is a smell).
- Bubble/circle sizes scale with area (radius ∝ √value).
- Slide version: larger text and lines, no rotated text.
- Overlapping series > ~6 → small multiples.
- A caption/description exists that says how to read the chart.

Numbers worth keeping
- None set as rules; example figure uses 3 ticks and splits 7 series into 7 panels.

#### 11. Midway (2020), "Principles of Effective Data Visualization", Patterns
Source: [Patterns 1(9):100141, PMC copy](https://pmc.ncbi.nlm.nih.gov/articles/PMC7733875/), epub 11 Nov 2020 (via fetch summary).

Design standards it sets
- Ten principles: diagram first; use the right software; use an effective geometry and show data; colours always mean something; include uncertainty; panel when possible (small multiples); data and models are different things; simple visuals, detailed captions; consider an infographic; get an opinion.
- Bars for amounts only, not for group means with spread; "It is almost always recommended to show the data" (overlay raw points); pies have "fallen out of favor".
- Colour schemes are sequential, diverging or qualitative; check greyscale; pair colour with symbols or line types; colour-blind-safe palettes (ColorBrewer); transparency for overlap.
- Uncertainty: state which measure (SD, SE, CI, credible interval); overlap of error bars is not a significance test.
- Small multiples keep axes, scales and geometry identical, varying one factor.
- Label raw data vs summaries vs fitted models; explain models in the caption.
- Captions stand alone and explain every mark ("the black dots represent the data"); define box plot elements.
- Review figures with someone who has not read the text.

Checks a skill could enforce
- Bar chart of group means without raw data or interval: flag; prefer points + interval or distribution.
- Error bars present → the caption/notes name the measure.
- Box plot → whisker rule stated (its example: 1.5 × IQR).
- Fitted line/model distinguished from data and described.
- Greyscale check passes.

Numbers worth keeping
- 1.5 × IQR whiskers (example caption). No font, size or count rules.

#### 12. Pew Research Center (Decoded blog posts; the house style guide itself is internal)
Sources: Peter Bell, ["How Pew Research Center uses small multiple charts"](https://www.pewresearch.org/decoded/2018/12/20/how-pew-research-center-uses-small-multiple-charts/), 20 Dec 2018; Athena Chapekis, ["What we learned from creating a custom graphics package in R using ggplot2"](https://www.pewresearch.org/decoded/2022/10/04/what-we-learned-from-creating-a-custom-graphics-package-in-r-using-ggplot2/), 4 Oct 2022 (both via fetch summary). The 2022 post confirms an "official style guide for graphics" and an internal ggplot2 wrapper ("pewplots"), neither published.

Design standards it sets
- Reports "rarely show more than five lines on a single time series chart"; beyond that, small multiples, one series per panel, each easy to label (2018).
- Small multiples: "A common scale and visual style help readers make accurate comparisons across panels"; one template where "the only thing that should change is the data"; common reference lines (e.g. a national benchmark in each regional panel); order panels by a meaningful value, time panels chronologically left to right; label which panels show significant differences; "perhaps up to a dozen panels" is manageable by hand (2018).
- Each graphic gets a title that states the takeaway plus a subhead saying what was measured or asked (2018).
- Small multiples "shouldn't be used simply to show more data"; they are not for readers with very limited time (2018).
- Pew follows Dona Wong's WSJ guide in plotting each series separately so it can be labelled (2018, as summarised in search results; consistent with the fetched text).

Checks a skill could enforce
- Line chart with > 5 series → split into small multiples.
- Small multiples: identical axis ranges, identical styling, benchmark line repeated, panels ordered by value or time.
- Title states the finding; subtitle states the measure/question.

Numbers worth keeping
- ≤ 5 lines per time-series chart; ~12 panels as a practical ceiling for hand-built small multiples.

#### 13. Our World in Data (Grapher)
Source: Marwa Boukarim, Christian Swinehart, Sophia Mersmann, ["Redesigning our interactive data visualizations"](https://ourworldindata.org/redesigning-our-interactive-data-visualizations), 18 Oct 2023 (via fetch summary). Searches found no published OWID chart style guide; OWID's [Grapher page](https://ourworldindata.org/owid-grapher) says it documents only some capabilities and is not up to date (per search snippet).

Design standards it sets
- The data source "is always displayed prominently" on every chart, with a "Learn more about this data" overlay.
- An "Align axis scales" switch decides whether panels share a y-range (for country comparison) or use their own.
- Many charts can split series into separate small charts instead of overlaying them.
- Content controls (which countries) are kept separate from style controls (chart settings); charts export as SVG/PNG, data as CSV.

Checks a skill could enforce
- Source line present on every exported chart.
- Small multiples state whether axes are shared; default to shared for comparison.

Numbers worth keeping
- None published.

#### 14. Design systems: IBM Carbon, Salesforce Lightning, GitLab Pajamas, Atlassian, Shopify Polaris
Sources: Carbon [Chart anatomy](https://carbondesignsystem.com/data-visualization/chart-anatomy/), [Axes and labels](https://carbondesignsystem.com/data-visualization/axes-and-labels/), [Legends](https://carbondesignsystem.com/data-visualization/legends/), [Color palettes](https://carbondesignsystem.com/data-visualization/color-palettes/) (pages say "Copyright © 2026 IBM" and flag the guidance as "a work in progress"; text read directly via curl, chart anatomy via fetch summary). Salesforce Lightning Design System [Charts guidelines](https://web.archive.org/web/20230925141156/https://www.lightningdesignsystem.com/guidelines/charts/) (archived copy, page footer "Last Updated on September 22nd 2023"; the live page is now a script-rendered SLDS 2 site that returned no text). GitLab Pajamas [Charts](https://design.gitlab.com/data-visualization/charts) ("Page last updated: Monday, November 2, 2026", via fetch summary). Atlassian [Data visualization colour](https://atlassian.design/foundations/color/data-visualization-color) (footer "© 2026 Atlassian", no update date; via fetch summary). Shopify Polaris [Data visualizations](https://polaris.shopify.com/design/data-visualizations): seen only as a search snippet (see Not read).

Design standards it sets
- Carbon, axes: "Always start numerical axes at zero for part-to-whole and comparisons charts, such as bar and area chart"; line charts and scatter plots may be cropped because they show trends; "Never interpolate between periods when data is unavailable" and label the start and end of the gap; axis breaks drawn as a sinusoidal line, 16px wide; "Never change axis ticks increments to accommodate data availability"; when a time series crosses into a new day/month/year, make that label semibold as a "landmark".
- Carbon, legends: "When possible, avoid using a legend and label data representations directly"; no legend for a single category; legend at the bottom by default (top, left or right allowed); a legend "should not be taller than 30 percent of the chart's height"; hovering a legend item drops other categories to 30% opacity.
- Carbon, colour: a 14-colour categorical sequence to be "applied in sequence strictly" (it maximises contrast between neighbours): Purple 70 #6929c4, Cyan 50 #1192e8, Teal 70 #005d5d, Magenta 70 #9f1853, Red 50 #fa4d56, Red 90 #570408, Green 60 #198038, Blue 80 #002d9c, Magenta 50 #ee538b, Yellow 50 #b28600, Teal 50 #009d9a, Cyan 90 #012749, Orange 70 #8a3800, Purple 50 #a56eff; fixed sub-palettes when the number of categories is known; monochrome sequential (darkest = largest in light themes); diverging red–cyan for temperature, purple–teal otherwise; gradients never in place of a sequential palette.
- Carbon, anatomy: titles "descriptive and qualitative", reflecting the main insight; "When possible, use labels directly on the chart to avoid long legends"; pie/donut slices under 3 degrees get a callout label, under 1 degree are not drawn.
- Lightning (2023): choose by intent: comparison, trending, relationship, composition, distribution, metric, location, pipeline; bars: zero baseline ("Don't set the baseline to any number other than zero"), ordinal data in order, one colour for one measure, no decorative colour; line charts for "four or fewer related values", never for different measures or vastly different scales; scatter: "Do start at zero on the x and y axis"; pie for "between two and five values", descending from 12 o'clock clockwise; treemap rectangles sorted by size; gauges need a target or average reference point; maps only include regions present in the data; colour: same colour for the same metric across charts, one colour for one measure across categories, five as "a good maximum for color choices", always pair colour with symbols or text; six-colour themes (default #52B7D8, #E16032, #FFB03B, #54A77B, #4FD2D2, #E287B2; colour-safe #529EE0, #D9A6C2, #08916D, #F59B00, #006699, #F0E442).
- Pajamas (2026): units in parentheses on titles/labels when needed (not for counts); a legend whenever there is more than one series (tabular legend for many series or multiple stats per series); gaps in continuous data shown as a dashed grey line with no data point; column charts "favored over pie charts"; dual y-axis allowed when series differ by orders of magnitude; avoid more than 5 values per dimension in grouped+stacked columns; tooltip popover max width 512px, wrap rather than truncate; zoom bar only when the chart would overflow.
- Atlassian: categorical tokens `color.chart.categorical.1`–`.8` applied in numbered order ("Follow the numbered sequence") so neighbours stay distinct for colour-deficient readers; avoid "more than 5-6 colors" and group extra categories; one series → `color.chart.brand`; less important data → `color.chart.neutral`; gridlines use the border token, tick labels the subtle-text token, threshold lines the neutral token; status colours only where the meaning is established (success, warning, danger, information, discovery); chart colours meet 3:1 against surfaces (WCAG 1.4.11) but not against each other, so separate adjacent fills with space or a border; text on chart colours fails 4.5:1, so put labels beside marks, not on them; never rely on colour alone (shapes, textures, patterns, direct labels, plus a table or text alternative); sequential and diverging chart palettes "are not currently supported".
- Polaris (snippet only): page "being reworked" for Polaris v12; each chart answers one question; bar charts for discrete categories with a limited number of points.

Checks a skill could enforce
- Categorical colours assigned from a fixed ordered palette, in order, not arbitrarily (Carbon, Atlassian, Economist, ONS all fix an order).
- Legend height ≤ 30% of chart height (Carbon); no legend for one series.
- Missing periods drawn as gaps (Carbon "never interpolate"; Pajamas dashed grey bridge without points — a conflict with the UK Analysis Function, which forbids even dotted bridges).
- Tick increments constant (no irregular ticks to fit data).
- Line ≤ 4 series, pie 2–5 slices, ≤ 5 colours (Lightning).

Numbers worth keeping
- Carbon: 14 categorical colours in fixed order; axis break 16px; legend ≤ 30% of chart height; 30% opacity for de-emphasis on hover; slices < 3° get callouts, < 1° not drawn.
- Lightning: lines ≤ 4; pie 2–5; colours ≤ 5; 6-colour themes.
- Atlassian: 8 categorical tokens, 5–6 colours in practice; chart colours 3:1 against surfaces; labels off the coloured marks because text on them fails 4.5:1.
- Pajamas: ≤ 5 values per dimension in grouped/stacked columns; tooltip ≤ 512px wide.

#### 15. Nature Methods "Points of View" columns (Bang Wong, Martin Krzywinski)
Source: a compiled PDF of 30 Points of View columns (Aug 2010 – Aug 2013) hosted by a UCSF lab: [data-visualization-nature-methods-selected.pdf](https://mcmanuslab.ucsf.edu/sites/mcmanuslab.ucsf.edu/files/event/file-attachments/data-visualization-nature-methods-selected.pdf) (read directly). Columns used: Krzywinski, "Axes, ticks and grids", Nat Methods 10:183 (Mar 2013) ([article](https://www.nature.com/articles/nmeth.2337)); Krzywinski, "Labels and callouts", 10:275 (Apr 2013) ([article](https://www.nature.com/articles/nmeth.2405)); Krzywinski & Wong, "Plotting symbols", 10:451 (Jun 2013); Krzywinski, "Elements of visual style", 10:371 (May 2013); Wong, "Typography", 8:277 (Apr 2011). Columns are 10–16 years old.

Design standards it sets
- Axes, ticks, grids: navigational elements must be "distinct and unobtrusive" so data keep visual priority; axis weight "0.5 pt is sufficient"; do not box the plot with axes on all sides unless the figure is large; no arrows on axes; keep scales fixed across panels and draw a single shared y-axis to show it; use breaks so an outlier bar does not compress the rest (subject to journal policy); remove repeated non-significant digits from tick labels by changing units (12,200 → 12.2 with "kb"); the number of gridlines "powerfully suggests the scale at which differences are important", dense grids raise judgement error, so use a grid "when needed rather than by default" — "no grid may be better than a badly chosen one".
- Labels and callouts: one typeface at one size for labels; place data labels at a fixed offset from their points with a placement-priority order; do not align scatter labels to each other (it weakens the point–label link); strip common text out of labels; do not encode the same information twice; callout lines horizontal, or at a fixed 30° or 45°, all terminating consistently; no bursts or bubbles; "variety should be informed by data, not formatting".
- Plotting symbols: open circles for one category (overlaps stay readable and build up density); for several categories use symbols with strong, distinct outlines, of equal apparent size and complexity (a star draws undue attention); first letters of category names can serve as symbols; colour is the strongest discriminator but loses salience as hues multiply (use qualitative Brewer palettes); give important data heavier symbols and context data lighter ones; with "more than six or seven categories", use small multiples.
- Visual style: no textures, gradients or ornamental shapes; express parallel ideas in parallel visual form; do not take the first design — "revise and redraw".
- Typography (2011): sans serif for short text such as labels and slides, serif for long text, posters and print documents; pick one typeface and use spacing (not blank lines) to show hierarchy.

Checks a skill could enforce
- Axis line width ≤ ~0.5pt-equivalent; no full frame/box around the plot; no axis arrows.
- Gridline opacity between 15% and 45% (lighter for dense data); gridlines only along the value axis and only when values must be read.
- Tick labels without repeated leading digits (rescale units instead).
- Scatter with one category: open circles; > 6–7 categories: split into panels.
- Labels in one font size; callout lines horizontal or 30°/45°.

Numbers worth keeping
- Axis 0.5pt; grid opacity 15% minimum, 25–45% maximum depending on data density; callout angles 30° or 45°; > 6–7 categories → small multiples.

#### 16. Reuters Graphics: newsroom Datawrapper guide
Source: ["Dos and don'ts"](https://reuters-graphics.github.io/newsroom-datawrapper-guide/next-steps/dos-and-donts), Reuters Graphics newsroom Datawrapper guide (no date shown; via fetch summary). This is guidance for non-graphics reporters making Datawrapper charts, not the graphics desk's full style guide (which I found no public copy of).

Design standards it sets
- "You must always tell a reader" the unit (axis prefix/suffix).
- Do not mix rounding levels; convert large numbers and suffix K, M, B (1,000 billion → 1 trillion).
- "DON'T Use more than 3 colours in charts"; use colour "to focus your chart's argument" (e.g. latest year highlighted against earlier ones).
- "DON'T Make pie charts" — use bars.
- "DON'T Rotate text to make room for long labels" — use horizontal bars.
- Rename variables into plain terms; state shared wording once instead of repeating it in every label; do not emphasise too many things; "Remove to improve".

Checks a skill could enforce
- ≤ 3 colours; no pie charts; no rotated labels; unit visible on an axis or label; one rounding level and suffix style across labels.

Numbers worth keeping
- 3 colours maximum.

#### 17. Elastic EUI (Elastic Charts) data visualization docs
Sources: [Time series](https://eui.elastic.co/docs/dataviz/types/time-series/) and [Sizing](https://eui.elastic.co/docs/dataviz/sizing/) (pages reference @elastic/charts v70.0.1; no dates; via fetch summary). Thin guidance; EUI says its patterns section is being reorganised (per search snippet).

Design standards it sets
- "When smaller changes exist, it's better to use line charts rather than bar charts."
- Small containers: re-evaluate and simplify the data rather than shrinking the chart; move the legend from the right to the bottom; annotate key points.
- Sparklines: one series, no more than 12 values, no ticks, labels, tooltips or grid.

Checks a skill could enforce
- Sparkline: single series, ≤ 12 points, no axes/grid.

Numbers worth keeping
- Sparkline ≤ 12 values.

#### 18. Collections of style guides
- Data Visualization Style Guides (DVSG), [datavizstyleguide.com](https://www.datavizstyleguide.com/), run by Alan Wilson, Amy Cesal, Jonathan Schwabish and Maxene Graze; the home page shows five example guides (Adobe, Airbnb, AWS, Apple, ArcGIS StoryMaps, all "For Profit") with a link to more, and names four components a guide should have: principles, foundation (colour, type, spacing, audience), content (voice and tone), visualizations (chart types and when to use them) (via fetch summary; full list not read). Search results report Cesal created the Sunlight Foundation guide (2014) and the CFPB guide (2017), that the project assessed "more than 40" guides, and a PolicyViz blog series on style guides (2024) — these are search snippets, not read.

### Inferences
- The ONS build specifications are the best public base for a default house style an agent can apply mechanically (font stack, sizes, colours, stroke widths, legend layout, gridline counts), with BBC and Economist values as a cross-check for a newsroom look (inference from sources 2, 4, 6).
- Newsroom guides fix widths, not aspect ratios (BBC 640 × 450 px; Economist 290/595 px web; Urban 760 px); only RSS states an aspect-ratio default (1:1) and the UK Analysis Function asks for a "reasonably neutral" line-chart shape. A skill needs its own aspect rule and should treat it as a judgement call, not a cited standard (inference from sources 2, 4, 5, 7, 8).
- Many rules exist only as practice visible in examples (BBC claim titles, Economist right-hand y-axis, sorted bars), so a skill copying "newsroom style" is partly copying conventions, not stated rules (inference).
- Several guides put titles and sources in the page text rather than in the image (UK Analysis Function, for accessibility); an agent producing images for reports must decide where the title lives and keep it consistent (inference from source 7).
- Design-system guidance (Carbon, Lightning, Pajamas, Atlassian) is aimed at dashboards and interactive product charts: it adds rules for legends, tooltips, hover and fixed colour sequences, but is thin on titles, units and sources, which matter most for an analysis report (inference from source 14).

### Gaps
- No public FT house chart style sheet found (sizes, fonts, colours); only the Visual Vocabulary rules are public.
- The Economist guide read is version 1.2 of May 2017; I found no current public version (the design-system URL now redirects).
- Pew's graphics style guide and pewplots package are internal; OWID has no published chart style guide that I found; Reuters' public material is a newsroom Datawrapper guide; no public rules found for Bloomberg, the Washington Post or the New York Times.
- Material Design's data-visualization page returned no text (script-rendered, also in the archived copy); Polaris guidance is being reworked (snippet only).
- Kelleher & Wagener (2011) and Dona Wong's WSJ guide could not be read (paywall / book).
- See the "Not read" list at the end.

## Q2. Which chart choosers exist, how do they organise the choice, and which would serve an agent best?

### Takeaway
Choosers split two ways. Most organise by what the chart must show — the FT Visual Vocabulary (9 relationships), the Graphic Continuum (6 groups), Datawrapper's 2025 guide (6 reader tasks), Abela (4 purposes, then time, variable and item counts), the Data Visualisation Catalogue (16 functions), the Data Viz Project (7 functions plus shape and input filters) and, inside style guides, Salesforce (8 intents) and Pajamas (data goals). From Data to Viz alone starts from the data's type and structure, and it is the only chooser with a large, explicit list of mistakes per chart. For an agent the strongest combination is FT's relationship families (to match the claim the chart must support) crossed with From Data to Viz's data-shape branches (to filter candidates), restricted to a small default set like Datawrapper's, with the From Data to Viz caveats turned into checks.

### Cited Findings

#### FT Visual Vocabulary (relationship-first)
- Organised by the relationship the story needs: Deviation, Correlation, Ranking, Distribution, Change over Time, Magnitude, Part-to-whole, Spatial, Flow; each family lists chart types with a one-line "when to use" and sometimes a rule (zero for columns, ≤ 2 series for paired columns, 3–4 lines max for frequency polygons, rates not totals for choropleths). Each family names example FT uses (e.g. Ranking: "Wealth, deprivation, league tables"). Says it is "not meant to be exhaustive, nor a wizard" — [poster PDF](https://github.com/Financial-Times/chart-doctor/blob/main/visual-vocabulary/Visual-vocabulary-en.pdf); [README](https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary).
- Adds: newsroom framing (start from the story's claim), short usage warnings, links to Chart Doctor columns and further reading per chart; D3 templates in a separate repo ([README](https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary) links ft-interactive/visual-vocabulary). Inspired by the Graphic Continuum (poster credit line).
- Used as the "by relationship" route by the RSS guide ([RSS, Choosing](https://royal-statistical-society.github.io/datavisguide/docs/choosing.html)).

#### From Data to Viz (Yan Holtz and Conor Healy) (data-type-first decision tree + caveats)
- Entry by data type: Numeric, Categoric, Num & Cat, Maps, Network; the tree branches on the number of numeric variables, whether data are ordered, number of categories and observations per group, ending in suggested charts; charts are also grouped by purpose (distribution, correlation, ranking, part of a whole, evolution, map, flow); companion code galleries for R, Python, React, D3; footer "© from Data to Viz 2026" — [data-to-viz.com](https://www.data-to-viz.com/) (via fetch summary; the home page says about 39 chart types and twelve caveat guides, which looks older than the caveats page).
- Caveats page: 61 flashcards in 8 themes (Misleading 11, Wrong chart type 6, Colour 10, Design 7, Maps 5, Labels and legends 6, Dashboards and data stories 4, Other 12) plus 9 longer "More caveats" articles. Rules include: do not cut the y-axis of bar charts; avoid error bars on bar plots; dual y-axes can imply false relationships; avoid 3D; respect time intervals; show the sample size; beware Simpson's paradox; prefer bars to pies; maybe you don't need a map; two groups → dumbbell plot; too many colours kill the story; no gradient for groups; avoid rainbow; diverging palette for data with a midpoint; "Two fonts are enough"; "Make the title say something"; prefer horizontal labels; minimise legends; do not put labels on the data; round numbers; annotate; don't label every tick; keep colours consistent across charts; share the y-axis to compare; rank your bar plot; mind histogram bin size; size bubbles by area; avoid spaghetti charts; only connect dots when a path is meaningful; stacked charts are hard to read; scatter aspect ratio affects perceived correlation; reorder heatmaps; handle overplotting — [caveats](https://www.data-to-viz.com/caveats.html) (via fetch summary).
- Used as the "by data type" route by the RSS guide ([RSS, Choosing](https://royal-statistical-society.github.io/datavisguide/docs/choosing.html)).

#### The Data Visualisation Catalogue (no author named on the pages read)
- Lists 60 chart types, with navigation "Search by Function" and "View by List"; each method has its own page — [datavizcatalogue.com](https://datavizcatalogue.com/) (via fetch summary).
- "What do you want to show?": 16 function categories — Comparisons, Proportions, Relationships, Hierarchy, Concepts, Location, Part-to-a-whole, Distribution, How things work, Processes & methods, Movement or flow, Patterns, Range, Data over time, Analysing text, Reference tool. The site warns that assigning charts to functions "isn't a perfect system" but is a useful guide — [search page](https://datavizcatalogue.com/search.html) (read directly). A chart sits in several functions; the catalogue includes diagrams and non-data graphics, so it is broader than a statistical chooser.

#### Abela, "Choosing a good chart" / Chart Chooser (2020 version)
- Posted by Andrew Abela on 6 Sep 2006; inspired by the table in Gene Zelazny's *Saying It With Charts* (p. 27, 4th ed.); updates on 14 Jan 2015 (Slide Chooser) and 15 Sep 2020 — [archived blog post](https://web.archive.org/web/20250913012536/https://extremepresentation.typepad.com/blog/2006/09/choosing_a_good.html) (the live Typepad URL now redirects away).
- The [2020 Chart Chooser PDF](https://web.archive.org/web/20250910194156/https://extremepresentation.typepad.com/files/chart-chooser-2020.pdf) (read directly, one page, "© 2020 Andrew V. Abela") asks "What would you like to show?" with four purposes and branching questions:
  - Comparison → static: one variable → single bar chart; two variables → variable-width column chart; three or more variables → multiple bar charts (few items) or table / table with embedded charts (many items). Changing over time: many periods → circular area chart (cyclical) or line chart (non-cyclical); few periods → column chart (single or few items) or line chart (many items).
  - Distribution → single variable: column histogram (few items) or line histogram (many items); two variables → scatter chart; three variables → 3D area chart.
  - Relationship → two variables → scatter chart; three variables → bubble chart.
  - Composition → changing over time: few periods → stacked 100% column (only relative differences matter) or stacked column (relative and absolute); many periods → stacked 100% area or stacked area. Static: simple share of total → pie chart; accumulation or subtraction to total → waterfall chart; components of components → stacked 100% column with subcomponents.
- Adds: questions about cyclical data and about whether absolute or only relative differences matter, which no other chooser asks. Conflicts with the style guides: it recommends a 3D area chart and a pie chart as leaves, and has no deviation, ranking, uncertainty, spatial or flow branches.

#### The Graphic Continuum (Jon Schwabish and Severino Ribecca)
- Published 9 Sep 2014; nearly 90 graphics in six groups: Distribution, Time, Comparing Categories, Geospatial, Part-to-Whole, Relationships; the authors call it a "thought-starter" and say it does not show every link or every chart type — [PolicyViz](https://policyviz.com/2014/09/09/graphic-continuum/) (via fetch summary).

#### The Data Viz Project (Ferdio)
- 166 chart types filterable on four dimensions: Family (Chart, Diagram, Geospatial, Plot, Table), Input (letter-coded data shapes), Function (Comparison, Concept visualization, Correlation, Distribution, Geolocation, Part to whole, Trend over time) and Shape (10 options); no date shown — [datavizproject.com](https://datavizproject.com/) (via fetch summary).

#### Datawrapper, "A friendly guide to choosing a chart type" (Lisa Charlotte Muth, 16 Jun 2025)
- Organised by the reader's task: developments over time, shares, absolute numbers, correlations, flows, geographic patterns, plus sections on small screens and visual complexity; start from the chart's "main statement" — [Datawrapper blog](https://www.datawrapper.de/blog/chart-types-guide) (via fetch summary).
- Time: line charts are the default ("intuitive to read and usually a solid choice"), small multiples when lines overlap, area for a changing breakdown, columns only for a few time points (stacked for subcategories, grouped to compare them). Shares: pies signal percentages but "circle sections aren't exactly easy to compare"; bars for close values (a small gap can be "practically invisible in a pie or donut"); stacked bars for survey responses. Absolute numbers: bar charts; split bars and pyramids for two-sided categories; grouped charts for two or three values per category; dot plots in tight space. Correlation: scatter, bubble for a third variable, 2D histograms for overplotting, simple charts before complex ones. Flows: alluvial/Sankey. Geography: choropleth for administrative regions, symbol maps for many points, locator maps for a few.
- Mobile: "a bar chart is often a safer pick" than a column chart because bars grow downwards and labels fit.

#### Choosers embedded in style guides
- RSS: purpose and audience first, then choose by data type (From Data to Viz) or by relationship (FT Visual Vocabulary), adjusting for the audience's graph literacy — [RSS, Choosing](https://royal-statistical-society.github.io/datavisguide/docs/choosing.html).
- Salesforce Lightning (2023): eight intents — comparison, trending, relationship, composition, distribution, metric, location, pipeline — each with do/don't rules (e.g. line charts for "four or fewer related values") — [archived SLDS charts page](https://web.archive.org/web/20230925141156/https://www.lightningdesignsystem.com/guidelines/charts/).
- GitLab Pajamas (2026): data goal → chart (compare across categories or time → column, bar, line, sparkline; parts of a whole → area; distribution or relationship → scatter; value within a range → gauge; composition → grouped or stacked column); columns favoured over pies — [Pajamas charts](https://design.gitlab.com/data-visualization/charts).
- ONS: a "Choosing a chart type" page plus per-chart pages giving when to use and when not to (e.g. pies never for rates, incomplete wholes or totals over 100%; ≤ 5 time points → columns) — [ONS chart types](https://service-manual.ons.gov.uk/data-visualisation/chart-types) (the choosing page itself was not read).

### Inferences
- What each adds. FT: the story-first framing and per-family usage warnings, ideal for mapping a sentence ("X overtook Y", "A is bigger than B") to a family. From Data to Viz: the only data-structure decision tree (variable count, ordered or not, observations per group) and 61 caveat cards that read like lint rules. Abela: the only chooser that asks whether data are cyclical and whether absolute or only relative differences matter, but it still recommends a 3D area chart and a pie. Graphic Continuum, Data Viz Catalogue, Data Viz Project: catalogues for breadth (≈90, 60 and 166 chart types), not decision procedures. Datawrapper: a short, opinionated, mobile-aware default set grounded in what newsrooms publish.
- Best for an agent: a two-key lookup — relationship family (FT) × data shape (From Data to Viz) — over a closed list of roughly a dozen familiar types (line, bar, column, dot/dumbbell, scatter, small multiples, stacked bar, area, histogram/box/strip, slope, choropleth/symbol map), then the caveats and the style-guide checks as a post-render audit. Broad catalogues are useful only when the default set fails.
- Where the choosers disagree. Pies: a standard leaf for "simple share of total" in Abela, listed with a warning in FT, discouraged by Datawrapper and From Data to Viz, banned by Reuters. 3D: Abela's leaf for three-variable distributions versus "Avoid 3D" in From Data to Viz and most style guides. Dual axes: FT lists line + column as a standard chart; From Data to Viz lists dual axes as a caveat; Datawrapper moved from "don't" (2018) to "only with safeguards" (2026). Maps: all agree maps are for when location itself matters (FT "only when precise locations or geographical patterns … are more important"; From Data to Viz "Maybe you don't need a map"; Datawrapper's geography task). Time: all agree lines are the default and columns suit a few periods (Abela "few periods → column chart", Datawrapper, ONS ≤ 5 points, FT "usually best with only one series").
- Taxonomies do not line up (9 vs 6 vs 4 vs 16 vs 7 categories), so a skill should pick one vocabulary (FT's is the most widely cited by the guides read here: RSS and the poster's own lineage from the Graphic Continuum) and map the others onto it.

### Gaps
- The Data Visualisation Catalogue's per-chart pages and the Data Viz Project's per-chart entries were not read (only their indexes).
- From Data to Viz's home page and caveats page give different counts (about 39 chart types and twelve caveat guides on the home page vs 61 flashcards + 9 articles on the caveats page); I could not tell which is current.
- The Graphic Continuum's connecting lines are not explained on the PolicyViz page I read.

## Q3. Across the guides: what recurs, what is contested, which numbers recur

### Takeaway
Across 20 rule sources, the most repeated rules are: bar/column axes start at zero (12 sources), highlight one thing in colour and grey the rest (10), pies capped or discouraged (10), small multiples share scales (9), direct labels instead of legends (7), titles state the finding (7), and subtitle, source and unit always present (6 each). The contested ones are zero for line charts, dual axes, legend position, gridlines by default or only on need, pie caps (none vs 4–6 slices), colour caps (3 to 14), how to draw missing data, and serif vs sans serif. The numbers that recur are small: about 4–5 series or colours, 4–6 pie slices, 10 or fewer gridlines, 12 or fewer panels, text of at least 12px, and 25–33% headroom when a line axis does not start at zero.

### Cited Findings

#### Cross-guide table (rule by guide)
Key: ✓ states the rule; ~ partial, implied, or only shown in examples; ✗ states the opposite or allows it under conditions; blank = not stated in what I read. Sources and URLs for every cell are in the Q1 sections (FT = §1, Ec17 = Economist 2017 §2, Leo = Sarah Leo 2019 §3, BBC = §4, Urb = Urban §5, ONS = §6, AF = UK Analysis Function §7, RSS = §8, DW = Datawrapper §9 and Q2, Rou = Rougier §10, Mid = Midway §11, Pew = §12, OWID = §13, IBM = Carbon, SF = Salesforce Lightning, GL = GitLab Pajamas, Atl = Atlassian (all §14), PoV = Nature Methods §15, Reu = Reuters §16, DtV = From Data to Viz caveats, Q2).

| Rule | FT | Ec17 | Leo | BBC | Urb | ONS | AF | RSS | DW | Pew | OWID | IBM | SF | GL | Atl | PoV | DtV | Rou | Mid | Reu | ✓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bar/column value axis starts at 0, never broken | ✓ | ✓ | ✓ | ~ | ✓ | ✓ | ✓ | ✓ | ✓ | | | ✓ | ✓ | | | ✗ | ✓ | ✓ | ~ | | 12 |
| Line/scatter axis may start above 0 | ~ | ✓ | ✓ | | | ✓ | ✓ | ✗ | ✓ | | | ✓ | ✗ | | | ~ | | | | | 6 |
| Cropped axis keeps headroom below lowest point | | | ✓ | | | ✓ | ~ | | | | | | | | | | | | | | 2 |
| Avoid dual axes | ✗ | ✗ | ~ | | ✓ | ✓ | ✓ | | ✗ | | | | ~ | ✗ | | | ✓ | | | | 4 |
| If dual axes: aligned zeros / both from 0 / proportional ranges | | ✓ | ✓ | | | | | | ✓ | | | | | | | | | | | | 3 |
| Direct labels preferred to a legend | | ~ | | ✓ | ✓ | ~ | ✓ | ✓ | ✓ | ~ | | ✓ | | ✗ | ~ | | ✓ | | | | 7 |
| Legend, if used, at the top | | | | ✓ | ✓ | ✓ | | ~ | ~ | | | ✗ | | | | | | | | | 3 |
| Legend order matches data order | | | | ✓ | ✓ | | ✓ | | | | | | | | | | | | | | 3 |
| Title states the finding | | ~ | | ~ | ✓ | ✓ | ✓ | | ✓ | ✓ | | ✓ | | | | | ✓ | ~ | | | 7 |
| Subtitle gives measure/unit, place, period | | ✓ | | ~ | ✓ | ✓ | ✓ | | ✓ | ✓ | | | | | | | | | | | 6 |
| Source shown with every chart | | ✓ | | ✓ | ✓ | ✓ | ✓ | ~ | | | ✓ | | | | | | | | | | 6 |
| Units always stated | | ✓ | | ~ | ✓ | ✓ | | | ✓ | | | | | ✓ | | | | | | ✓ | 6 |
| No rotated text | | | | | | | ✓ | | ✓ | | | | | | | | ✓ | ~ | | ✓ | 4 |
| Round; no needless precision; K/M/B suffixes | | | | ~ | | | | ✓ | ✓ | | | | | | | | ✓ | | | ✓ | 4 |
| Sort bars by value unless order is natural | ✓ | ~ | | ~ | ~ | ✓ | ✓ | ✓ | ~ | ~ | | | ~ | | | | ✓ | | | | 5 |
| Gridlines light, few, value axis only | | ✓ | | ✓ | ~ | ✓ | ✓ | ~ | | | | | | | | ✓ | ~ | ~ | | | 5 |
| Zero/baseline heavier than gridlines | | ✓ | | ✓ | | ✓ | | ~ | | | | | | | | | | | | | 3 |
| Minimal axes (no frame, no category ticks, no arrows) | | ~ | | ✓ | | ✓ | ~ | | | | | | | | | ✓ | | | | | 3 |
| Highlight in colour, rest grey/neutral | ~ | ✓ | ✓ | | ✓ | ✓ | ✓ | | ✓ | | | | ~ | | ✓ | ✓ | | ✓ | | ✓ | 10 |
| Same colour for same category across charts | | | | | ✓ | ✓ | | | | ~ | | | ✓ | | | | ✓ | | | | 4 |
| Colours assigned in a fixed palette order | | ✓ | | | | ✓ | | | | | | ✓ | ~ | | ✓ | | | | | | 4 |
| Never rely on colour alone | | | | | ~ | | ✓ | ✓ | | | | ~ | ✓ | | ✓ | | | | ✓ | | 5 |
| Small multiples share scales | | | | ✓ | ✓ | ✓ | ✓ | ✓ | | ✓ | ~ | | | | | ✓ | ✓ | ~ | ✓ | | 9 |
| No 3D | | | | | ✓ | | ✓ | ✓ | | | | | | | | | ✓ | ✓ | | | 5 |
| Pie capped or discouraged | ~ | ✓ | | | ✓ | ✓ | ✓ | | ~ | | | | ✓ | ✓ | | | ✓ | ✓ | ✓ | ✓ | 10 |
| Pie from 12 o'clock, clockwise, largest first | | | | | ✓ | ✓ | ✓ | | | | | | ✓ | | | | | | | | 4 |
| Missing data drawn as a gap | | | | | | ✓ | ✓ | | | | | ✓ | | ✗ | | | | | | | 3 |
| Line markers only for few/irregular points | ✓ | | | | ✓ | ✓ | ✓ | | ✓ | | | | | | | | | | | | 5 |
| Sans-serif chart text | | ~ | | ~ | ~ | ~ | ✓ | ✓ | ✓ | | | | | | | ✗ | | | | | 3 |
| At most two typefaces | | | | | | | | ✓ | | | | | | | | ✓ | ✓ | | | | 3 |
| Bubble size by area | | | | | ✓ | | | | | | | | | | | | ✓ | ✓ | | | 3 |
| Show the data, not bars of means | | | ~ | | | | | | | | | | | | | | ✓ | | ✓ | | 2 |

Notes on cells: BBC draws a zero baseline on every line and bar example but states no zero rule. PoV ✗ on bars: it allows axis breaks to shorten outlier bars (the Economist forbids breaking bar scales). RSS ✗ on line axes: its default is "start axis ranges at 0 unless there is a good reason not to". SF ✗: scatter plots should "start at zero on the x and y axis". Dual-axis ✗ means the guide allows dual axes with conditions (FT lists line + column; Economist 2017, Datawrapper 2026 and Pajamas set conditions). GL ✗ on missing data: dashed grey bridge without points; AF forbids even dotted bridges. PoV ✗ on sans serif: serif for posters and print, sans for slides and labels.

#### Recurring numbers (the guides' own figures)
| Quantity | Values by guide |
|---|---|
| Max series on a line chart | FT 3–4 (frequency polygons, "like a regular line chart"); AF 4; SF 4; Pew "rarely more than five"; Urb 5–6; PoV > 6–7 categories → small multiples; Rou example splits 7 series into 7 panels |
| Max categorical colours | Reu 3; Ec17 4 (thermometers; stacked bars swap colours above 4); ONS 5; SF 5; Atl 5–6; Urb avoid ≥ 7 ("Eight groups is really too many"); PoV 6–7; IBM a 14-colour ordered sequence; Mid cites "seven or more colors are best" for memorability (outlier) |
| Max pie slices | Ec17 4 (then stacked bar); Urb fewer than 5; AF 5 (value labels only if ≤ 4); SF 2–5; ONS ideally 3–4, avoid more than 6 |
| Max stacked segments | AF 4; Ec17 4 (colour swap above); GL 5 (grouped + stacked); Urb 5–6 |
| Bars per cluster | FT 2 (paired column); AF ≤ 4, 2 best; Urb dot plots ≤ 2 per group; DW grouped charts for 2–3 values |
| Gridlines | AF ≤ 10; ONS 6–10 desktop, 3–6 mobile, every gridline labelled, round steps |
| Small-multiple panels | ONS ≤ 12; Pew "perhaps up to a dozen" by hand |
| Annotations | RSS ≤ 3–4 per chart; ONS ≈ 50 characters (10–12 words) each |
| Title / alt text length | ONS title ≤ 15 words; ONS alt text 100–200 characters; Urb alt text ≈ 160 characters |
| Minimum text size | RSS 12pt print/web, 36pt slides; DW 12px (14px default); ONS 14px (12px in small multiples); smallest specified: Urb 8pt PDF / 11px web, Ec17 6.5pt print source line |
| Title / subtitle / label sizes | ONS 20px bold / 16px semibold / 14px; Urb 20px / 16px / 12px web (12 / 10 / 8.5pt PDF); Ec17 9.5 / 8 / 7–7.5pt print; BBC 28 / 22 / 18 (ggplot, at 640px export) |
| Gridline and baseline strokes | ONS gridlines 1px #D9D9D9, zero 1.5px #B3B3B3; Ec17 gridlines 0.5pt, ticks 0.4pt, zero baseline black; BBC gridlines #cbcbcb, baseline #333333 at size 1; PoV axis 0.5pt, grid opacity 15% to 25–45% |
| Headroom under a cropped line axis | Leo ≥ 33% (citing Gagnon); ONS a quarter to a third |
| Chart width | BBC 640 × 450 px default; Urb 760px web, 6.25 in PDF; Ec17 290px / 595px web (160 / 332 / 504pt print); RSS 300 dpi |
| Bar width vs gap | Urb bar ≈ 2 × gap; AF gap narrower than a bar, cluster gap wider than a bar |
| Contrast | ONS chart colours 3:1, text 4.5:1 (lower only for large text); Urb WCAG AA 4.5:1 / 3:1; Atl chart colours 3:1 against surfaces |
| Legend | IBM legend ≤ 30% of chart height; ONS swatches 12px circles, 20 × 3px lines |
| Typefaces | RSS ≤ 2 families; DtV "Two fonts are enough"; PoV one label typeface at one size |

#### Where the guides disagree
- Zero for line charts. Allowed to crop: Economist 2017 (breaks on line, thermometer and scatter), Leo, ONS, UK Analysis Function, Datawrapper, Carbon. Default to zero: RSS ("unless there is a good reason not to"); Salesforce wants scatter axes at zero; BBC draws a zero baseline on line examples. ONS adds the middle path: crop only when the trend would be unclear from zero.
- Dual axes. Avoid: Urban (except temperature conversions and Pareto charts), ONS, UK Analysis Function, From Data to Viz. Allowed with safeguards: FT (line + column), Economist 2017 (aligned zeros, no disparate measures), Datawrapper (reversed its 2018 view in July 2026; both axes from zero, same growth rate, coloured tick labels), Pajamas (orders of magnitude apart).
- Breaking a bar axis. Forbidden: Economist ("DON'T BREAK SCALE ON BAR/COLUMN CHARTS"), UK Analysis Function, Datawrapper (tool blocks it). Allowed for outlier bars: Nature Methods (Krzywinski 2013).
- Legends. Most prefer direct labels; GitLab requires a legend for any multi-series chart. Position: top (BBC, Urban, ONS, Datawrapper mobile key) vs bottom by default (Carbon) vs margin or below (RSS).
- Gridlines. ONS: every numeric axis gets labelled gridlines (6–10). Nature Methods: grid only "when needed rather than by default". Urban: drop gridlines when bars carry data labels. Economist leader charts: minimal gridlines.
- Pies. Banned (Reuters); discouraged (From Data to Viz, Rougier, Midway, Pajamas, Datawrapper for close values); allowed with caps of 4 (Economist, Urban), 5 (UK Analysis Function, Salesforce) or 6 (ONS); Abela's chooser recommends them for "simple share of total".
- Colour caps. 3 (Reuters), 4 (Economist), 5 (ONS, Salesforce), 5–6 (Atlassian), < 7 (Urban), 14-colour sequence (Carbon); Midway alone argues for seven or more colours (memorability).
- Title style. Message-first title (ONS, UK Analysis Function, Urban, Datawrapper, Pew, Carbon, From Data to Viz, BBC practice) vs a short headline that is often a pun with a literal subtitle (Economist practice). Case: Urban titles in title case; ONS and Datawrapper in sentence case.
- Missing data. Leave a gap (ONS, UK Analysis Function, Carbon "Never interpolate") vs a dashed grey bridge without points (Pajamas).
- Typeface. Sans serif (RSS, Datawrapper, UK Analysis Function; ONS, Urban, BBC, Economist all specify sans fonts) vs serif for print and posters (Nature Methods 2011; Datawrapper allows serif headlines).
- Y-axis side. Economist puts value labels on the right; ONS and BBC on the left; Datawrapper suggests the opposite side when the left holds more important data.
- Aspect ratio. RSS 1:1 default; UK Analysis Function "reasonably neutral"; newsrooms fix widths instead.

### Inferences
- Rules safe to hard-code (broad support, no serious dissent): value axis from zero for bars, columns and areas; source and unit present; descriptive subtitle (measure, place, period); highlight-plus-grey colour strategy; shared scales in small multiples; no 3D; no rotated labels; sorted bars for nominal categories; light value-axis gridlines with an emphasised zero line; bubbles by area; missing data as a visible gap.
- Rules to implement as thresholds with warnings rather than failures, because the guides disagree on the number: line series (warn above 4, strong warning above 6); categorical colours (warn above 5); pie slices (warn above 4, fail above 6); stacked segments (warn above 4); panels (warn above 12); gridlines (fail above 10); annotations (warn above 4 per chart or ~50 characters each); text (fail below 12px at final size).
- Rules to implement as conditional checks: cropped line axes allowed only with ≥ 25–33% headroom and a non-misleading framing; dual axes allowed only if both start at zero (or zeros aligned), ranges are proportional and tick labels are coloured to match series, otherwise suggest small multiples or an index.
- The disagreements mostly reflect audience and medium (general news readers vs specialist readers vs dashboards), so a skill can resolve them by asking one question up front: general readers (newsroom defaults: message title, direct labels, few series, no dual axes) or expert readers (science defaults: show the data, uncertainty, captions).

### Gaps
- Counts in the table reflect only the pages I read; a blank cell means "not found", not "disagrees". Several guides (ONS, Datawrapper, Carbon) have more pages than I read.
- No source gave an evidence-based aspect ratio rule for line charts; only RSS (1:1) and the UK Analysis Function ("reasonably neutral") speak to it.
- Slide (presentation) versions: only RSS (36pt minimum) and Rougier (thicker lines, bigger text, no vertical text) give rules. Mobile: ONS (3–6 gridlines, pie legend on mobile, annotations may vanish), Datawrapper (bars over columns, colour key on top, hide minor annotations), Economist (rotate timelines) and EUI (legend to the bottom, simplify data).

#### Not read
- FT Chart Doctor columns on ft.com (paywalled; only titles via the Visual Vocabulary README) and any FT internal chart style rules (none found public).
- The current Economist chart style (design-system.economist.com redirects; only the 2017 v1.2 PDF via Wayback was read).
- BBC guidance newer than the 2019 bbplot/rcookbook repos.
- Our World in Data's Grapher documentation page (snippet only); no OWID style guide found.
- Pew Research Center's internal graphics style guide and "pewplots"; Pew's "How we check numbers and facts" post (search snippet only).
- Reuters' full graphics style guide (not public; only the newsroom Datawrapper "Dos and don'ts" page), Bloomberg, Washington Post and New York Times chart rules (none found public).
- Dona Wong, *The Wall Street Journal Guide to Information Graphics* (book; not available online).
- Kelleher & Wagener (2011), *Environmental Modelling & Software* 26(6):822–827 (paywalled; only bibliographic details via search).
- Nature Methods Points of View: only 5 of the 30 columns in the compiled PDF were used; not read: "Bar charts and box plots" (Streit & Gehlenborg 2014) and later columns, "Color coding", "Avoiding color", "Design of data figures", "Layout".
- Google Material Design data-visualization page (script-rendered, no text in live or archived copies); Shopify Polaris data visualizations (snippet only; page being reworked); Elastic EUI general dataviz pages beyond time series and sizing; IBM Carbon chart-type pages.
- Datawrapper posts beyond those cited (for example on gridlines, labels, number formats and "Fix my chart: the y-axis"); Datawrapper's 2018 "Why not to use two axes" post (known only through the 2026 posts).
- ONS pages: Principles, Showing uncertainty, Interactive charts, Dashboards, Choosing a chart type, Column, Clustered bar, Stacked bar, Population pyramid and Choropleth pages.
- RSS "Why we visualise data" and "References" pages.
- The full datavizstyleguide.com collection, the Sunlight Foundation and CFPB style guides, and the PolicyViz 2024 style-guide blog series.
- Per-chart pages of the Data Visualisation Catalogue and the Data Viz Project.
