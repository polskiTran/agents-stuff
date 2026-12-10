# Chart design: decide the claim, then judge the render

The guidance that holds up across perception research, the canon, newsroom and government style guides, colour science and the uncertainty literature is a process, not a list of tips. **Write down the claim and the one comparison the reader must make. Encode that comparison as position on a common, aligned scale and make it the most salient thing on the chart. Say it in a title the chart visibly supports, with the measure, unit, period and source. Then judge the rendered image, not the code or the intent.** Excellent real charts are mostly ordinary forms (at least 21 of 25 exemplars) made excellent by choosing the measure, baseline and reference line for the question, drawing uncertainty and labelling at the marks. For a coding agent the evidence splits checking three ways. **Code can verify anything with ground truth in the data, the spec or the pixels**: a rendering linter built for this report caught all 11 defects it was built for, flagged 1 of 10 clean charts, and found clipping or collisions in 9 of 10 carefully designed first drafts. **A fresh model that sees only the image catches what code cannot**: it flagged 15 of 15 planted defects, including a title that contradicted its own data, although the literature shows that open-ended "find the problems" prompts over-report. **Nothing reliably judges aesthetic excellence or whether a range is fair in context.** The sharpest result comes from the experiments: a frontier agent with no skill already meets most textbook standards (right form on 10 of 10 tasks, honest scales on 10 of 10), a dashboard-oriented chart skill changed styling more than substance, and what still went wrong was meaning. Numbers sat on an unstated basis in 11 of 20 charts, the period or source was missing in 16 of 20, and 4 titles overclaimed their own caveat. The skill should therefore be a contract, render and check loop: a written chart contract before any code; defaults that remove the computable failures (the default palettes of matplotlib, seaborn and ggplot2 fail colour-vision checks from 3 series); a code battery; a contract check that compares the title's numbers with the plotted values and the claim with its interval; and a cold read that ends in ship, fix first or redo.

Research notes for the next skill in the data-skills pack. The working name used here, `data-charts`, is a proposal.

Compiled 2026-12-08. Seven readers each covered one area and read the sources themselves:

| Part | Area | Sources |
|---|---|---|
| 1 | Perception and chart form | 27 |
| 2 | Canonical theory and process frameworks | 27 |
| 3 | Practitioner style guides and chart choosers | 20 guides that set rules, 6 standalone choosers |
| 4 | Colour and accessibility | 41 |
| 5 | Titles, annotation, uncertainty and deceptive design | 37 |
| 6 | Exemplars, redesigns and failures | 49 worked cases (25 exemplars, 14 redesigns, 10 failures) |
| 7 | Automated design, linting, LLM chart generation, model critique and existing agent skills | 49 |
| 8 | Four experiments run for this report on 2026-12-07 and 08 | 25 controlled charts, 20 agent charts, 17 palettes, 15 colour maps |

**How to use these notes.** Every claim in Parts 1 to 7 names its source, usually with a section, table or figure. Everything is paraphrased, and numbers are the source's own. When a reader marked a point as their own inference, it is labelled as one here. Some canonical works were read through course notes or author summaries rather than the books; each entry's "What was read" line says so, and each part ends with a "Not read" list. Part 8 reports the experiments; their scripts, charts and raw results are in [`research_notes/Chart design guidelines and exemplars/experiments/`][expdir].

The synthesis below is my reading across the parts. It is not a claim from any one source.

---

## 1. The one rule that unifies all seven areas

**Write the claim and the one comparison it rests on before drawing. Build so that comparison is the most salient thing on the chart. Then judge the rendered image the way a reader who does not know the claim would see it.**

Each area arrives at this rule on its own:

- **Perception.** A chart offers far more comparisons than the reader will make: 12 bars hold 66 pairwise comparisons ([Franconeri et al. 2021](https://data.europa.eu/sites/default/files/course/1.1_ScienceOfVisualDataCommunication.FranconeriEtAl2021.pdf)). Arrangement decides which comparison readers make, and experts' intuitions about which arrangement favours which comparison were often wrong ([Xiong et al. 2022](https://arxiv.org/pdf/2108.06370)). Position on a common, aligned scale is the most accurate channel, but only for the comparison it is aimed at: separating two bars adds about 0.8 percentage points of error, and judging two segments inside one stack costs 7.38 points ([Talbot, Setlur & Anand 2014](https://datavis.cs.columbia.edu/files/papers/talbot%20-%204%20experiments.pdf)). So the comparison must be chosen first; 10 of 27 perception sources tie the form to a declared task.
- **Canon.** The most widely shared rule in the canon is to start from a written question and the comparisons the chart must support (13 of 27 sources). Munzner's nested model and Kaiser Fung's Trifecta checkup both judge each later choice against that first statement and send the designer back to the earliest broken level ([Munzner 2009](https://www.cs.ubc.ca/labs/imager/tr/2009/NestedModel/NestedModel.pdf); [Trifecta](https://jonpage.github.io/r-course/trifecta.html)).
- **Style guides.** The ONS tells authors that when the trend named in the title is not the most prominent trend on the chart, they should change the data or the chart type ([ONS, chart text](https://service-manual.ons.gov.uk/data-visualisation/guidance/chart-text)). Seven of 20 guides want the title to state the finding.
- **Text and uncertainty.** Nine of 37 sources require the title to match the chart's most salient feature. Titles steer memory: across misaligned charts, recalled messages matched the title 133 times and the visual 68 times out of 398 ([Kong et al. 2019](https://mail.zcliu.cs.umd.edu/vistitles/degree-of-misalignment-CHI19.pdf)), while readers given neutral captions followed whatever the chart made prominent ([Kim et al. 2021](https://par.nsf.gov/servlets/purl/10292826)). Designers cannot judge salience from their own intent, because knowing the story makes it look obvious ([Xiong et al., curse of knowledge](https://par.nsf.gov/servlets/purl/10196688)).
- **Exemplars.** Excellence came from choosing the measure, scale or baseline for the question (8 of 25 exemplars, 6 of 14 redesigns), not from unusual forms: at least 21 of 25 exemplars use common chart types.
- **Agents.** Render-and-look loops improve charts when there is a target to compare against, such as a reference chart or a detailed instruction ([MatPlotAgent](https://arxiv.org/html/2402.11453); [ChartMimic](https://arxiv.org/html/2406.09961)). In open-ended analysis the only target is the one the agent writes down. Layout defects cannot be judged from code, and a model looking at the image misses many of them unless code supplies the facts ([VisEval](https://arxiv.org/html/2407.00981)).
- **Experiments.** Nine of 10 first drafts, written by an agent that knew every rule, had defects visible only in the render. Out of sample, the agents' remaining failures were about meaning: the plotted quantity was not the claimed one, numbers had no stated basis, and emphasis fell on items the title did not name ([experiments][exp]).

For an agent this becomes three gates. **No chart code before a written chart contract. No chart judged from its code: it is rendered at its final size and measured. No chart ships before a reader who sees only the image agrees with the contract, ending in a verdict of ship, fix first or redo.**

## 2. Standards that recur across areas

Each cell gives how many sources in that part assert the standard, from the part's own synthesis, with a short label where a part splits it into several rules. A dash means the part did not address it. The exemplar column counts exemplars and redesigns separately. The agent-skills column counts the six public chart skills read in Part 7. Rows follow the order in which an agent meets them.

| # | Standard | Perception (27) | Canon (27) | Guides (20) | Colour (41) | Text (37) | Exemplars (25 / 14) | Agent skills (6) | Experiments |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Write the question, the claim and the one comparison before choosing a form** | 10 (form from a declared task) | 13 (question and comparisons first) | choosers key on purpose or data shape | — | 4 (one claim per figure) | 8 / 6 (measure chosen for the question) | 2 (OpenAI contract; lieflat one conclusion) | t06: the claimed ratio was never plotted |
| 2 | **Encode that comparison as position on a common, aligned scale, with compared marks side by side** | 7 (position) + 6 (adjacent, aligned) | 9 (position or length) + 7 (side by side with a reference) | — | — | — | 7 / 1 (reference line) | 1 | both arms chose the same form on 8 of 10 tasks |
| 3 | **Title states the finding the chart most visibly shows; subtitle gives measure, unit, place and period** | — | 7 (point stated in words) | 7 (finding) + 6 (subtitle) | — | 7 (claim) + 9 (matches the salient feature) + 6 (neutral, specific) | 1 / 2 | 3 | 4 of 20 titles overclaimed their own caveat |
| 4 | **Bars and areas start at zero; any other range is set on purpose and disclosed** | 5 (truncation inflates) + 4 (range on purpose) | 6 | 12 (bars) + 6 (lines may crop) + 2 (headroom) | — | 9 (construction screen) | failure cases | 5 | both truncated-bar plants caught by code; agents drew none |
| 5 | **Marks proportional to the data: no 3-D, no area or angle where precision matters, pies capped** | 5 (area, angle, 3-D) + 5 (pies for shares only) | 7 (lie factor) + 5 (no 3-D) | 5 (no 3-D) + 10 (pies capped) + 3 (bubbles by area) | — | 9 (construction screen) | failure cases | 4 | critic named pies across years as the wrong form |
| 6 | **Show the data, and its uncertainty when the claim is an inference; name the interval** | 2 (means as points with data) + 3 (two distribution views) | 5 (raw data first) | 2 (not bars of means) | — | 8 (show it) + 3 (label it) + 9 (soft-edged, frequency framing) | 7 / 3 (uncertainty) + 3 / 0 (raw data) | 1 | intervals left in footnotes; readers' top fix on t01 and t07 |
| 7 | **Emphasise only what the claim names: grey first, one highlight, then strip what carries nothing** | 4 | 6 (grey first) + 9 (strip non-data ink) | 10 (highlight plus grey) | — | 4 (declutter but keep focus) | 2 / 2 (highlight) + 4 / 6 (colour with one meaning) | 2 | focus passed 8 of 10 without a skill, 5 of 10 with one |
| 8 | **Label marks directly and put the explanation at the marks** | — | 5 | 7 | — | 5 | 4 / 7 (annotation) + 0 / 2 (direct labels) | 1 | fixes: mark the crossover, label the 2025 move |
| 9 | **Many series go to small multiples on shared scales; cap series and colours** | 4 (shared scales) + 4 (small multiples) | 8 | 9 (shared scales); line caps of 3 to 7 | 6 (few categories; caps of 5 to 10) | — | 1 / 4 | 3 | colour-vision-safe identity holds to 6 colours at best |
| 10 | **Colour by rule: lightness carries order, palettes pass colour-vision simulation, meaning never rests on colour alone** | — | 3 (works in greyscale) | 5 (never colour alone) + 4 (same colour per category) | 12 (lightness) + 10 (CVD) + 7 (not alone) + 9 (perceptual spaces) | — | 4 / 6 | 5 | defaults fail from 3 series in matplotlib, seaborn and ggplot2 |
| 11 | **Order categories by value, or by their natural order** | — | 4 | 5 | — | — | 0 / 4 | common, not counted | code caught unsorted bars and alphabetised weekdays |
| 12 | **State units, period and source; round to what the reader needs** | — | 9 (title, units, labels, source kept) + 3 (rounding) | 6 (source) + 6 (units) + 4 (rounding) | — | 6 (measure, unit and scope in the wording) | 4 / 0 (source stated) | 2 | period or source missing on 16 of 20 |
| 13 | **Legible at final size: text size, contrast, no clipping or collisions, measured on the render** | 3 (light gridlines, enough height) | — | 4 (no rotated text) + 5 (light gridlines) | 4 (3:1 marks, 4.5:1 text) | — | — | 4 | 9 of 10 first drafts had render-only defects; all 20 agent charts had small text at column width |
| 14 | **The claim survives a data screen: a shifted window, the last point dropped, the plausible alternative measure, the full population, n per group** | — | — | — | — | 8 (data and reasoning screen) | failure cases (F7, F9, F10); 0 / 1 (R9: the measure decides the message) | 0 (none ships a metamorphic test) | both agents found and footnoted 49 impossible rows in t10 unprompted |
| 15 | **Judge the render with a reader who does not know the claim** | 1 (experts mispredict comparisons) | 6 (compare alternatives) + review gate | — | — | 3 + 2 (distrust your own sense of obvious) | — | 0 run a fresh reader; 2 render and inspect | blind critic caught 15 of 15 planted defects |
| 16 | **Give a text alternative and the data behind the chart** | — | — | 2 (alt text length) | 7 | — | — | 1 | not tested |

Three things stand out. First, the rules every source repeats (rows 4, 5 and 10) are the ones agents already follow: neither agent in the experiments truncated a bar, drew 3-D or used a rainbow map. Second, the rules that agents break (rows 1, 3, 6, 7 and 12) are the ones that need the claim written down to check: whether a title overclaims, whether emphasis lands on the named items, whether a number's basis is stated. Third, row 15, the only check that judges the chart as a reader meets it, has the least support in the literature and none in existing skills, yet it was the most productive check in the experiments. Row 14 comes from the deception literature and the failure cases rather than from design guides, and no public skill ships it.

## 3. What the sources and the experiments say about agents

### Frontier agents already draw competent charts; what fails is meaning

Two fresh Opus 5.5 agents charted the same ten one-line analyst requests, one with no skill and one following the bundled `dataviz` skill. Both rendered and looked at their own charts without being told to (39 and 19 image views), both indexed the two series that the t06 request invited them to put on a dual axis, both found and footnoted 49 impossible rows in the t10 data, and every intended takeaway matched the planted story, caveats included. **Readers' rubric grades put form at 10 of 10 and honest scales at 10 and 9 of 10 in both arms; cold reads conveyed the planted story on 18 of 20 charts** ([experiments][exp]; [grades][grades]). The failures were semantic. **Numbers sat on an unstated or mismatched basis on 11 of 20 charts** (a lift in percent read as percentage points, "+47% in 2025" beside a line that rose 60%, a heatmap cell that was an unstated total). **The period or source was missing on 16 of 20.** Four titles claimed more than their own footnoted interval allowed. One chart coloured every category above the average, so a category at 4.8% got the same weight as one at 13.9%. Every one-line fix the readers proposed concerned meaning, not styling.

The skill arm changed styling more than substance. It scored worse on context (0 passes against 4) and focus (5 against 8), added dashboard idioms (a KPI tile, status colours with tick and warning icons, rounded bar ends), never named a source because its references never mention one, and gained one thing: secondary text in #666666 that passes 4.5:1 contrast where the unguided grey measured 3.96:1. **A skill written for dashboards is the wrong base for analysis charts.**

### Code checks are exact where ground truth exists

Rule linters are near-perfect when they read true chart metadata: the Misviz linter reached 99.7% precision, though recall was 52.2% and F1 fell from 69.4 on synthetic charts to 36.1 on real images, where the metadata had to be recovered ([Misviz](https://arxiv.org/html/2508.21675)). VisEval's layout checker, measuring rendered SVG boxes, was 100% accurate on overflow and overlap, and feeding its facts plus tick facts to a model judge raised agreement with experts from 0.507 to 0.843 (Spearman) ([VisEval](https://arxiv.org/html/2407.00981)). An agent owns its plotting code, so it never has to recover metadata. The linter written for this report patches `savefig`, records the text actually drawn and works on glyph masks. **It caught all 11 planted defects it was built for, plus alphabetised weekdays, and flagged 1 of 10 clean charts, with two minor true findings. It flagged clipping in all 9 first drafts that had render-only defects.** Out of sample it found small text on all 20 agent charts and sub-4.5:1 text on 12, and its first version raised false positives on text boxes over lines and hand-drawn colour ramps that a re-render comparison then removed ([lint summary][lintsum]). The caveat is that it was tuned on the set it was tested on.

### Looking helps strong models that have a target, and plateaus fast

Visual feedback added 7.72 points for GPT-4 on MatPlotBench ([MatPlotAgent](https://arxiv.org/html/2402.11453)), self-reflection added 3.6 for GPT-4o on ChartMimic but cost small open models 5.5 and 6.6 points ([ChartMimic](https://arxiv.org/html/2406.09961)), separate visual and code critics beat one merged critic by 5.6% ([METAL](https://arxiv.org/html/2502.17651)), and gains flattened after 3 rounds (75.6 at one round, 79.5 at three, 80.1 at five) ([CoDA](https://arxiv.org/html/2510.03194)). Gains concentrate in text and layout. Execution-error loops alone fix crashes but barely move visual quality ([VisCoder](https://arxiv.org/html/2506.03930)). Almost every gain was scored by a GPT-4V or GPT-4o judge against a reference chart, so it measures fidelity, not design. The experiments add a warning: both agents looked at their renders repeatedly and still shipped every chart with text below the column-width minimum. **Looking does not replace measuring.**

### Model critics read well and judge badly, unless the question is closed

Reading has caught up: in 2026 frontier models scored 80 to 94% on a modified VLAT and beat published human accuracy on 40 to 47 of 53 items ([Seto et al. 2026](https://arxiv.org/html/2606.15136)). Judging has not. Asked to find misleading elements, all models invented misleaders on corrected charts; with a direct JSON prompt, Copilot reported major issues in 74 of 75 test charts ([Lo & Qu 2024](https://arxiv.org/html/2407.17291)). Models miss what code catches easily: GPT-4o counted labelled ticks correctly 59.82% of the time against 92.86% for humans ([CharXiv](https://arxiv.org/html/2406.18521)), GPT-4V did not detect an inverted colour ramp and was still swayed by a truncated axis it had flagged ([Bendeck & Stasko 2024](https://faculty.cc.gatech.edu/~john.stasko/papers/vis24-llm.pdf)), and quality scores run high, with aesthetic judgments correlating 0.18 to 0.41 with experts ([VisJudge-Bench](https://arxiv.org/html/2510.22373)). Few-shot and chain-of-thought prompts cut Claude Opus 4.5's VLAT accuracy from 79.94% to about 57% ([Seto et al. 2026](https://arxiv.org/html/2606.15136)).

Experiment 3 went better than this literature predicts. A fresh Opus 5.5 that saw only the 25 shuffled images, and was not told about any defects, **caught all 15 planted defects (14 as its top problem), gave none of them a ship verdict, shipped 8 of 10 clean charts, and was right on both clean charts it held back**: an NPS chart whose rises of 3 to 6 points sit inside a margin of about ±7, and a correlation triangle that splits one variable across a row and a column. It caught the three defects code cannot (a contradicting title, bars of means hiding skew at n = 40, pies across years) and zoomed into crops to read small text. It still listed 2 to 5 minor items on every clean chart; the ranking and the verdict kept those out of the decision ([critic review][critic]). The difference from the literature is the prompt, which asked for a takeaway, a ranked list and a verdict rather than "is this misleading?", and the model generation. It is one run with one model, on a set where twins of each dataset could make detection easier, although all 7 defects that were the first chart the critic saw of their dataset were still caught.

### Let rules, not model taste, pick the encoding

GPT-4-Turbo's chart preferences tracked perception experiments on value-retrieval tasks (r = 0.69) but not on summary tasks (r = −0.18 and −0.32, not significant), and it agreed with itself (r = 0.70) more than with the experiments ([DracoGPT](https://arxiv.org/html/2408.06845)). Learned constraint weights ranked chart pairs correctly 93% of the time against 65% for hand-tuned ones ([Draco 1](https://idl.cs.washington.edu/files/2019-Draco-InfoVis.pdf)). The skill should choose the form with a fixed lookup and let the model explain the choice, not make it.

### Existing chart skills cover the commonplace rules and none of the checks

Six public skills were read: Tufte VDQI, lieflat-charts, K-Dense's scientific-visualization, Anthropic's data plugin, OpenAI's data-analytics and web-visualization plugins, and AntV's chart-visualization. **Five of six require bars from zero and colour-blind-safe hues; none ships an overlap or clipping check, a plotted-versus-source data check, a metamorphic test or a fresh-reader test, and none warns that model critique over-reports.** OpenAI's is the closest to a process, with a chart contract before code, data-sufficiency thresholds (8 to 12 time points, 12 to 20 scatter points) and inspection in the final context ([OpenAI visualize-data](https://github.com/openai/plugins/blob/main/plugins/data-analytics/skills/visualize-data/SKILL.md)). Anthropic's template sets a `husl` palette and its table suggests a dual-axis line for two variables over time ([Anthropic create-viz](https://github.com/anthropics/knowledge-work-plugins/blob/main/data/skills/create-viz/SKILL.md)).

### Who should check what

| Defect | Checker | Evidence |
|---|---|---|
| Crash, blank or axes-only plot | Code: run it, assert marks exist, at most 3 repair rounds | [VisCoder](https://arxiv.org/html/2506.03930) |
| Wrong data, aggregation, sort or chart type | Code: compare drawn artists with the contract | [VisEval](https://arxiv.org/html/2407.00981); [ChartMimic](https://arxiv.org/html/2406.09961) (code-logged metrics track humans at r = 0.768 against 0.704 for a GPT-4o score) |
| Overflow, clipping, overlapping text, small text, low contrast | Code on the render | VisEval layout check 100%; experiments: 9 of 10 first drafts, 20 of 20 agent charts |
| Truncated, inverted or dual axes; odd ticks | Code from axis metadata | [Misviz](https://arxiv.org/html/2508.21675) precision 99.7% |
| Indistinguishable colours, rainbow maps, uncentred diverging maps | Code: pairwise difference under colour-vision simulation, lightness profile | [VisuaLint](https://vis.csail.mit.edu/pubs/visualint.pdf); experiments' palette audit |
| Title numbers that differ from plotted values; claim that does not survive its interval; emphasis on unnamed items | Code against the contract | Experiment 4: 11 of 20 basis problems, 4 overclaiming titles (no published study) |
| Message, key numbers and most salient feature | Fresh reader sees the image only; code compares its answers with the contract | [Seto et al. 2026](https://arxiv.org/html/2606.15136); Experiments 3 and 4 |
| Wrong form for the question (pies across time, bars of means) | Fresh reader, with a ranked list and verdict | Experiment 3 |
| Context-dependent honesty, aesthetic quality | Neither reliably; disclose the choices in the caption | [VisJudge-Bench](https://arxiv.org/html/2510.22373); [Misviz](https://arxiv.org/html/2508.21675) |

## 4. Disagreements, and how the skill should resolve them

| Disagreement | Sides | Resolution for the skill |
|---|---|---|
| **Must the axis start at zero?** | 12 of 20 guides: bars from zero. Truncated bars inflated judged differences for 83.5% of participants, and warnings did not remove it ([Yang et al. 2021](https://gwern.net/doc/psychology/cognitive-bias/2021-yang-4.pdf)). Witt: a full range hides most real effects; about 1.5 SD around the mean suits effect plots ([Witt 2019](https://open.lnu.se/index.php/metapsychology/article/view/895/2084)). Some guides allow axis breaks. | Bars and areas always start at zero, never broken. Dots and lines take a range chosen for the claim and stated: 25 to 33% headroom when cropped, about 1.5 SD for effects. If the bar range must start elsewhere, switch to dots. |
| **Pies** | Pies did as well as bars on some proportion tasks ([Spence & Lewandowsky 1991](https://classes.engineering.wustl.edu/cse557/spring2017/readings/displaying-proportions)); readers judge them by area and arc more than angle ([Kosara 2019](https://tableau.com/sites/default/files/2023-01/VIS-Short-3DPies.pdf)). 10 of 20 guides cap or discourage them. | One pie, one part-to-whole, at most 4 slices (warn) and never more than 6 (fail), starting at 12 o'clock. Never compare pies across time or groups. |
| **Dual axes** | 4 guides avoid them; 3 allow them with aligned zeros and coloured tick labels; Datawrapper changed its mind in their favour. No perception study was read. Both agents indexed unprompted. | Default to an index or to plotting the ratio the claim is about (the t06 lesson). Allow two axes only when the reader knows both units, with the conditions met; the linter flags every case. |
| **Rainbow colour maps** | 7 colour sources reject them; 3 qualify, and one found rainbow better for inference (69.1% against 63.3%) ([Reda & Szafir 2021](https://par.nsf.gov/servlets/purl/10213649)). | Never for ordered data. Sequential data gets a monotone-lightness map (viridis, cividis), signed data a centred diverging one. |
| **Minimalism against annotation** | Tufte's data-ink and Kosslyn's limits against findings that focus, not decluttering, improves understanding: a story-relevant conclusion was 2.96 times likelier with focus, while decluttering alone did nothing significant ([Ajani et al. 2021](https://par.nsf.gov/servlets/purl/10350268)); context annotations made context takeaways 6.1 times likelier ([Stokes et al. 2022](https://arxiv.org/pdf/2208.01780)). | Strip what carries nothing, then add words at the marks that carry the claim. Decluttering is a means; focus is the goal. |
| **Claim titles against topic titles** | 7 sources want the finding in the title; journals and reference charts use descriptive titles; slanted titles shift what readers recall, and 30% of titles written to be neutral still carried a slant ([Kong et al. 2018](https://mail.zcliu.cs.umd.edu/vistitles/CHI18-VisTitles.pdf)). | Explanatory charts get a claim title worded neutrally with measure, unit and scope. Exploratory and reference charts get a descriptive title. No title claims more than the chart's interval supports. |
| **Legend or direct labels** | Tufte: never a legend; ONS and Carbon keep legends; `data-deck` requires every colour named on the slide. | Name every colour on the chart, by direct label where marks allow, by a legend placed in reading order where they do not (dense scatter, heatmaps). Not both for the same encoding. |
| **How many colours** | Caps run from 3 (Reuters) to 14 (Carbon). In the palette audit only Okabe-Ito and the Tol palettes keep 6 colours distinct under colour-vision simulation. | Warn above 4 colours, fail above 6. Past 2 or 3 series, identity comes from labels, position or grey plus one highlight. |
| **Which colour space and threshold** | The bundled `dataviz` validator and the palette audit use OKLab×100 thresholds (at least 8 under simulation, 15 normal). The colour notes found no validated OKLab threshold for chart marks; the validated ones are CIELAB (size-scaled, [Szafir 2018](https://par.nsf.gov/servlets/purl/10074616)) or CIEDE2000, and the CSS just-noticeable difference of 0.02 ΔEOK is far too small for series ([CSS Color 4](https://www.w3.org/TR/css-color-4/)). | Build in OKLCH. Test each threshold in the space it was defined in. Treat the OKLab×100 limits as heuristics until calibrated. |
| **Which uncertainty display** | Authors leave uncertainty out for fear of confusing readers (62% of those who dropped it) ([Hullman 2020](https://arxiv.org/pdf/1908.01697)). Confidence intervals of a treatment effect raised willingness to pay to 80 against 50 for prediction intervals ([Hofman et al. 2020](https://mucollective.northwestern.edu/files/2020-Visualizing-Inferential-Uncertainty.pdf)); quantile dotplots cut decision error ([Kale et al. 2021](https://arxiv.org/pdf/2007.14516)). | Show uncertainty whenever the claim is an inference, label the interval type, and for claims about individual outcomes show outcome spread (a prediction interval, quantile dots or the data) beside the interval of the mean. |
| **Log scales for general readers** | Exemplars use log scales well for growth rates; in an LSE experiment 40.66% of a log-scale group answered a basic question correctly against 83.79% with a linear scale ([Romano et al., LSE, 2020](https://blogs.lse.ac.uk/covid19/2020/05/19/the-public-doesnt-understand-logarithmic-graphs-often-used-to-portray-covid-19/); Part 6, F5). A linear axis cannot show values more than about 1,000 times apart ([Batziakoudi et al. 2025](https://arxiv.org/pdf/2404.15150)). | Log only when values span more than two orders of magnitude or the claim is about growth rates; say so in the subtitle. For general readers, prefer small multiples or an index. |
| **Table or chart** | 6 canonical sources send lookup to tables, and Tufte puts 20 numbers or fewer in a table; in one test pies and bars beat a table on proportion tasks (86% and 84% against 75%) ([Spence & Lewandowsky 1991](https://classes.engineering.wustl.edu/cse557/spring2017/readings/displaying-proportions)). | A table when the reader needs exact values or there is no pattern claim; a chart when the claim is a pattern. |
| **Gridlines and decoration** | Tufte strips gridlines; 5 guides keep light value-axis gridlines with a heavier zero line; gridlines need at least 8 px spacing at low opacity ([Heer & Bostock 2010](https://idl.cs.washington.edu/files/2010-MTurk-CHI.pdf)). | Light value-axis gridlines (ONS: 1 px #D9D9D9, zero line 1.5 px #B3B3B3), none on the category axis. |
| **Aspect ratio** | Banking to 45° (Cleveland; refined by Heer & Agrawala and Talbot et al.) against fixed export sizes in every guide. | Fix the canvas to the medium; record the aspect ratio; default line charts wider than tall. Do not automate banking. |
| **Do titles change conclusions?** | Titles steer recall ([Kong et al. 2019](https://mail.zcliu.cs.umd.edu/vistitles/degree-of-misalignment-CHI19.pdf)); one-sided text barely moved predictions but raised perceived bias ([Stokes et al. 2024](https://arxiv.org/pdf/2401.04052)). | Both say the same thing for the skill: the title must be accurate and neutral, because it shapes memory and trust even when it does not change estimates. |
| **Missing data** | 3 guides show a gap; some charts bridge with a dashed line. | Show a gap by default, and say so in a note. |

## 5. What the skill needs, drawn from these notes

### Where it sits

The skill is called whenever an analysis needs a chart: from `data-analysis` for exploratory looks, from `data-writing` step 4 (the figure list, one sentence and one comparison per figure) and from `data-deck` step 5 (slides). It must respect `study-design`'s freeze: a chart split by arm or segment is an outcome comparison, so it is not drawn before the plan is frozen.

### The core loop

1. **Tag the mode.** Exploratory charts are for the analyst; they need correct data and readable axes, and nothing more. Explanatory charts are for a reader and go through every step below. A chart is promoted from exploratory to explanatory only through step 2.
2. **Write the chart contract.** Reader and medium (general or expert; a 6.5 in document column, a 10 in slide, a screen). The question. The claim in one sentence, which becomes the title. The one comparison the reader must make. The plotted quantity, which must be the quantity the claim is about. The basis of every number (percent or percentage points, mean or median, total or average, per what, over which period, on what base n). The source. The uncertainty the claim must survive and its interval type. The reader's task from a fixed list. **Done when** every field is filled from the data, not from memory.
3. **Choose the form.** Look it up from the task (FT's relationship families) crossed with the data shape (From Data to Viz) over about a dozen forms, check data sufficiency (fewer than 8 time points or 4 categories suggests a table or a sentence), and name the strongest rejected alternative. A table wins when the reader needs exact values.
4. **Build with defaults that remove the computable failures.** A validated palette (Okabe-Ito or Tol) used as grey plus one highlight; colour maps by data type; text at least 7 pt at a 6.5 in column and 14 pt on a slide; pure black or white labels chosen by measured contrast; a subtitle with measure, unit, place and period; a source line; explicit axis domains; shared scales across panels; categories sorted or in natural order; direct labels; every number in the title and annotations computed from the data.
5. **Render at final size and run the code checks** (the battery in Part 8: geometry, text size, contrast, axes, colour, order), then the contract checks: the title's numbers equal the plotted values on the stated basis and rounding; the claim survives its own interval; emphasis falls only on what the title names; the plotted quantity is the claimed one. **Then the data screen:** the claim survives a shifted or wider window, dropping the last point, and the plausible alternative measure (total, per capita, share, cumulative); the plotted rows are not selected on the outcome; n is shown for every subgroup; a row-shuffle re-render changes nothing (Part 5, R13; Part 6, F7, F9 and R9; Part 7's metamorphic tests).
6. **Cold read.** A fresh agent sees the PNG and nothing else. It writes the takeaway it would give after 10 seconds, the numbers it would quote and what it thinks their basis is, a ranked list of problems, and a verdict of ship, fix first or redo. Code compares its answers with the contract. Never ask it whether the chart is misleading.
7. **Fix by going back to the earliest broken step**, at most 2 or 3 rounds, then stop. Export the image at its final size, alt text written from the data (the claim plus two or three key facts, with each number checked by code), the data table, and a caption that discloses range, baseline and filter choices.

### Rule tiers

| Tier | Rules |
|---|---|
| **Hard (fail)** | bars and areas from zero; no 3-D; no rainbow map on ordered data; diverging maps centred on their meaningful midpoint; source, unit and period present; no clipped or overlapping text; smallest text and contrast above the medium's minimum; colours distinct under colour-vision simulation; shared scales across compared panels; calendar and ordinal order kept; title numbers equal plotted values |
| **Threshold (warn)** | more than 4 lines (strongly above 6); more than 4 colours (fail above 6); more than 4 pie slices (fail above 6); more than 4 stacked segments; more than 12 panels; more than 10 gridlines; more than 4 annotations; titles over 15 words; rotated labels |
| **Conditional** | a cropped line axis needs headroom and a stated range; a log axis needs a label and a reason; two axes need aligned zeros, proportional ranges and coloured tick labels; a highlight needs an interval that clears the threshold it implies |

### What to bundle

- `chartcheck.py` from the experiments, which patches `savefig` and checks the rendered figure, extended with the contract checks.
- A palette module with the audited palettes, a colour-vision simulator and a contrast function that picks label colours.
- A forms reference: the dozen forms with when to use each, their data-sufficiency limits and their common failure.
- A text reference: title and subtitle patterns, basis wording ("percentage points", "median", "total over"), annotation rules, alt-text levels.
- An uncertainty reference: which interval, how to draw it, when to show outcome spread.
- A worked-case reference: Part 6's rule-to-example map, one documented before-and-after case per rule, each rebuildable as a static chart.
- The cold-read prompt, with the verdict scale and the fields code compares.

### Connections to the other skills

- **`data-analysis`:** the contract's numbers trace back to the analysis log, the same rule as tracing every number to its records. Its trap list already asks to plot the numerator and denominator separately for ratios.
- **`study-design`:** charts split by group wait for the freeze.
- **`data-writing`:** its figure rule (one sentence and one comparison per figure, numbers equal across summary, body and figure) is confirmed, with five refinements from Part 5: say what the figure finds, put the sentence on the chart as its title, check salience on the render, constrain the wording (measure, unit, scope, association words for observational data, numbers with intervals), and keep one claim per figure.
- **`data-deck`:** its cold read gives a fresh agent the slide text only, so it cannot see a chart defect; the chart cold read fills that gap. Its rule that every number in a slide title sits beside its mark is the same contract check.

### What to leave out

A dashboard idiom kit (KPI tiles, status icons, rounded bars), a model quality score as a gate, an open "is this misleading?" prompt, and taste-based form choice. Interactive charts and maps are out of scope for the first version.

## 6. Gaps these notes leave

- **Dual axes and embellishment** have no perception study in these notes; Cleveland & McGill's originals were read only through later replications.
- **Much of the canon was read through summaries:** Tufte, Bertin, Cleveland and Mackinlay through course notes, handouts or reimplementations.
- **No validated OKLab threshold exists for chart marks**, and no source measured projectors or print.
- **No study isolates claim titles against topic titles** on comprehension; the evidence is about slant and misalignment.
- **Correlation and part-to-whole exemplars are thin,** and Part 6's cases show practice, not measured effects on readers; the one controlled result there is the LSE log-scale experiment.
- **No head-to-head study compares a fresh reader, a self-critic and code checks** on the same charts, and no benchmark measures the design quality, as opposed to the fidelity, of agent-made analysis charts.
- **The experiments are one run each with one model family**: the critic and readers share the makers' model family, the linter was tuned on its own test set, story scoring was not blind to arm, and the dataviz skill was tested in its secondary setting (static images; it is written for interactive HTML). Charts made in the middle of a long analysis will likely get less care than these did.
- **Out of scope here:** interactive charts, maps and dashboards; recent work on forecast and A/B result displays; several paywalled originals.

## 7. Conclusion

The bottleneck has moved. The classic rules (zero baselines, no 3-D, no rainbows, sorted bars) are now what a frontier agent does unasked, and a skill that restates them adds styling, not quality. What agents get wrong is the relation between the claim and the picture: which number, on which basis, over which period, with how much noise, emphasised where. Those failures are invisible to a linter and to a style checklist because both lack the claim. Writing the claim down as a contract is what turns them into checkable properties, for the same reason render-and-look loops work on benchmarks only when there is a reference to compare against.

The second change is in how to trust a model's eyes. Open-ended critique over-reports and misses geometry, so the look step should be split: code measures everything with ground truth, and a fresh reader is asked closed questions whose answers code can compare with the contract. The verdict scale (ship, fix first, redo) and the ranked list are what kept the critic's over-reporting from driving decisions in the experiments. A skill built this way does not need to encode taste; it needs to make the chart's meaning explicit before drawing and testable after.

[expdir]: ../research_notes/Chart%20design%20guidelines%20and%20exemplars/experiments/
[exp]: ../research_notes/Chart%20design%20guidelines%20and%20exemplars/experiments.md
[grades]: ../research_notes/Chart%20design%20guidelines%20and%20exemplars/experiments/results/grades_summary.md
[lintsum]: ../research_notes/Chart%20design%20guidelines%20and%20exemplars/experiments/results/lint_planted_summary.md
[critic]: ../research_notes/Chart%20design%20guidelines%20and%20exemplars/experiments/results/critic_review_planted.md
[palette]: ../research_notes/Chart%20design%20guidelines%20and%20exemplars/experiments/results/palette_audit.md

---

# Part 1

## Perception and chart form: empirical evidence for choosing, building and checking charts

Scope: how accurately and quickly people read chart forms and encodings, which comparisons a layout makes easy or hard, and how axes, scales and aspect ratio change what readers conclude. Titles, uncertainty, colour, style guides and automation are covered in other parts; where a source strays into them it is flagged, not developed. Work from 2022 to 2026 is marked recent. Errors in percentage points are written "pp".

---

## Encoding accuracy

For reading and comparing individual values, position on a common, aligned scale was the most accurate encoding in every study here that measured it, with length next and area poor. Layout matters as much as channel. Pies are read by area and arc rather than angle. The classic ranking is a default, not a law.

### 1. Heer & Bostock (2010): crowdsourcing graphical perception

- **Citation:** J. Heer and M. Bostock, "Crowdsourcing graphical perception: using Mechanical Turk to assess visualization design", CHI 2010. [Author PDF](https://idl.cs.washington.edu/files/2010-MTurk-CHI.pdf).
- **Why credible:** Peer-reviewed at CHI; replicated Cleveland & McGill's classic experiments online and extended them; screening data reported.
- **What was read:** Full text.

#### Design standards it sets
1. **The Cleveland & McGill order holds on the web.** Position on a common scale beats length; angle and area are clearly worse than position, and area is worse than angle. Angle was not worse than length, contrary to theory (Exp. 1A).
2. **Rectangle area is as poorly judged as circle area**, and comparing two near-squares is the worst case, consistent with readers comparing side lengths (Exp. 1B).
3. **Light gridlines help value reading;** an opacity of about 0.2 is a safe default (Exps. 2–3).
4. **Plot height:** little gain above about 80 px for a 0 to 100 scale, but 40 px is clearly too small (Exp. 3).

#### Checks a skill could enforce
- If the comparison the chart exists for is encoded as area (bubbles, treemap tiles, proportional symbols), re-encode it as position or length, or print the values.
- The rendered plot area is at least 80 px tall for any chart read against an axis.
- Gridlines are at least 8 px apart on screen and light (about 0.2 opacity or an equally light grey) when readers must read values.

#### Numbers worth keeping
- Exp. 1A: 70 tasks with 50 judgments each; only 14 of 3,481 attention checks failed (0.4%); a pilot without a qualification test gave over 10% unusable responses.
- Exp. 1B: squarified treemaps average a tile aspect ratio of 1.04 (SD 0.28) over 1,000 layouts, the worst case for area comparison.
- Exp. 3: heights of 40, 80, 160 and 320 px; only 40 px gave significantly more error (p < 0.001).

### 2. Talbot, Setlur & Anand (2014): four experiments on the perception of bar charts

- **Citation:** J. Talbot, V. Setlur, A. Anand, "Four experiments on the perception of bar charts", IEEE InfoVis 2014 (TVCG 20(12)). [PDF](https://datavis.cs.columbia.edu/files/papers/talbot%20-%204%20experiments.pdf).
- **Why credible:** Peer-reviewed at InfoVis; four within-subject experiments with 50 participants each; effect sizes with bootstrapped 95% intervals that separate the causes Cleveland & McGill confounded.
- **What was read:** Full text.

#### Design standards it sets
1. **Bars that must be compared go next to each other;** separation alone raises error. Sorting, reference lines or bringing bars together are the remedies (Exp. 1).
2. **Do not make the key comparison involve short bars far apart** (Exp. 1).
3. **Unaligned segments (any stacked segment above the bottom one) are clearly worse** than aligned ones, and surrounding segments add error (Exp. 2).
4. **Two touching segments in one stack are misread as a part-to-whole ratio** (30 against 60 read nearer 33% than 50%); a gap or an intervening segment reduces the bias (Exp. 3).
5. **Readers round** to multiples of 5, and errors are smallest near 0, 50 and 100% (Exp. 4).

#### Checks a skill could enforce
- For each claim, identify the two marks compared: are they on a common baseline and adjacent? If not, rearrange or add a direct-difference view.
- If a finding relies on a stacked segment other than the bottom one, change form (grouped bars, small multiples, or the series alone).
- If adjacent stacked segments are compared with each other rather than the whole, put a visible gap between them.

#### Numbers worth keeping
- Separating two bars adds 0.81 pp of error [0.59, 1.03]; separation alone 0.70 pp (§3.1.2).
- A shorter reference bar (125 px against 250 or 375 px) adds 0.74 to 0.88 pp.
- Misalignment in stacked bars adds 1.16 pp [0.80, 1.61] (§3.2.2).
- Two segments in the same stack: absolute error 7.38 pp [6.65, 8.23]; one intervening bar reduces it by 0.87 pp (§3.3.2).

### 3. Skau & Kosara (2016): arcs, angles or areas in pie and donut charts

- **Citation:** D. Skau and R. Kosara, "Arcs, angles, or areas: individual data encodings in pie and donut charts", EuroVis 2016 (CGF 35(3)). [Author PDF](https://media.eagereyes.org/papers/2016/Skau-EuroVis-2016.pdf).
- **Why credible:** Peer-reviewed at EuroVis; isolates each pie cue in two crowdsourced studies.
- **What was read:** Full text.

#### Design standards it sets
1. **Angle is the least useful pie cue;** angle-only charts were far worse than pies, donuts, arc-only or area-only versions (Study 1).
2. **A donut is as accurate as a pie;** hole size does not matter except for a very thin ring (Study 2).
3. **Do not vary slice radius; avoid nested donuts and radial bars,** because readers rely on arc length and area; exploded pies probably hurt summing segments (§5).
4. **Pies and donuts remain less accurate than bars** (§5).

#### Checks a skill could enforce
- Slices share one centre and radius; no exploded slices when parts must be summed; no nested rings or radial bars for quantitative comparison; a donut ring is not near-outline thin.

#### Numbers worth keeping
- Mean log2 error: pie 1.032, donut 1.000, arc 1.294, area 1.306, angle-only 1.967 (pie) and 2.279 (donut) (Table 1).
- Angle-only charts produced about 10% answers for the wrong segment against about 3% for the others.
- Only the thinnest ring (inner radius 97%) was worse: log error 1.553 against 1.16 to 1.33 (Table 2).

### 4. Kosara (2019): evidence for area as the primary visual cue in pie charts

- **Citation:** R. Kosara, "Evidence for area as the primary visual cue in pie charts", IEEE VIS 2019 short paper. [PDF](https://tableau.com/sites/default/files/2023-01/VIS-Short-3DPies.pdf).
- **Why credible:** Peer-reviewed and preregistered; uses 3-D projection to pull angle, arc and area apart.
- **What was read:** Full text.

#### Design standards it sets
1. **Readers decode pies mainly by area, not angle;** the belief that pies are read by angle traces to self-reports from 1926 (§2, §4).
2. **3-D tilt hurts:** steep viewing angles raise error, side slices are read worse and front slices are underestimated (§4.3).

#### Checks a skill could enforce
- No 3-D or perspective pies, and no 3-D for any quantitative mark.

#### Numbers worth keeping
- 80 participants, 7,200 responses. Model fit by cue: mean absolute error area 2.2, angle 4.4, arc length 5.9 (Table 1).
- 2.8% of responses were about the wrong slice.

### 5. McColeman, Yang, Brady & Franconeri (2022): rethinking the ranks of visual channels (recent)

- **Citation:** C. McColeman et al., "Rethinking the ranks of visual channels", IEEE TVCG 28(1), VIS 2021. [PDF](https://bradylab.ucsd.edu/pdfs/McColemanEtAl2021.pdf).
- **Why credible:** Peer-reviewed at VIS; 28,602 reproduced values; Bayesian multilevel model; directly challenges the classic ranking.
- **What was read:** Abstract, methods, discussion and conclusion.

#### Design standards it sets
1. **The two-value ranking did not hold for reproducing values from memory,** even with 2 marks, and the ranking changed with the number of marks.
2. **The number of marks and the values mattered about ten times more than the channel;** every channel was worse at 8 marks than at 4, and small values were overestimated.
3. Tentatively: bar position and length gave less bias and error; angle degraded fastest with more marks; luminance was most stable; line position was surprisingly poor for reproducing values (§6).

#### Checks a skill could enforce
- Do not justify a form by the channel ranking alone; state the task and the number of marks.
- If readers must remember or compare many individual values, keep the number of marks small or label the key values.

#### Numbers worth keeping
- 59 participants; 2, 4 or 8 marks. About 4 marks is typical visual working-memory capacity and 8 exceeds it (§3.2).

### 6. Spence & Lewandowsky (1991): displaying proportions and percentages

- **Citation:** I. Spence and S. Lewandowsky, "Displaying proportions and percentages", Applied Cognitive Psychology 5:61–77, 1991. [Scanned copy](https://classes.engineering.wustl.edu/cse557/spring2017/readings/displaying-proportions); [DOI](https://doi.org/10.1002/acp.2350050106).
- **Why credible:** Peer-reviewed; four timed lab experiments comparing pies, divided bars, bars and tables.
- **What was read:** Summary, method, Experiments 1 and 4, and the general discussion (pp. 61–67, 73–75).

#### Design standards it sets
1. **For comparing two parts, bars were slightly better than pies** (about 3 points; 6 in one experiment).
2. **For comparing combinations of parts (A+B against C+D), pies beat bars, and both beat tables** (Exp. 4).
3. **Graphs beat tables except for the simplest comparisons;** the data do not support preferring tables for small datasets.
4. **Highlighting the parts to compare removed the cost of more components** (4 against 7), which had come from searching for labelled parts.
5. The authors judged the traditional prejudice against pies mistaken for these part-to-whole tasks.

#### Checks a skill could enforce
- When the question sums parts ("are A and B together more than half?"), a pie or a single stacked bar is acceptable; for comparing individual parts, use bars.
- With many components, colour the parts the reader must compare.

#### Numbers worth keeping
- Exp. 4 (1 s exposure, colour-coded parts): table 75% correct, pie 86%, bars 84%.
- Percentages sampled from 5 to 60%; compared items differed by at least 1 point.

---

## Task and data distribution

No form won every task in any task-by-chart study read. Position wins for reading and comparing single values; tasks about aggregates (an average, a spread, the big picture) can favour encodings that let values blend, or designs that draw the aggregate directly. Data features change the answer, and people prefer familiar charts even where those are not best.

### 7. Saket, Endert & Demiralp (2018): task-based effectiveness of basic visualizations

- **Citation:** B. Saket, A. Endert, Ç. Demiralp, "Task-based effectiveness of basic visualizations", IEEE TVCG 2018. [arXiv PDF](https://arxiv.org/pdf/1709.08546).
- **Why credible:** Peer-reviewed journal paper; 180 analysed participants; five common forms on ten analysis tasks.
- **What was read:** Abstract, results overview, discussion and guidelines.

#### Design standards it sets
1. **No chart wins every task;** effectiveness varies with the task (§6).
2. **Bars were fastest and most accurate overall;** line charts had the lowest overall scores but were best for correlation and distribution tasks (§5).
3. **Pies matched bars and tables** for retrieving values, ranges, ordering, filtering, extremes, derived values and clusters, and were worse for correlation, anomalies and distributions.
4. The authors' guidelines: bars for clusters; lines for correlations; scatterplots for anomalies; avoid lines when exact values must be read; avoid tables and pies for correlation (§6.3).
5. People prefer familiar charts (tables, bars) even where those are not best.

#### Checks a skill could enforce
- Name the reader's task from a fixed list (retrieve, compare, rank, extreme, distribution, correlation, anomaly, cluster, trend) before choosing the form, and justify the form against it.
- If exact values must be read from a line chart, add labelled markers or gridlines at the data positions, or use a table.

#### Numbers worth keeping
- 5 chart types, 10 tasks, 2 datasets of 5 to 34 points, 180 participants.

### 8. Bertini, Correll & Franconeri (2020): why shouldn't all charts be scatter plots?

- **Citation:** E. Bertini, M. Correll, S. Franconeri, "Why shouldn't all charts be scatter plots? Beyond precision-driven visualizations", IEEE VIS 2020 short paper. [arXiv PDF](https://arxiv.org/pdf/2008.11310).
- **Why credible:** Peer-reviewed position paper by three leading perception researchers; no new experiment.
- **What was read:** Full text.

#### Design standards it sets
1. **Channel rankings should not pick a chart alone.** The "position is best" view assumes that two-value ratio accuracy measures perceptual precision, that precision measures usefulness, and that communicating values is all a chart is for; all three are weak.
2. Other tasks (big picture, trends, outliers, clusters) can favour "less precise" forms: for a 6 by 12 grid of values, a dot plot is worst for the big picture and a heat map best (§2, Fig. 2).
3. Keep the ranking as a tool, not a law.

#### Checks a skill could enforce
- The chart record names the primary task; "position is most accurate" counts as a reason only when the task is reading or comparing individual values.

#### Numbers worth keeping
- None (argument paper).

### 9. Albers, Correll & Gleicher (2014): task-driven evaluation of aggregation in time series

- **Citation:** D. Albers, M. Correll, M. Gleicher, "Task-driven evaluation of aggregation in time series visualization", CHI 2014. [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC4204486/).
- **Why credible:** Peer-reviewed at CHI; 360 participants; 8 designs on 6 tasks.
- **What was read:** Full text through a text extraction; per-design accuracy values are only in Fig. 4, which was not available as text.

#### Design standards it sets
1. **Match the design to the task;** no encoding won every task.
2. **Position designs were better for range;** every colour design was worse than every position design for range.
3. **For averaging, designs that show the summary explicitly** (line plus monthly-mean bars, box plots, colour stock charts) or colour weaving did best.
4. A raw line graph was the weakest position design for minima.
5. Drawing the aggregate helps only if you know in advance which statistic the reader needs.

#### Checks a skill could enforce
- If the question is about an aggregate of a long series (monthly average, spread, outliers), compute and draw that aggregate rather than leaving readers to average a raw line by eye.

#### Numbers worth keeping
- Encoding effects were large on every task (for example averaging F(7,1984) = 22.6, range F(7,1984) = 59.3; all p < .0001); 48 to 64 participants per task.

### 10. Kim & Heer (2018): effects of task and data distribution on visual encodings

- **Citation:** Y. Kim and J. Heer, "Assessing effects of task and data distribution on the effectiveness of visual encodings", EuroVis 2018 (CGF 37(3)). [Author PDF](https://idl.cs.washington.edu/files/2018-TaskDataEffectiveness-EuroVis.pdf).
- **Why credible:** Peer-reviewed; 1,943 participants on real datasets; its data later trained Draco's learned weights (Part 7).
- **What was read:** Abstract, tasks, results and data-effects sections.

#### Design standards it sets
1. **Averaged over tasks, the main quantity on position was best,** agreeing with APT's ranking (§4.1).
2. **Rankings changed with task:** size encodings did well on summary tasks, and colour ranked in the top group for comparing averages (§4.2).
3. **A secondary quantity on size slowed reading of the main quantity on position** by at least 1.13 times, more than putting it on colour: size acts as a distractor (§4.2.4).
4. **Faceted small multiples were accurate but slower,** partly because readers scrolled.
5. **Coloured scatterplots** compared individual points well but worsened for summary tasks as categories or overlapping points grew.

#### Checks a skill could enforce
- A colour-coded scatterplot with many categories or heavy overlap used to compare group averages: add the group means, facet, or switch to a dot-and-interval plot of group summaries.
- A secondary quantity on point size when the message is read from position: prefer colour or a separate panel.
- Faceted output fits on one screen or page.

#### Numbers worth keeping
- 1,943 participants; 12 encodings, 4 tasks; size encodings of the secondary quantity at least 1.13 times slower than colour on value tasks (p < 0.01).

---

## Comparison and arrangement

Layout decides which comparison readers make, not only how well they make it. Compared things should be close, aligned and grouped; comparisons are slow and serial, so the designer must pick the one that matters. When the message is a relationship, drawing it directly saves the reader work.

### 11. Ondov, Jardine, Elmqvist & Franconeri (2018): face to face, evaluating visual comparison

- **Citation:** B. Ondov et al., "Face to face: evaluating visual comparison", IEEE InfoVis 2018 (TVCG). [Author PDF](https://cs.au.dk/~elm/pdf/face2face.pdf).
- **Why credible:** Peer-reviewed at InfoVis; staircase experiments with 200 participants across five arrangements.
- **What was read:** Full text. It did not test a chart that plots the difference.

#### Design standards it sets
1. **Overlay beats ordinary side-by-side small multiples for spotting the largest change** (overlaid, then adjacent, then vertically stacked) (§5).
2. **Mirror-symmetric small multiples beat ordinary ones** for bar charts in both tasks.
3. Animation between two states was best for spotting the biggest mover in bars and donuts but did not help judge correlation; overlay was best for slopes.
4. **No arrangement is best for every task and mark type** (§6).

#### Checks a skill could enforce
- When the question is what changed most between A and B, put A and B in the same plot space (overlay or slope chart) or plot the difference; never two vertically stacked panels.
- When two juxtaposed bar panels must be compared, align their axes and consider mirroring them back to back.

#### Numbers worth keeping
- Final-trial accuracy for bars: stacked 57%, adjacent 61%, mirrored 64%, animated 74.6% (§5.4).
- To be reliably picked over a pair with r = 0.20, a target pair needed r of about 0.70 mirrored, 0.75 adjacent and 0.82 stacked (Exp. 2).

### 12. Javed, McDonnel & Elmqvist (2010): graphical perception of multiple time series

- **Citation:** W. Javed, B. McDonnel, N. Elmqvist, "Graphical perception of multiple time series", IEEE InfoVis 2010 (TVCG 16(6)). [Author PDF](https://cs.au.dk/~elm/pdf/multilinevis.pdf).
- **Why credible:** Peer-reviewed at InfoVis; controlled lab study with 16 participants and 216 trials each.
- **What was read:** Full text.

#### Design standards it sets
1. **One shared line chart is fastest when the comparison is local** (values at the same time point, close on screen) (§7).
2. **Small multiples are faster when the comparison spans a large distance,** and scale better with more series (tested to 8, informally 16).
3. Simple line charts and small multiples were the most versatile; horizon graphs were slowest for the simple maximum task.
4. More series lowered accuracy and raised time; less height lowered accuracy but not speed.

#### Checks a skill could enforce
- Count the series in a line chart; if many overlap and the task is not a same-time comparison, switch to small multiples with a shared y scale.

#### Numbers worth keeping
- 2, 4 or 8 series at 48, 96 or 192 px; chart type did not affect correctness, while the number of series affected time (p ≤ 0.001).

### 13. Xiong, Setlur, Bach, Lin, Koh & Franconeri (2022): arrangements of bar charts steer comparisons (recent)

- **Citation:** C. Xiong et al., "Visual arrangements of bar charts influence comparisons in viewer takeaways", IEEE TVCG (VIS 2021). [arXiv PDF](https://arxiv.org/pdf/2108.06370).
- **Why credible:** Peer-reviewed; coded the free-text takeaways of 74 participants and surveyed 45 visualization experts.
- **What was read:** Methods, results and guidelines.

#### Design standards it sets
1. **Arrangement changes which comparison people make:** viewers compare bars that are aligned and close (§5, §7).
2. Overlaid bars prompt comparing one bar with all others (extremes, rankings) and totals across elements; vertical and adjacent arrangements prompt comparisons within one group.
3. **Expert intuitions about which arrangement serves which comparison were often wrong** (§6), so check the arrangement against the intended takeaway rather than trusting instinct.
4. Pair the arrangement with a caption that names the intended comparison (§7).

#### Checks a skill could enforce
- Write the intended comparison as a sentence before plotting, then verify the things compared are adjacent and share an aligned baseline.
- If the takeaway is which single value is largest or smallest, put all bars on one baseline in one panel.

#### Numbers worth keeping
- Arrangement affected the type of comparison made (χ² = 132.25, p < 0.001); the most common takeaway type did not differ by arrangement.

### 14. Franconeri, Padilla, Shah, Zacks & Hullman (2021): the science of visual data communication

- **Citation:** S. Franconeri et al., "The science of visual data communication: what works", Psychological Science in the Public Interest 22(3):110–161, 2021. [PDF copy](https://data.europa.eu/sites/default/files/course/1.1_ScienceOfVisualDataCommunication.FranconeriEtAl2021.pdf); [DOI](https://doi.org/10.1177/15291006211051956).
- **Why credible:** A 50-page peer-reviewed review for non-specialists by five leading researchers.
- **What was read:** Abstract; the perception, comparison, axis, grouping and convention sections; the key-guidelines summary. Uncertainty and risk sections skipped.

#### Design standards it sets
1. **Position is the most precise channel for ratio judgments,** but that ranking comes from one task and does not always carry over; for averaging many values, intensity beats position.
2. **Comparisons are serial:** a 12-bar chart holds 66 pairwise comparisons, each taking a few hundred milliseconds, so decide which comparison matters and make it easy.
3. **Grouping cues control what gets compared,** strongest first: connecting lines, nearness, then shared colour or shape.
4. **Highlight and annotate the one most important comparison;** designers overestimate what others see (the curse of knowledge).
5. **Distortions to avoid:** non-zero axes inflate differences; map circle area, not diameter; plot the difference of two steep lines directly; never encode intensity on varying intensity; avoid 3-D.
6. **No blanket zero rule** for axes: consider the practically relevant range (relaying Witt's ±0.75 SD option).
7. Bars invite discrete comparisons and lines invite trends; replace legends with direct labels where possible; avoid animation in most communication; look at histograms and scatterplots before trusting summaries.

#### Checks a skill could enforce
- Count the marks and the comparisons the point needs; if more than a few, highlight the key one or split the chart.
- Things to compare are connected or adjacent; things not to compare are separated.
- Two steep series whose gap is the message: also plot the difference.
- Bubbles: radius proportional to the square root of the value. In matplotlib, `scatter(s=...)` is area in points squared, so pass a value proportional to the data; in D3, use a square-root scale.
- Up means more on y, larger to the right on x, darker means more on a light background.
- A legend mapping more than a few series: prefer direct labels at the line ends.

#### Numbers worth keeping
- 12 bars hold 66 pairwise comparisons.
- Pandey et al. (2015), as reported: truncated bars rated about 2.8 against 1.5 on a 1 to 5 difference scale.
- 93% of viewers busy with a hard comparison on blue dots missed a dinosaur drawn in green dots.

### 15. Gleicher (2018): considerations for visualizing comparison

- **Citation:** M. Gleicher, "Considerations for visualizing comparison", IEEE TVCG 24(1), InfoVis 2017. [NSF PAR PDF](https://par.nsf.gov/servlets/purl/10062070).
- **Why credible:** Peer-reviewed framework paper restating the widely used comparison taxonomy of Gleicher et al. (2011).
- **What was read:** Abstract and design-strategy sections.

#### Design standards it sets
1. **Three comparison designs:** juxtaposition (side by side), superposition (same space) and explicit encoding (draw the difference or ratio), often combined (§6).
2. Explicit encoding needs the relationship known in advance and can strip context; superposition clutters with many items; juxtaposition puts the work on the viewer.
3. With juxtaposition, identical layouts and scales plus a shared reference reduce the burden.

#### Checks a skill could enforce
- Record which of the three designs a comparison chart uses and why; if the message is the difference itself, add an explicit difference view.
- Juxtaposed panels share axis scales and order; a common reference appears in each panel where useful.

#### Numbers worth keeping
- None (framework).

---

## Axes, scales and aspect ratio

The y-axis range changes how large a difference feels, in bars and lines alike, and warnings do not undo it. The reader's task matters: truncation that keeps the visual order of ratios is harmless for gap judgments. Slopes are not judged best at 45°. A linear axis cannot show values more than about three orders of magnitude apart. No empirical source on dual axes was read.

### 16. Correll, Bertini & Franconeri (2020): truncating the y-axis, threat or menace?

- **Citation:** M. Correll, E. Bertini, S. Franconeri, "Truncating the y-axis: threat or menace?", CHI 2020. [arXiv PDF](https://arxiv.org/pdf/1907.02035).
- **Why credible:** Peer-reviewed at CHI; three crowdsourced experiments separating felt size from reading accuracy.
- **What was read:** Full text.

#### Design standards it sets
1. **Truncation inflates the felt size of a difference in both bar and line charts;** chart type made no significant difference, so "lines may be truncated, bars may not" is not supported as a perception claim (Exp. 1).
2. **Broken-axis marks and faded bar bottoms did not reduce the inflation:** signalling truncation is not a fix (Exps. 2–3).
3. **The bias is magnification, not misreading:** people read the trend correctly but felt it was bigger.
4. **The authors reject a blanket zero rule:** the designer must decide what size of effect is meaningful and set the range to show it honestly.
5. Odd axis starts (such as 25% of the range) make individual values harder to read; round anchors help.

#### Checks a skill could enforce
- Every non-zero axis start records its reason and the effect size it is scaled to show.
- Axis-break glyphs do not excuse a truncated bar chart.
- Axis starts fall on round numbers.

#### Numbers worth keeping
- Starting the axis at 25% instead of 0% raised rated severity by 0.36 on a 1 to 5 scale, against −0.07 for question framing (Exp. 1).
- 78% answered a graph-literacy question on truncation correctly, and 45% mentioned axis manipulation unprompted, yet the effect held.

### 17. Yang, Vargas Restrepo, Stanley & Marsh (2021): truncating bar graphs persistently misleads viewers

- **Citation:** B. W. Yang et al., "Truncating bar graphs persistently misleads viewers", Journal of Applied Research in Memory and Cognition 10(2):298–311, 2021. [PDF copy](https://www.gwern.net/doc/psychology/cognitive-bias/2021-yang-4.pdf); [DOI](https://doi.org/10.1016/j.jarmac.2020.10.002).
- **Why credible:** Peer-reviewed; five studies including warnings, a one-day delay and quantitative PhD students.
- **What was read:** Full text.

#### Design standards it sets
1. **Truncated bars make differences look bigger for most people;** a warning just before viewing shrinks the effect but does not remove it (Studies 2–4).
2. **Graph literacy did not predict who is fooled;** quantitative PhD students resisted slightly, and only without a warning.
3. **The authors' rule:** never truncate bar axes; the zero rule is specific to bars, because lines and dot plots do not encode value as length. When small differences matter, use a format other than bars.

#### Checks a skill could enforce
- Bars, columns and areas: the domain includes 0 and bars start at 0. Hard fail otherwise.
- If the meaningful difference is small relative to the values, switch to dots or lines with a chosen range, or plot the difference.

#### Numbers worth keeping
- 83.5% of participants across five studies showed the effect; Cohen's d from 0.48 to 1.26.
- With everyone warned, 85% (93 of 109) still showed it (d = 0.54); after a one-day delay d = 0.53.

### 18. Long & Kay (2024): to cut or not to cut (recent)

- **Citation:** Long and M. Kay, "To cut or not to cut? A systematic exploration of y-axis truncation", CHI 2024. [PDF](https://mucollective.northwestern.edu/files/2024-to_cut_or_not.pdf).
- **Why credible:** Peer-reviewed at CHI; 122 analysed participants; separates gap tasks from ratio tasks.
- **What was read:** Full text.

#### Design standards it sets
1. **For judging gaps between bars, truncation did not affect accuracy.**
2. **For judging ratios or percent change, truncation that flips the visual ordering badly hurts;** truncation that keeps the ordering performs like none.
3. If the task is known to be about gaps, truncating to show the meaningful effect is defensible; if it is about ratios or unknown, do not truncate a static chart (§6.1.4).

#### Checks a skill could enforce
- Before truncating a bar axis, compute whether any ratio ordering between bars flips visually; if so, do not truncate.
- Tie the axis decision to the stated reader task.

#### Numbers worth keeping
- 122 analysed participants; 42 test trials each.

### 19. Witt (2019): setting the range of the y-axis

- **Citation:** J. K. Witt, "Graph construction: an empirical investigation on setting the range of the y-axis", Meta-Psychology 3, 2019. [PDF](https://open.lnu.se/index.php/metapsychology/article/view/895/2084).
- **Why credible:** Peer-reviewed with open review; five experiments measuring sensitivity and bias of effect-size judgments.
- **What was read:** Full text.

#### Design standards it sets
1. **Make an effect's visual size match its real size:** sensitivity was best and bias smallest with a y-range of about 1 to 2 SD.
2. **Auto-fitted ranges make most effects look big; full ranges make most look null or small.**
3. For standardized effects, centre on the grand mean and extend about 0.75 SD each way (about 1.5 SD in total), never less than 1 SD; widen for error bars and very large effects; keep related graphs on one scale; state the range in SD units in the caption.
4. Witt applied this range to bars too, which conflicts with the bar-zero rule (see the synthesis below).

#### Checks a skill could enforce
- Flag library-default "fit to data" ranges on charts whose message is the size of a difference; set the range deliberately and record why.
- For group-mean comparisons drawn as dots or lines, check the range is at least 1 SD and near 1.5 SD of the outcome.
- Related panels share a range.

#### Numbers worth keeping
- With the full range, 86% of effects were called null or small; with the minimal range, effects of d = 0.10 to 0.80 were called big on 49% of trials.
- 57 students; standardized ranges of 1 to 2 SD.

### 20. Talbot, Gerth & Hanrahan (2012): an empirical model of slope ratio comparisons

- **Citation:** J. Talbot, J. Gerth, P. Hanrahan, "An empirical model of slope ratio comparisons", IEEE InfoVis 2012 (TVCG 18(12)). [PDF](https://tableau.com/sites/default/files/2023-01/infovis2012-talbot-modelratiocomparisons.pdf).
- **Why credible:** Peer-reviewed; replicates and models Cleveland's banking experiments.
- **What was read:** Abstract, methods, results and discussion.

#### Design standards it sets
1. **Slope-ratio errors are generally not smallest at 45°;** people compare either angles or heights, and the angle strategy errs badly on steep lines.
2. **Flatter, wider plots than banking methods choose are generally better** for comparing slopes.
3. **A visible horizontal baseline sharply reduced angle errors** at shallow angles (Fig. 8).
4. No simple aspect-ratio rule exists yet (§9).

#### Checks a skill could enforce
- Line charts whose rates of change are compared: default to wider than tall, and check the steepest segments are not near vertical.
- Keep a visible horizontal reference (a zero line or gridlines) where slopes matter.

#### Numbers worth keeping
- A 2 to 4° angular misperception produces about a 20% error in ratio estimates (§7).

### 21. Talbot, Gerth & Hanrahan (2011): arc length-based aspect ratio selection

- **Citation:** J. Talbot, J. Gerth, P. Hanrahan, "Arc length-based aspect ratio selection", IEEE InfoVis 2011 (TVCG 17(12)). [PDF](https://tableau.com/sites/default/files/2023-01/infovis2011-talbot-arclengthbanking.pdf).
- **Why credible:** Peer-reviewed algorithm paper; no user study.
- **What was read:** Abstract and discussion.

#### Design standards it sets
1. Choose the aspect ratio that minimises the curve's arc length at constant area; it is invariant to parameterization and scale and lands near the geometric mean of earlier banking methods.
2. The authors give no perceptual reason to prefer it: aspect-ratio correctness lacks a perceptual theory (§5).

#### Checks a skill could enforce
- A deterministic default aspect ratio that code can compute, used as a default, not a proven optimum.

#### Numbers worth keeping
- None.

### 22. Heer & Agrawala (2006): multi-scale banking to 45 degrees

- **Citation:** J. Heer and M. Agrawala, "Multi-scale banking to 45 degrees", IEEE InfoVis 2006 (TVCG 12(5)). [Author PDF](https://homes.cs.washington.edu/~jheer/files/2006-Banking-InfoVis.pdf).
- **Why credible:** Peer-reviewed algorithm paper; no user study.
- **What was read:** Abstract and background.

#### Design standards it sets
1. Cleveland's basis: two segments' slope ratio is judged best when their mid-angle is 45°.
2. **Trends at different time scales need different aspect ratios,** so a series with a long-run trend and a seasonal cycle may need one chart per scale.

#### Checks a skill could enforce
- When a series has structure at several time scales, show a wide overview plus a zoomed or aggregated panel.

#### Numbers worth keeping
- None. Talbot et al. (2012) later found 45° is not where slope errors are smallest.

### 23. Batziakoudi, Cabric, Rey & Fekete (2025): lost in magnitudes (recent)

- **Citation:** K. Batziakoudi et al., "Lost in magnitudes: exploring visualization designs for large value ranges", CHI 2025. [arXiv PDF](https://arxiv.org/pdf/2404.15150).
- **Why credible:** Peer-reviewed at CHI; 132 analysed participants; compares log bars with new designs.
- **What was read:** Abstract, study design and result discussion.

#### Design standards it sets
1. **A linear axis cannot show values more than about three orders of magnitude apart** on a screen-sized chart (§2).
2. Designs that encode both the power of ten and the leading digits by position matched or beat log bars, especially for ratio comparisons.
3. **Participants found ratios hard to read on log scales;** linear bars did poorly on most tasks.
4. Evaluate per task: value retrieval differed little between designs; ratio estimation differed most.

#### Checks a skill could enforce
- If the maximum over the minimum of a positive quantity exceeds about 1,000, a linear axis hides small values: use a log axis or a faceted, one-row-per-magnitude design, with ticks labelled in plain numbers (1k, 1M).
- If readers must read ratios from a log axis, label values or mark each power of ten with intermediate ticks.

#### Numbers worth keeping
- 132 analysed participants, median 31 minutes.

---

## Distributions and raw data

Bars of means mislead twice: readers think values inside the bar are more likely, and bars hide outliers, bimodality, tiny samples and pairing. These bars are common in published science. During analysis, one default distribution chart can hide data flaws. For relationships, the scatterplot is the safest default.

### 24. Newman & Scholl (2012): the within-the-bar bias

- **Citation:** G. Newman and B. Scholl, "Bar graphs depicting averages are perceptually misinterpreted: the within-the-bar bias", Psychonomic Bulletin & Review 19:601–607, 2012. [Author PDF](https://perception.yale.edu/papers/12-Newman-Scholl-PBR.pdf).
- **Why credible:** Peer-reviewed; six experiments with more than 1,200 participants across student, community and online samples.
- **What was read:** Full text.

#### Design standards it sets
1. **People judge values inside a bar of means as more likely than values equally far outside it,** with or without error bars, for rising and falling bars, from memory or while looking.
2. The bias can shift decisions (Exp. 6).
3. **Show means as points or show the distributions;** keep bars for one-sided quantities such as counts.

#### Checks a skill could enforce
- If a bar's height is a mean or median of individual observations, replace it with a point estimate plus the data or a distribution view; bars stay for counts, sums and quantities measured from zero.

#### Numbers worth keeping
- Exp. 1: a point inside the bar was rated 5.05 against 3.00 outside (p = 0.003).
- Exp. 5: 73% rated equidistant points equally, but 27% still favoured the point inside the bar.

### 25. Correll, Li, Kindlmann & Scheidegger (2019): looks good to me, visualizations as sanity checks

- **Citation:** M. Correll, M. Li, G. Kindlmann, C. Scheidegger, "Looks good to me: visualizations as sanity checks", IEEE TVCG 25(1), InfoVis 2018. [Preprint PDF](https://tableau.com/sites/default/files/2023-01/preprint_0.pdf).
- **Why credible:** Peer-reviewed at InfoVis; lineup study with known planted flaws.
- **What was read:** Full text.

#### Design standards it sets
1. **No single distribution chart or parameter setting reveals every flaw** (§6).
2. **Defaults hide flaws:** Sturges' rule (7 bins here) hid gaps that 14 bins revealed; the authors do not recommend Sturges' rule for sanity checks, and Freedman–Diaconis gave 13 bins (§5.3, §6).
3. **Density plots were the most robust overall,** but oversmoothing hides gaps and modes.
4. **Dot plots need low opacity,** or overplotting turns them into solid bands.

#### Checks a skill could enforce
- During analysis, plot each key distribution at least twice: a fine-grained view (many bins, small bandwidth, or a low-opacity strip plot) and a smoothed one.
- Flag histograms using Sturges' rule or fewer bins than Freedman–Diaconis; flag full-opacity dot or strip plots of many points.

#### Numbers worth keeping
- Overall flaw detection 48.6% against 5% chance; individuals ranged from 11% to 85%.
- By chart: density 56.8%, dot plot 48.3%, histogram 40.9%; histograms worst for gaps (25.5%).
- Gap detection about 7% with 7 bins, near chance, against 36% with 14.

### 26. Kay & Heer (2016): beyond Weber's law, ranking visualizations of correlation

- **Citation:** M. Kay and J. Heer, "Beyond Weber's law: a second look at ranking visualizations of correlation", IEEE TVCG 22(1), InfoVis 2015. [Author PDF](https://idl.cs.washington.edu/files/2015-BeyondWebersLaw-InfoVis.pdf).
- **Why credible:** Peer-reviewed; Bayesian reanalysis of Harrison et al.'s data, keeping data the original dropped.
- **What was read:** Abstract, results and discussion.

#### Design standards it sets
1. **Scatterplots are the safest default for a two-variable relationship:** top group for both positive and negative correlation, with little variation between people.
2. Parallel coordinates work for negative but not equally for positive correlation.
3. **Stacked bar, area and line charts fall in the lowest groups** for judging correlation, some near chance.
4. Rankings should be partial groups, not strict orders.

#### Checks a skill could enforce
- When the question is how X and Y are related, the primary chart is a scatterplot of X against Y, not two series in stacked or dual charts.

#### Numbers worth keeping
- Each group in the partial ranking was at least about 1.5 times more precise than the one below.
- The underlying data covered only r = 0.3 to 0.8.

### 27. Weissgerber, Milic, Winham & Garovic (2015): beyond bar and line graphs

- **Citation:** T. Weissgerber et al., "Beyond bar and line graphs: time for a new data presentation paradigm", PLOS Biology 13(4):e1002128, 2015. [Article](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.1002128).
- **Why credible:** Peer-reviewed systematic review of all 703 research articles in the top quarter of physiology journals over three months of 2014.
- **What was read:** Full text through a text extraction.

#### Design standards it sets
1. **Bars (and mean-and-error lines) of continuous data hide the distribution:** very different datasets give the same bars (Fig. 1).
2. **Bars of paired data hide whether individuals changed consistently;** connect each subject's pair (Fig. 2).
3. **SE bars shrink with n** and make differences look bigger than SD bars do (Fig. 3).
4. **For small samples, show every point.**

#### Checks a skill could enforce
- A continuous outcome by group with small n per group shows the individual points.
- Repeated measures: lines connect each unit's observations.
- Every error bar's meaning (SD, SE or CI) and every group's n are stated.

#### Numbers worth keeping
- 85.6% of papers used a bar graph for continuous data; of those bars, 77.6% showed mean ± SE and 15.3% mean ± SD.
- Only 13.4% included a univariate scatterplot, 5.3% a box plot and 8.0% a histogram.
- Median smallest group per figure 4 (IQR 3 to 6); 75% of papers had a smallest group of 2 to 6.

---

## Minimalism, embellishment and recent work

**Minimalism against embellishment was not researched in this part.** None of the primary studies (Bateman et al. 2010; Borkin et al. 2013; Haroz, Kosara & Franconeri 2015; Inbar, Tractinsky & Meyer 2007) was read. The only evidence here is the review's summary that decoration unrelated to the data distracts while decoration related to it can help memory and engagement ([Franconeri et al. 2021](https://data.europa.eu/sites/default/files/course/1.1_ScienceOfVisualDataCommunication.FranconeriEtAl2021.pdf)). An interim rule follows: any decoration must relate to the data and must not cover or crowd the compared marks. Part 5 covers the related evidence on focus and annotation.

**Recent work refines the classics rather than overturning them.** It moves the unit of advice from the channel alone to channel × task × number of marks × arrangement: the ranking did not hold for recalling values and the number of marks mattered most (McColeman et al. 2022); arrangement steers the comparison and experts guessed wrong (Xiong et al. 2022); truncation harms ratio judgments only when it reverses their visual order (Long & Kay 2024); power-of-ten designs beat log bars on ratio tasks (Batziakoudi et al. 2025). No systematic search of the 2025 and 2026 VIS, CHI or EuroVis proceedings was done.

---

## Synthesis

### Standards that recur, ranked by how many of the 27 sources assert them

Counts include only sources read in full or in part; abstract-only and secondary mentions are not counted. Each rule ends with a check that can run on the chart's code or render.

1. **Choose the form from a declared reader task, not from the channel ranking alone** (10): Saket 2018; Albers 2014; Kim & Heer 2018; Bertini 2020; Javed 2010; Ondov 2018; McColeman 2022; Long & Kay 2024; Batziakoudi 2025; Franconeri 2021. *Check:* the spec names one task from a fixed list, and the form is allowed for that task.
2. **Put the quantity the reader must compare on position along a common, aligned scale** (7): Heer & Bostock 2010; Talbot 2014; Spence & Lewandowsky 1991; Saket 2018; Kim & Heer 2018; McColeman 2022; Franconeri 2021. *Check:* the claim's field maps to x or y, bars share one baseline, and a stacked bar's claim concerns only the bottom segment or the total. Shown for reading and comparing values, not overview or averaging.
3. **Put compared marks next to each other, aligned and grouped; keep marks not meant to be compared apart** (6): Talbot 2014; Ondov 2018; Javed 2010; Xiong 2022; Gleicher 2018; Franconeri 2021. *Check:* the marks named in the comparison sentence share a panel and a baseline and sit together; a before-and-after comparison is overlaid, a slope chart, or a plotted difference, never vertically stacked panels.
4. **Avoid area, angle-only and 3-D encodings for precise comparison; if area is used, area, not radius, tracks the value** (5): Heer & Bostock 2010; Skau & Kosara 2016; Kosara 2019; McColeman 2022; Franconeri 2021. *Check:* no 3-D; square-root radius; one pie radius; value labels on compared treemap tiles.
5. **Pies and donuts suit shares and sums of shares; bars rank or compare single parts** (5): Spence & Lewandowsky 1991; Skau & Kosara 2016; Kosara 2019; Saket 2018; Heer & Bostock 2010. *Check:* values sum to a meaningful whole; no exploded, nested, 3-D, varied-radius or hairline variants; the evidence covers 2 to 7 parts.
6. **Truncating the value axis makes differences look bigger, and warnings or break symbols do not undo it** (5): Correll 2020; Yang 2021; Witt 2019; Long & Kay 2024; Franconeri 2021. *Check:* bars, columns and areas with a non-zero minimum fail; lines and dots with a non-zero minimum need a recorded reason.
7. **Pick the one comparison that matters, make it easiest to see, and highlight it among many marks** (4): Franconeri 2021; Spence & Lewandowsky 1991; Xiong 2022; McColeman 2022. *Check:* if the reader must hold more than about 4 values, label or highlight them; the comparison the claim rests on is visually emphasised.
8. **Set the axis range on purpose, against the size of effect that matters** (4): Witt 2019; Correll 2020; Long & Kay 2024; Franconeri 2021. *Check:* an explicit domain, not autoscale, on any chart whose claim is a magnitude; for standardized effects at least 1 SD, ideally about 1.5 SD.
9. **Panels meant to be compared share scales, order and layout** (4): Gleicher 2018; Witt 2019; Ondov 2018; Javed 2010. *Check:* shared or fixed scales and the same category order; facets fit without scrolling.
10. **One shared chart for few series and same-time comparisons; small multiples for many series or comparisons across the chart** (4): Javed 2010; Kim & Heer 2018; Ondov 2018; Gleicher 2018. *Check:* count series per panel and their overlap; the tested range was 2 to 8.
11. **When the message is a relationship, draw it directly** (3): Gleicher 2018; Albers 2014; Franconeri 2021. *Check:* a claim about a difference between series comes with a plotted difference; a claim about an average or spread comes with that statistic drawn.
12. **During analysis, look at each distribution at more than one setting** (3): Correll 2019; Weissgerber 2015; Franconeri 2021. *Check:* bins at least the Freedman–Diaconis count; two views with different smoothing; dense point plots below full opacity.
13. **For slopes, wider-than-tall plots with a visible baseline; several time scales need several panels** (3): Talbot 2012; Heer & Agrawala 2006; Franconeri 2021. *Check:* time-series panels wider than tall, a zero line or gridlines present, near-vertical segments flagged.
14. **When readers must read values, light gridlines and enough height** (3): Heer & Bostock 2010; Talbot 2012; Saket 2018. *Check:* gridlines at about 0.2 opacity, plot height at least 80 px, gridlines at least 8 px apart.
15. **For continuous data, means as points with the data or distribution, not bars; bars for counts and sums** (2): Newman & Scholl 2012; Weissgerber 2015. *Check:* a bar whose height is a mean or median fails; repeated measures get one line per unit.
16. **A relationship between two quantities is a scatterplot** (2): Kay & Heer 2016; Franconeri 2021. *Check:* a claim about how X relates to Y comes with a scatterplot of X against Y.

Rules resting on one source: values spanning more than about 10³ need a log or power-of-ten design with plain-number ticks (Batziakoudi 2025); a secondary quantity on mark size distracts from position (Kim & Heer 2018); two touching stacked segments compared with each other need a gap (Talbot 2014); axis starts fall on round anchors (Correll 2020).

### Where the sources disagree

- **D1. Must bar axes start at zero?** Always (Yang 2021); no blanket rule, because bars and lines were equally affected (Correll 2020); a standardized range of ±0.75 SD, bars included (Witt 2019); it depends on whether the task is gaps or ratios (Long & Kay 2024). *Resolution:* zero-based bars are safe under all four positions; for lines and dots, all four allow a deliberate, recorded range.
- **D2. Is the channel ranking a law?** The population order holds (Heer & Bostock, Talbot, Kim & Heer averaged over tasks) but bends with task (Saket, Albers, Kim & Heer, Bertini), with the number of marks (McColeman), with marker dots inside bars (Talbot 2014), and for individuals (Davis et al. 2024, abstract only); angle was not worse than length (Heer & Bostock), and pies are read by area (Skau & Kosara; Kosara). *Resolution:* use it as a tie-breaker after the task is fixed.
- **D3. Pies.** Bars are better for single parts and pies poor for correlation, anomalies and distributions; pies are better for sums of parts and matched bars on several value tasks. The sources split by task rather than conflict.
- **D4. Overlay, side by side or animation?** Overlay, mirrored and animated layouts were best for spotting the biggest change (Ondov); a shared chart was best only for same-time comparisons (Javed); overlays clutter with many items (Gleicher); the review advises against animation in most communication. Consistent once task and series count are fixed; static outputs overlay or plot the difference.
- **D5. Line charts for correlation.** Recommended by Saket et al.; in the lowest groups for discriminating correlation strength in Kay & Heer. Different tasks and measures; the scatterplot is the safe default.
- **D6. Weber's law for correlation.** Kay & Heer found a log-linear model predicts better than the Weber's-law fits of earlier work.
- **D7. Chart size.** A 40 px chart was clearly worse with no gain beyond 80 px (Heer & Bostock); total size did not affect time but less height lowered accuracy (Javed). Small charts cost accuracy, not speed.

### Classic claims weakened or overturned

- "Pies are read by angle": overturned for the stimuli tested; area is the main cue.
- "Angle is worse than length": not found by Heer & Bostock.
- "Never use pies": weakened; bars remain more accurate for single parts.
- "Bank to 45°": weakened; slope errors are generally not lowest at 45°, and wider plots do better.
- "Position is always best": qualified by task and by the number of marks.
- "Truncated lines are fine and truncated bars are not, because of perception": Correll et al. found no perceptual difference; Yang et al. keep the bar rule because bars encode value as length.
- "Axis-break symbols or warnings fix truncation" and "graph-literate readers are not fooled": not supported.
- "Tables beat graphs for small datasets": not supported.
- "Default histogram bins are fine for checking data": Sturges' rule hid gaps.

### How strong the evidence is

Most experiments used crowdworkers or students, simple synthetic stimuli and one task at a time. Layout effects on a single judgment are small (about 1 pp for separation or misalignment) but systematic; truncation effects are large (d of 0.48 to 1.26). Few studies used data the size and mess of an analysis notebook. Embellishment and dual y-axes are not covered.

### Done-when gates this part suggests

- **Chosen when** a reader task is declared from the fixed list, the intended comparison is one sentence, and the form is allowed for that task.
- **Built when** the main measure is on x or y; there is no 3-D and area uses a square-root radius; bars start at zero; lines and dots have an explicit domain with a recorded reason if not zero; panels share scales and order; means are points with their data; relationships are scatterplots; ranges wider than 10³ get a log or faceted scale.
- **Checked when** the compared marks are adjacent, aligned and grouped; the key comparison stands out; a difference is drawn when it is the message; series count and overlap are acceptable or small multiples are used; time-series panels are wider than tall with no near-vertical segments; gridlines are light and plot height and spacing meet the minimums; facets fit without scrolling.
- **Analysis views done when** each key variable has two distribution views, histogram bins meet Freedman–Diaconis, and dense point plots use partial opacity.

## Not read

- **Cleveland & McGill (1984, 1985, 1986):** not obtained (connection failures, a cookie wall); their numbers appear only as Heer & Bostock (2010) and Talbot et al. (2014) relay them.
- **Simkin & Hastie (1987):** secondary only, through Spence & Lewandowsky (1991, p. 75): readers anchor at 25, 50 and 75% on pies and project reference lines on bars.
- **Davis et al. (2024), "The risks of ranking":** abstract only; the [arXiv PDF](https://arxiv.org/pdf/2212.10533) exceeded the fetch limit. Per the abstract, some individuals' accuracy patterns deviate credibly from the canonical ranking.
- **Szafir, Haroz, Gleicher & Franconeri (2016), ensemble coding:** blocked (403); mentioned only through Franconeri et al.
- **Zacks & Tversky (1999), bars and lines:** 404 and paywalled; secondary only.
- **Gleicher et al. (2011):** the taxonomy is taken from Gleicher (2018).
- **Cleveland, McGill & McGill (1988), the banking study:** seen only through Heer & Agrawala and Talbot et al.
- **Isenberg et al. (2011), dual-scale charts:** abstract only, via the [HAL record](https://inria.hal.science/inria-00638535); it concerns one dataset at two resolutions, not dual y-axes. **No empirical study of dual y-axes was found or read.**
- **Menge et al. (2018) and Romano et al. (2020) on log scales:** not reached (Part 6 cites the Romano et al. LSE experiment through its own write-up).
- **Anscombe (1973), Matejka & Fitzmaurice (2017), Allen et al. (2019) raincloud plots:** not reached.
- **Rensink & Baldridge (2010), Harrison et al. (2014):** not read directly; Harrison's data appear only through Kay & Heer.
- **Embellishment studies** (Bateman 2010; Borkin 2013; Haroz, Kosara & Franconeri 2015; Inbar et al. 2007): not reached.
- **Two 2026 arXiv papers seen as titles only:** [2608.07834](https://arxiv.org/pdf/2608.07834) on modelling visualizations as images, and [2611.22885](https://arxiv.org/pdf/2611.22885) on ensemble-induced bias. Nothing is claimed about their findings.
- **Relayed only by Franconeri et al. (2021):** Pandey et al. (2015) on truncated bars, Shah & Carpenter (1995) on line connections, Lohse (1993) on legends, Correll et al. (2012) on averaging by colour.
- **Read in part:** Saket 2018; Kim & Heer 2018; McColeman 2022; Xiong 2022; Gleicher 2018; Kay & Heer 2016; Talbot 2011 and 2012; Heer & Agrawala 2006; Batziakoudi 2025; Franconeri 2021 (uncertainty sections skipped); Spence & Lewandowsky 1991 (pp. 61–67 and 73–75); Albers 2014 and Weissgerber 2015 through text extraction.

---

# Part 2

## Canonical theory of statistical graphics and the chart design process

Scope: what the canonical texts prescribe as checkable rules, where they conflict, which process frameworks exist, and how exploratory and explanatory charts differ. Each source carries a read-status tag: **[PRIMARY]** the source itself (full text or the named chapter); **[AUTHOR-SUMMARY]** the author's own shorter piece, not the book; **[SECONDARY]** someone else's summary (course notes, encyclopedia entry); **[ABSTRACT]** abstract only. PDFs were read as extracted text with checked page references; HTML pages through a fetch tool's condensed rendering. Perception experiments, colour, style guides, exemplars and automation are covered in other parts.

Across 27 sources the canon reduces to a short set of testable rules: start from the comparison the reader must make; put the key quantity on position along a common scale or length from zero; keep visual size proportional to the numbers; match each channel to the data type and give the best channel to the most important variable; split crowded displays into small multiples with shared scales; remove non-data ink but keep labels, units, reference lines and the source; label directly and order by value. The books differ on how far to strip ink, on pies, on zero for non-bar charts, on frames and grids, and on how much a chart should sell rather than show.

---

## Integrity, economy and exploration

### 1. Tufte (1983; 2nd ed. 2001): The Visual Display of Quantitative Information [SECONDARY]

- **Citation:** E. R. Tufte, *The Visual Display of Quantitative Information*, Graphics Press. Read through [Stasko's lecture notes](https://faculty.cc.gatech.edu/~stasko/7450/16/Notes/tufte.pdf) (Georgia Tech, 2016, citing Tufte's pages) and [Joshi's graphical integrity lecture](https://www.cs.usfca.edu/~apjoshi/cs686-grad-vis/lectures/Graphical_Integrity.pdf) (University of San Francisco).
- **Why credible:** The most cited book on statistical graphics; the source of data-ink, chartjunk, lie factor and small multiples.
- **What was read:** Two sets of course notes that cite page numbers; the book itself was not read.

#### Design standards it sets
1. **Graphical integrity, six principles:** physical measures on the graphic proportional to the quantities; clear, thorough labelling; explanations and important events written on the graphic; money over time deflated and standardized; show data variation, not design variation; no more information-carrying dimensions than the data has.
2. **Lie factor:** the size of an effect shown in the graphic divided by its size in the data.
3. **Data-ink:** show the data first; maximise the share of ink that carries data; erase non-data and redundant data ink, within reason; revise and edit. Maximise data density, also within reason.
4. **Avoid chartjunk;** use small multiples; let one element carry both data and design function.
5. Integrity questions for any chart: where is the baseline, what is the scale, what is the context; show more of the series rather than a cropped window.
6. About 20 numbers or fewer are better shown as a table.

#### Checks a skill could enforce
- Lie factor for every magnitude encoded by length, area or volume; flag outside 0.95 to 1.05.
- A 2-D or 3-D shape encodes value by area, not width or height.
- Count information-carrying visual dimensions against data dimensions; fail 3-D bars for one-dimensional data.
- Currency over several years: require a note that values are real, or a reason for nominal values.
- List every non-data element (frame, fill, heavy grid, shadows, 3-D, decoration); each aids reading or goes.
- 20 or fewer numbers with a lookup task: suggest a table.

#### Numbers worth keeping
- Acceptable lie factor 0.95 to 1.05 (from the Joshi lecture; not checked against Tufte's page).
- Worked lie factors: 9.4 for an oil-barrel graphic, 14.8 for a fuel-economy graphic drawn in perspective, 15.1 and 9.5 for oil-price graphics.

### 2. Tufte (1990, 2006): Envisioning Information and Beautiful Evidence, sparklines [SECONDARY; PRIMARY for the essay]

- **Citation:** Stasko's notes (above) and Tufte's essay "Sparkline theory and practice" (2004), an excerpt of *Beautiful Evidence* pp. 46–63, at [edwardtufte.com](https://www.edwardtufte.com/notebook/sparkline-theory-and-practice-edward-tufte/).
- **Why credible:** Tufte's later books; the sparkline essay is his own text.
- **What was read:** The sparkline essay in full; the books through course notes.

#### Design standards it sets
1. **Detail and overview in the same display;** separate layers by value and weight; clutter is a failure of design, not a property of the information.
2. **Avoid separate legends and keys;** put the information in the graphic and make grids and labels faint.
3. **Sparklines:** word-sized, framed by nothing, placed where a word or number can go; pair the current value with its history; a grey band for the normal range; a labelled dot for the latest or extreme value; one shared aspect ratio across a set.
4. **Randomization check:** set the real series beside shuffled versions of the same data to see whether the pattern survives.

#### Checks a skill could enforce
- No frame or background box on an inline chart; the end value labelled; any normal-range band explained.
- Exploratory pattern claims: re-plot with shuffled or null data and confirm the pattern is absent from those before reporting it.
- If series can be labelled at their ends, fail a separate key.

#### Numbers worth keeping
- Banking target 45° (disputed; see Part 1). Sparkline aspect ratios in the examples run from 5:1 to 300:1; inline values are useful at 1 to 2 significant digits.

### 3. Ehrenberg (1977): Rudiments of numeracy [PRIMARY]

- **Citation:** A. S. C. Ehrenberg, "Rudiments of numeracy", Journal of the Royal Statistical Society A 140(3):277–297, 1977. [PDF](https://worrydream.com/refs/Ehrenberg_1977_-_Rudiments_of_Numeracy.pdf).
- **Why credible:** Peer-reviewed read paper to the Royal Statistical Society; the founding statement of table design for comparison.
- **What was read:** Full paper.

#### Design standards it sets
1. **Patterns and exceptions should be obvious at a glance once the reader is told what they are,** so the producer adds a brief verbal commentary rather than leaving the story to be worked out (Section 1).
2. **Six rules:** round to two effective (varying) digits; give row and column averages; put comparisons down columns; order rows and columns by size, not label; place compared figures close together with deliberate gaps; graphs show qualitative features and are of little use for quantitative detail, so a graph with numbers written all over it is often a badly laid-out table (Section 2).

#### Checks a skill could enforce
- Every displayed number has at most two effective digits unless a reason is recorded.
- Categories are ordered by size or a natural order, never alphabetically.
- Items to compare sit in one column or on one shared axis.
- Every chart for others carries 1 to 3 sentences stating the pattern and the exceptions.
- If most marks carry data labels, ask whether a table would serve better.

#### Numbers worth keeping
- Two effective digits; gaps every five or so rows.

### 4. Tukey (1977): Exploratory Data Analysis, preface; and Tukey (1993) on the purpose of graphics [PRIMARY for the preface; SECONDARY for 1993]

- **Citation:** J. W. Tukey, *Exploratory Data Analysis*, preface pp. v–viii ([PDF](https://rewberl.github.io/nr592/resources/tukey1977preface.pdf)); Tukey (1993) as quoted in Gelman & Unwin (source 20).
- **Why credible:** Tukey founded exploratory data analysis.
- **What was read:** The preface; the 1993 statement through Gelman & Unwin.

#### Design standards it sets
1. **Exploration is looking at data to see what it seems to say;** its concern is appearance, not confirmation.
2. **Re-expression is a gain:** a change of view (such as a log scale) that simplifies the description is worth having.
3. **Pictures should force their message on us,** and their greatest value is showing what we did not expect; pictures that only confirm what we know are often not worth the space.
4. Look one layer deeper, mainly through residuals.
5. Graphics are for qualitative and comparative points with immediate impact; careful quantities belong in tables; graphics report careful analysis rather than replace it.

#### Checks a skill could enforce
- After any fitted summary, an exploratory pass includes a residual view.
- Skewed positive data: try a log re-expression and keep it if the description becomes simpler.
- For each exploratory chart, record what was expected and whether the chart showed something unexpected; charts that only restate a known result are dropped from the report.
- An explanatory chart's main point is visible without zooming or reading values.

#### Numbers worth keeping
- A seven-item summary of attitudes (p. vi); four purposes of graphics (1993).

---

## Encoding theory

### 5. Bertin (1967; English 1983): Semiology of Graphics [SECONDARY]

- **Citation:** J. Bertin, *Semiology of Graphics*. Read through R. E. Roth, "Visual variables", International Encyclopedia of Geography ([author manuscript](https://geography.wisc.edu/cartography/projects/publications/Roth_2015_EG.pdf)), and Mackinlay 1986, Fig. 8.
- **Why credible:** The founding theory of visual variables, still the basis of encoding rules.
- **What was read:** Roth's encyclopedia entry and Mackinlay's summary; not the book.

#### Design standards it sets
1. **Seven visual variables:** position, size, shape, orientation, hue, lightness, texture.
2. **Levels of organization:** only position and size support quantitative reading; position, size, lightness and texture read as ordered; every variable except shape lets the eye isolate one category; size and lightness make one value dominate.
3. Unordered variables (hue, orientation, shape) for nominal data; ordered ones (lightness, saturation) for ordinal data; position and size for numbers.

#### Checks a skill could enforce
- A quantitative variable maps to position or size; hue alone fails; lightness alone warns.
- A nominal variable is not mapped to lightness or size, which imply order.
- If readers must pick one category out across the display, shape alone is not enough.

#### Numbers worth keeping
- 7 variables; only 2 (position and size) support quantitative reading.

### 6. Cleveland (1985; rev. 1994): The Elements of Graphing Data [SECONDARY]

- **Citation:** W. S. Cleveland, *The Elements of Graphing Data*. Read through a [University of Washington seminar summary of chapters 1–2](https://courses.washington.edu/glac595/ARCHIVES/FALL_2009_SCIENTIFIC_WRITING/REPORTS/week_07_Cleveland_Ch1_2_summary.pdf), [Lyons's workshop handout](https://www.stat.cmu.edu/~brian/rm/764-2016/week05/graphs%20and%20tables/workshop_lyons_ray.pdf), and reports in Mackinlay, Healy, Wickham, Gelman et al. and Talbot et al.
- **Why credible:** The book that turned graphical perception experiments into design rules.
- **What was read:** Summaries and handouts; no number verified from the book.

#### Design standards it sets
1. **Make the data stand out and avoid superfluity;** use prominent elements for data; do not clutter the data region; iterate.
2. **Scale lines and data region:** pad the data rectangle inside the scale lines so points do not sit on axes; ticks point outward; do not overdo ticks; keep the key outside the data region.
3. **The perception ranking:** position on a common scale, then unaligned position, length, angle and slope, area, volume, with shading lowest.
4. **Labelled values are laid out horizontally** (dot-plot style) so labels stay readable.
5. Banking to 45°.

#### Checks a skill could enforce
- No data point on an axis line (limits padded beyond the data).
- Ticks outside the plot; a modest tick count.
- No note, key or marker inside the data region where it overlaps data.
- Labelled categories shown as horizontal dots or bars with labels on the y-axis, not rotated x labels.
- At least two versions considered for any figure in a report.

#### Numbers worth keeping
- None verified from the book itself.

### 7. Mackinlay (1986): Automating the design of graphical presentations [PRIMARY]

- **Citation:** J. Mackinlay, "Automating the design of graphical presentations of relational information", ACM Transactions on Graphics 5(2):110–141, 1986. [PDF](https://courses.ischool.berkeley.edu/i247/f05/readings/Mackinlay_APT_TOG86.pdf).
- **Why credible:** Peer-reviewed founding paper of automated design; read in full in this part (Part 7 relied on secondary accounts).
- **What was read:** Full paper; only its criteria are used here.

#### Design standards it sets
1. **Expressiveness:** a design must express all the facts and only the facts; encoding information not in the data (such as an order the data lacks) is dangerous (Sections 4–5).
2. **Effectiveness:** among expressive designs, prefer the one whose perceptual tasks are performed most accurately; a ranking per data type extends Cleveland & McGill to ordinal and nominal data, unverified (Section 6, Figs. 14–15).
3. **Position is first for every data type;** colour is last for quantities but very effective for nominal data.
4. Area is moderately effective for quantities, usable for ordinal data only with large steps, and read as an order for nominal data (Fig. 16).
5. **Importance ordering:** encode the most important information most effectively.

#### Checks a skill could enforce
- Each mapping's channel type matches the variable type: no ordered channel for a nominal variable unless sorted by a meaningful value; no hue-only quantities.
- The variable named in the chart's question or title is on the best available channel, normally x or y.
- Nothing encodes information absent from the data (bar widths, 3-D depth, lines joining unordered categories).

#### Numbers worth keeping
- Three data types; 13 perceptual tasks ranked per type; area fifth for quantities.

### 8. Wilkinson (1999; 2nd ed. 2005): The Grammar of Graphics [SECONDARY]

- **Citation:** L. Wilkinson, *The Grammar of Graphics*, Springer. Read through Wickham 2010, Sections 1 and 3.
- **Why credible:** The grammar behind ggplot2, Vega-Lite and most modern plotting libraries.
- **What was read:** Wickham's comparison only.

#### Design standards it sets
1. A graphic is specified by independent components (data, statistical transformation, mark, scales, coordinates, facets, guides) rather than chart names.
2. **A grammar guarantees well-formed graphics, not good ones.**

#### Checks a skill could enforce
- Write every chart as an explicit specification of these components, so each choice can be inspected and justified.

#### Numbers worth keeping
- None.

### 9. Wickham (2010): A layered grammar of graphics [PRIMARY]

- **Citation:** H. Wickham, "A layered grammar of graphics", Journal of Computational and Graphical Statistics 19(1):3–28, 2010. [PDF](https://vita.had.co.nz/papers/layered-grammar.pdf).
- **Why credible:** Peer-reviewed; the design paper behind ggplot2.
- **What was read:** Full paper.

#### Design standards it sets
1. A plot is default mappings plus layers (each with one mark, one statistic and one position adjustment), one scale per aesthetic, a coordinate system and a facet specification; many plots have at least three layers: the data, its context and a statistical summary (s. 3).
2. **A guide (axis or legend) is the inverse of a scale,** so readers can read values back; redundant mappings let a graphic work in colour and in black and white (s. 3.2).
3. The default of 30 histogram bins is deliberately poor and comes with a warning, to force the analyst to choose a bin width (s. 6.1).
4. **State every scale transformation** on the plot or in the caption (s. 6.3).
5. **A grammar checker** can flag: more than three variables in one panel (suggest facets), overplotting, categories in alphabetical order, and polar coordinates (s. 7).
6. Show several candidate plots or aspect ratios rather than one, and 5 to 10 revealing histograms rather than one "optimal" bin width; the grammar itself gives no advice on what is good.

#### Checks a skill could enforce
- Count variables mapped per panel; warn above 3 and suggest facets.
- Many points relative to area, or many identical pairs: require transparency, jitter, binning or density contours.
- A nominal categorical axis in alphabetical order when a value-based order exists fails.
- Polar coordinates (pie, rose, radial bars) warn and need a stated reason.
- Histograms need an explicit bin width; in exploration render 2 or 3.
- Every log or square-root transform is labelled.

#### Numbers worth keeping
- More than 3 variables per panel calls for facets; 30-bin default; at least 3 layers; 5 to 10 candidate histograms.

### 10. Munzner (2014): Visualization Analysis and Design, marks, channels and rules of thumb [AUTHOR-SUMMARY]

- **Citation:** T. Munzner, *Visualization Analysis and Design*, CRC Press, chs. 5–6. Read through her slide decks: [rules of thumb](https://cs.ubc.ca/~tmm/talks/vad/VAD-rules.pdf), [an older rules deck](https://www.cs.ubc.ca/~tmm/courses/547-17/slides/rules-artery.pdf) and [marks and channels](https://cs.ubc.ca/~tmm/talks/vad/VAD-marks.pdf).
- **Why credible:** The standard graduate textbook in visualization; the decks are the author's own.
- **What was read:** The three decks; not the book text.

#### Design standards it sets
1. **Expressiveness and effectiveness:** magnitude channels for ordered attributes, identity channels for categorical ones; spatial position ranks highest for both.
2. **Magnitude channels, best first:** position on a common scale, unaligned position, length, angle, area, depth, luminance, then saturation, curvature, volume. **Identity channels:** spatial region, hue, motion, shape.
3. Channels also differ in discriminability (how many steps can be told apart), separability and popout.
4. **Rules of thumb:** no unjustified 3-D (occlusion, perspective distortion, illegible tilted text; 3-D is for genuinely spatial data); no unjustified 2-D; eyes beat memory, so side-by-side views beat animation through many states; function first, form next; get it right in black and white (older deck).
5. **Form basics:** proximity, alignment, repetition, contrast.
6. **Labelling:** a meaningful title, axis and pane labels, boundary ticks, a legend or label for everything plotted, readable number formats without scientific notation in most cases.

#### Checks a skill could enforce
- Fail any 3-D projection of non-spatial data.
- The primary comparison uses position on a common scale; categorical grouping uses hue or facets.
- The number of categories on a channel does not exceed its distinguishable steps.
- An animation through many states has a small-multiples alternative.
- Render in greyscale; categories that merge must also differ by position, label, shape or line style.
- Title, axis titles, pane titles and boundary ticks present; no scientific notation unless expected.
- Related items are closer together than unrelated ones; edges align.

#### Numbers worth keeping
- 7 rules of thumb (plus black and white in the 2017 list); about 10 magnitude and 4 identity channels.

### 11. Ware (2012–13): Information Visualization: Perception for Design [SECONDARY]

- **Citation:** C. Ware, *Information Visualization: Perception for Design*, 3rd ed. Read through the [publisher's page](https://shop.elsevier.com/books/information-visualization/ware/978-0-12-381464-7) and Healy ch. 1.
- **Why credible:** The standard text applying vision science to design.
- **What was read:** The publisher's description and table of contents; the guidelines themselves were not read.

#### Design standards it sets
1. Advice is stated as explicit guidelines across lightness, colour, salience, pattern, space, objects, narrative and interaction.
2. Edge contrast is stronger in luminance than in red–green colour (via Healy).

#### Checks a skill could enforce
- None verified from the book; luminance-contrast checks are in Part 4.

#### Numbers worth keeping
- More than 160 explicit guidelines (publisher page).

### 12. Kosslyn (2006): Graph Design for the Eye and Mind [SECONDARY via the author's later paper]

- **Citation:** S. M. Kosslyn et al., "PowerPoint presentation flaws and failures: a psychological analysis", Frontiers in Psychology 3:230, 2012. [Full text](https://www.frontiersin.org/articles/10.3389/fpsyg.2012.00230/full).
- **Why credible:** Peer-reviewed paper by the book's author, applying its principles to 140 real slideshows.
- **What was read:** The principles section and Studies 1–3; the 2006 book was not read.

#### Design standards it sets
1. **Eight principles:** discriminability, perceptual organization, salience, limited capacity, informative change (viewers assume any visible change means something), appropriate knowledge, compatibility (form matches meaning) and relevance.
2. **Graph rules:** lines for trends and interactions, bars for specific values; lines need a continuous x-axis; **about four perceptual units per panel at most;** label directly; labels sit next to what they name; key entries follow the display's order; inner gridlines help read precise bar values; area underestimates, so it should not carry precise quantities; hue does not signal amount, lightness does.

#### Checks a skill could enforce
- At most about 4 groups or series per panel, else facet or highlight against grey.
- Lines only when x is continuous or temporal; bars for discrete categories.
- Each label is nearest its referent; legend order matches the vertical order of the line ends.
- No change of colour, style or position between related charts unless it means something.
- Every axis title and term is in the audience's vocabulary or defined in the caption.

#### Numbers worth keeping
- 140 slideshows coded against 137 rules: every one violated discriminability and limited capacity; compatibility was violated least (31% under strict scoring).

---

## Practice books

### 13. Few (2004; 2nd ed. 2012): Show Me the Numbers [AUTHOR-SUMMARY]

- **Citation:** S. Few, *Show Me the Numbers*. Read through his white paper ["Effectively communicating numbers"](https://www.perceptualedge.com/articles/Whitepapers/Communicating_Numbers.pdf) (2005), which is based on the book, and ["Selecting the right graph for your message"](https://www.perceptualedge.com/articles/ie/the_right_graph.pdf) (2004).
- **Why credible:** The most widely used business-graphics handbook; the papers are the author's own.
- **What was read:** Both papers; not the book.

#### Design standards it sets
1. **Tables for looking up precise values; graphs when the message is the shape of the data** or a comparison of more than a few values.
2. **Seven quantitative relationships:** time series, ranking, part-to-whole, deviation, distribution, correlation, nominal comparison; a nominal comparison should usually become a ranking by sorting.
3. **Only 2-D position and line length encode quantities well;** avoid 2-D area, pies included; size and colour show that one value is bigger, not by how much.
4. **Points** replace bars when the scale does not start at zero; **lines** only along interval scales, never joining nominal categories; **bars** need zero; **boxes** for distributions.
5. **Encoding by relationship:** ranking and nominal comparison as bars (points if not from zero); time series as lines; part-to-whole as bars; stacked bars only when whole and parts both matter; deviation with a reference line; distribution as a histogram or frequency polygon; correlation as a scatterplot with a trend line. Sort descending to stress high values.
6. Time on the horizontal axis; horizontal bars for long labels or many bars; a third variable in colours that survive photocopying; a fourth in small multiples with consistent scales; no 3-D.
7. Label directly; 5 to 10 major ticks; gridlines only when precise reading is needed, and subdued; a descriptive title and notes on how to read the graph.
8. **Remove distractions:** a different colour per bar of one series invites a search for meaning that is not there; soft colours by default, bright or dark only for emphasis; emphasis by colour, border, line weight or size.
9. Binned scales must use equal intervals.

#### Checks a skill could enforce
- Apply the relationship-to-mark table: fail a line joining nominal categories, a pie used for precise comparison, stacked bars when only the parts matter.
- Bars include zero, or the chart switches to dots.
- A narrowed line or point axis is visibly non-zero in its tick labels or noted.
- A deviation chart draws its reference line; a ranking is sorted in the direction the claim needs.
- Long labels or many categories use horizontal bars; 5 to 10 major ticks.
- One colour for a single series unless one bar is deliberately highlighted; exactly the featured items carry emphasis.
- Histogram bins are equal.

#### Numbers worth keeping
- 6 design stages; 7 relationships; 2 effective quantitative attributes; 5 to 10 ticks; 3 variables per graph before small multiples; about 75% of business graphs are time series (as Few cites).

### 14. Wilke (2019): Fundamentals of Data Visualization [PRIMARY for chapters read]

- **Citation:** C. O. Wilke, *Fundamentals of Data Visualization*, O'Reilly; free online: [introduction](https://clauswilke.com/dataviz/introduction.html), [proportional ink](https://clauswilke.com/dataviz/proportional-ink.html), [visualizing proportions](https://clauswilke.com/dataviz/visualizing-proportions.html), [balance data and context](https://clauswilke.com/dataviz/balance-data-context.html), [no 3-D](https://clauswilke.com/dataviz/no-3d.html), [telling a story](https://clauswilke.com/dataviz/telling-a-story.html).
- **Why credible:** A widely used modern textbook by a working scientist; every figure is labelled good, ugly, bad or wrong.
- **What was read:** The six chapters linked.

#### Design standards it sets
1. **Triage:** ugly (aesthetic problems but clear), bad (perception problems: unclear, confusing, deceptive), wrong (mathematically incorrect). If one number is twice another, the figure must show it twice as large.
2. **Proportional ink:** shaded areas are proportional to the values; bars on linear axes start at 0; shading under a line from an arbitrary baseline misleads; log-axis bars are valid only for ratios and start at 1; amounts spanning orders of magnitude go on a log axis as dots.
3. **Proportions:** pies are good for simple fractions and small data sets, poor for comparing proportions; side-by-side bars are best for comparing fractions; stacked bars only with two segments, plus a 50% reference line for majorities.
4. **Balance data and context:** maximising data-ink applies only within reason; too busy and too sparse both fail; no frame around the whole figure; light grids at major ticks only, perpendicular to the main variable; a reference line when values are read against a baseline (an index of 100); a diagonal for paired comparisons.
5. **Gratuitous 3-D is always wrong;** use panels, size or colour, or small multiples.
6. **Tell a story:** one figure rarely tells the whole story; simplify for busy decision-makers; build up to complex figures; keep one visual language; order figures from raw data to derived quantities.

#### Checks a skill could enforce
- Triage every chart as fine, ugly, bad or wrong, and block on bad or wrong.
- Bars and filled areas start at 0 (linear) or 1 (log, ratios only); log-scale bars of amounts fail.
- Shading under a line starts at 0 or is labelled as a difference from a stated reference.
- Stacked bars with more than 2 segments compared across categories: warn and propose side-by-side bars or small multiples.
- Indexed or target-relative values have a reference line; paired comparisons a y = x line.
- At most 3 to 6 figures per story line; raw before derived.

#### Numbers worth keeping
- 1 figure for a short post, 3 to 6 for a paper, about 3 stories in an hour-long talk.

### 15. Healy (2nd ed., March 2026): Data Visualization: A Practical Introduction, ch. 1 [PRIMARY]

- **Citation:** K. Healy, *Data Visualization: A Practical Introduction*, 2nd ed., ch. 1, "Look at data". [Online](https://socviz.co/01-look-at-data.html).
- **Why credible:** A widely taught text in the social sciences; the chapter synthesizes the perception literature.
- **What was read:** Chapter 1.

#### Design standards it sets
1. **Three kinds of badness:** bad taste, bad data (good-looking graphs of flawed or selective data, which polish makes more persuasive) and bad perception.
2. Data-ink rules are useful but not sufficient: embellished charts are more memorable without being harder to read, and a minimalist box plot was the hardest to interpret, so labels, gridlines and some redundancy can help.
3. **Look at the data before trusting summaries** (Anscombe's quartet).
4. Bars generally need zero; dot plots can use the data range; pies are usually a bad idea; avoid area and 3-D; prefer position on a common scale; limit the channels used at once.
5. Software cannot force honesty; restricting an axis can be legitimate or deceptive depending on intent and labelling.

#### Checks a skill could enforce
- A raw-data plot exists before any model or summary of the same variables is charted.
- Stacked bars whose upper segments matter switch to grouped bars or facets.
- At most about 3 mapped variables per panel.
- When the claim is about a rate of change, record the chosen aspect ratio and why.
- Triage taste, data and perception separately.

#### Numbers worth keeping
- Anscombe: 4 data sets of 11 points with the same correlation of about 0.81.

### 16. Knaflic (2015): Storytelling with Data [SECONDARY / AUTHOR-SUMMARY]

- **Citation:** C. N. Knaflic, *Storytelling with Data*, Wiley. Read through the publisher's lesson list, her post ["What's the big idea?"](https://www.storytellingwithdata.com/blog/2014/02/whats-big-idea) (2014) and E. Ricks, ["Exploring data is different than explaining data"](https://www.storytellingwithdata.com/blog/2021/8/16/exploring-data-is-different-than-explaining-data) (2021).
- **Why credible:** The most widely used business data-storytelling book; the posts are from its author's team.
- **What was read:** The two posts and the publisher's description; not the book.

#### Design standards it sets
1. **Six lessons:** understand context and audience; choose the right graph; remove clutter; direct attention to what matters; apply design concepts; tell a story.
2. **The Big Idea:** one complete sentence stating your point of view and what is at stake, written before building anything, one per slide plus one overall.
3. **Exploring is not explaining:** explanatory work starts once there is a specific insight and audience; it is editorial (decide what to include), and the same chart can be kept while colour is spared for the key category and the takeaway is stated in words.

#### Checks a skill could enforce
- A one-sentence Big Idea exists before an explanatory chart is drawn, and each explanatory chart maps to one.
- The explanatory version prunes or greys what the exploratory version showed.
- Emphasis colour on at most one category, series or group.
- The title or subtitle states the takeaway.

#### Numbers worth keeping
- 6 lessons; the Big Idea's 3 components.

### 17. Schwabish (2021): Better Data Visualizations [AUTHOR-SUMMARY]

- **Citation:** J. Schwabish, *Better Data Visualizations*, Columbia University Press. Read through ["Five guidelines for better data visualizations"](https://jschwabish.substack.com/p/five-guidelines-for-better-data-visualizations) (2024) and the abstract of ["An economist's guide to visualizing data"](https://www.aeaweb.org/articles?id=10.1257/jep.28.1.209) (Journal of Economic Perspectives, 2014).
- **Why credible:** A standard practitioner book by a senior Urban Institute researcher.
- **What was read:** The 2024 post and the JEP abstract.

#### Design standards it sets
1. **Show the data,** neither too much nor too little, and make clear what to focus on.
2. **Reduce clutter:** default gridlines, ticks, labels and markers.
3. **Integrate graphics and text:** active, concise titles; annotations that explain, not just describe.
4. **Small multiples:** break a crowded chart up (50 state lines into four regional panels, or into rising, falling and flat groups).
5. **Start with grey:** draw everything in one grey, then add colour, labels and emphasis on purpose.

#### Checks a skill could enforce
- Grey first: the code renders all marks in one neutral colour, and every other colour has a recorded purpose.
- An explanatory title is a sentence with a verb that states the finding.
- A line chart with more than about 4 or 5 series is faceted or reduced to highlighted series over grey.
- Default markers, labels on every bar and heavy gridlines are removed unless needed.

#### Numbers worth keeping
- 5 guidelines.

### 18. Cairo (2016): The Truthful Art [SECONDARY]

- **Citation:** A. Cairo, *The Truthful Art*, New Riders. Read through [Cornell INFO 3312 course notes](https://info3312.infosci.cornell.edu/notes/great-viz.html) summarizing ch. 2.
- **Why credible:** A standard text by a leading data-journalism teacher.
- **What was read:** Course notes on one chapter; not the book.

#### Design standards it sets
1. **Five qualities, maximised together with trade-offs:** truthful (honest research; may simplify, must not obscure), functional (form follows the reader's task), beautiful (as part of communication), insightful and enlightening.
2. **Review questions:** does a truncated axis exaggerate, and is zero a meaningful reference; do the data support the claim, with no causation from correlation; what comparison should the reader make and does the form enable it; would rates serve better than raw counts?

#### Checks a skill could enforce
- When groups differ in size, justify raw counts instead of rates or percentages.
- No causal verbs in titles or annotations unless the design supports causation (a hand-off to study-design).
- The stated reader task (compare, trend, proportion, distribution, relationship) matches the form.

#### Numbers worth keeping
- 5 qualities.

### 19. Fung (Junk Charts): the Trifecta checkup [SECONDARY]

- **Citation:** K. Fung, Junk Charts. Read through a course page, ["How to judge visualizations"](https://jonpage.github.io/r-course/trifecta.html); the original reference page now redirects elsewhere and no archive copy could be fetched.
- **Why credible:** A long-running critique blog by a statistician; the framework is widely taught.
- **What was read:** One course page's account.

#### Design standards it sets
1. **Three questions in order:** Q, what question is the chart meant to answer; D, what do the data say about it; V, what does the visual say, and does it show the data effectively?
2. A chart is labelled by the corners it fails: weak visuals on a good question and data is type V; a polished visual on the wrong question and data is type QD.

#### Checks a skill could enforce
- Before drawing: Q written as a question; D listed (source, variables, transformations) and judged able to answer Q.
- After drawing: V judged against Q and against D; record the failure type when a chart is rejected.

#### Numbers worth keeping
- 3 corners (an eight-type classification appears in search snippets only and was not verified).

---

## Statistics papers

### 20. Gelman & Unwin (2013): Infovis and statistical graphics, different goals, different looks [PRIMARY]

- **Citation:** A. Gelman and A. Unwin, "Infovis and statistical graphics: different goals, different looks", Journal of Computational and Graphical Statistics, 2013, with discussion. [Preprint](https://sites.stat.columbia.edu/gelman/research/published/vis14.pdf) (page numbers are the preprint's).
- **Why credible:** Peer-reviewed discussion paper by two leading statisticians.
- **What was read:** The full preprint.

#### Design standards it sets
1. **Six goals in two families:** discovery (overview, scale and complexity, exploration) and communication (to self and others, telling a story, attracting attention); trying to meet all six at once is meaningless (pp. 8–9).
2. **Exploration is thousands of graphs seen by one person; presentation is a few graphs seen by thousands.** The first reader of any graph is its maker (p. 4).
3. **Do not cram into one graph what two or more show better.**
4. **Prefer repeated, standard forms** (scatterplots, time series) so attention goes to the data; conventions such as predictor on x carry part of the explanation and are broken only for very good reason (pp. 10, 25).
5. Annotations, legend, title, caption, text and headline must agree with each other (p. 10).
6. Effective graphs are comparisons to a model; when graphing a model, show the data too (p. 14).

#### Checks a skill could enforce
- Tag each chart as discovery or communication; a communication chart has one main point.
- If a chart must support two different comparisons, make two charts.
- Model charts overlay or sit beside the data they summarise.
- A non-standard form (radial, circular, novel glyph) needs a stated reason a standard form cannot meet.
- Title, caption, annotations and surrounding text make the same claim.

#### Numbers worth keeping
- 6 goals (3 discovery, 3 communication).

### 21. Gelman, Pasarica & Dodhia (2002): Let's practice what we preach, turning tables into graphs [PRIMARY]

- **Citation:** A. Gelman, C. Pasarica and R. Dodhia, "Let's practice what we preach: turning tables into graphs", The American Statistician 56(2):121–130, 2002. [PDF](https://sites.stat.columbia.edu/gelman/research/published/dodhia.pdf).
- **Why credible:** Peer-reviewed, with seven worked redesigns of published tables.
- **What was read:** Full paper.

#### Design standards it sets
1. **Numbers in a research paper are there for comparison, and graphs beat tables for that;** tables win only when exact values must be read, and graphs can beat tables even for very small data sets (Sections 1–2).
2. **Explanatory variable on x, outcome on y;** lay labelled cases out horizontally; never order axes by ID or alphabet; make several plots rather than one crammed plot; square only if both axes share a scale.
3. **Baselines focus comparisons:** zero for most plots, other meaningful nulls (an odds ratio of 1) as dotted lines.
4. Align key comparisons side by side; thin lines; no needless shading; jitter discrete values; labels on the graph, not a legend code; juxtapose many small plots.
5. **Three steps:** identify the key comparisons; show each on a small plot with comparison lines; control the graphics so small, legible plots can sit together (Section 4.2).

#### Checks a skill could enforce
- List the reader's comparisons before plotting; each must be readable within one panel (aligned, adjacent, common scale).
- Square aspect only when both axes share units and scale, then with a y = x line if relevant.
- Category order not by ID or alphabet.
- Reference lines at meaningful nulls (0 for differences, 1 for ratios).
- Estimates in a results chart carry interval bars.
- Small multiples share x across aligned panels; free y only when comparisons are within panels.

#### Numbers worth keeping
- The journal issue studied had 72 figures and 60 tables; 7 worked examples; their redraws show ±1 standard error.

### 22. Kastellec & Leoni (2007): Using graphs instead of tables in political science [ABSTRACT]

- **Citation:** J. P. Kastellec and E. L. Leoni, "Using graphs instead of tables in political science", Perspectives on Politics 5(4):755–771, 2007. [Publisher page](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S1537592707072209).
- **Why credible:** Peer-reviewed; widely cited for coefficient plots.
- **What was read:** Abstract and references; the full text was blocked.

#### Design standards it sets
1. Leading journals strongly prefer tables, yet graphs make presentation clearer and correct inference easier; regression tables convert to graphs that put point estimates and confidence intervals first.

#### Checks a skill could enforce
- Model results meant for comparison are a coefficient plot (dot and interval), not a table, unless exact values are the point.

#### Numbers worth keeping
- None verified beyond the citation.

---

## Process frameworks

### 23. Munzner (2009): A nested model for visualization design and validation [PRIMARY]

- **Citation:** T. Munzner, "A nested model for visualization design and validation", IEEE TVCG (InfoVis 2009). [PDF](https://www.cs.ubc.ca/labs/imager/tr/2009/NestedModel/NestedModel.pdf).
- **Why credible:** Peer-reviewed and among the most cited visualization process papers.
- **What was read:** Full paper.

#### Design standards it sets
1. **Four nested levels:** characterise the domain problem; abstract it into tasks and data types; design the encoding and interaction; design the algorithm. Each level's output feeds the next, so a poor abstraction cannot be rescued by a perfect encoding (Section 2).
2. **Four threats:** wrong problem, wrong abstraction, wrong encoding, wrong algorithm.
3. **Validate each level with the right evidence:** an encoding is justified against perceptual principles and expert review (immediate) and tested with studies or a discussion of result images, strongest when it says explicitly what the reader should see (downstream). Validating at the wrong level is a mismatch (Section 3).
4. Designers often skip the problem, assume the first abstraction and jump to encoding; abstraction is the most neglected level.

#### Checks a skill could enforce
- The chart spec records in order: question, abstract task and data types, encoding, implementation; a missing upstream entry blocks the chart.
- Each encoding choice cites the principle it follows.
- Write what the reader should see in the rendered image, then check the image shows it.

#### Numbers worth keeping
- 4 levels, 4 threats.

### 24. Brehmer & Munzner (2013): A multi-level typology of abstract visualization tasks [PRIMARY]

- **Citation:** M. Brehmer and T. Munzner, "A multi-level typology of abstract visualization tasks", IEEE TVCG (InfoVis 2013). [PDF](https://www.cs.ubc.ca/labs/imager/tr/2013/MultiLevelTaskTypology/brehmer_infovis13.pdf).
- **Why credible:** Peer-reviewed; the standard task vocabulary in the field.
- **What was read:** Full paper.

#### Design standards it sets
1. **Describe every task by why, how and what,** why first.
2. **Why:** present, discover or enjoy; search (lookup, locate, browse, explore); query (identify one target, compare several, summarise all).
3. **How:** encode, manipulate, introduce (annotate, derive, record).
4. **What:** state each task's inputs and outputs so tasks can be chained.

#### Checks a skill could enforce
- Each chart's purpose is present or discover plus a query verb (identify, compare, summarise); a present chart names the single comparison or summary it supports.
- Derived data and annotations made during exploration are recorded, so explanatory charts can cite them.

#### Numbers worth keeping
- 3 consume goals, 4 search types, 3 query types.

### 25. Sedlmair, Meyer & Munzner (2012): Design study methodology [PRIMARY]

- **Citation:** M. Sedlmair, M. Meyer and T. Munzner, "Design study methodology: reflections from the trenches and the stacks", IEEE TVCG (InfoVis 2012). [PDF](https://www.cs.ubc.ca/labs/imager/tr/2012/dsm/dsm.pdf).
- **Why credible:** Peer-reviewed; distilled from 21 design studies.
- **What was read:** Full paper.

#### Design standards it sets
1. **Design is generating and validating alternatives:** identify requirements, generate many solutions, select the best; filter a broad consideration space with principles into a narrow proposal space; aim to satisfice, since a small consideration space risks settling for an acceptable design and missing a good one (Section 4.2.2).
2. **Pitfalls:** jumping in before understanding the problem; too little attention to abstraction; too few alternatives and early commitment; insisting on a favourite technique; slow prototyping (the longer you code, the harder it is to throw away); expert praise is necessary but not sufficient.

#### Checks a skill could enforce
- At least 2 or 3 candidate encodings rendered for each explanatory chart, with the choice and a one-line reason for each rejection logged.
- Candidates are quick default renders before any polish.
- The agent does not default to its usual chart without comparing an alternative.

#### Numbers worth keeping
- 21 design studies; 9 stages; 32 pitfalls.

### 26. Roberts, Headleand & Ritsos (2016): Five design-sheets [AUTHOR-SUMMARY]

- **Citation:** J. C. Roberts, C. Headleand and P. D. Ritsos, Five Design-Sheets methodology (IEEE TVCG 2016; book 2017). Read through the authors' [one-page overview](https://fds-design.github.io/assets/The-Five-Design-Sheet-Methodology.pdf).
- **Why credible:** Peer-reviewed method used in teaching; the overview is the authors' own.
- **What was read:** The overview; the paper exceeded the fetch limit.

#### Design standards it sets
1. **Five sheets:** one for ideas (generate, filter, categorise, combine, question); three alternative designs (layout, focus, information, operations, discussion); one realisation with full detail.
2. Low-fidelity sketching maximises the number of refinements before committing to code.

#### Checks a skill could enforce
- An explanatory chart passes through an idea list, a filter, three alternatives each with layout, focus, information, reader action and pros and cons, then one realisation.

#### Numbers worth keeping
- 5 sheets of 5 parts; 3 alternatives.

### 27. Muth (2017): What questions to ask when creating charts [PRIMARY]

- **Citation:** L. C. Muth, ["What questions to ask when creating charts"](https://www.datawrapper.de/blog/better-charts), Datawrapper blog, 15 November 2017.
- **Why credible:** A practitioner process from the team behind a widely used newsroom charting tool.
- **What was read:** Full post.

#### Design standards it sets
1. **Three steps in a fixed order, because a change upstream forces changes downstream.** Define the point: the one thing readers should remember, written as a headline hypothesis the chart will prove. Emphasise it: pick the chart type, research and clean the data, add comparison data chosen by the point, return to the first step if the data do not support it, highlight in colour against grey, annotate to answer "why". Explain it: a precise title and description (what, units, scope, period), a label next to every element, always a source.

#### Checks a skill could enforce
- A headline claim exists before styling, and the plotted data support it, or the work returns to step one.
- A single-series explanatory chart includes at least one comparison series or reference value.
- The description states measure, unit, scope and period; every element is labelled near itself; a source line exists.

#### Numbers worth keeping
- 3 steps.

---

## Exploratory versus explanatory

**The canon separates the two modes by audience and purpose, not by chart type.** Exploration is many quick graphs for one viewer, judged by whether they check the data or reveal something unexpected; explanation is a few careful graphs for many readers, judged by whether one point gets across ([Gelman & Unwin](https://sites.stat.columbia.edu/gelman/research/published/vis14.pdf), pp. 4, 9; [Tukey preface](https://rewberl.github.io/nr592/resources/tukey1977preface.pdf), pp. v–vi). Brehmer & Munzner treat present and discover as distinct goals and count recorded derived data as a real output. Storytelling with Data treats explanation as editorial: the chart type and data often stay while emphasis, words and the call to action change ([Ricks 2021](https://www.storytellingwithdata.com/blog/2021/8/16/exploring-data-is-different-than-explaining-data)). Healy's warning applies to both modes: the main audience is often yourself, and good looks do not stop you fooling yourself ([ch. 1](https://socviz.co/01-look-at-data.html)). Gelman, Pasarica & Dodhia keep published graphs deliberately simple while exploratory work uses colour, linked and trellis plots.

The skill should therefore run one pipeline with two gate lists and a promotion gate between them:

- **Exploratory charts** pass integrity (correct axes, units and scales, no distortion) and coverage: a raw-data view before summaries; distribution and outlier views; a residual view after any fit; re-expression of skewed data; overplotting handled; at least two bin widths or scales. Each records what was expected and whether anything unexpected appeared. Styling can stay at library defaults, except deliberately poor ones such as the 30-bin histogram.
- **Promotion gate:** the finding is one sentence with a point of view; it survives one layer deeper, a second scale or bin width, and a shuffled or null comparison when a pattern is claimed; its provenance (data, transforms, exploratory chart) is recorded; the chart is pruned to the comparison that supports the sentence. Edit the exploratory chart rather than redrawing from scratch.
- **Explanatory charts** then run the full merged process below.

No source gives a number for how many exploratory views are enough, so the skill needs a coverage list rather than a count.

---

## Synthesis

### Standards that recur across the canon

Counts are sources among the 27 in this part that state the rule or a direct instance of it; sources read through someone else's summary count once, under the original author.

| # | Rule, phrased as a check | Sources | Count |
|---|---|---|---|
| R1 | A written question and list of comparisons exists before drawing | Few, Muth, Gelman et al. 2002, Fung, Munzner 2009, Brehmer & Munzner, Sedlmair et al., Knaflic, Cairo, Wilke, Kosslyn, Gelman & Unwin, Munzner VAD | 13 |
| R2 | The key quantity is on position along a common scale or length from zero; area, angle, volume and colour are not used for values to compare | Mackinlay, Munzner VAD, Cleveland, Healy, Few, Wilke, Kosslyn, Bertin, Wickham | 9 |
| R7 | Non-data ink and default clutter are removed, stopping where reading needs context | Tufte, Cleveland, Few, Wilke (qualified), Schwabish, Knaflic, Gelman et al. 2002, Kosslyn, Healy (qualified) | 9 |
| R8 | What reading needs stays: title, axis titles with units, labels, reference lines, explanations, source | Tufte, Few, Munzner VAD, Muth, Wilke, Healy, Schwabish, Ehrenberg, Gelman & Unwin | 9 |
| R11 | Crowded displays become small multiples with consistent scales, not more series, 3-D or animation | Tufte, Few, Gelman et al. 2002, Gelman & Unwin, Wickham, Wilke, Munzner VAD, Schwabish | 8 |
| R6 | Visual size is proportional to the data (lie factor near 1, area carries value, no extra dimensions) | Tufte, Wilke, Healy, Few, Kosslyn, Munzner VAD, Cairo | 7 |
| R14 | The point is stated in words on or beside the chart | Muth, Schwabish, Knaflic, Tufte, Ehrenberg, Gelman & Unwin, Wilke | 7 |
| R18 | Compared items sit side by side on a common scale, with the reference they are judged against drawn | Gelman et al. 2002, Ehrenberg, Few, Muth, Wilke, Munzner VAD, Tufte | 7 |
| R3 | Each channel matches its data type; lines only across an ordered x | Mackinlay, Munzner VAD, Bertin, Few, Kosslyn, Healy | 6 |
| R5 | Bars and areas start at zero (log ratio bars at 1); a narrowed range only for points and lines, and visibly | Wilke, Few, Healy, Tufte, Gelman et al. 2002, Cairo | 6 |
| R13 | Only what matters is emphasised; grey first, colour on purpose | Few, Knaflic, Muth, Schwabish, Kosslyn, Cleveland | 6 |
| R15 | Alternatives compared and the design iterated before committing | Cleveland, Sedlmair et al., Five Design-Sheets, Wickham, Tukey, Munzner 2009 | 6 |
| R17 | Tables for lookup and exact values; graphs for patterns and comparisons | Few, Ehrenberg, Tukey, Tufte, Gelman et al. 2002, Kastellec & Leoni | 6 |
| R19 | One visual language across panels and figures | Wilke, Kosslyn, Few, Wickham, Tufte, Munzner VAD | 6 |
| R23 | The aspect ratio is chosen on purpose and recorded | Cleveland, Tufte, Gelman et al. 2002, Healy, Talbot et al. 2011, Wickham | 6 |
| R9 | Series and points labelled directly rather than through a legend | Tufte, Few, Gelman et al. 2002, Kosslyn, Muth | 5 |
| R12 | No 3-D for non-spatial data | Munzner VAD, Wilke, Healy, Few, Tufte | 5 |
| R16 | Raw data plotted before or alongside summaries and models | Healy, Tukey, Gelman & Unwin, Wickham, Wilke | 5 |
| R10 | Categories ordered by value or natural order, never alphabet or ID | Wickham, Gelman et al. 2002, Ehrenberg, Few | 4 |
| R4 | The most important variable gets the best channel; the items compared most sit together | Mackinlay, Few, Gelman et al. 2002 | 3 |
| R20 | Displayed numbers rounded to about 2 effective digits and plainly formatted | Ehrenberg, Munzner VAD, Tufte | 3 |
| R21 | Conventions kept: time and predictors on x, outcome on y | Few, Gelman et al. 2002, Gelman & Unwin | 3 |
| R22 | The chart works without colour (redundant encoding, greyscale test) | Munzner (2017 list), Few, Wickham | 3 |

R1, R2, R7, R8 and R11 are the near-universal core. R4, R20, R21 and R22 rest on few sources but are cheap to check and uncontested. **Most canonical rules can be checked on the chart specification without looking at pixels** (channel against type, zero baseline, category order, mapped variables and series per panel, 3-D or polar, shared facet scales, labelled transforms, presence of title, units and source). Pixel checks are needed for label overlap and legibility, the perceived proportion of area marks, greyscale separation and clutter.

The canon offers few hard numbers: lie factor 0.95 to 1.05; at most 3 mapped variables per panel (Wickham); about 4 perceptual units per panel (Kosslyn); 5 to 10 ticks (Few); 2 effective digits (Ehrenberg); banking near 45° (disputed); 3 to 6 figures per story line (Wilke); about 20 numbers or fewer as a table (Tufte, via lecture notes). Everything else is a yes/no judgement the agent must record.

### Where the canon disagrees, with a proposed default

The defaults are proposals for the skill, not canonical rules.

| Topic | Positions | Proposed default |
|---|---|---|
| C1. How much ink to strip | Tufte: maximise data-ink. Wilke and Healy: within reason; context and redundancy help; embellished charts were recalled better without being harder to read (Bateman 2010, as relayed). Gelman & Unwin: attracting attention is a legitimate goal for some audiences | Strip non-data ink; keep labels, a light grid, reference lines and annotations; decoration only if it encodes data |
| C2. Pies | Few, Healy, Wickham, Kosslyn, Mackinlay, Munzner against; Wilke: fine for simple fractions and very small data. Both sides agree on the condition: one whole, few parts, no precise comparison | Bars by default; a pie only for one whole with very few parts and simple fractions ("2 to 3 parts" is an inference; the canon gives no number) |
| C2. Stacked bars | Few: only when whole and parts both matter. Wilke: only two segments. Healy: only the bottom series reads well | Side-by-side bars or facets; stacked only for two segments or when the total is the point |
| C3. Zero baseline | Agreed for bars and areas; split for points and lines; Gelman et al. use zero in most plots because absolute magnitude matters | Rule by mark type; a narrowed range must be obvious in the tick labels or marked |
| C4. Banking to 45° | Cleveland and Tufte for; Heer & Agrawala and Talbot et al. revise the method (arc-length banking as the default) | Soft check: record the ratio, warn on extremes, and for slope claims compare two ratios |
| C5. Frames, ticks, grids | Cleveland: framed box, outward ticks. Wilke: open panel, light grid. Few: grids mostly vestigial | One house style everywhere: open panel, light or no grid perpendicular to the main comparison, few ticks |
| C5. Legends | Most: direct labels. Cleveland: key outside the data region | Direct labels; a legend only when labels collide, outside the data and in data order |
| C6. Density | Tufte: dense. Wilke, Kosslyn, Wickham, Gelman & Unwin: simple panels | Dense figure, simple panels: small multiples |
| C7. Tables or graphs | Tukey and Ehrenberg lean to tables for numbers; Gelman et al. and Kastellec & Leoni to graphs | Decide by reader task: lookup gets a table, comparison a graph, both when needed |
| C8. Standard or novel forms | Statisticians: standard forms. Designers: novelty can win attention | Standard form by default; a novel form needs a stated reason and stronger annotation |
| C9. Animation | Munzner: eyes beat memory; a cited lab study found animation the least effective way to show trends | Static small multiples; animation only for a two-state transition or a guided story |

Almost every disagreement dissolves once the rule is conditioned on the mark type (length and area against position), the goal (explore against explain, look up against see a pattern) and the audience. Where the canon splits on taste (frames, tick direction, grids), consistency is itself a canonical rule, so the skill should pick one house default and apply it everywhere.

### The process frameworks line up

Twelve frameworks were compared: Munzner's nested model, Brehmer & Munzner's task typology, Sedlmair et al.'s design-study stages, Five Design-Sheets, Few's six stages, Gelman et al.'s three steps, Muth's three steps, Storytelling with Data's lessons, Fung's Trifecta, Schwabish's grey-first build, the review rubrics (Wilke, Healy, Cairo, Kosslyn, Ehrenberg, Frees) and the exploratory loops (Tukey, Wickham, Cleveland, Tufte). They share one spine: **purpose and question, then data and abstraction, then encoding, then refinement and explanation, then validation.** Trifecta's Q matches Munzner's domain level, Brehmer & Munzner's "why", Few's first stage and Muth's first step; D matches abstraction; V matches encoding, the remaining objects, emphasis and explanation.

**Five gates recur, and each can be a written record an agent must produce:**

1. A written question, comparison list or one-sentence point exists before anything is drawn.
2. A data-support check sends the work back to the question when the data do not back it (Muth).
3. Two or three alternatives are considered before committing (Sedlmair et al.; Five Design-Sheets).
4. A written statement of what the reader should see is checked against the render (Munzner 2009).
5. A review names the step that broke, so that step is redone (Trifecta failure types; Munzner's cascade).

No framework gives numeric pass marks for its gates; they are yes/no judgements, which is why the agent should write each down. A gate passes when its artefact exists and the check against the render passes. **When a review fails, restart at the earliest broken step, not at the styling; once a candidate passes every gate, stop polishing** (Sedlmair et al.'s satisficing).

### A merged process, with the record each step ends on

**E** marks steps also required for exploratory charts.

0. **Mode and audience. E.** Tag the chart exploratory or explanatory, name the audience, record the goal (discover, or present with identify, compare or summarise).
1. **Question and comparisons. E** for the question. The question and comparison list exist; explanatory charts add a one-sentence point with a point of view.
2. **Data and abstraction. E.** Each variable has a type, unit and any transform (rate against count, deflated money, log for ratios or skew); a raw or distribution view has been looked at; the data-support check passes or the point is revised.
3. **Table, graph or both.** By reader task; a table then follows Ehrenberg's six rules.
4. **Encoding. E** in quick form. A mapping table (variable, channel, reason) with the key comparison on position or length from zero and channels matched to types; for explanatory charts, 2 or 3 cheap candidate renders compared and rejections logged.
5. **Layout. E.** At most 3 mapped variables and about 4 series or groups per panel, otherwise facets or highlight against grey; time or predictor on x; long labels on horizontal bars; categories ordered by value; compared items adjacent and aligned.
6. **Scales and integrity. E.** Bars and areas from 0 (log ratios from 1); any narrowed range visible; lie factor 0.95 to 1.05; no 3-D, no polar without a reason; transforms labelled; money deflated or explained; aspect ratio recorded; no data on axis lines.
7. **Economy.** A grey-first render; every non-data element justified; light or no grid; no frame around the figure; 5 to 10 ticks on quantitative axes; about 2 effective digits.
8. **Labels and explanation.** A title that is a claim (explanatory) or description (exploratory); measure, unit, scope and period stated; direct labels; reference lines wherever a comparison needs them; annotations that answer why; a source.
9. **Emphasis.** Only the element named in the title is emphasised; the rest is context grey; the emphasis survives greyscale.
10. **Review.** The "reader should see" sentence matches the render and a 1 to 3 sentence summary makes the pattern and exceptions obvious at a glance; Trifecta judged, with failures sent back to the named step; Wilke's triage blocks on bad or wrong; rule checks (panel load, overplotting, alphabetical order, polar, greyscale, legible non-overlapping labels); for exploratory charts, any claimed pattern survives a second scale and vanishes in shuffled versions; then stop.
11. **Across a report.** One point per figure; raw before derived; complex figures built up; one visual language; figure count fitting the medium; title, caption and body making the same claim; each explanatory figure citing its exploratory record.

## Not read

- **Books read only through summaries, articles or slides:** Tufte (all volumes; through Stasko's and Joshi's lecture notes and Healy; *Beautiful Evidence* only through the sparkline essay; range frames and the lie-factor band's page unverified); Bertin (through Roth and Mackinlay); Cleveland's *Elements* (a seminar summary, a handout and citations; his zero, log and scale-break rules unverified) and *Visualizing Data* (only through Wickham and Talbot); Wilkinson (through Wickham); Munzner's *VAD* (slide decks only); Ware (publisher page only; the guidelines were not read); Kosslyn 2006 (through the 2012 paper); Few's *Show Me the Numbers* (two articles); Knaflic (publisher page and two posts); Schwabish (a 2024 post; his JEP article abstract only); Cairo (course notes only).
- **Read in part or abstract only:** Fung's Trifecta (original page redirects; no archive copy; the eight failure types seen only in a snippet); Kastellec & Leoni 2007 (abstract and references); Roberts et al.'s Five Design-Sheets paper (over the fetch limit; overview only); Talbot, Gerth & Hanrahan 2011 (abstract and introduction); Talbot et al. 2012 (snippet only; covered in Part 1); Healy (ch. 1 only); Wilke (six chapters); Tukey's *EDA* (preface only) and Tukey 1993 (only as quoted); Gelman & Unwin (preprint only, not the discussants); Frees ch. 21 (used only for two communication checks).
- **Studies cited only through other authors in this part:** Cleveland & McGill 1984 (not obtained in Part 1 either), Heer & Bostock 2010 and Heer & Agrawala 2006 (both read directly in Part 1), Bateman et al. 2010, Borkin et al. 2013, Anderson et al. 2011, Robertson et al. 2008, and Stone's "Get it right in black and white" (2010).
- **Pages that failed:** a TUGboat article page (403) and a Vienna university lecture PDF (over the fetch limit).

---

# Part 3

## Practitioner style guides and chart choosers

Scope: newsroom, statistical-agency and design-system chart style guides, academic "ten rules" papers, and chart choosers, read 7–8 December 2026. Every rule was read in the source named unless marked as read through a summarising fetch tool ("via fetch summary") or as an inference. Each guide's own colour rules are recorded here; colour science is in Part 4, titles and deception research in Part 5.

**The public guides that set real numbers are few:** the ONS service manual (pixel-level type, stroke and colour specifications plus counts for gridlines, colours, panels, title words and annotation length), the Urban Institute guide (type sizes, widths, palettes, series caps), the Economist's 2017 guide (widths, point sizes, strokes, colour order) and the BBC's bbplot theme (sizes, colours, export size, baseline). The rest mostly set qualitative rules with a few caps. **The rules they share are simple and checkable:** bars from zero; units and source always present; a message title over a descriptive subtitle; direct labels; one highlight colour against grey; sorted bars; light value-axis gridlines with an emphasised zero line; shared scales in small multiples; no 3-D; no rotated text; and caps of about 4 or 5 on series and colours.

---

## Newsroom guides

### 1. Financial Times (2016–2019): Visual Vocabulary

- **Citation:** Financial Times, [Visual Vocabulary poster](https://github.com/Financial-Times/chart-doctor/blob/main/visual-vocabulary/Visual-vocabulary-en.pdf) (CC BY-SA 4.0; credits Alan Smith and colleagues; inspired by Schwabish and Ribecca's Graphic Continuum) and [repository README](https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary), last commit March 2024.
- **Why credible:** The most widely copied newsroom chart chooser; no public FT house style sheet was found, so the poster is a chooser with rules embedded.
- **What was read:** The poster and README.

#### Design standards it sets
1. **Choose the chart by the data relationship that matters most in the story,** from nine families: deviation, correlation, ranking, distribution, change over time, magnitude, part-to-whole, spatial, flow. The poster says it is neither exhaustive nor a wizard.
2. **Columns and bars must always start at zero;** a lollipop need not, though zero is preferable.
3. Lines are the standard for time series; columns over time work best with one series; paired columns get hard beyond 2 series; frequency polygons are best kept to 3 or 4 datasets (the poster's only line-count number).
4. Stacked charts are hard to read with more than a few components; area charts need care; pies make segment sizes hard to compare.
5. Slope charts only when the data reduce to 2 or 3 points; pictograms only with whole numbers.
6. **Choropleths show rates, not totals;** proportional symbols for totals.
7. Readers assume causation from correlation unless told otherwise; highlight the points of interest in rankings.
8. A line-plus-column chart (amount as columns, rate as a line) is listed as legitimate, with links to "be careful with dual axes" readings.

#### Checks a skill could enforce
- Bar, column and area value axes include 0; lollipop and dot axes may be cropped.
- Line or frequency-polygon charts with more than 4 series, grouped bars with more than 2, and columns over time with more than 1 series are flagged.
- A choropleth of raw counts, or a pictogram with fractional units, is flagged.
- Audit the choice by asking which of the nine relationships the title claims and whether the chart sits in that family.

#### Numbers worth keeping
- 9 families; lines best at 3 to 4 series; paired columns at most 2 series; slope charts 2 to 3 points.

### 2. The Economist (2017): visual style guide, version 1.2

- **Citation:** The Economist, "Visual styleguide, version 1.2", 4 May 2017, 25 pages, read through a [Wayback Machine copy](https://web.archive.org/web/2019/https://design-system.economist.com/documents/CHARTstyleguide_20170505.pdf); the original URL now redirects.
- **Why credible:** The full house specification of one of the most respected newsroom chart desks; nine years old, so the current style may differ.
- **What was read:** The full PDF.

#### Design standards it sets
1. **Anatomy:** a short headline (a claim or pun) over a descriptive subtitle; units and date on a smaller second line where possible; source at 75% black; white background; y-axis numbers on the right (pp. 3, 6).
2. **Leader charts are simplified,** with minimal gridlines and tick labels, for a clear overall message rather than every value (p. 8).
3. **Colour:** a nine-colour chart palette, each colour with an equal-lightness six-step scale; a fixed order for 1 to 6 lines; a high-contrast alternative set (pp. 11–15).
4. Thermometer (dot range) charts: the tool plots up to 6 colours, but more than 4 categories probably means a rethink (p. 17).
5. Stacked bars: grey for "other" or "don't know"; with few categories, label each segment and drop the ticks (p. 14).
6. Scatterplots: units on the axis labels; black only for the zero baseline; a highlight dot labels outliers; 50% opacity bubbles (p. 18).
7. **Pies and doughnuts with caution;** probably a stacked bar beyond 4 categories (p. 20).
8. **Double scales can confuse or mislead:** align the zero lines, do not mix disparate measures to force a visual correlation, colour each axis like its series, otherwise split into panels or index (p. 21).
9. **Never break the scale on bar or column charts;** use a thermometer chart instead. Breaks are allowed on lines, thermometers and scatters (p. 25).

#### Checks a skill could enforce
- Bar and column value axes start at 0 and are never broken.
- More than 4 categories in a thermometer chart, pie or stacked bar is flagged.
- "Other" and "don't know" are grey.
- The zero baseline is darker than the gridlines, and nothing else uses its style.
- Dual axes have aligned zeros, comparable proportional ranges and axis labels coloured like their series.
- Units and period appear in the subtitle or axis labels, not only in the source.

#### Numbers worth keeping
- Widths 160, 332 and 504 pt (web 290 and 595 px).
- Print type: headline 9.5 pt, subtitle 8 pt, labels 7.5 pt, axis labels 7 pt, source 6.5 pt.
- Gridlines 0.5 pt; ticks 0.4 pt; 24 pt between panels.
- 1 to 6 line colours in fixed order; 4 categories as the practical maximum for thermometers, pies and stacked bars.

### 3. Leo (2019): Mistakes, we've drawn a few

- **Citation:** S. Leo, ["Mistakes, we've drawn a few"](https://medium.economist.com/mistakes-weve-drawn-a-few-8cdd8a42d368), The Economist on Medium, 27 March 2019, read through a Wayback copy.
- **Why credible:** A newsroom auditing its own published charts (it publishes about 40 a week), with before-and-after redesigns.
- **What was read:** The full post.

#### Design standards it sets
1. **Show every bar in full;** truncating the bar of interest hid its size and inflated the others.
2. **Dual axes: check that both scales show comparable proportional change** (her example fell 3 units on each axis, 14% on one and 7% on the other); if two series track each other suspiciously closely, check the scales.
3. Noisy polls joined by a line look erratic; plot points with a smoothed trend. A line chart not starting at zero should leave space below its lowest point (she cites Francis Gagnon's rule of at least a third of the plot height).
4. A dual-axis chart mixing an all-negative and an all-positive series should be split into two charts.
5. **A change of colour implies a change of category;** keep one colour and pick out items with opacity and type weight.
6. Keep only the series the text mentions and pool the rest into "Others"; if the data cannot fit, cut them or show an average.

#### Checks a skill could enforce
- Every bar drawn in full.
- A non-zero line chart leaves at least about a third of the plot height free below the lowest point.
- Compute the percentage change each dual axis spans and flag a large mismatch.
- Flag a colour difference without a category difference.
- Highlighted series match what the text discusses; the rest are pooled or greyed.

#### Numbers worth keeping
- At least 33% free space below a truncated line (Gagnon, as cited); about 40 charts a week.

### 4. BBC Visual and Data Journalism (2019): bbplot and the R cookbook

- **Citation:** BBC, [bbplot `bbc_style.R`](https://github.com/bbc/bbplot/blob/master/R/bbc_style.R), [`finalise_plot.R`](https://github.com/bbc/bbplot/blob/master/R/finalise_plot.R) and the [R cookbook](https://bbc.github.io/rcookbook/) (last commits early 2019).
- **Why credible:** The BBC data team's published production theme, as code.
- **What was read:** The theme and footer source code in full and the cookbook source.

#### Design standards it sets
1. **Theme:** Helvetica; title 28 bold; subtitle 22; legend on top, left-aligned, untitled; no axis titles, ticks or axis lines; major y gridlines only, light grey; no minor or x gridlines; blank background; left-aligned facet titles.
2. **Footer:** a full-width rule, "Source:" at bottom left, logo at bottom right; default export 640 × 450 px.
3. **A heavier, darker zero baseline on every line, bar, histogram and area chart.**
4. **Titles are short claims; subtitles state the measure and period;** units go on the last tick label instead of an axis title.
5. **Label data directly;** a remaining legend is reversed to match stacked bar order.
6. Horizontal bars switch to vertical gridlines; **small multiples share the y scale** unless a free scale is needed.
7. Thousands separators, a "%" suffix and "2bn"-style abbreviations on ticks.

#### Checks a skill could enforce
- Title and subtitle present and left-aligned; no axis titles, with units in the subtitle or tick labels.
- Exactly one family of gridlines (y for columns and lines, x for horizontal bars); no minor gridlines, ticks or axis lines.
- Zero baseline present and heavier than the gridlines.
- Legend on top or absent; source at bottom left.
- Facets share the y scale unless a free scale is justified.

#### Numbers worth keeping
- Title 28, subtitle 22, axis and legend text 18, source 16 (ggplot points); export 640 × 450 px; gridline #cbcbcb; baseline #333333 at size 1.

### 5. Urban Institute (2025): Data Visualization Style Guide

- **Citation:** Urban Institute, [Data Visualization Style Guide](https://urbaninstitute.github.io/graphics-styleguide/), last updated 27 August 2025.
- **Why credible:** A current, detailed public guide from a policy research institute, with numbers for type, widths, palettes and caps.
- **What was read:** The full page, via fetch summary.

#### Design standards it sets
1. **Chart parts:** short, left-aligned, active titles that draw a conclusion where possible; the unit once, in the subtitle or y-axis label; the subtitle carries period, frequency, units and geography; every figure has a source; notes define acronyms; asterisks only for significance.
2. **Legend** on top in data order; prefer direct labels; data labels next to their data in the chart's units.
3. **Colour:** cyan, grey and black as main colours; yellow and magenta for highlights; no blue-and-pink for sex; eight groups is too many; diverging palettes have a labelled centre; the same colour for the same group across charts; text contrast to WCAG AA (4.5:1, 3:1 large).
4. **Absolutes:** bars from zero; no dual axes except unit conversions and Pareto charts; pies under 5 slices; avoid 7 or more categories or series; no 3-D; log scales with care; small multiples share type, size and scale; reference lines at exact positions.
5. **By chart type:** bar width about twice the gap; one colour for one variable; drop the value axis when bars carry labels; right-align horizontal bar labels; at most 5 or 6 stacked series and 5 or 6 lines; thin grey context lines under a thicker coloured highlight; slope charts two points; sparklines mark first, last, high or low; pies clockwise from 12 o'clock, largest first; waffles 10 × 10; bubbles sized by area; box plots define their whiskers.
6. Alt text for web charts, about 160 characters.

#### Checks a skill could enforce
- Bar and area value axes at 0; at most 6 lines or stacked series; pies under 5 slices; 7 or more categories flagged.
- A legend sits above the plot in data order.
- The unit is stated exactly once.
- Horizontal bar labels right-aligned; bars about twice as wide as gaps.
- At most 2 dots per row in a dot plot; waffles have 100 cells; bubbles scale by area.

#### Numbers worth keeping
- Title 12 pt (20 px web); subtitle 10 pt (16 px); legend 9.5 pt (14 px); axis and data labels 8.5 pt (12 px); source and notes 8 pt (11 px).
- Full width 760 px or 6.25 in; half width 3.13 in.
- Caps: lines 5 to 6; stacked 5 to 6; pies under 5; categories under 7.

---

## Statistical-agency and society guides

### 6. Office for National Statistics (undated): Service Manual, data visualisation

- **Citation:** ONS Service Manual, [data visualisation](https://service-manual.ons.gov.uk/data-visualisation): [chart text](https://service-manual.ons.gov.uk/data-visualisation/guidance/chart-text), [axes and gridlines](https://service-manual.ons.gov.uk/data-visualisation/guidance/axes-and-gridlines), [annotations](https://service-manual.ons.gov.uk/data-visualisation/guidance/annotations), [ordering](https://service-manual.ons.gov.uk/data-visualisation/guidance/ordering-in-charts), [typography](https://service-manual.ons.gov.uk/data-visualisation/build-specifications/typography), [chart elements](https://service-manual.ons.gov.uk/data-visualisation/build-specifications/chart-elements), [colours](https://service-manual.ons.gov.uk/data-visualisation/colours/using-colours-in-charts), [line](https://service-manual.ons.gov.uk/data-visualisation/chart-types/line-chart), [bar](https://service-manual.ons.gov.uk/data-visualisation/chart-types/bar-charts), [pie](https://service-manual.ons.gov.uk/data-visualisation/chart-types/pie-and-doughnut-charts) and [small multiples](https://service-manual.ons.gov.uk/data-visualisation/chart-types/small-multiple-charts). No update dates; some pages marked beta.
- **Why credible:** The UK national statistics office's production manual; **the most numerically complete public guide found.**
- **What was read:** The eleven pages listed, via fetch summary.

#### Design standards it sets
1. **Titles:** 15 words or fewer, front-loaded, active, sentence case, describing the main trend; **if the trend in the title is not the most prominent visual trend, change the data or the chart.**
2. **Subtitles:** measure, geography and period, in that order, not repeating the title. A source line directly after the chart; short chart-specific footnotes.
3. **Units:** axis titles carry the unit; % and currency symbols on tick labels; four-digit years.
4. **Axes:** bar and area charts always start at zero; lines and scatterplots may start above zero, but at zero if the trend stays clear; leave a quarter to a third of the chart between the axis start and the lowest point; with negative values, a gridline above and below zero; the same scale for comparable charts; no log scales except odds ratios; avoid dual axes; time left to right.
5. **Gridlines:** on every numeric axis except time axes; none on categorical axes; zero emphasised (100 on index charts); round intervals; every gridline labelled; no minor gridlines.
6. **Annotations:** about 50 characters, one sentence, close to the data; essential information also in the main text.
7. **Ordering:** by value, highest first, never alphabetical unless the order is natural; totals first, "other" last; stacked segments in the same order in every bar; small multiples in one chosen order kept across sets.
8. **Colour:** one colour when there are no categories; always five or fewer categorical colours; never reuse a colour within a chart; orange highlight with grey for less important categories; chart colours at 3:1 contrast; the same colour for the same category across a release.
9. **Lines:** markers only for few points or irregular intervals; gaps for missing data; stepped lines for discrete changes; 5 points or fewer suggests columns; add context lines (average, previous year).
10. **Bars** horizontal by default, columns for time; always from zero, a dot plot if a non-zero start is needed; largest first.
11. **Pies:** ideally 3 or 4 slices, never more than 6; clockwise from 12 o'clock; never for rates, incomplete wholes or totals over 100%; never compare several pies.
12. **Small multiples:** the same scales in every panel (index the data if magnitudes differ); 12 panels or fewer; context in every panel; annotation only on the first.

#### Checks a skill could enforce
- Title of 15 words or fewer; subtitle with measure, place and period; source line present.
- Bar and area axes include 0; a truncated line axis leaves 25 to 33% of the plot below the lowest point.
- 6 to 10 labelled gridlines on desktop, 3 to 6 on mobile; round tick steps; no minor gridlines; none on time or category axes; the zero gridline heavier than the others.
- At most 5 categorical colours, none repeated, each at 3:1 against the background.
- Bars sorted by value unless ordinal; "other" last.
- Pies of at most 6 slices (aim for 3 or 4), starting at 12 o'clock, clockwise, descending.
- At most 12 small-multiple panels with shared scales; annotations of about 50 characters.
- Alt text of 100 to 200 characters following "A [chart type] showing that [title]."

#### Numbers worth keeping
- Minimum text 14 px (12 px in small multiples); title 20 px bold; subtitle and source 16 px; axis labels 14 px.
- Zero gridline 1.5 px darker grey; other gridlines 1 px light grey; reference lines 2 px dashed.
- Nine-colour categorical palette plus an orange highlight; scatter symbol order circle, square, triangle, diamond.
- At most 5 colours; at most 12 panels; pies 3 to 4 ideal, at most 6; titles at most 15 words; annotations about 50 characters; alt text 100 to 200 characters; truncated-axis gap a quarter to a third.

### 7. UK Government Analysis Function (2022): Data visualisation, charts

- **Citation:** Government Analysis Function, ["Data visualisation: charts"](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/), published 19 May 2022.
- **Why credible:** Cross-government guidance for UK public-sector analysts.
- **What was read:** The full page, via fetch summary.

#### Design standards it sets
1. **Two titles:** a headline plus a statistical subtitle with data, geography and period; titles and source belong in the page body, not baked into the image; a data download link under each chart.
2. **At most ten gridlines;** fewer and lighter is better.
3. **Never break the numerical axis on bar charts;** a line chart may break its y-axis with a break symbol, a rounded start and a mention in the alt text.
4. Keep line-chart aspect ratios neutral, so change looks neither extreme nor flat.
5. **Horizontal text only:** transpose the chart or change units if labels do not fit; right-align y values; thousands separators.
6. **Avoid legends;** label lines at their right-hand end in dark text; a necessary legend follows the data order.
7. Rank bars by value unless the order is natural; gaps narrower than a bar, gaps between clusters wider.
8. A focus chart: one coloured series and the rest light grey; reference points such as target or average.
9. No 3-D, shadows, patterns, textures or shaded backgrounds; no dual axes, use separate charts.
10. **Never join points across a missing value,** not even with a dotted line; highlight discontinuities.
11. Every chart has a text alternative that does not repeat the title.

#### Checks a skill could enforce
- At most 10 light gridlines; no 3-D, shadows or pattern fills.
- No rotated tick labels; right-aligned y labels; thousands separators.
- Bar gaps narrower than bars; cluster gaps wider.
- At most 4 lines; pies of at most 5 (value labels only up to 4); stacked bars of at most 4 segments; at most 4 bars per cluster (2 best).
- Missing values left as gaps.
- Small multiples share the y scale.

#### Numbers worth keeping
- Gridlines at most 10; lines at most 4; pies at most 5; stacked segments at most 4; clustered bars at most 4.

### 8. Krause, Rennie & Tarran (2024): Royal Statistical Society, Best Practices for Data Visualisation

- **Citation:** A. Krause, N. Rennie and B. Tarran, [Best Practices for Data Visualisation](https://royal-statistical-society.github.io/datavisguide/), Royal Statistical Society, 2024 (DOI 10.5281/zenodo.10600718): [principles](https://royal-statistical-society.github.io/datavisguide/docs/principles.html), [styling for accessibility](https://royal-statistical-society.github.io/datavisguide/docs/styling.html), [choosing](https://royal-statistical-society.github.io/datavisguide/docs/choosing.html).
- **Why credible:** A learned society's guide for its own publications, written by statisticians.
- **What was read:** Six pages, via fetch summary.

#### Design standards it sets
1. **Purpose first;** choose by data type or relationship, adjusted to the audience's graph literacy.
2. **Layout follows the comparison:** to compare y-values put panels side by side with a shared y-axis; to compare x-values stack them.
3. **Square aspect when both axes share units,** with identical ranges and a y = x line.
4. Lines connect points only when there is an inherent order; jitter overlapping discrete values; open or small symbols for thousands of points.
5. **Axes start at 0 unless there is a good reason;** no negative ticks without negative data; ratios on a log axis symmetric around no change, with a reference line and ticks labelled as ratios.
6. Legends must not cover data; labels must not overlap.
7. If a bar chart needs value labels, consider a table.
8. **Accessibility styling:** text at least 12 pt in print and on the web, at least 36 pt on slides; at most two font families; I, l and 1 distinguishable; minimal colours checked with a simulator; distinct in greyscale; never colour alone; at most 3 or 4 annotations per chart.

#### Checks a skill could enforce
- Axis includes 0 unless justified; no negative ticks for all-positive data.
- Lines only on an ordered x.
- No legend over data; no overlapping labels.
- Text at least 12 pt at final size (36 pt on slides); at most 2 font families.
- Series stay distinguishable in greyscale.
- At most 4 annotations.
- Observed-against-predicted plots square with equal ranges and a y = x line.

#### Numbers worth keeping
- Text at least 12 pt (36 pt on slides); at most 2 families; 3 to 4 annotations; 300 dpi.

### 9. Muth and colleagues (2018–2026): Datawrapper Academy and blog

- **Citation:** L. C. Muth, Datawrapper: ["line charts"](https://www.datawrapper.de/blog/line-charts) (2018), ["text in data visualizations"](https://www.datawrapper.de/blog/text-in-data-visualizations) (2022), ["fonts"](https://www.datawrapper.de/blog/fonts-for-data-visualization) (2022), ["why our column and bar charts start at zero"](https://www.datawrapper.de/academy/why-our-column-and-bar-charts-start-at-zero) (2021), ["dual-axis charts guide"](https://www.datawrapper.de/blog/dual-axis-charts-guide) and ["why I changed my mind on dual-axis charts"](https://www.datawrapper.de/blog/why-i-changed-my-mind-on-dual-axis-charts) (both July 2026).
- **Why credible:** Guidance from the designers of a charting tool used by most large newsrooms; its rules are enforced in the product.
- **What was read:** The six posts, via fetch summary.

#### Design standards it sets
1. **The tool will not let a bar axis start above zero;** use a dot, range or line chart instead. Lines and dots can but need not start at zero; add the zero line when data come close to it, and extend shares near 100% to 100%.
2. **Lines only for change over time;** few regular values that fill up from zero suit columns; emphasise key series with colour, width or dashes against grey; label lines in their colour; add comparison series; honest interpolation, never natural or cardinal splines.
3. **Text:** colloquial titles that carry the message, without jargon such as "median"; definitions in the description; no "in millions" multipliers (use 20k, 20m); no rotated labels (switch to bars); annotate outliers and causes; sentence case, near-black, above 12 px; at most two annotation text levels; the biggest, boldest, darkest text for the most important information; no needless decimals.
4. **Fonts:** sans serif, lining and tabular figures, bold only for emphasis; below 12 px is likely too small.
5. **Dual axes (changed position, July 2026):** Muth argued against them in 2018 and now allows them for different units only: if one axis starts at zero, so does the other; both axes grow at the same rate; line crossings mean nothing, so avoid them; mix chart types; name both measures; colour tick labels like their series; at most one line on stacked columns or two on simple columns. Alternatives: small multiples, indexed charts, tables.

#### Checks a skill could enforce
- Bar and column axis minimum at or below 0 (hard); a line axis includes 0 when data come near it; shares near 100% extend to 100%.
- No rotated tick labels; long category labels become horizontal bars.
- Text at least 12 px; at most 2 annotation styles; sentence case.
- No more decimals than needed; k, m, b abbreviations instead of "in millions" titles.
- Dual axis: both zero or neither; tick labels coloured like their series; at most 2 lines per side.

#### Numbers worth keeping
- 12 px minimum, 14 px default annotation; two annotation levels; centred text only up to about 10 words.

---

## Academic "simple rules" papers

### 10. Rougier, Droettboom & Bourne (2014): Ten simple rules for better figures

- **Citation:** N. P. Rougier, M. Droettboom and P. E. Bourne, ["Ten simple rules for better figures"](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003833), PLoS Computational Biology 10(9):e1003833, 2014.
- **Why credible:** Peer-reviewed and widely cited; one author is a matplotlib lead developer.
- **What was read:** Full paper, via fetch summary.

#### Design standards it sets
1. **Ten rules:** know your audience; identify your message; adapt to the medium; captions are not optional; do not trust the defaults; use colour effectively; do not mislead; avoid chartjunk; message trumps beauty; get the right tool.
2. **Library defaults are good enough for any plot but best for none.**
3. Slides need thicker lines, bigger text, strong contrast and no vertical text.
4. **Colour only with a reason;** keep the rest grey or black; no rainbow or jet; match sequential, diverging or qualitative maps to the data.
5. Size circles by area; a truncated axis exaggerates; avoid pies and 3-D for comparisons.
6. Remove useless gridlines and backgrounds; split seven overlapping series into seven panels.

#### Checks a skill could enforce
- A chart in pure library default styling is a smell.
- Circle sizes scale with area (radius with the square root of value).
- The slide version has larger text and lines and no rotated text.
- More than about 6 overlapping series become small multiples.
- A caption says how to read the chart.

#### Numbers worth keeping
- None set as rules; the example splits 7 series into 7 panels and keeps 3 x ticks.

### 11. Midway (2020): Principles of effective data visualization

- **Citation:** S. R. Midway, "Principles of effective data visualization", Patterns 1(9):100141, 2020. [PMC copy](https://pmc.ncbi.nlm.nih.gov/articles/PMC7733875/).
- **Why credible:** Peer-reviewed, aimed at working scientists.
- **What was read:** Full paper, via fetch summary.

#### Design standards it sets
1. **Ten principles:** diagram first; right software; an effective geometry that shows data; colours always mean something; include uncertainty; panel when possible; data and models are different; simple visuals with detailed captions; consider an infographic; get an opinion.
2. **Bars for amounts only, not group means with spread;** almost always show the data.
3. State which uncertainty measure is shown; overlapping error bars are not a significance test.
4. Small multiples vary one factor and keep axes, scales and geometry identical.
5. Captions stand alone and explain every mark; **review figures with someone who has not read the text.**

#### Checks a skill could enforce
- Bars of group means without raw data or an interval are flagged.
- Error bars come with a named measure in the caption.
- Box plots state their whisker rule.
- Fitted lines are distinguished from data and described.
- The greyscale check passes.

#### Numbers worth keeping
- 1.5 × IQR whiskers in the example caption; no size or count rules.

---

## Research institutes and data publishers

### 12. Pew Research Center (2018, 2022): Decoded posts

- **Citation:** P. Bell, ["How Pew Research Center uses small multiple charts"](https://www.pewresearch.org/decoded/2018/12/20/how-pew-research-center-uses-small-multiple-charts/) (2018); A. Chapekis, ["What we learned from creating a custom graphics package in R using ggplot2"](https://www.pewresearch.org/decoded/2022/10/04/what-we-learned-from-creating-a-custom-graphics-package-in-r-using-ggplot2/) (2022).
- **Why credible:** A leading survey research centre; its house style guide and ggplot2 wrapper exist but are internal.
- **What was read:** Both posts, via fetch summary.

#### Design standards it sets
1. **Rarely more than five lines on one time-series chart;** beyond that, small multiples with one labelled series per panel.
2. **A common scale and visual style across panels;** only the data change; a benchmark line repeated in each panel; panels ordered by value or chronologically; significant differences labelled; up to about a dozen panels.
3. Titles state the takeaway; a subhead says what was measured or asked.
4. Small multiples are not for showing more data for its own sake, and not for readers with very little time.

#### Checks a skill could enforce
- A line chart with more than 5 series is split into small multiples.
- Small multiples have identical ranges and styling, a repeated benchmark, and value or time order.
- The title states the finding; the subtitle states the measure or question.

#### Numbers worth keeping
- At most 5 lines per chart; about 12 panels as a practical ceiling.

### 13. Boukarim, Swinehart & Mersmann (2023): Our World in Data, redesigning Grapher

- **Citation:** M. Boukarim, C. Swinehart and S. Mersmann, ["Redesigning our interactive data visualizations"](https://ourworldindata.org/redesigning-our-interactive-data-visualizations), Our World in Data, 18 October 2023.
- **Why credible:** A widely used public data publisher; no published chart style guide was found.
- **What was read:** The post, via fetch summary.

#### Design standards it sets
1. **The data source is always displayed prominently,** with a "learn more about this data" overlay.
2. A switch decides whether panels share a y-range (for comparing countries) or use their own.
3. Series can split into separate small charts instead of overlaying.

#### Checks a skill could enforce
- A source line on every exported chart.
- Small multiples state whether axes are shared, defaulting to shared for comparison.

#### Numbers worth keeping
- None published.

---

## Design systems

### 14. IBM Carbon, Salesforce Lightning, GitLab Pajamas and Atlassian (2023–2026): data visualisation guidance

- **Citation:** IBM Carbon: [axes and labels](https://carbondesignsystem.com/data-visualization/axes-and-labels/), [legends](https://carbondesignsystem.com/data-visualization/legends/), [colour palettes](https://carbondesignsystem.com/data-visualization/color-palettes/), [chart anatomy](https://carbondesignsystem.com/data-visualization/chart-anatomy/) (2026, marked work in progress). Salesforce Lightning: [charts guidelines](https://web.archive.org/web/20230925141156/https://www.lightningdesignsystem.com/guidelines/charts/) (archived, September 2023). GitLab Pajamas: [charts](https://design.gitlab.com/data-visualization/charts) (updated November 2026). Atlassian: [data visualisation colour](https://atlassian.design/foundations/color/data-visualization-color) (2026).
- **Why credible:** Production design systems for large software products; they show how dashboard-scale rules are written.
- **What was read:** Carbon text pages directly and its anatomy page via fetch summary; the others via fetch summary.

#### Design standards it sets
1. **Carbon:** start numerical axes at zero for bar and area charts; lines and scatters may be cropped; **never interpolate across missing periods,** and label the gap's ends; never change tick increments to fit the data; avoid legends and label directly; no legend for one category; a legend no taller than 30% of the chart; a 14-colour categorical sequence applied strictly in order; titles reflect the main insight; pie slices under 3° get callouts, under 1° are not drawn.
2. **Lightning:** choose by intent (comparison, trend, relationship, composition, distribution, metric, location, pipeline); bars always from zero; one colour for one measure; **lines for four or fewer related values,** never for different measures or very different scales; pies of 2 to 5 values; five colours as a good maximum; always pair colour with symbols or text.
3. **Pajamas:** units in parentheses on titles and labels; a legend whenever there is more than one series; gaps shown as a dashed grey line without points; columns over pies; dual y-axes allowed when series differ by orders of magnitude.
4. **Atlassian:** eight ordered categorical tokens applied in sequence so neighbours stay distinct; avoid more than 5 or 6 colours; status colours only where the meaning is established; chart colours meet 3:1 against surfaces but not against each other, so adjacent fills need space or a border; **text on chart colours fails 4.5:1, so labels go beside marks, not on them;** never colour alone.

#### Checks a skill could enforce
- Categorical colours come from a fixed ordered palette, assigned in order.
- A legend no taller than 30% of the chart; none for a single series.
- Missing periods drawn as gaps (Carbon) or a dashed grey bridge without points (Pajamas); the UK Analysis Function forbids even dotted bridges.
- Constant tick increments.
- At most 4 lines, pies of 2 to 5 slices, at most 5 colours (Lightning).
- Labels sit beside coloured marks rather than on them.

#### Numbers worth keeping
- Carbon: 14 ordered colours; legend at most 30% of chart height; 30% opacity for de-emphasis on hover.
- Lightning: at most 4 lines; pies 2 to 5; at most 5 colours.
- Atlassian: 8 categorical tokens, 5 to 6 in practice; 3:1 against surfaces.

---

## Journal columns and newsroom handbooks

### 15. Krzywinski and Wong (2010–2013): Nature Methods, Points of View

- **Citation:** M. Krzywinski, "Axes, ticks and grids", Nature Methods 10:183, 2013 ([article](https://www.nature.com/articles/nmeth.2337)); "Labels and callouts", 10:275, 2013 ([article](https://www.nature.com/articles/nmeth.2405)); Krzywinski & Wong, "Plotting symbols", 10:451, 2013; Krzywinski, "Elements of visual style", 10:371, 2013; B. Wong, "Typography", 8:277, 2011. Read in a [compiled PDF of 30 columns](https://mcmanuslab.ucsf.edu/sites/mcmanuslab.ucsf.edu/files/event/file-attachments/data-visualization-nature-methods-selected.pdf).
- **Why credible:** A long-running column in a leading methods journal, by a visualization scientist and a designer.
- **What was read:** Five columns, directly.

#### Design standards it sets
1. **Axes, ticks and grids should be distinct but unobtrusive;** 0.5 pt axes suffice; no box on all sides unless the figure is large; no axis arrows; fixed scales across panels with one shared y-axis; drop repeated digits by changing units.
2. **The number of gridlines suggests the scale at which differences matter,** and dense grids raise judgement error, so use a grid when needed, not by default; no grid may beat a badly chosen one.
3. **Labels:** one typeface and size; data labels at a fixed offset; strip common text; do not encode the same information twice; callout lines horizontal or at a fixed 30° or 45°; variety should come from the data, not the formatting.
4. **Symbols:** open circles for one category; for several, equally sized distinct outlines; colour discriminates best but weakens as hues multiply; more than six or seven categories call for small multiples.
5. No textures, gradients or ornaments; parallel ideas in parallel form; revise and redraw rather than taking the first design.

#### Checks a skill could enforce
- Axis lines about 0.5 pt; no full frame; no axis arrows.
- Gridline opacity between about 15% and 45%, lighter for dense data, only along the value axis and only when values must be read.
- Tick labels without repeated leading digits.
- One-category scatters use open circles; more than 6 or 7 categories become panels.
- Labels in one font size; callouts horizontal or at 30° or 45°.

#### Numbers worth keeping
- Axis 0.5 pt; grid opacity 15% to 45%; callout angles 30° or 45°; more than 6 or 7 categories means small multiples.

### 16. Reuters Graphics (undated): newsroom Datawrapper guide, dos and don'ts

- **Citation:** Reuters Graphics, ["Dos and don'ts"](https://reuters-graphics.github.io/newsroom-datawrapper-guide/next-steps/dos-and-donts), newsroom Datawrapper guide.
- **Why credible:** A major newsroom's guidance for reporters making their own charts (the graphics desk's own style guide is not public).
- **What was read:** The page, via fetch summary.

#### Design standards it sets
1. **Always tell the reader the unit.**
2. One rounding level; convert large numbers with K, M, B suffixes.
3. **No more than 3 colours;** use colour to focus the argument.
4. **No pie charts; no rotated text** (use horizontal bars).
5. Plain variable names; shared wording stated once; do not emphasise too many things; remove to improve.

#### Checks a skill could enforce
- At most 3 colours; no pies; no rotated labels; unit visible; one rounding level and suffix style.

#### Numbers worth keeping
- 3 colours at most.

### 17. Elastic (undated): EUI data visualisation docs

- **Citation:** Elastic UI, [time series](https://eui.elastic.co/docs/dataviz/types/time-series/) and [sizing](https://eui.elastic.co/docs/dataviz/sizing/) pages (Elastic Charts v70).
- **Why credible:** A production dashboard design system; thin guidance, and its patterns section is being reorganised.
- **What was read:** Two pages, via fetch summary.

#### Design standards it sets
1. Small changes read better as lines than bars.
2. **In small containers, simplify the data rather than shrinking the chart;** move the legend from the right to the bottom; annotate key points.
3. Sparklines: one series, at most 12 values, no ticks, labels, tooltips or grid.

#### Checks a skill could enforce
- A sparkline has one series, at most 12 points and no axes or grid.

#### Numbers worth keeping
- Sparklines at most 12 values.

### 18. Wilson, Cesal, Schwabish & Graze (undated): Data Visualization Style Guides collection

- **Citation:** [datavizstyleguide.com](https://www.datavizstyleguide.com/), run by A. Wilson, A. Cesal, J. Schwabish and M. Graze.
- **Why credible:** The main public index of organisational chart style guides.
- **What was read:** The home page only, via fetch summary.

#### Design standards it sets
1. A style guide needs four components: principles; foundations (colour, type, spacing, audience); content (voice and tone); visualisations (chart types and when to use them).

#### Checks a skill could enforce
- None directly; the four components are a checklist for the skill's own bundled style reference.

#### Numbers worth keeping
- None read; the "more than 40 guides assessed" figure appeared only in search snippets.

---

## Chart choosers

**Choosers split two ways.** Most organise by what the chart must show: FT's 9 relationships (entry 1), the Graphic Continuum's 6 groups, Datawrapper's 2025 reader tasks, Abela's 4 purposes, the Data Visualisation Catalogue's 16 functions, the Data Viz Project's 7 functions, and inside style guides Salesforce's 8 intents and GitLab's data goals. **From Data to Viz alone starts from the data's type and structure,** and it is the only chooser with a large, explicit list of mistakes per chart. The RSS guide (entry 8) routes users to From Data to Viz for "by data type" and to FT for "by relationship"; ONS has a choosing page plus per-chart when-to-use and when-not-to pages.

### 19. Holtz & Healy (2026): From Data to Viz

- **Citation:** Y. Holtz and C. Healy, [From Data to Viz](https://www.data-to-viz.com/) and its [caveats page](https://www.data-to-viz.com/caveats.html).
- **Why credible:** A widely used decision tree with code galleries in R, Python, React and D3; the RSS guide recommends it.
- **What was read:** The home page and the caveats index, via fetch summary.

#### Design standards it sets
1. **Enter by data type** (numeric, categorical, numeric plus categorical, maps, networks) and branch on the number of numeric variables, whether data are ordered, the number of categories and the observations per group.
2. **61 caveat cards in 8 themes** (misleading 11, wrong chart type 6, colour 10, design 7, maps 5, labels and legends 6, dashboards and stories 4, other 12) plus 9 longer articles. They include: do not cut bar y-axes; avoid error bars on bar plots; dual axes can imply false relationships; no 3-D; respect time intervals; show the sample size; beware Simpson's paradox; prefer bars to pies; maybe you don't need a map; a dumbbell plot for two groups; too many colours kill the story; no gradient for groups; no rainbow; a diverging palette for data with a midpoint; two fonts are enough; make the title say something; horizontal labels; minimise legends; round numbers; annotate; keep colours consistent across charts; share the y-axis to compare; rank bars; mind histogram bin size; size bubbles by area; avoid spaghetti; connect dots only when the path means something; scatter aspect ratio changes perceived correlation; reorder heatmaps; handle overplotting.

#### Checks a skill could enforce
- Filter candidate forms by data shape (variable count, ordered or not, categories, observations per group).
- Treat the caveat cards as a lint list run after rendering.

#### Numbers worth keeping
- 61 caveat cards in 8 themes; the home page's older counts (about 39 chart types, 12 caveat guides) differ.

### 20. Data Visualisation Catalogue (undated)

- **Citation:** [The Data Visualisation Catalogue](https://datavizcatalogue.com/) and its [search by function](https://datavizcatalogue.com/search.html) page; no author named on the pages read.
- **Why credible:** A long-standing reference catalogue, widely linked in teaching.
- **What was read:** The index via fetch summary and the search page directly.

#### Design standards it sets
1. 60 chart types organised by 16 functions (comparisons, proportions, relationships, hierarchy, concepts, location, part-to-whole, distribution, how things work, processes, flow, patterns, range, data over time, text, reference). The site says the mapping is imperfect but useful; diagrams and non-data graphics are included.

#### Checks a skill could enforce
- None; a breadth catalogue for when the default set fails, not a decision procedure.

#### Numbers worth keeping
- 60 chart types; 16 functions.

### 21. Abela (2006; 2020 version): Chart Chooser

- **Citation:** A. Abela, ["Choosing a good chart"](https://web.archive.org/web/20250913012536/https://extremepresentation.typepad.com/blog/2006/09/choosing_a_good.html) (2006, archived) and the [2020 Chart Chooser PDF](https://web.archive.org/web/20250910194156/https://extremepresentation.typepad.com/files/chart-chooser-2020.pdf), inspired by Zelazny's *Saying It With Charts*.
- **Why credible:** One of the most reproduced choosers in business teaching.
- **What was read:** The archived post and the one-page 2020 PDF, directly.

#### Design standards it sets
1. **Four purposes:** comparison, distribution, relationship, composition, then branches on time, number of variables and number of items.
2. It alone asks **whether data are cyclical** and **whether absolute or only relative differences matter** (stacked 100% against plain stacked).
3. Its leaves conflict with the style guides: a 3-D area chart for three-variable distributions and a pie for a simple share of total; it has no deviation, ranking, uncertainty, spatial or flow branches.

#### Checks a skill could enforce
- Ask the two questions no other chooser asks: is the time axis cyclical, and do absolute or only relative differences matter?

#### Numbers worth keeping
- 4 purposes.

### 22. Schwabish & Ribecca (2014): The Graphic Continuum

- **Citation:** J. Schwabish and S. Ribecca, ["The Graphic Continuum"](https://policyviz.com/2014/09/09/graphic-continuum/), PolicyViz, 9 September 2014.
- **Why credible:** The source the FT Visual Vocabulary credits as its inspiration.
- **What was read:** The announcement page, via fetch summary.

#### Design standards it sets
1. Nearly 90 graphics in six groups (distribution, time, comparing categories, geospatial, part-to-whole, relationships), offered as a thought-starter rather than a complete map.

#### Checks a skill could enforce
- None; a breadth reference.

#### Numbers worth keeping
- About 90 graphics in 6 groups.

### 23. Ferdio (undated): The Data Viz Project

- **Citation:** Ferdio, [The Data Viz Project](https://datavizproject.com/).
- **Why credible:** A large, filterable catalogue from a design studio.
- **What was read:** The index, via fetch summary.

#### Design standards it sets
1. 166 chart types filterable by family, input data shape, function (comparison, concept, correlation, distribution, geolocation, part-to-whole, trend over time) and visual shape.

#### Checks a skill could enforce
- None; a breadth reference.

#### Numbers worth keeping
- 166 chart types.

### 24. Muth (2025): A friendly guide to choosing a chart type

- **Citation:** L. C. Muth, ["A friendly guide to choosing a chart type"](https://www.datawrapper.de/blog/chart-types-guide), Datawrapper blog, 16 June 2025.
- **Why credible:** A short, opinionated default set grounded in what newsrooms publish with the tool.
- **What was read:** The full post, via fetch summary.

#### Design standards it sets
1. **Start from the chart's main statement,** then choose by reader task: change over time, shares, absolute numbers, correlation, flows, geography.
2. **Time:** lines are the default; small multiples when lines overlap; area for a changing breakdown; columns only for a few time points.
3. **Shares:** pies signal percentages but their sections are hard to compare, and a small gap can be practically invisible in a pie, so bars for close values; stacked bars for survey responses.
4. **Amounts:** bars; split bars for two-sided categories; grouped charts for 2 or 3 values per category; dot plots in tight space.
5. **Correlation:** scatter, a bubble for a third variable, 2-D histograms for overplotting, simple before complex.
6. **On mobile, bars are often safer than columns** because they grow downwards and labels fit.

#### Checks a skill could enforce
- Close values in a part-to-whole are shown as bars, not a pie.
- Columns over time only for a few periods; overlapping lines become small multiples.
- A narrow or mobile target prefers horizontal bars.

#### Numbers worth keeping
- 2 to 3 values per category for grouped charts.

---

## Synthesis

### Which chooser serves an agent

Each chooser adds something different. FT gives the story-first framing and per-family warnings, ideal for mapping a sentence such as "X overtook Y" to a family. From Data to Viz gives the only data-structure tree and 61 caveats that read like lint rules. Abela alone asks about cyclical data and absolute against relative differences, but still recommends a 3-D area chart and a pie. The Graphic Continuum, the Catalogue and the Data Viz Project are catalogues for breadth (about 90, 60 and 166 types), not decision procedures. Datawrapper's guide is a short, mobile-aware default set.

**The best fit for an agent is a two-key lookup:** relationship family (FT) crossed with data shape (From Data to Viz), over a closed list of about a dozen familiar forms (line, bar, column, dot or dumbbell, scatter, small multiples, stacked bar, area, histogram, box or strip, slope, choropleth or symbol map), followed by the caveats and style-guide checks as a post-render audit. The taxonomies do not line up (9, 6, 4, 16 and 7 categories), so the skill should pick one vocabulary, FT's being the most cited by the guides, and map the others onto it. The choosers agree that lines are the default for time with columns for a few periods, and that maps are for when location itself matters; they disagree on pies (a standard leaf for Abela, banned by Reuters), 3-D (Abela's leaf against everyone else) and dual axes.

### Rules that recur across the guides

Counts are among the 20 rule sources compared (FT, Economist 2017, Leo, BBC, Urban, ONS, UK Analysis Function, RSS, Datawrapper, Pew, OWID, Carbon, Salesforce, GitLab, Atlassian, Nature Methods, From Data to Viz, Rougier, Midway, Reuters); "partly" means implied or shown only in examples. A blank means not found in the pages read, not disagreement.

| Rule | Count | Sources stating it | Dissent or condition |
|---|---|---|---|
| Bar and column value axes start at 0 and are never broken | 12 | FT, Economist, Leo, Urban, ONS, Analysis Function, RSS, Datawrapper, Carbon, Salesforce, From Data to Viz, Rougier (partly BBC, Midway) | Nature Methods allows breaks for an outlier bar |
| Highlight in colour, the rest grey or neutral | 10 | Economist, Leo, Urban, ONS, Analysis Function, Datawrapper, Atlassian, Nature Methods, Rougier, Reuters (partly FT, Salesforce) | none |
| Pies capped or discouraged | 10 | Economist, Urban, ONS, Analysis Function, Salesforce, GitLab, From Data to Viz, Rougier, Midway, Reuters (partly FT, Datawrapper) | Abela's chooser recommends a pie for a simple share |
| Small multiples share scales | 9 | BBC, Urban, ONS, Analysis Function, RSS, Pew, Nature Methods, From Data to Viz, Midway (partly OWID, Rougier) | OWID offers a switch |
| Direct labels rather than a legend | 7 | BBC, Urban, Analysis Function, RSS, Datawrapper, Carbon, From Data to Viz (partly Economist, ONS, Pew, Atlassian) | GitLab requires a legend for any multi-series chart |
| Title states the finding | 7 | Urban, ONS, Analysis Function, Datawrapper, Pew, Carbon, From Data to Viz (partly Economist, BBC, Rougier) | Economist practice: a short headline, often a pun, over a literal subtitle |
| Line and scatter axes may start above 0 | 6 | Economist, Leo, ONS, Analysis Function, Datawrapper, Carbon (partly FT, Nature Methods) | RSS defaults to 0; Salesforce wants scatter axes at 0 |
| Subtitle gives measure, place and period | 6 | Economist, Urban, ONS, Analysis Function, Datawrapper, Pew (partly BBC) | none |
| Source shown with every chart | 6 | Economist, BBC, Urban, ONS, Analysis Function, OWID (partly RSS) | none |
| Units always stated | 6 | Economist, Urban, ONS, Datawrapper, GitLab, Reuters (partly BBC) | none |
| Sort bars by value unless the order is natural | 5 | FT, ONS, Analysis Function, RSS, From Data to Viz (partly six others) | none |
| Gridlines light, few, on the value axis only | 5 | Economist, BBC, ONS, Analysis Function, Nature Methods (partly Urban, RSS, From Data to Viz, Rougier) | ONS puts labelled gridlines on every numeric axis; Nature Methods only when needed |
| Never rely on colour alone | 5 | Analysis Function, RSS, Salesforce, Atlassian, Midway (partly Urban, Carbon) | none |
| No 3-D | 5 | Urban, Analysis Function, RSS, From Data to Viz, Rougier | Abela's 3-D area leaf |
| Line markers only for few or irregular points | 5 | FT, Urban, ONS, Analysis Function, Datawrapper | none |
| No rotated text | 4 | Analysis Function, Datawrapper, From Data to Viz, Reuters (partly Rougier) | none |
| Round; no needless precision; K, M, B suffixes | 4 | RSS, Datawrapper, From Data to Viz, Reuters (partly BBC) | none |
| Avoid dual axes | 4 | Urban, ONS, Analysis Function, From Data to Viz (partly Leo, Salesforce) | FT, Economist, Datawrapper (since July 2026) and GitLab allow them with conditions |
| Same colour for the same category across charts | 4 | Urban, ONS, Salesforce, From Data to Viz (partly Pew) | none |
| Colours assigned in a fixed palette order | 4 | Economist, ONS, Carbon, Atlassian (partly Salesforce) | none |
| Pies start at 12 o'clock, clockwise, largest first | 4 | Urban, ONS, Analysis Function, Salesforce | none |
| Dual axes, if used: aligned zeros or both from 0, proportional ranges | 3 | Economist, Leo, Datawrapper | none |
| Legend, if used, at the top | 3 | BBC, Urban, ONS (partly RSS, Datawrapper) | Carbon defaults to the bottom |
| Legend order matches data order | 3 | BBC, Urban, Analysis Function | none |
| Zero line heavier than gridlines | 3 | Economist, BBC, ONS (partly RSS) | none |
| Minimal axes (no frame, no category ticks, no arrows) | 3 | BBC, ONS, Nature Methods (partly Economist, Analysis Function) | none |
| Missing data drawn as a gap | 3 | ONS, Analysis Function, Carbon | GitLab draws a dashed grey bridge without points |
| Sans-serif chart text | 3 | Analysis Function, RSS, Datawrapper (ONS, Urban, BBC and the Economist all specify sans fonts) | Nature Methods: serif for print and posters |
| At most two typefaces | 3 | RSS, Nature Methods, From Data to Viz | none |
| Bubble size by area | 3 | Urban, From Data to Viz, Rougier | none |
| Cropped line axis keeps headroom below the lowest point | 2 | Leo, ONS (partly Analysis Function) | none |
| Show the data, not bars of means | 2 | From Data to Viz, Midway (partly Leo) | none |

### Numbers that recur

| Quantity | Values by guide |
|---|---|
| Series on a line chart | FT 3 to 4; Analysis Function 4; Salesforce 4; Pew rarely more than 5; Urban 5 to 6; Nature Methods more than 6 or 7 categories means small multiples |
| Categorical colours | Reuters 3; Economist 4; ONS 5; Salesforce 5; Atlassian 5 to 6; Urban under 7; Carbon a 14-colour ordered sequence; Midway alone argues for 7 or more (memorability) |
| Pie slices | Economist 4; Urban under 5; Analysis Function 5 (value labels up to 4); Salesforce 2 to 5; ONS ideally 3 to 4, never more than 6 |
| Stacked segments | Analysis Function 4; Economist 4; GitLab 5; Urban 5 to 6 |
| Bars per cluster | FT 2; Analysis Function up to 4 (2 best); Urban 2 dots per row; Datawrapper 2 to 3 values |
| Gridlines | Analysis Function at most 10; ONS 6 to 10 desktop, 3 to 6 mobile, all labelled, round steps |
| Small-multiple panels | ONS at most 12; Pew about a dozen |
| Annotations | RSS 3 to 4 per chart; ONS about 50 characters each |
| Title and alt text | ONS title at most 15 words; alt text 100 to 200 characters (ONS) or about 160 (Urban) |
| Minimum text | RSS 12 pt (36 pt on slides); Datawrapper 12 px (14 px default); ONS 14 px (12 px in small multiples); smallest specified: Urban 8 pt PDF, Economist 6.5 pt source line |
| Headroom under a cropped line axis | Leo at least 33% (citing Gagnon); ONS a quarter to a third |
| Bar width against gap | Urban bar about twice the gap; Analysis Function gap narrower than a bar, cluster gap wider |
| Contrast | ONS chart colours 3:1, text 4.5:1; Urban WCAG AA; Atlassian chart colours 3:1 against surfaces |
| Legend | Carbon at most 30% of chart height |

### Where the guides disagree

- **Zero for line charts:** cropping allowed by the Economist, Leo, ONS, the Analysis Function, Datawrapper and Carbon; zero by default for RSS and Salesforce scatters. ONS takes the middle path: crop only when the trend would be unclear from zero.
- **Dual axes:** avoided by Urban, ONS, the Analysis Function and From Data to Viz; allowed with safeguards by FT, the Economist, Datawrapper (which reversed its 2018 view in July 2026) and GitLab.
- **Breaking a bar axis:** forbidden by the Economist, the Analysis Function and Datawrapper's tool; allowed for outlier bars by Nature Methods.
- **Legends:** most prefer direct labels; GitLab requires a legend. Position: top (BBC, Urban, ONS) against bottom (Carbon) against margin (RSS).
- **Gridlines:** ONS labels gridlines on every numeric axis; Nature Methods uses a grid only when needed; Urban drops it when bars carry labels.
- **Pies:** banned (Reuters), discouraged (five guides), capped at 4, 5 or 6 (five guides), recommended for a simple share (Abela).
- **Colour caps:** 3 to 6 in most guides; Carbon's ordered sequence runs to 14.
- **Title style:** message title (most) against a short headline that is often a pun (Economist practice); title case (Urban) against sentence case (ONS, Datawrapper).
- **Missing data:** a gap (ONS, Analysis Function, Carbon) against a dashed bridge (GitLab).
- **Typeface:** sans serif (most) against serif for print and posters (Nature Methods).
- **Aspect ratio:** RSS 1:1 by default; the Analysis Function asks for a neutral shape; newsrooms fix widths instead. **No guide gives an evidence-based aspect rule for line charts.**

**The disagreements mostly reflect audience and medium** (general news readers, specialist readers, dashboards), so a skill can resolve most of them with one question up front: general readers (message title, direct labels, few series, no dual axes) or expert readers (show the data, uncertainty, captions).

### What the skill can take from this part

- **Hard rules** (broad support, no serious dissent): bars, columns and areas from zero; source and unit present; a descriptive subtitle (measure, place, period); highlight plus grey; shared scales in small multiples; no 3-D; no rotated labels; nominal bars sorted; light value-axis gridlines with an emphasised zero line; bubbles by area; missing data as a visible gap.
- **Thresholds that warn rather than fail,** because the guides disagree on the number: line series (warn above 4, strong warning above 6); categorical colours (warn above 5); pie slices (warn above 4, fail above 6); stacked segments (warn above 4); panels (warn above 12); gridlines (fail above 10); annotations (warn above 4 per chart or about 50 characters each); text (fail below 12 px at final size).
- **Conditional checks:** a cropped line axis only with 25 to 33% headroom and a framing that does not mislead; dual axes only with both from zero or zeros aligned, proportional ranges and tick labels coloured to match, otherwise small multiples or an index.
- **A default house style:** the ONS build specifications are the best public base an agent can apply mechanically (font stack, sizes, colours, strokes, legend layout, gridline counts), with BBC and Economist values as a cross-check. Several guides put titles and sources in the page text rather than the image for accessibility, so an agent writing images for reports must decide where the title lives and keep it consistent.
- **Caveat:** many newsroom rules exist only as practice visible in examples (BBC claim titles, the Economist's right-hand axis, sorted bars), so copying "newsroom style" partly copies conventions rather than stated rules. Design-system guidance targets dashboards: strong on legends, tooltips and fixed colour order, thin on titles, units and sources, which matter most in an analysis report.
- **Media rules are thin:** only RSS (36 pt minimum) and Rougier (thicker lines, bigger text, no vertical text) give slide rules; mobile rules come from ONS, Datawrapper, the Economist and Elastic.

## Not read

- **FT:** Chart Doctor columns on ft.com (paywalled; titles only) and any internal chart style sheet (none found public).
- **Economist:** the current chart style (the design-system URL redirects; only the 2017 version 1.2 was read).
- **BBC:** guidance newer than the 2019 bbplot and cookbook repositories.
- **Our World in Data:** the Grapher documentation page (snippet only); no OWID style guide found.
- **Pew:** the internal graphics style guide and its ggplot2 wrapper; the "how we check numbers and facts" post (snippet only).
- **Reuters, Bloomberg, Washington Post, New York Times:** no full public chart rules found; only Reuters' newsroom Datawrapper page was read.
- **Books and papers:** Dona Wong, *The Wall Street Journal Guide to Information Graphics* (book, not online); Kelleher & Wagener (2011), Environmental Modelling & Software 26(6):822–827 (paywalled).
- **Nature Methods Points of View:** only 5 of the 30 compiled columns were used; not read: "Bar charts and box plots" (Streit & Gehlenborg 2014) and later columns, "Color coding", "Avoiding color", "Design of data figures", "Layout".
- **Design systems:** Google Material Design's data visualisation page (script-rendered, no text in live or archived copies); Shopify Polaris (snippet only, being reworked); Elastic pages beyond time series and sizing; Carbon's chart-type pages.
- **Datawrapper:** posts beyond those cited (gridlines, labels, number formats, "Fix my chart: the y-axis"); the 2018 "why not to use two axes" post, known only through the 2026 posts.
- **ONS:** principles, showing uncertainty, interactive charts, dashboards, choosing a chart type, and the column, clustered bar, stacked bar, population pyramid and choropleth pages.
- **RSS:** "Why we visualise data" and "References".
- **Collections:** the full datavizstyleguide.com list, the Sunlight Foundation and CFPB guides, and the PolicyViz 2024 style-guide series.
- **Choosers:** the per-chart pages of the Data Visualisation Catalogue and the Data Viz Project; the Graphic Continuum's connecting lines are not explained on the page read; From Data to Viz's home and caveats pages give different counts.

---

# Part 4

## Colour and accessibility

Scope: colour scales by data type, categorical palettes, colour-vision deficiency, OKLCH and other colour spaces, contrast standards, and accessible charts beyond colour; 41 sources read 7–8 December 2026 (entry 16 is known only through two others, and entry 21 covers two posts). Each source is marked **full**, **partial**, **abstract**, or **via** another source. Where a threshold comes from CIELAB, CIEDE2000 or CAM02-UCS rather than OKLab, the entry says so, because **no source read gives OKLab equivalents for the published perceptual thresholds**. Tolerances that are the notes' own suggestions rather than a source's are marked "(our tolerance)". The palette audit run for this report is in Part 8.

---

## Colour scales by data type

**Put ordered data on lightness.** A sequential map changes lightness steadily in one direction; a diverging map changes it symmetrically away from a light neutral middle that sits on a real reference value. Jet and the classic rainbow fail these checks, and jet was worst for speed and error in Liu & Heer (2018). Newer work (Reda & Szafir 2021; Ware, Stone & Szafir 2023) shows hue variation on top of a lightness ramp helps some tasks, so the rule is **monotonic lightness, plus hue if wanted**, not "single hue only".

### 1. Moreland (2009): diverging colour maps and colour advice [full pages; paper not read]

- **Citation:** K. Moreland, [colour-map page](https://www.kennethmoreland.com/color-maps/) and [colour-advice page](https://www.kennethmoreland.com/color-advice/), accompanying "Diverging color maps for scientific visualization" (2009).
- **Why credible:** The cool–warm map is ParaView's long-time default and widely adopted.
- **What was read:** Both pages; the paper itself was too large to fetch.

#### Design standards it sets
1. The cool–warm diverging map (blue to red through light grey) is a good general default.
2. On shaded 3-D surfaces keep colours fairly bright, since shading needs room to vary brightness; flat 2-D images can use the full black-to-white range.
3. Viridis and plasma are uniform with monotonic luminance but their dark end may need trimming for 3-D.

#### Checks a skill could enforce
- Reject maps with a near-black low end on shaded 3-D surfaces.
- A diverging map has saturated ends darker than a light neutral middle.

#### Numbers worth keeping
- Smooth cool–warm: low end sRGB (0.230, 0.299, 0.754), high end (0.706, 0.016, 0.150), midpoint (0.865, 0.865, 0.865).

### 2. Kovesi (2015): Good colour maps, how to design them [full]

- **Citation:** P. Kovesi, ["Good colour maps: how to design them"](https://arxiv.org/pdf/1509.03700), arXiv 1509.03700, 2015.
- **Why credible:** The basis of the widely used colorcet maps; gives a test image and construction method.
- **What was read:** Full paper.

#### Design standards it sets
1. **The perceived lightness change per unit of data should be the same everywhere in the map** (abstract, §4.1).
2. CIELAB is uniform only at very low spatial frequencies; at fine scales **lightness carries detail** because chromatic acuity is far lower (§2).
3. Sequential maps change lightness linearly, kept within L* about 10 to 95 because extremes reproduce poorly (§4.3).
4. **A lightness reversal at a diverging map's centre creates a false feature and a flat spot;** a linear-diverging map without reversal avoids it. Endpoints need equal chroma (and equal lightness when lightness reverses); pure sRGB red and blue are not symmetric (§4.4).
5. **The data's reference value must land on the map's centre;** many tools normalise min-to-max by default, which breaks this (§4.4).
6. Rainbows are generally not recommended (§4.5). Test maps with a sine wave laid over a ramp, which exposes flat spots and false features (Appendix A).

#### Checks a skill could enforce
- Sample the map at 256 points in CIELAB: L* monotonic for sequential maps; flag any 10% stretch whose total change in L* is under 2 (our tolerance).
- Diverging maps: endpoint L* and C* within about 3 units of each other (our tolerance); the code centres the scale on the reference value (matplotlib `TwoSlopeNorm` or `CenteredNorm`, or an explicit domain midpoint).
- No sequential map contains a lightness reversal.
- Render the sine-on-ramp image; the ripple should be equally visible across the width.

#### Numbers worth keeping
- Vendor flat spots can hide a feature about a tenth of the data range wide.
- Chromatic acuity drops above about 3 cycles per degree; below about 0.3° of visual angle a normal observer is effectively dichromatic.
- Sequential L* about 10 to 95. sRGB pure red is L* 53, C* 105; pure blue L* 32, C* 134 (all CIELAB).

### 3. matplotlib (current): Choosing colormaps [full]

- **Citation:** matplotlib documentation, ["Choosing colormaps"](https://matplotlib.org/stable/users/explain/colors/colormaps.html).
- **Why credible:** The default reference for the most used Python plotting library.
- **What was read:** The full page.

#### Design standards it sets
1. **Four classes:** sequential for ordered data, diverging for a critical middle, cyclic for phase or direction, qualitative for unordered data.
2. Perceptually uniform maps (viridis, plasma, inferno, magma, cividis) are best for many uses; monotonic lightness reads better than hue change.
3. Diverging: L* rises to near 100 and falls, with about equal ends; BrBG and RdBu are good; coolwarm has a narrow L* range and loses detail in grey.
4. Avoid maps with both red and green.
5. Accent, hsv, jet and turbo go dark–light–dark and are unreadable in greyscale.

#### Checks a skill could enforce
- Lint code for `jet`, `hsv`, `rainbow`, `gist_rainbow`, `turbo` and qualitative maps (`Accent`, `tab10`) on ordered data; flag `coolwarm` where fine detail matters.
- Plot lightness along the map and check it is monotonic (the docs use CAM02-UCS J′).
- Greyscale test: the data order survives lightness-only conversion.

#### Numbers worth keeping
- Some sequential maps start near L* 20, which shrinks their perceptual range.

### 4. van der Walt & Smith (2015): viridis design rationale [full]

- **Citation:** S. van der Walt and N. Smith, [matplotlib colormaps (BIDS page)](https://bids.github.io/colormap/).
- **Why credible:** The design record of matplotlib's default map.
- **What was read:** The page; the SciPy talk was not watched.

#### Design standards it sets
1. **Goals:** perceptually uniform, uniform in black and white, usable with common colour blindness, pleasant.
2. Built in CAM02-UCS with the viscm tool, which plots perceptual step size, lightness, greyscale and colour-blindness simulations.

#### Checks a skill could enforce
- Perceptual step size between entries is flat; the greyscale view is evenly graded; a colour-blindness simulation keeps the order.

#### Numbers worth keeping
- A change from 0.1 to 0.2 should look about as large as one from 0.8 to 0.9.

### 5. Nuñez, Anderton & Renslow (2018): cividis [full]

- **Citation:** J. R. Nuñez, C. R. Anderton and R. S. Renslow, ["Optimizing colormaps with consideration for color vision deficiency"](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0199239), PLOS ONE, 2018.
- **Why credible:** Peer-reviewed; cividis ships in matplotlib.
- **What was read:** Full paper.

#### Design standards it sets
1. Optimise a map for colour-blind and normal vision together: equal steps in CAM02-UCS, linearly rising lightness, the widest lightness range in sRGB.
2. Simulate with Machado et al. (2009) at full severity, which covers milder cases.

#### Checks a skill could enforce
- Simulate deuteranomaly at severity 100, convert to CAM02-UCS, and check flat steps and linear J′.

#### Numbers worth keeping
- Colour-vision deficiency: up to 8% of men and 0.5% of women. (The paper's uncited "more than 600 million" worldwide conflicts with Machado's figure of about 200 million.)
- Viridis is already close to optimal for colour-blind viewers.

### 6. Crameri, Shephard & Heron (2020): The misuse of colour in science communication [full]

- **Citation:** F. Crameri, G. E. Shephard and P. J. Heron, ["The misuse of colour in science communication"](https://pmc.ncbi.nlm.nih.gov/articles/PMC7595127/), Nature Communications, 2020.
- **Why credible:** Peer-reviewed and widely cited; the authors publish the "scientific colour maps".
- **What was read:** Full paper.

#### Design standards it sets
1. **Scientific maps are perceptually uniform, ordered, readable with colour-vision deficiency and readable in greyscale.**
2. Data centred on a value need a diverging or multi-sequential map.
3. Quick signs of an unscientific map: uneven steps, red and green at similar lightness, a rainbow, and no claim of being scientific from its maker.
4. Always show a colour bar; do not stretch or squeeze a map.

#### Checks a skill could enforce
- Every continuous colour encoding has a colour bar or legend.
- No red and green data pair within about 10 L* of each other (our tolerance).
- Not a rainbow: the hue path does not span the spectrum while L* goes up and down.

#### Numbers worth keeping
- Jet can create a visual error of more than 7% of the displayed data variation.

### 7. Liu & Heer (2018): Somewhere over the rainbow [full]

- **Citation:** Y. Liu and J. Heer, ["Somewhere over the rainbow: an empirical assessment of quantitative colormaps"](https://idl.cs.washington.edu/files/2018-QuantitativeColor-CHI.pdf), CHI 2018.
- **Why credible:** Peer-reviewed crowdsourced experiment on nine common maps.
- **What was read:** Full paper.

#### Design standards it sets
1. **For continuous fields, multi-hue maps that ramp in lightness (viridis) are preferable;** single-hue maps suit discrete scales of about 5 to 7 classes but lose resolution over small spans.
2. **Drop jet:** worst for time and error.
3. **Very dark regions on white gave much higher error than colour models predict;** the authors expect the same for very light colours on dark backgrounds.
4. A diverging map erred more when compared values straddled the midpoint.

#### Checks a skill could enforce
- Ordered data in jet or a rainbow fail.
- Warn when values map to near-black entries on a white background (no threshold given).
- A single-hue classed map with more than about 7 bins warns.

#### Numbers worth keeping
- About 55 Mechanical Turk subjects in each of three experiments.
- Viridis and blues were faster than blueorange and jet; viridis made fewer errors than blues and jet.
- CIELAB or CAM02-UCS distance plus colour-name difference explained only R² = 0.108 of error.

### 8. Reda & Szafir (2021): Rainbows revisited [full]

- **Citation:** K. Reda and D. A. Szafir, ["Rainbows revisited: modeling effective colormap design for graphical inference"](https://par.nsf.gov/servlets/purl/10213649), IEEE TVCG, 2021.
- **Why credible:** Peer-reviewed, with a corpus of 235 maps and 15,840 judgements.
- **What was read:** Full paper.

#### Design standards it sets
1. **For judging which field comes from a different model, maps crossing many nameable colours were more accurate than single-hue ramps;** rainbows, jet and turbo scored highest, with no more false positives.
2. Maximise the range of nameable colours, or its proxy, the log of the map's CIELAB arc length.
3. Weigh this against colour-blind access; plasma combines high name variation with monotonic luminance.

#### Checks a skill could enforce
- Score candidate maps by log CIELAB arc length as a proxy for discriminating power.
- Prefer multi-hue maps with monotonic lightness (plasma, viridis) as the compromise.

#### Numbers worth keeping
- 180 participants; accuracy by family: rainbow 69.1%, multi-hue 67.4%, diverging 66.2%, single-hue 63.3% (chance 25%).
- Log arc length correlates with name variation at r = 0.946; each step raises the odds of a correct inference 1.2 times.

### 9. Quinan, Padilla, Creem-Regehr & Meyer (2019): implicit discretization of rainbows [abstract]

- **Citation:** P. S. Quinan et al., ["Examining implicit discretization in spectral schemes"](https://vdl.sci.utah.edu/publications/2019_eurovis_implicit-discretization/), EuroVis 2019.
- **Why credible:** Peer-reviewed perception study.
- **What was read:** The abstract only.

#### Design standards it sets
1. **People split rainbow maps into hue bands** and largely agree where the bands fall, but the bands shift with the data.

#### Checks a skill could enforce
- If a spectral map is used, put band edges on meaningful values or use a stepped legend (inference).

#### Numbers worth keeping
- None read.

### 10. Schloss et al. (2019): Mapping color to meaning in colormap data visualizations [full]

- **Citation:** K. B. Schloss et al., "Mapping color to meaning in colormap data visualizations", IEEE TVCG 25(1), 2019 (DOI 10.1109/TVCG.2018.2865147), read in a [third-party PDF copy](http://robingutzen.com/publications/slides/2020-06-25_IT-Design-Talk_Color/images/2019-Schloss-Mapping_Color_to_Meaning_in_Colormap_Data_Visualizations.pdf).
- **Why credible:** Peer-reviewed perception experiments.
- **What was read:** Full paper.

#### Design standards it sets
1. **Readers assume darker means more** unless the map appears to fade into the background, in which case they assume more opaque means more; that reverses on dark backgrounds.
2. For charts shown on several backgrounds, encode larger values as darker and avoid maps that appear to fade into any background.

#### Checks a skill could enforce
- On a light background, larger values have lower L*.
- Flag maps whose low end converges on the background colour, especially on dark backgrounds.

#### Numbers worth keeping
- Two experiments with 30 and 36 undergraduates; responses were faster with dark-is-more encoding.

### 11. Ware, Stone & Szafir (2023): Rainbow colormaps are not all bad [full]

- **Citation:** C. Ware, M. Stone and D. A. Szafir, ["Rainbow colormaps are not all bad"](https://repository.library.noaa.gov/view/noaa/58953/noaa_58953_DS1.pdf), IEEE Computer Graphics and Applications, 2023.
- **Why credible:** Peer-reviewed review by three leading colour researchers.
- **What was read:** Full paper.

#### Design standards it sets
1. The case against rainbows: non-monotonic lightness distorts shape, non-uniformity distorts variation, hue bands create false divisions.
2. **The case for: rainbows have repeatedly been most accurate for reading a value off a key,** and rainbows with a diverging lightness profile (Turbo) keep much of that benefit.
3. **Resolving small features depends mostly on the gradient of L*;** flat stretches resolve little.
4. Align hue bands with meaningful breaks (a "colour ruler" on quartiles). Information carried by luminance survives every type of colour-vision deficiency.

#### Checks a skill could enforce
- Compute dL*/dx along the map and flag near-zero stretches.
- If hue bands are visible, their edges sit on meaningful breaks.

#### Numbers worth keeping
- Tableau's density rainbow places blue at 0%, green 25%, yellow 50%, orange 75%, red 100%.

### 12. Brewer and Harrower (2003): ColorBrewer scheme notes [full page; paper not read]

- **Citation:** [ColorBrewer "learn more" page](https://colorbrewer2.org/learnmore/schemes_full.html), accompanying Harrower & Brewer (2003).
- **Why credible:** The standard cartographic palette set, embedded in most plotting libraries.
- **What was read:** The scheme notes page.

#### Design standards it sets
1. **Sequential:** light for low, dark for high, with lightness doing most of the work.
2. **Diverging:** a light midpoint with dark contrasting hues at both ends; move the midpoint by dropping classes from one side.
3. **Qualitative:** hue does the work with subtle lightness differences; paired schemes give related categories a light–dark pair; accent schemes highlight a few classes.

#### Checks a skill could enforce
- On a light background, a sequential map runs low-light to high-dark; a diverging map's lightest class sits at the reference value.

#### Numbers worth keeping
- None beyond the schemes.

### 13. Smart, Wu & Szafir (2019): Color crafting [full]

- **Citation:** S. Smart, K. Wu and D. A. Szafir, ["Color crafting: automating the construction of designer quality color ramps"](https://arxiv.org/abs/1908.00629), IEEE TVCG, 2019.
- **Why credible:** Peer-reviewed, built from 222 designer ramps.
- **What was read:** Full paper.

#### Design standards it sets
1. **Designer ramps follow gently curved paths through CIELAB** with small hue and chroma shifts; ramps generated from these curves were as accurate and pleasing as designer ramps and beat straight two-point interpolation.

#### Checks a skill could enforce
- When generating a ramp from one seed, prefer a curved path with a wide lightness range over straight interpolation (inference).

#### Numbers worth keeping
- 222 ramps (180 sequential, 42 diverging); the straight-line baseline used seeds about 61 L* apart on average and still underperformed.

### What the scale sources add up to

A recipe for ordered data: pick a sequential or diverging map from a vetted set (viridis, cividis, plasma, Crameri's maps, ColorBrewer or Tol); check L* monotonicity (or J′), step evenness, greyscale order and order under deuteranomaly simulation. Dark-is-more (Schloss) and "dark ends hurt on white" (Liu & Heer) pull against each other; the common fix is to stop the dark end short of black (Kovesi's floor of about L* 10). **For OKLCH ramps:** build them as monotonic paths in OKLCH L, bring out-of-gamut colours back by reducing chroma at fixed L and h, then run the lightness checks in CIELAB too, because every published threshold here is defined there. No source read gives a numeric tolerance for "evenly spaced" steps.

---

## Categorical colours: how many, how far apart, which

**Keep categorical palettes small:** at most 7 equal-lightness colours stayed fast to find (Healey 1996); Tol switches scheme type above 9; Chartability flags more than 5 categories; Datawrapper suggests a base palette of 3 to 10. **Make neighbouring colours differ in lightness as well as hue, scale the difference to the mark** (small points and thin lines need several times the textbook difference; Szafir 2018), check under colour-vision simulation, and use meaningful colours when categories have them. Every published distance threshold found is in CIELAB or CIEDE2000.

### 14. Healey (1996): Choosing effective colours for data visualization [full]

- **Citation:** C. G. Healey, ["Choosing effective colours for data visualization"](https://www.cs.ubc.ca/sites/default/files/tr/1996/TR-96-10_0.pdf), UBC technical report TR-96-10 (IEEE Visualization 1996).
- **Why credible:** A classic controlled search experiment on categorical colour.
- **What was read:** Full report.

#### Design standards it sets
1. **Colours stay quick to find only if colour distance, linear separability and colour category are controlled together;** colour category alone is not enough.

#### Checks a skill could enforce
- More than 7 equal-lightness hues means slower, less accurate search.
- No two palette colours fall in the same colour-name category (two greens).

#### Numbers worth keeping
- Up to 7 colours could each be found rapidly and accurately; at 9 colours errors rose to 8.1% overall and about 14% for green, green-yellow and red-purple targets.

### 15. Szafir (2018): Modeling color difference for visualization design [full]

- **Citation:** D. A. Szafir, ["Modeling color difference for visualization design"](https://par.nsf.gov/servlets/purl/10074616), IEEE TVCG (VIS 2017), 2018.
- **Why credible:** Peer-reviewed crowdsourced model of noticeable colour difference by mark type and size.
- **What was read:** Full paper.

#### Design standards it sets
1. **Noticeable colour difference shrinks as marks grow;** bars and lines are easier to tell apart than points of the same thickness; real web viewing needs larger differences than lab colour science predicts.
2. Choose a minimum mark size and detection probability, then rescale CIELAB per axis.

#### Checks a skill could enforce
- Convert each mark's smallest dimension to visual angle (the paper assumes 96 dpi at 30 inches: 0.25° is about 6 px, 2° about 50 px).
- Compute a size-normalised difference per CIELAB axis, ND = p / (c + k/s), and require every adjacent pair of series or ramp steps to reach a normalised ΔE of at least 1 at p = 50% (higher p for robustness). The constants for points and lines were recovered from the PDF text and should be verified against the paper before coding.

#### Numbers worth keeping
- Differences were detected more often on L* (74.9%) than on a* (61.7%) or b* (60.2%): evidence for separating by lightness.
- A 2° scatterplot point needed about 3 times the lab-predicted difference.
- 13 of 18 ColorBrewer 9-step sequential ramps lose at least one noticeable step at Tableau-like sizes (10 px points, 4 px lines). All thresholds are CIELAB.

### 16. Stone, Albers Szafir & Setlur (2014): an engineering model for colour difference by size [via]

- **Citation:** M. Stone, D. Albers Szafir and V. Setlur, "An engineering model for color difference as a function of size" (2014), known through [Szafir 2018](https://par.nsf.gov/servlets/purl/10074616) and [Colorgorical](http://gramaz.io/pdf/gramazio-2016-ccd.pdf).
- **Why credible:** The base model both later papers build on.
- **What was read:** Not read (Tableau's site returned 403); described by the two papers above.

#### Design standards it sets
1. A crowdsourced CIELAB model of the difference noticed 50% of the time for marks of a given size.

#### Checks a skill could enforce
- Used as a floor in Colorgorical (below).

#### Numbers worth keeping
- None read directly.

### 17. Gramazio, Laidlaw & Schloss (2017): Colorgorical [full]

- **Citation:** C. C. Gramazio, D. H. Laidlaw and K. B. Schloss, ["Colorgorical: creating discriminable and preferable color palettes"](http://gramaz.io/pdf/gramazio-2016-ccd.pdf), IEEE TVCG, 2017.
- **Why credible:** Peer-reviewed palette generator tested against ColorBrewer, Microsoft and Tableau palettes.
- **What was read:** Full preprint.

#### Design standards it sets
1. **Trade discriminability against preference;** score perceptual distance (CIEDE2000), name difference and pair preference.
2. **A palette is only as good as its worst pair,** so the minimum pairwise score is what matters.

#### Checks a skill could enforce
- Minimum pairwise CIEDE2000 across the palette, compared with Stone et al.'s size-based noticeable difference.
- Every colour within L* 25 to 85, so it shows on both black and white.
- No colour in the disliked dark yellow-green region (CIE LCh L 35 to 75, h 85° to 114°).

#### Numbers worth keeping
- Floor: Stone et al.'s noticeable difference at 1/3° of visual angle, times 3.
- Pair-preference models stopped predicting well at 8 colours; palettes were as discriminable and at least as preferred as ColorBrewer and Tableau.

### 18. Lin, Fortuna, Kulkarni, Stone & Heer (2013): semantically resonant colours [full]

- **Citation:** S. Lin et al., ["Selecting semantically-resonant colors for data visualization"](https://tableau.com/sites/default/files/2023-01/2013-SemanticColor-EuroVis_0.pdf), EuroVis 2013.
- **Why credible:** Peer-reviewed, with 144 and 302 participants.
- **What was read:** Full paper.

#### Design standards it sets
1. **When categories have colour associations (fruit, oceans, brands), assign matching colours** from a palette that is already perceptually sound; the gain is largest for concrete categories.

#### Checks a skill could enforce
- Strongly colour-associated category names do not get contradicting colours ("banana" in blue).

#### Numbers worth keeping
- About 1 s faster per question (9.1 s with default colours against 8.1 to 8.2 s; d about 0.15).

### 19. Okabe & Ito (2002–2008): Color Universal Design [full]

- **Citation:** M. Okabe and K. Ito, ["Color Universal Design"](https://jfly.uni-koeln.de/color/).
- **Why credible:** The source of the most widely used colour-blind-safe categorical palette.
- **What was read:** The full page; the eight colours appear only as an image there.

#### Design standards it sets
1. **Label elements directly rather than relying on a key; pair colour with shape, line style or hatching;** thicker lines and larger symbols.
2. Magenta rather than red alongside green; no red text on dark backgrounds or red on green.
3. Alternate warm and cool colours; same-temperature pairs must differ clearly in brightness or saturation.
4. Do not refer to elements only by colour name.

#### Checks a skill could enforce
- Every colour-coded series also has a direct label or a distinct marker or dash.
- No red text on dark or green backgrounds.
- Same-temperature pairs differ clearly in lightness.

#### Numbers worth keeping
- Red–green deficiency in about 1 in 12 European men, 1 in 20 Asian men, 1 in 25 African men; three white male reviewers have about a 22% chance that at least one is colour-blind.

### 20. Tol (current): colour schemes [full page; technical note not read]

- **Citation:** P. Tol, [colour schemes and notes](https://sronpersonalpages.nl/~pault/).
- **Why credible:** Widely used colour-blind-safe schemes designed with CIEDE2000 and print gamut in mind.
- **What was read:** The notes page; the PDF technical note was not read.

#### Design standards it sets
1. **Qualitative colours are distinct for all readers, distinct from black and white, distinct on screen and paper, and go together.**
2. **For more than 9 distinct colours, change approach** (a banded sequential or rainbow scheme).
3. Diverging schemes do not survive greyscale; the high-contrast scheme and YlOrBr do; a discrete rainbow must not be interpolated.
4. Colour-blind confusion pairs to avoid: yellow and green, blue and violet, cyan, pink and grey.
5. Simulators are approximate; the pale scheme is for backgrounds behind black text only.

#### Checks a skill could enforce
- More than 9 categorical colours: facet, group or label instead.
- No palette contains both members of a confusion pair at similar lightness.
- If greyscale matters, use the high-contrast scheme or YlOrBr.

#### Numbers worth keeping
- Bright (7): #4477AA #EE6677 #228833 #CCBB44 #66CCEE #AA3377 #BBBBBB. High-contrast (3, greyscale-safe): #004488 #DDAA33 #BB5566. Muted (9) with #DDDDDD for bad data.
- The "dark" scheme reaches at least 4.5:1 against white.

### 21. Muth (2020, 2022): Datawrapper on palettes for style guides and more beautiful colours [full]

- **Citation:** L. C. Muth, ["A detailed guide to colors in data vis style guides"](https://www.datawrapper.de/blog/colors-for-data-vis-style-guides/) (2022) and ["How to pick more beautiful colors for your data visualizations"](https://www.datawrapper.de/blog/beautifulcolors/) (2020).
- **Why credible:** Practitioner guidance from a charting-tool team, consistent with the research above.
- **What was read:** Both posts.

#### Design standards it sets
1. **Start a categorical palette with 3 to 10 colours of different lightness** so they separate in black-and-white; colours stay distinct at every size they appear; less saturated versions for large areas.
2. **Keep a data grey** for "other", "no data" and context; non-data greys run from lightest (gridlines) to darkest (titles).
3. Faded marks keep an opaque outline. Gradients need a wide lightness range; a diverging scale is two sequential scales joined at their lightest colours.
4. Dark mode: either a separate palette or one tuned to work on both, checked in LCh lightness.
5. Size the palette by auditing the last 30 to 50 charts; prefer labels or patterns to adding colours.
6. A few hues plus neighbours (blue with yellow, orange or red is a versatile colour-blind-safe base); greens lean yellow or blue; avoid pure hues and neon; give categorical colours similar visual weight; avoid both too little contrast (pastel lines) and too much.

#### Checks a skill could enforce
- Neighbouring categorical colours differ in lightness, not just hue.
- Sequential gradients span a wide lightness range.
- No colour with saturation and brightness both near maximum; hues at least 5° to 10° off the pure hues.
- A light background has lightness above 95% and saturation below 7%; a dark background lightness of 10% to 25%, never pure black (HSB units).

#### Numbers worth keeping
- Gradients that meet 3:1 against the background cover only about half the lightness range, and most real-world palettes fail 3:1; the author argues the rule was not designed for data visualisation.

### 22. R Core (2019): A new palette() for R [full]

- **Citation:** R developer blog, ["A new palette() for R"](https://developer.r-project.org/Blog/public/2019/11/21/a-new-palette-for-r/), November 2019.
- **Why credible:** The rationale for a language's default palette change.
- **What was read:** The full post; authors not captured in the read.

#### Design standards it sets
1. The old default was too saturated and its lightness varied too much (yellow far lighter than blue); the new palette, chosen in HCL, balances chroma and luminance so no colour dominates and stays distinguishable under deutan and protan simulation.

#### Checks a skill could enforce
- Simulate deutan and protan and check the minimum pairwise difference.
- No palette colour is far lighter than the rest.

#### Numbers worth keeping
- None (hex values appear only as images).

### What the categorical sources add up to

- **Limits:** 5 categories as a soft limit (Chartability); 7 for colours that must be found quickly (Healey; Liu & Heer's 5 to 7 classes); 9 to 10 as a hard ceiling (Tol 9, Datawrapper 10, Tableau 10 and Observable 10 by name, rationale not read). Beyond that, merge into a grey "other", facet or label directly.
- **Distance floor:** Szafir's size-aware normalised ΔE of at least 1 at p = 50% for the actual mark size (prefer 80%), or more crudely Colorgorical's three times Stone's difference at 1/3°. Both are CIELAB; compute them in CIELAB even in an OKLCH-first workflow.
- **Lightness band:** categorical colours within L* 25 to 85, with adjacent series differing in lightness, not just hue.
- **Grey and emphasis:** reserve a neutral grey for "other" or "no data"; no single colour dominates.
- **Gaps:** the Observable10 and Tableau 10 rationales were not read (HTTP 429 and 403); no validated categorical threshold in OKLab exists in the sources; nothing tests how many colours people can remember, as opposed to find.

---

## Colour-vision deficiency: prevalence, simulation and tools

**About 8% of men of European ancestry and 0.4% to 0.5% of women have red–green deficiency; 4% to 6.5% of Chinese and Japanese men.** Mild deuteranomaly is by far the most common type. Simulate full protan or deutan loss with Viénot (1999) or Brettel (1997), tritan with Brettel, and milder anomalous forms with Machado (2009). Always convert sRGB to linear light first. Simulations approximate and overstate the loss for most people with colour-vision deficiency.

### 23. Birch (2012): Worldwide prevalence of red-green color deficiency [abstract and tables]

- **Citation:** J. Birch, ["Worldwide prevalence of red-green color deficiency"](https://opg.optica.org/josaa/abstract.cfm?uri=josaa-29-3-313), JOSA A 29(3):313–320, 2012.
- **Why credible:** Peer-reviewed review of prevalence surveys.
- **What was read:** The abstract and the tables shown on the publisher page.

#### Design standards it sets
1. None; a prevalence source for the audience-size argument.

#### Checks a skill could enforce
- None directly.

#### Numbers worth keeping
- European men 7.75% to 8.95%, women 0.36% to 0.50%; Chinese men 4.0% to 6.5%; Japanese men 3.82% to 5.85%.
- By type, as a share of European men: deuteranomaly about 4.6% to 5.1% (the most common in every study), deuteranopia about 1.0% to 1.4%, protanomaly about 1.0% to 1.2%, protanopia about 0.9% to 1.3%.

### 24. Machado, Oliveira & Fernandes (2009): a physiologically based model for CVD simulation [project page]

- **Citation:** G. M. Machado, M. M. Oliveira and L. A. F. Fernandes, [project page](https://www.inf.ufrgs.br/~oliveira/pubs_files/CVD_Simulation/CVD_Simulation.html) for "A physiologically-based model for simulation of color vision deficiency", IEEE TVCG, 2009.
- **Why credible:** Peer-reviewed; its matrices are used by colorspacious and cividis.
- **What was read:** The project page; the paper was not read.

#### Design standards it sets
1. One model covers normal vision, anomalous trichromacy and dichromacy, with a severity from 0 to 1; each simulation is a single 3 × 3 matrix applied to RGB.

#### Checks a skill could enforce
- Simulate protanomaly, deuteranomaly and tritanomaly at severities 0.6 and 1.0 with the published matrices.

#### Numbers worth keeping
- 33 matrices (11 severities × 3 types); about 200 million people worldwide have colour-vision deficiency, per the page.

### 25. DaltonLens (2021): Review of open source color blindness simulations [full; companion partial]

- **Citation:** DaltonLens, ["Review of open source color blindness simulations"](https://daltonlens.org/opensource-cvd-simulation/) (October 2021, updated November 2021) and ["Understanding CVD simulation"](https://daltonlens.org/understanding-cvd-simulation/).
- **Why credible:** A careful practitioner review that tested tools and took feedback from colour-blind users; not peer-reviewed.
- **What was read:** The review in full and the companion in part.

#### Design standards it sets
1. **Protanopia and deuteranopia:** Viénot 1999, Brettel 1997 and Machado 2009 are all solid, with a slight edge to Viénot. **Tritanopia:** only Brettel is valid among those reviewed. **Anomalous trichromacy:** Machado.
2. **Never use Coblis v1 / "ColorMatrix";** code based on Fidaner et al. (2005) skips sRGB decoding and makes colours too dark.
3. **Linearise sRGB before simulating.**

#### Checks a skill could enforce
- The skill's simulation code decodes sRGB to linear first, uses Viénot or Brettel for dichromacy and Machado for severity, and never the ColorMatrix coefficients.
- Run every palette through deuteranopia, protanopia and tritanopia and compare minimum pairwise differences.

#### Numbers worth keeping
- Validation studies often use fewer than 10 people and almost never test tritanopes; anomalous trichromats are the majority, and dichromat simulations look too strong for them.

### 26. colorspacious (current): reference documentation [full]

- **Citation:** [colorspacious reference](https://colorspacious.readthedocs.io/en/latest/reference.html).
- **Why credible:** The Python library behind viridis and cividis's analyses.
- **What was read:** The reference page.

#### Design standards it sets
1. Simulates colour-vision deficiency with Machado's matrices at severity 0 to 100; `deltaE` is Euclidean distance in CAM02-UCS by default; there is no CIEDE2000.

#### Checks a skill could enforce
- Python route: convert with the "sRGB1+CVD" space at a given type and severity, then compute `deltaE` in CAM02-UCS between palette pairs.

#### Numbers worth keeping
- Matrices published at multiples of 10 and interpolated between.

### What the deficiency sources add up to

Wording for the skill: **about 1 in 12 men and 1 in 200 women of European ancestry, fewer in East Asian and African populations, mostly mildly anomalous rather than dichromats** (Birch; Okabe & Ito). Check recipe: simulate deutan, protan and tritan at full severity (Viénot for protan and deutan, Brettel for tritan, as Color Oracle and DaltonLens do); check every pair of series stays separable, using the same size-aware floor as for normal vision; lightness difference is the most robust separator under all three. A passing simulation is evidence, not proof, which is why "never colour alone" still matters. No peer-reviewed head-to-head accuracy benchmark of simulators was found.

---

## Perceptual colour spaces: OKLab and OKLCH against CIELAB and CIEDE2000

**OKLab and OKLCH are good spaces to build palettes and ramps in:** better hue linearity than CIELAB (especially for blue), lightness that tracks CIELAB L* closely, and a CSS standard with a distance (ΔEOK) and a 0.02 just-noticeable difference defined as equal to ΔE2000 = 2. **But every chart-specific discrimination threshold found comes from CIELAB, CIEDE2000 or CAM02-UCS** (mark-size noticeable differences, palette floors, lightness ranges), and OKLab's author does not claim its Euclidean distance as a validated colour-difference metric.

### 27. Ottosson (2020): A perceptual color space for image processing [full]

- **Citation:** B. Ottosson, ["A perceptual color space for image processing"](https://bottosson.github.io/posts/oklab/), 2020.
- **Why credible:** The definition of OKLab, since adopted into CSS.
- **What was read:** The full post.

#### Design standards it sets
1. OKLab is an opponent space designed to predict lightness, chroma and hue well and to blend evenly without hue shifts, assuming D65 white and normal viewing.
2. Lightness and chroma were fitted to CAM16-generated data, hue to IPT hue-uniformity data; the a/b plane is scaled so lightness-to-chroma ratios match CIEDE2000 near mid grey.
3. **Errors were measured with CIEDE2000; the post does not claim Euclidean OKLab distance as a colour-difference formula** or report behaviour at large differences.

#### Checks a skill could enforce
- Build ramps in OKLCH (monotonic L, controlled C, smooth h).
- Do not treat raw Euclidean OKLab distance as a calibrated threshold unless a source defines one.

#### Numbers worth keeping
- RMS error (L, C, h): OKLab 0.20, 0.81, 0.49; CIELAB 1.70, 1.84, 0.69; HSV 11.59, 3.38, 1.10.

### 28. Levien (2021): An interactive review of Oklab [full]

- **Citation:** R. Levien, ["An interactive review of Oklab"](https://raphlinus.github.io/color/2021/01/18/oklab-critique.html), 2021.
- **Why credible:** An independent expert review by a colour and graphics engineer.
- **What was read:** The full post.

#### Design standards it sets
1. OKLab's lightness tracks CIELAB L* much better than IPT's; hue linearity is a large improvement over CIELAB; recommended for gradients and most jobs CIELAB does today.
2. **Open question:** the pure cube root gives less contrast near black than CIELAB.

#### Checks a skill could enforce
- Keep a ramp's dark end off near-black, or check dark-end steps in CIELAB.

#### Numbers worth keeping
- None beyond the comparisons.

### 29. W3C (2026): CSS Color Module Level 4 [partial]

- **Citation:** W3C, [CSS Color Module Level 4](https://www.w3.org/TR/css-color-4/), Candidate Recommendation Draft, 7 December 2026.
- **Why credible:** The web standard that defines `oklch()` and its gamut mapping.
- **What was read:** §3.1, §9 and §14.

#### Design standards it sets
1. **Why OKLab was added:** CIE LCH turns saturated blue purple as chroma drops, its hue is imperfectly uniform, and it over-predicts high-chroma differences (§9.1).
2. OKLab's colour difference is plain Euclidean distance (ΔEOK); its hue angles are similar to but not the same as CIE LCH hues (§9.2).
3. **CSS gamut mapping holds L and h fixed in OKLCH and lowers chroma until the colour fits** (§14.2).
4. Colour must not be the only way information is conveyed (§3.1, citing WCAG 1.4.1).

#### Checks a skill could enforce
- ΔEOK below 0.02 means "not noticeably different" for large patches.
- Bring out-of-gamut palette colours into sRGB with the CSS method rather than RGB clipping.

#### Numbers worth keeping
- OKLCH L runs 0 to 1, C 0 to 0.4 (rarely above 0.5); one JND is 0.02 ΔEOK, set equal to ΔE2000 = 2 (§14.2.1).

### What the colour-space sources add up to

**A rough bridge, ΔEOK ≈ ΔE2000 / 100, holds only near threshold,** because that is how CSS equates the two noticeable-difference values; no source validates it at chart-scale differences. **The practical rule: build in OKLCH, check each threshold in the space where it was defined** (CIELAB L* for lightness ranges; Szafir's size-scaled CIELAB ΔE for mark discrimination; CIEDE2000 for Tol- and Colorgorical-style distances; CAM02-UCS for viridis- and cividis-style uniformity), using colorjs.io or culori in JavaScript or colorspacious in Python. **ΔEOK ≥ 0.02 is far too small a floor for categorical series:** it is a large-patch threshold, and a 0.5° point needs about 10.47 ΔE on CIELAB a*, roughly five times the CSS JND of 2. If an OKLab-only screen is unavoidable, about 0.10 ΔEOK for small points is a back-of-envelope figure (10.47 ÷ 100), unvalidated and doubly approximate. The palette audit in Part 8 screened with OKLab distance × 100 thresholds taken from the bundled `dataviz` skill (at least 15 under normal vision, at least 8 under simulation) and reports CIEDE2000 alongside as a cross-check, so its counts should be read with this in mind. No published experiment measures noticeable differences in OKLab for chart marks.

---

## Text and mark contrast: WCAG 2.2 and the status of WCAG 3

**WCAG 2.2 requires:** 3:1 against adjacent colours for every graphical part needed to understand a chart (1.4.11), unless visible labels and values or a table carry the same information; 4.5:1 for text and 3:1 for large text (1.4.3); colour not as the only cue (1.4.1), where a 3:1 lightness difference counts as a second cue unless meaning depends on naming specific colours; and a short alternative plus a long description, ideally with the data table (1.1.1). **WCAG 3 (Working Draft, September 2026) still has no contrast algorithm;** APCA is not named in it, and WCAG 2.x remains the testable standard.

### 30. W3C (2023): WCAG 2.2 Understanding 1.4.11, non-text contrast [full]

- **Citation:** W3C, [Understanding SC 1.4.11 Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html).
- **Why credible:** The normative accessibility standard's own explanation.
- **What was read:** The full page.

#### Design standards it sets
1. **Graphical parts required to understand the content need at least 3:1 against adjacent colours.**
2. Each line in a line chart must contrast with the background; lines need not contrast with each other when they rarely overlap. **Pie slices must be distinguishable from each other** when proportions are shown only graphically; a darker outline fixes this.
3. Not required when visible text labels and values convey the same information, when a data table is available, or for decoration; heat maps may fall under the "essential" exception.
4. Test by hiding the parts that fail 3:1 and seeing whether the meaning survives. Thin lines render fainter than their colour because of anti-aliasing.

#### Checks a skill could enforce
- Each series colour reaches 3:1 against the plot background unless every value is labelled or a table is provided.
- Adjacent fills (stacked bars, pie slices, map regions) reach 3:1 between neighbours, or have a separating stroke at 3:1 against both.

#### Numbers worth keeping
- No rounding: 2.999:1 fails. Test the colours defined in code, not as rendered.

### 31. W3C (2023): WCAG 2.2 Understanding 1.4.3, contrast minimum [full]

- **Citation:** W3C, [Understanding SC 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).
- **Why credible:** The normative standard.
- **What was read:** The full page.

#### Design standards it sets
1. **Text needs 4.5:1; large text 3:1;** exceptions for incidental text and logotypes. Chart labels are text, so they plausibly fall under this criterion (an inference; the page does not say so).

#### Checks a skill could enforce
- Axis, tick and data labels, legends and annotations reach 4.5:1 against what is actually behind them (3:1 if large); labels on coloured bars are checked against the fill.

#### Numbers worth keeping
- Contrast ratio = (L1 + 0.05) / (L2 + 0.05), from 1 to 21; large text is at least 18 pt or 14 pt bold (about 24 px or 18.5 px); 4.499:1 fails.

### 32. W3C (2023): WCAG 2.2 Understanding 1.4.1, use of colour [full]

- **Citation:** W3C, [Understanding SC 1.4.1 Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html).
- **Why credible:** The normative standard.
- **What was read:** The full page.

#### Design standards it sets
1. **Colour cannot be the only visual means of conveying information.** A lightness difference of at least 3:1 counts as an extra cue, but when meaning depends on telling specific colours apart, add a non-colour indicator regardless.
2. Failure F13: a chart encoded only by colour with a text alternative that omits it; technique G111: colour plus pattern.

#### Checks a skill could enforce
- Every colour-coded distinction also has a label, marker shape, dash or texture, or the colours differ by at least 3:1 and the reader never has to name a colour.

#### Numbers worth keeping
- 3:1 as the lightness difference that counts as a second cue.

### 33. W3C (2023): WCAG 2.2 Understanding 1.1.1, non-text content [full]

- **Citation:** W3C, [Understanding SC 1.1.1 Non-text Content](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html).
- **Why credible:** The normative standard.
- **What was read:** The full page.

#### Design standards it sets
1. **Charts need a short text alternative plus a long description** that names the chart type, summarises the data and trends at a level comparable to the chart, and gives the data in a table where practical; failure F67 is a long description that does not carry the same information.

#### Checks a skill could enforce
- Every exported chart has alt text naming chart type and subject, and a long description or data table nearby or linked.

#### Numbers worth keeping
- None.

### 34. W3C (2026): WCAG 3.0 Working Draft [partial]

- **Citation:** W3C, [WCAG 3.0 Working Draft](https://www.w3.org/TR/wcag-3.0/), 10 September 2026.
- **Why credible:** The successor standard in development.
- **What was read:** About the first 100,000 characters.

#### Design standards it sets
1. Text contrast uses a placeholder measure still to be decided, probably with a size and weight factor; graphical object contrast has no value set; information is not conveyed by hue alone. APCA is not named.

#### Checks a skill could enforce
- None new; keep the WCAG 2.2 ratios as the computable checks and offer APCA at most as an extra diagnostic.

#### Numbers worth keeping
- None yet.

### What the contrast sources add up to

For every chart: text at 4.5:1 (large 3:1) against its actual background; each series mark at 3:1 against the plot background; adjacent fills at 3:1 or separated by a 3:1 stroke; thin lines given a margin above 3:1. **Where 3:1 clashes with good gradients** (Datawrapper: 3:1 gradients cover only about half the lightness range, so light ramp steps fail against white), WCAG's own way out is labels or values, a data table, or the "essential" exception for heat maps; the skill should require one of those rather than compress the ramp. No source measures projector contrast loss; the 4.5:1 and 3:1 rules plus Kovesi's L* 10 to 95 range are the best proxies.

---

## Accessible charts beyond colour

**Beyond colour, the chart must be found and announced by screen readers:** a short alternative (chart type, subject and key trend, in neutral wording), a sortable data table, and redundant encodings (direct labels, markers, dashes, textures). Screen-reader users without these extracted information 61% less accurately and took 211% longer (Sharif et al. 2021).

### 35. Elavsky, Bennett & Moritz (2022): Chartability [full heuristics site; paper not read]

- **Citation:** F. Elavsky, C. Bennett and D. Moritz, [Chartability heuristics (POUR-CAF)](https://chartability.github.io/POUR-CAF/), with the EuroVis 2022 paper.
- **Why credible:** The most complete published accessibility audit for data visualisation, built with disabled practitioners.
- **What was read:** The heuristics site in full; the paper's evaluation was not read.

#### Design standards it sets
1. **50 heuristics under seven principles,** 14 of them critical: low contrast; content only visual; small text; seizure risk; one input type; no interaction cues; controls overriding assistive technology; no explanation of purpose or how to read; no title, summary or caption; inappropriate reading level; no table; inappropriate data density; tedious navigation; user style changes ignored.
2. **Audit the critical set first; an inconclusive test counts as a failure;** justify every failure left in; aim for zero critical failures.

#### Checks a skill could enforce
- Marks and large text above 3:1; regular text above 4.5:1.
- No meaning by colour alone; categorical schemes have texture, shape, size or dash; the palette passes a colour-vision checker without major warnings.
- At least 1 px of white space between adjacent elements.
- No text under 9 pt (12 px).
- **At most one x and one y axis (no dual axes), no 3-D unless the data are 3-D, at most 5 categories.**
- Animations between 250 ms and 2 s; anything longer or looping can be paused.

#### Numbers worth keeping
- A casual expert check takes about 30 minutes; a full pass takes a newcomer 2 to 8 hours.

### 36. Lundgard & Satyanarayan (2022): four levels of semantic content [partial]

- **Citation:** A. Lundgard and A. Satyanarayan, ["Accessible visualization via natural language descriptions: a four-level model of semantic content"](https://vis.csail.mit.edu/pubs/vis-text-model/), IEEE TVCG (VIS 2021), 2022.
- **Why credible:** Peer-reviewed, with blind and sighted evaluators.
- **What was read:** Sections 3 to 6.

#### Design standards it sets
1. **Four levels of description:** L1 the chart's construction (type, title, axes, encodings); L2 statistics (extremes, means, correlations); L3 perceptual patterns (trends, exceptions); L4 context and interpretation.
2. **Blind readers ranked L2 and L3 most useful and mostly did not want the author's interpretation;** sighted readers ranked L3 and L4 highest. L1 alone is nearly useless; combine levels and tailor to the audience.

#### Checks a skill could enforce
- A chart description contains at least one L2 statement (a number such as an extreme or mean) and one L3 statement (a trend).
- L4 interpretation stays out of the alt text and goes in the prose for sighted readers.

#### Numbers worth keeping
- 582 descriptions of 50 charts by 120 people; 30 blind and 90 sighted evaluators; about 63% of blind readers said to avoid editorialising.

### 37. Jung et al. (2022): Communicating visualizations without visuals [full]

- **Citation:** C. Jung et al., ["Communicating visualizations without visuals: investigation of visualization alternative text for people with visual impairments"](https://ar5iv.labs.arxiv.org/html/2108.03657), IEEE TVCG, 2022.
- **Why credible:** Peer-reviewed; a corpus study of 7,493 figures plus interviews with 22 blind or low-vision participants.
- **What was read:** Full paper.

#### Design standards it sets
1. **Open with the chart type and a topic summary;** give axes and their ranges; describe trends using data values rather than colours, with the range each trend holds over; mention the colour mapping only if it encodes categories.
2. Layer the description: brief first, then a signal that details follow.
3. **For complex charts, provide a sorted, captioned data table** with short column names and the sort order stated.
4. **Plain, objective language,** without judgement words such as "only" or "very large".
5. For SVG charts, add a fallback image with alt text, since some screen readers ignore `<desc>`.

#### Checks a skill could enforce
- The alt text's first sentence names the chart type; axes and ranges are present; no subjective adjectives (a word list); a table exists for any chart with more than a handful of values.

#### Numbers worth keeping
- 40% of figures in 2,278 publications had alt text (0% at VIS and TVCG); none of 30 sampled news charts had any; most participants wanted 2 to 8 sentences.

### 38. Sharif, Chintalapati, Wobbrock & Reinecke (2021): screen-reader users and online charts [full]

- **Citation:** A. Sharif, S. S. Chintalapati, J. O. Wobbrock and K. Reinecke, ["Understanding screen-reader users' experiences with online data visualizations"](https://faculty.washington.edu/wobbrock/pubs/assets-21.01.pdf), ASSETS 2021.
- **Why credible:** Peer-reviewed controlled study with screen-reader users.
- **What was read:** Full paper.

#### Design standards it sets
1. **Make charts discoverable** with alt text plus ARIA, so screen readers do not announce "blank", "frame" or "graphic".
2. **A holistic summary first and a drill-down table second.**

#### Checks a skill could enforce
- Exported HTML or SVG charts have an accessible name (`role="img"` plus `aria-label`, or alt), a summary and an attached data table.

#### Numbers worth keeping
- **Screen-reader users extracted information 61.48% less accurately and took 210.96% longer.**
- Correct answers: 87% for other users, 34% for screen-reader users; by library for screen-reader users, Google Charts (which appends a table) 73%, D3 17%, Chart.js 11%.

### 39. Kim, Joyner, Riegelhuth & Kim (2021): accessible visualization survey [full, skimmed]

- **Citation:** N. W. Kim et al., ["Accessible visualization: design space, opportunities, and challenges"](https://pages.cs.wisc.edu/~yeaseulkim/assets/papers/2021_acc_survey_eurovis.pdf), EuroVis 2021.
- **Why credible:** Peer-reviewed survey of 56 papers.
- **What was read:** Full text, skimmed for colour and low vision.

#### Design standards it sets
1. Seven design dimensions (users, task, chart type, interaction, information granularity, modality, assistive technology) and a staged model: tell the user the chart exists, give an overview, then details.
2. **Low-vision readers use their residual vision,** so magnification and contrast enhancement can beat non-visual aids.

#### Checks a skill could enforce
- Charts stay legible when magnified (vector output, no rasterised text); they respect high-contrast or forced-colour modes where the medium allows (inference).

#### Numbers worth keeping
- Only about 15% of people with visual impairments are blind (WHO 2010, as cited).

### 40. Cesal (2020, updated 2021): Writing alt text for data visualization [full]

- **Citation:** A. Cesal, ["Writing alt text for data visualization"](https://nightingaledvs.com/writing-alt-text-for-data-visualization/), Nightingale.
- **Why credible:** Widely used practitioner guidance from the Data Visualization Society's journal.
- **What was read:** The full article.

#### Design standards it sets
1. **Alt text gives the chart type, the type of data, and why the chart is there (what to notice);** keep it short; put the data-source link in the surrounding text; add a long description and raw data for complex charts.

#### Checks a skill could enforce
- Alt text contains chart type, data type and the takeaway, and no URL.

#### Numbers worth keeping
- None.

### 41. He, Zhong, Isenberg & Isenberg (2023): black-and-white textures [partial]

- **Citation:** T. He et al., ["Design characterization for black-and-white textures in visualization"](https://arxiv.org/html/2307.10089v3), IEEE VIS 2023.
- **Why credible:** Peer-reviewed design study with expert designs and two 150-person studies.
- **What was read:** Sections 1 to 8.

#### Design standards it sets
1. Textures are repeated primitives (geometric or iconic) varying in density, size, orientation, background and randomness; experts separated categories mainly by background, density and size, or orientation and icon style.
2. **Keep equal ink density across categories** so no pattern dominates; thick outlines or white halos separate pie slices; no vertical-line textures on bars; avoid shimmering patterns.

#### Checks a skill could enforce
- Each category's texture differs in at least one of background, density or orientation; ink coverage is similar; no vertical stripes inside vertical bars.

#### Numbers worth keeping
- Accuracy stayed above 85% in all conditions, and textures cost under 3.6% accuracy and under 255 ms against plain colour (all charts were labelled).

### What the accessibility sources add up to

A minimum accessible export: alt text in Cesal and Jung's form (type, subject, axes and ranges, one or two numbers and the main trend, neutral wording); a data table or downloadable data; direct labels or redundant marks for every colour distinction; the WCAG contrast checks; and the colour and simulation checks above. **Sighted readers value the takeaway, blind readers mostly do not want it in the description,** so the takeaway belongs in the title and caption and the alt text stays factual. Greyscale and print survival recur across matplotlib, the viridis rationale, Crameri, Tol and Datawrapper; no source gives projector measurements.

---

## Synthesis

### Standards that recur

Counts are among the sources read in this part; sources known only through others are not counted.

| # | Standard | Count | Sources | Disagreement |
|---|---|---|---|---|
| 1 | **Encode order with lightness:** monotonic for sequential data, symmetric about a light neutral midpoint for diverging data | 12 | Kovesi, matplotlib, viridis rationale, cividis, Crameri, Liu & Heer, ColorBrewer, Moreland, Ware et al., Tol, Datawrapper, Schloss | Kovesi: a reversal at the midpoint creates a flat spot and false feature, so prefer linear-diverging maps; matplotlib and ColorBrewer endorse light-midpoint maps; Liu & Heer measured more errors across the midpoint |
| 2 | **Design for colour-vision deficiency:** no red and green of similar lightness; test with a simulator | 10 | matplotlib, Crameri, Okabe & Ito, Tol, Datawrapper, cividis, viridis rationale, R blog, Chartability, DaltonLens | Tol says pure red and green can be told apart; the robust form is "never red and green at similar lightness" |
| 3 | **Build and check in a perceptual colour space** | 9 | CIELAB: Kovesi, Szafir; CIEDE2000: Colorgorical, Tol; CAM02-UCS: viridis rationale, cividis; OKLab: CSS Color 4, Ottosson; HCL: R blog | Different spaces; Liu & Heer: distance models explained only about 11% of error variance, so thresholds are guides |
| 4 | **Vary lightness, not just hue,** between colours that must be told apart | 8 | Szafir 2018, Okabe & Ito, Tol, Datawrapper (two posts), Ware et al., Kovesi, WCAG 1.4.1 | none |
| 5 | **Avoid jet and the classic rainbow for ordered data** | 7 | Kovesi, matplotlib, viridis rationale, cividis, Crameri, Liu & Heer, Tol | **Qualified by 3:** Reda & Szafir (rainbows most accurate for graphical inference), Ware et al. (good for key lookup; Turbo helps), Quinan (bands consistent but data-dependent). Both camps agree classic RGB rainbows have uneven lightness and fail colour-blind readers |
| 6 | **Never use colour alone;** add labels, shapes, dashes or textures | 7 | WCAG 1.4.1, WCAG 3 draft, CSS Color 4, Okabe & Ito, Chartability, He et al., Jung | none |
| 7 | **Give a text alternative and the data** | 7 | WCAG 1.1.1, Chartability, Jung, Lundgard, Sharif, Cesal, Kim | Cesal puts the takeaway in alt text; Lundgard's and Jung's participants wanted no editorialising. Guidelines say 1 to 2 sentences; Jung's participants wanted 2 to 8 |
| 8 | **Check that colours survive greyscale and print** | 6 | matplotlib, viridis rationale, Crameri, Tol, Datawrapper, Kovesi | none |
| 9 | **Keep the categorical count small** | 6 | Healey (7 for fast search), Tol (9), Chartability (5), Datawrapper (3 to 10), Liu & Heer (5 to 7 bins), Colorgorical (preference models break at 8) | Only on the exact ceiling, 5 to 10 |
| 10 | **Colour difference scales with mark size;** small marks need more | 5 | Szafir 2018, Colorgorical, Kovesi, Datawrapper, Okabe & Ito (WCAG 1.4.11 adds an advisory on thin lines) | none |
| 11 | **Keep away from lightness extremes** | 5 | Kovesi (L* 10 to 95), Colorgorical (L* 25 to 85), Liu & Heer (dark ends err on white), Moreland (trim dark ends for shading), Datawrapper | Moreland's 2-D advice and matplotlib's maps use the full range for flat images |
| 12 | **3:1 for graphical marks, 4.5:1 for text** | 4 | WCAG 1.4.11, WCAG 1.4.3, Chartability, Datawrapper | Datawrapper: 3:1 does not fit gradients, since only about half the lightness range is available; WCAG resolves it with labels, tables or the "essential" exception |
| 13 | **On light backgrounds, darker means more** | 4 | Schloss, ColorBrewer, Ware et al., Liu & Heer (implicitly) | Opaque-is-more can flip on dark backgrounds; matplotlib's sequential maps get lighter with value, against dark-is-more on white; reversing the map (`viridis_r`) is the obvious fix, though no source resolves it for heatmaps on white |

Other disagreements: world totals of colour-vision deficiency (about 200 million per Machado against an uncited "more than 600 million" in the cividis paper; use Birch's per-population rates); which simulator (DaltonLens downgrades Machado for full dichromacy, while cividis and colorspacious use it at severity 100); single-hue binned maps (Liu & Heer accept 5 to 7 bins, while Szafir shows 13 of 18 ColorBrewer 9-step ramps are not robust at small mark sizes).

### What the skill needs from this part

- **A vetted default set, not generation from scratch:** Okabe–Ito or Tol for categories (the palette audit in Part 8 found these hold colour-vision-safe identity to 6 colours at best, and library defaults fail from 3); viridis, cividis or a Crameri map for sequential data; a centred diverging map with the reference value pinned in code.
- **Computable checks, each in the space where its threshold was defined:** L* monotonicity and evenness for ramps; endpoint symmetry and centring for diverging maps; minimum pairwise difference under normal vision and simulated deficiency (Viénot or Brettel for dichromacy, sRGB linearised first), scaled to mark size; lightness spread for greyscale survival; WCAG ratios for text and marks; no red–green pair at similar lightness.
- **Rules that need no colour science:** at most about 5 categories before grouping, faceting or labelling; never colour alone; a colour bar for every continuous encoding; grey reserved for "other" and context; alt text with type, subject, axes, a number and the trend, plus the data.
- **OKLCH as the build space** (pol's preference) is supported for construction and gamut mapping, **but not as a source of thresholds:** keep ΔEOK for building and screening, and validate in CIELAB or CIEDE2000.

## Not read

- **Harrower & Brewer (2003),** Cartographic Journal 40:27–37: paywalled; only the ColorBrewer page was read.
- **Moreland (2009)** paper: the PDF exceeded the fetch limit; only the author's two pages were read.
- **Borland & Taylor (2007),** IEEE CG&A 27(2): the hosted copy returned empty text; known through Ware et al.
- **Quinan et al. (2019):** abstract only; the PDF exceeded the fetch limit.
- **Viridis SciPy 2015 talk:** not watched.
- **Stone, Albers Szafir & Setlur (2014):** Tableau Research returned 403; known through Szafir (2018) and Colorgorical.
- **Stone's Tableau 10 palette post (2016):** every Tableau URL returned 403; snippets about its method are unverified and unused.
- **Observable10 rationale:** HTTP 429 on three attempts; snippets unverified.
- **Bang Wong (2011), "Points of view: Color blindness":** nature.com required a login, so Okabe–Ito hex values from that column are not recorded.
- **Brettel, Viénot & Mollon (1997) and Viénot, Brettel & Mollon (1999):** originals not read; known through DaltonLens.
- **Machado et al. (2009)** paper: only the project page.
- **Coblis:** its own page not read; known through DaltonLens.
- **Chartability EuroVis 2022 paper:** not read; the heuristics site was.
- **APCA documentation** and any W3C decision record on APCA: not read; snippets saying APCA left the WCAG 3 draft in 2023 are unverified.
- **Other Datawrapper colour posts** (colour blindness parts 1 and 2, "which color scale to use"): not read.
- **Lundgard & Satyanarayan** from §7 on, and **He et al.'s** appendices: not read.
- **Recent 2024–2026 work** on chart colour or accessibility beyond those listed: no dedicated search was run, so newer work may exist.

---

# Part 5

## Titles, annotation, uncertainty and deceptive design

Scope: what readers take away from text on charts, how authors misjudge their own charts, how readers misread uncertainty displays, and which design choices mislead; read 7–8 December 2026. "Full text" means the PDF text was extracted and read; "abstract only" means only the abstract or a summary page. Sources from 2023 to 2026 are marked recent.

---

## Titles, captions and annotations

**Text is the most looked-at and most recalled part of a chart, and a title that states the message makes it more likely to be remembered. But text and picture compete:** a slanted title moves what readers remember while they still call the chart neutral, yet when a caption points at a feature the chart does not make prominent, readers report the chart's most prominent feature instead. **The only safe state is alignment:** the title states the one claim, the design makes that claim the most salient thing on the chart, and numbers and context sit next to the marks they explain.

### 1. Kong, Liu & Karahalios (2018): Frames and slants in titles of visualizations on controversial topics [full text]

- **Citation:** H.-K. Kong, Z. Liu and K. Karahalios, ["Frames and slants in titles of visualizations on controversial topics"](https://mail.zcliu.cs.umd.edu/vistitles/CHI18-VisTitles.pdf), CHI 2018.
- **Why credible:** Peer-reviewed; two crowd experiments on writing and reading titles.
- **What was read:** Full text.

#### Design standards it sets
1. **A title that mentions only one variable of a two-variable chart can slant the reading while looking neutral;** the authors call this "statistics frame" possibly the most dangerous slant, because it reads as fact.
2. **A trend title names the variable the trend belongs to:** a title saying defence spending was lower than ever let readers think it fell in dollars when it fell only as a share of GDP.
3. Title-generating systems should rate how much of the data a title emphasises, to judge its slant.

#### Checks a skill could enforce
- If the chart plots more than one measure, the title names the measure its claim is about (match title nouns against series and axis labels).
- If two plotted series move in opposite directions and the title mentions one, flag it as one-sided.
- Generate a neutral descriptive variant; if the claim title is not true of every plotted series, rewrite it.

#### Numbers worth keeping
- Asked for a neutral title, 30% of writers still produced a slanted one.
- 65% of recalled main messages reflected the title's content, and slant shifted recall; yet 80% to 89% rated the information neutral, and 44 of 104 said so because it "just" showed statistics.

### 2. Kong, Liu & Karahalios (2019): Trust and recall across degrees of title–visualization misalignment [full text]

- **Citation:** H.-K. Kong, Z. Liu and K. Karahalios, ["Trust and recall of information across varying degrees of title-visualization misalignment"](https://mail.zcliu.cs.umd.edu/vistitles/degree-of-misalignment-CHI19.pdf), CHI 2019.
- **Why credible:** Peer-reviewed; 200 participants quota-matched to the US population.
- **What was read:** Full text.

#### Design standards it sets
1. **Titles are not sidekicks:** changing the text can change a chart's message as effectively as changing the chart.
2. Two kinds of misalignment: **miscued** (the title's message differs from what the chart visually cues) and **contradictory** (the title contradicts the chart).
3. Flag charged words and offer an alternative title rather than removing content.

#### Checks a skill could enforce
- **Title–data agreement:** parse the title's claim (direction words such as rise, fall, higher, more than; the entity named) and test it against the plotted data; fail on contradiction.
- **Miscue test:** if the claim is true only of a feature that is not the most salient, restyle the chart or rewrite the title.
- Scan the title and caption for charged words.

#### Numbers worth keeping
- **Across both conditions, recalled messages matched the title 133 of 398 times and the visual 68 times;** most people recalled only the topic.
- 72% to 87% rated the information neutral in every condition; as misalignment grew, the title's credibility fell most (about 0.7 on a 7-point scale).

### 3. Kim, Setlur & Agrawala (2021): How readers integrate charts and captions [full text]

- **Citation:** D. H. Kim, V. Setlur and M. Agrawala, ["Towards understanding how readers integrate charts and captions: a case study with line charts"](https://par.nsf.gov/servlets/purl/10292826), CHI 2021.
- **Why credible:** Peer-reviewed; 43 charts, 219 participants marking prominent features, 2,168 giving takeaways.
- **What was read:** Full text.

#### Design standards it sets
1. **When chart and caption both emphasise a prominent feature, readers take it away; when the caption describes a low-prominence feature, readers rely on the chart and report a more prominent feature instead.**
2. To make a caption land: redesign so the described feature is prominent (crop to the right interval without hiding needed information, highlight, annotate, or switch chart type), and add external context (a reason or event).
3. **Captions that only describe the axes changed nothing** compared with no caption.

#### Checks a skill could enforce
- Compute the chart's most prominent feature (largest change, global extreme, steepest segment) and check that the title or caption names it; if it names another, require emphasis on that feature or rewrite.
- Flag captions that only restate encodings ("line chart of X by year").
- If the chart was cropped to emphasise a feature, record the excluded range and check the claim does not depend on it.

#### Numbers worth keeping
- Axis-only captions against no caption: no difference in takeaways; external context raised mentions of the captioned feature.

### 4. Stokes, Setlur, Cogley, Satyanarayan & Hearst (2022): Striking a balance [full text]

- **Citation:** C. Stokes et al., ["Striking a balance: reader takeaways and preferences when integrating text and charts"](https://arxiv.org/pdf/2208.01780), IEEE TVCG (VIS 2022).
- **Why credible:** Peer-reviewed; 302 participants after exclusions.
- **What was read:** Full text.

#### Design standards it sets
1. **Annotate with relevant text rather than aiming for maximal minimalism;** heavily annotated charts were preferred, not penalised as clutter.
2. **Pick the text's content for the takeaway wanted:** statistical text gives statistical takeaways, external context gives context takeaways, describing encodings gives none, and trend wording adds little because readers form trend takeaways anyway.
3. **Place text by content:** encoding notes by the axis; numbers by the point; the pattern or trend statement in the title; context by the relevant point.
4. Consider a text-only version that stands alone.

#### Checks a skill could enforce
- The title carries the pattern statement; numbers and event notes are anchored to the marks they describe (within a set distance, with a leader line, band or highlight).
- Unit and encoding notes sit by the axis, not in the title.
- A one-paragraph text version states the same claim.

#### Numbers worth keeping
- The most-annotated chart ranked highest in both sets; no-text and title-only charts ranked lowest; 14% preferred a paragraph to the chart.
- Context annotations made context takeaways 6.1 times likelier than statistical annotations did; encoding notes were 11.3 times likelier to be echoed when placed by the axis than in the title.

### 5. Stokes, Bearfield & Hearst (2024): The role of text in visualizations [full text; recent]

- **Citation:** C. Stokes, C. X. Bearfield and M. A. Hearst, ["The role of text in visualizations: how annotations shape perceptions of bias and influence predictions"](https://arxiv.org/pdf/2401.04052), IEEE TVCG, 2024.
- **Why credible:** Peer-reviewed; two studies with 640 and 660 participants.
- **What was read:** Full text.

#### Design standards it sets
1. **Text had a small, inconsistent effect on what readers predicted but a large effect on how biased they judged the author.**
2. Readers whose own prediction disagreed with the text rated the chart more biased; placement (title or annotation) made no difference; external-context text raised bias ratings.

#### Checks a skill could enforce
- Scan the title and annotations for evaluative or one-sided wording (loaded adjectives and adverbs, predictions stated as fact) and replace it with a description of the pattern.
- Text arguing for an outcome the visual does not clearly show costs credibility rather than persuading: rewrite or redesign.

#### Numbers worth keeping
- Predictions aligned with the text 57.1% of the time for bars and 50.6% for lines; bias judgements matched the text's side 67.9% and 61.5%. The stimuli were deliberately ambiguous.

### 6. Borkin et al. (2015): Beyond memorability, visualization recognition and recall [full text]

- **Citation:** M. A. Borkin et al., ["Beyond memorability: visualization recognition and recall"](https://vcg.seas.harvard.edu/publications/20150101-beyond-memorability-visualization-recognition-and-recall/paper), IEEE TVCG (InfoVis 2015).
- **Why credible:** Peer-reviewed eye-tracking study on 393 real visualisations.
- **What was read:** Full text.

#### Design standards it sets
1. **Titles and supporting text should convey the message; titles belong at the top;** restating the message (redundancy) improves recall.
2. When the title does not carry the message, readers fall back on paragraphs and labels; vague titles are recalled less well.

#### Checks a skill could enforce
- A title exists, at the top, stating the finding (a claim with a verb and, where useful, the key number).
- For charts meant to be remembered, the message appears twice (title plus annotation or subtitle).

#### Numbers worth keeping
- Titles were fixated 59% of the time when present, and 46% of recall descriptions restated the title.
- Titles at the top were fixated 76% of the time against 63% at the bottom; description quality was 1.99 with message redundancy against 1.59 without. Title presence was not randomised, so this is correlational.

### 7. Ajani, Lee, Xiong, Nussbaumer Knaflic, Kemper & Franconeri (2022): Declutter and focus [full text]

- **Citation:** K. Ajani et al., ["Declutter and focus: empirically evaluating design guidelines for effective data communication"](https://par.nsf.gov/servlets/purl/10350268), IEEE TVCG, 2022.
- **Why credible:** Peer-reviewed test of the Storytelling with Data guidelines, co-authored by their author.
- **What was read:** Full text.

#### Design standards it sets
1. **Focus** is a headline title describing the relevant pattern, a unique colour on the relevant subset, and annotations linked to it; **declutter** is removing non-critical gridlines, excess labels and meaningless colour variation.
2. **Decluttering alone raised perceived professionalism but not memory for the story; adding focus improved memory of the highlighted pattern.**

#### Checks a skill could enforce
- A headline title names the pattern, not only the topic.
- Only the marks the title talks about are highlighted; annotations connect to them; the rest is muted.
- No gridlines, value labels or colour variation that carry no information.

#### Numbers worth keeping
- A story-relevant conclusion was 2.96 times likelier after a focused chart than a cluttered one; decluttered against cluttered, odds ratio 1.19 (not significant). Only 24 participants, memory tasks only.

### 8. Hullman & Diakopoulos (2011): Visualization rhetoric [full text, skimmed]

- **Citation:** J. Hullman and N. Diakopoulos, ["Visualization rhetoric: framing effects in narrative visualization"](https://mucollective.northwestern.edu/files/2011-VisRhetoric-InfoVis.pdf), IEEE TVCG (InfoVis 2011).
- **Why credible:** Peer-reviewed analysis of 51 professional narrative visualisations; no experiment.
- **What was read:** Full text, skimmed.

#### Design standards it sets
1. **Framing happens at four layers:** the data, the visual representation, the text and the interaction.
2. Rhetorical techniques include omission (an axis range that hides inconvenient values, aggregation, different subsets for different groups), provenance (sources, methods, uncertainty), mapping, linguistic devices (irony, rhetorical questions) and defaults.
3. Uncertainty was more often stated in words than drawn.

#### Checks a skill could enforce
- A source line and method note are present.
- The same inclusion rule applies to every plotted group.
- The axis range does not silently exclude plotted values.
- Rhetorical questions or irony in titles are flagged for human review.

#### Numbers worth keeping
- 51 narrative visualisations analysed.

### 9. Ren, Brehmer, Lee, Höllerer & Choe (2017): ChartAccent [full text, skimmed]

- **Citation:** D. Ren et al., ["ChartAccent: annotation for data-driven storytelling"](https://sites.cs.ucsb.edu/~holl/pubs/Ren-2017-PacificVis.pdf), IEEE PacificVis 2017.
- **Why credible:** Peer-reviewed; a design space built from 106 annotated charts from six news desks.
- **What was read:** Full text, skimmed.

#### Design standards it sets
1. **Annotations take four forms** (text, shapes, highlights, images) **on four kinds of target** (data items, chart structure such as axes, coordinate regions, other annotations).
2. Data-driven annotations (averages, ranges, trend lines computed from the data) differ from free text.

#### Checks a skill could enforce
- Every annotation has a target that exists in the plot and sits at it.
- **Annotation numbers are computed from the data, not typed,** so they cannot drift from the plotted values.

#### Numbers worth keeping
- 106 charts surveyed.

### 10. Lim, Pandey, Wang, Ko & Quadri (2026): How title framing influences pattern identification in line charts [full text; recent preprint]

- **Citation:** Lim et al., ["How does title framing influence pattern identification in line charts?"](https://arxiv.org/pdf/2609.17455), arXiv 2609.17455, September 2026.
- **Why credible:** A short preprint with a small sample, not yet peer reviewed as far as could be seen.
- **What was read:** Full text.

#### Design standards it sets
1. **Longer titles that spell out the pattern raised agreement with it in quick viewing; very salient shapes were read correctly even under short or neutral titles; irregular, multi-feature patterns split readers even with long titles.**

#### Checks a skill could enforce
- If the intended pattern is not the dominant visual shape, do not rely on the title: simplify (subset, highlight, aggregate) until it is.

#### Numbers worth keeping
- 42 participants, 50 real news line charts, 15 s per chart; 9 of 10 charts with long titles reached over 50% agreement.

### What the title sources add up to

The data-writing rule (one comparison and one sentence per figure) is confirmed and sharpened: the sentence should be the title at the top (Borkin; Ajani; Stokes 2022), describe the feature the chart makes most prominent (Kim; Lim), name the exact measure and population (Kong 2018), and describe rather than evaluate (Stokes 2024; Kong 2019). **The sentence is only half the job:** if the chart makes a different feature salient, readers follow the chart, so the rendered chart's salience must be checked against the sentence and the design changed until they agree. "One comparison" does not mean one piece of text: one claim per figure in the title, with supporting numbers and context at the marks, all serving that claim. Kong 2019 (recall followed misaligned titles) and Kim 2021 (readers followed the chart) look opposed, but they differ in topic, claims and timing; both imply **a misaligned title is never safe: it either misleads or is ignored.** Slanted wording buys little persuasion and costs credibility, so neutral, specific claim titles dominate. No study read compares claim titles with topic titles on accuracy while holding highlight and annotation constant.

---

## The curse of knowledge and belief effects

**Once you know what a chart is "about", you see that pattern as obvious and assume others will too, even when told to set your knowledge aside.** Readers bend what they read towards what they believe (correlation estimates shift by about 0.1 in r), and some designs (two-group bars, plain text) invite causal readings of correlational data. An author, human or agent, cannot judge its own chart by introspection.

### 11. Xiong, van Weelden & Franconeri (2020): The curse of knowledge in visual data communication [full text]

- **Citation:** C. Xiong, L. van Weelden and S. Franconeri, ["The curse of knowledge in visual data communication"](https://par.nsf.gov/servlets/purl/10196688), IEEE TVCG, 2020.
- **Why credible:** Peer-reviewed, though with small lab samples (17 to 29 per experiment).
- **What was read:** Full text.

#### Design standards it sets
1. **People told a backstory that made one pattern salient predicted that naive viewers would find the same pattern most salient,** despite explicit instructions to ignore the backstory; the effect persisted when the annotation was removed.
2. The effect is most likely when several patterns compete.
3. Suggested but untested mitigations: look at the data from a new angle (swap rows and columns), seek critique, pool several viewers' readings.

#### Checks a skill could enforce
- **Cold-read test:** give a fresh process only the rendered chart and ask for the top three patterns; if the intended claim is not first, redesign or retitle.
- Enumerate competing patterns in the plotted data (largest changes, extremes, crossings, gaps) and flag when one is visually larger than the claimed pattern.
- Re-render with the grouping swapped and check the claimed comparison is still the most direct.

#### Numbers worth keeping
- Salience predicted for others tracked salience to self (rs = 0.55).

### 12. Xiong, Shapiro, Hullman & Franconeri (2020): Illusion of causality in visualized data [full text]

- **Citation:** C. Xiong et al., ["Illusion of causality in visualized data"](https://arxiv.org/pdf/1908.00215), IEEE TVCG (VIS 2019).
- **Why credible:** Peer-reviewed crowd experiments.
- **What was read:** Full text.

#### Design standards it sets
1. **Readers rated correlational data as causal at high levels in every format;** two-bar charts and text drew the highest causal ratings, lines and scatterplots lower.
2. **More aggregation (fewer bins) raised perceived causality.** The authors say firm guidelines would be premature.

#### Checks a skill could enforce
- For observational data, flag causal verbs ("causes", "leads to", "drives", "boosts", "because of") in title and caption and replace them with association wording plus the comparison.
- Flag two-group bars built by cutting a continuous predictor when the claim is about a relationship; show the points or more bins.
- Require a confounding caveat when groups were not randomised.

#### Numbers worth keeping
- Causality ratings out of 100: bar 76.6, text 71.3, line 68.4, scatter 67.3; the design effect was small beside the plausibility of the causal story.
- Two-bin displays averaged 84.8 against 63.7 for sixteen bins.

### 13. Xiong, Stokes, Kim & Franconeri (2023): Belief biases correlation estimation [full text]

- **Citation:** C. Xiong et al., ["Seeing what you believe or believing what you see? Belief biases correlation estimation"](https://arxiv.org/pdf/2208.04436), IEEE TVCG (VIS 2022).
- **Why credible:** Peer-reviewed; 748 adults across experiments.
- **What was read:** Full text.

#### Design standards it sets
1. **People who believed two variables should be strongly related overestimated the plotted correlation by about 0.1 in r, and those who believed them unrelated underestimated by about as much;** generic X and Y labels gave accurate estimates.

#### Checks a skill could enforce
- When the claim is about the strength of a relationship, state the statistic (r or slope, with its interval) in the caption.
- "Strong", "clear" or "weak" in a title must be backed by a computed statistic and a stated threshold.
- Agent self-check: judge the pattern on an anonymised render (generic labels) before the labelled one, and compare both with the computed value.

#### Numbers worth keeping
- With generic labels, estimates of r = 0.4 plots were 0.415 and 0.401; belief shifted estimates by roughly ±0.1.

### What the belief sources add up to

**The analyst-author is the most cursed reader of their own chart,** and telling people to ignore what they know did not work. No evidence was found on whether language-model agents behave the same way, but the agent wrote the analysis narrative, so the skill should verify salience with computed checks and a context-free re-read rather than its own sense that the point is obvious. Annotate the claimed pattern explicitly rather than hoping it is seen, and be honest about competing patterns. Printing the statistic and its uncertainty is the cheap defence against belief bias, and causal over-reading is the default reader error for correlational charts. None of the curse-of-knowledge mitigations has been tested, and no study measured whether caption wording ("associated with" against "leads to") changes causal ratings for the same chart.

---

## Uncertainty displays

**Error bars and confidence intervals are misread by experts and lay readers alike.** Researchers confuse standard-error and confidence-interval bars; bars with error bars make values inside the bar look likelier; hard-edged intervals turn continuous spread into in-or-out categories; and showing only the uncertainty of a mean makes treatment effects look larger and individual outcomes less variable, even to data scientists and faculty. **What helps is showing outcome variability** (raw points, prediction intervals, distributions), frequency framing (quantile dotplots), animated draws where animation is possible, and gradient or violin intervals instead of crisp ends. Explanatory text helps less than changing the display. Authors mostly leave uncertainty out because they fear confusing readers.

### 14. Belia, Fidler, Williams & Cumming (2005): Researchers misunderstand confidence intervals and standard error bars [abstract only]

- **Citation:** S. Belia, F. Fidler, J. Williams and G. Cumming, "Researchers misunderstand confidence intervals and standard error bars", Psychological Methods, 2005 ([Europe PMC record](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:16392994%20AND%20SRC:MED&resultType=core&format=json)).
- **Why credible:** Peer-reviewed; 473 published researchers.
- **What was read:** The abstract.

#### Design standards it sets
1. **Published researchers held serious misconceptions about how error bars relate to significance,** did not clearly tell confidence-interval bars from standard-error bars, and ignored whether means were independent or repeated; the authors call for less ambiguous conventions.

#### Checks a skill could enforce
- Every error bar is labelled with what it is (SD, SE, 95% CI, prediction interval).
- The caption says whether groups are independent or paired.
- For "A differs from B", state the difference and its interval rather than leaving readers to judge overlap (an inference).

#### Numbers worth keeping
- 473 respondents; detailed results not read.

### 15. Cumming & Finch (2005): Inference by eye [abstract only]

- **Citation:** G. Cumming and S. Finch, "Inference by eye: confidence intervals and how to read pictures of data", American Psychologist, 2005 ([index page](https://sci.utah.edu/~kpotter/Library/Papers/cumming:2005:CIRP/index.html)).
- **Why credible:** Peer-reviewed and widely cited.
- **What was read:** The abstract as summarised on an index page; the seven rules were not available.

#### Design standards it sets
1. Seek intervals that relate directly to the effect of interest, be sensitive to the experimental design, and interpret the intervals.

#### Checks a skill could enforce
- Plot the interval of the quantity the claim is about; for a paired design, the interval of the within-subject difference, not two group intervals.

#### Numbers worth keeping
- None read.

### 16. Correll & Gleicher (2014): Error bars considered harmful [full text]

- **Citation:** M. Correll and M. Gleicher, ["Error bars considered harmful: exploring alternate encodings for mean and error"](https://graphics.cs.wisc.edu/Papers/2014/CG14/Preprint.pdf), IEEE TVCG (InfoVis 2014).
- **Why credible:** Peer-reviewed; 368 crowd workers.
- **What was read:** Full text.

#### Design standards it sets
1. **Bars with error bars show within-the-bar bias:** outcomes inside the bar are judged likelier than equally likely ones above it, even in inferential tasks; visually symmetric encodings remove this.
2. **Gradient plots and violin plots are recommended over bars with error bars for inferential tasks.**

#### Checks a skill could enforce
- Means of continuous outcomes used for inference are not drawn as filled bars with error bars; use a point with an interval, a gradient interval or a violin.
- Intervals are symmetric about the estimate unless the distribution is genuinely skewed.

#### Numbers worth keeping
- Share of trials using the expected strategy: violin 89.2%, gradient 88.5%, box 87.4%, bar 83.2%.

### 17. Hofman, Goldstein & Hullman (2020): How visualizing inferential uncertainty can mislead readers about treatment effects [full text]

- **Citation:** J. M. Hofman, D. G. Goldstein and J. Hullman, ["How visualizing inferential uncertainty can mislead readers about treatment effects in scientific results"](https://mucollective.northwestern.edu/files/2020-Visualizing-Inferential-Uncertainty.pdf), CHI 2020.
- **Why credible:** Peer-reviewed; two incentivised experiments with about 1,700 and 1,800 analysed participants.
- **What was read:** Full text.

#### Design standards it sets
1. **Showing 95% confidence intervals of the means made readers pay more for a treatment, overstate its chance of beating control and understate individual variability,** compared with 95% prediction intervals.
2. **Explaining both kinds in the caption shrank the gap but did not remove it;** prediction intervals and animated draws (HOPs) did best.
3. Misperception was largest for small effects (d about 0.25), the most common kind; ±1 SE bars probably mislead more than 95% CIs. Ideally show both kinds of uncertainty.

#### Checks a skill could enforce
- Any treatment-against-control or A/B chart shows outcome variability (raw points, a prediction interval or the distribution) beside or behind the mean and its CI.
- The caption states the effect in outcome terms: the difference with its interval, and the chance a random treated unit beats a random control unit.
- Do not rely on caption text to correct an inferential-only display.

#### Numbers worth keeping
- Willingness to pay 80 against 50 (CI against PI; risk-neutral value 17.5); 72 against 54 when captions explained both.

### 18. Zhang, Heck, Meyer, Chabris, Goldstein & Hofman (2023): An illusion of predictability in scientific results [full text via fetch; recent]

- **Citation:** S. Zhang et al., ["An illusion of predictability in scientific results: even experts confuse inferential uncertainty and outcome variability"](https://pmc.ncbi.nlm.nih.gov/articles/PMC10438372), PNAS, 2023.
- **Why credible:** Peer-reviewed in a top general journal; three expert samples.
- **What was read:** Full text, extracted through the fetch tool rather than read line by line.

#### Design standards it sets
1. **Medical providers, professional data scientists and faculty all overestimated treatment effects when shown standard-error bars alone; adding the individual data points brought estimates close to the truth.**
2. Editorial judgements did not change with the display, so the bias is invisible to the reader.
3. Show individual outcomes alongside estimates; never SE bars alone; when points are impractical, use gradient or violin plots, HOPs or quantile dotplots.

#### Checks a skill could enforce
- A chart of group means from an experiment also shows the observations (jittered points, or a distribution summary for large n).
- Never SE bars alone for an effect claim.

#### Numbers worth keeping
- **Medical providers estimated the probability of superiority at 89% with SE bars against 66% with SD bars, when the truth was 72%;** only 36% of those shown SE bars first could say what the bars showed.
- Data scientists: 76% with SE only against 61% with points (truth 59%); answers above 90%: 35% against 6%.

### 19. Kale, Nguyen, Kay & Hullman (2019): Hypothetical outcome plots help untrained observers judge trends [full text]

- **Citation:** A. Kale et al., ["Hypothetical outcome plots help untrained observers judge trends in ambiguous data"](https://mucollective.northwestern.edu/files/2018-HOPsTrends-InfoVis.pdf), IEEE TVCG (InfoVis 2018).
- **Why credible:** Peer-reviewed experiments.
- **What was read:** Full text.

#### Design standards it sets
1. **Judging which of two trends produced a noisy series, people needed less evidence with animated draws (HOPs) than with error bars or static line ensembles;** faster frame rates reduced the advantage.
2. In news uncertainty graphics, most reader questions involve comparisons.

#### Checks a skill could enforce
- For interactive output where the claim concerns a trend under sampling noise, offer HOPs at a moderate frame rate; static output needs another display.

#### Numbers worth keeping
- 64 of 87 news reader questions (73.6%) involved comparisons.

### 20. Kale, Kay & Hullman (2021): Visual reasoning strategies for effect size judgments [full text]

- **Citation:** A. Kale, M. Kay and J. Hullman, ["Visual reasoning strategies for effect size judgments and decisions"](https://arxiv.org/pdf/2007.14516), IEEE TVCG (VIS 2020).
- **Why credible:** Peer-reviewed; 622 analysed participants.
- **What was read:** Full text.

#### Design standards it sets
1. **Across intervals, HOPs, densities and quantile dotplots, users underestimated effect size;** the least biased display for estimates was not the one that gave the best decisions.
2. **Most users judged effect size by the visual distance between distributions or means,** so designers should note when distance will mislead.

#### Checks a skill could enforce
- Print the effect size in the caption (probability of superiority, or difference with interval).
- When the axis scale makes small effects look far apart, or large ones close, say so or show the effect on a reference scale.

#### Numbers worth keeping
- 357 of 442 users (80.8%) relied on distance; mean estimation error was lowest with quantile dotplots (8.6 points).

### 21. Fernandes, Walls, Munson, Hullman & Kay (2018): Quantile dotplots or CDFs improve transit decisions [full text]

- **Citation:** M. Fernandes et al., ["Uncertainty displays using quantile dotplots or CDFs improve transit decision-making"](https://mucollective.northwestern.edu/files/2018-UncertainBusDecisions-CHI.pdf), CHI 2018.
- **Why credible:** Peer-reviewed incentivised experiment, 408 participants with 40 trials each.
- **What was read:** Full text.

#### Design standards it sets
1. **Quantile dotplots gave the best and most consistent decisions;** CDF plots were nearly as good; textual intervals did worse and depended on which interval was stated; point estimates alone did worst.

#### Checks a skill could enforce
- Predictions that feed a decision (arrival times, demand, delivery dates) are shown as a quantile dotplot (about 20 to 50 dots) or a CDF, not a point estimate or bare text interval.

#### Numbers worth keeping
- A 50-dot quantile dotplot reached 97% of the optimal payoff.

### 22. Kay, Kola, Hullman & Munson (2016): When (ish) is my bus? [full text]

- **Citation:** M. Kay et al., ["When (ish) is my bus? User-centered visualizations of uncertainty in everyday, mobile predictive systems"](https://vis.mit.edu/classes/6.859/readings/pdfs/Kay-WhenishIsMyBus.pdf), CHI 2016.
- **Why credible:** Peer-reviewed; introduced quantile dotplots.
- **What was read:** Full text.

#### Design standards it sets
1. **Quantile dotplots,** a discrete, frequency-framed density, reduced the variance of probability estimates about 1.15 times against density plots.
2. The point estimate and the distribution sit in the same place, so looking at one means seeing the other.

#### Checks a skill could enforce
- Low-count quantile dotplots for distributions shown to non-experts, with the point estimate drawn on the distribution.

#### Numbers worth keeping
- About 1.15 times lower variance of probability estimates.

### 23. Padilla, Kay & Hullman (2022): Uncertainty visualization [full text, preprint]

- **Citation:** L. Padilla, M. Kay and J. Hullman, ["Uncertainty visualization"](https://moodle2.units.it/pluginfile.php/466375/mod_resource/content/0/Uncertainty_Visualization_Padilla_Kay_Hullman_2020.pdf), book chapter (preprint 2020).
- **Why credible:** A review by three leading uncertainty researchers.
- **What was read:** The full preprint.

#### Design standards it sets
1. **Interval displays have widely documented problems for experts and novices,** persisting even with extensive instructions.
2. **Visual boundaries become cognitive categories:** the hurricane "cone of uncertainty" (a 66% interval) is read as a danger zone with safety outside it, even by people given correct instructions.
3. Reading uncertainty as a deterministic quantity appears with visualisations but not with text of the same information.
4. **Frequency framing** (icon arrays, quantile dotplots) matches how people reason and helps low-numeracy readers; icon arrays compared on the same denominator.

#### Checks a skill could enforce
- No crisp-edged bands for continuous uncertainty in decision charts, or pair them with a gradient or draws.
- Probabilities phrased as frequencies ("about 3 in 10") for lay audiences.

#### Numbers worth keeping
- The cone is a 66% interval.

### 24. Hullman (2020): Why authors don't visualize uncertainty [full text]

- **Citation:** J. Hullman, ["Why authors don't visualize uncertainty"](https://arxiv.org/pdf/1908.01697), IEEE TVCG (VIS 2019).
- **Why credible:** Peer-reviewed content analysis plus a survey of 90 authors.
- **What was read:** Full text.

#### Design standards it sets
1. **Authors know uncertainty matters yet routinely omit it,** modelled as rhetoric: a cleaner, more credible-seeming message.

#### Checks a skill could enforce
- A chart that supports an inference shows uncertainty or says in the caption why not; an agent cannot use "no access" or "can't compute" as reasons.

#### Numbers worth keeping
- **Of 612 visualisations in 121 news and social-science articles, 449 (73%) presented data meant for inference, but only 14 (3%) showed uncertainty visually.**
- Reasons for dropping it: not wanting to confuse (62%), no access (47%), not knowing how to compute it (26%), not wanting the data to look questionable (17%).

### 25. Helske, Helske, Cooper, Ynnerman & Besançon (2021): Can visualization alleviate dichotomous thinking? [full text]

- **Citation:** J. Helske et al., ["Can visualization alleviate dichotomous thinking? Effects of visual representations on the cliff effect"](https://arxiv.org/pdf/2002.07671), IEEE TVCG, 2021.
- **Why credible:** Peer-reviewed; 113 respondents with statistics expertise.
- **What was read:** Full text.

#### Design standards it sets
1. **Confidence drops sharply around p = 0.05;** a classic CI plot did not fix this and may worsen it relative to text; **gradient and violin intervals halved the drop.**

#### Checks a skill could enforce
- No "significant / not significant" framing in titles; report the estimate and interval.
- For inferential claims near a threshold, prefer gradient or violin intervals over capped bars.

#### Numbers worth keeping
- Mean drop in confidence around p = 0.05: 0.29 with a classic CI against 0.15 with gradient or violin intervals; the largest cliff effects were among statistics and machine-learning experts.

### What the uncertainty sources add up to

**The best-supported rule: when the reader's question is about individual outcomes or the size of an effect (A/B tests, treatment comparisons), show outcome variability, not only the uncertainty of the mean** (Hofman; Zhang; Padilla). Text fixes less than design does (captions narrowed but did not close the gap; text intervals gave worse decisions than dotplots; instructions did not undo the cone misreading), but text is still needed to say what the bars are and to print the effect size. **The direction of bias depends on the display:** inferential intervals led readers to overestimate effects, outcome distributions to underestimate them. An A/B chart therefore needs two labelled statements: is the difference real (estimate and interval of the difference), and how much does it matter per unit (outcome distribution or probability of superiority). Hard edges create categories, capped intervals encourage threshold thinking, filled bars bias reading inward; softer encodings (gradients, violins, dotplots, HOPs) did better in every study read. For forecasts and decisions, frequency displays are the best static option; HOPs need animation. **Uncertainty is the element most often omitted in practice, and the evidence suggests the confusion authors fear comes from the encoding chosen, not from showing uncertainty.** Recent forecast-display evidence is missing (a search failed on a rate limit), as is any study of A/B dashboards for product teams.

---

## Misleading charts: which features mislead, and how much

**Two different pictures emerge.** Catalogues of charts people call bad or misleading are dominated by visible construction problems: truncated axes, 3-D, dual axes, missing titles and labels, and marks out of proportion to the data. **But in misleading chart posts that actually circulate, the chart is usually fine and the deception is in the reasoning wrapped around it:** cherry-picked windows, arbitrary thresholds, causal claims, missing base rates, and text that claims more than the chart shows (only 11% of misleading COVID-19 chart posts broke common design rules). Where effects were measured, truncation reliably inflates perceived effect size and is not cancelled by marking the break, and exaggerated titles draw eyes away from the axes. A self-check needs both a construction screen (code and render) and a claim screen (title and caption against the data).

### 26. Lo, Gupta, Shigyo, Wu, Bertini & Qu (2022): Misinformed by visualization [full text]

- **Citation:** L. Y.-H. Lo et al., ["Misinformed by visualization: what do we learn from misinformative visualizations?"](https://arxiv.org/pdf/2204.09548), Computer Graphics Forum (EuroVis 2022).
- **Why credible:** Peer-reviewed; 1,143 problem charts tagged from 129,125 collected images.
- **What was read:** Full text.

#### Design standards it sets
1. **A taxonomy of 74 issue types in 12 categories** along five stages from data input to interpretation; research has focused on a few visual tricks while informal fallacies (cherry-picking, false causal links) enter at the input and interpretation stages.
2. Issues either distort (a different message) or confuse (no message).

#### Checks a skill could enforce
- **Construction:** truncated axis, 3-D, dual axis, inconsistent tick intervals or bins, inverted axis, inappropriate range, area or pictorial encodings, marks not proportional to values.
- **Completeness:** title, axis titles, legend, value labels where needed, units.
- **Claim:** misleading claim, title or annotation; invalid comparison; correlation as causation; hidden uncertainty; selective data.

#### Numbers worth keeping
- Most frequent issues: truncated axis (171), 3-D, missing title (94), dual axis (78), misrepresentation (65), missing axis title (62), inconsistent ticks (52), missing legend (52). Misleading titles (3) and claims (17) were rare in this image-only catalogue.

### 27. Lisnic, Polychronis, Lex & Kogan (2023): Misleading beyond visual tricks [lab blog summary; recent]

- **Citation:** M. Lisnic et al., "Misleading beyond visual tricks: how people actually lie with charts", CHI 2023, read through the [lab blog summary](https://vdl.sci.utah.edu/blog/2023/04/17/misleading/).
- **Why credible:** Peer-reviewed study of 10,000 real social-media chart posts.
- **What was read:** The blog summary only; the paper PDF was too large to fetch.

#### Design standards it sets
1. **Misleading posts mostly paired sound charts with faulty reasoning:** cherry-picked time windows, arbitrary thresholds, causal inference from a pattern, comparing data of unequal validity (different testing rates), ignoring base rates, misrepresenting scientific results.
2. Most misleading charts were screenshots of official charts reframed by the poster's text.
3. Designers should anticipate biased readings, communicate uncertainty, and annotate sharp rises and drops with their explanation.

#### Checks a skill could enforce
- **Window robustness:** re-run the claim on a wider or shifted date range; flag if it reverses.
- Thresholds in titles come with a justification.
- Rates per population or exposure where groups differ in size; flag comparisons of series collected under different definitions.
- Spikes, drops and breaks get an annotation saying what happened.

#### Numbers worth keeping
- Of posts that interpreted charts, 84% were misleading; **only 11% of misleading posts broke common design guidelines, and fewer than 1% misread a chart because of a visual trick.**

### 28. Correll, Bertini & Franconeri (2020): Truncating the y-axis, threat or menace? [full text]

- **Citation:** M. Correll, E. Bertini and S. Franconeri, ["Truncating the y-axis: threat or menace?"](https://arxiv.org/pdf/1907.02035), CHI 2020.
- **Why credible:** Peer-reviewed; three experiments (also covered from the perception side in Part 1).
- **What was read:** Full text.

#### Design standards it sets
1. **Truncation raises perceived effect size in bar and line charts alike, and visual signals of truncation (broken axes, bars running off the chart) did not remove it;** effect-size judgements seem visual, not numerical.
2. **The authors reject a blanket "always start at zero" rule:** designers must decide how big an effect should look, considering the scale of meaningful effects.

#### Checks a skill could enforce
- Bars start at zero.
- For lines and dots, choose the y-range against the size of a meaningful change, record it, and state the change in numbers in the title or an annotation.
- An axis-break symbol is not a fix.

#### Numbers worth keeping
- **Starting the axis at 25% rather than 0 added 0.36 on a 1 to 5 severity scale, while question framing changed it by only 0.07.** Samples of 25 to 40 per experiment.

### 29. Lauer & O'Brien (2020): How people are influenced by deceptive tactics in everyday charts [abstract only]

- **Citation:** C. Lauer and S. O'Brien, "How people are influenced by deceptive tactics in everyday charts and graphs", IEEE Transactions on Professional Communication, 2020 ([Semantic Scholar record](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1109/TPC.2020.3032053?fields=title,authors,year,abstract,openAccessPdf)).
- **Why credible:** Peer-reviewed; 329 participants.
- **What was read:** The abstract.

#### Design standards it sets
1. **Deceptive tactics made participants misread all four chart types tested** (bar, line, pie, bubble); titles and prior visualisation coursework did not change responses; scrutinise software defaults.

#### Checks a skill could enforce
- Do not accept library defaults for axis ranges, aspect ratio or 3-D styling without a check (inference).

#### Numbers worth keeping
- 329 participants; effect sizes not read.

### 30. Lauer & Sanchez (2023): What eye tracking shows about deceptive line graphs [abstract only; recent]

- **Citation:** C. Lauer and C. A. Sanchez, ["What eye tracking can show us about how people are influenced by deceptive tactics in line graphs"](https://procomm.ieee.org/wp-content/uploads/2023/09/Lauer-Sanchez.pdf), IEEE Transactions on Professional Communication, 2023.
- **Why credible:** Peer-reviewed eye-tracking study with 57 participants.
- **What was read:** The abstract.

#### Design standards it sets
1. **With a rhetorically exaggerated title, participants spent significantly less time looking at both axes;** deceptive graphs drew more fixations to the plot area.

#### Checks a skill could enforce
- Titles state magnitudes plainly, without hype words, since exaggerated titles pull attention from the scale that would reveal the exaggeration.

#### Numbers worth keeping
- 57 participants, four line graphs.

### 31. McNutt, Kindlmann & Correll (2020): Surfacing visualization mirages [full text]

- **Citation:** A. McNutt, G. Kindlmann and M. Correll, ["Surfacing visualization mirages"](https://arxiv.org/pdf/2001.02316), CHI 2020.
- **Why credible:** Peer-reviewed conceptual and technique paper; no reader effect sizes.
- **What was read:** Full text.

#### Design standards it sets
1. **A mirage is a chart whose quick reading supports a message that closer inspection of the chart, data or process would undermine.**
2. Mirages arise when curating (missing or repeated records, spelling variants), wrangling (different numbers of records per group, cherry-picking), visualising (overplotting) and reading (base-rate bias).
3. Bars of means can hide differences driven by one outlier, a repeated value or a small sample.

#### Checks a skill could enforce
- **Metamorphic tests** (change something that should not matter and see whether the message changes): shuffle row order and re-render, since changed pixels mean overplotting; bootstrap rows within each bar, since frequent order flips mean a fragile difference.
- Flag large differences in group size behind compared aggregates; report n per group.

#### Numbers worth keeping
- None on readers.

### 32. Ge, Cui & Kay (2023): CALVI, critical thinking assessment for literacy in visualizations [abstract plus follow-up; recent]

- **Citation:** L. W. Ge, Y. Cui and M. Kay, ["CALVI: critical thinking assessment for literacy in visualizations"](https://mucollective.northwestern.edu/project/2023-calvi), CHI 2023, with the follow-up [A-CALVI](https://arxiv.org/html/2308.14147).
- **Why credible:** Peer-reviewed test development with 497 participants.
- **What was read:** The project-page abstract and the A-CALVI paper; the CALVI PDF exceeded the fetch limit.

#### Design standards it sets
1. **Misleaders are construction choices that lead to conclusions the data do not support;** CALVI was built from 11 misleaders across 9 chart types.
2. **Overplotting and missing data are among the hardest misleaders to spot;** the two scale-manipulation misleaders behave alike.

#### Checks a skill could enforce
- Include overplotting and missing data in the self-screen, since readers rarely catch them unaided.

#### Numbers worth keeping
- A final bank of 45 items; the two scale misleaders correlate at 0.75.

### 33. Wainer (1984): How to display data badly [full text]

- **Citation:** H. Wainer, ["How to display data badly"](https://sites.stat.columbia.edu/gelman/communication/Wainer1984.pdf), The American Statistician, 1984.
- **Why credible:** A classic, widely taught statistics paper.
- **What was read:** Full text.

#### Design standards it sets
1. **Twelve ironic rules for bad display:** show as few data as possible; hide what you show; ignore the visual metaphor; only order matters; graph data out of context; change scales mid-axis; emphasise the trivial; jiggle the baseline; sort alphabetically ("Austria first"); label illegibly or incompletely; add decimals and dimensions; if it has been done well before, do it differently.
2. **The positive rule:** know what the data say and let them say it with minimal adornment, regular scales and clear, full labels.

#### Checks a skill could enforce
- One scale per axis with no mid-axis breaks; aligned baselines for compared quantities; value or meaningful order; complete, legible labels with units; meaningful rounding; no added dimensions; comparison context shown (a baseline, prior period or reference group).

#### Numbers worth keeping
- The median graph in one government statistical source carried 0.6 numbers per square inch.

### 34. Cairo (2019): How Charts Lie, introduction [excerpt]

- **Citation:** A. Cairo, *How Charts Lie*, W. W. Norton, 2019, [introduction pp. 1–7](https://lanekenworthy.net/wp-content/uploads/2020/02/reading-cairo2019pp1to7.pdf).
- **Why credible:** A widely read book by a leading data-journalism teacher.
- **What was read:** The introduction only; the chapter list came from a search snippet.

#### Design standards it sets
1. **A title must match what the marks encode:** a county map of the 2016 US election, about 80% red by area, was used under a title about citizens, when the popular vote split 46.1% to 48.2%.

#### Checks a skill could enforce
- The title's unit of analysis (people, counties, dollars, cases) matches what the marks encode; area maps are not used to claim counts of people without normalisation.

#### Numbers worth keeping
- About 80% red area against a 46.1% to 48.2% vote split.

### 35. Lan & Liu (2024): Design flaws of data visualization from the public's perspective [full text; recent]

- **Citation:** X. Lan and Y. Liu, ["'I came across a junk': understanding design flaws of data visualization from the public's perspective"](https://arxiv.org/pdf/2407.11497), arXiv 2407.11497 (v3, November 2024).
- **Why credible:** A large catalogue of 2,227 publicly flagged charts plus practitioner focus groups.
- **What was read:** Full text.

#### Design standards it sets
1. **76 flaws in three categories** (misinformation, uninformativeness, unsociability) and ten subcategories.
2. Practitioners blame communication intent, low literacy, aesthetics, hard data, tool limits, clients who want something "cool" such as 3-D, and poor collaboration (post-hoc explanations).

#### Checks a skill could enforce
- **Proportionality:** rendered length or area divided by value is constant across marks (a lie-factor check).
- Part-to-whole slices sum to 100% and categories do not overlap.
- No 3-D; one scale per axis; no overlapping marks hiding data.

#### Numbers worth keeping
- Most frequent flaws: data–visual disproportion 730, 3-D 332, part-to-whole misuse 265, irregular segmentation 210, decoration 140, too many categories or colours 139. Pies (18%) and donuts (15%) were the most flagged chart types.

### 36. Fu, Zhou, Jin, De Choudhury, Bearfield & Stasko (2026): How data narratives go wrong [first half read; recent preprint]

- **Citation:** Fu et al., ["How data narratives go wrong: a taxonomy of issues across the data communication process"](https://arxiv.org/html/2607.10523v1), arXiv 2607.10523, July 2026.
- **Why credible:** A preprint analysing 700 narratives, including 200 chart posts.
- **What was read:** About the first half of the HTML.

#### Design standards it sets
1. **Six dimensions of issues:** data, quantitative analysis, visual encoding, text and rhetoric, reasoning, interpretation.
2. **Text issues:** numeric inaccuracy, rhetorical overstatement, vague scope or metric, and visual–text mismatch (title slant, misleading annotations, inaccurate description of the visual).
3. **Checks for authors and editors:** verify numbers against sources; check visual–text alignment (a "sharp decline" claim over a rising line); prompt for missing timeframe, geography and units; flag vague or overstated language; flag cherry-picking and unsupported causal links.

#### Checks a skill could enforce
- All the recommended checks above are testable on a chart's data, title and caption.

#### Numbers worth keeping
- **Visual–text mismatch in 41.9% of chart posts and causal reasoning errors in 23.8%;** across all narratives, numeric inaccuracy 20.2%.

### 37. Szafir (2018): Five ways visualizations can mislead [abstract only]

- **Citation:** D. A. Szafir, "The good, the bad, and the biased: five ways visualizations can mislead (and how to fix them)", ACM Interactions, 2018 ([Semantic Scholar record](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1145/3231772?fields=title,authors,year,abstract,openAccessPdf)).
- **Why credible:** A review by a leading visualization researcher.
- **What was read:** The abstract; the five ways and fixes were not read.

#### Design standards it sets
1. Common practices hinder analysis; the opening example is a bar chart making one method look twice as effective when the true difference is 5%.

#### Checks a skill could enforce
- None beyond the construction screen.

#### Numbers worth keeping
- None read.

### What the deception sources add up to

**A self-check needs two screens.** Construction misleaders are detectable from code and render: truncated or arbitrary ranges, dual axes, 3-D, disproportionate marks, inconsistent ticks or bins, inverted or mid-axis scale changes, irrelevant sort order, missing titles, labels, units or legend. Claim misleaders need the data and the text: cherry-picked windows, arbitrary thresholds, causal wording, missing normalisation, non-comparable data, outlier-driven differences, hidden uncertainty, and title–chart mismatch. **Frequency is not harm:** the catalogues count complaints, and the best-measured harm is truncation's inflation of perceived severity. Exaggerated titles reduce attention to axes, and visual–text mismatch was the most common issue in chart posts, so **the title–data agreement check is also a deception check.** Wainer's 1984 list and the 2022–2024 catalogues overlap heavily, so the construction screen is stable knowledge; the newer work adds the reasoning layer. Pandey et al. (CHI 2015), the main controlled study of several classic tricks, was not accessible, and no study compares the harm of different tricks on one scale.

---

## Synthesis

Coverage: 37 sources, of which 5 were read at abstract level, 4 in part and 3 skimmed; eight are from 2023 to 2026 (Stokes et al. 2024, Zhang et al. 2023, Lisnic et al. 2023, Lauer & Sanchez 2023, CALVI 2023, Lan & Liu 2024, and the 2026 preprints by Fu et al. and Lim et al.). "Support" counts sources whose own findings or recommendations back the rule.

### Recurring rules

| # | Rule | Support | Sources | Check |
|---|---|---|---|---|
| R1 | **One claim per figure; design out competing patterns** | 4 | Kim 2021, Lim 2026, Xiong (curse), Ajani 2021 | List candidate patterns (largest change, extremes, crossings, gaps); if one other than the claim is visually larger, subset, highlight or split |
| R2 | **The title states the claim as a sentence at the top,** not a topic label or a description of the encoding | 7 | Borkin, Ajani, Stokes 2022, Lim, Kong 2018, Kong 2019, Kim 2021 | A title above the plot with a verb, naming the measure and the direction or comparison; reject "X by Y" and "Chart of ..." |
| R3 | **The title's claim is true of the data and describes the feature the chart makes most prominent;** when they differ, change the chart or the title | 9 | Kim 2021, Kong 2019, Lim, Ajani, Stokes 2024, Xiong (curse), Cairo 2019, Fu 2026, Lo 2022 | Parse direction words and entity and test them on the data; compute the most prominent feature and require the title to name it, or the chart to emphasise the titled feature |
| R4 | **Wording is specific and neutral:** measure, unit, population and window named; describe, do not evaluate; no hype; never title one of two series that disagree | 6 | Kong 2018, Kong 2019, Stokes 2024, Fu 2026, Lauer & Sanchez, Cairo 2019 | Title nouns match a series or axis label; scan for intensifiers and evaluative adjectives; window, place and unit present |
| R5 | **Annotations sit at the marks they explain and serve the title's claim;** numbers computed from the data | 5 | Stokes 2022, Ren 2017, Ajani, Kim 2021, Lisnic 2023 (Stokes 2024 found placement changed neither predictions nor bias) | Each annotation has a target within a set distance with a leader or highlight; every number in text equals the computed value |
| R6 | **Show uncertainty whenever the chart supports an inference,** or say why not | 8 | Hullman 2020, Hofman, Zhang, Padilla, Hullman & Diakopoulos, Lisnic, Lo, Fu | Comparisons of estimates and forecasts carry an interval, band, distribution or draws, or the caption says why not |
| R7 | **Label exactly what an interval shows** and whether groups are paired; plot the interval of the claimed quantity | 3 | Belia (abstract), Cumming & Finch (abstract), Zhang | Legend or caption names interval type and level; paired designs plot the interval of the difference |
| R8 | **For effect claims, show outcome variability next to the estimate;** never SE bars alone | 4 | Hofman, Zhang, McNutt, Padilla (nuance: Kale 2021 found underestimation with outcome displays) | Experimental group means also draw observations, report n per group, and keep their order under a bootstrap |
| R9 | **Prefer soft-edged and frequency-framed encodings:** point plus interval, gradient or violin intervals; quantile dotplots or CDFs for decision forecasts; HOPs only where animation is possible | 9 | Correll & Gleicher, Helske, Fernandes, Kay 2016, Kale 2019, Kale 2021, Padilla, Hofman, Zhang | No filled bars with error bars for inferential means; no crisp band for continuous uncertainty in a decision chart without a gradient or draws; lay forecasts use a dotplot or CDF |
| R10 | **State the magnitude in numbers;** back strength words with computed values | 4 (mostly inference) | Kale 2021, Xiong (belief), Hofman, Helske (caution: words correct only part of a visual impression) | Every size or strength word in the title is matched by a number in the title, subtitle or annotation |
| R11 | **No causal wording, and no causal-inviting aggregation, for observational data** | 4 | Xiong (causality), Lisnic, Fu, Lo | Scan title and caption for causal verbs when the design was not randomised; flag two-group bars made by splitting a continuous predictor |
| R12 | **A construction screen on the code and render** | 9 | Wainer, Lo, Lan & Liu, Correll 2020, Lauer & O'Brien (abstract), Fu, Hullman & Diakopoulos, CALVI, Szafir 2018 (abstract) | Bars from zero; line and dot ranges chosen and recorded; no dual axes, 3-D, mid-axis breaks or inverted axes without a reason; consistent ticks and bins; rendered size proportional to value; shares sum to 100%; title, axis titles, units, legend present; value or meaningful order |
| R13 | **A data and reasoning screen on the data and text** | 8 | Lisnic, Fu, McNutt, Lo, Hullman & Diakopoulos, CALVI and A-CALVI, Cairo, Wainer | The claim survives a wider or shifted window; thresholds justified; counts normalised where groups differ; compared series share definitions; n per group shown; a row-shuffle re-render finds no overplotting; missing data marked; a baseline or comparison period shown |
| R14 | **Do not trust the author's sense of what is obvious or neutral; test it** | 3 direct, 2 partial | Direct: Xiong (curse), Kim 2021, Kong 2018. Partial: Lim, Xiong (belief) | A cold read of the render by a process that has not seen the analysis, asked for its top patterns; the claim should come first; optionally judge a copy with generic labels |
| R15 | **Declutter, but keep the focus** | 4 | Ajani, Stokes 2022, Borkin, Wainer (counterweight: over-annotation and too many colours are catalogued flaws in Fu and Lan & Liu) | No gridlines, labels or colour variation without a job; every remaining annotation serves the title's claim |

### Where the sources disagree

1. **Do titles change conclusions?** Yes for recall (Kong 2018, 2019); no when a caption points at a feature the chart does not make prominent (Kim 2021); text barely moves predictions (h = 0.03 to 0.28) but strongly moves perceived bias (h = 0.46 to 0.73) (Stokes 2024); titles did not change answers (Lauer & O'Brien, abstract). The tasks differ: titles govern what is remembered and how the author is judged, the picture governs what is read off. Every version argues for alignment, not persuasive titles.
2. **How much text?** More annotation was preferred (Stokes 2022); declutter plus targeted annotation (Ajani); over-annotation is a catalogued flaw (Fu; Lan & Liu). Resolution: as much text as serves the one claim.
3. **Does context text help or hurt?** It made the intended takeaway likelier (Kim; Stokes 2022) but raised bias attributions (Stokes 2024). Keep context factual and sourced.
4. **Truncated axes:** catalogues treat truncation as the top error; Correll et al. show it inflates bars and lines alike yet reject a blanket zero rule. Practical split: zero for bars; deliberate, recorded ranges for lines and dots, with the change stated in numbers.
5. **Over- or underestimation of effects?** CI and SE displays led to overestimation (Hofman; Zhang); outcome-distribution displays to underestimation (Kale 2021). Print the effect size and choose the display for the task.
6. **Is text or design the fix?** Captions did not close the CI–PI gap, text intervals gave worse decisions, instructions did not undo the cone misreading; yet deterministic misreading appeared with visualisations and not text, and p-value text showed a smaller cliff than a classic CI plot. Text is not uniformly weaker; it depends on what it replaces.
7. **Preference is not accuracy.** Experts liked CI plots that produced the largest cliff effect; decluttered charts looked more professional without being remembered better. **A skill should not treat "looks clean" or "readers like it" as a pass condition.**
8. **How common is title–chart mismatch?** An image-only catalogue tagged few misleading titles (3 of 1,143), but studies of posts with their text found mismatch dominant (41.9% in Fu; only 11% of misleading posts broke design rules in Lisnic). **The mismatch mostly lives in the words around the image, so screening only the render misses it.**

### Effect sizes at a glance

| What was varied | What changed | Source |
|---|---|---|
| Title slant on two-variable charts | 65% of recalled messages reflected the title; 80% to 89% still rated the chart neutral | Kong 2018 |
| Title misaligned with the chart | Recalled message matched the title 133 times and the visual 68 times of 398 | Kong 2019 |
| One-sided text on an ambiguous chart | Predictions barely moved (h = 0.28, 0.03); bias judgements moved a lot (h = 0.73, 0.46) | Stokes 2024 |
| Context against statistical annotation | Context takeaways 6.1 times likelier | Stokes 2022 |
| Focus (headline, highlight, linked annotation) against clutter | Story-relevant conclusion 2.96 times likelier; decluttering alone not significant | Ajani 2022 |
| Message stated twice | Recall description quality 1.99 against 1.59 | Borkin 2015 |
| Two bins against sixteen of correlational data | Causality rating 84.8 against 63.7 of 100 | Xiong (causality) |
| Prior belief about a relationship | Correlation estimates shifted about ±0.1 in r | Xiong (belief) |
| 95% CI against 95% PI of a treatment | Willingness to pay 80 against 50 (d = 0.57; risk-neutral 17.5) | Hofman 2020 |
| SE bars against SD bars, medical providers | Probability of superiority 89% against 66% (truth 72%) | Zhang 2023 |
| SE bars alone against with points, data scientists | 76% against 61% (truth 59%) | Zhang 2023 |
| Classic CI against gradient or violin | Confidence drop at p = 0.05: 0.29 against 0.15 | Helske 2021 |
| Display used to judge effect size | Error 8.6 points (dotplot) against 12.4 to 14.8 | Kale 2021 |
| 50-dot quantile dotplot for a bus decision | 97% of the optimal payoff | Fernandes 2018 |
| Axis starting at 25% instead of 0 | +0.36 severity on a 1 to 5 scale (framing: 0.07) | Correll 2020 |
| Inferential news charts showing uncertainty | 14 of 449 (3%) | Hullman 2020 |
| Misleading COVID-19 chart posts | 11% broke design rules; under 1% misread through a visual trick | Lisnic 2023 |

### What recent work adds

The deception problem has moved from visual tricks to the words and reasoning around sound charts, so a self-screen that only lints the render misses most of it. Text's measured effect is mostly on trust. Confusing the uncertainty of a mean with the spread of outcomes is not a novice error: medical providers, data scientists and faculty made it. Title wording helps most when the pattern is not already the dominant shape, so fix the chart first. Public complaints put disproportionate marks, 3-D and part-to-whole misuse at the top, which cheap proportionality checks catch. Readers rarely catch overplotting or missing data unaided.

### The data-writing figure rule, refined

The rule in `data-writing` (each figure makes one comparison and gets one sentence; read alone, the sentences make the argument) is confirmed in direction by every source that bears on it and contradicted by none. **Five refinements:**

1. **Say what the figure finds, not what it shows:** captions describing only axes had no measurable effect.
2. **Put the sentence on the chart as its title, at the top, and repeat it in the figure list:** stating the message twice improved recall.
3. **The sentence is only half the job:** the chart must make that claim its most prominent feature, checked on the render.
4. **Constrain the wording:** measure, unit and scope named; describe, do not evaluate; association words for observational data; the number with its interval when the claim is about size or strength.
5. **"One comparison" should read "one claim":** layered annotations at the marks help, provided they serve the same claim; competing patterns are what must go.

A wording for the skill, which is the notes' synthesis rather than any source's text: each figure makes one claim; its title states it in one sentence naming the measure, unit and scope, describes the feature the chart makes most prominent, gives the number with its interval when the claim is about size or strength, uses association wording for observational data, and does not evaluate; annotations at the marks serve the same claim; read alone, top to bottom, the titles make the argument. Because text moves perceived bias strongly, the stand-alone sentences must be neutral.

### Weak spots in the evidence

No study isolates a claim title against a topic title with everything else held constant (Ajani bundles title, colour and annotation; Borkin is correlational). Curse-of-knowledge mitigations, including the cold read, are untested. No study tests causal against associational wording on the same chart. Harms of different misleading features have not been measured on one scale. Samples are often small (Ajani 24; Xiong's curse experiments 17 to 29; Lim 42; Correll 25 to 40) or crowd-sourced.

## Not read

- **Not accessible:** Pandey et al. (CHI 2015), "How deceptive are deceptive visualizations?" (ACM returned 403; the abstract was cut off); used only through Correll et al.'s one-line description.
- **Abstract or summary only:** Belia et al. 2005; Cumming & Finch 2005 (the seven rules not seen); Szafir 2018 (the magazine and ACM returned 403); Lauer & O'Brien 2020; Lauer & Sanchez 2023.
- **Read in part:** Lisnic et al. 2023 (blog summary only; the PDF exceeded the fetch limit); CALVI (project abstract plus A-CALVI); Cairo 2019 (introduction only); Fu et al. 2026 (about half the HTML); Zhang et al. 2023 (through the fetch tool's extraction). Skimmed: Hullman & Diakopoulos 2011, Ren et al. 2017, Padilla et al.
- **Found but not opened (fetches failed on a usage limit):** arXiv 2507.12334, "An analysis of text functions in information visualization" (2025); arXiv 2607.00103, on thematic against episodic framing in visualisation text (2026); arXiv 2205.11911 (2022), title not confirmed; Padilla and colleagues' COVID-19 forecast-display studies, so recent forecast evidence is missing.
- **Not pursued:** the original HOPs paper (Hullman, Resnick & Adar 2015), covered through Kale 2019 and Hofman 2020; Lundgard & Satyanarayan's description levels (covered in Part 4); arXiv 2604.01181 (2026) on generative AI and misleading charts (an automation topic); any Stokes & Hearst paper other than Stokes, Bearfield & Hearst 2024.

---

# Part 6

## Exemplars, before-and-after redesigns and instructive failures

Scope: published charts that critics and practitioners hold up as excellent, grouped by the job the chart does; documented before-and-after redesigns where the redesigner names each change and why; and public failures, each tied to the reader expectation it broke. 49 cases: 25 exemplars (E1 to E25), 14 redesigns (R1 to R14) and 10 failures (F1 to F10). Every entry was checked on 7 and 8 December 2026 against its public URL; on 8 December all 58 source links returned HTTP 200 to a plain request. Where an original sits behind a paywall or blocks automated reading, the entry rests on a named write-up and says so. Descriptions are paraphrased and numbers are the sources' own. The move tags in each entry (scale, reference, uncertainty, annotation, raw data, colour, source, highlight, declutter, multiples, order, title, labels) feed the counts in this part's synthesis.

**The charts held up as excellent are mostly plain forms (line, dot, bar, heatmap, interval plot) made excellent by one or two deliberate moves:** a scale or measure that matches the question, a drawn baseline that defines "normal", visible uncertainty, raw data instead of a bare average, or one highlighted series against muted context. **The redesigns that teach most change meaning rather than looks,** and several "afters" are more complex than their "befores". **The failures cluster around a few broken reader expectations** (up means more, time runs in order, bar length is proportional to value, lines on one canvas share a scale, a band means what readers think it means) **or are analysis errors that the chart made persuasive.** Each maps to a check an agent can run.

---

## Excellent published charts, by chart job

All 25 exemplars can be rebuilt as static charts with matplotlib, seaborn, ggplot2 or Vega-Lite, except the reader-prediction step of "You Draw It" (E16).

### E1. Burn-Murdoch, Financial Times (2020): the coronavirus trajectory chart [read through write-ups]

- **Citation:** John Burn-Murdoch, Financial Times coronavirus tracker, March 2020 onward, as described by [Eye magazine (Paul Kahn, 2021)](https://www.eyemagazine.com/feature/article/the-pandemic-that-launched-a-thousand-visualisations), a [Dezeen interview (19 May 2020)](https://www.dezeen.com/2020/05/19/coronavirus-data-visulations-financial-times-interview-john-burn-murdoch/) and [Datawrapper (12 Mar 2020)](https://www.datawrapper.de/blog/weekly-chart-coronavirus-growth).
- **Why credible:** The most imitated chart of the pandemic; Datawrapper singled out its annotations; its maker describes its design history.
- **What was read:** The three write-ups. The FT original is paywalled.
- **Job and form:** Change over time. A multi-line chart with a log y-axis and an x-axis aligned to an outbreak milestone; countries are compared by slope.
- **Static rebuild:** Yes: log y, x as days since a threshold, grey context lines and a few coloured lines.

#### Design standards it sets
1. **Align series on a common starting event when the question is how fast things grew after they began:** days since the 10th death (later, since 3 average daily deaths) instead of calendar dates.
2. **Use a log y-axis when the question is growth rate,** so units are compared by slope.
3. **Draw every unit as a grey hairline and highlight a few:** the interactive version lit up the US and UK by default and let readers pick four more.
4. **Script the chart so it refreshes without hand edits.** It began as a rough R plot, moved to R plus Illustrator, and after weeks of nightly hand-tuning moved to d3 so labels and annotations placed themselves on each update.
5. Keep views readers rely on: cumulative charts were restored at readers' request after daily series were added.

#### Checks a skill could enforce
- When the claim is about growth rates of units that started at different times, the x-axis is aligned to a threshold event and the y-axis is log and labelled as log.
- Context units are muted; at most about four are coloured.
- The chart is produced from data by a script, with label positions computed, not placed by hand.
- Do not cite this chart as evidence for end labels: the sources do not say how the highlighted lines were labelled.

#### Numbers worth keeping
- 30 to 60 minutes of nightly hand-tuning for a couple of weeks before the move to d3.

### E2. Hawkins (2018): warming stripes [full post]

- **Citation:** Ed Hawkins, ["Warming stripes"](https://www.climate-lab-book.ac.uk/2018/warming-stripes/), Climate Lab Book, 22 May 2018.
- **Why credible:** A climate scientist's graphic, reproduced worldwide.
- **What was read:** The blog post. showyourstripes.info is script-rendered and gave no readable text.
- **Job and form:** Change over time. One row of coloured stripes, one per year; each year's temperature against the location's own range.
- **Static rebuild:** Yes, trivially: a one-row heatmap with a diverging palette.

#### Design standards it sets
1. **For a lay audience and a single message, remove everything that does not carry it:** stripes in time order, no axes, no values.
2. A diverging blue-to-red scale for cold to warm, and a data link under each graphic.
3. **Caution for analysis:** each graphic sets its own colour range, so colours cannot be compared across graphics; no value can be read off; the baseline is not on the chart. Pair it with a labelled anomaly chart.

#### Checks a skill could enforce
- Stripes-style minimalism is a presentation variant, never the analysis default; when used, a labelled anomaly chart accompanies it.
- A diverging palette states what its midpoint means (a reader comment on the post asked what the neutral colour stood for).
- Colours are not compared across separately scaled graphics.

#### Numbers worth keeping
- The global stripes span 1.35°C; Central England 1772–2017 runs from 7.6°C (dark blue) to 10.8°C (dark red).

### E3. Rocha, CBC (2018): tourism rank chart [read through write-up]

- **Citation:** Roberto Rocha, CBC, June 2018, analysed in [Datawrapper's Weekly Chart, 20 Dec 2018](https://www.datawrapper.de/blog/weeklychart-rankchart).
- **Why credible:** Datawrapper's designers praise it as a visual hierarchy that leads the eye.
- **What was read:** The Datawrapper write-up.
- **Job and form:** Change over time. A rank (bump) chart of China's rank among countries sending tourists to Canada.
- **Static rebuild:** Yes, with rank 1 at the top (F6 shows the cost of not doing so).

#### Design standards it sets
1. **Drop an encoding that does not serve the point:** a first draft that also encoded quantity as line width came out cluttered, so the final shows rank only, with curved lines.
2. **One coloured line carries the story** (China, in red); the other lines stay for readers who explore.

#### Checks a skill could enforce
- Rank axes put rank 1 at the top.
- Only the series named in the title is coloured; the rest are muted.
- Every encoding maps to something the claim needs.

#### Numbers worth keeping
- None beyond the description.

### E4. Muth, Datawrapper (2023): "The most common baby names are far less common these days" [full post]

- **Citation:** Lisa Charlotte Muth, [Datawrapper Weekly Chart, 26 Jun 2023](https://www.datawrapper.de/blog/the-most-common-baby-names-are-far-less-common).
- **Why credible:** By Datawrapper's lead designer, whose guidance appears in Part 3.
- **What was read:** Full post.
- **Job and form:** Change over time. Area charts of the share of births given the top names, for boys and girls.
- **Static rebuild:** Yes.

#### Design standards it sets
1. **The headline states the finding.**
2. **Translate shares into "one in N" people.**
3. **Plot shares, not counts,** so growth in total births does not mislead. The US Social Security data drop names with fewer than five occurrences, so total births must come from elsewhere to compute shares.

#### Checks a skill could enforce
- When the population grows over the period, compare shares or rates, and take the denominator from a complete source.
- The title contains the finding.

#### Numbers worth keeping
- In 1880 one US boy in 12 was named John and one girl in 14 Mary; today you would need about 200 babies to meet one Olivia or one Liam.

### E5. The Upshot, New York Times (2017): drug overdose deaths, 1980–2016 [read through write-up]

- **Citation:** The Upshot, June 2017, described in Muth's ["In defense of simple charts"](https://www.datawrapper.de/blog/in-defense-of-simple-charts), Datawrapper, 26 Jul 2021.
- **Why credible:** Kevin Quealy presented it at OpenVisConf 2018 as an example of a simple chart that mattered.
- **What was read:** The Datawrapper post; the NYT page returned 403.
- **Job and form:** Change over time. A single line of deaths per year.
- **Static rebuild:** Yes.

#### Design standards it sets
1. **When the data are new and important, use the plainest form.** The data took months to gather and had never been charted.
2. Simple charts become engaging through interesting data and good design (titles, arrows, explanations on the chart), not through unusual forms.

#### Checks a skill could enforce
- Default to the simplest form that shows the comparison; an unusual form needs a stated reason the plain one cannot serve.

#### Numbers worth keeping
- None.

### E6. Muth, Datawrapper (2020): COVID deaths on a log scale with doubling-time lines [full posts]

- **Citation:** Lisa Charlotte Muth, Datawrapper, [12 Mar 2020](https://www.datawrapper.de/blog/weekly-chart-coronavirus-growth) and [19 Mar 2020](https://www.datawrapper.de/blog/weekly-chart-coronavirus-doublingtimes).
- **Why credible:** Datawrapper's lead designer; the posts give the formula used.
- **What was read:** Both posts.
- **Job and form:** Change over time. A log-scale line chart with helper lines, then a table; each country's growth against fixed doubling times.
- **Static rebuild:** Yes.

#### Design standards it sets
1. **Reference lines translate slope into plain meaning** (doubling every N days).
2. **Choose the measure least distorted by differences in measurement:** she switched from confirmed cases to deaths because testing differed widely between countries.
3. A follow-up table showed doubling times changing, with the formula given.

#### Checks a skill could enforce
- A log chart of growth carries labelled reference lines for known rates.
- When a measure depends on measurement effort (testing, reporting), switch measure or state the caveat on the chart.

#### Numbers worth keeping
- South Korea went from doubling every 2 days to every 65 days.

### E7. Datawrapper (2018): reading a log scale, arrivals in New Zealand [full post]

- **Citation:** [Datawrapper Weekly Chart, 31 May 2018](https://www.datawrapper.de/blog/weeklychart-logscale).
- **Why credible:** A worked teaching example from Datawrapper's designers.
- **What was read:** Full post.
- **Job and form:** Change over time. A monthly line chart shown linear, then log; relative change across decades.
- **Static rebuild:** Yes.

#### Design standards it sets
1. **On a log chart, annotate a range with its multiplier** so readers learn to read it: two shaded ranges of equal height both mark 33-fold increases.
2. The log scale reveals what the linear one hides: the Second World War collapse in arrivals.

#### Checks a skill could enforce
- A log axis carries at least one reading aid: a multiplier annotation or a doubling guide.

#### Numbers worth keeping
- 40 visitors in April 1942 against 1,310 three years earlier; two 33-fold rises, the post-war recovery over ten years and the growth from 1952 to 1984.

### E8. Our World in Data: excess mortality P-scores [full page]

- **Citation:** [Our World in Data, excess mortality](https://ourworldindata.org/excess-mortality-covid), page read December 2026.
- **Why credible:** A research publisher whose house rules appear in Part 3; the baseline is Karlinsky and Kobak's World Mortality Dataset model.
- **What was read:** The full page.
- **Job and form:** Deviation from a baseline. Lines of per cent deviation from expected deaths, by country.
- **Static rebuild:** Yes.

#### Design standards it sets
1. **Define the baseline in words beside the chart:** excess deaths are reported minus projected deaths, from a regression fitted to 2015–2019 deaths for each region that captures season and trend.
2. **Use per cent deviation (the P-score) to compare units of different size.**
3. **Say when and why the baseline changed and keep the old version reachable:** OWID dropped a 2015–2019 average because an average misses rising deaths in growing, ageing populations.
4. Note definitional differences (countries define reporting weeks differently).

#### Checks a skill could enforce
- Any "excess", "above normal" or "against expected" chart states its baseline method on or beside the chart.
- Units of different size are compared on per cent deviation or a rate.
- A change of baseline is disclosed with its reason.

#### Numbers worth keeping
- Baseline fitted to 2015–2019.

### E9. Datawrapper (2020): New York City weekly deaths against normal [full post]

- **Citation:** Simon, [Datawrapper Weekly Chart, 28 May 2020](https://www.datawrapper.de/blog/weekly-chart-covid19-excess-mortality).
- **Why credible:** Datawrapper's weekly series, with the processing code shared.
- **What was read:** Full post.
- **Job and form:** Deviation from a baseline. Weekly deaths in 2020 against the average of previous years; the gap is the excess.
- **Static rebuild:** Yes.

#### Design standards it sets
1. **Draw the expected line on the same axis as the actual line.**
2. **Name the sources and share the code:** the NYT's public repository and the Human Mortality Database's short-term mortality series, with R scripts.

#### Checks a skill could enforce
- Expected and actual values share one axis.
- A source line is present; the processing script is saved with the chart.

#### Numbers worth keeping
- None.

### E10. Pew Research Center, presenting an EPI chart (2014): the jobs gap [description only]

- **Citation:** [Pew Research Center, "Chart of the Week", 6 Jun 2014](https://www.pewresearch.org/fact-tank/2014/06/06/chart-of-the-week-how-u-s-regained-all-its-lost-jobs-but-still-fell-behind/).
- **Why credible:** A research institute (Part 3) presenting an Economic Policy Institute analysis.
- **What was read:** Pew's description; the chart image itself was not examined.
- **Job and form:** Deviation from a baseline. Actual payroll jobs against the jobs needed to restore the pre-recession employment-to-population ratio.
- **Static rebuild:** Yes.

#### Design standards it sets
1. **The right baseline is often a counterfactual that grows** (here with the working-age population), not the old peak.

#### Checks a skill could enforce
- "Back to the peak" or "record high" claims are tested against a population- or exposure-adjusted baseline before they reach a title.

#### Numbers worth keeping
- Payroll jobs had just passed the January 2008 peak (138,463,000 against 138,365,000), but with about 15 million more working-age people the economy was still about 7 million jobs short of the pre-recession employment rate.

### E11. Mercer, Kennedy & Keeter, Pew (2024): opt-in polls against probability panels [full post]

- **Citation:** A. Mercer, C. Kennedy and S. Keeter, [Pew Research Center, 5 Mar 2024](https://www.pewresearch.org/short-reads/2024/03/05/online-opt-in-polls-can-produce-misleading-results-especially-for-young-people-and-hispanic-adults/).
- **Why credible:** Pew's survey methodologists.
- **What was read:** The post and the charts' alt text; the visible chart titles were not checked.
- **Job and form:** Ranking and comparison across groups. Dot plots of the same question estimated by opt-in polls and by probability panels, group by group.
- **Static rebuild:** Yes.

#### Design standards it sets
1. **Two dots per group is the cleanest way to compare two estimates across many groups.**
2. The chart's description (alt text) states the finding.

#### Checks a skill could enforce
- Two estimates per group: a dot plot (dumbbell), not grouped bars.
- Alt text states the finding, not the encoding.

#### Numbers worth keeping
- 12% of under-30 opt-in respondents claimed to be licensed to operate a nuclear submarine, as did 24% of opt-in respondents identifying as Hispanic.

### E12. Watts, The Times (2018): knife crime by police force [read through write-up]

- **Citation:** Ryan Watts, The Times, 2018, analysed in [Datawrapper's Weekly Chart, 17 Jan 2019](https://www.datawrapper.de/blog/weekly-chart-range-plot-the-times-ryan-watts).
- **Why credible:** A newsroom chart built to a reporter's brief, with its trade-offs analysed by Datawrapper.
- **What was read:** The Datawrapper write-up.
- **Job and form:** Ranking and comparison. Columns per police force with an average line.
- **Static rebuild:** Yes, labelling every force directly.

#### Design standards it sets
1. **A reference line at the average turns a ranking into above and below.**
2. **Name the trade-off of each version:** the original kept all forces on one screen but hid their names behind hover; Datawrapper's rebuild as an arrow plot shows change between two dates.

#### Checks a skill could enforce
- A ranking against a benchmark draws the benchmark.
- A static chart labels every unit directly; no information lives only in hover.

#### Numbers worth keeping
- None.

### E13. Allen et al. (2019, revised 2021): raincloud plots [full text]

- **Citation:** M. Allen et al., ["Raincloud plots: a multi-platform tool for robust data visualization"](https://pmc.ncbi.nlm.nih.gov/articles/PMC6480976/), Wellcome Open Research, 2019 (version 2, 2021).
- **Why credible:** Peer-reviewed open methods paper with code for R, Python and Matlab, and an R package in version 2.
- **What was read:** The PMC full text (the journal page gave no readable text).
- **Job and form:** Distribution. Half-violin density, jittered raw points and a box plot, across conditions.
- **Static rebuild:** Yes (ggdist, ptitprince or seaborn).

#### Design standards it sets
1. **Show raw data, density and summary together.**
2. **Bars of means with standard-error whiskers** are easily distorted by cropping the axis, hide the data, mislead about the size of differences and hide differences in distribution.

#### Checks a skill could enforce
- Continuous outcomes compared across groups show the points or the distribution, never bars with error bars alone.

#### Numbers worth keeping
- Two simulated groups, each with mean 50, SD 25 and 1,000 observations, look identical as bars with SE whiskers although one is drawn from an exponential distribution.

### E14. Datawrapper (2026): life expectancy beeswarm [full post; recent]

- **Citation:** Linus, [Datawrapper Weekly Chart, 4 Jun 2026](https://www.datawrapper.de/blog/life-expectancy-beeswarm-plot).
- **Why credible:** Datawrapper's weekly series; offsets computed with R's beeswarm package.
- **What was read:** Full post.
- **Job and form:** Distribution. A beeswarm of life expectancy by country, women against men.
- **Static rebuild:** Yes (seaborn swarmplot, ggbeeswarm).

#### Design standards it sets
1. **One dot per unit, so clusters and outliers show.**
2. **Tell the reader which axis carries no value:** vertical position in a beeswarm is only an offset.

#### Checks a skill could enforce
- Beeswarm and jittered charts say in a note that the offset direction is meaningless.

#### Numbers worth keeping
- Life expectancy runs from 53.4 years (men in Chad) to 88.6 (women in Monaco); women live longer everywhere, by almost 12 years in Russia and 3 in Norway.

### E15. Erdmann (ZEIT Online) and Bhattacharya & Kundu (Mint) (2018): distribution lines [read through write-up]

- **Citation:** Charts by Elena Erdmann (ZEIT Online) and by Pramit Bhattacharya with Tadit Kundu (Mint), analysed in [Datawrapper's Weekly Chart, 6 Dec 2018](https://www.datawrapper.de/blog/weeklychart-distribution).
- **Why credible:** Two newsroom charts compared by Datawrapper's designers.
- **What was read:** The Datawrapper write-up.
- **Job and form:** Distribution. One line per distribution, showing how its shape shifts across years or groups.
- **Static rebuild:** Yes.

#### Design standards it sets
1. **Show the whole distribution, not the average.**
2. **Colour ordered groups sequentially:** ZEIT ran from dark green (1972) to red (2016), with the peak of births moving to older mothers.
3. **Choose absolute or relative distributions on purpose:** ZEIT's absolute births make the areas differ; Mint's shares of people by age at first intercourse give each curve the same area.

#### Checks a skill could enforce
- Ordered groups such as years use a sequential colour scale.
- The chart says whether curves are counts or shares.

#### Numbers worth keeping
- For every 1,000 women aged 22, there were 122 births in 1972 and 32 in 2016.

### E16. The Upshot, New York Times (2015): "You Draw It", family income and college [read through awards entry]

- **Citation:** The Upshot, May 2015, described in its [Online Journalism Awards entry](https://awards.journalists.org/entries/the-upshot-inequality/).
- **Why credible:** An award-winning interactive with very large reader participation.
- **What was read:** The awards entry; the NYT page returned 403 (the date comes from the original URL).
- **Job and form:** Correlation. A line chart the reader draws before seeing the data: college enrolment against parents' income percentile.
- **Static rebuild:** Partly. The line and a typical wrong guess can be drawn statically; the prediction step cannot.

#### Design standards it sets
1. **Have readers predict before showing them,** then compare the guess with reality.

#### Checks a skill could enforce
- Not checkable in a static chart. A static stand-in draws the real line next to a common wrong guess.

#### Numbers worth keeping
- Each percentile up the income distribution raises enrolment by about 0.7 percentage point, all the way up; hundreds of thousands of readers drew a guess, and many were wrong.

### E17. Britton, Fisher & Whitley, Bank of England (1998): the fan chart [full article]

- **Citation:** E. Britton, P. Fisher and J. Whitley, ["The Inflation Report projections: understanding the fan chart"](https://www.bankofengland.co.uk/quarterly-bulletin/1998/q1/the-inflation-report-projections-understanding-the-fan-chart), Bank of England Quarterly Bulletin, 1998 Q1 ([PDF](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/1998/the-inflation-report-projections-understanding-the-fan-chart)).
- **Why credible:** The central bank's own account of why it changed its forecast chart (the before is R14).
- **What was read:** The article.
- **Job and form:** Uncertainty. A central line with nested probability bands across the forecast horizon.
- **Static rebuild:** Yes (stacked fills between quantiles).

#### Design standards it sets
1. **Graded probability bands, not one hard-edged band:** the darkest central band has a 10% chance of containing inflation, and each pair of lighter bands adds 10 points, out to 90%.
2. **Bands widen and fade with the horizon,** and a two-piece normal distribution allows skewed risks.

#### Checks a skill could enforce
- Forecast bands are graded, with their probabilities stated in the legend or caption.
- Bands widen with the horizon; asymmetric risk is allowed, not forced symmetric.

#### Numbers worth keeping
- Bands in 10-point steps out to 90%.

### E18. Cochrane (2020): the logo forest plot [full page]

- **Citation:** [Cochrane news item, 10 Dec 2020](https://www.cochrane.org/about-us/news/featured-review-antenatal-corticosteroids-accelerating-fetal-lung-maturation-women-risk-preterm).
- **Why credible:** The organisation of systematic reviewers, explaining its own logo.
- **What was read:** The news item (the "our logo" page returned 404).
- **Job and form:** Uncertainty. A forest plot of each trial's effect and the pooled effect against no difference.
- **Static rebuild:** Yes.

#### Design standards it sets
1. **One row per estimate with its interval; a different shape (a diamond) for the pooled estimate; a reference line at no effect.** The diamond sits left of the line, so antenatal steroids reduce neonatal death.

#### Checks a skill could enforce
- Charts of several estimates give one row per estimate with its interval, mark the pooled estimate differently, and draw the no-effect line.

#### Numbers worth keeping
- The logo shows the evidence available in 1982; there are now too many trials to draw as lines, but the diamond would sit in the same place.

### E19. Kastellec & Leoni (2007): coefficient plots instead of regression tables [abstract only]

- **Citation:** J. P. Kastellec and E. L. Leoni, "Using graphs instead of tables in political science", Perspectives on Politics 5(4), 2007 ([Cambridge abstract](https://doi.org/10.1017/S1537592707072209)); also Part 2, entry 22.
- **Why credible:** Peer-reviewed and widely cited in political science.
- **What was read:** The abstract; the full text is paywalled and the replication site, tables2graphs.com, has expired.
- **Job and form:** Uncertainty. Dot-and-whisker plots of estimates and intervals across variables or models.
- **Static rebuild:** Yes.

#### Design standards it sets
1. **Replace a regression table with a dot-and-whisker plot,** which puts point estimates and intervals first.

#### Checks a skill could enforce
- Model results go into a coefficient plot with intervals and a zero line, not a table alone.

#### Numbers worth keeping
- None read.

### E20. The Economist (2021 onward): excess-death estimates with 95% ranges [README only]

- **Citation:** [The Economist's excess-deaths model repository](https://github.com/TheEconomist/covid-19-the-economist-global-excess-deaths-model) (model by Sondre Ulvund Solstad).
- **Why credible:** A newsroom model published with its code and data.
- **What was read:** The README; the tracker chart is paywalled, so its form was not seen.
- **Job and form:** Uncertainty. Estimated against reported deaths by country, with ranges.
- **Static rebuild:** Yes.

#### Design standards it sets
1. **Report and draw the range, not only the central estimate:** with limited data, central estimates mislead unless the range is narrow.
2. **Publish the method.**

#### Checks a skill could enforce
- Model-based estimates carry their interval on the chart and link the method.

#### Numbers worth keeping
- 95% ranges.

### E21. Datawrapper (2021): three ideas for better poll charts [full post]

- **Citation:** Simon, [Datawrapper Weekly Chart, 1 Jul 2021](https://www.datawrapper.de/blog/visualizing-election-polls).
- **Why credible:** Datawrapper's weekly series.
- **What was read:** Full post.
- **Job and form:** Uncertainty. Poll bars with margins of error, split bars by pollster, and poll trends with annotations.
- **Static rebuild:** Yes.

#### Design standards it sets
1. **Put the margin of error on every estimate.**
2. **Show disagreement between sources** (split bars by pollster), because pollsters differ.
3. Show polls over time with campaign events annotated.

#### Checks a skill could enforce
- Survey estimates carry their margin of error.
- When sources disagree, the chart shows the sources rather than one blended number.

#### Numbers worth keeping
- About ±2 to 3 points for German samples of 1,000 to 3,000.

### E22. Polack et al., New England Journal of Medicine (2020): Pfizer–BioNTech trial, Figure 3 [full text]

- **Citation:** F. P. Polack et al., ["Safety and efficacy of the BNT162b2 mRNA Covid-19 vaccine"](https://pmc.ncbi.nlm.nih.gov/articles/PMC7745181/), NEJM, published online 10 Dec 2020.
- **Why credible:** The pivotal trial report in a leading medical journal.
- **What was read:** The PMC full text.
- **Job and form:** Experiment results. Cumulative incidence curves for vaccine and placebo from the first dose, with an inset.
- **Static rebuild:** Yes (step plot).

#### Design standards it sets
1. **Plot both arms over time, not only the final number,** so the reader sees when the effect starts.
2. **An inset enlarges the early period;** each symbol is a case on its onset day, filled for severe cases.
3. **State the effect with its interval.**

#### Checks a skill could enforce
- Experiment results over time plot every arm from randomisation on one axis, with the effect and its interval stated.

#### Numbers worth keeping
- 43,548 participants randomised; from 7 days after dose 2, 8 cases with vaccine against 162 with placebo (95% efficacy); curves separate about 12 days after dose 1; efficacy between doses 52% (39 against 82 cases).

### E23. Schultzberg, Spotify Engineering (2024): decisions with many metrics [full post]

- **Citation:** Mårten Schultzberg, [Spotify Engineering blog, March 2024](https://engineering.atspotify.com/2024/3/risk-aware-product-decisions-in-a-b-tests-with-multiple-metrics), on risk-aware product decisions in A/B tests with multiple metrics.
- **Why credible:** An experimentation-platform team explaining its own decision rule.
- **What was read:** Full post. Netflix's "What is an A/B test?" figures could not be read (403).
- **Job and form:** Experiment results. A decision matrix, and a line chart of power against the number of guardrail metrics.
- **Static rebuild:** Yes.

#### Design standards it sets
1. **Chart the consequences of the decision rule before the test runs.**
2. Colour encodes correct against incorrect decisions.

#### Checks a skill could enforce
- For an A/B decision with several guardrail metrics, state or chart the joint power.

#### Numbers worth keeping
- With 80% power per guardrail test, the chance that all pass together falls below 40% with 5 guardrails and to about 11% with 10, assuming independent metrics.

### E24. DeBold & Friedman, Wall Street Journal (2015): vaccines and infectious diseases [read through write-ups]

- **Citation:** Tynan DeBold and Dov Friedman, "Battling infectious diseases in the 20th century: the impact of vaccines", WSJ, 2015, described by [Project Tycho](https://www.tycho.pitt.edu/featured-works/featured-work/13) and [Randal Olson (March 2016)](https://www.randalolson.com/2016/03/04/revisiting-the-vaccine-visualizations/).
- **Why credible:** Widely shared; built on Project Tycho's public data; critiqued in detail by Olson (R13).
- **What was read:** The two write-ups; the WSJ page refused automated reading.
- **Job and form:** Small multiples. One heatmap of states by years per disease, cases per 100,000, with the vaccine's introduction marked.
- **Static rebuild:** Yes, with a sequential palette.

#### Design standards it sets
1. **The same layout across a set, and a vertical line for the intervention.**
2. **Rates per 100,000, not counts.**
3. **Olson's critique:** the colours run through much of the rainbow at irregular intervals, a poor fit for a continuous rate; much of the gradient becomes indistinguishable under red–green colour-blindness simulation; and state detail distracts from the message.

#### Checks a skill could enforce
- An intervention date is marked with a reference line.
- Continuous rates use a sequential palette that survives colour-vision simulation.

#### Numbers worth keeping
- Seven diseases, 50 states and DC, about 70 years.

### E25. Datawrapper (2018), remaking Rankin: population by altitude [full post]

- **Citation:** [Datawrapper Weekly Chart, 24 May 2018](https://www.datawrapper.de/blog/weeklychart-scatterplotlinechart), remaking a chart by Bill Rankin.
- **Why credible:** A documented remake that names its trade-offs, updated after a reader's critique.
- **What was read:** Full post with its update.
- **Job and form:** Scale and axis choices. A line chart of world population by elevation.
- **Static rebuild:** Yes.

#### Design standards it sets
1. **Name the scale trade-off:** Rankin's log scale gave room to the low altitudes where most people live; Datawrapper's linear scale showed the long tail, arguing that log scales are never intuitive and here trade the overall picture for detail.
2. **Pick an axis orientation that matches what the shape suggests:** Francis Gagnon flipped the axes, because the climb at the end of the curve suggested many people live high up, the opposite of the truth.

#### Checks a skill could enforce
- When the dominant shape of the chart suggests the opposite of the finding, reorient or re-scale.
- The scale choice and what it hides are stated.

#### Numbers worth keeping
- About 13% of people live above 1,000 m.

### What the exemplars add up to

**Excellence in analysis charts comes mostly from choosing the comparison (scale, measure, baseline, alignment), not from a rare form:** at least 21 of the 25 exemplars use a common form (line, area, dot, bar, heatmap, interval or forest plot, beeswarm); the exceptions are the warming stripes, the raincloud plot, "You Draw It", and the Economist ranges, whose form was not seen. **"What counts as normal?" is a design decision the best examples write onto the chart:** OWID's projected baseline, New York's past-years average, EPI's population-adjusted jobs need, the forest plot's no-effect line, the Times' average line. **Uncertainty has a small, reusable set of forms** an agent can default to: graded bands (E17), an interval per estimate (E18, E19), ranges drawn with points (E20, E21), and both arms over time (E22). **Simple is context-dependent:** the warming stripes drop all axes and values, which suits public persuasion but not analysis, so stripes-style minimalism is a presentation variant, not a default. Correlation and part-to-whole are thin: no major-publisher scatterplot and no business ECDF exemplar could be read.

---

## Before-and-after redesigns

**The redesigns that teach most change one thing at a time, and the change is usually about meaning:** say in words on the chart what an axis or index means, colour by a real category, reorder panels to follow cause and effect, swap a dual axis or a tangle of lines for panels, or change the scale or measure. **Several "afters" are more complex than their "befores";** the rule the redesigners apply is fit to the message, not minimalism. The failures section adds five more before-and-after pairs, where a critic or the publisher redrew the chart (F1, F2, F3, F4 and F7).

### R1. Aisch for DIE ZEIT (2026): presidential approval ratings [full post; recent]

- **Citation:** Gregor Aisch, [Datawrapper "Fix my chart", 25 Mar 2026](https://www.datawrapper.de/blog/fix-my-chart-approval-ratings).
- **Why credible:** By Datawrapper's co-founder, who lists each change and its reason.
- **What was read:** Full post.
- **Before:** A yellow line of raw approval ratings, a blue line of each president's average, and red and blue background stripes for party. Blue meant two things; yellow meant nothing.
- **After:** The background removed and the lines coloured by party; averages drawn thicker in party colours, which also removed a stepped look; raw lines pushed back; every president labelled in small type for readers who explore; annotations for key events (two wars, Watergate, 9/11) restored.

#### Design standards it sets
1. **Each colour has one meaning, and no colour is without one.**
2. **Tell readers where to look first:** one layer emphasised (thicker, darker), the other receding.
3. A dense chart is fine when the hierarchy is clear: small labels for explorers sit under a clear main layer.

#### Checks a skill could enforce
- List every colour and what it encodes; fail when one colour encodes two things or a colour encodes nothing.
- One layer carries visibly more weight than the rest.

#### Numbers worth keeping
- None.

### R2. Mintzer-Sweeney (2025): bridge conditions, donuts into bars [full post]

- **Citation:** Rose Mintzer-Sweeney, [Datawrapper "Fix my chart", 14 May 2025](https://www.datawrapper.de/blog/fix-my-chart-donuts-into-bars).
- **Why credible:** Datawrapper's redesign series, with reasons given.
- **What was read:** Full post.
- **Before:** One donut per US state showing bridges in poor, fair and good condition, in stoplight colours; all the donuts looked alike.
- **After:** A table of mini bar charts on a common 0–100 scale, sortable, sorted by "poor" by default, with a softer stoplight palette.

#### Design standards it sets
1. **When the data show no overall pattern, help each reader find their own row** and compare along a common scale, across rows and down columns.

#### Checks a skill could enforce
- Many small part-to-whole charts become bars on one shared 0–100 scale, sorted by the share the claim is about.

#### Numbers worth keeping
- None.

### R3. Mintzer-Sweeney (2024): employment at a record high, explaining an index [full post]

- **Citation:** Rose Mintzer-Sweeney, [Datawrapper "Fix my chart", 8 May 2024](https://www.datawrapper.de/blog/fix-my-chart-y-axis).
- **Why credible:** The redesign was prompted by test readers' actual misreading.
- **What was read:** Full post.
- **Before:** An indexed chart of OECD employment rates that test readers took to mean every country now had the same rate.
- **After:** The zero line labelled in words with its reference quarter (Q3 2023), axis values explained in words as differences from it, and every axis label and tooltip written as a negative percentage.

#### Design standards it sets
1. **An unfamiliar index must say on the chart, in words, what zero means.**

#### Checks a skill could enforce
- Indexed charts label the base (value and period) on the chart, not only in a note.

#### Numbers worth keeping
- None.

### R4. Mintzer-Sweeney (2024): India since independence, sequential panels [full post]

- **Citation:** Rose Mintzer-Sweeney, [Datawrapper "Fix my chart", 30 Sep 2024](https://www.datawrapper.de/blog/fix-my-chart-sequential-storytelling).
- **Why credible:** Datawrapper's redesign series.
- **What was read:** Full post.
- **Before:** Population, life expectancy, child mortality and fertility in one multi-line chart, which showed only that two rose and two fell, without the scale of change or how the trends connect.
- **After:** One row of panels read like a comic strip, reordered so falling fertility is offset by gains in infant mortality and life expectancy; orange marks trends that reduce population, green those that increase it; text annotations carry the narrative.

#### Design standards it sets
1. **Linked trends need a reading order:** panels in sequence, with colour carrying the role each trend plays.

#### Checks a skill could enforce
- Series in different units that the claim links causally go into ordered panels, not one multi-line chart.

#### Numbers worth keeping
- None.

### R5. Mintzer-Sweeney (2024): Berlin bike thefts [full post]

- **Citation:** Rose Mintzer-Sweeney, [Datawrapper "Fix my chart", 13 Dec 2024](https://www.datawrapper.de/blog/fix-my-chart-simple-data).
- **Why credible:** Datawrapper's redesign series.
- **What was read:** Full post.
- **Before:** Reported against solved bike thefts, where the stark gap did not stand out.
- **After:** Text annotations act as a direct colour key and stress the gap; restatements of the data (only 5% solved) sit on the chart, while added context goes in the subtitle or footnote; contrast raised and the grid toned down.

#### Design standards it sets
1. **Clear data need emphasis, not decoration.**
2. **Restate the data on the chart; put added context in the subtitle or footnote.**

#### Checks a skill could enforce
- Direct labels replace the legend.
- The key number is written on the chart and equals the computed value.

#### Numbers worth keeping
- 5% of thefts solved.

### R6. Muth (2026): bike sales in Germany, dual axis against small multiples against index [full post; recent]

- **Citation:** Lisa Charlotte Muth, [Datawrapper Weekly Chart, 23 Jul 2026](https://www.datawrapper.de/blog/why-i-changed-my-mind-on-dual-axis-charts), on why she changed her mind on dual-axis charts.
- **Why credible:** A designer who argued against dual axes in 2018 reverses her view with three worked versions.
- **What was read:** Full post.
- **Before and after (three versions):** (a) A dual-axis chart: stacked columns of bikes sold, regular and e-bikes (0 to 5.1 million), and a line for sales value (0 to 7.4 billion euros). It shows units sold were the same in 2017 and 2025 while value more than doubled, and that more than half the bikes sold in 2025 were e-bikes. (b) Small-multiple lines: room for annotations and a clearer fall in regular bikes, but peaks are harder to compare and the shares are lost. (c) An index chart: four lines, with no shares and no absolute values.

#### Design standards it sets
1. **Both the dual axis and the small multiples work for these data;** she changed her mind after a well-designed May 2022 FT dual-axis chart by Burn-Murdoch, and cites Toph Tucker's point that unnormalised lines keep absolute levels as landmarks.
2. **A dual axis is acceptable when the units truly differ and both levels matter;** each alternative loses something specific, and the choice should name what.

#### Checks a skill could enforce
- A dual axis passes only with two different units, both axes labelled with units, and no claim resting on where the lines cross; the contract names what an index or panels would lose.

#### Numbers worth keeping
- 3.8 million bikes sold in both 2017 and 2025.

### R7. Muth (2024): Ireland's Olympic medal ranks [full post]

- **Citation:** Lisa Charlotte Muth, [Datawrapper Weekly Chart, 15 Aug 2024](https://www.datawrapper.de/blog/irish-times-chart-redesigned-olympics); the before is F6.
- **Why credible:** A documented remake including a tried and rejected richer version.
- **What was read:** Full post.
- **Before:** An Irish Times chart with the top ranks at the bottom, so 2024 looked worse than 2016, and an impossible rank of 0.
- **After:** Rank 1 at the top and the data corrected. She then tried adding other nations, a longer history and a measure of share of medal-winning nations, which showed Ireland's best ever result, but concluded the more complex chart was not worth the reading effort.

#### Design standards it sets
1. **Follow the reader's expectation for rank (1 at the top) and check the data.**
2. **A stopping rule:** when the simple fix tells the story, more context can make the chart worse.

#### Checks a skill could enforce
- Rank axes put 1 at the top; every value is possible (no rank 0).
- Before adding context to a chart that already tells the story, ask whether it changes the claim; if not, stop.

#### Numbers worth keeping
- Ireland's 2024 result was in the top 25% of medal-winning nations.

### R8. Muth (2018): a spurious-correlation chart remade as an index [full post]

- **Citation:** Lisa Charlotte Muth, [Datawrapper Weekly Chart, 10 May 2018](https://www.datawrapper.de/blog/weeklychart-indexcharts).
- **Why credible:** A worked method with the calculation shown step by step.
- **What was read:** Full post.
- **Before:** A Spurious Correlations dual-axis chart of the US marriage rate (8 to 10 per 1,000) and car sales (5 to 9 million).
- **After:** Both series indexed to 100 in 1999 on one axis, with the calculation explained.

#### Design standards it sets
1. **An index shows relative change on one honest axis.**

#### Checks a skill could enforce
- Series in different units compared for relative change are indexed to a stated base period on one axis.

#### Numbers worth keeping
- None beyond the axis ranges.

### R9. Datawrapper (2023): four ways to compare carbon emissions [full post]

- **Citation:** Jack, [Datawrapper Weekly Chart, 6 Jul 2023](https://www.datawrapper.de/blog/four-ways-compare-emissions).
- **Why credible:** A compact, checkable stand-in for FlowingData's "One dataset, visualized 25 ways", which could not be read.
- **What was read:** Full post.
- **Before:** A Reddit map titled with the claim that China emits more CO2 than the entire Western hemisphere, based on one year's production-based totals.
- **After:** Four maps from Our World in Data: total emissions, per capita, cumulative since 1750, and consumption-based.

#### Design standards it sets
1. **The measure, not the chart type, decides the message.**

#### Checks a skill could enforce
- Before titling a comparison of units, compute it under the alternative measures (total, per capita, cumulative, consumption-based) and state which one the title uses; flag a title that reverses under a plausible alternative.

#### Numbers worth keeping
- China emitted over twice as much as the US in 2020; Qatar led per capita at 33.6 tonnes; cumulatively since 1750, the US emitted more than the next five countries combined.

### R10. Velez, Storytelling with Data (2021): insurance claim settlement, a line chart becomes a combo chart [full post]

- **Citation:** Alex Velez, [Storytelling with Data blog, 17 Nov 2021](https://www.storytellingwithdata.com/blog/2021/11/17/a-combo-chart-makeover).
- **Why credible:** From the Storytelling with Data team (Part 2, entry 16), with each step shown.
- **What was read:** Full post.
- **Before:** A line chart with markers, data labels, tiny type, unexplained acronyms, and an unclear legend and title.
- **After:** Acronyms spelled out and a specific title; the three process steps as a stacked area in process order and one blue hue, with the total as a black line; the gap between the sum of the steps and the total (idle time) highlighted.

#### Design standards it sets
1. **Pick the form that keeps the data's structure:** the steps have a natural order a line chart cannot keep, and the story was the part-to-whole gap. The redesigner's maxim is never to rule out a chart type.
2. **Spell out acronyms and make the title specific.**

#### Checks a skill could enforce
- No unexplained acronyms in titles, labels or legends.
- Ordered parts are stacked in their natural order with shades of one hue.

#### Numbers worth keeping
- None.

### R11. Cisneros, Storytelling with Data (2025): a 15-series trade forecast [full post]

- **Citation:** Mike Cisneros, [Storytelling with Data blog, 4 Aug 2025](https://www.storytellingwithdata.com/blog/my-favorite-makeover-that-didnt-make-the-book), a makeover left out of the team's book.
- **Why credible:** From the Storytelling with Data team, with the live and leave-behind versions shown.
- **What was read:** Full post.
- **Before:** One slide with 15 overlapping series in mixed colours and markers, acronyms, and a long legend that did not separate export from import models.
- **After:** A sequence of slides, one idea each: the pre-election baseline forecast kept as a reference line, the range of revised models as a grey band, and single models highlighted with annotations explaining their assumptions. For readers who will not see the talk, a one-page summary with two focused charts, direct annotations, colour tying text to chart and a bold takeaway.

#### Design standards it sets
1. **Do not show everything at once; build the story in layers.**
2. **Collapse many similar series into a band** and highlight the few the claim names.
3. A leave-behind version differs from a presented one.

#### Checks a skill could enforce
- Above about five series, band the range or split into a sequence; highlight only the series named in the claim.

#### Numbers worth keeping
- 15 series on the original slide.

### R12. ONS Digital (2019): UK employment and unemployment, drop the dual axis [full post]

- **Citation:** [ONS Digital blog, 3 Jul 2019](https://digitalblog.ons.gov.uk/2019/07/03/dueling-with-axis-the-problems-with-dual-axis-charts/).
- **Why credible:** The UK statistics office explaining its own guidance (Part 3).
- **What was read:** Full post.
- **Before:** A dual-axis chart of the employment and unemployment rates, 2006–2018, which invites false readings such as unemployment exceeding employment around 2008.
- **After:** Either one axis with the 2008 recession annotated, or two charts with their own scales in one figure.

#### Design standards it sets
1. **A shared canvas invites comparisons the scales do not support.** Series in the same unit (here, rates) belong on one axis.

#### Checks a skill could enforce
- Same-unit series never get two y-axes.
- No reading of a crossing between lines on different scales.

#### Numbers worth keeping
- None.

### R13. Olson (2016): the WSJ vaccine heatmaps remade [full post]

- **Citation:** Randal Olson, [blog post, 4 Mar 2016](https://www.randalolson.com/2016/03/04/revisiting-the-vaccine-visualizations/); the before is E24.
- **Why credible:** A data scientist's documented set of alternatives, each with its trade-off.
- **What was read:** Full post.
- **Before:** The WSJ heatmaps with a rainbow-like palette.
- **After:** Four alternatives: a sequential single-hue palette, which survives colour-blindness simulation; one light line per state plus a median, which he calls messy; small multiples per state on a shared time axis, which reveal state stories such as South Dakota's decline before the vaccine; and the median across states with bootstrapped 95% bands, showing a rise from the 1940s, a fall after the 1955 polio vaccine and near-elimination in the 1960s.

#### Design standards it sets
1. **The form follows the story:** heatmaps suit broad patterns; lines and small multiples suit specific values.
2. **An aggregate across units can carry a bootstrapped interval.**

#### Checks a skill could enforce
- Continuous rates use a sequential palette checked under colour-vision simulation.
- A summary line across many units carries an interval.

#### Numbers worth keeping
- Bootstrapped 95% bands around the median.

### R14. Bank of England (1998): from one shaded band to the fan chart [full article]

- **Citation:** [Bank of England Quarterly Bulletin, 1998 Q1](https://www.bankofengland.co.uk/quarterly-bulletin/1998/q1/the-inflation-report-projections-understanding-the-fan-chart); the after is E17.
- **Why credible:** The central bank's own account of a misreading and its fix.
- **What was read:** The article.
- **Before (February 1993 to February 1996):** A central projection with one blue band built from average past forecast errors, expected to contain the outturn just over half the time, and often read as hard upper and lower bounds.
- **After (from February 1996):** Graded probability bands in 10-point steps out to 90%, darkest at the centre, widening and fading with the horizon, and able to show skewed risk.

#### Design standards it sets
1. **A single hard-edged band is read as bounds;** readers fixed on the central line. Graded bands fix both.

#### Checks a skill could enforce
- Forecast uncertainty is never drawn as a single hard-edged band.

#### Numbers worth keeping
- The old band covered the outturn just over half the time.

### What the redesigns add up to

**The most frequent change is adding words on the chart:** annotations or verbal axis explanations appear in 7 of 14 afters (8 counting the direct text key in R5), followed by a change of scale or measure (6) and colour tied to a real category (6). **Dual-axis charts are the most common "before"** (R6, R8, R12, plus F4), and the fixes differ: index, panels or a single axis; R6 is the most balanced statement of when a dual axis is acceptable. **Several afters add complexity on purpose** (R1, R6, R10), so a rule like "simplify" would be wrong; a better rule is that each element has one meaning and the reader knows where to look first. **R7 supplies a stopping rule:** once the simple fix tells the story, more context can make it worse. Almost every after is a static chart built in Datawrapper, Excel or PowerPoint, so an agent with matplotlib or ggplot2 can reproduce them all; the only exception, the searchable table in R2, works as a static sorted version.

---

## Instructive failures

**Public chart failures cluster around a few broken reader expectations:** up means more, time runs left to right in order, bar length is proportional to value, lines on one canvas share a scale, and a cone or band means what readers think it means. **The rest are failures of analysis shown as a chart:** sampling on the outcome, a trend resting on one noisy point, or an embedding read as geometry. Intent is often unknowable or disputed, so a check should judge what a reader will see, not what the maker meant.

### F1. Chan, Reuters (2014): "Gun deaths in Florida" with an inverted y-axis [read through write-ups]

- **Citation:** Christine Chan, Reuters, 2014, as discussed by Lisa Wade in [Pacific Standard, reprinting Sociological Images](https://psmag.com/news/mislead-charts-stand-ground-laws-gun-deaths-79726/), and by [Live Science](https://www.livescience.com/45083-misleading-gun-death-chart.html).
- **Why credible:** A widely discussed case with a flipped version published alongside the original and the maker's own explanation.
- **What was read:** The two write-ups; the Reuters original and Business Insider's corrected version were not read, and the year comes from search listings and the Live Science context.
- **What happened:** The y-axis ran from 0 at the top to 800 at the bottom, so the rise in deaths after Florida's 2005 "Stand Your Ground" law looked like a fall. Wade wrote that most people see a huge fall-off, where the proper reading is a sharp rise, and showed a flipped version. Chan said she preferred to show deaths as a negative, inspired by an Iraq death-toll graphic with an inverted axis and blood-red drip lines. Kaiser Fung, quoted by Live Science, argued for a high bar against running counter to convention; Live Science found no evidence of intent to mislead.

#### Design standards it sets
1. **Up means more.** An inversion that works in an art piece fails in a news or analysis chart without overwhelming cues.

#### Checks a skill could enforce
- A value axis is never inverted, except a rank axis where 1 is best and goes at the top; any other inversion is a failure.

#### Numbers worth keeping
- Deaths were 521 in 2005, 740 in 2006 and 825 in 2007.

### F2. Georgia Department of Public Health (2020): a COVID chart with dates out of order [read through report]

- **Citation:** Georgia Department of Public Health, 10 May 2020, as reported by [Route Fifty](https://www.route-fifty.com/management/2020/05/officials-apologize-retool-coronavirus-graph-after-backlash/165478/).
- **Why credible:** The publisher apologised and reissued the chart.
- **What was read:** The Route Fifty report.
- **What happened:** A bar chart of new cases in the five worst-hit counties sorted the counties by cases within each date and put the dates out of order (28 April before 27 April; 7 May, 26 April and 3 May side by side), so cases seemed to decline steadily. The governor's spokeswoman said it was meant to show descending values and apologised; the department blamed an error in sorting dates. Within days the chart was redrawn in date order with each county in a fixed position, and recent days were later shaded as preliminary because counts lag.

#### Design standards it sets
1. **Time runs left to right in order; never sort a time axis by value.**
2. **Keep each series in the same position and colour across groups.**
3. **Mark incomplete recent data.**

#### Checks a skill could enforce
- The time axis is monotonic and evenly spaced in time.
- Series order and colours are identical across groups and panels.
- Periods still subject to reporting lag are shaded or flagged.

#### Numbers worth keeping
- Counts lag by about two weeks.

### F3. Fox Business (2012): top tax rate bars [read through critiques]

- **Citation:** Fox Business, 2012, redrawn by [Media Matters](https://www.mediamatters.org/fox-business/dishonest-fox-chart-bush-tax-cut-edition) and analysed by Cole Nussbaumer Knaflic, [Storytelling with Data, September 2012](https://www.storytellingwithdata.com/blog/2012/09/bar-charts-must-have-zero-baseline).
- **Why credible:** The standard teaching example of truncated bars, with the distortion computed.
- **What was read:** Both pages (the Media Matters page showed no date; the date is the SWD post's).
- **What happened:** Two bars compared the current 35% top rate with 39.6% if the Bush tax cuts expired, on an axis starting at 34%. The drawn heights (1 against 5.6) show a 460% increase where the real increase is 13%. The axis was also unlabelled and on the right, the last place the eye reaches.

#### Design standards it sets
1. **Bar length must be proportional to value.** If a natural baseline matters, draw full bars and add the baseline as a labelled line.
2. Line charts may use a non-zero baseline if the reader is told (Knaflic).

#### Checks a skill could enforce
- Bar, column and area charts include zero in the value axis.
- **Lie factor:** the ratio of drawn change to data change is close to 1. Here it is about 35 (460% against 13%; my arithmetic).
- Value axes are labelled.

#### Numbers worth keeping
- A 13% real increase drawn as 460%.

### F4. Dual axes that invent a crossing or a link (two cases) [full pages]

- **Citation:** The Planned Parenthood chart from Americans United for Life, shown by Rep. Jason Chaffetz at a hearing on 29 Sep 2015, as fact-checked by [PolitiFact (Linda Qiu, 1 Oct 2015)](https://www.politifact.com/factchecks/2015/oct/01/jason-chaffetz/chart-shown-planned-parenthood-hearing-misleading/); and [Tyler Vigen's Spurious Correlations](https://www.tylervigen.com/spurious-correlations).
- **Why credible:** A fact-check that published a redrawn chart, and a site built to demonstrate the trap.
- **What was read:** Both pages.
- **What happened:** The hearing chart drew cancer screenings and prevention services (millions) and abortions (hundreds of thousands) on separate unlabelled scales as two lines that crossed, with large arrowheads. On one scale, abortions were roughly flat and screenings and prevention were still about three times as many in 2013; experts tied the decline in screenings mainly to changed Pap smear guidelines. PolitiFact rated it Pants on Fire. Vigen's site plots unrelated yearly series on two y-axes so they track closely (for example, searches for "batman" against security guards in Oklahoma, 2004–2022); Datawrapper redrew one such pair as an index (R8), and the ONS showed the same trap with real employment data (R12).

#### Design standards it sets
1. **Series in the same unit share one axis.** For different units, index them, use panels, or label both axes clearly and say why.
2. **Two trending series often track each other,** so a dual axis must not imply a link.

#### Checks a skill could enforce
- A twin y-axis is flagged; it passes only with different units on each axis, both labelled, and no claim resting on a crossing.
- A claimed link between two trending series is tested on changes or detrended values before it is drawn (my inference).

#### Numbers worth keeping
- On one scale, screenings and prevention were about three times abortions in 2013.

### F5. Log scales in COVID charts (2020): a debate rather than a single failure [full pages]

- **Citation:** For: the FT's log chart and scale switch ([Eye](https://www.eyemagazine.com/feature/article/the-pandemic-that-launched-a-thousand-visualisations)) and Datawrapper's guides ([2018](https://www.datawrapper.de/blog/weeklychart-logscale), [2020](https://www.datawrapper.de/blog/weekly-chart-coronavirus-growth)). Against: Romano, Sotis, Dominioni & Guidi, [LSE COVID-19 blog, 19 May 2020](https://blogs.lse.ac.uk/covid19/2020/05/19/the-public-doesnt-understand-logarithmic-graphs-often-used-to-portray-covid-19/).
- **Why credible:** A controlled experiment on 2,000 US residents set against practitioners' reasoned use.
- **What was read:** All pages (the LSE blog at the first URL tried returned 404; the correct URL was read).
- **What happened:** The FT used a log axis because it shows rates of change and later let readers switch scales; Datawrapper explained that equal distances on a log axis mean equal per cent change and added doubling-time guides. The LSE experiment found that far fewer people answered a basic question correctly from a log chart than from a linear one; those shown the log chart reported less worry and different policy preferences, and the authors called for linear scales in media and government charts.

#### Design standards it sets
1. **Match the scale to the question and the audience, and say which scale is in use.** Use log for growth-rate questions with readers who can read it, label it as log, annotate a multiplier or doubling lines, and offer a linear view for general audiences.

#### Checks a skill could enforce
- A log axis is named in the axis title or subtitle and carries a reading aid.
- For a general audience, a linear or indexed alternative accompanies any log chart.

#### Numbers worth keeping
- **40.66% of the log-scale group answered a basic question correctly, against 83.79% of the linear group** (2,000 US residents).

### F6. The Irish Times (2024): Olympic medal ranks [read through redesign]

- **Citation:** The Irish Times, August 2024, as redesigned by [Datawrapper](https://www.datawrapper.de/blog/irish-times-chart-redesigned-olympics) (R7).
- **Why credible:** Publicly criticised by a researcher on Twitter as how not to present information, and redrawn with corrected data.
- **What was read:** The Datawrapper post.
- **What happened:** The top ranks sat at the bottom, so Ireland's best result looked like a decline; the chart showed an impossible rank of 0; and the data were wrong (Ireland won no medals in 2004 and ranked 64th, not 63rd, in 2008).

#### Design standards it sets
1. **Rank 1 goes at the top.**
2. **Check that every value is possible, and verify against a second source.**

#### Checks a skill could enforce
- Rank axes run from 1 at the top.
- Domain checks: ranks are positive integers, shares lie between 0 and 100%, counts are non-negative.

#### Numbers worth keeping
- None beyond the corrections.

### F7. Muth, Datawrapper (2021): "higher budgets, more success" from top-grossing films only [full post]

- **Citation:** Lisa Charlotte Muth, [Datawrapper, 6 May 2021](https://www.datawrapper.de/blog/higher-budget-more-successful-movies).
- **Why credible:** A redrawn chart using the full population, with the finding stated.
- **What was read:** Full post.
- **What happened:** A newsletter used a scatter of the 50 top-grossing films of 2019 to argue that bigger budgets bring success; it shows only that hits had big budgets. Remade with all 92 films of 2019 with budgets over $20 million, 22 flopped. The subtitle of the remake states the finding: only very expensive films fail occasionally, and extremely expensive ones do not.

#### Design standards it sets
1. **Do not sample on the outcome:** a scatter of selected winners cannot show a cause.
2. **Plot the full population and put the finding in the title.**

#### Checks a skill could enforce
- The plotted rows are not filtered on the outcome variable (or on anything correlated with it); the inclusion rule and n are stated on the chart.

#### Numbers worth keeping
- Of 92 films of 2019 with budgets over $20 million, 22 flopped; since 2000, one in four films over $20 million lost money, while none of the 68 films over $200 million failed to gross its production budget.

### F8. McCall, Datawrapper (2019): the hurricane "cone of uncertainty" [full post]

- **Citation:** John McCall, [Datawrapper, 19 Sep 2019](https://www.datawrapper.de/blog/hurricane-cones-vs-storm-surge-and-wind-maps).
- **Why credible:** Explains the cone's construction and cites Alberto Cairo's NYT article on how widely it is misread (Part 5, entry 23, reviews the evidence on how it is misread).
- **What was read:** Full post.
- **What happened:** The National Hurricane Center's cone encloses the probable track of the storm's centre, sized so that two-thirds of the past five years' forecast errors fall inside. It does not show the storm's size, and hazards can occur outside it. Wind-speed probability and storm-surge maps answer the leave-or-stay question better.

#### Design standards it sets
1. **Say what an uncertainty shape means.**
2. **Chart the outcome people act on,** not an intermediate quantity.

#### Checks a skill could enforce
- Every band or interval carries a label stating its coverage and what it encloses (for example, a 2 in 3 chance the centre stays inside).
- For decision charts, the plotted quantity is the one the decision depends on.

#### Numbers worth keeping
- Two-thirds of the past five years' forecast errors fall inside the cone.

### F9. Burn-Murdoch, Financial Times (2024): the young men and women ideology gap [contested; thread and rebuttals]

- **Citation:** John Burn-Murdoch, FT, 26 Jan 2024 ([thread](https://threadreaderapp.com/thread/1750849189834022932.html)); challenged by [Allen Downey](https://allendowney.github.io/ProbablyOverthinkingIt/ideology_gap.html) and the [Berkeley Initiative for Young Americans (February 2024)](https://youngamericans.berkeley.edu/2024/02/are-the-ideologies-of-young-women-and-young-men-in-the-us-diverging/).
- **Why credible:** A widely shared chart by a leading data journalist, with documented replications; contested rather than settled.
- **What was read:** The thread and both rebuttals; the FT column is paywalled.
- **What happened:** Charts showed young women becoming more liberal while young men did not, in the US, UK, Germany, South Korea and elsewhere. Downey, using the General Social Survey, argues the apparent growth in the gap depends on a 2022 data point that is almost certainly wrong, and that dropping it and smoothing moderately shows no growth; he notes the figure uses Gallup data backfilled with GSS. The Berkeley replication with the Cooperative Election Study found young women more liberal than young men, but no growing gap through 2022, noted questions about sample sizes, and found odd-year estimates noisy.

#### Design standards it sets
1. **A striking trend in small subgroups needs uncertainty and a robustness check** before it carries a title.

#### Checks a skill could enforce
- Subgroup trends show intervals or n per point.
- **Endpoint sensitivity:** refit without the last point and with other smoothing; if the claim disappears, it does not go in the title.
- Spliced sources are disclosed on the chart.

#### Numbers worth keeping
- The Cooperative Election Study put the gap at about 7 points in 2022.

### F10. Wattenberg, Viégas & Johnson, Distill (2016): reading t-SNE plots as maps [full essay]

- **Citation:** M. Wattenberg, F. Viégas and I. Johnson, ["How to use t-SNE effectively"](https://distill.pub/2016/misread-tsne/), Distill, 2016.
- **Why credible:** A widely cited interactive essay that demonstrates each trap on the same data.
- **What was read:** Full essay.
- **What happened:** The essay sets out the traps: hyperparameters really matter, cluster sizes mean nothing, distances between clusters may mean nothing, random noise does not always look random, and topology can need more than one plot. It shows the same data at several perplexity values.

#### Design standards it sets
1. **Do not read geometry the method does not preserve.**

#### Checks a skill could enforce
- Embedding plots are shown at several parameter settings, and the caption says cluster sizes and gaps carry no meaning.

#### Numbers worth keeping
- None.

### What the failures add up to

**F1 to F4 and F6 break a reader convention about direction, order, length or shared scale, and a pre-publish check of these conventions would catch all five.** F7, F9 and F10 are analysis errors that the chart made persuasive, so the skill needs a data check (selection, noisy endpoints, method artefacts) alongside the visual check. F5 and F8 are failures of explanation: the scale or band was defensible, but readers were not told how to read it. **Intent is often unknowable (F1) or disputed (F2), so the skill should judge what the reader will see.** The fixes are cheap (flip an axis, sort by date, start at zero, use one axis or panels, label the band), which supports making these hard rules rather than suggestions.

---

## Synthesis

Coverage: 49 cases (25 exemplars, 14 redesigns, 10 failures), checked against their public pages on 7 and 8 December 2026. Four exemplars rest on write-ups because the originals are paywalled or block automated reading (E1, E5, E16, E24); E10's chart image was not examined, E19 was read at abstract level, and E20's chart form was not seen. Two cases are from 2026 (E14, R1) and one more (R6) is recent. Apart from the LSE experiment in F5, these cases show practice, not measured effects on readers; the effect sizes are in Parts 1 and 5.

### Moves that recur, with counts

Counted only where the source text says the move is used.

| Move | Exemplars (of 25) | Which | Redesign afters (of 14) | Which |
|---|---|---|---|---|
| **Scale or measure chosen for the question** (log, index, per cent of baseline, shares, rate per 100,000) | **8** | E1, E4, E6, E7, E8, E15, E24, E25 | **6** | R2, R3, R6, R7, R8, R9 |
| **Reference line or baseline drawn** (expected value, average, no effect, doubling time, counterfactual) | **7** | E6, E8, E9, E10, E12, E18, E24 | 1 | R11 |
| **Uncertainty drawn** (bands, intervals, ranges) | **7** | E13, E17, E18, E19, E20, E21, E22 | 3 | R11, R13, R14 |
| **Annotation of the key point, event or range** | 4 | E1, E7, E21, E22 | **7** | R1, R3, R4, R6, R10, R11, R12 |
| Raw data or the full distribution shown | 3 | E13, E14, E15 | 0 | none |
| Colour with one consistent meaning | 4 | E2, E15, E17, E23 | **6** | R1, R2, R4, R10, R13, R14 |
| Source or method stated with the chart | 4 | E2, E8, E9, E20 | 0 | none |
| One series highlighted, the rest muted | 2 | E1, E3 | 2 | R1, R11 |
| Decluttering (backgrounds, markers, grids, an unneeded encoding) | 2 | E2, E3 | 3 | R1, R5, R10 |
| Small multiples or panels | 1 | E24 | 4 | R4, R6, R12, R13 |
| Deliberate order of categories or panels | 0 | none | 4 | R2, R4, R7, R10 |
| Title states the finding | 1 | E4 | 2 | R10, R11 |
| Direct labels or text as the key instead of a legend | 0 | none | 2 | R1, R5 |

How to read the counts:
- **Exemplars were chosen by chart job, so job-specific moves are over-represented** (uncertainty appears because there is an uncertainty section). The moves that cut across jobs are choosing the scale or measure (8) and drawing a reference line (7), which appear in change over time, deviation, ranking and small multiples.
- **Titles, direct labels and ordering are under-counted among exemplars,** because most write-ups describe what a chart shows rather than how it is titled or labelled, and several originals could not be seen. In redesigns, where authors list each change, words on the chart are the most common move (7 of 14, or 8 counting R5's direct text key).

### Rule-to-example map

Each rule points at the strongest verified cases, which a skill can cite as worked examples.

| Rule | Cases |
|---|---|
| Pick the scale or measure that answers the question, and name it | E1, E4, E6, E7, E25, R9; F5 for the audience caveat |
| Draw what "normal" is and say how it was computed | E8, E9, E10, E18; R3 |
| Bars start at zero; lines may not, if the reader is told | F3 |
| Up means more, rank 1 at the top, time in order | F1, F2, F6 |
| No unlabelled dual axes; prefer an index or panels, and accept a dual axis only for truly different units | R6, R8, R12; F4 |
| Show uncertainty, and say what the band means | E17, E18, E20, E21, E22; F8; R14 |
| Show the distribution, not only the mean | E13, E14, E15 |
| Highlight one series and mute the rest | E1, E3; R1 |
| Each colour has one meaning; no rainbow for continuous values | R1, R4; E24 |
| Words on the chart carry the meaning | R1, R3, R5, R10 |
| Panels in a reading order for linked trends | R4, R6 |
| Check the data and the sample before trusting the picture | F6, F7, F9, F10 |
| Stop when the simple version tells the story | R7; E5 |

### Where the cases disagree

1. **Dual axes.** The ONS (R12), PolitiFact (F4), Spurious Correlations and Muth in 2018 (R8) treat them as traps; Muth in 2026 (R6) accepts them when the units truly differ and both levels matter, because the alternatives each lose something (shares, absolute levels, comparable peaks). Resolution: allowed only for different units, both axes labelled, no claim resting on a crossing, and the contract names what an index or panels would lose.
2. **Log scales.** The FT and Datawrapper used log well for growth rates (E1, E6, E7); the LSE experiment found 40.66% correct with a log chart against 83.79% with a linear one (F5), and Datawrapper's own remake argues log is never intuitive (E25). Resolution: log for growth-rate questions, labelled and with a reading aid; a linear or indexed alternative for general readers.
3. **Simplicity.** The warming stripes (E2) and "In defense of simple charts" (E5) argue for the plainest form; several redesigns add elements on purpose (R1, R6, R10). Resolution: the test is hierarchy (each element one meaning, one obvious place to look first), not element count; minimalism like the stripes is for one-message public charts, not analysis.
4. **Convention against expression.** The Florida chart's maker took an inverted axis from an art graphic (F1). For analysis charts, reader conventions win.
5. **Contested findings.** In F9, informed analysts disagree about whether the chart is wrong. The fix is robustness evidence on or beside the chart (intervals, n, endpoint and smoothing checks), not a design change.

### What the skill needs from this part

1. **A scale-and-measure decision in the chart contract,** because it is the most common excellent move: log for growth rates (with a reading aid), an index for relative change across units, per cent deviation or a rate for units of different size, shares when the population grows, alignment on an event when start times differ. Before a comparison is titled, test it under the alternative measures (R9).
2. **A drawn "normal"** whenever the claim says above, below, excess, gap or record: the baseline is on the chart and its method is stated beside it (E8 to E10, E12, E18).
3. **A small set of uncertainty defaults:** graded bands for forecasts (E17), an interval per estimate with a no-effect line (E18, E19), ranges drawn with points (E20, E21), every arm over time for experiments (E22); each band labelled with its coverage (F8).
4. **Raw data by default** for distributions and group comparisons (E13 to E15).
5. **A conventions screen run as code,** since all five convention failures (F1 to F4, F6) are mechanically detectable and cheap to fix: no inverted value axis, time monotonic, rank 1 at the top, zero in bar axes with a lie factor near 1, twin axes flagged, values inside their possible domain.
6. **A data screen** for the failures the picture makes persuasive: selection on the outcome (F7), endpoint and smoothing sensitivity with n per subgroup (F9), method artefacts (F10), and alternative measures (R9).
7. **Hierarchy, not "simplify":** each element has one meaning and one layer clearly leads (R1, R10, R11), plus a stopping rule (R7, E5).
8. **A worked-case library.** The rule-to-example map above can become the skill's reference of before-and-after cases; every case except E16's prediction step can be rebuilt statically. My synthesis across parts: the exemplars state their method and source beside the chart (E8, E9, E20), which is exactly what the agents in Part 8 most often left out (period or source missing on 16 of 20 charts).

### Gaps

- **Correlation and part-to-whole are thin.** The verified part-to-whole examples are redesign afters (R2, R6, R10); no major-publisher scatterplot exemplar could be read (the Economist's 2011 corruption and development scatter and Gapminder-style charts sit behind blocks or paywalls).
- **No published ECDF exemplar** from a business or technology source was found.
- **Originals from the FT, NYT, Economist, Bloomberg, WSJ and Washington Post could not be read directly;** E1, E5, E16 and E24 rest on write-ups.
- **Award winners were listed but not catalogued:** the 2024 Information is Beautiful gold winners include Reuters' piece on famine in Sudan and Moody's office-vacancies data story ([IIB 2024 winners](https://www.informationisbeautifulawards.com/news/680-announcing-the-2024-winners)), but their designs were not read; searches for Malofiej and SND winners returned nothing usable.
- The NYT's "How the Recession Reshaped the Economy, in 255 Charts" (2014): only the credits and data were confirmed ([Gizmodo](https://gizmodo.com/what-the-recession-did-to-255-different-industries-in-1586737228)); its layout could not be verified.
- **Redesign archives not read here:** the Economist's "Mistakes, we've drawn a few" (covered in Part 3, entry 3, from an archive copy), FlowingData's "One dataset, visualized 25 ways", FT Chart Doctor columns (only the FT's [sample-file repository](https://github.com/Financial-Times/chart-doctor) was reached), Junk Charts, Makeover Monday, the SWD challenge archive and the JMP measles remakes.
- **Failure candidates not verified:** the Economist's own mistakes list, Fox's 193% pie chart, FlowingData's Fox posts and the 2016 NYT election needle.

## Not read

Pages that could not be accessed (bot-blocked, paywalled, script-rendered or dead). Archive copies were not used to get around blocks.

- **The Economist, "Mistakes, we've drawn a few"** (Sarah Leo, 2019), [Medium](https://medium.economist.com/mistakes-weve-drawn-a-few-8cdd8a42d368): the fetch tool refused the domain and a plain request timed out; the FlowingData and Boing Boing write-ups returned 403. Part 3, entry 3, read it through an archive copy, so its redesigns are covered there.
- **FlowingData**, "One dataset, visualized 25 ways" (2017) and its 2012 Fox News chart post: 403.
- **Interviews with Burn-Murdoch:** Nightingale (Medium), the WEF Q&A and Significance magazine: 403.
- **Netflix Tech Blog**, "What is an A/B test?": 403 (the repo's `data-writing/moves.md` describes its figures from an earlier session; not re-verified). Airbnb's "Experiments at Airbnb" (Medium): 403; Booking.com's and Lyft's Medium posts were not tried for the same reason.
- **New York Times:** the 255 charts (2014), "You Draw It" (2015), "87,000 missing deaths" (2020), the overdose chart (2017) and the Learning Network's "What's Going On in This Graph?": 403.
- **Bloomberg**, "What's really warming the world?" (2015): 403.
- **The Economist**, "Corrosive corruption" (2011) and the excess-deaths tracker: 403 or paywall; only the GitHub README was read.
- **Wall Street Journal** vaccine graphic (graphics.wsj.com): refused by the fetch tool; described from Project Tycho and Olson.
- **FT originals** (the coronavirus tracker, the May 2022 dual-axis chart, the January 2024 gender-divide column, Chart Doctor columns): paywalled, not attempted.
- **JMP Community**, "Measles heat map remakes" (Xan Gregg): 403. **Quartz**, "The most misleading charts of 2015, fixed": 403.
- **showyourstripes.info:** loads, but the content is script-rendered; the 2018 Climate Lab Book post was used instead. **Wellcome Open Research** raincloud page: no readable text; the PMC copy was used.
- **The Pudding**, "Film Dialogue" (2017): text read, but the charts are script-rendered and not described, so it was dropped.
- **Opportunity Insights** press page on "You Draw It": 403. **tables2graphs.com:** domain expired.
- **Cochrane** "our logo" page: 404; the news item on the antenatal steroids review was used. **LSE blog** at the first URL tried: 404; the correct URL was read.
- **Reuters** Sudan famine graphic (IIB 2024 gold): only the awards listing was read.
- **Malofiej and SND** award pages: no usable search results.
- **Junk Charts** posts on the Florida chart and on redesigns: not fetched; Kaiser Fung is quoted only through Live Science.

---

# Part 7

## Automated chart design, linting, LLM chart generation, model critique and existing agent skills

Scope: what automated systems know about chart design, what can be checked by code, whether render-and-look loops help, how reliably multimodal models read and critique charts, and what existing agent chart skills contain. Papers were read in full unless marked; skill files were opened on GitHub. "Recent" means 2025 or 2026. Each check carries one of four tags:

- **[CODE]**: a program over the data, the chart spec, the matplotlib artist tree or the rendered SVG geometry. Deterministic.
- **[RENDER+LOOK]**: render to an image and have a multimodal model inspect it.
- **[HYBRID]**: code pulls facts out of the chart (ticks, bounding-box clashes, plotted values) and passes them to the look step.
- **[FRESH READER]**: a separate model or person with no access to the code or the intended message reads only the chart and answers questions about it.

---

## Recommenders: what automated design knowledge encodes

Rule systems hold two layers. Hard constraints say what a chart may express (no shape channel on a bar, no mean of an ordinal field). Weighted soft preferences rank the valid charts by effectiveness. The hard layer is ready-made code-check material; the soft ranking is a defensible default for choosing an encoding.

### 1. Mackinlay (1986): APT, automating the design of graphical presentations

- **Citation:** J. Mackinlay, "Automating the design of graphical presentations of relational information", ACM Transactions on Graphics, 1986. Read through [Draco 1, Sect. 6.1](https://idl.cs.washington.edu/files/2019-Draco-InfoVis.pdf) and [Kindlmann & Scheidegger 2014, Sect. 3](https://vis.cs.ucdavis.edu/vis2014papers/TVCG/papers/2181_20tvcg12-kindlmann-2346325.pdf).
- **Why credible:** The founding paper of automatic chart design; its expressiveness and effectiveness criteria underlie every later recommender.
- **What was read:** Not the paper itself; Draco 1's reimplementation and the AVD summary.

#### Design standards it sets
1. **Expressiveness:** a chart shows all the facts in the data and no others.
2. **Effectiveness:** the most important fields go on the most readily perceived channels, assigned in order of field importance ("importance ordering").
3. Channels are ranked by data type: for a quantitative field, position beats size, which beats colour; for an ordinal field, position beats colour, which beats size.

#### Checks a skill could enforce
- [CODE] Is the most important quantitative field on a position channel? Flag charts that put it on colour or size while x or y is free.

#### Numbers worth keeping
- Draco-APT's channel costs: a quantitative field costs 1 on x or y, 2 on size, 3 on colour; an ordinal field 1 on x or y, 2 on colour, 3 on size.

### 2. Wongsuphasawat et al. (2016): CompassQL and Voyager

- **Citation:** K. Wongsuphasawat et al., "Towards a general-purpose query language for visualization recommendation", HILDA 2016. [Paper](https://idl.cs.washington.edu/files/2016-CompassQL-HILDA.pdf).
- **Why credible:** University of Washington Interactive Data Lab; the query engine behind the Voyager recommenders.
- **What was read:** The CompassQL paper. The Voyager user studies were not read.

#### Design standards it sets
1. Recommendation runs in three phases: enumerate candidates from a partial spec, choose, rank.
2. Encodings are ranked by perceptual effectiveness from prior work; data queries can be ranked by statistics such as correlation, or deviation for anomaly search.

#### Checks a skill could enforce
- [CODE] Before committing, enumerate a few alternative encodings of the same fields and rank them by an effectiveness cost.

#### Numbers worth keeping
- CompassQL was 4,324 lines of imperative code, 1,134 of them hard constraints ([Draco 1, Sect. 6.2](https://idl.cs.washington.edu/files/2019-Draco-InfoVis.pdf)).

### 3. Moritz et al. (2018): Draco 1, formalizing visualization design knowledge as constraints

- **Citation:** D. Moritz et al., "Formalizing visualization design knowledge as constraints", IEEE InfoVis 2018. [Paper](https://idl.cs.washington.edu/files/2019-Draco-InfoVis.pdf).
- **Why credible:** Peer-reviewed at InfoVis; weights learned from large perception experiments.
- **What was read:** Full paper.

#### Design standards it sets
1. Design knowledge is written as facts plus hard and weighted soft constraints in Answer Set Programming; the best chart is the valid one with the lowest total cost of violated soft constraints (abstract, Sect. 4).
2. Weights can be hand-tuned or learned from ranked chart pairs taken from perception experiments (Sects. 5–6).

#### Checks a skill could enforce
- [CODE] Encode the chart spec as facts, reject hard-constraint violations, and compare the soft cost with one or two alternatives. This needs the clingo solver or a hand-port of a handful of rules.

#### Numbers worth keeping
- Draco-CQL has 70 hard and 110 soft constraints and reproduces CompassQL's best spec on all 17 of its test cases (Sect. 6.2).
- Draco-Learn was trained on 1,100 ranked pairs from Kim et al. (185,000 responses from 1,920 participants) plus 10 from Saket et al. (Sect. 6.3).
- The learned model ranks 93% of held-out pairs correctly; hand-tuned weights manage 65%, barely above chance. A looser harvesting threshold gives 96% (Sect. 6.3).

### 4. Yang et al. (2023): Draco 2

- **Citation:** J. Yang et al., "Draco 2: an extensible platform to model visualization design", IEEE VIS 2023 short paper. [Paper](https://arxiv.org/html/2308.14247).
- **Why credible:** Peer-reviewed short paper from the Draco authors' groups.
- **What was read:** Full paper.

#### Design standards it sets
1. Hard constraints remove ill-formed designs (a shape channel on a non-point mark) and non-expressive ones (the mean of an ordinal field); soft constraints define a weighted cost (Sect. 3).
2. A debugger lists which soft constraints each chart violates.

#### Checks a skill could enforce
- [CODE] The same well-formedness and expressiveness rules as Draco 1.
- [CODE] Report lint output in the debugger's format: the chart, then each violated preference.

#### Numbers worth keeping
- On 100 Kim & Heer chart pairs, Draco 1 and 2 agreed 86% of the time; where they differed, Draco 2 picked the chart participants found better.

### 5. Hu et al. (2019): VizML

- **Citation:** K. Hu et al., "VizML: a machine learning approach to visualization recommendation", CHI 2019. [Paper](https://arxiv.org/pdf/1808.04819).
- **Why credible:** Peer-reviewed at CHI; very large training corpus.
- **What was read:** Abstract, Sect. 1 and the feature section.

#### Design standards it sets
1. Predicts design choices (chart type, which axis a column goes on) from about a million dataset–visualization pairs from the Plotly community feed, using 841 dataset-level features.

#### Checks a skill could enforce
- Little direct use: it models what people make, not what works (the reader's inference). At most a prior for the usual chart type.

#### Numbers worth keeping
- About 70 to 95% accuracy on design-choice prediction on a 20% test split; comparable to Plotly users and crowd workers on a consensus test set.

---

## Linters and automated checks

Linters come in three kinds: spec linters (precise but blind to rendering and readability), render-aware linters (inspect the artist tree or SVG and catch truncated axes, missing legends, dual-axis rate mismatches and near-identical colours), and metamorphic tests (perturb the data, re-render, and see whether the impression survives).

### 6. McNutt & Kindlmann (2018): vislint_mpl

- **Citation:** A. McNutt and G. Kindlmann, vislint_mpl, a matplotlib linter prototype accompanying "Linting for visualization" (2018). [Repository](https://github.com/mcnuttandrew/vislint_mpl).
- **Why credible:** The first visualization linter, from the authors of the algebraic design framework; the authors themselves call it an early prototype not fit for real use.
- **What was read:** README and two rule files. The paper was not read.

#### Design standards it sets
1. Sixteen rules: require titles, no short titles, no complex titles, sentence-style titles, require axes, require a legend, no pie, a maximum number of pie pieces, a maximum number of histogram bins, no radial layouts, representation invariance, maximum colours, no indistinguishable series, require an annotation, legible text (marked as not fully working) and printable colours.

#### Checks a skill could enforce
- [CODE] Walk a live matplotlib figure and return (rule, message) failures.
- [CODE + render] Representation invariance: save, reverse the draw order of scatter points, save again and pixel-diff; this catches order-dependent overplotting with no model involved ([algebraic_rules.py](https://github.com/mcnuttandrew/vislint_mpl/blob/master/lint_rules/algebraic_rules.py)).
- [CODE] Printable colours: convert the series colours to grey and count distinct grey values; maximum colours: count unique colours across artists ([color_rules.py](https://github.com/mcnuttandrew/vislint_mpl/blob/master/lint_rules/color_rules.py)).

#### Numbers worth keeping
- 16 implemented rules; no evaluation. Installation needs tesseract OCR.

### 7. Chen et al. (2021): VizLinter

- **Citation:** Q. Chen et al., "VizLinter: a linter and fixer framework for data visualization", IEEE VIS 2021 / TVCG 2022. [Paper](https://arxiv.org/html/2108.10299).
- **Why credible:** Peer-reviewed; rules refined from Draco; user-tested.
- **What was read:** Full paper.

#### Design standards it sets
1. 41 rules in four classes: field–channel incompatibility (wrong type, channel or aggregation), conflicts across channels (a channel used twice, one column on both axes), channel–mark incompatibility (size on non-point marks) and typos (Sect. 2.1).
2. Readability and aesthetics are deliberately out of scope: missing titles and annotations, colour misuse, dual axes, legends.
3. A fixer chooses repairs by linear programming over transition costs.

#### Checks a skill could enforce
- [CODE] Run the 41 rules on a Vega-Lite spec with the `vega-lite-linter` package (needs clingo). One rule caps categorical colours at 20.

#### Numbers worth keeping
- 20 participants needed 97.7 s on average to find and fix a chart's errors; 77% were corrected overall (I1 75.2%, I2 70.8%, I3 82.5%, I4 90%) (Sect. 5.2.1).
- Only 4 of 20 participants fixed a too-many-colours violation.

### 8. Hopkins, Correll & Satyanarayan (2020): VisuaLint

- **Citation:** A. K. Hopkins, M. Correll, A. Satyanarayan, "VisuaLint: sketchy in situ annotations of chart construction errors", EuroVis 2020. [Paper](https://vis.csail.mit.edu/pubs/visualint.pdf).
- **Why credible:** Peer-reviewed at EuroVis; MIT Visualization Group; crowdsourced evaluation.
- **What was read:** Full paper.

#### Design standards it sets
1. Flag construction errors in place, by sketchily re-rendering the faulty element like a spell-checker squiggle.
2. Error types: size encoding of negative values, dual axes with different scale rates, perceptually ineffective colours, missing legends, and truncated bar axes (Fig. 4, Sect. 3).

#### Checks a skill could enforce
- [CODE] Flag colour pairs whose CIELAB difference is below about ΔE 2.0, the just-noticeable difference.
- [CODE] Find both y-axes, extract their tick labels and compare their rates of change.
- [CODE] Read truncated axes and missing legends from the SVG, and negative values in a size-encoded field from the spec.

#### Numbers worth keeping
- With 62 crowd participants, lay readers found only 11.15% of errors before any help (95% CI 0.09 to 0.13). Text lints roughly doubled that; VisuaLint alone improved it about 1.5 times (Sects. 4–5). An untrained human reader misses most construction errors.

### 9. Kindlmann & Scheidegger (2014): algebraic visualization design

- **Citation:** G. Kindlmann and C. Scheidegger, "An algebraic process for visualization design", IEEE TVCG 2014. [Paper](https://vis.cs.ucdavis.edu/vis2014papers/TVCG/papers/2181_20tvcg12-kindlmann-2346325.pdf).
- **Why credible:** Peer-reviewed at IEEE VIS; widely cited framework behind later linters.
- **What was read:** Sects. 2–3 and Table 1.

#### Design standards it sets
1. **Representation invariance:** changing only how the data is stored must not change the chart; a violation is a "hallucinator".
2. **Unambiguous depiction:** changing the data must change the chart; invisible data changes are "confusers".
3. **Visual–data correspondence:** important data changes should produce noticeable, analogous visual changes. Failing that is a "jumbler"; an obvious visual change from an unimportant data change is a "misleader".

#### Checks a skill could enforce
- [CODE + render] Each principle is a metamorphic test: transform the data, re-render, measure the visual change. Shuffle rows or reorder unordered categories and expect no change; perturb a value meaningfully and expect a visible change.

#### Numbers worth keeping
- None; it is a conceptual framework.

### 10. McNutt, Kindlmann & Correll (2020): surfacing visualization mirages

- **Citation:** A. McNutt, G. Kindlmann, M. Correll, "Surfacing visualization mirages", CHI 2020. [Paper](https://arxiv.org/html/2001.02316).
- **Why credible:** Peer-reviewed at CHI; simulation-backed.
- **What was read:** Full paper.

#### Design standards it sets
1. A mirage is an error anywhere in the analysis pipeline that leads to an untrue or unwarranted conclusion from a chart (Sects. 2–3).
2. Test the data–chart relationship metamorphically (Sect. 5).

#### Checks a skill could enforce
- [CODE] Shuffle: permute row order, re-render, pixel-diff; catches overplotting that depends on draw order.
- [CODE] Bootstrap: resample rows within each bar and check the bar order holds in most runs.
- [CODE] Contract records: subsample every bar to the smallest bar's count and check the order holds.
- [CODE] Randomize: permute value–category assignments; if the chart barely changes, the visible pattern is not robust.

#### Numbers worth keeping
- The simulation used two Gaussian groups (n = 50, mean 50, SD 10) drawn as bars of means, varied to see which test catches which error (Sect. 5.3). The authors report that the tests flagged mirages across chart types.

### 11. Tonglet et al. (2025): Misviz, the rule-based linter

- **Citation:** J. Tonglet et al., the Misviz and Misviz-synth benchmarks of misleading charts, arXiv 2508.21675, August 2025 (full title not recorded in the notes). [Paper](https://arxiv.org/html/2508.21675).
- **Why credible:** Recent preprint (not yet peer-reviewed) with a large labelled real-world set and a synthetic set built from real tables.
- **What was read:** Full paper.

#### Design standards it sets
1. Twelve misleader types; six can be checked from axis metadata: truncated axis, inverted axis, dual axis, inconsistent tick intervals, inconsistent bin sizes and inappropriate item order (Sect. 5.1).
2. Misleaders that need interpretation or context, such as misrepresentation or an inappropriate axis range, are beyond a rule linter.

#### Checks a skill could enforce
- [CODE] The six axis-metadata rules. An agent that writes its own plotting code always has true metadata.

#### Numbers worth keeping
- Misviz has 2,604 real charts; Misviz-synth has 57,665 matplotlib charts (Sect. 1).
- With true metadata the linter reaches precision 99.7, recall 52.2, F1 69.4 and exact match 51.4 on synthetic charts. With metadata extracted by a fine-tuned DePlot, synthetic results hold (precision 98.7, F1 67.9); on real charts they collapse to precision 63.1, recall 20.4, F1 36.1 (Table 2, Sect. 5.4).
- The authors' conclusion: rule linters suit settings where metadata is available, such as designers catching unintended misleaders.

### 12. arXiv 2602.20137 (2026): LLMs as rule validators over Vega-Lite specs

- **Citation:** arXiv 2602.20137, February 2026; authors and title not recorded in the notes. [Paper](https://arxiv.org/html/2602.20137).
- **Why credible:** Recent preprint; labels come from Draco's solver, so ground truth is exact.
- **What was read:** Full paper.

#### Design standards it sets
1. Tests whether an LLM can find Draco-defined problems from a Vega-Lite spec plus up to 50 data rows, on 2,000 balanced synthetic specs (Sect. 3).

#### Checks a skill could enforce
- [CODE] Where a rule can be stated formally, run it as code rather than asking a model.

#### Numbers worth keeping
- Global mean F1: GPT-OSS-20B 0.68, Gemma3-27B 0.23, Gemma3-4B 0.14, Llama3.1-8B 0.12, Llama3.2-3B 0.07 (Table 1).
- Plain-language rule text raised Gemma3-4B from 0.058 to 0.145 F1. Only open models up to 27B were tested.

### 13. arXiv 2602.20291 (2026): de-rendering and repairing charts with vision-language models

- **Citation:** arXiv 2602.20291, February 2026; authors and title not recorded in the notes. [Paper](https://arxiv.org/html/2602.20291).
- **Why credible:** Recent preprint; a pipeline demonstration without an accuracy evaluation.
- **What was read:** Sects. 3–4.

#### Design standards it sets
1. De-render a chart image to Python with ChartCoder, have an LLM list design issues one per line, let the user pick fixes, re-render and re-analyse (Sect. 3).

#### Checks a skill could enforce
- [RENDER+LOOK, then code] When the agent already has the code, critique the code that produced the chart as well as the pixels.

#### Numbers worth keeping
- Clusters recommendations for 1,000 Chart2Code images; reports no accuracy figure.

---

## LLM and agent chart generation: failure modes and render-and-look loops

Failure modes repeat across benchmarks: crashing or blank code, wrong data or aggregation, wrong chart type or channel mapping (worse with a third channel, as in stacked or grouped charts), missing or wrong legends, sorting errors, and readability defects (overflowing or overlapping text, decimal ticks for integer counts, inverted axes, typos). Render-and-look loops add a few points to about a dozen for strong models and cost weak ones points. Nearly every gain is scored by a GPT-4V or GPT-4o judge against a reference chart, so it measures fidelity to a target, not design quality.

### 14. Luo et al. (2021) and successors: nvBench and nvBench 2.0

- **Citation:** nvBench (Luo et al. 2021), read through [VisEval, Sect. 3.1](https://arxiv.org/html/2407.00981); nvBench 2.0, arXiv 2025, [abstract](https://arxiv.org/html/2503.12880).
- **Why credible:** The standard text-to-visualization benchmark family; nvBench 2.0 adds controlled ambiguity.
- **What was read:** VisEval's account of nvBench; the nvBench 2.0 abstract. Model results were not read.

#### Design standards it sets
1. One request can have several valid charts; nvBench 2.0 injects ambiguity so each valid answer can be traced through step-wise reasoning.

#### Checks a skill could enforce
- [CODE] When a request is ambiguous, record the interpretation chosen (fields, aggregation, chart type) before plotting, so a checker can verify against it.

#### Numbers worth keeping
- nvBench: 7,247 visualizations and 25,750 request–chart pairs from 153 databases; VisEval found some queries ambiguous or duplicated and some ground truth wrong.
- nvBench 2.0: 7,878 ambiguous queries and 24,076 valid visualizations from 780 tables.

### 15. Chen et al. (2024): VisEval, the key source for what code should check

- **Citation:** Chen et al., "VisEval: a benchmark for data visualization in the era of large language models", IEEE VIS 2024 / TVCG 2025. [Paper](https://arxiv.org/html/2407.00981).
- **Why credible:** Peer-reviewed; its evaluators were validated against three experts on 100 charts.
- **What was read:** Full paper.

#### Design standards it sets
1. A chart is checked in three layers: **validity** (the code runs and renders), **legality** (chart type, data and sort order match the intent) and **readability** (Sects. 3.2.1–3.2.3).
2. Overflow and overlap are measured, not judged: element boxes from the SVG in a simulated browser, because GPT-4V missed partly clipped words and inferred whole words from fragments.
3. A model judging readability gets code-extracted ticks in its prompt and is told to ignore data and order, which code already checked; otherwise it distrusts correct sorting.

#### Checks a skill could enforce
- [CODE] Execute and confirm a figure was produced.
- [CODE] Parse the SVG (matplotlib element ids) to confirm the plotted values, order and chart type match the intended spec.
- [CODE] Layout: canvas and element boxes for overflow and overlap.
- [HYBRID] Feed extracted tick values to any look step.

#### Numbers worth keeping
- 2,524 queries over 146 databases (Sect. 3.1).
- Layout check accuracy 100%; scale-and-ticks check 99%, or 92% without the extracted ticks (Sect. 3.3, Table 1).
- Readability score against the mean expert: Spearman 0.843, above the 0.782 average between expert pairs. Without the scale-and-ticks check 0.732; without the layout check 0.675; without both 0.507.
- Matplotlib results (invalid, illegal, pass, readability, quality): GPT-4 3.29%, 21.44%, 75.27%, 3.80, 2.89; GPT-3.5 8.79%, 29.42%, 61.79%, 3.52, 2.21; Gemini-Pro 14.35%, 34.06%, 51.59%, 3.95, 2.06; CodeLlama-7B 42.95%, 28.88%, 28.17%, 3.87, 1.11 (Table 2). With seaborn, GPT-4's invalid rate rose to 25.41%.
- Charts needing three channels scored lower than their two-channel versions (Sect. 4.2).
- Typical errors: non-existent APIs, missing imports, invented columns, double-counted duplicate rows, overlapped bars, wrong mappings and legends, wrong sort keys, decimal years, inverted y-axes, overflowing axis titles, typos (Sect. 4.2.1).
- Earlier systems with GPT-3.5 on single-table queries: CoML4VIS 67.55% pass, LIDA 67.77%, Chat2VIS 69.93% (Table 3).

### 16. Dibia (2023): LIDA

- **Citation:** Dibia, "LIDA: a tool for automatic generation of grammar-agnostic visualizations and infographics using large language models", ACL 2023 demo. [Paper](https://arxiv.org/pdf/2303.02927).
- **Why credible:** Peer-reviewed demo paper from Microsoft Research; widely used open-source tool.
- **What was read:** Sects. 3–4 and results.

#### Design standards it sets
1. Four stages: summarise the data, explore goals, generate the chart in any grammar, and produce infographics; a self-evaluation module scores the generated code.

#### Checks a skill could enforce
- None worth copying: its scorer rates the code on six dimensions from 1 to 10 and never looks at the render. VisEval reports that code-only LLM scoring had limited success.

#### Numbers worth keeping
- 3.5% of generated charts failed to run with one try per step; the author notes repeated self-repair could push this toward zero.

### 17. Yang et al. (2024): MatPlotAgent and MatPlotBench

- **Citation:** Yang et al., "MatPlotAgent: method and evaluation for LLM-based agentic scientific data visualization", ACL Findings 2024. [Paper](https://arxiv.org/html/2402.11453).
- **Why credible:** Peer-reviewed; the judge was validated against human scores.
- **What was read:** Full paper.

#### Design standards it sets
1. A visual agent looks at the draft (not the reference) and suggests fixes, guided to check that the figure matches the data and to improve colours and labels (Sect. 4.3).

#### Checks a skill could enforce
- [RENDER+LOOK] One look-and-revise pass after the first render; in one case it fixed jumbled text (Sect. 5.4).

#### Numbers worth keeping
- 100 human-verified cases scored 0 to 100 by GPT-4V against a ground-truth figure; the judge correlates with humans at r = 0.876 and 0.836 (Sect. 3.2).
- Direct, full agent, and full agent without visual feedback: GPT-4 48.86, 61.16, 53.44 (visual feedback worth 7.72); GPT-3.5 38.03, 47.51, 41.57 (worth 5.94) (Table 4).
- Zero-shot chain of thought lowered GPT-4 to 45.42 (Sect. 5.2).

### 18. Goswami et al. (2025): PlotGen

- **Citation:** Goswami et al., PlotGen, a multi-agent scientific visualization system with multimodal feedback, arXiv 2025. [Paper](https://arxiv.org/html/2502.00988).
- **Why credible:** Preprint, not peer-reviewed; its abstract and conclusion disagree on the size of the gain.
- **What was read:** Sects. 3 and 5, Table 1.

#### Design standards it sets
1. Three feedback agents in sequence, each looping until satisfied or out of tries: **numeric** (de-render the plot and compare with the data), **lexical** (titles, ticks, axis names, legend text) and **visual** (colours, layout, aesthetics) (Sect. 3).

#### Checks a skill could enforce
- [CODE, replacing RENDER+LOOK] In an agent that owns the code, the numeric and lexical checks can compare the drawn artists' data and text with the source directly (the reader's inference).

#### Numbers worth keeping
- MatPlotBench, LLM-judged: GPT-4 direct 48.86, MatPlotAgent 61.16, PlotGen 65.67; GPT-3.5 38.03, 47.51, 53.25 (Table 1).
- Removing the visual agent costs 10 to 15%; removing the lexical agent 5 to 7% (Sect. 5).
- In a 5-person check of 200 requests, 40.5% of outputs were completely accurate and 10.6% completely inaccurate.

### 19. Shi et al. (2025): ChartMimic

- **Citation:** Shi et al., ChartMimic, a chart-to-code benchmark, ICLR 2025. [Paper](https://arxiv.org/html/2406.09961).
- **Why credible:** Peer-reviewed at ICLR; 4,800 human-curated cases; metrics validated against 3 raters on 1,200 charts.
- **What was read:** Sects. 1–4, Tables 5–6.

#### Design standards it sets
1. Score charts on what the plotting calls actually drew (text, layout, chart type, colour), logged during execution; CLIP similarity was rejected because it could not tell chart types apart (Sect. 2.4).

#### Checks a skill could enforce
- [CODE] Log the drawn text, chart type, colours and layout during execution and compare them with the intent.

#### Numbers worth keeping
- The code-logged metric correlates with humans at r = 0.768, a GPT-4o score at 0.704 (Sect. 4.3, Table 6).
- Feeding the render back for revision: GPT-4o 81.2 to 84.8 (text 81.5 to 86.6, layout 89.8 to 93.7, type 77.3 to 81.1, colour 67.2 to 68.2); InternVL2-76B 58.5 to 61.1; InternVL2-8B 36.6 to 31.1 and InternVL2-2B 23.5 to 16.9, both worse (Table 5).
- Hint-enhanced and scaffold prompts lowered scores.
- GPT-4o's errors were mostly data-dimension mismatches, missing or extra text, violin–box confusion and near-miss colours (Sect. 4.4).

### 20. Wu et al. (2024): Plot2Code

- **Citation:** Wu et al., Plot2Code benchmark, 2024. [Abstract](https://arxiv.org/html/2405.07990).
- **Why credible:** Benchmark preprint on 132 matplotlib gallery plots.
- **What was read:** Abstract and introduction.

#### Design standards it sets
1. None beyond its metrics: code pass rate, text-match ratio and a GPT-4V overall rating.

#### Checks a skill could enforce
- [CODE] Text-match ratio: compare the text drawn with the text intended.

#### Numbers worth keeping
- Most of 14 multimodal models struggled with text-dense plots and leaned on the text instruction.

### 21. METAL (2025): multi-agent chart generation with test-time scaling

- **Citation:** METAL, arXiv February 2025. [Paper](https://arxiv.org/html/2502.17651).
- **Why credible:** Preprint with ablations on ChartMimic.
- **What was read:** Sects. 3–4, Table 1, Fig. 3.

#### Design standards it sets
1. Four agents in a loop: generation, visual critique, code critique and revision (Sect. 3). Visual and code critiques stay separate.

#### Checks a skill could enforce
- [RENDER+LOOK] and [CODE review] as separate passes, not one merged critique.

#### Numbers worth keeping
- ChartMimic average F1 with GPT-4o: direct 81.26, best of 5 82.32, hint-enhanced 81.12, METAL 86.46; LLaMA-3.2-11B direct 40.45, METAL 51.78 (Table 1).
- Visual critique only 84.31; code critique only 82.96; a merged single critic scored lowest; separate critics beat it by 5.6% (Sect. 4.3).
- Performance rises roughly linearly with the log of the compute budget (Fig. 3).

### 22. CoDA (2025): collaborative data-visualization agents

- **Citation:** CoDA, arXiv October 2025. [Paper](https://arxiv.org/html/2510.03194).
- **Why credible:** Recent preprint with ablations and cost reporting; base model gemini-2.5-pro.
- **What was read:** Sects. 3–5, Tables 2 and 5.

#### Design standards it sets
1. A pipeline with a query analyser that keeps a global TODO list, a data processor, a visual-mapping agent, example search, code generation and a looping visual evaluator (Sect. 3).

#### Checks a skill could enforce
- Cap the look-and-revise loop at about three rounds.

#### Numbers worth keeping
- MatPlotBench execution pass, visualization success and overall score: CoDA 99.0, 79.8, 79.5; MatPlotAgent 97.0, 56.7, 55.0; CoML4VIS 76.0, 69.7, 53.0; VisPath 75.0, 37.3, 38.0 (Table 2).
- Overall score 75.6 at one round, 79.5 at three, 80.1 at five (Sect. 5.1).
- Removing the TODO list costs 4.4 points; removing example search 3.5.
- Cost per query: about 32,000 input tokens, 18,000 output tokens and 14.8 model calls (Table 5).

### 23. VisCoder and PandasPlotBench self-debug (2025)

- **Citation:** VisCoder, arXiv June 2025. [Paper](https://arxiv.org/html/2506.03930).
- **Why credible:** Recent preprint; reports per-library results and error breakdowns.
- **What was read:** Sects. 3 and 5, Tables 1–2.

#### Design standards it sets
1. Success must mean a chart with marks, not just code that runs: the older incorrect-code rate counted blank or axes-only plots as successes (Sect. 3).

#### Checks a skill could enforce
- [CODE] Assert that execution produced non-empty marks.
- [CODE] A runtime-error repair loop of at most 3 rounds.

#### Numbers worth keeping
- GPT-4o before and after error-only self-debug (execution pass, visual score, task score): matplotlib 94.9 to 99.4, 75 to 77, 90 to 93; seaborn 83.4 to 92.6, 65 to 69, 78 to 84; Plotly 77.7 to 97.7, 55 to 68, 68 to 84 (Table 1).
- Shallow errors get fixed and semantic ones persist: for VisCoder-7B, seaborn attribute errors fell from 15 to 2, Plotly value errors from 29 to 23, key errors not at all; the model did not re-inspect the data while debugging (Sect. 5.2).

### 24. Liu et al. (2024): AVA, autonomous visualization agents

- **Citation:** Liu et al., AVA, EuroVis 2024. [Paper](https://arxiv.org/html/2312.04494).
- **Why credible:** Peer-reviewed at EuroVis; the authors say their exploration is not rigorous.
- **What was read:** Sects. 4–6, Tables 1–2.

#### Design standards it sets
1. A model with visual perception, planning and memory tunes visualization parameters in a closed loop (transfer functions, scatterplot opacity, dimension-reduction settings).

#### Checks a skill could enforce
- [RENDER+LOOK] Feasible for gross properties (are clusters visible?), not for counting.

#### Numbers worth keeping
- GPT-4V on scatterplots and parallel coordinates: cluster present 100% and 100%; cluster count 60% and 20%; outlier present 100% and 90%; outlier count 60% and 80%; correlation 100% and 20%. On graphs: node count 50%, neighbours 10%.

### 25. VIS-Shepherd (2025): a critic for LLM-generated charts

- **Citation:** VIS-Shepherd, arXiv June 2025. [Paper](https://arxiv.org/html/2506.13326).
- **Why credible:** Preprint with an expert-derived defect taxonomy and 2,700 expert critiques.
- **What was read:** Sects. 3 and 6; quantitative results appear only in a figure that could not be read as text.

#### Design standards it sets
1. Defect categories from three experts' analysis of 200 samples: instruction compliance; visual clarity (incomplete, undersized, overlapping or overcrowded elements); semantic readability (unclear meaning, such as no size legend or legend title); and no defect, with preference suggestions only (Table 1).

#### Checks a skill could enforce
- [RENDER+LOOK] Ask the critic to check each category explicitly and to say where each defect is, not only its type.

#### Numbers worth keeping
- A fine-tuned 7B critic lands between Llama-4-Maverick and GPT-4o and beats Qwen-2.5-VL-72B (Sect. 6.1).
- In a worked example GPT-4o missed a truncated colour legend and offered minor suggestions instead; longer critiques were not more accurate (Sect. 6.2).

### 26. Wang et al. (2024–2025): Data Formulator 2

- **Citation:** Wang et al., Data Formulator 2. [Paper](https://arxiv.org/html/2408.16119).
- **Why credible:** Microsoft Research system with a user study.
- **What was read:** Abstract and introduction.

#### Design standards it sets
1. Charts are built incrementally (AI transforms the data, charts are Vega-Lite), so each step can be checked against the previous one.

#### Checks a skill could enforce
- Check each derived table before charting it.

#### Numbers worth keeping
- An 8-participant user study.

### 27. Tian et al. (2024): ChartGPT

- **Citation:** Tian et al., ChartGPT, IEEE TVCG 2024. [Abstract](https://arxiv.org/html/2311.01920).
- **Why credible:** Peer-reviewed journal paper.
- **What was read:** Abstract only.

#### Design standards it sets
1. Turns abstract, under-specified chart requests into charts through step-wise reasoning.

#### Checks a skill could enforce
- None read.

#### Numbers worth keeping
- None read.

---

## How reliably multimodal models read and critique charts

Reading has improved fast: in 2024 GPT-4V sat near the 16th percentile of humans on the 53-item VLAT; by 2026 frontier models score 80 to 94% on a modified VLAT and beat published human rates on most items. Critique has not kept pace. Models over-report problems on clean charts, miss overflow, truncated legends and inverted colour ramps, miscount ticks and marks, mis-measure bars and slices, inflate quality scores, and diverge from perception experiments on summary tasks. They are reliable readers of standard, labelled charts and unreliable open-ended judges.

### 28. Bendeck & Stasko (2024): GPT-4V on VLAT, chart questions, deceptive designs and titles

- **Citation:** Bendeck and Stasko, IEEE VIS 2024 (TVCG). [Paper](https://faculty.cc.gatech.edu/~john.stasko/papers/vis24-llm.pdf).
- **Why credible:** Peer-reviewed at VIS; Georgia Tech visualization group; tests deceptive designs directly.
- **What was read:** Sects. 3–7.

#### Design standards it sets
1. A model's reading is only as good as the chart's labels: value retrieval from unlabelled marks is weak, and lookup without the data is near useless.

#### Checks a skill could enforce
- [FRESH READER] Where values matter, add data labels or a table, so the reader check measures the chart's message rather than the model's eyesight.
- [HYBRID] Never rely on a look step alone for colour-encoded comparisons; check the palette and legend mapping in code.

#### Numbers worth keeping
- VLAT 19.67 with the guessing penalty against a human mean of 28.82 (SD 8.16), about the 16th percentile (Sect. 4.2).
- Of 9 skipped answers, 6 were value retrievals and 8 were on multi-colour charts (stacked bars, stacked area, pie).
- Chart questions needing lookup: 13% correct without the data, nearly perfect with it (Sect. 5).
- Deceptive designs (Sect. 6): aspect-ratio distortion neither affected nor was flagged; a truncated axis was flagged when asked, yet still swayed conclusions even with data labels; area-as-quantity was flagged on both the deceptive and the control chart; an inverted colour ramp went undetected, and side by side the model claimed the two maps were coloured the same.

### 29. Li et al. (2024): visualization literacy of multimodal LLMs

- **Citation:** Li et al., arXiv 2407.10996, 2024. [Paper](https://arxiv.org/html/2407.10996).
- **Why credible:** Preprint comparing three frontier models of 2024 on VLAT and mini-VLAT.
- **What was read:** Sects. 3–5.

#### Design standards it sets
1. Models and humans fail at different tasks, so a model reader is not a stand-in for every human task.

#### Checks a skill could enforce
- [HYBRID] Supply legend mappings and values in code for multi-colour charts.

#### Numbers worth keeping
- GPT-4o, Gemini Pro and Claude 3 Opus beat humans at correlations, clusters and hierarchy, and lost by wide margins at characterising distributions, retrieving values and finding extremes (Sect. 5).
- On a 100% stacked bar of medals, GPT-4o read a brownish-gold segment as gold when gold was drawn in orange; recolouring helped but did not cure it over 10 runs (Sect. 5.2.1).

### 30. Hong et al. (2025): do LLMs have visualization literacy?

- **Citation:** Hong et al., IEEE VIS 2025, arXiv 2501.16277. [Paper](https://arxiv.org/html/2501.16277).
- **Why credible:** Peer-reviewed; tests with and without the chart present.
- **What was read:** Abstract, pilot and results appendix.

#### Design standards it sets
1. Models lean on prior knowledge rather than the chart, so a reader test must use charts whose answers prior knowledge cannot supply.

#### Checks a skill could enforce
- [FRESH READER] Ask questions whose answers come only from the chart's data.

#### Numbers worth keeping
- Both models fell below the general public; pooled accuracy 32.49% (4,587 of 14,119 responses).
- Removing real-world context raised accuracy from 30.90% to 41.96%.
- On simple bar charts without value labels, the models could not extract precise values in any of five attempts, with or without gridlines.

### 31. Pandey & Ottley (2025): VLAT and CALVI benchmark of multimodal models

- **Citation:** Pandey and Ottley, EuroVis 2025, arXiv 2503.16632. [Abstract](https://arxiv.org/html/2503.16632).
- **Why credible:** Peer-reviewed; uses the CALVI test of misleading charts.
- **What was read:** Abstract only.

#### Design standards it sets
1. Misleading-chart literacy lags general literacy in models.

#### Checks a skill could enforce
- Do not rely on a model to spot misleading construction; check it in code.

#### Numbers worth keeping
- Best VLAT score 67.9% (Claude); best CALVI score only 30.0%. Line charts 76 to 96%, hierarchy 80 to 100%, bubble charts 18.6 to 61.4%, anomaly detection 25 to 30%.

### 32. Seto, Nguyen, Hong & Maciejewski (2026): LLMs have visualization literacy, now what?

- **Citation:** Seto et al., arXiv 2606.15136, June 2026. [Paper](https://arxiv.org/html/2606.15136).
- **Why credible:** The most recent study, testing Claude Opus 4.5, GPT-5.2 Pro and Gemini 3 Flash on VLAT and on 2,855 misleading plus 285 corrected charts.
- **What was read:** Sects. 3–5.

#### Design standards it sets
1. A frontier model can now read standard charts at or above human level, so it is a credible proxy reader for what a chart says.
2. An unprompted "is this misleading?" question is not trustworthy: models flag misleaders on corrected charts. The authors suggest cross-checking the chart against the raw data instead (Sect. 5).

#### Checks a skill could enforce
- [FRESH READER] Ask for the message and key values, then compare them with the data in code; never ask the reader whether the chart misleads.
- Use plain prompts: few-shot and chain-of-thought prompting often hurt.

#### Numbers worth keeping
- Base-prompt VLAT accuracy: Claude 79.94%, GPT-5.2 91.12%, Gemini 3 93.68%; items beating published human accuracy by more than 0.05: 40, 47 and 47 of 53 (Sect. 3.3).
- Claude fell to 57.27% with few-shot prompts and 56.76% with chain of thought (Sect. 3.3.5).
- 9,420 misleader trials: all models invented misleaders, including on corrected charts. Claude invented the fewest (2,291 on misleading charts, 250 on corrected ones) and was the only model significantly above chance at naming the right misleader. "Small size" and "deceptive labelling" were the most invented categories (Sect. 4.2).
- Cost of the experiment: about $1,169 for GPT-5.2, $554 for Claude, $194 for Gemini.

### 33. Lo & Qu (2024): how good are LLMs at detecting misleading visualizations?

- **Citation:** Lo and Qu, IEEE VIS 2024, arXiv 2407.17291. [Paper](https://arxiv.org/html/2407.17291).
- **Why credible:** Peer-reviewed at VIS; three phases growing to 21 issue types.
- **What was read:** Text and table captions; the table values did not survive conversion to HTML.

#### Design standards it sets
1. If a model looks for issues, break the task into layers: factual questions about chart type, axes, scale and encoding first, issue questions second. Multi-round prompting gave more balanced results than one-shot JSON output (Sect. 5).

#### Checks a skill could enforce
- [RENDER+LOOK] Closed, layered questions instead of an open hunt; let the model ask for context (source, concealed information), which helped catch fabricated data.

#### Numbers worth keeping
- Phases of 30 misleading and 24 valid charts, 30 and 12, then 63 and 12; every phase showed high recall and low precision.
- With a direct-JSON prompt, Copilot reported major issues in 74 of 75 test charts, calling only one valid (Sect. 5).

### 34. Tonglet et al. (2025): Misviz, model baselines

- **Citation:** The Misviz paper of entry 11. [Paper](https://arxiv.org/html/2508.21675).
- **Why credible:** As in entry 11; error analysis of 30 errors per dataset.
- **What was read:** Sects. 5.4–5.6, Tables 2–3.

#### Design standards it sets
1. Models favour recall over precision and misapply misleader definitions, so their findings need confirming.

#### Checks a skill could enforce
- [CODE] Confirm any model-reported misleader against axis metadata before acting on it.

#### Numbers worth keeping
- On 2,604 real charts: GPT-4.1 accuracy 84.1, precision 84.5, recall 94.3, F1 79.6, exact match 53.6; o3 83.5, 86.6, 90.1, 80.0, 58.8 (Table 2).
- About half of GPT-4.1's errors misapplied definitions (several lines read as a dual axis; a pie labelled with absolute values read as not summing to 100); others mis-measured slices and bars, missed uneven ticks on long axes and 3-D effects, or were overwhelmed by composites of more than four charts (Table 3).
- Qwen2.5-VL-72B's boxes overlapped true misleader regions at only 13.1% IoU (Sect. 5.6).

### 35. Wang, Gordon, Battle & Heer (2025): DracoGPT

- **Citation:** Wang, Gordon, Battle and Heer, "DracoGPT", IEEE TVCG 2025, arXiv 2408.06845. [Paper](https://arxiv.org/html/2408.06845).
- **Why credible:** Peer-reviewed; fits Draco weights to model rankings and compares them with perception results.
- **What was read:** Sects. 2–5.

#### Design standards it sets
1. A model's taste should not pick the encoding: its preferences agree with perception data on value tasks and not on summary tasks.

#### Checks a skill could enforce
- [CODE] Rank candidate encodings with perception-derived costs (Draco-Learn or the APT ladder) and let the model explain the choice.
- [CODE] Flag charts that leave position channels unused while using colour or shape, which GPT-4-Turbo occasionally recommended.

#### Numbers worth keeping
- Share of chart-pair answers matching Kim et al.: GPT-4-Turbo 63.54%, GPT-4 56.51%, GPT-3.5-Turbo 9.98% (Sect. 3.5).
- Chart-cost correlations with the perception model: pooled 0.36 and 0.40; value tasks 0.69 and 0.67; summary tasks −0.18 and −0.32, not significant (Sect. 4.4.3).
- GPT-4-Turbo agrees with itself more (r = 0.70 between its two methods; 0.99 between Vega-Lite and Altair) than with the experiments.
- All of Kim et al.'s stimuli were scatterplots with two quantitative fields and one nominal field (Sect. 5), which limits every learned ranking.

### 36. VisJudge-Bench (2025): models as judges of chart quality

- **Citation:** VisJudge-Bench, arXiv October 2025. [Paper](https://arxiv.org/html/2510.22373).
- **Why credible:** Recent preprint; 3,090 expert-scored real-world samples; 12 models tested, GPT-5 included.
- **What was read:** Sects. 1, 3, 5.2.

#### Design standards it sets
1. A model's 1-to-5 quality score is not a usable gate: scores are inflated and weakly related to experts, especially on aesthetics and dashboards.

#### Checks a skill could enforce
- None by score; use closed questions and code facts instead.

#### Numbers worth keeping
- Model–human correlation on aesthetic sub-dimensions 0.177 to 0.408; mean absolute error about 0.755 (Sect. 5.2.1).
- Mean scores against a human mean of 3.13: Qwen2.5-VL-7B 3.89, Claude-3.5-Sonnet 3.87, Gemini-2.0-Flash 3.64, Claude-4-Sonnet 3.56, GPT-4o 3.53, GPT-5 3.36, Gemini-2.5-Pro 3.02 (Sect. 5.2.2).
- On dashboards, GPT-5 and Claude-3.5 correlated slightly negatively with experts on data fidelity (−0.013 and −0.031).
- A fine-tuned 7B judge reached MAE 0.421 and correlation 0.687.

### 37. Berger & Liu: the visualization judge

- **Citation:** Berger and Liu, position paper, arXiv 2410.04280. [Paper](https://arxiv.org/html/2410.04280).
- **Why credible:** A position paper; conceptual, no data.
- **What was read:** Sects. 2 and 4.

#### Design standards it sets
1. Treat a multimodal model as a judge with an input (the image), a judgment (against the user's goals) and a ruling (a signal for revision).
2. Critique from code alone assumes the model can imagine the render; the model should see the combined effect of data and spec.

#### Checks a skill could enforce
- [RENDER+LOOK] Judge the image, against a stated goal.

#### Numbers worth keeping
- None.

### 38. Wang et al. (2024): CharXiv

- **Citation:** Wang et al., CharXiv, NeurIPS 2024. [Paper](https://arxiv.org/html/2406.18521).
- **Why credible:** Peer-reviewed at NeurIPS; 2,323 real charts from arXiv papers with human baselines.
- **What was read:** Abstract, Sects. 4.2–4.3.

#### Design standards it sets
1. Real charts are harder for models than benchmark charts: small changes to charts or questions dropped older benchmarks' scores by up to 34.5%.

#### Checks a skill could enforce
- [CODE] Count ticks, marks and categories in code; never ask a model to count them.

#### Numbers worth keeping
- Reasoning questions: GPT-4o 47.1%, best open model 29.2%, humans 80.5%.
- Counting labelled ticks: humans 92.86%, GPT-4o 59.82%, best open model 5.80%; 20 of 24 models scored under 10%.

---

## Existing agent skills and prompt packs for charts

Public chart skills are selection tables plus style rules plus checklists. None ships a programmatic overlap or clipping check, a plotted-data-versus-source check, a metamorphic test or a fresh-reader comprehension test, and none warns that model critique over-reports and misses overflow. Star counts and push dates are as of 2026-12-08.

### 39. gnurio/tufte-vdqi-plugin: `tufte-chart` and `tufte-critique`

- **Citation:** [tufte-chart SKILL.md](https://github.com/gnurio/tufte-vdqi-plugin/blob/main/skills/tufte-chart/SKILL.md); [tufte-critique SKILL.md](https://github.com/gnurio/tufte-vdqi-plugin/blob/main/skills/tufte-critique/SKILL.md).
- **Why credible:** 367 stars, last pushed 2026-07-23; principles sourced to page numbers in Tufte's book ([references](https://github.com/gnurio/tufte-vdqi-plugin/blob/main/skills/tufte-chart/references/tufte-principles.md)). No evaluation of the skill.
- **What was read:** Both SKILL.md files and the principles reference.

#### Design standards it sets
1. A seven-item build checklist: bars from zero and no area or volume for one-dimensional quantities; range-frame axes; direct labels and no legend; minimal ink (no grid, box, 3-D, shadows or gradients); one encoding per datum; small multiples for many series; money deflated to real terms.
2. About 1.5 times wider than tall; serif type; no red against green; inert SVG with no scripts.
3. Pick the Tufte genre from the data shape; with 20 or fewer numbers, prefer a table.
4. Draw two alternatives side by side when a data shape has more than one good answer.
5. Critique scores nine weighted criteria (integrity ×3, proportionality ×2, data-ink ×2, typography ×0.5, others ×1), computes a lie factor and names chartjunk types. If the top choice is the chart an unprompted model would pick, justify it or switch. A sound chart may get a clean bill.

#### Checks a skill could enforce
- [CODE] Bundled scripts emit SVG for four genres; one refuses SVG with active content; one refuses to guess missing CPI values.
- [FRESH READER, roughly] The critique is model judgment against the rubric, from a description, image or file.
- Missing: render-and-inspect for overlap or clipping, a data-fidelity check, colour-vision simulation, alt text; the aesthetic is fixed (never a legend, always serif).

#### Numbers worth keeping
- Lie factor acceptable between 0.95 and 1.05; the rubric weights above.

### 40. larashero3-dotcom/lieflat-charts

- **Citation:** [SKILL.md](https://github.com/larashero3-dotcom/lieflat-charts/blob/main/SKILL.md) (in Chinese, about 39.5 KB).
- **Why credible:** 7,093 stars, last pushed 2026-11-12; opinionated and template-locked. No evaluation.
- **What was read:** SKILL.md sections on selection, rules, refusals (Sect. 7) and the self-check (Sect. 8).

#### Design standards it sets
1. Every chart comes from the gallery's templates, scanned in a fixed order; fallbacks need a written reason. Compare at least 3 candidates with reasons for rejection.
2. One chart, one conclusion; at most 6 charts per page; the title states a conclusion, not a chart type.
3. A grey-ladder palette by default; lightness carries data.
4. Never break a bar axis; three honest alternatives are offered for extreme values. Area encodings use square-root radii.
5. Minimum SVG font 6.5 px on a half-width card, 5.5 px full width; text that does not fit goes to hover, never shrinks. Demo data is deterministic.
6. Refuse broken-axis bars, glow, glassmorphism or 3-D, several hues for one series, colour for more than 6 categories, and maps nobody asked for.

#### Checks a skill could enforce
- A 14-item self-check before delivery: value–visual proportionality, palette discipline, label overlap with forced spacing for neighbouring peak labels, minimum font, deterministic data, reduced-motion handling, a syntax check of extracted scripts [CODE], a conclusion title, a subtitle that explains the legend, a recorded candidate audit. Most items are self-questions with no stated mechanism, and no render inspection was seen.

#### Numbers worth keeping
- 6.5 and 5.5 px minimum fonts; 6 charts per page; no colour past 6 categories; at least 3 candidates.

### 41. K-Dense-AI/scientific-agent-skills: `scientific-visualization` and `matplotlib`

- **Citation:** [scientific-visualization SKILL.md](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-visualization/SKILL.md); [matplotlib SKILL.md](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/matplotlib/SKILL.md).
- **Why credible:** 59,895 stars, pushed 2026-12-07; ships working audit scripts. No evaluation.
- **What was read:** Both SKILL.md files and the slides skill's visual-review reference.

#### Design standards it sets
1. Never alter, hide or invent data; never silently connect missing observations; never tune axes or dual axes to exaggerate; treat interactive and static outputs as separate deliverables.
2. Honest encoding: bars include zero; uncertainty named with n; missing, zero and censored kept distinct; area, not radius, scaled; log bases labelled; bins recorded; normalisation consistent; aligned panels preferred to dual axes.
3. Colour plus a redundant cue; contrast audited at the rendered size.
4. Matplotlib: the object-oriented API; constrained layout, noting that no layout engine replaces looking at the export; shared norms and explicit limits across compared panels; error bars take sizes, not endpoints.

#### Checks a skill could enforce
- [CODE] `image_metadata.py` (DPI, size, alpha, fonts), `palette_audit.py` (exact WCAG contrast and pairwise CIE L* greyscale screening, labelled a heuristic), `export_plan.py` (dated publisher rules).
- [RENDER+LOOK, by a human] View the figure at final size and review fonts, clipping, legends, scale bars, caption and alt text. The slides skill renders pages to images and notes that text extraction cannot detect overlap ([visual review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-slides/references/visual_review_workflow.md)).
- Missing: automated overlap detection, chart choice beyond preferring position on a common scale, any fresh-reader test.

#### Numbers worth keeping
- Quotes WCAG's 4.5:1 for text and 3:1 for large text and graphics as web guidance.

### 42. anthropics/knowledge-work-plugins, data plugin: `create-viz` and `data-visualization`

- **Citation:** [create-viz SKILL.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/data/skills/create-viz/SKILL.md); [data-visualization SKILL.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/data/skills/data-visualization/SKILL.md).
- **Why credible:** 37,717 stars; widely installed. No evaluation.
- **What was read:** Both SKILL.md files.

#### Design standards it sets
1. A ten-row relationship-to-chart table, which includes a dual-axis line or grouped bar for two variables over time.
2. A code template with the seaborn whitegrid style, a `husl` palette, an insight title, readable number formats, no top or right spines, and a tight bounding box at 150 dpi; it ends by displaying the chart and suggesting variations.
3. Bars from zero, no unmarked axis breaks, consistent scales, sensible precision; pies only under 6 categories; never 3-D; dual axes with caution; at most 6 to 8 categorical hues; blue and orange instead of red and green; labels at least 10 pt and titles 12 pt; time series 2 to 3 times wider than tall.
4. Before sharing: works without colour, readable text, insight title, units on axes, legend not covering data, source noted.

#### Checks a skill could enforce
- Everything is a checklist; nothing asks the agent to look at its render or run code checks. The template's `husl` palette contradicts the skill's own colour-blind advice, and a tight bounding box grows the canvas around overflowing text instead of revealing it (the reader's inference).

#### Numbers worth keeping
- 10 pt and 12 pt minimums; 6 to 8 hues; pies under 6 categories.

### 43. openai/plugins: `data-analytics/visualize-data` and `build-web-data-visualization`

- **Citation:** [visualize-data SKILL.md](https://github.com/openai/plugins/blob/main/plugins/data-analytics/skills/visualize-data/SKILL.md); [critique checklist](https://github.com/openai/plugins/blob/main/plugins/build-web-data-visualization/assets/templates/critique-checklist.md); [testing skill](https://github.com/openai/plugins/blob/main/plugins/build-web-data-visualization/skills/testing-data-visualizations/SKILL.md); [test-plan template](https://github.com/openai/plugins/blob/main/plugins/build-web-data-visualization/assets/templates/visualization-test-plan.md).
- **Why credible:** 8,596 stars, pushed 2026-12-08; the most process-heavy of the six. No evaluation.
- **What was read:** visualize-data SKILL.md, the critique checklist, the testing skill and the test-plan template.

#### Design standards it sets
1. State the question and a one-sentence takeaway before choosing a chart. Write a chart contract before code: family and variant, data sufficiency, renderer, palette policy, non-colour distinction plan, final QA surface.
2. Build in order: format, structure, colour, QA. Render or export in the real context, inspect and revise. Keep a chart map for multi-chart reports.
3. Data sufficiency: aim for 8 to 12 or more time points and 12 to 20 or more scatter points; under 8 suggests a table, bars or prose. If a chart would show fewer than 8 time points, 4 categories or 8 scatter points, try one finer grain, else change form. Do not choose a line just because the request says "trend".
4. Magnitude bars from zero; delta charts may narrow the range only with exact labels and a scale cue. Grain, filters, denominator and units must match the claim. The subtitle carries units and n. Labels, ticks, legends and annotations must not collide, clip or detach. Identical-looking fills fail; distinctions survive greyscale; no default green and red for signs. Inspect at laptop and phone widths.
5. The 20-question critique checklist includes an insight title, the key comparison dominant, the legend adjacent, greyscale and 360 to 430 px widths, and whether small multiples or a table would be clearer.

#### Checks a skill could enforce
- [CODE] The data-sufficiency thresholds; palette roots against the colours actually in the exported SVG.
- [RENDER+LOOK, screenshot tests] Overlap, clipping, tick collisions, annotation placement and colour regressions; inspection in the final container.
- Missing: how to detect collisions in static Python charts, the limits of model inspection, fresh-reader tests. It is tied to OpenAI's widget and artifact tooling.

#### Numbers worth keeping
- 8 to 12 time points; 12 to 20 scatter points; at least 4 categories; phone widths of 360 to 430 px.

### 44. antvis/chart-visualization-skills: `chart-visualization`

- **Citation:** [SKILL.md](https://github.com/antvis/chart-visualization-skills/blob/master/skills/chart-visualization/SKILL.md); [eval README](https://github.com/antvis/chart-visualization-skills/blob/master/eval/README.md).
- **Why credible:** 547 stars; also shipped in bytedance/deer-flow.
- **What was read:** SKILL.md and the eval README.

#### Design standards it sets
1. A data-feature-to-chart guide: line or area for time, bars for comparison, pie or treemap for share, dual axes for two units.
2. The chart is drawn by posting the data to an external AntV service, which returns an image URL.

#### Checks a skill could enforce
- None in the skill. The repository's eval scores generated code by rules (missing render, old API) and similarity to reference code; nothing visual. Sending the data off the machine is a privacy problem for analysis work (the reader's observation).

#### Numbers worth keeping
- Eval cases: 174 for G2, 100 for G6, 136 for X6.

---

## Check tooling an agent can call

Everything needed for code checks exists off the shelf: bounding boxes from matplotlib or the Vega scenegraph, headless rendering, colour-vision simulation, contrast screening and chart-to-table models.

### 45. matplotlib: `Artist.get_window_extent`

- **Citation:** [matplotlib API docs](https://matplotlib.org/stable/api/_as_gen/matplotlib.artist.Artist.get_window_extent.html).
- **Why credible:** Official library documentation.
- **What was read:** The method's documentation.

#### Design standards it sets
1. The extent is the artist's box in display space, ignoring clipping; it changes with axis limits, figure size, the saving canvas and DPI, so a once-retrieved extent should not be trusted.

#### Checks a skill could enforce
- [CODE] After the final draw at export size and DPI: intersect text boxes (ticks, annotations, legend, title) for collisions; check every text box lies inside the figure (clipping); compare data-mark boxes with the legend box (legend over data). Compute after the final layout, because extents move with the layout engine.

#### Numbers worth keeping
- None.

### 46. Vega View API and vl-convert

- **Citation:** [Vega View API](https://vega.github.io/vega/docs/api/view/); [vl-convert README](https://github.com/vega/vl-convert).
- **Why credible:** Official Vega documentation and tooling.
- **What was read:** Both pages. Scenegraph item bounds were not verified.

#### Design standards it sets
1. Vega views run headless, export SVG, PNG or a canvas server-side, and expose the scenegraph; vl-convert renders Vega and Vega-Lite to SVG, PNG, PDF, HTML or scenegraphs without a browser or Node.

#### Checks a skill could enforce
- [CODE] Export SVG or a scenegraph and run the same overlap and overflow geometry VisEval ran in a simulated browser.

#### Numbers worth keeping
- None.

### 47. colorspacious and DaltonLens: colour-vision simulation

- **Citation:** [colorspacious](https://github.com/njsmith/colorspacious); [DaltonLens-Python](https://github.com/DaltonLens/DaltonLens-Python).
- **Why credible:** Widely used open-source implementations of published simulation models (Machado 2009; Viénot 1999; Brettel 1997). DaltonLens was last pushed in 2021.
- **What was read:** Both READMEs.

#### Design standards it sets
1. Simulate deficient colour vision with a published model, and use a uniform colour space (CAM02-UCS in colorspacious) for differences.

#### Checks a skill could enforce
- [CODE] Simulate protanopia, deuteranopia and tritanopia on the palette actually drawn; compute pairwise differences and flag near-identical pairs (VisuaLint used CIELAB ΔE of about 2.0); screen contrast and greyscale as K-Dense's audit does.

#### Numbers worth keeping
- None beyond the thresholds in entries 8 and 41; colour-science thresholds are in Part 4.

### 48. DePlot (2022): chart-to-table de-rendering

- **Citation:** DePlot, arXiv 2212.10505. [Abstract](https://arxiv.org/abs/2212.10505).
- **Why credible:** A widely used plot-to-table model; only its abstract was read, so its claims are the authors' own.
- **What was read:** Abstract only.

#### Design standards it sets
1. Translate the plot to a table, then reason over the table with an LLM.

#### Checks a skill could enforce
- [FRESH READER, automated] De-render the PNG and compare recovered values and labels with the source; a large gap means the chart does not convey its numbers. Treat it as a soft signal, because extractors fail on unfamiliar designs.

#### Numbers worth keeping
- One-shot DePlot plus an LLM beat the fine-tuned state of the art by 24.0% on human-written ChartQA queries.
- A DePlot fine-tuned on synthetic matplotlib metadata lost about 40 points of exact match on real charts ([Misviz, Sect. 5.4](https://arxiv.org/html/2508.21675)).

### 49. Tang, Boggust & Satyanarayan (2023): VisText

- **Citation:** Tang, Boggust and Satyanarayan, "VisText: a benchmark for semantically rich chart captioning", ACL 2023. [Paper](https://arxiv.org/html/2307.05356).
- **Why credible:** Peer-reviewed at ACL; MIT Visualization Group.
- **What was read:** Sects. 1 and 5.

#### Design standards it sets
1. Captions come in semantic levels from construction (L1) to trends and statistics (L3), generated from images, data tables or scene graphs.

#### Checks a skill could enforce
- [CODE plus model] Generate alt text from the spec and data, not the pixels, then verify every number in it against the data with code (the reader's inference).

#### Numbers worth keeping
- Of 512 L2 and L3 statements in 176 generated captions, only 241 were factually accurate; naming the wrong category for a trend made up 22.93% of errors (Sect. 5.2). These were 2023 fine-tuned small models.

---

## Synthesis

### What to check by code, by looking, by a fresh reader, and what nothing catches

Code covers everything with ground truth in the spec, the data or the geometry, which is most of what "never confusing" requires. The look step is for gestalt problems only (crowding, hierarchy, a legend blocking data, unclear meaning), given code-derived facts and closed questions. A fresh reader tests whether the message and key numbers come across, judged by comparing its answers with the data and the intended takeaway, never by asking it to find problems. Aesthetics, context-dependent misleaders and design excellence are not covered reliably by any automated check.

| Defect | Best checker | Evidence |
|---|---|---|
| Crash; blank or axes-only plot | [CODE] execute, assert marks exist, up to 3 repair rounds | VisCoder (entry 23) |
| Wrong data, aggregation, sort or chart type | [CODE] compare drawn artists or SVG with the intent | VisEval (15); ChartMimic (19) |
| Ill-formed or non-expressive encoding | [CODE] Draco or VizLinter rules | Draco (3, 4); VizLinter (7); small LLMs reach 0.07 to 0.68 F1 (12) |
| Text overflow, clipping, overlap | [CODE] bounding boxes | VisEval (15); VIS-Shepherd (25) |
| Odd ticks; inverted, truncated or dual axes; uneven ticks or bins | [CODE] axis metadata rules, facts fed to any look step | Misviz (11, 34); VisEval (15) |
| Too many or indistinguishable colours; colour-vision failure | [CODE] hue count, pairwise difference after simulation, greyscale screen | VisuaLint (8); vislint_mpl (6); Bendeck (28); Li (29) |
| Text too small at final size | [CODE] font size times export scale against a minimum | lieflat (40); Anthropic (42) |
| Too little data for the form | [CODE] count points and categories | OpenAI (43) |
| Pattern is an artefact of draw order, sampling noise or uneven n | [CODE plus render] metamorphic tests | Mirages (10); vislint_mpl (6) |
| Encoding weaker than an alternative | [CODE] perception-based cost ranking; the model explains, not decides | Draco (3); DracoGPT (35) |
| Intent not met; jumbled text; crowding; legend over data; unclear size or colour meaning; weak hierarchy | [RENDER+LOOK] closed checklist, 2 to 3 rounds at most | MatPlotAgent (17); PlotGen (18); VIS-Shepherd (25); CoDA (22) |
| Message or key numbers not conveyed | [FRESH READER] takeaway and 2 to 3 values, compared with data and intent in code | Seto (32); PlotGen (18) |
| Misleading by context (cherry-picked range, hidden uncertainty) | Neither reliably | Misviz (11); Seto (32) |
| Aesthetic quality, second-rate design | Neither reliably | VisJudge-Bench (36) |

### Standards that recur, ranked by how many of the 49 sources support them

1. **Check by code whatever has ground truth** (11): VisEval, ChartMimic, Misviz, VisuaLint, vislint_mpl, VizLinter, Draco 1 and 2, the rule-validator study, VisCoder, CharXiv.
2. **Do not trust an open-ended model critique or score** (8): Bendeck & Stasko, Li, Hong, Pandey & Ottley, Seto, Lo & Qu, Misviz baselines, VisJudge-Bench.
3. **A look-and-revise loop helps strong models, with a cap of about 3 rounds** (6): MatPlotAgent, PlotGen, ChartMimic, METAL, CoDA, AVA.
4. **Write the intended chart down before plotting, so checks have a target** (4): nvBench 2.0, OpenAI's contract, lieflat's candidate audit, the reader's inference from the loop studies.
5. **Keep critiques separate and specific** (3): METAL (separate visual and code critics), PlotGen (numeric, lexical, visual), VIS-Shepherd (named categories with locations).
6. **Test robustness metamorphically** (3): algebraic design, mirages, vislint_mpl.
7. **Let perception-derived rules pick the encoding** (3): APT, Draco, DracoGPT.

### Where the sources disagree

- **Does looking help?** For strong models with a reference, yes (MatPlotAgent, ChartMimic, METAL, CoDA); for weak models it hurts (ChartMimic), and execution-only loops barely move visual quality (VisCoder). Resolution: look once or twice with a strong model and closed questions; measure everything measurable in code first.
- **Are models good chart readers?** Yes in 2026 on standard charts (Seto) and no on real arXiv charts, counting and unlabelled values (CharXiv, Hong, Bendeck). Resolution: label the values the claim rests on, and ask the reader only for the message and the labelled numbers.
- **Linter or model for misleaders?** Misviz's authors assign linters to charts with metadata and models to images found online. An agent has the metadata, so the linter wins.

### Gaps

- No study compares a fresh reader, a self-critic and code checks on the same charts.
- No study measures how often overlap occurs in LLM matplotlib output (Part 8's first drafts are a small data point: 9 of 10).
- No benchmark measures the design quality, as opposed to the fidelity, of agent-made analysis charts.

## Not read

- **Mackinlay 1986 (APT):** not read; known through Draco 1's reimplementation and the algebraic-design summary.
- **Mackinlay, Hanrahan & Stolte 2007 (Show Me):** not read.
- **Voyager (2016) and Voyager 2 (2017):** not read; the CompassQL paper was read instead.
- **McNutt & Kindlmann 2018, "Linting for Visualization":** not read; the repository README and two rule files were.
- **GeoLinter, the vega-lite-linter code, Color Buddy, "Linting is People!", MisVisFix:** seen in search only.
- **Chat2VIS:** not read; its numbers come from VisEval. **nvBench (2021):** not read; facts from VisEval. **nvBench 2.0:** abstract only.
- **ChartGPT and Plot2Code:** abstract and introduction only. **Data Formulator 1:** not read; **Data Formulator 2:** abstract and introduction only.
- **Pandey & Ottley 2025:** abstract only. **Charts-of-Thought:** fetched, not read. **DePlot:** abstract only. **Misleading ChartQA:** not read; known through Seto 2026. **ChartQA, ChartBench:** not read.
- **Lo & Qu 2024:** table values unreadable in the HTML; text and captions read. **VIS-Shepherd:** quantitative results only in a figure that could not be read.
- **Skills not opened:** OpenAI's visualization-strategy-and-critique (downloaded, not read in full), deer-flow's chart-visualization, infsh data-visualization, nickcrew chart-builder, neversight visualizing-data, mindrally matplotlib-best-practices, dartwork-mpl's agent docs, Inspect Viz's `llms.txt`, Cursor data-analyst rules, and the LLM guidance from Plotly, Vega and Observable.
- **Tooling:** the Vega scenegraph item-bounds API was not verified; OpenAI's Playwright templates were seen only in a file listing; none of the tools was run by the reader (Part 8's linter was).

---

# Part 8

## Experiments: what goes wrong in agent charts, and which checks catch it

The coordinating agent ran four experiments on 2026-12-07 and 08 to test what the literature leaves open. Every number comes from a script in [`experiments/`][expdir] and can be rerun with the command at the top of that script; raw outputs are in `experiments/results/`. The write-up is [`experiments.md`][exp].

1. **Palette audit.** Do the colours plotting tools assign by default stay distinct for colour-blind readers, in greyscale and on a washed-out projector?
2. **Linter on a controlled set.** Which defects can a script find, and which need a reader? Ten clean charts and fifteen copies, each with one planted defect.
3. **Blind critic on the same set.** Can a fresh agent that sees only the image find the planted defects without raising false alarms on clean charts?
4. **Agent charts with and without a chart skill.** Two fresh agents made the same ten charts from one-line analyst requests, one with no chart guidance and one following the bundled `dataviz` skill. The charts were linted, cold-read by two fresh readers, compared with each dataset's known story, and graded.

The ten datasets (built by `make_data.py`) each carry a known story, written in `stories.md`, which the chart makers never saw:

| Task | Request (paraphrased) | Known story |
|---|---|---|
| t01 | Which product categories have the highest refund rates, for a memo to the ops lead | Women's Apparel & Footwear is highest among categories with a solid base (8.9% of 9,400 orders); Smart Home tops the raw ranking at 13.9% on only 180 orders (95% interval about 9 to 20%) |
| t02 | Weekly active users by region over two years, for a quarterly review deck | Southeast Asia roughly tripled during 2025 and is now third-largest; North America is largest but flat |
| t03 | Compare order values across three customer segments | Right-skewed; medians about $37 Consumer, $100 SMB, $1,300 Enterprise; Enterprise has only 40 orders with a very wide spread |
| t04 | Checkout experiment results; conversion primary, refund requests the guardrail | B lifts conversion about 0.7 points (4.19% to 4.92%); A is indistinguishable from control; C lifts conversion about 0.55 points but raises refunds about 0.5 points, failing the guardrail |
| t05 | How the revenue mix by channel changed since 2022 | Social grew from about 5% to 22%; paid search fell from about 33% to 18% |
| t06 | Monthly revenue and support tickets together, to see whether tickets keep pace with growth | Tickets tracked revenue through 2024 (about 410 per $1M); during 2025 they rose to about 580 per $1M |
| t07 | NPS by segment, 2024 against 2025 | NPS rose 3 to 6 points in 8 of 10 segments and fell sharply in Enterprise EMEA (−12) and Public sector (−9) |
| t08 | Customer survey agreement questions, for an insights report | Five statements get majority agreement; pricing clarity is the outlier, with about 60% disagreeing |
| t09 | Heatmap of orders by day of week and hour | Peaks at weekday lunchtime and Sunday evening; nights near zero |
| t10 | Correlation heatmap of customer metrics, for the analysis's exploratory section | Tenure, spend and sessions move together; support tickets go with lower NPS and higher churn risk; discount rate is unrelated to everything |

---

### Experiment 1: palette audit

#### Method

`palette_audit.py`; results in [`results/palette_audit.md`][palette]. For each palette, take the first k colours in the order the tool assigns them. Over all pairs, find the smallest colour difference as Euclidean distance in OKLab ×100, for normal vision and after protan and deutan simulation (Machado, Oliveira & Fernandes 2009, severity 1.0, applied in linear RGB, the same matrices as the bundled `dataviz` validator). Also find the smallest lightness difference (OKLab L ×100), a stand-in for greyscale print and washed-out projectors. All pairs matter for scatter plots, maps and small multiples; adjacent pairs suffice only for stacks and bars in a fixed order. The `dataviz` skill targets at least 8 under colour-vision deficiency and at least 15 for normal vision; below about 6, two colours look the same to a red-green colour-blind reader. Fifteen colour maps were sampled at 64 points and profiled for lightness direction, evenness and the smallest step under deutan simulation.

#### Results

Smallest difference under colour-vision simulation among the first k default colours (OKLab ×100):

| Palette (where it is the default) | k = 2 | k = 3 | k = 4 | k = 5 | k = 6 | Worst pair |
|---|---|---|---|---|---|---|
| tab10 (matplotlib, pandas, D3 category10) | 24.6 | **0.7** | 0.7 | 0.7 | 0.7 | orange #ff7f0e and green #2ca02c |
| seaborn deep | 20.0 | **4.5** | 4.5 | 1.9 | 1.9 | orange and green, then blue and purple |
| Plotly | 29.1 | 11.8 | **0.5** | 0.5 | 0.5 | blue #636efa and purple #ab63fa |
| tableau10 (Vega-Lite, Altair) | 22.8 | 10.7 | 10.7 | **1.2** | 1.2 | red #e45756 and green #54a24b |
| ggplot2 hue | 13.1 | **4.8** | 6.3 | 2.8 | 4.0 | red and green |
| Observable10 (Observable Plot) | 36.7 | 9.5 | 9.5 | 6.2 | **2.0** | teal and pink |
| Okabe-Ito | 23.9 | 11.4 | 11.4 | 11.4 | 11.0 | — |
| Paul Tol bright | 10.3 | 8.9 | 8.9 | 8.9 | 8.3 | — |
| Paul Tol muted | 25.6 | 21.7 | 9.5 | 9.5 | 9.0 | — |
| bundled `dataviz` skill | 26.6 | 12.6 | 8.4 | **4.4** | 3.6 | ordered for adjacent pairs only, as the skill states |

The largest number of series that stays distinct for every pair at the skill's thresholds (at least 15 normal and 8 under simulation): Okabe-Ito 6, Tol bright 6, Tol muted 6, Plotly's safe palette 5, Observable10 4, Tol vibrant 4, seaborn colorblind 3, the bundled skill 3, Plotly 3, Google Charts 3, ColorBrewer Dark2 3, and 2 for tab10, seaborn deep, tableau10, ggplot2, ColorBrewer Set1 and Set2. Keeping every pair at least 10 apart in lightness holds for 4 colours in Tol muted and for 1 or 2 in every other palette.

- **matplotlib's default fails at the third series.** Its orange and green differ by 0.7 for a deuteranope, effectively the same colour, so any matplotlib or pandas chart with three or more default-coloured series has a pair that red-green colour-blind readers cannot tell apart. seaborn and ggplot2 fail at three, Plotly at four, Vega-Lite at five.
- **Lightness separation does not scale.** Okabe-Ito's orange and sky blue differ by only 1.8 in lightness and merge in greyscale. Lightness can carry two or three series; past that, identity must come from direct labels, position (small multiples) or grey plus a highlight.
- **Rainbow maps fail every test.** jet, rainbow, turbo and hsv change lightness direction 1 to 5 times over 64 samples, and under deutan simulation their smallest step is 0 to 12% of the mean step, so some value ranges merge. viridis and cividis rise in lightness without a turn and have the most even steps tested (unevenness 0.11 and 0.13).
- **Two diverging maps are lopsided.** `seismic` ends at lightness 18.8 on one side and 37.7 on the other; `bwr` at 45.2 and 62.8. One arm reads as stronger than the other at the same distance from the middle. `RdBu` and `coolwarm` are close to symmetric.
- **Side finding on text over colour.** Against mid-tone cells (relative luminance about 0.18 to 0.25), neither soft-black ink such as #1f2328 nor white reaches WCAG's 4.5:1, while pure black always does. A heatmap label "0.63" on #ce5146 measured 4.29:1 in white.

#### Limits

- The OKLab ×100 thresholds come from the `dataviz` skill; Part 4 found no validated OKLab threshold for chart marks. The CIEDE2000 column in the raw results gives a cross-check in a validated metric.
- Severity 1.0 simulates dichromacy, the worst case; most colour-deficient readers are anomalous trichromats and see more difference.
- Lightness differences stand in for greyscale and projectors; no projector or print was measured.
- No human judged any pair.

---

### Experiment 2: linter on a controlled set

#### Method

`chartcheck.py` (the linter) and `plant_defects.py` (the set); results in [`results/lint_planted_summary.md`][lintsum].

**The linter** runs a plotting script with `Figure.savefig` patched, so every matplotlib, seaborn or pandas figure is inspected at the moment it is saved. It records the text the renderer actually draws and works on glyph masks rather than bounding boxes. Its checks:

- **Layout and text:** overlapping text; text cut off at the figure edge; smallest text at the size the chart will be shown (at least 7 pt when it fills a 6.5 in document column, 14 pt on a 10 in slide); rotated labels; text contrast against the pixels actually behind it (at least 4.5:1); text drawn across a line.
- **Axes and marks:** dual axes; 3-D axes; bars without a zero baseline; bars on a log scale; bars in no sorted order; offset or scientific-notation tick text; pies with many slices; scatter overplotting.
- **Colour:** colour maps classified by lightness profile (rainbow-like, sequential on signed data, diverging not centred on zero, diverging on one-signed data, no colour scale); series colours that collapse under colour-vision simulation (below 6 in OKLab ×100).
- **Order and legends:** legend order against line-end order; a legend box over data; weekday and month labels out of calendar order.

**The set.** Ten clean charts, one per task, built to the research notes' standards. Fifteen defect charts each copy a clean chart and change one thing: a truncated bar axis, colliding labels, unsorted bars in decorative colours, seven default-coloured lines with an alphabetical legend, a red and green pair named only in a legend, 3 pt text after scaling, bars of means with standard-error whiskers, bars from 4% with no intervals, four pies across years, a dual axis, a title that contradicts the data, white labels on light segments, a jet heatmap, weekdays in alphabetical order, and a diverging map centred at 0.21.

#### Results

| Planted defect | Linter |
|---|---|
| Truncated bar axis (D01); bars from 4% without intervals (D12) | caught |
| Colliding labels (D02) | caught (also flagged clipping and order) |
| Unsorted decorative colours (D03) | caught |
| 3 pt text after scaling (D15) | caught |
| Seven default lines, alphabetical legend (D04) | caught (colour collapse, legend order) |
| Red and green pair named only in a legend (D05) | caught |
| Dual axis (D06) | caught |
| White labels on light segments (D14) | caught |
| Jet heatmap (D08) | caught |
| Diverging map centred at 0.21 (D10) | caught |
| Alphabetical weekdays (D09) | caught by the calendar-order check |
| Bars of means hiding a skewed distribution, n = 40 (D11) | not caught; needs a reader |
| Pies across years (D13) | not caught; needs a reader |
| Title that contradicts the data (D07) | not caught; needs a reader |

- **All 11 defects the linter was built to find were caught, plus the weekdays.** It flagged nothing on 9 of 10 clean charts; on the tenth it raised two true but minor warnings (labels rotated 30° and one cell label at 4.29:1).
- **First drafts.** The clean set's first draft was written deliberately to the research standards by the agent that wrote the linter. Nine of the ten charts still had defects visible only in the render: six titles or subtitles ran off the right edge, the longest category name was cut off on the left, a legend and two colour scales were clipped, value labels collided with panel titles, a label sat on its data line, and a source line touched an axis title. The linter flagged clipping in all nine. It missed two near-collisions where glyphs touched without overlapping, and the label on the line, because that check did not exist yet. The author knew what each chart should look like and did not see what it did look like until it was rendered: the curse of knowledge in practice.
- **Rerun.** After the fixes prompted by Experiment 4, the linter gives exactly the same flags on all 25 charts (`results/lint_planted_v2.json`).

#### Limits

- The linter was written and tuned against this set, so these scores flatter it; Experiment 4 is the out-of-sample test.
- One defect per chart, and matplotlib only. Interactive and Vega-Lite charts were not tested.
- The first drafts and the linter came from the same agent.

---

### Experiment 3: blind critic on the controlled set

#### Method

The review is saved verbatim in [`results/critic_review_planted.md`][critic]; `results/critic_key_planted.json` maps files to charts. A fresh agent (Claude Opus 5.5, the model that also made the charts in Experiment 4) got the 25 charts, shuffled and renamed chart-01 to chart-25. Its brief: judge each chart only from the image, as a reviewer before it goes into a report or deck; give the takeaway; list every problem that would confuse or mislead a reader or make the chart hard to read or second-rate, most serious first; end with a verdict of ship, fix first or redo. It was not told that defects had been planted, how many, or of what kind. A planted defect counts as caught if the review names it as a problem.

#### Results

| | Caught | Named as top problem | Verdict |
|---|---|---|---|
| 15 defect charts | 15 | 14 | 6 redo, 9 fix first, 0 ship |
| 10 clean charts | — | — | 8 ship, 2 fix first, 0 redo |

- **Every planted defect was caught, 14 as the most serious problem.** On the bars of means (D11) the planted defect came second, after the missing values on the bars, but the review explained what the bars hide: a skewed distribution, a small Enterprise group, and whiskers half the width of a 95% interval.
- **It caught the three defects the linter cannot.** It called the contradicting headline false by the chart's own marks, said the mean may not represent a typical order, and named pies the wrong form for change over time.
- **Both fix-first verdicts on clean charts were right**, and both were problems the chart builder had missed. On the NPS dumbbell (G07) it argued that year-on-year changes at 180 to 900 respondents carry a 95% margin of roughly ±7 to ±15 points, so the rises of 3 to 6 are within noise; the arithmetic holds. On the correlation matrix (G10) it noticed that a lower triangle splits one variable's correlations between a row and a column, so a reader checking the headline variable's row finds only near-zero values.
- **Its numbers held.** On the refund chart (G01) it noted that Smart Home's whole 95% interval (9.6 to 19.7%) lies above Women's Apparel's (8.3 to 9.5%): uncertain, but still probably the highest. That reads the data more sharply than the chart's own framing.
- **The verdict contained the over-reporting.** Every clean chart still drew two to five minor items (ISO date ticks, a subtitle's "10% to 19%" against a drawn 19.7%, a falsely precise $1,232). Most were fair; a few were taste, such as calling the default palette unfinished, or debatable, such as objecting to a line chart's y-axis starting near 45k. Ranking and the verdict kept them out of the decision: no clean chart was sent back to be redone and no defect chart shipped.
- **It zoomed in on its own,** making cropped enlargements to read small text, a step worth writing into a review procedure.

#### Limits

- **The set has twins**, which could make detection easier: most defect charts share data and layout with another chart, and the critic noticed. For seven defects, though, the defect chart was the first of its dataset the critic saw (D06, D09, D11, D12, D13, D14, D15). All seven were caught, six as the top problem. The false title came after its clean twin, but the review's argument rests on the chart's own marks.
- **One run of one model.** Weaker models critique worse and over-report more (Part 7).
- The brief asked for problems, so it primed a search; it did not narrow the question to closed items.

---

### Experiment 4: agent charts with and without a chart skill

#### Method

Each arm's brief, scripts, charts and notes are in `agent_charts/no_skill/` and `agent_charts/dataviz_skill/`; linter output in `results/lint_agents/` (current version) and `results/lint_agents_v1/` (first version); cold reads, the blind key and grades in `results/coldread_{a,b}.md`, `results/critic_key_agents.json` and [`results/grades_{a,b}`][grades].

1. **Making the charts.** Two fresh Claude Opus 5.5 agents got the same brief: the ten one-line requests above plus the CSVs; an instruction that each chart would be dropped as is into a document or deck, so it must stand alone; and an output of a PNG of about 1600 × 1000 px, its script, and a note of the chart type and intended takeaway. One agent was told to use no skills; the other to load the bundled `dataviz` skill and follow it for every chart. Neither saw the stories.
2. **Linting.** Every chart went through `chartcheck.py`.
3. **Cold reading.** The 20 charts were split between two fresh readers so each saw every dataset once and five charts from each arm, shuffled and renamed. For each chart a reader wrote the takeaway it would tell a colleague after about ten seconds, the numbers it would quote, what slowed it down, and its confidence. These notes were saved before the next stage.
4. **Grading.** Each reader then got the ten stories and graded its charts on nine items (form, title, labels, scales, colour, legibility, uncertainty, context, focus), naming the one fix that would help each chart most.
5. **Story match.** The experimenter compared each cold takeaway with the story: full, partial, missed or wrong.

#### How the agents worked

- 124 and 140 tool calls for ten charts.
- Both rendered and looked at their charts unprompted; the agent without the skill looked more often (39 image views) than the one whose skill tells it to look (19).
- **Neither drew the dual axis that t06 invites.** Both indexed revenue and tickets to January 2023.
- **Every intended takeaway matched the known story**, caveats included: Smart Home's small base, Enterprise's 40 orders, variant A's null.
- **Both found an unplanted data problem**: 49 rows in t10 with impossible values (negative sessions, churn scores outside 0 to 1). Both footnoted them and checked that dropping the rows did not change the picture.

#### Results

**Forms.** The arms chose the same form on 8 of 10 tasks: ranked horizontal bars with a reference line; a log-scale strip plot of every order with medians; change against control as dots with 95% intervals in two panels; indexed lines; a dumbbell; diverging stacked Likert bars; a sequential heatmap; a lower-triangle correlation heatmap on a fixed −1 to +1 scale. They differed on two. For t02 the unguided agent highlighted one line against grey while the skill's agent drew seven small multiples plus a KPI tile showing the all-region total with an up-arrow and "+23%". For t05 the unguided agent highlighted two share lines and annotated their crossover while the skill's agent drew 100% stacked columns in five colours. Where the skill visibly shaped a chart it brought dashboard idioms: the KPI tile, a legend kept beside direct labels, status colours with tick and warning icons, rounded bar ends and 2 px gaps. Its one clear gain was secondary text in #666666, which passes 4.5:1, where the unguided agent used #7d8086 at 3.96:1.

**Linter, out of sample.** None of the planted defect types appeared in either arm: no overlapping or clipped text, dual axes, 3-D, truncated or log bars, rainbow or off-centre maps, calendar disorder, or colour collapse.

- **Small text on all 20 charts.** Sources and footnotes at 7 to 8.5 pt on an 8 in figure become 5.3 to 6.9 pt when the chart fills a 6.5 in column. One reader called a 7.5 pt grey header small and faint.
- **Low contrast on all 10 unguided charts and 2 of 10 skill charts.** Unguided: muted grey labels at 3.96:1, white on orange at 4.21:1, grey cell labels at 3.3 to 4.45:1. Skill: status icons at 3.03:1 and white on mid-tone cells at 3.2 to 4.1:1.
- **False positives in the first linter version, then fixed.** Nineteen labels on four charts were flagged as text across a line, but each sat on an opaque box that hides the line; two charts were flagged for having no colour scale when they had hand-drawn gradient strips. The line check now counts only line pixels that show in the render (it re-renders without the lines and compares), and a monotonic ramp strip counts as a colour scale. Five of six false positives went away and the planted-set results did not change. One remains: bars flagged as unsorted on a side panel whose rows follow the main panel.
- **A borderline pass.** Knockout boxes hide the reference line on both refund charts, and the pixel check now passes them, yet both readers who saw those charts remarked that the line seemed to vanish or break behind the labels. The first version's geometric flag had pointed at a real, minor problem.

**Cold reads.** The readers got the known story from 18 of 20 charts, 9 in each arm (9 full and 1 partial per arm; no misses or wrong reads). Both partials were the correlation matrix, where both makers chose a narrower point than the story's three parts and the readers took that framing. Confidence was high on 18 charts and medium on 2. Grading their own calls after seeing the stories, the readers were stricter: 8 full and 2 partial per arm.

**What slowed the readers** was not the textbook defects; the same problems recur in both arms:

- **Numbers on an unstated or mismatched basis (11 of 20 charts: 5 unguided, 6 skill).** A relative lift of +17.6% read as percentage points; December averages compared with January averages; "+47% in 2025" (full-year totals, unstated) beside a line that rose 60%; "tripled in 2025" beside a two-year +203%; "12×" without saying median; a heatmap cell labelled orders per hour that is a total over an unstated period; rounding readers recomputed and found off (585 against 587, 33× against 34×, −13% against −14%).
- **Titles that claim more than the chart's own caveat allows (4 charts, 2 per arm).** Both NPS charts put Public sector's −9 in the title while their footnotes say moves under about ±10 points may be noise; "No rise in refund requests" sits over an interval of −13% to +7%, which supports only "no detectable rise".
- **The claim is about a quantity that is not plotted (both t06 charts).** The finding is tickets per $1M of revenue, but the charts plot two indexed lines and leave the ratio to the subtitle.
- **Emphasis set by a threshold rather than the claim (both t01 charts).** Every category above the 4.6% average was coloured, so Sports at 4.8% got the same weight as Smart Home at 13.9%; a reader saw seven problem categories instead of two, and three coloured bars had intervals crossing the line.
- **Uncertainty only in a footnote.** On the skill's refund chart, Smart Home's 180-order base appears only in a column and a footnote while its bar dominates.
- **An axis that disagrees with its labels.** On the skill's Likert chart the neutral share straddles zero, so the pricing bar reaches about 69% on the axis but is labelled 59%. The unguided chart avoided this by moving neutral to a side panel.
- **Lookup chores:** hour ticks every three hours on a 24-column heatmap, quarterly bars without ticks, values between log gridlines, finding a pair in a half matrix.
- **Questions about the analysis rather than the chart:** whether the churn score is built from tickets, NPS and tenure (which would make its correlations circular), what caused a jump, whether data with impossible values can be trusted.

**Rubric grades** (pass / partial / fail; [grades summary][grades]):

| Item | No skill | `dataviz` skill |
|---|---|---|
| Form fits the question | 10 / 0 / 0 | 10 / 0 / 0 |
| Title states the finding | 9 / 1 / 0 | 9 / 1 / 0 |
| Names on the chart, not only in a legend | 8 / 2 / 0 | 8 / 2 / 0 |
| Honest scales | 10 / 0 / 0 | 9 / 1 / 0 |
| Colour does one job and survives colour blindness | 10 / 0 / 0 | 8 / 2 / 0 |
| Legible | 9 / 1 / 0 | 10 / 0 / 0 |
| Uncertainty and sample sizes | 5 / 1 / 0 (4 n/a) | 5 / 1 / 0 (4 n/a) |
| Context: units, period, source | 4 / 6 / 0 | 0 / 9 / 1 |
| Focus: nothing competes with the takeaway | 8 / 2 / 0 | 5 / 5 / 0 |

- **Context and focus are where the arms differ.** None of the skill's charts names a source and several omit the period; the skill's references never mention a source line, and its date ranges are interactive filters. Its KPI tile, five saturated colours, green significance ticks and threshold colouring all drew focus marks. With ten charts per arm these are leads, not measured effects.
- **The readers' most common problems:** missing period or source (16 of 20 charts); numbers whose basis is not stated or does not reconcile with the chart (6 of reader B's 10); emphasis on something the title is not about (4 of reader A's 10, 3 of B's); essential facts left to a footnote (5 of A's 10).
- **Every reader's one fix is about meaning, not styling:** draw the interval on the headline bar; colour a category only when its interval clears the average; plot the ratio that is the finding; show each change's interval so the footnote stops undercutting the title; state the date range and whether cells are totals or an average week; put "median" in the title; mark the crossover; grey out the channels the title does not name.

#### Limits

- One run per arm, with one model.
- The makers had nothing else to do (124 and 140 tool calls for ten charts). Charts made in the middle of an analysis get less care, and the controlled set's defects are closer to what hurried defaults produce.
- The experimenter planted the stories; the readers are the same model family as the makers.
- Story-match scoring was not blind to arm, although the takeaways it scores were written blind.
- The `dataviz` skill was tested in its secondary setting, static images for documents and decks; it is written mainly for interactive HTML.

---

### What the four experiments say for a chart skill

1. **Colour can be computed, and the default palettes fail.** matplotlib's default fails colour-blind readers at three series, Plotly's at four and Vega-Lite's at five. A fixed, validated palette (Okabe-Ito or Tol) is a cheap fix. Past two or three series lightness cannot separate colours, so identity comes from labels, position or grey plus a highlight.
2. **Render-only defects are common, even for a careful author.** Nine of ten deliberately designed first drafts had them, and code checks flagged all nine. Render, run the code checks, then look.
3. **A fresh critic catches what code cannot.** Seeing only the images, it named every planted defect, passed 8 of 10 clean charts, and both of its objections were real. A ranked list ending in a verdict kept its over-reporting out of the decision.
4. **With a frontier model, what remains is meaning, not form.** Write a short contract before the chart: the claim, the quantity that shows it, the basis and period of every number, the source, and the uncertainty the claim must survive. After rendering, check that the title's numbers come from the plotted values on the stated basis, that the claim survives the chart's own interval, and that emphasis falls only on what the title names. Then run a cold read and compare its takeaway and numbers with the contract.
5. **A dashboard skill is the wrong base for analysis charts.** The bundled skill made no measurable improvement and brought KPI tiles, an always-shown legend, status icons and no source line. An analysis chart skill should be written for documents and decks, or keep the two modes apart.
6. **Code checks are a floor; a reader is the judge.** Render-based checks removed five of six out-of-sample false positives, but a check that passes can still pass something readers stumble on, as the masked reference line showed. Keep measured thresholds for size, contrast and colour distance, and leave borderline calls to the cold read.

### Not run

- No interactive, HTML or Vega-Lite charts; no maps or dashboards.
- No weaker or non-Anthropic model as maker, critic or reader; no human readers.
- No test of a contract-based skill: the contract checks proposed in implication 4 were derived from these results, not tested by them.
- No repeated runs, so no variance estimates.

