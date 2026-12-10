# Canonical theory of statistical graphics and chart design process

Compiled 7–8 December 2026 for the data-skills pack (a chart skill to sit beside data-analysis, study-design, data-writing and data-deck).

**How to read these notes**

- Read-status tag on every source: **[PRIMARY]** = I read the source itself (full text, or the named chapter or preface). **[AUTHOR-SUMMARY]** = I read the author's own shorter piece (article, white paper, slides, blog post), not the book. **[SECONDARY]** = I read only someone else's summary (course notes, encyclopedia entry, publisher blurb). **[ABSTRACT]** = abstract only.
- Method caveat: PDFs were read as full extracted text (pdftotext), so page and section references for PDFs are checked. HTML pages were read through a fetch tool that returns a condensed rendering of the page; for those, the notes paraphrase that rendering, and short wording was not checked line by line against the page.
- Out of scope by assignment (other researchers cover them; mentioned here only to flag conflicts): perception experiments, colour and accessibility, practitioner style guides and chart choosers, exemplary published charts, automated design, linting and LLM chart generation.
- "Checks a skill could enforce" are written so they can be tested on a rendered chart or on the code that made it. Where a check needs judgement (for example "the title states the point"), it is phrased as a yes/no question an agent can answer and record.

## Q1. What does each canonical text prescribe, as checkable rules?

### Takeaway

Across 27 sources the canon reduces to a short set of testable rules: start from the comparison the reader must make; put the key quantity on position along a common scale (or length from zero); keep visual size proportional to the numbers (lie factor near 1, no 3D, bars from zero); match each visual channel to the data type and give the best channel to the most important variable; split crowded displays into small multiples with shared scales; remove non-data ink but keep labels, units, reference lines and the source; label directly and order categories by value. The books differ mainly on how far to strip ink, on pies, on zero baselines for non-bar charts, on frames and grids, and on how much a chart should "sell" versus "show".

### Cited Findings (source by source)

#### Group A. Integrity, economy and exploration (Tufte, Ehrenberg, Tukey)

##### 1. Tufte, *The Visual Display of Quantitative Information* (1983; 2nd ed. 2001) [SECONDARY]

Read through: John Stasko's lecture notes on Tufte, Georgia Tech CS 7450, Oct 2016 ([PDF](https://faculty.cc.gatech.edu/~stasko/7450/16/Notes/tufte.pdf)), which cite Tufte's page numbers ("Vol 1" = VDQI); A. P. Joshi's "Graphical Integrity" lecture, Univ. of San Francisco CS 686 ([PDF](https://www.cs.usfca.edu/~apjoshi/cs686-grad-vis/lectures/Graphical_Integrity.pdf)); and Healy ch. 1 (source 15).

Design standards it sets
- Graphical excellence: complex ideas shown with clarity, precision and efficiency; the most ideas in the shortest time with the least ink in the smallest space; nearly always multivariate; requires telling the truth about the data (Stasko slides 4–5).
- Graphical integrity, six principles (Joshi lecture, "Tufte's Principles for Graphical Integrity"): (1) numbers as physically measured on the graphic should be directly proportional to the quantities represented; (2) clear, detailed, thorough labelling to defeat distortion and ambiguity; (3) write explanations of the data on the graphic and label important events; (4) in time series of money, deflated and standardized units are nearly always better than nominal units; (5) show data variation, not design variation; (6) the number of information-carrying dimensions shown should not exceed the number of dimensions in the data.
- Lie factor = size of effect shown in the graphic ÷ size of effect in the data (Stasko slide 32, Tufte p. 57–62 area; Joshi).
- Data-ink: data-ink ratio = data ink ÷ total ink; maxims: above all show the data; maximize the data-ink ratio; erase non-data ink; erase redundant data ink; revise and edit (Stasko slides 34–37).
- Data density = entries in the data matrix ÷ area of the data graphic; maximize data density and the size of the data matrix, "within reason" (Stasko slide 39, citing Vol 1 p. 168).
- Chartjunk: extraneous visual elements that detract from the message; avoid it (Stasko slide 54, citing Vol 1 p. 108).
- Small multiples: repeat visually similar graphics close together (Stasko slide 70, citing Vol 1 p. 170).
- Multifunctioning graphical elements (one element carries both data and design function) (Stasko slide 62, citing Vol 1 p. 140).
- Chart integrity questions: where is the baseline, what is the scale, what is the context (Stasko slide 12); show context (more of the series) rather than a cropped window (slides 9–11, 22–24).
- Graphical displays should: show the data; make the viewer think about substance, not method or design; avoid distorting what the data say; present many numbers in a small space; make large data sets coherent; encourage the eye to compare; reveal data at several levels of detail; serve a clear purpose (description, exploration, tabulation, or decoration); be closely integrated with statistical and verbal descriptions (Stasko slide 111, Tufte's opening list).
- Small data sets of about 20 numbers or fewer are better shown as a table (Joshi lecture).
- Range frames (axis lines drawn only over the span of the data) are widely attributed to VDQI, but I could not open a source that states the rule (see Gaps).

Checks a skill could enforce
- Lie factor: for every magnitude encoded by length, area or volume, compute (visual change ÷ data change); flag if outside 0.95–1.05 (threshold as given in the Joshi lecture).
- Area/volume coding: if a value is encoded by a 2-D or 3-D shape, check that area (not width or height) is proportional to value; otherwise fail.
- Dimensions: count information-carrying visual dimensions (x, y, z/depth, area) and data dimensions; fail if visual > data (e.g. 3-D bars for 1-D data).
- Money over time: if the y variable is currency and x is time spanning several years, require a note that values are deflated/real or an explicit reason why nominal is shown.
- Baseline/scale/context: the chart must expose its baseline and scale; time series cropped to a short window should state why.
- Non-data ink: list every non-data element (frame, background fill, heavy grid, shadows, 3-D effects, decorative images); each must be justified as aiding reading or removed.
- Small tables: if the chart shows ≤20 numbers and the task is lookup, consider a table instead (flag, don't fail).

Numbers worth keeping
- Lie factor acceptable band 0.95–1.05 (Joshi lecture; I could not check this against Tufte's own page).
- Worked lie factors: 9.4 for the oil-barrel graphic (4280 ÷ 454, Tufte p. 62 per Stasko slide 32); 14.8 for the fuel-economy graphic, a 53% change drawn in perspective; 15.1 and 9.5 for OPEC price graphics (Joshi lecture).
- Data density principle, Vol 1 p. 168 (Stasko slide 39). Six integrity principles (Joshi). Table threshold ~20 numbers (Joshi).

##### 2. Tufte, *Envisioning Information* (1990) and *Beautiful Evidence* (2006) sparklines [SECONDARY for the books; PRIMARY for the sparkline essay]

Read through: Stasko lecture notes (above; "Vol 2" = Envisioning Information, "Vol 3" = Visual Explanations), and Tufte's own essay "Sparkline theory and practice," 27 May 2004, an excerpt of *Beautiful Evidence* pp. 46–63 ([edwardtufte.com](https://www.edwardtufte.com/notebook/sparkline-theory-and-practice-edward-tufte/)).

Design standards it sets
- Micro/macro readings: detail and overview in the same display (Stasko slides 62–69).
- Layering and separation: elements interact ("1 + 1 = 3 or more"), for good or bad; separate layers by value and weight (Stasko slide 85, citing Vol 2 p. 54).
- Escape flatland: data are multivariate, which does not mean 3-D projection (Stasko slide 81).
- Clutter and confusion are failures of design, not attributes of information (Stasko slide 109, citing Vol 2 p. 51).
- Avoid separate legends and keys; put the information in the graphic; make grids and labels faint so they recede (Stasko slide 93).
- Colour (out of scope here, noted only): first principle "do no harm"; legitimate uses are to label, measure, represent reality, enliven (Stasko slides 97–98).
- Sparklines: small, intense, simple, word-sized graphics with typographic resolution, placed where a word or number can go (sentences, tables, headlines); no frames, boxes or background colour; pair the current value with its history; grey band for the normal range; a coloured dot for the latest or extreme value, labelled with its number; long spans to avoid recency bias; wider than tall, with horizontal stretch chosen so average slope is about 45° ("banking to 45°"); one shared aspect ratio across a set; scale by range, percent change, inflation-adjusted, or log when skewed; prefer contextual zooms (essay).
- Randomization check: set the real series beside randomized versions of the same data to see whether a pattern survives (an "interocular trauma test") (essay).

Checks a skill could enforce
- No frame or background box around a word-sized/inline chart; end value labelled; normal-range band explained.
- Aspect ratio of a line chart: compute the median or average absolute orientation of segments; warn if far from ~45° when slopes matter (see Q2 for the dispute).
- Pattern-claim check for exploratory charts: re-plot the same chart with the data shuffled (or with null draws) and confirm the claimed pattern is visibly absent from the shuffled versions before reporting it.
- Legend check: if series can be labelled at their ends or in place, fail charts that use a separate key instead.

Numbers worth keeping
- Banking target 45° (essay). Ten randomized sparklines in the sports example (essay). About 500 sparklines fit on an A3 sheet (essay). Sparkline aspect ratios in examples from 5:1 to 300:1 (essay). Values in sparkline contexts are useful at 1–2 significant digits (Tufte, in the essay's comment thread). Sparklines occupy *Beautiful Evidence* pp. 46–63.

##### 3. Ehrenberg, "Rudiments of Numeracy" (1977), *J. Royal Statistical Society A* 140(3): 277–297 [PRIMARY]

Read: full paper ([PDF](https://worrydream.com/refs/Ehrenberg_1977_-_Rudiments_of_Numeracy.pdf)).

Design standards it sets
- Criterion for a good table (Section 1): patterns and exceptions should be obvious at a glance. Strong criterion: obvious unaided. Weak criterion (the one Ehrenberg says matters more): obvious at a glance once the reader has been told what they are. So the producer must guide the reader with a brief verbal commentary rather than leaving the story to be worked out (Section 1).
- Golden rule: the next step or two in reading a table should be visually easy (Section 1–2).
- Six basic rules (Section 2): (1) round to two significant or "effective" digits, meaning digits that vary in that kind of data; (2) give row and column averages as a visual focus and summary, and work them out before scrutinizing detail; (3) figures are easier to compare down a column than across a row, so put the comparison in columns; (4) order rows and columns by some measure of size (e.g. their averages), not by the labels; for rows, larger numbers above smaller; (5) spacing and layout: figures to be compared go close together, single spacing, with deliberate gaps (e.g. between groups of about 5 rows) to guide the eye; (6) graphs vs tables: graphs show qualitative features (up, curved, small vs large) and are useful at the beginning or end of an analysis; they are of little use for quantitative detail; a graph with numbers written on it is often just a badly laid-out table.

Checks a skill could enforce
- Every number displayed in a table or on a chart has ≤2 effective (varying) digits unless a reason is recorded.
- Rows/categories are ordered by a size measure (or a stated natural order such as time), never by label alphabet.
- A summary row/column (mean or total) exists for tables meant for comparison.
- Items to be compared sit in one column (tables) or on one shared axis (charts).
- Every table or chart intended for others is paired with 1–3 sentences stating the pattern and the exceptions (the weak criterion).
- If a chart has data labels on most marks, ask whether a table would serve better.

Numbers worth keeping
- Two effective digits (Rule 1). Gaps every ~5 rows (Rule 5). Six rules; two criteria (strong, weak). Pages 277–297.

##### 4. Tukey, *Exploratory Data Analysis* (1977), preface; and Tukey (1993) on the purpose of graphics [PRIMARY for the preface; SECONDARY for Tukey 1993]

Read: EDA preface pp. v–viii ([PDF](https://rewberl.github.io/nr592/resources/tukey1977preface.pdf)); Tukey's four-part statement of the purpose of graphic display (1993) as quoted in Gelman & Unwin, preprint pp. 7–8 (source 20).

Design standards it sets
- EDA is looking at data to see what it seems to say, with simple arithmetic and easy-to-draw pictures; its concern is appearance, not confirmation (preface p. v).
- Always be glad to simplify a description and to describe one layer deeper; finding nothing one layer deeper is still progress (p. v).
- Re-expression is a gain: a change of viewpoint (e.g. a log scale) that makes the description simpler is worth having (pp. v–vi).
- Pictures from exploration should force their messages on us; pictures that only confirm what we know are often not worth the space; pictures that need a reading glass to see the main point waste time; the greatest value of a picture is when it makes us notice what we did not expect (p. vi).
- Summary list (p. vi): leave interpretation to subject experts; present techniques; value simple descriptions; change point of view to gain simplicity; demand impact from pictures; treat every description as something to lift off and look under, mainly with residuals; consistency between techniques is desirable, not essential.
- Exploration and confirmation should proceed side by side; EDA covers only the exploratory side (p. vii).
- Many reasonable analyses exist for one data set; try many things that do not work (p. viii).
- Tukey (1993), via Gelman & Unwin: graphics are for the qualitative/semi-quantitative, not careful quantities (tables do that better); for comparison, not individual amounts; for impact ("interocular" if possible), almost never for something that must be worked hard to see; and they should report the results of careful analysis rather than replace it, with exploration making interim use of graphics.

Checks a skill could enforce
- Exploratory pass includes a residual or "one layer deeper" view after any fitted summary (e.g. residuals vs fitted, or data minus group means).
- Skewed positive data: try a log (or other) re-expression and keep it if the description becomes simpler (e.g. roughly symmetric).
- For each exploratory chart, record what was expected and whether the chart showed something unexpected; charts that only restate a known result are dropped from the report.
- Explanatory chart's main point must be visible without zooming or reading values (if the point needs value lookup, it belongs in a table or text).

Numbers worth keeping
- Preface pp. v–viii; seven-item summary of attitudes (p. vi); Tukey 1993's four purposes.

#### Group B. Encoding theory (Bertin, Cleveland, Mackinlay, Wilkinson, Wickham, Munzner, Ware, Kosslyn)

##### 5. Bertin, *Semiology of Graphics* (1967; English 1983) [SECONDARY]

Read through: Robert E. Roth, "Visual Variables," author manuscript for the *International Encyclopedia of Geography* (2015/2017) ([PDF](https://geography.wisc.edu/cartography/projects/publications/Roth_2015_EG.pdf)), sections "Overview" and "Perceptual Basis of the Visual Variables and their Syntactics"; and Mackinlay 1986, Fig. 8 (source 7), which summarizes Bertin's vocabulary.

Design standards it sets
- Seven visual variables: location (position), size, shape, orientation, colour hue, colour value (lightness), texture (Roth). Mackinlay's summary of Bertin: marks are points, lines and areas, encoding information through positional (1-D, 2-D, 3-D), temporal (animation) and retinal properties (colour, shape, size, saturation, texture, orientation) (Mackinlay Fig. 8, p. 118).
- Four "levels of organization" that a variable may support (Roth):
  - Associative (all values carry equal visual weight, so like items group): location, shape, orientation, hue, texture. Dissociative (one value dominates): size and value.
  - Selective (the eye can isolate one category across the display): every variable except shape.
  - Ordered (values read as more/less): location, size, value, texture.
  - Quantitative (the eye can estimate how much more): location and size only.
- Syntactics (MacEachren's extension, via Roth): unordered variables (hue, orientation, shape) for nominal data; ordered but not quantitative variables (value, saturation, etc.) for ordinal data; location and size for numerical data.

Checks a skill could enforce
- A quantitative variable must be mapped to position or size/length; mapping it to hue alone fails; mapping it to lightness alone is a warning (ordered, not quantitative).
- A nominal variable must not be mapped to lightness or size (implies order); hue or shape instead.
- If readers must pick out one category across the display, do not rely on shape alone (not selective).

Numbers worth keeping
- 7 variables; 4 levels; only 2 variables (location, size) support quantitative reading (Roth).

##### 6. Cleveland, *The Elements of Graphing Data* (1985; rev. 1994) [SECONDARY]

Read through: seminar summary of chapters 1–2 by N. Siler and R. Carns, Univ. of Washington, 19 Nov 2009 ([PDF](https://courses.washington.edu/glac595/ARCHIVES/FALL_2009_SCIENTIFIC_WRITING/REPORTS/week_07_Cleveland_Ch1_2_summary.pdf)); R. Lyons, "Best Practices in Graphical Data Presentation," workshop handout, 2010, slides on axes and scales ([PDF](https://www.stat.cmu.edu/~brian/rm/764-2016/week05/graphs%20and%20tables/workshop_lyons_ray.pdf)); and Cleveland's ideas as reported in Mackinlay 1986, Healy 2026, Wickham 2010, Gelman et al. 2002 and Talbot et al. 2011.

Design standards it sets
- Chapter 2 main points (UW summary): make the data stand out and avoid superfluity (a graph itself may be superfluous); use visually prominent elements for the data; do not clutter the data region; strive for clarity; graphing data should be an iterative, experimental process.
- Data region and scale lines (UW summary; Lyons): put the data inside a rectangle formed by scale lines (Cleveland often draws scale lines on all four sides); make the data rectangle slightly smaller than the scale-line rectangle so points do not sit on axis lines, including offsetting zero; tick marks point outward, away from the data; do not overdo tick marks; keep the legend (key) outside the data region.
- Graphical perception ranking (as reported by Mackinlay Fig. 14 and Healy ch. 1): position on a common scale is decoded most accurately, then position on unaligned scales, length, angle/slope, area, volume, with colour/shading lowest.
- Horizontal layout for labelled values (dot-plot style): Gelman et al. 2002 credit Cleveland (1985) with laying out outcomes horizontally when each case has a verbal label, so labels stay readable.
- Banking to 45°: Cleveland's median-slope and length-weighted-orientation methods centre line-segment orientations around 45° (Talbot et al. 2011, Introduction; Wickham 2010 s. 7, citing Cleveland 1993).

Checks a skill could enforce
- No data point drawn on top of an axis line (axis limits padded beyond data range).
- Tick marks outside the plotting area; tick count modest (see Few: 5–10).
- No notes, keys or markers inside the data region if they overlap data.
- Labelled categorical values shown as horizontal dots/bars with labels on the y-axis, not rotated x-axis labels.
- Iteration evidence: at least two versions considered for any figure in a report.

Numbers worth keeping
- None verified from the book itself. Banking target 45° (via Talbot 2011; Wickham 2010).

##### 7. Mackinlay, "Automating the Design of Graphical Presentations of Relational Information" (1986), *ACM Trans. on Graphics* 5(2): 110–141 [PRIMARY]

Read: full paper ([PDF](https://courses.ischool.berkeley.edu/i247/f05/readings/Mackinlay_APT_TOG86.pdf)). (The paper's automation machinery is another researcher's area; only the criteria are noted here.)

Design standards it sets
- Expressiveness (Section 4, p. 117; formal statement in Section 5): a graphical language can present a set of facts only if some sentence in it expresses all the facts and only the facts. Encoding extra information that is not in the data is potentially dangerous because it may be wrong (e.g. an encoding that implies an order the data do not have).
- Effectiveness (Section 6, pp. 124–126): among expressive designs, prefer the one whose perceptual tasks are performed more accurately. Effectiveness depends on the perceiver, not only the syntax. Mackinlay conjectures a ranking per data type, extending Cleveland & McGill's quantitative ranking (Fig. 14) to ordinal and nominal data (Fig. 15), noting the extension was not empirically verified.
- Nominal ranking (Fig. 15, as extracted): position, colour hue, texture, connection, containment, density, colour saturation, shape, then length, angle, slope, area, volume. Position is first for all three data types. Colour sits at the bottom of the quantitative ranking but is very effective for nominal data (p. 124).
- Area (Fig. 16, p. 126): moderately effective for quantities; usable for ordinal data only with large steps (the example encodes just 3 days); for nominal data viewers tend to read area as an order.
- Principle of Importance Ordering (p. 126): encode more important information more effectively.

Checks a skill could enforce
- Expressiveness: for each mapping, check the channel type against the variable type (no ordered channel such as size, lightness or position order for a nominal variable unless sorted by a meaningful value; no hue-only encoding of quantities).
- Effectiveness: the variable named in the chart's question/title must be on the highest-ranked available channel (normally x or y position).
- No encoding of information not in the data (e.g. bar widths, 3-D depth or line connections between unordered categories).

Numbers worth keeping
- Three data types (nominal, ordinal, quantitative); 13 perceptual tasks ranked per type (Fig. 15); area ranked fifth for quantitative data (p. 125); 3-step ordinal area example (Fig. 16).

##### 8. Wilkinson, *The Grammar of Graphics* (1999; 2nd ed. 2005) [SECONDARY]

Read through: Wickham 2010 (source 9), Sections 1 and 3, which compare the two grammars.

Design standards it sets
- A graphic is specified by independent components rather than by chart names; Wickham maps Wilkinson's components onto his own (Fig. 4): Wilkinson's ELEMENT corresponds to a layer, SCALE plus GUIDE correspond to a scale, and TRANS has no ggplot2 counterpart; Wilkinson called position adjustments "collision modifiers" (Wickham s. 3, 3.1.4, 3.2).
- A grammar guarantees well-formed graphics, not good ones: many grammatically correct graphics are nonsensical (Wickham s. 1).

Checks a skill could enforce
- Write every chart as an explicit specification (data → transform/stat → mark → scales → coordinates → facets → guides) so each choice can be inspected and justified.

Numbers worth keeping
- None from Wilkinson directly.

##### 9. Wickham, "A Layered Grammar of Graphics" (2010), *J. Computational and Graphical Statistics* 19(1): 3–28 [PRIMARY]

Read: full paper ([PDF](https://vita.had.co.nz/papers/layered-grammar.pdf)).

Design standards it sets
- A plot = default data and aesthetic mappings + one or more layers (each with one geom, one stat, one position adjustment, optionally its own data and mappings) + one scale per aesthetic + a coordinate system + a facet specification (s. 3, p. 8).
- Many plots have at least three layers: the data, context for the data, and a statistical summary (s. 3, p. 9).
- Scales are shared across layers for a consistent mapping; a guide (axis for position, legend for the rest) is the inverse of the scale, so readers can read values back (s. 3.2, pp. 12–13).
- Redundant mappings (same variable to two aesthetics) help a graphic work in both colour and black and white (s. 3.2, p. 13).
- Faceting gives small multiples; scales may be shared or free across panels (s. 3.4).
- Histogram default of 30 bins is deliberately "perverse" and paired with a warning, to force the analyst to choose and experiment with bin width; bin width is the parameter because it is readable on the graph (s. 6.1, p. 21).
- Transforming the scale vs the coordinate system gives different pictures; the type of transformation should be stated in the caption or on the plot (s. 6.3, pp. 23–24).
- "Grammar checker" list of detectable problems (s. 7, pp. 24–25): too many variables in one panel (hard to see relationships among more than three: two position plus one other; suggest faceting); overplotting (add density contours or colour by local density); alphabetical ordering of categories ("Alabama first"; order by a data property such as mean or median); polar coordinates (length beats angle and area; singularity at the origin).
- Start-from-a-template ideas: show several candidate plots ranked by an interest measure; try several aspect ratios (citing Heer & Agrawala 2006 and Cleveland 1993 banking to 45°); show the 5 or 10 most revealing histograms rather than one "optimal" bin width (s. 7, p. 25).
- The grammar gives no advice on how to make a good graphic; beyond simple checks, quality depends on education and training (s. 7).

Checks a skill could enforce
- Panel load: count aesthetics mapped to variables per panel; warn above 3 (2 positions + 1) and suggest facets.
- Overplotting: if n points per panel is large relative to plot area (or many identical x–y pairs), require transparency, jitter, binning or density contours.
- Category order: fail if a categorical axis is in alphabetical order when the variable is nominal and a value-based order exists.
- Polar coordinates (pie, rose, radial bars): warn and require a stated reason.
- Histograms: fail if the default bin count was used without an explicit bin width choice; better, render 2–3 bin widths in exploration.
- Every scale transform (log, sqrt) is labelled on the axis or caption.

Numbers worth keeping
- >3 variables per panel → facet (s. 7). Default 30 bins (s. 6.1). At least 3 layers (data, context, summary) (s. 3). Show 5–10 candidate histograms (s. 7).

##### 10. Munzner, *Visualization Analysis and Design* (2014): marks and channels (ch. 5) and rules of thumb (ch. 6) [AUTHOR-SUMMARY]

Read through: Munzner's own slide decks for the book: "Rules of Thumb (Ch 6)" ([PDF](https://cs.ubc.ca/~tmm/talks/vad/VAD-rules.pdf)), an older ch. 6 deck from CPSC 547, 2017 ([PDF](https://www.cs.ubc.ca/~tmm/courses/547-17/slides/rules-artery.pdf)), and "Marks & Channels (Ch 5)" ([PDF](https://cs.ubc.ca/~tmm/talks/vad/VAD-marks.pdf)). The book text was not read.

Design standards it sets
- Expressiveness: match channel type to data type: magnitude channels for ordered attributes, identity channels for categorical attributes (marks deck, slides ~21–24).
- Effectiveness: channels differ in accuracy; spatial position ranks high for both data types (marks deck, slides ~25–27).
- Channel ranking (marks and rules decks). Magnitude channels, best first: position on a common scale; position on an unaligned scale; length (1-D size); tilt/angle; area (2-D size); depth (3-D position); colour luminance; (then saturation, curvature, volume). Identity channels: spatial region; colour hue; motion; shape.
- Channel effectiveness has four facets: accuracy; discriminability (how many distinct steps can be perceived; must be enough for the number of levels; e.g. line width gives only a few bins); separability vs integrality (whether channels interfere); popout (marks deck, slides ~30–38).
- Grouping cues: containment, connection, proximity, similarity (marks deck).
- Rules of thumb (rules deck summary slide): No unjustified 3D (power of the plane; disparity of depth; occlusion hides information; perspective distortion; tilted text is not legible; 3-D bars "very difficult to justify," faceting into 2-D is almost always better; 3-D is legitimate for true 3-D spatial data, e.g. shape perception); No unjustified 2D (e.g. network layouts where a list would do); Eyes beat memory (side-by-side views beat comparing with memory; animation is good for choreographed storytelling and transitions between two states, poor for many states changing everywhere; use small multiples instead); Resolution over immersion; Overview first, zoom and filter, details on demand; Responsiveness is required; Function first, form next (starting from aesthetics is dangerous; function cannot usually be added later; refine form afterwards). The 2017 deck also lists "(Get it right in black and white)," citing Maureen Stone's 2010 article of that name.
- Form basics (rules deck, after Robin Williams): proximity (group related items; avoid equal spacing between unrelated ones), alignment (find a strong line and stick to it; avoid automatic centring), repetition (push existing consistencies), contrast (if not identical, make clearly different; avoid "not quite the same").
- Labelling best practice (rules deck): make the visualization self-documenting with a meaningful title, labels and legends; label axes and panes; axes need sensible min/max boundary tick marks; everything plotted needs a legend or label unless redundant with the title; use a reasonable number format and avoid scientific notation in most cases.

Checks a skill could enforce
- 3-D: fail any 3-D projection of non-spatial data (3-D bars, 3-D pies, perspective tilt).
- Channel rank: the primary comparison uses position (common scale); secondary variables may use length, then angle/area; categorical grouping uses hue or spatial region (facets).
- Discriminability: number of categories mapped to a channel ≤ the number of reliably distinguishable steps for that channel (warn on many hues, many shapes, many line widths; exact limits are in the colour/perception researchers' notes).
- Animation: if a chart animates through many states, require a small-multiples alternative.
- Black-and-white test: render in greyscale; categories that become indistinguishable must also differ by position, label, shape or line style.
- Labels: title present; both axes titled; panes titled; boundary ticks present; numbers formatted without scientific notation unless the audience expects it.
- Alignment/proximity: titles, panels and labels share edges; spacing between related items smaller than between unrelated ones.

Numbers worth keeping
- 7 rules of thumb in the current deck (plus "get it right in black and white" in the 2017 list). Responsiveness bands: 0.1 s (perceptual), 1 s (immediate), 10 s (brief task) (rules deck). Ranking lists of about 10 magnitude and 4 identity channels.

##### 11. Ware, *Information Visualization: Perception for Design* (3rd ed. 2012/13; later editions exist) [SECONDARY]

Read through: the publisher's description ([Elsevier](https://shop.elsevier.com/books/information-visualization/ware/978-0-12-381464-7)) and Healy ch. 1's use of Ware (source 15). The guidelines themselves were not read.

Design standards it sets
- The book applies vision science to design and states its advice as explicit guidelines (publisher page). Chapters cover lightness and contrast, colour, visual salience and finding information, static and moving patterns, space perception, visual objects and data objects, images and narrative, interaction, and visual thinking (publisher table of contents).
- Healy reports Ware's point that edge contrast is stronger in greyscale (luminance) than in red–green colour (Healy ch. 1).

Checks a skill could enforce
- None verified from the book. (Luminance-contrast checks belong to the colour researcher.)

Numbers worth keeping
- More than 160 explicit design guidelines; 11 chapters; 400+ colour illustrations (publisher page).

##### 12. Kosslyn, *Graph Design for the Eye and Mind* (2006) [SECONDARY via the author's later paper]

Read through: Kosslyn, Kievit, Russell & Shephard, "PowerPoint presentation flaws and failures: a psychological analysis," *Frontiers in Psychology* 3:230 (2012) ([full text](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00230/full)), section "Eight Cognitive Communication Principles" and Studies 1–3. The 2006 book was not read. The paper groups the principles by processing stage; the book's grouping (often summarized as connect with the audience / direct and hold attention / promote understanding and memory) was not verified.

Design standards it sets
- Eight principles (2012 paper): encoding: Discriminability (things meant to differ must differ enough to be told apart), Perceptual Organization (viewers group elements automatically and remember the groups), Salience (attention goes to large perceptible differences); working memory: Limited Capacity (people can hold and process only so much), Informative Change (viewers assume any visible change carries meaning); long-term memory: Appropriate Knowledge (use only concepts, jargon and symbols the audience knows), Compatibility (form should match meaning), Relevance (neither too much nor too little information).
- Graph rules derived from them (paper): choose the chart type that fits the point (line graphs for trends and interactions; bar graphs for specific values); line graphs need a continuous x-axis, bars suit discrete categories; about four perceptual units per panel at most; label directly rather than with keys; labels group with the nearest element, so place them next to what they name; order key entries as the display is ordered; inner grid lines help read precise values from bar graphs; viewers underestimate area, so area should not carry precise quantities; hue does not naturally signal amount (saturation or lightness does); tables larger than 2×2 need grid lines.

Checks a skill could enforce
- ≤4 groups/series/perceptual units per panel, else facet or highlight-and-grey.
- Line marks only when x is continuous or ordered in time; bars for discrete categories.
- Every label is spatially nearest to its referent; legend order matches the vertical order of series at the right edge of a line chart.
- No change of colour, style or position between related charts unless it means something (informative change).
- Jargon check: every axis title and term is in the audience's vocabulary or defined in the caption.

Numbers worth keeping
- 8 principles; about 4 perceptual units per panel; Study 1 coded 140 slideshows against 137 rules, and every slideshow violated Discriminability and Limited Capacity; Compatibility was violated least (31% strict scoring) (paper, Study 1 results).

#### Group C. Practice books (Few, Wilke, Healy, Knaflic, Schwabish, Cairo, Fung)

##### 13. Few, *Show Me the Numbers* (2004; 2nd ed. 2012) [AUTHOR-SUMMARY]

Read through: Few's white paper "Effectively Communicating Numbers: Selecting the Best Means and Manner of Display" (Perceptual Edge/ProClarity, 2005), which says it is based on the book ([PDF](https://www.perceptualedge.com/articles/Whitepapers/Communicating_Numbers.pdf)); and Few, "Eenie, Meenie, Minie, Moe: Selecting the Right Graph for Your Message," 18 Sept 2004 ([PDF](https://www.perceptualedge.com/articles/ie/the_right_graph.pdf)). The book was not read.

Design standards it sets
- Tables vs graphs (white paper pp. 4–5, 14): use a table when readers will look up individual values or need precise values; use a graph when the message lies in the shape of the data (patterns, trends, exceptions) or in comparisons of more than a few values; use both when both are needed.
- Seven quantitative relationships (white paper pp. 6–9; 2004 p. 5): time series, ranking, part-to-whole, deviation, distribution, correlation, nominal comparison. A pure nominal comparison should prompt the question whether another relationship (usually ranking, by sorting) would say more (white paper p. 9).
- Only two attributes encode quantities well: 2-D position and line length; avoid 2-D area, including pie slices, whenever possible (white paper p. 10; 2004 p. 3–4). Size and colour show that one value is bigger, not by how much (2004 p. 5).
- Four object types (white paper pp. 10–12): points (scatter plots; replace bars when the scale does not start at zero), lines (only along interval scales such as time; never to connect nominal or ordinal categories), bars (emphasize individual values; the quantitative scale must include zero), boxes (ranges and distributions; Tukey's box plot).
- Encoding by relationship (white paper p. 14; 2004 pp. 6–7): nominal comparison and ranking → bars (or points if no zero); time series → lines for shape, bars for individual values, points-and-lines for both; part-to-whole → bars (pies "don't work nearly as well"); stacked bars only when the whole and the parts must both be shown; deviation → lines or points-and-lines when combined with time, plus a reference line to compare against (2004); distribution → histogram (vertical bars) or frequency polygon (lines); correlation → scatter plot with trend line. For rankings, sort descending to stress high values, ascending to stress low ones (2004 p. 6).
- Where to put each variable (white paper pp. 15–16): time and other interval scales on the horizontal axis; horizontal bars when labels are long or bars are many; with three variables, put the most important along x in a line graph, and in a bar graph put adjacent the items the reader must compare most easily; encode the third variable with colours that stay distinct when photocopied; with a fourth variable use small multiples with consistent scales; avoid 3-D graphs.
- Remaining objects (white paper pp. 16–19): bars from zero; for lines/points the scale may run from a little below the minimum to a little above the maximum, but make the narrowing obvious; label directly where possible (e.g. at line ends); if a legend is needed, arrange its entries like the bars and drop its border; tick marks only on quantitative scales, 5–10 major ticks; quantitative scale on the left or nearest the values to emphasize, rarely on the right alone; with negative values, put the axis line at zero and labels outside the plot; grid lines only when values must be read more precisely or subsets compared across scatter plots, and then subdued; a descriptive title, axis titles unless obvious, and notes on how to read the graph.
- Remove distractions (white paper p. 13): remove anything that does not contribute; subdue what must stay (axis lines in light grey); a different colour per bar for a single series invites a search for meaning that is not there; use soft colours by default and save bright or dark colours for emphasis.
- Feature particular data (white paper p. 19): bright or dark colour against soft colours; borders on highlighted bars only; thicker highlighted lines; larger or filled highlighted points.
- Interval (binned) scales must use equal intervals; unequal bins change the message (2004 p. 3).

Checks a skill could enforce
- Relationship → mark table above (e.g. fail a line joining nominal categories; fail a pie when parts are compared precisely; fail stacked bars when only the parts matter).
- Bars: axis includes zero; if not, the agent must switch to dots.
- Narrowed axes on line/point charts: axis break or explicit note visible, or the range is plainly non-zero in the tick labels.
- Deviation chart: a reference line (target, zero, average) is drawn.
- Ranking chart: categories sorted by value in the direction that matches the claim.
- Long labels (e.g. >10–12 characters, threshold to be set by the skill) or many categories → horizontal bars.
- 5–10 major ticks on each quantitative axis.
- Single series: one colour for all bars unless a bar is deliberately highlighted.
- Highlight: exactly the featured items use the emphasis colour/weight.
- Histogram: equal bin widths.

Numbers worth keeping
- 6 design stages (white paper p. 3); 7 relationships; 2 effective quantitative attributes; 4 object types; 5–10 tick marks (p. 17); 3 variables per graph before small multiples (p. 16); Few cites studies that about 75% of business graphs show time series (p. 6); the larger of two circles in his example has 16× the area, which readers misjudge (p. 10); truncated bars make 90% of plan look like half (p. 12).

##### 14. Wilke, *Fundamentals of Data Visualization* (2019; free online) [PRIMARY for chapters read]

Read: ch. 1 Introduction ([html](https://clauswilke.com/dataviz/introduction.html)); ch. 10 Visualizing proportions ([html](https://clauswilke.com/dataviz/visualizing-proportions.html)); "The principle of proportional ink" ([html](https://clauswilke.com/dataviz/proportional-ink.html)); ch. 23 Balance the data and the context ([html](https://clauswilke.com/dataviz/balance-data-context.html)); ch. 26 Don't go 3D ([html](https://clauswilke.com/dataviz/no-3d.html)); ch. 29 Telling a story and making a point ([html](https://clauswilke.com/dataviz/telling-a-story.html)).

Design standards it sets
- Triage labels (ch. 1): **ugly** = aesthetic problems but clear and informative; **bad** = perception problems (unclear, confusing, overly complicated or deceptive); **wrong** = mathematical problems, objectively incorrect. A good figure is informative, looks appealing, and could be printed as is. If one number is twice another, the figure must show it twice as large.
- Proportional ink (credited to Bergstrom and West): shaded areas must be proportional to the values they represent. Bars on linear axes start at 0; shading under a line from an arbitrary baseline misleads; bars may show differences if the figure says it shows differences; on log axes, bars are valid only for ratios and must start at 1; amounts spanning orders of magnitude go on a log axis as dots, with labels beside the dots; pies satisfy the principle but distances are judged better than areas, so prefer bars when precise comparison matters.
- Proportions (ch. 10, Table 10.1): no form is consistently best. Pies: good for showing parts of a whole, emphasizing simple fractions (1/2, 1/3, 1/4) and very small data sets; poor for comparing relative proportions or many pieces. Side-by-side bars: best for comparing individual fractions; do not show the whole. Stacked bars: good for many sets or time series of proportions, but middle segments shift, so Wilke "normally" does not recommend them except with two segments per stack; add a 50% reference line to show majorities.
- Balance data and context (ch. 23): Tufte's maximize-data-ink applies only "within reason"; too busy (frames around everything, dense prominent grids) and too sparse (faint unreadable labels, floating points, legend symbols mistaken for data) are both failures. Frames around the whole figure are unnecessary; a panel frame is optional (Wilke prefers open). Grids light grey, at major ticks only, perpendicular to the main variable (vertical grid for horizontal bars); both directions for scatter plots. A reference line is needed when values are read against a baseline (e.g. index = 100); use a diagonal line for paired x–y comparisons instead of a grid. Default to a white background with minimal light grids.
- 3-D (ch. 26): gratuitous 3-D is always wrong; 3-D position scales are generally to be avoided because the 2-D projection cannot be inverted; acceptable cases are interactive rotation, VR/AR, slow animation, or genuinely 3-D objects. Alternatives: separate 2-D panels, a third variable on size/colour/shape, trellis (small multiples).
- Telling a story (ch. 29): audiences build a story anyway, so give one; one figure rarely tells a whole story; "make a figure for the generals" (busy decision-makers): simplify and drop tangential variables; build up to complex figures (show one panel before the full small-multiple grid); balance memorability and clarity (pictograms/isotype only when they encode data); keep a consistent visual language but use different chart types for distinct analyses; order figures from close-to-raw data to derived quantities.

Checks a skill could enforce
- Triage every chart in review as OK / ugly / bad / wrong and block on bad or wrong.
- Bars and filled areas: baseline 0 (linear) or 1 (log, ratios only); fail log-scale bars of amounts.
- Shaded area under a line: baseline 0, or the shading is explicitly labelled as a difference from a stated reference.
- Stacked bars compared across categories with >2 segments: warn and propose side-by-side bars or small multiples.
- Grids: light, major ticks only, perpendicular to the main comparison; no frame around the whole figure.
- Indexed or target-relative values: reference line present.
- Paired comparisons (before/after on x vs y): diagonal y = x line present.
- 3-D: fail unless interactive or a physical 3-D object.
- Report-level: ≤3–6 figures per story line; raw before derived; a complex grid is preceded by a single-panel version in talks.

Numbers worth keeping
- Figures per context (ch. 29): 1 for a blog post or tweet; 3–6 for a scientific paper (more go to a supplement); about 3 distinct stories in an hour-long talk; no more than 3–6 figures per story line; the book itself aims for ≤6 figures per self-contained section.
- Table 10.1: 6 criteria × 3 forms (pie, stacked bars, side-by-side bars). 50% reference line for two-segment stacks (ch. 10).

##### 15. Healy, *Data Visualization: A Practical Introduction* (2nd ed., March 2026; free online), ch. 1 "Look at Data" [PRIMARY]

Read: ch. 1 ([html](https://socviz.co/01-look-at-data.html)); edition and date from the book's home page ([socviz.co](https://socviz.co/)).

Design standards it sets
- Three distinct kinds of badness: bad taste (tacky, cluttered, inconsistent), bad data (good-looking graphs of flawed, selective or wrongly measured data; polish can make them more persuasive), bad perception (tasteful graphs that are misread because of how people see length, area and shape).
- Tufte's data-ink and chartjunk rules are useful but not sufficient: embellished charts are more memorable and enjoyable without being easier to read (Bateman et al. 2010); unusual visuals are more memorable (Borkin et al. 2013); Tufte's minimalist box plot was the hardest to interpret (Anderson et al. 2011), so labels, grid lines and some redundancy can help.
- Look at the data: Anscombe's quartet (same summary statistics, different pictures) and single influential points show why summaries and models need plots.
- Perception: decode best from position on a common scale, then unaligned position, length, angle, area (Cleveland & McGill; replicated by Heer & Bostock 2010); for unordered categories use spatial region, hue, motion, shape (after Munzner); acute angles are underestimated and obtuse overestimated; area exaggerates differences; perceived slope depends on aspect ratio; 3-D misleads; in stacked bars only the bottom series, which sits on the common baseline, is easy to read; combining several channels overloads viewers quickly; Gestalt grouping can make people see structure in noise.
- Rules he states: bar charts generally need a zero baseline (with "moderate" agreement among experts); dot plots can use the data range without deceiving; pies are usually a bad idea; avoid area and 3-D encodings where possible; prefer position on a common scale; limit the number of channels used at once.
- Judgement: software cannot force honesty; restricting an axis can be legitimate or deceptive depending on intent and labelling; the main audience is often yourself, so honest exploration matters; good looks do not stop you fooling yourself.

Checks a skill could enforce
- Before any model or summary is charted, a raw-data plot (points or distribution) exists for the same variables.
- Stacked bars: if comparisons of non-bottom segments matter, switch to grouped bars or facets.
- Channel budget per panel (e.g. ≤3 mapped variables) — matches Wickham.
- Aspect ratio sanity: when the claim is about a rate of change, the agent records the chosen aspect ratio and why.
- Badness triage: taste / data / perception, each checked separately.

Numbers worth keeping
- Anscombe: 4 data sets × 11 observations, correlation about 0.81 each. Healy's ranking lists for ordered (≈8 channels) and unordered (4 channels) data.

##### 16. Knaflic, *Storytelling with Data* (2015) [SECONDARY / AUTHOR-SUMMARY]

Read through: the publisher's description listing the six lessons ([Wiley](https://www.wiley.com/en-us/Storytelling+with+Data%3A+A+Data+Visualization+Guide+for+Business+Professionals-p-9781119002253)); Knaflic's blog post "What's the Big Idea?" ([storytellingwithdata.com, Feb 2014](https://www.storytellingwithdata.com/blog/2014/02/whats-big-idea)); and E. Ricks, "Exploring data is different than explaining data," SWD blog, Aug 2021 ([post](https://www.storytellingwithdata.com/blog/2021/8/16/exploring-data-is-different-than-explaining-data)). The book was not read.

Design standards it sets
- Six lessons (publisher description): understand context and audience; choose the right type of graph; recognize and remove clutter; direct attention to what matters; apply design concepts; use storytelling so the message resonates.
- The Big Idea (blog, after Nancy Duarte's *Resonate*): one sentence that (1) states your point of view, (2) says what is at stake, (3) is a complete sentence; be able to state it before building the communication; each slide gets its own Big Idea plus one overarching Big Idea. It is a further distillation of the "3-minute story," a short spoken summary that does not rely on data or visuals.
- Exploring vs explaining (Ricks): exploratory analysis is getting familiar with the data; explanatory analysis starts once there is a specific insight and a specific audience, and aims at action. Exploratory output mixes key insights with irrelevant detail, so the explanatory step is editorial: decide what to include. The chart type and data can stay the same while the visual is modified (sparing colour on the key category, the takeaway stated in words, the action made clear).

Checks a skill could enforce
- A one-sentence Big Idea (point of view + stakes, complete sentence) is written before an explanatory chart is drawn; each explanatory chart maps to one such sentence.
- The explanatory version of a chart differs from its exploratory version by pruning: count series/annotations removed or greyed; at least the non-essential ones are gone.
- Emphasis colour used on ≤1 category/series (or one group) per chart.
- Title or subtitle states the takeaway in words.

Numbers worth keeping
- 6 lessons; Big Idea has 3 components; the 3-minute story (time box).

##### 17. Schwabish, *Better Data Visualizations* (2021) [AUTHOR-SUMMARY]

Read through: Schwabish's post "Five guidelines for better data visualizations," 18 Dec 2024 ([Substack](https://jschwabish.substack.com/p/five-guidelines-for-better-data-visualizations)); and the abstract of Schwabish, "An Economist's Guide to Visualizing Data," *J. Economic Perspectives* 28(1): 209–234 (2014) ([AEA](https://www.aeaweb.org/articles?id=10.1257/jep.28.1.209)). The book and the JEP full text were not read.

Design standards it sets
- Five guidelines (2024 post): (1) show the data, neither too much nor too little, and make clear what to focus on; (2) reduce the clutter (default gridlines, tick marks, data labels, markers); (3) integrate the graphics and the text: active, concise titles, useful labels, annotations that explain, not just describe; (4) small multiples: break a crowded chart into several smaller ones (e.g. 50 state lines into four regional panels, or into rising / falling / flat groups); (5) start with gray: draw everything in one weight and grey, then add colour, labels and emphasis deliberately. (The book's own fourth guideline is listed elsewhere as "avoid the spaghetti chart"; I saw that only in a search snippet of the table of contents, not in a page I opened.)
- JEP abstract: economists should plan graphics that are clear and persuasive because good graphics now travel further.

Checks a skill could enforce
- Gray-first build: the chart code first renders all marks in one neutral colour; every non-neutral colour in the final chart has a recorded purpose.
- Title is a sentence with a verb that states the finding (explanatory charts).
- Spaghetti check: a line chart with more than a set number of series (e.g. >4–5, aligning with Kosslyn's ~4 units) must be faceted or reduced to highlighted series over grey context.
- Default chart furniture (markers on every point, data labels on every bar, heavy gridlines) removed unless needed.

Numbers worth keeping
- 5 guidelines; the 50-states-into-4-regions example (2024 post).

##### 18. Cairo, *The Truthful Art* (2016) [SECONDARY]

Read through: Cornell INFO 3312 course notes "Great visualizations" ([html](https://info3312.infosci.cornell.edu/notes/great-viz.html)), which summarize ch. 2, "The Five Qualities of Great Visualizations." The book was not read.

Design standards it sets
- Five qualities, treated as spectrums to be maximized together with trade-offs: truthful (based on honest, thorough research; honest with the audience and with yourself; may simplify but must not obscure complexity); functional (lets the reader do the intended task: compare, see trends, estimate proportions; form follows the task); beautiful (aesthetics that invite exploration, part of communication not decoration); insightful (reveals evidence that would otherwise be hard to see); enlightening (changes understanding for the better; topic choice matters).
- Review questions (course notes): does an axis truncation exaggerate differences, and is zero a meaningful reference? Does the data support the claim (no causation from correlation)? What comparison should the reader make and does the form enable it? Would rates or percentages be more accurate than raw counts? Is the topic worth showing?

Checks a skill could enforce
- Counts vs rates: when groups differ in size, the agent must justify showing raw counts instead of rates/percentages.
- Causal language: chart titles and annotations contain no causal verbs unless the analysis design supports causation (hand-off to study-design skill).
- Functional check: the stated reader task (compare / trend / proportion / distribution / relationship) matches the chosen form.

Numbers worth keeping
- 5 qualities (ch. 2).

##### 19. Kaiser Fung, Junk Charts "Trifecta Checkup" [SECONDARY]

Read through: a course page "How to Judge Visualizations" ([jonpage.github.io](https://jonpage.github.io/r-course/trifecta.html)). The original Junk Charts reference page (junkcharts.typepad.com) now redirects to a hosting company's page, and the web archive could not be fetched.

Design standards it sets
- Three questions asked in order: **Q** — what is the question the chart is meant to answer? **D** — what do the data say about that question? **V** — what does the visual say, and does it present the data effectively?
- A chart is labelled by the corners it fails: e.g. a good question and relevant data with weak visuals is type V; a polished visual built on the wrong question and wrong data is type QD.

Checks a skill could enforce
- Before drawing: Q written as a question; D listed (source, variables, transformations) and checked as able to answer Q.
- After drawing: V judged against Q (does the chart answer exactly this question?) and against D (does it show what the data say, no more?). Record the failure type when a chart is rejected.

Numbers worth keeping
- 3 corners. (Search snippets say Fung's 2014 reference page classifies critiques into eight types, i.e. all combinations of the three corners; not verified on a page I read.)

#### Group D. Statistics papers (Gelman & Unwin; Gelman, Pasarica & Dodhia; Kastellec & Leoni)

##### 20. Gelman & Unwin, "Infovis and Statistical Graphics: Different Goals, Different Looks" (*JCGS* 2013, with discussion) [PRIMARY]

Read: preprint dated 20 Jan 2012 ([PDF](https://sites.stat.columbia.edu/gelman/research/published/vis14.pdf)); page numbers below are the preprint's.

Design standards it sets
- Six goals in two families (pp. 8–9). Discovery: give an overview (qualitative sense of the data set, checking assumptions, confirming known results, looking for patterns); convey the scale and complexity of the data; exploration (flexible displays, small multiples or interactive graphics, to find unexpected aspects). Communication: communicate to self and others in a readily understandable way (information density is good only if the information can be extracted); tell a story; attract attention and stimulate interest. Trying to meet all six at once is meaningless (p. 9).
- We communicate when we display a convincing pattern; we discover when we see deviations from expectations, which may come from an explicit or implicit model (p. 9).
- Exploratory vs presentation graphics (p. 4): exploration = thousands of graphs seen by one person, about speed, flexibility and alternative views; presentation = a few graphs seen by thousands, about care, specifics and a single view; a graphic designer helps presentation more than exploration; the first consumer of any graph is the person who makes it, so presentation skills help in exploration too.
- Do not cram into one graph what two or more graphs show better (abstract; the box-office example, p. ~20).
- Prefer repeated simple, standard forms (scatterplots, time series) so attention goes to the data; conventions (predictor on x, outcome on y; bar area as relative amount) carry part of the explanation and should be broken only for very good reason (pp. 10, 25).
- A graph lives inside annotations, legend, title, caption, text, story and headline, which must agree with each other (p. 10).
- Graphics and analysis are complementary; a picture plus 1,000 words beats two pictures or 2,000 words (p. 8). Effective data graphs are implicit or explicit comparisons to models; when graphing a model, show the data alongside (p. 14).

Checks a skill could enforce
- Each chart is tagged with its goal: discovery (overview / scale / exploration) or communication (self/others / story / attention); communication charts get one main point.
- Split test: if a chart is asked to support two different comparisons, make two charts.
- Model charts overlay or sit beside the data they summarize.
- Non-standard forms (radial, circular, novel glyphs) require a stated reason that a standard form cannot meet.
- Title, caption, annotations and surrounding text make the same claim (no contradictions).

Numbers worth keeping
- 6 goals (3 discovery + 3 communication); Tukey's 4 purposes (pp. 7–8).

##### 21. Gelman, Pasarica & Dodhia, "Let's Practice What We Preach: Turning Tables into Graphs" (2002), *The American Statistician* 56(2): 121–130 [PRIMARY]

Read: full paper ([PDF](https://sites.stat.columbia.edu/gelman/research/published/dodhia.pdf)).

Design standards it sets
- The main reason to display numbers in a research paper is to make comparisons, and well-designed graphs beat tables for that; tables win only when exact numbers must be read off (Sections 1, 2.2). Graphs can beat tables even for very small data sets; precise values can be added as labels (Section 2.1).
- Layout (Section 2.2): explanatory variable on x, outcome on y, with two exceptions (binary outcome: two continuous predictors on the axes, outcome as symbols; cases with verbal labels: lay the outcome horizontally so labels read easily). Axes are precious: never order by ID number or alphabet; use natural order, decreasing frequency, or theme. Make several plots rather than cramming one. Make a plot square if and only if x and y are on the same scale.
- Baselines focus comparisons: zero is the relevant baseline for most of their plots; add other baselines as dotted lines (e.g. an odds ratio of 1) (Section 2.2).
- Align key comparisons side by side and connect them with lines unless lines confuse; keep lines thin; avoid needless shading; keep symbols distinct; jitter discrete values in scatterplots; make axis labels readable; put labels on the graph instead of a legend code; the most crucial tool is juxtaposing many small plots (Section 2.2).
- Recipe used for a multi-comparison table (Section 3, example 5): isolate each comparison in its own plot with its own y-scale; common x-axis across plots; align plots vertically; one line per comparison; include zero as a y boundary where meaningful; show ±1 standard error bounds.
- Three steps for most research displays (Section 4.2): (1) identify the key comparisons; (2) show them on small individual plots with comparison lines or axes where appropriate; (3) control the graphics enough that small legible plots can be juxtaposed.
- Graphs need more up-front effort than tables, for maker and reader, but make comparisons possible that tables hide (Section 4.1).

Checks a skill could enforce
- Comparison list: before plotting, list the comparisons the reader must make; each must be readable within one panel (aligned, adjacent, common scale).
- Square aspect only when both axes share units and scale (and then 1:1 with a y = x line if relevant).
- Category order not by ID or alphabet.
- Reference lines at meaningful null values (0 for differences, 1 for ratios).
- Uncertainty: estimates in a results chart carry interval bars (the uncertainty researcher owns which intervals).
- Small-multiple layout: shared x across aligned panels; independent y only when the comparison is within panels.

Numbers worth keeping
- The JASA issue studied had 72 figures and 60 tables (Section 1); 7 worked examples; over a third of tables were summaries of frequency evaluations (Section 4.1, Fig. 8); 3-step plan (Section 4.2); ±1 SE bounds in their redraws.

##### 22. Kastellec & Leoni, "Using Graphs Instead of Tables in Political Science" (2007), *Perspectives on Politics* 5(4): 755–771 [ABSTRACT]

Read: abstract and reference list on the publisher page ([Cambridge](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S1537592707072209)); full text was blocked (author PDF returned 403).

Design standards it sets
- Using a sample of leading political science journals, the authors document a strong preference for tables over graphs; graphs make presentation clearer and correct inferences easier, and the extra work is worth it; they convert published tables, including regression tables, into graphs; regression graphs put point estimates and confidence intervals first (abstract). Replication code is at tables2graphs.com (abstract footnote).

Checks a skill could enforce
- Regression or model results meant for comparison are shown as a coefficient (dot-and-interval) plot rather than a table, unless exact values are the point.

Numbers worth keeping
- None verified beyond the citation details.

#### Group E. Process-framework sources (details of the processes are in Q3)

##### 23. Munzner, "A Nested Model for Visualization Design and Validation" (IEEE TVCG, InfoVis 2009) [PRIMARY]

Read: full paper ([PDF](https://www.cs.ubc.ca/labs/imager/tr/2009/NestedModel/NestedModel.pdf)).

Design standards it sets
- Four nested levels (Section 2): characterize the domain problem and data; abstract into operations (tasks) and data types; design the visual encoding and interaction; design the algorithm. The output of each level is the input to the next, so an upstream error cascades: a poor abstraction cannot be rescued by perfect encoding.
- Four threats (Section 1): wrong problem (users don't do that); wrong abstraction (showing them the wrong thing); wrong encoding/interaction (the way you show it doesn't work); wrong algorithm (too slow).
- Validation per level (Section 3, Fig. 2): domain — immediate: observe and interview target users; downstream: adoption (weak signal). Abstraction — downstream only: target users doing their own work (anecdotes, insights), then field studies of the deployed system. Encoding — immediate: justify the design against known perceptual and cognitive principles; heuristic evaluation and expert review check that no known guideline is broken; downstream: lab studies (time, errors), qualitative discussion of result images (strongest when it states explicitly what the reader should see rather than assuming readers will infer it), quantitative image metrics. Algorithm — complexity analysis; then measured time and memory; result images also show correctness.
- Immediate validations are partial evidence only; downstream ones are needed (Section 3). Mismatch error: validating at a level different from the claim (e.g. defending an encoding with timing data) (Section 3.7).
- Practice is iterative, not strictly sequential; low-fidelity prototypes let downstream checks happen earlier (Section 3.2). Designers often skip domain characterization, assume the first abstraction is right, and jump to encoding; stating the problem as generic operations and data types exposes a sloppy upstream level (Section 2.3). Abstraction is the most neglected level (Section 6.2).

Checks a skill could enforce
- The chart spec records, in order: domain question; abstract task (e.g. compare, find trend, find extremes, characterize distribution, correlate) and data types; encoding; implementation. A missing upstream entry blocks the chart.
- Encoding justification: each encoding choice cites the principle it follows (channel rank, zero baseline, etc.), i.e. a heuristic review against this rule list.
- Result-image discussion: the agent writes what the reader should see in the rendered image, then checks the image actually shows it.

Numbers worth keeping
- 4 levels, 4 threats, 3 recommendations (distinguish levels; state upstream assumptions; value problem characterization).

##### 24. Brehmer & Munzner, "A Multi-Level Typology of Abstract Visualization Tasks" (IEEE TVCG, InfoVis 2013) [PRIMARY]

Read: full paper ([PDF](https://www.cs.ubc.ca/labs/imager/tr/2013/MultiLevelTaskTypology/brehmer_infovis13.pdf)).

Design standards it sets
- Describe every task by **why**, **how** and **what** (inputs and outputs), with why first because practitioners translate domain problems into abstract tasks before design choices (Section 3).
- Why (Section 3.1): consume — present (succinct communication, telling a story, guiding an audience), discover (generate and verify hypotheses), enjoy (casual); produce (create artefacts: derived data, annotations, recorded states). Search — lookup (target and location known), locate (target known, location not), browse (location known, target not), explore (neither known; often from an overview). Query — identify (one target), compare (several), summarize (all).
- How (Section 3.2): encode; manipulate (select, navigate, arrange, change, filter, aggregate); introduce (annotate, import, derive, record). Record keeps provenance.
- What (Section 3.3): "bring your own what," but always state each task's inputs and outputs so tasks can be chained (the output of one is the input of the next).

Checks a skill could enforce
- Each chart's purpose is one of present / discover (plus the query verb: identify / compare / summarize); a "present" chart must name the single comparison or summary it supports.
- Exploration log: derived data and annotations produced during exploration are recorded (produce/record) so explanatory charts can cite them.

Numbers worth keeping
- 3 question families; 3 consume goals; 4 search types; 3 query types; 3 how classes with 10 named methods.

##### 25. Sedlmair, Meyer & Munzner, "Design Study Methodology: Reflections from the Trenches and the Stacks" (IEEE TVCG, InfoVis 2012) [PRIMARY]

Read: full paper ([PDF](https://www.cs.ubc.ca/labs/imager/tr/2012/dsm/dsm.pdf)).

Design standards it sets
- Nine stages in three phases (abstract, Fig. 2): precondition — learn, winnow, cast; core — discover, design, implement, deploy; analysis — reflect, write. Laid out linearly but overlapping and iterative.
- Design stage (Section 4.2.2): design is generating and validating data abstractions, visual encodings and interactions. The basic cycle is identify requirements → generate multiple solutions → select the best. Keep a broad "consideration space," filter it with design principles to a narrow "proposal space," show proposals to users as paper mock-ups, data sketches or low-fidelity prototypes, then pick one or several. The aim is satisfying, not optimizing: there are many good and acceptable answers, and a small consideration space risks settling for an acceptable one while missing a good one.
- Pitfalls relevant to single charts: PF-1 premature jumping (e.g. building before understanding the problem); PF-19 too little attention to abstraction; PF-20 considering too few solutions and committing early; PF-21 asserting a need for a favourite technique; PF-22 non-rapid prototyping (the longer you code, the harder it is to throw away); PF-26 expert praise is necessary but not sufficient validation.

Checks a skill could enforce
- At least 2–3 candidate encodings sketched or rendered for each explanatory chart; the choice and a one-line reason for rejecting the others are logged.
- Candidates are cheap (quick default renders) before polishing.
- The agent does not default to its usual chart type without comparing it to an alternative.

Numbers worth keeping
- 21 design studies reflected on; 9 stages; 3 phases; 32 pitfalls.

##### 26. Roberts, Headleand & Ritsos, Five Design-Sheets (FdS) (TVCG 2016; book 2017) [AUTHOR-SUMMARY]

Read: the authors' one-page overview ([PDF](https://fds-design.github.io/assets/The-Five-Design-Sheet-Methodology.pdf)). The TVCG paper was not read (file exceeded the fetch limit).

Design standards it sets
- Five sheets, each with five parts. Sheet 1 (ideas): ideas, filter, categorize, combine/refine, question. Sheets 2–4 (three alternative designs): layout, focus/zoom, information, operations, discussion. Sheet 5 (realization, the design to build): layout, focus/zoom, information, operations, detail.
- Process cycle: meet the client → generate ideas → three alternative design sheets → discuss with the client → implement → meet again and refine. Low-fidelity sketching maximizes the number of refinements before committing to code (the overview cites Rettig 1994).

Checks a skill could enforce
- Explanatory charts pass through: idea list (many forms) → filter and group → three alternatives each with layout / focus / information shown / what the reader does / pros and cons → one realization with full detail.

Numbers worth keeping
- 5 sheets × 5 parts; 3 alternative designs; method first published 2011.

##### 27. Muth, "What questions to ask when creating charts," Datawrapper blog, 15 Nov 2017 [PRIMARY]

Read: full post ([datawrapper.de](https://www.datawrapper.de/blog/better-charts)).

Design standards it sets
- Three steps, in a fixed order because changing an earlier step forces changes later. (1) Define your point: why is the chart here, what is interesting, what is the one thing readers should remember; write the headline as a hypothesis the chart will prove. (2) Emphasize the point in the chart: chart-type choice and data research/cleaning/analysis live here; add comparison data (earlier years, other groups, averages) chosen by the point; if the data do not support the hypothesis, return to step 1; highlight with colour and push context to grey; annotate (ranges, arrows) to guide the eye and answer "why" questions. (3) Explain what the final chart shows: precise title and description (what, units, scope such as "selected," time range), a label for every data element placed close to it, and always a source note.

Checks a skill could enforce
- Headline exists before styling and is a claim; the plotted data support it (else back to step 1).
- At least one comparison series or reference value is present for any single-series explanatory chart.
- Description states measure, unit, scope and period; every data element is labelled near itself; a source line exists.

Numbers worth keeping
- 3 steps.

### Inferences

- The canon's rules fall into four families that a skill can test separately: **integrity** (proportional ink, zero baselines for bars, lie factor near 1, no extra dimensions, deflated money, honest transformations), **encoding** (expressiveness, effectiveness ranking, importance ordering, discriminability, at most about 3 mapped variables and 4 groups per panel), **economy** (remove non-data ink, but "within reason"), and **explanation** (title stating the point, direct labels, units, reference lines, annotations, source, a verbal summary).
- Most canonical rules can be checked on the chart specification (code) without looking at pixels: channel–type match, zero baseline, category order, number of mapped variables and series, 3-D or polar coordinates, shared facet scales, labelled transforms, presence of title/units/source. Pixel-level checks are needed for label overlap and legibility, perceived proportionality of area marks, greyscale distinguishability and clutter.
- The canon offers few hard numbers: lie factor 0.95–1.05; ≤3 mapped variables per panel (Wickham); about 4 perceptual units per panel (Kosslyn); 5–10 ticks (Few); 2 effective digits (Ehrenberg); ~45° banking (Cleveland, Tufte, disputed); 3–6 figures per story line (Wilke); ~20 numbers or fewer → table (Tufte via lecture notes). Everything else is a qualitative rule that needs a yes/no judgement recorded by the agent.

### Gaps

- The books themselves were not readable online for Tufte (all volumes), Bertin, Cleveland, Wilkinson, Munzner's VAD, Ware, Kosslyn 2006, Few's *Show Me the Numbers*, Knaflic, Schwabish, Cairo. Notes for these rely on author articles/slides or other people's summaries (tagged above).
- Unverified against the original: Tufte's range frames and dot-dash plots, the exact wording and page of the 0.95–1.05 lie-factor band, Cleveland's scale rules (when to include zero, log scales, scale breaks), Bertin's "length" (number of distinguishable steps per variable), the grouping of Kosslyn's principles in the 2006 book, Ware's guideline list, Kastellec & Leoni's survey numbers, Fung's eight critique types.

## Q2. Where do the canonical rules conflict with each other or with later evidence?

### Takeaway

The disagreements cluster in eight places: how much ink to strip; pies and stacked bars; zero baselines for marks other than bars; banking to 45°; frames, grids, ticks and legends; dense versus simple displays; tables versus graphs; and standard forms versus attention-getting novelty. Almost every one dissolves once the rule is conditioned on the mark type (length/area versus position), the goal (explore versus explain; look up versus see a pattern) and the audience. Banking is the one place where the canonical target (45°) has been challenged by later method papers. The experiments themselves belong to the perception researcher; only the sources are flagged here.

### Cited Findings

**C1. Data-ink minimalism versus embellishment and context.**
- For stripping: maximize data-ink, erase non-data ink and redundant data ink, avoid chartjunk ([Stasko on Tufte](https://faculty.cc.gatech.edu/~stasko/7450/16/Notes/tufte.pdf), slides 34–37, 54); remove anything that does not contribute ([Few 2005](https://www.perceptualedge.com/articles/Whitepapers/Communicating_Numbers.pdf), p. 13); reduce clutter, start with grey ([Schwabish 2024](https://jschwabish.substack.com/p/five-guidelines-for-better-data-visualizations)).
- Qualified: Tufte's rule holds only "within reason," Tufte's own minimal designs go too far, and too-sparse figures fail ([Wilke ch. 23](https://clauswilke.com/dataviz/balance-data-context.html)); data-ink is useful but not sufficient ([Healy ch. 1](https://socviz.co/01-look-at-data.html)).
- Later evidence cited by the canon: embellished charts were more memorable and enjoyable without being easier to read (Bateman et al. 2010), unusual visuals are more memorable (Borkin et al. 2013), and Tufte's minimalist box plot was hardest to interpret (Anderson et al. 2011) ([Healy ch. 1](https://socviz.co/01-look-at-data.html)); embellished charts matched plain ones on accuracy and were recalled better weeks later, with Stasko's caveats (very simple data, very plain comparison charts, "it's all about purpose"), and a further study found common chart types less memorable than unique ones, while memorability is "only one dimension" of usefulness ([Stasko](https://faculty.cc.gatech.edu/~stasko/7450/16/Notes/tufte.pdf), slides 60–61); memorability and clarity must be balanced, and pictograms should encode data rather than decorate ([Wilke ch. 29](https://clauswilke.com/dataviz/telling-a-story.html)).
- Goal-dependence: attracting attention is one of the six legitimate goals ("graphs are grabby," p. 9); infographics ideally attract, grab attention and tell a story, while statistical graphics aim at patterns and comparisons (p. 14); attractiveness can motivate readers (p. 10), but features that make a graphic attractive may detract from what it conveys (p. 11) ([Gelman & Unwin](https://sites.stat.columbia.edu/gelman/research/published/vis14.pdf)); "beautiful" is one of five qualities ([Cairo via Cornell notes](https://info3312.infosci.cornell.edu/notes/great-viz.html)).

**C2. Pies and stacked bars.**
- Against pies: pies "don't work nearly as well" as bars; avoid 2-D area including pie slices ([Few 2005](https://www.perceptualedge.com/articles/Whitepapers/Communicating_Numbers.pdf), pp. 10, 14); pies are "usually a bad idea" ([Healy](https://socviz.co/01-look-at-data.html)); warn on polar coordinates because length beats angle and area ([Wickham 2010](https://vita.had.co.nz/papers/layered-grammar.pdf), s. 7); area is underestimated ([Kosslyn et al. 2012](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00230/full)); angle and area rank below position and length ([Mackinlay 1986](https://courses.ischool.berkeley.edu/i247/f05/readings/Mackinlay_APT_TOG86.pdf), Figs. 14–15; [Munzner marks deck](https://cs.ubc.ca/~tmm/talks/vad/VAD-marks.pdf)).
- Qualified support: no form is consistently best; pies suit simple fractions and very small data sets and satisfy proportional ink ([Wilke ch. 10](https://clauswilke.com/dataviz/visualizing-proportions.html), Table 10.1; [proportional ink](https://clauswilke.com/dataviz/proportional-ink.html)), though Wilke still prefers bars when precise comparison matters. The pie's defenders and critics agree on the condition: one whole, few parts, no precise comparison between parts.
- Stacked bars: only when both whole and parts are needed ([Few 2005](https://www.perceptualedge.com/articles/Whitepapers/Communicating_Numbers.pdf), p. 14); normally not recommended beyond two segments ([Wilke ch. 10](https://clauswilke.com/dataviz/visualizing-proportions.html)); only the bottom series is easy to read ([Healy](https://socviz.co/01-look-at-data.html)).

**C3. Zero baselines.**
- Length and area encodings need zero: bars and shaded areas start at 0 ([Wilke, proportional ink](https://clauswilke.com/dataviz/proportional-ink.html); [Few 2005](https://www.perceptualedge.com/articles/Whitepapers/Communicating_Numbers.pdf), pp. 12, 16; [Healy](https://socviz.co/01-look-at-data.html); Tufte's "where's the baseline?" examples in [Stasko](https://faculty.cc.gatech.edu/~stasko/7450/16/Notes/tufte.pdf), slides 12–16).
- Position encodings may use a narrowed range if it is obvious: points and lines may run from a little below the minimum to a little above the maximum ([Few 2005](https://www.perceptualedge.com/articles/Whitepapers/Communicating_Numbers.pdf), p. 16); dot plots can use the data range without deceiving, and a non-zero axis can be informative when clearly labelled ([Healy](https://socviz.co/01-look-at-data.html)); sparklines are scaled to their content (range, percent change, log, broken scales) ([Tufte essay](https://www.edwardtufte.com/notebook/sparkline-theory-and-practice-edward-tufte/)).
- Statisticians' variant: zero (zero parameter value, standard error or probability) is a relevant baseline in most of their plots, including line plots, because absolute magnitude matters, e.g. when comparing standard errors; a dotted line marks other baselines such as an odds ratio of 1 ([Gelman et al. 2002](https://sites.stat.columbia.edu/gelman/research/published/dodhia.pdf), Section 2.2 and the Section 3 examples); ratios on log axes start at 1 ([Wilke](https://clauswilke.com/dataviz/proportional-ink.html)).
- Cleveland (as summarized) offsets zero so points do not sit on the axis line, which is about padding rather than inclusion ([UW summary](https://courses.washington.edu/glac595/ARCHIVES/FALL_2009_SCIENTIFIC_WRITING/REPORTS/week_07_Cleveland_Ch1_2_summary.pdf)); his own rule on including zero was not verified.

**C4. Banking to 45° and aspect ratio.**
- For 45°: Cleveland's median-slope and length-weighted-orientation methods centre segment orientations on 45° ([Talbot et al. 2011](https://tableau.com/sites/default/files/2023-01/infovis2011-talbot-arclengthbanking.pdf), Introduction; [Wickham 2010](https://vita.had.co.nz/papers/layered-grammar.pdf), s. 7); sparklines are banked to about 45° ([Tufte essay](https://www.edwardtufte.com/notebook/sparkline-theory-and-practice-edward-tufte/)).
- Against or revised: Heer & Agrawala (2006) proposed orientation-resolution methods instead; Talbot, Gerth & Hanrahan (2011) find that all four earlier methods have shortcomings (three change their answer when the same curve is parameterized differently, none preserves symmetric shapes, most can give extreme aspect ratios on simple inputs) and recommend minimizing arc length at constant area as the default ([Talbot et al. 2011](https://tableau.com/sites/default/files/2023-01/infovis2011-talbot-arclengthbanking.pdf), abstract and Section 1). A 2012 follow-up by the same authors reportedly found slope-ratio errors are not generally smallest at 45° (seen only in a search snippet; not verified).
- Other aspect rules: square only when both axes share a scale ([Gelman et al. 2002](https://sites.stat.columbia.edu/gelman/research/published/dodhia.pdf), Section 2.2); perceived slope depends on aspect ratio ([Healy](https://socviz.co/01-look-at-data.html)).

**C5. Frames, grids, ticks, legends.**
- Frames: Cleveland puts data inside a rectangle of scale lines, often on all four sides ([Lyons handout](https://www.stat.cmu.edu/~brian/rm/764-2016/week05/graphs%20and%20tables/workshop_lyons_ray.pdf); [UW summary](https://courses.washington.edu/glac595/ARCHIVES/FALL_2009_SCIENTIFIC_WRITING/REPORTS/week_07_Cleveland_Ch1_2_summary.pdf), where a seminar debated whether the box is clutter and mostly found it helpful because it shows where to look); Wilke prefers an open panel and calls frames around the whole figure unnecessary ([ch. 23](https://clauswilke.com/dataviz/balance-data-context.html)); Tufte's range frames could not be verified.
- Grids: mostly a vestige, use only for needed precision or cross-plot comparison, and subdue ([Few 2005](https://www.perceptualedge.com/articles/Whitepapers/Communicating_Numbers.pdf), p. 18); light grids help reading, perpendicular to the main variable ([Wilke ch. 23](https://clauswilke.com/dataviz/balance-data-context.html)); inner grid lines help read values from bars ([Kosslyn et al. 2012](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00230/full)); make grids faint ([Stasko on Tufte](https://faculty.cc.gatech.edu/~stasko/7450/16/Notes/tufte.pdf), slide 93). Agreement: if present, light.
- Ticks: outward, not too many (Cleveland via [UW summary](https://courses.washington.edu/glac595/ARCHIVES/FALL_2009_SCIENTIFIC_WRITING/REPORTS/week_07_Cleveland_Ch1_2_summary.pdf), where a class vote favoured inward ticks; anecdotal); 5–10 major ticks, none on categorical scales ([Few 2005](https://www.perceptualedge.com/articles/Whitepapers/Communicating_Numbers.pdf), p. 17).
- Legends: Cleveland keeps the key outside the data region ([UW summary](https://courses.washington.edu/glac595/ARCHIVES/FALL_2009_SCIENTIFIC_WRITING/REPORTS/week_07_Cleveland_Ch1_2_summary.pdf)); direct labels instead of keys ([Gelman et al. 2002](https://sites.stat.columbia.edu/gelman/research/published/dodhia.pdf); [Few 2005](https://www.perceptualedge.com/articles/Whitepapers/Communicating_Numbers.pdf), p. 17; [Kosslyn et al. 2012](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00230/full); [Tufte via Stasko](https://faculty.cc.gatech.edu/~stasko/7450/16/Notes/tufte.pdf), slide 93; [Muth 2017](https://www.datawrapper.de/blog/better-charts)); everything plotted needs a legend or label ([Munzner rules deck](https://cs.ubc.ca/~tmm/talks/vad/VAD-rules.pdf)) — compatible with direct labels.

**C6. Dense versus simple.**
- Dense: maximize data density "within reason"; low-information designs are suspect; clutter is a design failure, not a property of information ([Stasko on Tufte](https://faculty.cc.gatech.edu/~stasko/7450/16/Notes/tufte.pdf), slides 39, 109).
- Simple: make a figure for busy decision-makers, drop tangential variables, less is usually more ([Wilke ch. 29](https://clauswilke.com/dataviz/telling-a-story.html)); do not cram into one graph what two or more show better ([Gelman & Unwin](https://sites.stat.columbia.edu/gelman/research/published/vis14.pdf), abstract and p. 21); about four perceptual units per panel ([Kosslyn et al. 2012](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00230/full)); more than three mapped variables per panel is hard to read ([Wickham 2010](https://vita.had.co.nz/papers/layered-grammar.pdf), s. 7).
- Reconciliation in the canon itself: small multiples, which are dense across the figure and sparse within each panel (Tufte; [Few 2005](https://www.perceptualedge.com/articles/Whitepapers/Communicating_Numbers.pdf), p. 16; [Gelman et al. 2002](https://sites.stat.columbia.edu/gelman/research/published/dodhia.pdf)).

**C7. Tables versus graphs.**
- Graphs for qualitative comparison, tables for careful quantities (Tukey 1993, quoted in [Gelman & Unwin](https://sites.stat.columbia.edu/gelman/research/published/vis14.pdf), pp. 7–8); graphs are of little use for quantitative detail and graphs with numbers added are often badly laid-out tables ([Ehrenberg 1977](https://worrydream.com/refs/Ehrenberg_1977_-_Rudiments_of_Numeracy.pdf), Rule 6); tables for lookup and precision, graphs for shape, both when needed ([Few 2005](https://www.perceptualedge.com/articles/Whitepapers/Communicating_Numbers.pdf), p. 14); tables for about 20 numbers or fewer ([Joshi on Tufte](https://www.cs.usfca.edu/~apjoshi/cs686-grad-vis/lectures/Graphical_Integrity.pdf)).
- Graphs by default for research results: comparisons are the point, so graphs, even for small data ([Gelman et al. 2002](https://sites.stat.columbia.edu/gelman/research/published/dodhia.pdf), Sections 2.1–2.2); Tukey's table point is "true but basically obsolete" ([Gelman & Unwin](https://sites.stat.columbia.edu/gelman/research/published/vis14.pdf), p. 8); regression results as graphs ([Kastellec & Leoni abstract](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S1537592707072209)).
- Shared criterion: lookup of exact values → table; comparison or pattern → graph.

**C8. Standard forms versus novelty.**
- Statisticians use standard forms that experienced readers absorb quickly, and the authors prefer repeated simple forms; for designers novelty is an end in itself, and an unusual display can win the reader's commitment to think hard about the data (p. 10); their closing view is to present relevant data fairly and effectively and use design to make the graphic more attractive (p. 33) ([Gelman & Unwin](https://sites.stat.columbia.edu/gelman/research/published/vis14.pdf)); keep a consistent visual language but vary chart type between distinct analyses ([Wilke ch. 29](https://clauswilke.com/dataviz/telling-a-story.html)); function first, form next ([Munzner rules deck](https://cs.ubc.ca/~tmm/talks/vad/VAD-rules.pdf)).

**C9. Animation versus small multiples (flag only).** Eyes beat memory: animation is good for choreographed stories and two-state transitions, poor for many changing states ([Munzner rules deck](https://cs.ubc.ca/~tmm/talks/vad/VAD-rules.pdf)); Munzner's nested-model paper cites a lab study (Robertson et al.) finding animation the least effective way to show trends, with small multiples more accurate ([Munzner 2009](https://www.cs.ubc.ca/labs/imager/tr/2009/NestedModel/NestedModel.pdf), Section 4.6); Wilke allows 3-D only with interactive rotation, VR/AR, slow animation or genuinely 3-D objects ([ch. 26](https://clauswilke.com/dataviz/no-3d.html)).

### Inferences

- A skill should encode conditional rules, not absolutes: "zero baseline" applies to length and area marks; "remove ink" stops where reading needs context; "no pies" becomes "pie only for 2–3 parts of one whole with simple fractions and no precise comparison"; "graph instead of table" depends on whether the reader compares or looks up.
- Banking to 45° should be a soft warning at most (record the aspect ratio and why), because the canonical target is contested by later method work.
- Where the canon splits on taste (frames, tick direction, grids), the skill should pick one house default and apply it consistently, since consistency is itself a canonical rule (Wilke ch. 29; Gelman & Unwin on conventions).

### Gaps

- The experimental literature behind C1, C2, C4 and C9 was not examined here (another researcher's scope). Talbot et al. 2012 on slope ratios was seen only as a search snippet. Cleveland's own statement on including zero was not verified.

## Q3. Which process frameworks exist, and what checks or gates sit between their steps?

### Takeaway

The frameworks share one spine: purpose and question → data and abstraction → encoding → refinement and explanation → validation. Where they differ is in placing gates. Five gates recur, and all of them can be turned into written records an agent must produce:
1. A written question, comparison list or one-sentence point exists before anything is drawn.
2. A data-support check sends the work back to the question when the data do not back it.
3. Two or three alternatives are considered before committing to one.
4. A written statement of what the reader should see is checked against the rendered chart.
5. A review names the failure (which step broke), so that step is redone.

No framework gives numeric pass marks for its gates. They are yes/no judgements, which is why the skill should make the agent write each one down.

### Cited Findings

**F1. Munzner's nested model (2009) [PRIMARY].** Steps: domain problem → abstraction into tasks and data types → visual encoding and interaction → algorithm ([Munzner 2009](https://www.cs.ubc.ca/labs/imager/tr/2009/NestedModel/NestedModel.pdf), Section 2). Gates:
- Each level's output is the next level's input, so an upstream error cascades and cannot be fixed downstream (Section 2).
- Each level is validated at its own level. Checking at the wrong level is a "mismatch" error (Section 3.7).
- For encoding, the immediate check is justification against known perceptual principles plus heuristic or expert review. A later check discusses the result images, and is strongest when it states outright what the reader should see (Section 3).
- Work is iterative, and cheap prototypes bring the later checks forward (Section 3.2).

**F2. Brehmer & Munzner's task typology (2013) [PRIMARY].** Steps: why → how → what ([Brehmer & Munzner](https://www.cs.ubc.ca/labs/imager/tr/2013/MultiLevelTaskTypology/brehmer_infovis13.pdf), Section 3). Gates:
- "Why" (present vs discover, then identify / compare / summarize) is settled before "how".
- Each task states its inputs and outputs so tasks chain (Section 3.3).
- "Record" keeps provenance (Section 3.2).

**F3. Sedlmair, Meyer & Munzner's design-study methodology (2012) [PRIMARY].** Steps: 9 stages in 3 phases: learn, winnow, cast; discover, design, implement, deploy; reflect, write ([Sedlmair et al.](https://www.cs.ubc.ca/labs/imager/tr/2012/dsm/dsm.pdf), Fig. 2). The design gate (Section 4.2.2):
- requirements → a broad "consideration space" → a "proposal space" filtered by design principles → cheap mock-ups shown to users → selection
- the aim is a satisfying answer, not an optimal one

The pitfalls work as checks: PF-1 premature jumping, PF-19 neglected abstraction, PF-20 too few solutions considered, PF-21 favourite technique, PF-22 slow prototyping, PF-26 expert praise as the only validation.

**F4. Five Design-Sheets (Roberts et al.) [AUTHOR-SUMMARY].** Steps ([FdS overview](https://fds-design.github.io/assets/The-Five-Design-Sheet-Methodology.pdf)):
- Sheet 1: ideas → filter → categorize → combine and refine → question
- Sheets 2–4: three alternatives, each with layout, focus, information, operations, discussion
- Sheet 5: one realization, with detail added

Gates: filtering and questioning on sheet 1; a discussion with the client before the realization; a meeting to refine after implementation.

**F5. Few's six stages (2005 white paper, based on *Show Me the Numbers*) [AUTHOR-SUMMARY].** Few frames the process as "a sequential series of decisions, one at a time" ([Few 2005](https://www.perceptualedge.com/articles/Whitepapers/Communicating_Numbers.pdf), p. 3):
1. message and the data needed
2. table, graph or both
3. how to encode the values
4. where to put each variable
5. design of the remaining objects
6. whether and how to feature particular data

Gate: stages 3–6 run only if a graph is needed. Each stage ends in a named decision, with rules given on pp. 4–19 (see source 13).

**F6. Gelman, Pasarica & Dodhia's three steps (2002) [PRIMARY].** Steps: identify the key comparisons → show them on small individual plots with comparison lines → control the graphics so that small legible plots can sit side by side ([Gelman et al. 2002](https://sites.stat.columbia.edu/gelman/research/published/dodhia.pdf), Section 4.2). Gate: the comparison list comes first.

**F7. Muth's three steps (2017) [PRIMARY].** Steps: define the point (headline written as a hypothesis) → emphasize it (chart type, data research, comparison data, highlight, annotate) → explain (title, description, labels, source) ([Muth](https://www.datawrapper.de/blog/better-charts)). Gates:
- If the data do not support the hypothesis, go back to step 1.
- The order is fixed because changing an earlier step forces later changes.

**F8. Knaflic and Storytelling with Data [SECONDARY / AUTHOR-SUMMARY].** Steps: six lessons in order: context and audience → graph type → remove clutter → focus attention → design → story ([Wiley](https://www.wiley.com/en-us/Storytelling+with+Data%3A+A+Data+Visualization+Guide+for+Business+Professionals-p-9781119002253)). Gates:
- The Big Idea (point of view + stakes, as a complete sentence) and the shorter "3-minute story" come before building ([Big Idea post](https://www.storytellingwithdata.com/blog/2014/02/whats-big-idea)).
- Explanation starts only once there is a specific insight and a specific audience, and the step is editorial ([Ricks 2021](https://www.storytellingwithdata.com/blog/2021/8/16/exploring-data-is-different-than-explaining-data)).

**F9. Fung's Trifecta Checkup [SECONDARY].** Steps: Q → D → V, judged in turn ([course page](https://jonpage.github.io/r-course/trifecta.html)). Gate: a failing chart is labelled by its failing corners (type V, type QD, and so on), which names the step to redo.

**F10. Schwabish [AUTHOR-SUMMARY].** Build order: start with grey, then add colour, labels and emphasis on purpose ([2024 post](https://jschwabish.substack.com/p/five-guidelines-for-better-data-visualizations)). Gate: every non-grey colour has a reason.

**F11. Review rubrics.** These sources supply final-gate rubrics rather than a sequence of steps:
- Wilke: ugly / bad / wrong ([ch. 1](https://clauswilke.com/dataviz/introduction.html)). At story level: one point per figure, build up from simple to complex, raw before derived, consistent visual language, figure budgets ([ch. 29](https://clauswilke.com/dataviz/telling-a-story.html)).
- Healy: bad taste / bad data / bad perception ([ch. 1](https://socviz.co/01-look-at-data.html)).
- Cairo: five qualities plus review questions ([Cornell notes](https://info3312.infosci.cornell.edu/notes/great-viz.html)).
- Kosslyn: 8 principles. In Study 1, coders checked 140 slideshows against 137 rules derived from them, which shows such a checklist can be applied mechanically ([Kosslyn et al. 2012](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00230/full)).
- Ehrenberg: weak criterion, i.e. patterns and exceptions obvious at a glance once a short verbal summary has been given ([Ehrenberg 1977](https://worrydream.com/refs/Ehrenberg_1977_-_Rudiments_of_Numeracy.pdf), Section 1).
- Frees: a communication model with two checks, whether the reader's reading matches what the sender meant and whether the data support it ([Frees ch. 21](https://users.ssc.wisc.edu/~ewfrees/ActuarialRegression2009/C21Design.html)) [SECONDARY overview].

**F12. Exploratory loops.**
- Tukey: describe, then look one layer deeper with residuals, and re-express when that simplifies the description ([EDA preface](https://rewberl.github.io/nr592/resources/tukey1977preface.pdf), pp. v–vi).
- Wickham: a perverse default of 30 bins forces a bin-width choice; show several candidate histograms and aspect ratios; the "grammar checker" serves as an automatic gate ([Wickham 2010](https://vita.had.co.nz/papers/layered-grammar.pdf), s. 6.1, s. 7).
- Cleveland: graphing is "iterative, experimental" ([UW summary](https://courses.washington.edu/glac595/ARCHIVES/FALL_2009_SCIENTIFIC_WRITING/REPORTS/week_07_Cleveland_Ch1_2_summary.pdf)).
- Tufte: a randomization check for claimed patterns ([sparkline essay](https://www.edwardtufte.com/notebook/sparkline-theory-and-practice-edward-tufte/)).

### Inferences

- The frameworks line up with each other. Trifecta Q ≈ Munzner's domain level ≈ Brehmer–Munzner's "why" ≈ Few's stage 1 ≈ Muth's step 1. D ≈ abstraction ≈ Few's stage 1 data. V ≈ encoding, remaining objects, featuring and explanation (Few 3–6; Muth 2–3; Knaflic lessons 2–6). One merged sequence therefore loses little (see the Synthesis).
- For an agent, gates should be artefacts, not feelings: a question, a comparison list, a variable table, a mapping table with rejected alternatives, a "reader should see" sentence, a review record. A gate passes when the artefact exists and the check against the render passes.
- Backtracking rule from the cascade (Munzner), the failure labels (Trifecta) and the explicit return (Muth): when the review fails, restart at the earliest broken step, not at the styling.
- Satisficing (Sedlmair) argues for a stop rule: once a candidate passes every gate, stop polishing.

### Gaps

- The Roberts et al. TVCG paper, Knaflic's book chapters (including storyboarding), Schwabish's book process, Cairo's own workflow chapters, and Fung's original page were not read. Their gates are taken from summaries, blog posts or course notes.

## Q4. Exploratory versus explanatory: what suits an analysis workflow, and how do the books separate the two?

### Takeaway

The canon separates the modes by audience and purpose, not by chart type.
- Exploration means many quick graphs for one viewer. A graph is judged by whether it checks the data or shows something unexpected.
- Explanation means a few careful graphs for many readers. A graph is judged by whether one point gets across.
- Moving from one to the other is partly editing (prune, highlight, label, state the point) and partly evidence: the pattern must survive checks first.
- Integrity rules apply in both modes, because the first person a chart can fool is the one who made it.

### Cited Findings

- Gelman & Unwin ([preprint](https://sites.stat.columbia.edu/gelman/research/published/vis14.pdf)):
  - Exploratory graphics are thousands of graphs viewed by one person; presentation graphics are a few graphs viewed by thousands. The first consumer of any graph is its maker, so presentation skills help in exploration too (p. 4).
  - We discover through deviations from expectations and communicate through convincing patterns (p. 9).
  - The six goals split into discovery and communication (pp. 8–9).
- Tukey ([EDA preface](https://rewberl.github.io/nr592/resources/tukey1977preface.pdf)):
  - EDA is about appearance, not confirmation (p. v).
  - Exploratory pictures should force their message, and their greatest value is showing what we did not expect (p. vi).
  - Exploration and confirmation run side by side (p. vii).
  - Tukey 1993, via Gelman & Unwin (pp. 7–8): graphics should report careful analysis rather than replace it, and exploration makes interim use of them.
- Brehmer & Munzner: "present" and "discover" are distinct why-goals, and derived data and recorded states produced during analysis are first-class outputs ([paper](https://www.cs.ubc.ca/labs/imager/tr/2013/MultiLevelTaskTypology/brehmer_infovis13.pdf), Sections 3.1–3.2).
- Storytelling with Data:
  - Exploratory output mixes insight with irrelevant detail, so explaining is editorial; the chart type and data can stay while emphasis, words and the call to action change ([Ricks 2021](https://www.storytellingwithdata.com/blog/2021/8/16/exploring-data-is-different-than-explaining-data)).
  - The Big Idea is written before building ([Knaflic 2014](https://www.storytellingwithdata.com/blog/2014/02/whats-big-idea)).
- Healy: the main audience is often yourself; Anscombe's quartet shows why summaries need plots; good looks do not stop you fooling yourself ([ch. 1](https://socviz.co/01-look-at-data.html)).
- Wickham: the 30-bin default exists to force experimenting with bin width; show several candidate plots and aspect ratios ([Wickham 2010](https://vita.had.co.nz/papers/layered-grammar.pdf), s. 6.1, s. 7).
- Ehrenberg: graphs show qualitative features and are useful at the start or end of an analysis, not for quantitative detail ([Ehrenberg 1977](https://worrydream.com/refs/Ehrenberg_1977_-_Rudiments_of_Numeracy.pdf), Rule 6).
- Gelman, Pasarica & Dodhia: their published graphs are deliberately very simple, while serious exploratory analysis benefits from colour, linked (trellis) plots and dynamic displays; graphs cost more effort up front than tables ([Gelman et al. 2002](https://sites.stat.columbia.edu/gelman/research/published/dodhia.pdf), Section 4).
- Wilke: in a report, build up from simple to complex and go from close-to-raw data to derived quantities ([ch. 29](https://clauswilke.com/dataviz/telling-a-story.html)).
- Tufte: compare a real series with randomized versions before trusting a pattern ([sparkline essay](https://www.edwardtufte.com/notebook/sparkline-theory-and-practice-edward-tufte/)).
- Munzner: state what the reader should see in a result image and check it ([Munzner 2009](https://www.cs.ubc.ca/labs/imager/tr/2009/NestedModel/NestedModel.pdf), Section 3).

### Inferences

- One pipeline, two modes, one promotion gate. The skill should tag each chart exploratory or explanatory and apply a different gate list:
  - **Exploratory charts** must pass integrity (correct axes, units and scales; no distortion) and coverage: a raw-data view before summaries; distribution and outlier views; a residual view after any fit; re-expression of skewed data; overplotting handled; at least two bin widths or scales tried. Each chart records what was expected and whether anything unexpected appeared. Styling can stay at library defaults, apart from the deliberately perverse ones such as the 30-bin histogram.
  - **Promotion gate** (exploratory finding → explanatory chart):
    - The finding is one sentence with a point of view.
    - It survives a check: one layer deeper, a second scale or bin width, and a shuffled or null comparison when a pattern is claimed.
    - The provenance (data, transforms, exploratory chart) is recorded.
    - The chart is pruned to the comparison that supports the sentence.
  - **Explanatory charts** then run the full merged process below.
- The exploratory chart and its explanatory successor often share a chart type (Ricks). The skill should edit the exploratory chart, not redraw from scratch.

### Gaps

- No source gives a number for how many exploratory views are enough. The skill will need its own coverage list (above) rather than a count.

## Synthesis

### S1. Rules that recur across the canon

Count = sources among the 27 above (read this session, at the read-status shown in Q1) that state the rule or a direct instance of it. Sources read only through someone else's summary count once, under the original author.

| # | Rule, phrased as a check | Supporting sources | Count |
|---|---|---|---|
| R1 | A written question and list of comparisons exists before drawing | Few (stage 1), Muth, Gelman et al. 2002, Trifecta, Munzner 2009, Brehmer & Munzner, Sedlmair et al., Knaflic, Cairo (functional), Wilke ch. 29, Kosslyn (Relevance), Gelman & Unwin (goals), Munzner VAD (function first) | 13 |
| R2 | The key quantity sits on position along a common scale, or on length from zero; area, angle, volume and colour are not used for values that must be compared | Mackinlay, Munzner VAD, Cleveland (via others), Healy, Few, Wilke, Kosslyn, Bertin (via Roth), Wickham | 9 |
| R3 | Each channel matches its data type (ordered channels for ordered data; hue, shape or region for categories; lines only across an ordered or continuous x) | Mackinlay, Munzner VAD, Bertin (via Roth), Few, Kosslyn, Healy | 6 |
| R4 | The most important variable gets the best channel; the items to compare most sit next to each other | Mackinlay (Importance Ordering), Few, Gelman et al. 2002 (Munzner's channel ranking implies it) | 3 |
| R5 | Bars and filled areas start at zero (log-scale ratio bars at 1); a narrowed range is used only for points and lines, and visibly so | Wilke, Few, Healy, Tufte, Gelman et al. 2002, Cairo | 6 |
| R6 | Visual size is proportional to the data (lie factor near 1; area, not width, carries the value; no extra visual dimensions) | Tufte, Wilke, Healy, Few, Kosslyn, Munzner VAD, Cairo | 7 |
| R7 | Non-data ink and default clutter are removed, stopping where reading needs context | Tufte, Cleveland, Few, Wilke (qualified), Schwabish, Knaflic, Gelman et al. 2002, Kosslyn, Healy (qualified) | 9 |
| R8 | What reading needs stays: title, axis titles with units, labels, reference lines, explanations, source | Tufte, Few, Munzner VAD, Muth, Wilke, Healy, Schwabish, Ehrenberg, Gelman & Unwin | 9 |
| R9 | Series and points are labelled directly rather than through a legend | Tufte, Few, Gelman et al. 2002, Kosslyn, Muth | 5 |
| R10 | Categories are ordered by a data value or a natural order, never by alphabet or ID | Wickham, Gelman et al. 2002, Ehrenberg, Few | 4 |
| R11 | Crowded displays are split into small multiples with consistent scales, not more series, 3-D or animation | Tufte, Few, Gelman et al. 2002, Gelman & Unwin, Wickham, Wilke, Munzner VAD, Schwabish (Kosslyn's ~4-unit limit points the same way) | 8 |
| R12 | No 3-D for non-spatial data | Munzner VAD, Wilke, Healy, Few, Tufte | 5 |
| R13 | Only what matters is emphasized; the rest recedes (grey first, colour on purpose) | Few, Knaflic (with Ricks), Muth, Schwabish, Kosslyn (Salience), Cleveland | 6 |
| R14 | The point is stated in words on or beside the chart (title as claim, annotations, verbal summary) | Muth, Schwabish, Knaflic (with Ricks), Tufte, Ehrenberg, Gelman & Unwin, Wilke | 7 |
| R15 | Alternatives are compared and the design iterated before committing | Cleveland, Sedlmair et al., Five Design-Sheets, Wickham, Tukey, Munzner 2009 | 6 |
| R16 | Raw data are plotted before, or alongside, summaries and models | Healy, Tukey, Gelman & Unwin, Wickham, Wilke | 5 |
| R17 | Tables for lookup and exact values; graphs for patterns and comparisons | Few, Ehrenberg, Tukey (1993), Tufte, Gelman et al. 2002, Kastellec & Leoni | 6 |
| R18 | Compared items sit side by side on a common scale, with the reference they are judged against drawn (0, 1, target, average, y = x, earlier period) | Gelman et al. 2002, Ehrenberg, Few, Muth, Wilke, Munzner VAD (eyes beat memory), Tufte | 7 |
| R19 | One visual language across panels and figures (same mapping means the same thing; shared scales; change only when meaningful) | Wilke ch. 29, Kosslyn (Informative Change), Few, Wickham, Tufte (one aspect ratio across a set), Munzner VAD (repetition, alignment) | 6 |
| R20 | Displayed numbers are rounded (about 2 effective digits) and plainly formatted | Ehrenberg, Munzner VAD, Tufte (essay comments) | 3 |
| R21 | Conventions are kept: time and predictors on x, outcome on y | Few, Gelman et al. 2002, Gelman & Unwin (Kosslyn's Compatibility points the same way) | 3 |
| R22 | The chart works without colour (redundant encoding; greyscale test) | Munzner (2017 list), Few, Wickham | 3 |
| R23 | The aspect ratio is chosen on purpose and recorded | Cleveland (via Talbot, Wickham), Tufte (essay), Gelman et al. 2002, Healy, Talbot et al. 2011, Wickham | 6 |

Reading the counts: R1, R2, R7, R8 and R11 are the near-universal core. R4, R20, R21 and R22 rest on few sources but are cheap to check and uncontested.

### S2. Where the canon disagrees, and a default for the skill

Details and citations are in Q2. The "default" column is my proposal for the skill, not a canonical rule.

| Topic | Positions | Proposed skill default |
|---|---|---|
| How much ink to strip (C1) | Tufte: maximize data-ink. Wilke and Healy: "within reason"; context and redundancy help. Gelman & Unwin: attraction is a legitimate goal for some audiences | Strip non-data ink; keep labels, light grid, reference lines and annotations; decoration only if it encodes data |
| Pies (C2) | Few, Healy, Wickham, Kosslyn, Mackinlay, Munzner against; Wilke: fine for simple fractions and very small data | Bars by default; a pie only for one whole with very few parts, simple fractions and no precise comparison (the canon gives no number; "2–3 parts" is my inference) |
| Stacked bars (C2) | Few: only when whole and parts both matter. Wilke: only with two segments. Healy: only the bottom series reads well | Side-by-side bars or facets; stacked only for two segments or when the total is the point |
| Zero baseline (C3) | Agreed for bars and areas; split for points and lines | Rule by mark type; a narrowed range must be obvious in the tick labels or marked |
| Banking to 45° (C4) | Cleveland and Tufte for; Heer & Agrawala and Talbot et al. revise the method | Soft check: record the ratio, warn on extreme ratios, and for slope claims compare two ratios |
| Frames, ticks, grids (C5) | Cleveland: framed box, outward ticks. Wilke: open panel, light grid. Few: grid mostly vestigial | One house style applied everywhere: open panel, light or no grid perpendicular to the main comparison, few ticks |
| Legends (C5) | Direct labels (most); key outside the data region (Cleveland) | Direct labels; a legend only when direct labels collide, placed outside the data and ordered like the data |
| Density (C6) | Tufte: dense. Wilke, Kosslyn, Wickham, Gelman & Unwin: simple panels | Dense figure, simple panels: small multiples |
| Tables vs graphs (C7) | Tukey 1993 and Ehrenberg lean to tables for numbers; Gelman et al. and Kastellec & Leoni lean to graphs | Decide by reader task: lookup → table, comparison → graph, both when needed |
| Standard vs novel forms (C8) | Statisticians: standard forms. Designers: novelty | Standard form by default; a novel form needs a stated reason and stronger annotation |
| Animation (C9) | Munzner: eyes beat memory | Static small multiples; animation only for a two-state transition or guided story |

### S3. Merged step-by-step process, with the check each step ends on

Built from F1–F12 and the rules above. **E** = also required for exploratory charts; steps without **E** apply to explanatory charts. Every "Done when" is a record the agent writes, or a test on the spec or the render.

0. **Mode and audience** (Gelman & Unwin; Brehmer & Munzner). **E.** Done when the chart is tagged exploratory or explanatory, with the audience named and the goal recorded (discover, or present with identify / compare / summarize).
1. **Question and comparisons (Q)** (Few stage 1; Trifecta Q; Gelman et al. step 1; Munzner domain level; Muth step 1; Knaflic Big Idea). **E** for the question. Done when the question and the list of comparisons exist. Explanatory charts also need a one-sentence point with a point of view: the Big Idea or headline hypothesis.
2. **Data and abstraction (D)** (Few stage 1; Trifecta D; Munzner abstraction level; Cairo; Tufte; Tukey; Healy). **E.** Done when:
   - each variable has a type (nominal, ordinal or quantitative), a unit and any transform: rate vs count, deflated money, log for ratios or skew
   - a raw-data or distribution view has been looked at
   - the data-support check passes, or the point has been revised and step 1 redone (Muth's return)
3. **Table, graph or both** (Few stage 2; Ehrenberg; Tukey 1993; Gelman et al. 2002). Done when the choice follows the reader task: lookup or exact values → table, which then applies Ehrenberg's six rules; patterns or comparisons → graph; both when both are needed.
4. **Encoding** (Few stage 3; Mackinlay; Munzner VAD; Bertin; Sedlmair et al.; Five Design-Sheets). **E** in quick form. Done when:
   - a mapping table exists (variable → channel → reason): the key comparison on position along a common scale or on length from zero; channel types match data types; the most important variable on the best channel
   - for explanatory charts, 2–3 cheap candidate renders were compared and the rejected ones logged with a one-line reason
5. **Layout** (Few stage 4; Gelman et al. steps 2–3; Wickham; Kosslyn; Schwabish). **E.** Done when:
   - each panel has at most 3 mapped variables and about 4 series or groups; otherwise it is faceted (shared scales where panels are compared) or reduced to highlight-plus-grey
   - time or the predictor is on x; long labels use horizontal bars; categories are ordered by value; compared items are adjacent and aligned
6. **Scales and integrity** (Tufte; Wilke; Few; Healy; Gelman et al. 2002; Cleveland; Talbot et al.). **E.** Done when:
   - bars and areas start at 0 (log ratios at 1), and any narrowed range on point or line charts is visible
   - the lie factor is 0.95–1.05 for any length, area or volume encoding
   - there is no 3-D, and no polar layout without a recorded reason
   - transforms are labelled; money is deflated or the reason for nominal values is given
   - the aspect ratio is chosen and recorded (square only when both axes share a scale); no data sit on axis lines
7. **Economy: the remaining objects** (Few stage 5; Tufte; Schwabish; Wilke ch. 23; Cleveland). Done when:
   - a grey-first render exists, and every non-data element is justified or removed
   - the grid is light or absent; there is no frame around the whole figure
   - quantitative axes have 5–10 ticks and categorical axes none
   - numbers show about 2 effective digits, without scientific notation unless the audience expects it
8. **Labels and explanation** (Muth step 3; Munzner labelling; Tufte; Few; Ehrenberg). Done when:
   - the title is a claim (explanatory) or a description (exploratory, where a minimal title is fine)
   - the subtitle or description gives the measure, unit, scope and period; axes are titled with units
   - labels sit directly by what they name; a legend, if needed, is outside the data and in data order
   - reference lines (0, 1, target, average, y = x) are drawn wherever a comparison needs them
   - annotations answer "why", and a source note exists
9. **Emphasis** (Few stage 6; Muth step 2; Knaflic; Schwabish; Kosslyn Salience). Done when only the element named in the title is emphasized, everything else is context grey, and the emphasis survives a greyscale render.
10. **Review gate** (Munzner 2009; Ehrenberg; Trifecta; Wilke; Healy; Wickham; Kosslyn; Tukey; Tufte; Sedlmair et al.). Done when all of these pass:
    - (a) The written "what the reader should see" sentence matches the render, and a 1–3 sentence summary makes the pattern and its exceptions obvious at a glance (Ehrenberg's weak criterion).
    - (b) Trifecta: the visual answers the question exactly and shows what the data say, no more. On failure, record the type and return to the step it names: Q → step 1, D → step 2, V → steps 4–9.
    - (c) Triage: Wilke's ugly / bad / wrong, blocking on bad or wrong; Healy's taste / data / perception.
    - (d) Rule checks: Wickham's grammar checker (panel load, overplotting, alphabetical order, polar); Kosslyn's 8 principles; the greyscale test; labels legible and not overlapping at the target size.
    - (e) **E:** the chart records whether it showed anything unexpected; any claimed pattern survives a second bin width or scale and vanishes in shuffled or null versions.
    - (f) Stop rule: once (a)–(e) pass, stop polishing (Sedlmair's satisficing).
11. **Sequence across a report** (Wilke ch. 29; Gelman & Unwin; Brehmer & Munzner "record"). Done when:
    - each figure has one point
    - figures run from raw to derived, and complex figures are built up from simpler ones
    - one visual language holds across figures (same colour, same meaning; shared scales), with the chart type changing only between distinct analyses
    - the figure count fits the medium: about 1 for a blog post, 3–6 per paper or story line
    - title, caption and body text make the same claim; each explanatory figure cites the exploratory record it came from

**Promotion gate between modes** (from Q4). An exploratory chart becomes explanatory only after:
- step 1's one-sentence point is written
- step 10(e) has passed
- the provenance is recorded
- the chart has been pruned to the comparison that supports the point

Then steps 3–11 run on it in full.

## Not read

These sources were not accessed, were read only through someone else's summary, or were read only in part. Claims that rest on them are tagged in Q1.

**Books not read; covered through summaries, articles or slides**
- **Tufte**, *VDQI*, *Envisioning Information*, *Visual Explanations*: read through Stasko's and Joshi's lecture notes and Healy ch. 1. *Beautiful Evidence*: only the sparkline essay (the excerpt of pp. 46–63). Range frames and dot-dash plots are unverified. The 0.95–1.05 lie-factor band comes from Joshi's lecture, not from Tufte's page.
- **Bertin**, *Semiology of Graphics*: read through Roth (2015) and Mackinlay's Fig. 8. The "length" (number of steps) of each variable is unverified.
- **Cleveland**, *The Elements of Graphing Data*: read through the UW seminar summary of chapters 1–2, the Lyons handout, and citations in Mackinlay, Healy, Wickham, Gelman et al. and Talbot et al. *Visualizing Data* (1993): only through Wickham and Talbot. His scale rules (zero, logs, breaks) are unverified.
- **Wilkinson**, *The Grammar of Graphics*: only through Wickham (2010).
- **Munzner**, *Visualization Analysis and Design*: the book text was not read; covered through her ch. 5 and ch. 6 slide decks and a 2017 course deck.
- **Ware**, *Information Visualization*: publisher page and Healy's mention only. The guidelines themselves were not read. The publisher says "more than 160"; a figure of 168 appeared only in a search snippet (an O'Reilly page that returned 403).
- **Kosslyn**, *Graph Design for the Eye and Mind*: read through Kosslyn et al. (2012). The book's grouping of the principles is unverified.
- **Few**, *Show Me the Numbers*: read through his 2005 white paper and 2004 article.
- **Knaflic**, *Storytelling with Data*: Wiley description, the Big Idea post and Ricks' post. The "3-minute story" and storyboarding posts appeared only in search snippets.
- **Schwabish**, *Better Data Visualizations*: his 2024 Substack post only. The table of contents appeared only in a search snippet. His 2014 JEP article: abstract only (full text returned 403).
- **Cairo**, *The Truthful Art* and his other books: Cornell course notes only.

**Read only in part, or abstract only**
- **Fung**, Trifecta Checkup: the original Junk Charts page now redirects to a hosting company, and the web archive could not be fetched. Read through a course page only; the "eight types" appeared only in a snippet.
- **Kastellec & Leoni** (2007): abstract and reference list only (the author PDF returned 403).
- **Roberts, Headleand & Ritsos**, Five Design-Sheets, TVCG 2016: not read (the file was over the fetch size limit); the authors' one-page overview was read.
- **Talbot, Gerth & Hanrahan** (2011): abstract and introduction only. **Talbot et al. 2012** on slope ratios: search snippet only (the Tableau research page returned 403).
- **Healy**: only ch. 1 (2nd ed.). **Wilke**: only ch. 1, 10, 23, 26, 29 and the proportional-ink chapter. **Tukey**, *EDA*: only the preface. **Tukey (1993)**: only as quoted by Gelman & Unwin.
- **Gelman & Unwin**: the 2012 preprint only, not the published JCGS version or the discussants' comments.
- **Frees** ch. 21 (actuarial regression text): read as a secondary overview and used only for its two communication checks.

**Studies cited only through other authors** (also out of scope here):
- Cleveland & McGill (1984)
- Heer & Bostock (2010)
- Bateman et al. (2010)
- Borkin et al. (2013)
- Anderson et al. (2011)
- Heer & Agrawala (2006)
- Robertson et al. (2008)
- Stone, "Get it right in black and white" (2010)

**Pages that failed**
- a TUGboat article page (403)
- a Vienna university lecture PDF (over the fetch size limit)
