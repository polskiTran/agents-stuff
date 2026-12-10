# Automated chart design and checking: recommenders, linters, LLM and agent chart generation, model chart critique, and existing chart skills

Notes compiled 2026-12-07/08 from sources read directly in this session (papers' full text unless marked; skill files opened on GitHub). "Recent" means 2025–2026. Every source has the three headings asked for. Check tags:

- **[CODE]**: a program over the data, the chart spec, the matplotlib artist tree, or the rendered SVG geometry. Deterministic.
- **[RENDER+LOOK]**: render to an image and have a multimodal model inspect it.
- **[HYBRID]**: code pulls facts out of the chart (ticks, bounding-box clashes, plotted values) and passes them into the look step. VisEval shows this beats looking alone.
- **[FRESH READER]**: a separate model (or person) with no access to the code or the intended message reads only the chart (plus caption) and answers questions about it.

---

## 1. Automated design knowledge: what recommenders encode and how (APT, Show Me, CompassQL/Voyager, Draco 1 and 2, VizML)

### Takeaway
Rule systems encode two layers. Hard constraints say what a chart may express (well-formedness and expressiveness: no shape channel on a bar, no mean of an ordinal field). Soft, weighted preferences rank the valid charts by effectiveness (position before size before colour for quantities). Draco shows these preferences fit in about 70 hard and 110 soft constraints, and that weights learned from perception experiments rank chart pairs far better than hand-tuned ones (93% vs 65%). VizML learns instead what Plotly users actually made. For a skill, the hard layer is ready-made [CODE] material, and the soft ranking is a defensible default for choosing an encoding.

### Cited Findings

#### APT (Mackinlay 1986). Not read directly; read through Draco 1's reimplementation and Kindlmann & Scheidegger's summary
- **Design standards it sets**
  - APT ranks channels by data type and assigns each field to the most effective remaining channel, in order of user-given field importance ("importance ordering") — [Draco 1, Sect. 6.1](https://idl.cs.washington.edu/files/2019-Draco-InfoVis.pdf).
  - In Draco-APT's soft constraints, a quantitative field costs 1 on x or y, 2 on size and 3 on colour. An ordinal field costs 1 on x or y, 2 on colour and 3 on size — [Draco 1, Sect. 6.1 listing](https://idl.cs.washington.edu/files/2019-Draco-InfoVis.pdf).
  - Kindlmann & Scheidegger summarise Mackinlay's two criteria. Expressiveness means showing the facts of the data and nothing more. Effectiveness means mapping important attributes to readily perceived visual attributes — [AVD 2014, Sect. 3](https://vis.cs.ucdavis.edu/vis2014papers/TVCG/papers/2181_20tvcg12-kindlmann-2346325.pdf).
- **Checks a skill could enforce**
  - [CODE] Is the most important quantitative field on a position channel? Flag charts where it sits on colour or size while x or y is free.
- **Numbers worth keeping**
  - The channel cost ladder above (1/2/3), from the Draco-APT listing.

#### Show Me (Mackinlay, Hanrahan & Stolte 2007). Not read; see the Not read list.

#### CompassQL (Wongsuphasawat et al., HILDA 2016) and Voyager
- **Design standards it sets**
  - Recommendation is split into three phases: enumerate candidates from a partial spec, choose, and rank — [CompassQL paper](https://idl.cs.washington.edu/files/2016-CompassQL-HILDA.pdf).
  - Encodings are typically ranked by perceptual effectiveness metrics from prior work. Data queries can be ranked by statistics such as Pearson correlation, or by deviation for anomaly search — [CompassQL, "Ranking" paragraph](https://idl.cs.washington.edu/files/2016-CompassQL-HILDA.pdf).
  - Effectiveness ranking is assumed to be a built-in ranking function — [CompassQL](https://idl.cs.washington.edu/files/2016-CompassQL-HILDA.pdf).
- **Checks a skill could enforce**
  - [CODE] Enumerate a few alternative encodings of the same fields and rank them by an effectiveness cost before committing. This is the enumerate → choose → rank loop.
- **Numbers worth keeping**
  - CompassQL was 4,324 lines of imperative code, 1,134 of them hard constraints — [Draco 1, Sect. 6.2](https://idl.cs.washington.edu/files/2019-Draco-InfoVis.pdf).
  - The Voyager user studies were not read.

#### Draco 1 (Moritz et al., InfoVis 2018)
- **Design standards it sets**
  - Design knowledge is written as logical facts plus hard constraints and weighted soft constraints in Answer Set Programming. The best chart is the valid one with the lowest total weighted cost of violated soft constraints — [Draco 1, abstract and Sect. 4](https://idl.cs.washington.edu/files/2019-Draco-InfoVis.pdf).
  - Weights can be hand-tuned (Draco-CQL, Draco-APT) or learned with RankSVM from ranked chart pairs taken from perception experiments (Draco-Learn) — [Draco 1, Sects. 5, 6](https://idl.cs.washington.edu/files/2019-Draco-InfoVis.pdf).
- **Checks a skill could enforce**
  - [CODE] Encode the chart spec (Vega-Lite-like) as facts. Reject hard-constraint violations. Compute a soft cost and compare it with one or two alternatives.
  - This needs the clingo solver, or a hand-port of a handful of rules.
- **Numbers worth keeping**
  - Draco-CQL is 70 hard and 110 soft constraints. It reproduces CompassQL's optimal spec on all 17 of CompassQL's test cases — [Draco 1, Sect. 6.2](https://idl.cs.washington.edu/files/2019-Draco-InfoVis.pdf).
  - Draco-Learn's training data: 1,100 ranked pairs harvested from Kim et al. (185,000 responses from 1,920 participants) and 10 pairs from Saket et al. — [Draco 1, Sect. 6.3](https://idl.cs.washington.edu/files/2019-Draco-InfoVis.pdf).
  - The learned model ranks 93% of held-out test pairs correctly; hand-tuned Draco-CQL manages 65%, "only slightly better than chance". With a looser harvesting threshold, validation accuracy is 96% — [Draco 1, Sect. 6.3](https://idl.cs.washington.edu/files/2019-Draco-InfoVis.pdf).

#### Draco 2 (Yang et al., VIS 2023 short)
- **Design standards it sets**
  - Hard constraints remove ill-formed designs (e.g., a shape channel on a non-point mark) and non-expressive designs (e.g., the mean of an ordinal field). Soft constraints define a weighted cost — [Draco 2, Sect. 3](https://arxiv.org/html/2308.14247).
  - Adds a Python API, a debugger that lists which soft constraints each chart violates, and Draco-Learn for fitting weights from ranked pairs — [Draco 2](https://arxiv.org/html/2308.14247).
- **Checks a skill could enforce**
  - [CODE] The same well-formedness and expressiveness rules as Draco 1.
  - [CODE] The debugger's per-chart list of violated preferences is a ready-made explanation format for a skill's lint output.
- **Numbers worth keeping**
  - On 100 Kim & Heer chart pairs, Draco 1 and Draco 2 agreed 86% of the time. Where they diverged, Draco 2 picked the chart study participants found better — [Draco 2, evaluation paragraph](https://arxiv.org/html/2308.14247).

#### VizML (Hu et al., CHI 2019)
- **Design standards it sets**
  - Learns to predict design choices (chart type, whether a column goes on the x or y axis, and so on) from about one million dataset–visualization pairs from the Plotly community feed — [VizML abstract and Sect. 1](https://arxiv.org/pdf/1808.04819).
  - Uses 841 dataset-level features — [VizML, feature section](https://arxiv.org/pdf/1808.04819).
- **Checks a skill could enforce**
  - Little direct use. It models what people make, which is not the same as what is effective (my inference). At most, it is a prior for the "usual" chart type.
- **Numbers worth keeping**
  - Neural networks reach about 70–95% accuracy on design-choice prediction on a 20% test split — [VizML, Sect. 1](https://arxiv.org/pdf/1808.04819).
  - On a crowdsourced consensus test set (bar, line and scatter versions of Plotly datasets, judged by Mechanical Turk workers), VizML performs comparably to Plotly users and Turkers — [VizML abstract and Sect. 1](https://arxiv.org/pdf/1808.04819).

### Inferences
- The most useful thing to port into a skill is the hard-constraint layer: type–channel compatibility, mark–channel compatibility, aggregation legality, and duplicate channels. It is cheap to check in code against the plotting call or spec, and these errors are binary.
- Soft rankings are evidence-backed only for the narrow stimuli they were learned from. Kim et al.'s stimuli were scatterplots with two quantitative fields and one nominal field ([DracoGPT, Sect. 5](https://arxiv.org/html/2408.06845)). Use them as a default ordering, not a verdict.

### Gaps
- I did not read Show Me, Voyager 1 or Voyager 2, so I have no evaluation numbers for them.
- APT was read only through secondary reimplementations.

---

## 2. Chart linting and automated checks (vislint_mpl, VizLinter, VisuaLint, algebraic design, mirages, 2022–2026 linters)

### Takeaway
Linters split into three kinds:
1. **Spec linters** (VizLinter, Draco-based). Precise, but blind to rendering and readability.
2. **Render-aware linters** (vislint_mpl, VisuaLint, Misviz's axis linter). Inspect the artist tree or the rendered SVG, and can catch truncated axes, missing legends, dual-axis rate mismatches and colour pairs closer than a just-noticeable difference.
3. **Metamorphic tests** (mirages). Perturb the data and re-render to see whether the chart's impression is robust.

The 2025 Misviz benchmark gives the clearest trade-off. A rule linter over axis metadata reaches 99.7% precision but only 52% recall on synthetic charts, because it covers only 6 of 12 misleaders. When its axis metadata comes from a chart-to-table model on real images, it collapses (F1 36). A skill that renders its own charts always has true metadata, so it gets the linter's precision.

### Cited Findings

#### vislint_mpl (McNutt & Kindlmann 2018; GitHub prototype)
- **Design standards it sets**
  - It ships 16 rules: require-titles, no-short-titles, no-complex-titles, sentencify, require-axes, require-legend, no-pie, maximum-pie-pieces, maximum-histogram-bins, no-radial, representation-invariance, max-colors, no-indistinguishable-series, require-annotation, ledgible-text (marked not fully working) and printable-colors — [vislint_mpl README](https://github.com/mcnuttandrew/vislint_mpl).
  - The authors call it an extremely early prototype and advise against real use — [README](https://github.com/mcnuttandrew/vislint_mpl).
- **Checks a skill could enforce**
  - [CODE] It walks a live matplotlib `axes`/`fig` and returns a list of (rule, message) failures — [README, API section](https://github.com/mcnuttandrew/vislint_mpl).
  - [CODE + render] Representation invariance: save the figure, reverse the draw order of scatter offsets (or reverse z-order), save again, and pixel-diff the two images against a threshold — [lint_rules/algebraic_rules.py](https://github.com/mcnuttandrew/vislint_mpl/blob/master/lint_rules/algebraic_rules.py). This catches order-dependent overplotting with no model in the loop.
  - [CODE] printable-colors: convert the unique colours to grey and count distinct grey values — [lint_rules/color_rules.py](https://github.com/mcnuttandrew/vislint_mpl/blob/master/lint_rules/color_rules.py).
  - [CODE] max-colors: count unique colours across the artists — [lint_rules/color_rules.py](https://github.com/mcnuttandrew/vislint_mpl/blob/master/lint_rules/color_rules.py).
  - Installation requires tesseract OCR — [README](https://github.com/mcnuttandrew/vislint_mpl). The legible-text rule apparently reads the render.
- **Numbers worth keeping**
  - 16 implemented rules. No evaluation numbers in the repository.

#### "Linting for Visualization" paper (McNutt & Kindlmann 2018). Not read; only the repository and others' citations of it. Lo & Qu say its rules derive from algebraic visualization design — [Lo & Qu 2024, Sect. 1.2](https://arxiv.org/html/2407.17291).

#### VizLinter (Chen et al., VIS 2021 / TVCG 2022)
- **Design standards it sets**
  - 41 rules refined from Draco's constraints, in four issue types — [VizLinter, Sect. 2.1](https://arxiv.org/html/2108.10299):
    - I1: field–channel incompatibility (wrong type, channel or aggregation)
    - I2: conflicts across channels (the same channel used twice; the same column on both axes)
    - I3: channel–mark incompatibility (e.g., size on non-point marks)
    - I4: typos
  - Readability and aesthetic problems are deliberately excluded: missing titles or annotations, colour misuse, dual axes, legends — [Sect. 2.1](https://arxiv.org/html/2108.10299).
  - A fixer picks repairs by linear programming, using GraphScape transition costs — [abstract and Sect. 3.2](https://arxiv.org/html/2108.10299).
- **Checks a skill could enforce**
  - [CODE] All 41 rules run on a Vega-Lite spec. Python package `vega-lite-linter` (needs clingo) — [GitHub idvxlab/vega-lite-linter, seen via search](https://github.com/idvxlab/vega-lite-linter).
  - One example rule: no more than 20 categorical colours.
- **Numbers worth keeping**
  - User study, 20 participants: 97.7 s on average to find and fix the errors in a chart; overall correction rate 77% — [Sect. 5.2.1](https://arxiv.org/html/2108.10299).
  - Correction rate by type: I1 75.2%, I2 70.8%, I3 82.5%, I4 90% — [Sect. 5.2.1](https://arxiv.org/html/2108.10299).
  - Only 4 of 20 participants fixed the too-many-colours violation — [Sect. 5.2.1](https://arxiv.org/html/2108.10299).

#### VisuaLint (Hopkins, Correll & Satyanarayan, EuroVis 2020)
- **Design standards it sets**
  - Flags chart-construction errors in place, by sketchily re-rendering the faulty element like a spell-checker squiggle — [VisuaLint abstract and Sect. 3](https://vis.csail.mit.edu/pubs/visualint.pdf).
  - Error types: inexpressive size encoding of negative values, dual axes with differing scale rates, perceptually ineffective colours, missing legends, and truncated axes (bars not starting at zero) — [Fig. 4 and Sect. 3](https://vis.csail.mit.edu/pubs/visualint.pdf).
- **Checks a skill could enforce**
  - Heuristics read both the parsed Vega-Lite spec and the rendered SVG — [Sect. 3](https://vis.csail.mit.edu/pubs/visualint.pdf):
    - [CODE] Colour pairs whose CIELAB difference falls below about ΔE 2.0 (the just-noticeable difference) are flagged.
    - [CODE] Dual axes: find the two y-axes, extract tick labels, and compare their rates of change.
    - [CODE] Truncated axes and missing legends: read from the SVG.
    - [CODE] Negative values in a size-encoded field: read from the spec.
- **Numbers worth keeping**
  - Crowdsourced study, N = 62 — [Sect. 4–5](https://vis.csail.mit.edu/pubs/visualint.pdf).
  - Before any intervention, lay participants identified only 11.15% of errors (95% CI 0.09–0.13).
  - Text lints and VisuaLint-plus-text roughly doubled identification. VisuaLint alone improved it by about 1.5× — [Sect. 5](https://vis.csail.mit.edu/pubs/visualint.pdf).
  - This is direct evidence that an untrained human fresh reader misses most construction errors.

#### Algebraic visualization design (Kindlmann & Scheidegger, TVCG 2014)
- **Design standards it sets**
  - Three principles — [AVD, Sect. 2 and Table 1](https://vis.cs.ucdavis.edu/vis2014papers/TVCG/papers/2181_20tvcg12-kindlmann-2346325.pdf):
    - **Representation invariance.** Changing only the data's representation must not change the chart; a violation is a *hallucinator*.
    - **Unambiguous data depiction.** Changing the data must change the chart; data changes that are invisible are *confusers*.
    - **Visual–data correspondence.** Important data changes should produce noticeable, analogous visual changes. Failing that is a *jumbler*; an obvious visual change from an unimportant data change is a *misleader*.
- **Checks a skill could enforce**
  - [CODE + render] Each principle is a metamorphic test: apply a data transformation α, re-render, and measure the visual change ω.
    - Invariance: shuffle rows or reorder categories with no semantic order. The render should be unchanged.
    - Unambiguity: perturb a value by a meaningful amount. The render must change visibly.
- **Numbers worth keeping**
  - None; this is a conceptual framework.

#### Surfacing visualization mirages (McNutt, Kindlmann & Correll, CHI 2020)
- **Design standards it sets**
  - Defines mirages: errors anywhere in the analysis pipeline that lead to untrue or unwarranted conclusions — [Mirages, Sect. 2–3](https://arxiv.org/html/2001.02316).
  - Proposes metamorphic testing of the data–chart relationship — [Sect. 5](https://arxiv.org/html/2001.02316).
- **Checks a skill could enforce**
  - Four tests, all with a [CODE]-defined pass condition — [Sects. 5.2.1–5.2.4](https://arxiv.org/html/2001.02316):
    - **Shuffle:** permute the row order, re-render and pixel-diff. Detects overplotting whose look depends on draw order.
    - **Bootstrap:** resample the rows inside each bar and check the bar order holds in a large fraction of runs.
    - **Contract records:** subsample every bar down to the smallest bar's record count and check the order holds.
    - **Randomize:** permute the value–category assignments. If the chart barely changes, the visible pattern is not robust.
- **Numbers worth keeping**
  - The simulation used two Gaussian groups (n = 50, μ = 50, σ = 10 each) drawn as a bar chart of means. Parameters were varied to see which test detects which data error — [Sect. 5.3](https://arxiv.org/html/2001.02316).
  - The paper's claim is that metamorphic tests "reliably" flagged mirages across chart types — [abstract](https://arxiv.org/html/2001.02316).

#### Misviz rule-based linter (Tonglet et al., arXiv Aug 2025; recent)
- **What it measures**
  - Misviz: 2,604 real-world charts labelled with 12 misleader types. Misviz-synth: 57,665 matplotlib charts built from real tables — [Misviz, Sect. 1](https://arxiv.org/html/2508.21675).
- **Checks a skill could enforce**
  - [CODE] Six rules over axis metadata — [Sect. 5.1](https://arxiv.org/html/2508.21675):
    - truncated axis
    - inverted axis
    - dual axis
    - inconsistent tick intervals
    - inconsistent bin sizes
    - inappropriate item order (this one and bin sizes can also be checked from the data table)
  - Misleaders that need visual interpretation or context, such as misrepresentation or inappropriate axis range, are out of the linter's reach — [Sect. 5.1](https://arxiv.org/html/2508.21675).
- **Numbers worth keeping** (Table 2, %)
  - On Misviz-synth, with ground-truth axis metadata, the linter reaches precision 99.7, recall 52.2, F1 69.4 and exact match 51.4 — [Table 2](https://arxiv.org/html/2508.21675).
  - With axis metadata extracted by a fine-tuned DePlot, synthetic results stay close (precision 98.7, F1 67.9).
  - On real-world Misviz, the same pipeline drops to accuracy 36.5, precision 63.1, recall 20.4, F1 36.1 and exact match 6.6. Axis extraction does not generalize — [Table 2 and Sect. 5.4](https://arxiv.org/html/2508.21675).
  - The authors' conclusion: rule linters suit settings where axis metadata is available, such as helping designers catch unintended misleaders. MLLMs suit image-only charts found online — [Sect. 5.4](https://arxiv.org/html/2508.21675).

#### LLMs as rule validators over Vega-Lite specs (arXiv 2602.20137, Feb 2026; recent)
- **What it measures**
  - Can an LLM detect Draco-defined design problems directly from a Vega-Lite spec plus up to 50 data rows? 2,000 synthetic specs, labelled by Draco's solver and balanced across problem types with a KL-divergence filter — [Sect. 3](https://arxiv.org/html/2602.20137).
- **Checks a skill could enforce**
  - [CODE] Where a rule can be stated formally, run it as code. In this test, small local models were weak validators.
- **Numbers worth keeping**
  - Global mean F1 — [Table 1](https://arxiv.org/html/2602.20137):

    | Model | Global mean F1 |
    |---|---|
    | GPT-OSS-20B | 0.68 |
    | Gemma3-27B | 0.23 |
    | Gemma3-4B | 0.14 |
    | Llama3.1-8B | 0.12 |
    | Llama3.2-3B | 0.07 |

  - Rewriting the ASP rules in plain language raised Gemma3-4B from 0.058 to 0.145 F1, and Llama3.2-3B from 0.073 to 0.082 — [Sect. 4](https://arxiv.org/html/2602.20137).
  - Output-format adherence: 0.65 for Llama3.1-8B; 0.98–1.00 for Gemma and GPT-OSS — [Sect. 4](https://arxiv.org/html/2602.20137).
  - Only open-weight models up to 27B were tested; no frontier models.

#### De-rendering and repairing charts with VLMs (arXiv 2602.20291, Feb 2026; recent)
- **Design standards it sets**
  - Pipeline: de-render a chart image to Python code with ChartCoder, ask an LLM (GPT-OSS-20B) to list visual design issues one per line, let the user pick fixes, then re-render and re-analyse — [Sect. 3](https://arxiv.org/html/2602.20291).
- **Checks a skill could enforce**
  - [RENDER+LOOK → code] Critiquing the code that produces a chart, rather than the pixels, is an option when the agent already has the code.
- **Numbers worth keeping**
  - The evaluation clusters recommendations for 1,000 Chart2Code images. It reports no accuracy figure — [Sect. 4](https://arxiv.org/html/2602.20291).

### Inferences
- An agent that writes its own chart code always has ground-truth spec, data and axis metadata. That puts it in the regime where rule linters are near-perfect in precision (Misviz 99.7%). The hard part, extracting metadata from pixels, never arises.
- Linters' blind spots are consistent across sources:
  - readability: titles, label overlap, crowding
  - context-dependent misleaders: axis range, cherry-picking
  - aesthetics

  These need either geometry checks or a look step.
- Metamorphic tests are the only automated way found to check that a pattern is not an artefact (draw order, sampling noise). None of the agent skills reviewed in Section 5 use them.

### Gaps
- I did not read the McNutt & Kindlmann paper itself, GeoLinter, or the vega-lite-linter code.
- No study measured how often each lint rule fires on LLM-generated charts in the wild. VisEval's error typology (Section 3) comes closest.

---

## 3. LLM and agent chart generation: benchmarks, failure modes, and whether render-and-look helps

### Takeaway
Failure modes are consistent across benchmarks:
- crashing or blank code
- wrong data or aggregation
- wrong chart type or channel mapping (worse with three channels: stacked, grouped)
- missing or wrong legends
- sorting errors
- readability defects: overflowing or overlapping text, float ticks for integer counts, inverted axes, typos

Render-and-look loops reliably add a few points to a dozen on benchmark scores for strong models:
- MatPlotAgent visual feedback: +7.7 (GPT-4)
- ChartMimic self-reflection: +3.6 (GPT-4o)
- METAL visual critique: +3.1
- CoDA: +3.9 from 1 to 3 iterations, then flat

The same loops hurt weak models (−5 to −7 for small InternVL2). Nearly all gains are judged by a GPT-4V or GPT-4o judge against a reference chart. They measure fidelity to a target, not design excellence.

### Cited Findings

#### nvBench (Luo et al. 2021), read only through VisEval's account, and nvBench 2.0 (arXiv 2025)
- **What it measures**
  - nvBench: 7,247 visualizations and 25,750 (NL, VIS) pairs from 153 databases. VisEval found some queries ambiguous, irrational or duplicated, and some ground truth wrong — [VisEval, Sect. 3.1](https://arxiv.org/html/2407.00981).
  - nvBench 2.0: 7,878 ambiguous queries and 24,076 valid visualizations from 780 tables across 153 domains. Ambiguity is injected in a controlled way, so one query has several valid charts traceable through step-wise reasoning — [nvBench 2.0 abstract](https://arxiv.org/html/2503.12880).
- **Checks a skill could enforce**
  - [CODE/FRESH READER] When the request is ambiguous, record the interpretation chosen (fields, aggregation, chart type) before plotting, so that a checker can verify against it.
- **Numbers worth keeping**
  - The dataset sizes above. The nvBench 2.0 model results were not read.

#### VisEval (Chen et al., VIS 2024 / TVCG 2025). The key source for "what should be code vs model"
- **What it measures**
  - 2,524 queries over 146 databases (1,150 distinct visualizations), cleaned from nvBench — [Sect. 3.1](https://arxiv.org/html/2407.00981).
  - Three checkers — [Sects. 3.2.1–3.2.3](https://arxiv.org/html/2407.00981):
    1. **Validity.** Execute in a sandbox, then a surface check that plotting code actually renders.
    2. **Legality.** Deconstruct the rendered SVG via matplotlib's element ids to extract chart type, data, axes and legend, then compare chart type, data and sort order with ground truth plus meta-information.
    3. **Readability.** GPT-4V gives a 1–5 score, helped by a layout check and a scale-and-ticks check.
- **Checks a skill could enforce**
  - [CODE] Execute and confirm a figure was produced.
  - [CODE] Parse the SVG to confirm the plotted values, order and chart type match the intended spec.
  - [CODE] Layout. GPT-4V was not accurate enough at overflow and overlap: it missed partly clipped words and inferred whole words from fragments. VisEval instead measured canvas and element boxes from the SVG in a simulated browser — [Sect. 3.2.3, "Layout Check"](https://arxiv.org/html/2407.00981).
  - [HYBRID] Scale and ticks. GPT-4V hallucinated integer ticks as floats, so the extracted tick values are fed into its prompt — [Sect. 3.2.3](https://arxiv.org/html/2407.00981).
  - [RENDER+LOOK] Overall readability (titles, labels, colours). The prompt tells the model to ignore data and sort order, which code has already checked, because it otherwise distrusts correct sorting — [Sect. 3.2.3](https://arxiv.org/html/2407.00981).
- **Numbers worth keeping**
  - Preliminary study: 300 nvBench queries, outputs from 4 LLMs, reviewed by 4 experts. It produced the defect classes I1 (invalid code), I2 (illegal chart) and I3 (low readability) — [Sect. 2.2](https://arxiv.org/html/2407.00981).
  - Evaluator quality, on 100 charts rated by 3 experts — [Sect. 3.3, Table 1](https://arxiv.org/html/2407.00981):
    - Layout check accuracy 100%. Scale-and-ticks check 99%, or 92% without the extracted ticks.
    - Readability score vs mean expert rating: Spearman 0.843. Expert pairs average 0.782.
    - Ablation (Spearman): without the scale-and-ticks check 0.732; without the layout check 0.675; without both 0.507.
  - Main results, matplotlib (invalid / illegal / pass / readability / quality) — [Table 2](https://arxiv.org/html/2407.00981):

    | Model | Invalid | Illegal | Pass | Readability | Quality |
    |---|---|---|---|---|---|
    | GPT-4 | 3.29% | 21.44% | 75.27% | 3.80 | 2.89 |
    | GPT-3.5 | 8.79% | 29.42% | 61.79% | 3.52 | 2.21 |
    | Gemini-Pro | 14.35% | 34.06% | 51.59% | 3.95 | 2.06 |
    | CodeLlama-7B | 42.95% | 28.88% | 28.17% | 3.87 | 1.11 |

  - Seaborn raised GPT-4's invalid rate to 25.41% — [Table 2](https://arxiv.org/html/2407.00981).
  - Charts needing three visual channels (stacked bars, grouped lines, grouped scatters) scored lower than their two-channel versions. Quality fell as query hardness rose — [Sect. 4.2, Fig. 8](https://arxiv.org/html/2407.00981).
  - Typical errors — [Sect. 4.2.1, Fig. 10](https://arxiv.org/html/2407.00981):
    - wrong or non-existent APIs; missing imports; hallucinated columns
    - data-understanding errors (e.g., double counting duplicate rows)
    - wrong chart type, including overlapped bars
    - wrong visual mapping; missing or incorrect legends
    - wrong sort key
    - decimal years; inverted y-axis; overflowing axis title; typos in labels
  - Earlier systems, single-table queries, GPT-3.5, matplotlib — [Table 3](https://arxiv.org/html/2407.00981):

    | System | Pass rate | Readability | Quality |
    |---|---|---|---|
    | CoML4VIS | 67.55% | 3.54 | 2.43 |
    | LIDA | 67.77% | 2.79 | 1.90 |
    | Chat2VIS | 69.93% | 3.10 | 2.17 |

#### LIDA (Dibia, ACL 2023 demo)
- **Design standards it sets**
  - Four-stage pipeline: summarizer, goal explorer, grammar-agnostic visualization generator, infographer.
  - It includes a self-evaluation and repair module: an LLM scores the generated *code* — [LIDA, Sect. 3–4](https://arxiv.org/pdf/2303.02927).
- **Checks a skill could enforce**
  - SEVQ: GPT-4 scores the generated code 1–10 on six dimensions (code accuracy, data transformation, goal compliance, visualization type, data encoding, aesthetics) — [Sect. 4.1.2](https://arxiv.org/pdf/2303.02927).
  - It never looks at the render. VisEval reports that this kind of code-only LLM scoring "yielded limited success" — [VisEval, Sect. 2.2](https://arxiv.org/html/2407.00981).
- **Numbers worth keeping**
  - Visualization error rate (share of generated charts whose code fails) = 3.5% with one try per step — [Sect. 4.1.1 and results](https://arxiv.org/pdf/2303.02927).
  - The author notes errors could be driven toward zero by repeated self-repair — [results, footnote](https://arxiv.org/pdf/2303.02927).

#### MatPlotAgent and MatPlotBench (Yang et al., ACL Findings 2024)
- **What it measures**
  - 100 human-verified cases (Matplotlib gallery and OriginLab). GPT-4V scores each output 0–100 against a ground-truth figure — [Sects. 3.1–3.2](https://arxiv.org/html/2402.11453).
- **Checks a skill could enforce**
  - [RENDER+LOOK] A "visual agent" sees the draft (not the reference) and suggests fixes. Its guiding principles include checking the figure matches the data and improving colours and labels — [Sect. 4.3](https://arxiv.org/html/2402.11453).
  - In one case, jumbled text in the figure was fixed by visual feedback — [Sect. 5.4](https://arxiv.org/html/2402.11453).
- **Numbers worth keeping**
  - GPT-4V judge vs human scores: Pearson r = 0.876 on GPT-4 outputs and 0.836 on GPT-3.5 outputs — [Sect. 3.2](https://arxiv.org/html/2402.11453).
  - Ablation (direct → full agent → full agent without visual feedback) — [Table 4](https://arxiv.org/html/2402.11453):
    - GPT-4: 48.86 → 61.16 → 53.44. Visual feedback alone is worth +7.72.
    - GPT-3.5: 38.03 → 47.51 → 41.57, worth +5.94.
  - With Gemini Pro Vision as the visual agent: GPT-4 56.73 (+7.87 over direct) and GPT-3.5 43.48 (+5.45) — [Table 2](https://arxiv.org/html/2402.11453).
  - Zero-shot chain of thought hurt GPT-4 (45.42) — [Sect. 5.2](https://arxiv.org/html/2402.11453).
  - Qwen-Agent visualization subset — [Sect. 5.3](https://arxiv.org/html/2402.11453):
    - Hard: 72.62 with visual feedback vs 66.67 without.
    - Easy: 68.35 vs 65.82.

#### PlotGen (Goswami et al., arXiv 2025)
- **Design standards it sets**
  - Three GPT-4V feedback agents run in sequence, each looping until satisfied or out of tries — [Sect. 3](https://arxiv.org/html/2502.00988):
    1. **Numeric:** de-renders the plot back to data and compares it with the source.
    2. **Lexical:** checks titles, tick labels, axis names and legend text.
    3. **Visual:** checks colours, layout and aesthetics.
- **Checks a skill could enforce**
  - [RENDER+LOOK] The same three angles. In a code-owning agent, the numeric and lexical checks can be [CODE] (compare the artists' data and text with the source) instead of model de-rendering (my inference).
- **Numbers worth keeping**
  - MatPlotBench scores, all LLM-judged — [Table 1](https://arxiv.org/html/2502.00988):

    | Method | GPT-4 | GPT-3.5 | Magicoder-6.7B | WizardCoder-33B |
    |---|---|---|---|---|
    | Direct | 48.86 | 38.03 | 38.49 | 36.94 |
    | MatPlotAgent | 61.16 | 47.51 | 51.70 | 45.96 |
    | PlotGen | 65.67 | 53.25 | 57.13 | 48.82 |

  - Ablation: removing the visual agent costs 10–15%; removing the lexical agent costs 5–7% — [Sect. 5](https://arxiv.org/html/2502.00988).
  - User check (5 people, 200 requests): 40.5% completely accurate, 24.5% somewhat accurate, 10.6% completely inaccurate — [Sect. 5](https://arxiv.org/html/2502.00988).
  - The abstract claims 4–6% over baselines; the conclusion claims 10–12%. The paper is internally inconsistent.

#### ChartMimic (Shi et al., ICLR 2025)
- **What it measures**
  - Chart-to-code reproduction of 4,800 human-curated (figure, instruction, code) triplets from scientific papers — [Sect. 1, 2.2](https://arxiv.org/html/2406.09961).
  - Scores — [Sect. 2.4](https://arxiv.org/html/2406.09961):
    - **High-level:** a GPT-4o similarity score.
    - **Low-level:** text, layout, type and colour F1s, logged during code execution.
    - CLIP similarity was rejected because it could not tell chart types apart.
- **Checks a skill could enforce**
  - [CODE] Logging what the plotting calls actually drew (text, chart type, colours, layout) gives the more human-aligned signal.
- **Numbers worth keeping**
  - Correlation with humans (1,200 charts, 3 raters each): low-level metric r = 0.768; GPT-4o score r = 0.704 — [Sect. 4.3, Table 6](https://arxiv.org/html/2406.09961).
  - Self-reflection, i.e. feeding the rendered chart back for revision — [Sect. 4.2, Table 5](https://arxiv.org/html/2406.09961):
    - GPT-4o overall 81.2 → 84.8 (text 81.5→86.6, layout 89.8→93.7, type 77.3→81.1, colour 67.2→68.2).
    - InternVL2-76B 58.5 → 61.1.
    - InternVL2-8B 36.6 → 31.1, and InternVL2-2B 23.5 → 16.9 (worse).
  - Hint-enhanced and scaffold prompting reduced scores — [Table 5](https://arxiv.org/html/2406.09961).
  - GPT-4o error analysis — [Sect. 4.4](https://arxiv.org/html/2406.09961):
    - code errors mostly data-dimension mismatches
    - text errors mostly missing or extraneous text
    - type confusion (violin vs box)
    - colours "similar" but not exact

#### Plot2Code (Wu et al., 2024). Abstract and intro read
- **What it measures**
  - 132 matplotlib gallery plots. Metrics: code pass rate, text-match ratio and a GPT-4V overall rating — [abstract](https://arxiv.org/html/2405.07990).
- **Numbers worth keeping**
  - Most of 14 MLLMs struggle with text-dense plots and lean on the text instruction — [abstract](https://arxiv.org/html/2405.07990).

#### METAL (arXiv Feb 2025)
- **Design standards it sets**
  - Four agents in a loop: generation, visual critique, code critique and revision — [Sect. 3](https://arxiv.org/html/2502.17651).
- **Checks a skill could enforce**
  - [RENDER+LOOK] and [CODE review] kept separate. Separate visual and code critiques beat a single merged critique.
- **Numbers worth keeping**
  - ChartMimic, average F1 — [Table 1](https://arxiv.org/html/2502.17651):
    - GPT-4o: direct 81.26; best-of-5 82.32; hint-enhanced 81.12; METAL (n = 5) 86.46.
    - LLaMA-3.2-11B: direct 40.45 → METAL 51.78.
  - Ablation with GPT-4o — [Sect. 4.3](https://arxiv.org/html/2502.17651):
    - visual critique only: 84.31
    - code critique only: 82.96
    - merged single critic: lowest of the variants
    - Separate critics beat the single critic by 5.6%.
  - Performance rises near-linearly with the log of compute budget — [Fig. 3](https://arxiv.org/html/2502.17651).

#### CoDA (arXiv Oct 2025; recent)
- **Design standards it sets**
  - Multi-agent pipeline: query analyzer with a global TODO list, data processor, visualization-mapping agent, example search, code generation, and a visual evaluator that loops — [Sect. 3](https://arxiv.org/html/2510.03194).
- **Numbers worth keeping**
  - Base model gemini-2.5-pro. Metrics: execution pass rate (EPR), LLM-judged visualization success rate (VSR) and overall score (OS) — [Table 2](https://arxiv.org/html/2510.03194):

    | Method | MatPlotBench EPR / VSR / OS | Qwen benchmark OS |
    |---|---|---|
    | CoDA | 99.0 / 79.8 / 79.5 | 89.0 |
    | MatPlotAgent | 97.0 / 56.7 / 55.0 | 65.0 |
    | CoML4VIS | 76.0 / 69.7 / 53.0 | 79.1 |
    | VisPath | 75.0 / 37.3 / 38.0 | 81.6 |

  - Iterations: OS 75.6 at 1, 79.5 at 3 (the default), 80.1 at 5 — little gain past 3 — [Sect. 5.1](https://arxiv.org/html/2510.03194).
  - Removing the global TODO list costs 4.4 OS; removing example search costs 3.5 — [Sects. 5.2–5.3](https://arxiv.org/html/2510.03194).
  - Cost per query: 32,095 input tokens, 18,124 output tokens and 14.8 LLM calls — [Sect. 4.7, Table 5](https://arxiv.org/html/2510.03194).

#### VisCoder and PandasPlotBench self-debug (arXiv Jun 2025)
- **What it measures**
  - Execution pass rate plus GPT-4o-judged task and visual scores against reference plots.
  - The older "incorrect code rate" counts blank or axes-only plots as successes — [Sect. 3](https://arxiv.org/html/2506.03930).
- **Checks a skill could enforce**
  - [CODE] Check that execution produced non-empty marks, not just that it did not crash.
  - [CODE] A runtime-error repair loop, at most 3 rounds.
- **Numbers worth keeping**
  - GPT-4o default → after self-debug (execution-error feedback only, no vision) — [Table 1](https://arxiv.org/html/2506.03930):

    | Library | Exec pass | Mean visual score | Mean task score |
    |---|---|---|---|
    | Matplotlib | 94.9 → 99.4 | 75 → 77 | 90 → 93 |
    | Seaborn | 83.4 → 92.6 | 65 → 69 | 78 → 84 |
    | Plotly | 77.7 → 97.7 | 55 → 68 | 68 → 84 |

  - Shallow errors get fixed; semantic ones persist. For VisCoder-7B: Seaborn AttributeErrors 15 → 2; Plotly ValueErrors 29 → 23; KeyErrors unchanged — [Sect. 5.2, Table 2](https://arxiv.org/html/2506.03930).
  - The model does not re-inspect the DataFrame while debugging.

#### AVA, autonomous visualization agents (Liu et al., EuroVis 2024)
- **Design standards it sets**
  - Visual perception, action planning and memory, used to tune visualization parameters in a closed loop: volume-rendering transfer functions, scatterplot opacity, dimension-reduction hyperparameters — [Sects. 5–6](https://arxiv.org/html/2312.04494).
- **Checks a skill could enforce**
  - [RENDER+LOOK] Feasible for gross properties such as "are clusters visible?" or "is the structure recognizable?". Not for counting.
- **Numbers worth keeping**
  - GPT-4V success rates — [Sect. 4, Tables 1–2](https://arxiv.org/html/2312.04494):

    | Task | Scatterplot | Parallel coordinates |
    |---|---|---|
    | Cluster present | 100% | 100% |
    | Cluster count | 60% | 20% |
    | Outlier present | 100% | 90% |
    | Outlier count | 60% | 80% |
    | Correlation | 100% | 20% |

  - Graphs: node count 50%, find node 100%, connectivity 70%, neighbours 10%.
  - The authors say this exploration is not rigorous.

#### VIS-Shepherd (arXiv Jun 2025)
- **What it measures**
  - Critique quality on LLM-generated charts. Defect categories come from 3 experts' analysis of 200 samples — [Table 1, Sect. 3.4](https://arxiv.org/html/2506.13326):
    - **Instruction compliance**
    - **Visual clarity:** incomplete, undersized, overlapping or overcrowded elements
    - **Semantic readability:** unclear meaning, e.g., no size legend or no legend title
    - **No defect:** offer preference suggestions only
- **Checks a skill could enforce**
  - [RENDER+LOOK] Ask the critic to check each defect category explicitly, and to name where the defect is, not just its type.
- **Numbers worth keeping**
  - 2.7k expert critiques (0.16k held out) from 10 trained annotators — [Sect. 3.4](https://arxiv.org/html/2506.13326).
  - The fine-tuned 7B critic lands between Llama-4-Maverick and GPT-4o, and beats Qwen-2.5-VL-72B — [Sect. 6.1](https://arxiv.org/html/2506.13326).
  - In a worked example, GPT-4o missed a truncated colour legend and offered minor suggestions instead — [Sect. 6.2, Fig. 5](https://arxiv.org/html/2506.13326).
  - Long critiques were not more accurate — [Sect. 6.2](https://arxiv.org/html/2506.13326).
  - Percentages appear only in Fig. 4, which I could not read as text.

#### Data Formulator 2 (Wang et al., 2024–2025). Abstract and intro read
- **Design standards it sets**
  - Mixes a GUI with natural language. AI does the data transformation; charts are Vega-Lite.
  - Users build charts incrementally, so each step can be checked against the previous one — [Df2 abstract and Sect. 1–2](https://arxiv.org/html/2408.16119).
- **Numbers worth keeping**
  - 8-participant user study — [abstract/intro](https://arxiv.org/html/2408.16119).

#### ChartGPT (Tian et al., TVCG 2024). Abstract only
- Targets abstract, under-specified chart requests through step-wise reasoning — [abstract](https://arxiv.org/html/2311.01920). No numbers read.

### Inferences
- The loop helps most when there is a concrete target to compare against: a reference chart (ChartMimic, METAL) or a detailed instruction (MatPlotBench). In an analysis agent, the stand-in target is the chart's stated intent: question, takeaway, fields and encodings. A skill should write that down before plotting (my inference, consistent with OpenAI's "chart contract"; Section 5).
- Execution-error loops (VisCoder) fix crashes but barely move visual quality on matplotlib (+2 visual points). A separate look step is needed for readability.
- Gains plateau after about 3 iterations (CoDA) and reverse for weak models (ChartMimic). A skill should cap the loop at 2–3 rounds.
- Nearly every reported gain is scored by a GPT-4V or GPT-4o judge, often the same family as the critic. MatPlotBench has only 100 cases. Read the effect sizes as directional.

### Gaps
- No paper I read measures render-and-look against human judgments of *design quality* (as opposed to fidelity to a reference) for open-ended analysis charts.
- Not read: ChartGPT and Chat2VIS results beyond VisEval's comparison; Data Formulator 1; nvBench 2.0 model results; Text2Vis; PandasPlotBench's own paper.

---

## 4. How reliably multimodal models read and critique charts

### Takeaway
Reading has improved fast. In 2024, GPT-4V sat around the 16th percentile of humans on VLAT. By 2026, frontier models score 80–94% on a modified VLAT and beat the published human rates on most items.

Critique has not kept pace:
- Models over-report problems on clean charts.
- They miss overflow, truncated legends and inverted colour ramps.
- They miscount ticks and marks, and mis-measure bar heights and pie slices.
- They inflate quality scores.
- Their encoding preferences diverge from perception experiments on summary tasks.

Models are reliable as readers that retrieve values and messages from standard charts, especially with labels. They are unreliable as open-ended "find the problems" judges.

### Cited Findings

#### Bendeck & Stasko (IEEE VIS 2024, TVCG), GPT-4V on VLAT, chart QA, deceptive designs and titles
- **What it measures**
  - GPT-4 with vision on: the 53-item VLAT; chart QA questions from Kim et al.; Pandey et al.-style deceptive chart pairs; and misaligned titles — [Sects. 3–7](https://faculty.cc.gatech.edu/~john.stasko/papers/vis24-llm.pdf).
- **Checks a skill could enforce**
  - [FRESH READER] Reading values from unlabeled marks is weak. Where values matter, add data labels or a table so the reader check measures the chart's message, not the model's eyesight.
  - [HYBRID] Never rely on a look step alone for colour-encoded comparisons. Check palette and legend mapping in code.
- **Numbers worth keeping**
  - VLAT score 19.67 with the guessing penalty, against a human mean of 28.82 (SD 8.16): about the 16th percentile — [Sect. 4.2](https://faculty.cc.gatech.edu/~john.stasko/papers/vis24-llm.pdf).
  - Of 9 omitted answers, 6 were "retrieve value" and 8 were on multi-colour charts (stacked bar, 100% stacked bar, stacked area, pie) — [Sect. 4.2](https://faculty.cc.gatech.edu/~john.stasko/papers/vis24-llm.pdf).
  - Chart QA "non-visual lookup": 13% accuracy without the data; nearly perfect with it — [Sect. 5](https://faculty.cc.gatech.edu/~john.stasko/papers/vis24-llm.pdf).
  - Deceptive designs — [Sect. 6](https://faculty.cc.gatech.edu/~john.stasko/papers/vis24-llm.pdf):
    - **Aspect-ratio distortion:** did not affect GPT-4, and it did not flag it.
    - **Truncated axis:** flagged when asked, yet GPT-4 was still swayed when drawing conclusions, even with data labels.
    - **Area-as-quantity:** flagged in both the deceptive and the control chart (a false positive).
    - **Inverted colour ramp:** not detected. Side by side, it hallucinated that the two maps' colouring was identical.

#### Li et al. 2024, "Visualization literacy of multimodal LLMs" (arXiv 2407.10996)
- **What it measures**
  - GPT-4o, Gemini Pro and Claude 3 Opus on VLAT and mini-VLAT — [Sects. 3–5](https://arxiv.org/html/2407.10996).
- **Numbers worth keeping**
  - Models beat humans at correlations, clusters and hierarchy (treemaps). Humans beat them by a wide margin at characterize-distribution, retrieve-value and find-extremum — [Sect. 5, Table 2 text](https://arxiv.org/html/2407.10996).
  - Colour–meaning confusion: on a 100% stacked bar of medals, GPT-4o read a brownish-gold segment as "gold" when the gold medals were drawn in orange. Recolouring helped but did not cure it (10 repeated runs) — [Sect. 5.2.1](https://arxiv.org/html/2407.10996).

#### Hong et al. 2025, "Do LLMs have visualization literacy?" (VIS 2025, arXiv 2501.16277)
- **What it measures**
  - GPT-4 and Gemini on a modified 53-item VLAT, with and without the visualization present — [abstract](https://arxiv.org/html/2501.16277).
- **Numbers worth keeping**
  - Both models fell below the general public and leaned on prior knowledge rather than the chart — [abstract](https://arxiv.org/html/2501.16277).
  - Pooled accuracy across conditions: 4,587 of 14,119 valid textual responses correct (32.49%) — [Appendix results](https://arxiv.org/html/2501.16277).
  - Hiding real-world context (decontextualized charts) raised accuracy from 30.90% to 41.96% — [results](https://arxiv.org/html/2501.16277).
  - Pilot: on simple bar charts without value labels, the models could not extract precise data in any of five attempts, gridlines or not — [Sect. 2/pilot](https://arxiv.org/html/2501.16277).

#### Pandey & Ottley 2025, VLAT and CALVI benchmark (EuroVis 2025, arXiv 2503.16632). Abstract-level read
- **Numbers worth keeping** — all from the [abstract](https://arxiv.org/html/2503.16632):
  - Best VLAT: Claude 67.9%.
  - Best on CALVI (misleading charts): only 30.0%.
  - Line charts 76–96%; hierarchy 80–100%; bubble charts 18.6–61.4%; anomaly detection 25–30%.
  - Gemini skipped 22.5% of questions vs 7–8% for the others.

#### Seto, Nguyen, Hong & Maciejewski 2026, "LLMs have visualization literacy: now what?" (arXiv 2606.15136, June 2026; most recent)
- **What it measures**
  - Claude Opus 4.5 (labelled Claude-4.5), GPT-5.2 Pro (GPT-5.2) and Gemini 3 Flash (Gemini-3) — [abstract](https://arxiv.org/html/2606.15136).
  - Tasks: the modified VLAT, prompting effects, and identifying misleading elements. The latter uses Chen et al.'s Misleading ChartQA benchmark (published 2026-03-08), plus "corrected" charts with the misleader removed — [Sects. 3–4](https://arxiv.org/html/2606.15136).
- **Checks a skill could enforce**
  - [FRESH READER] A frontier model can now read standard charts at or above human level. It is a credible proxy reader for "what does this chart say?".
  - [FRESH READER, not RENDER+LOOK] Do not ask an unprompted model "is this misleading?" and trust a yes. It flags misleaders on clean charts.
  - The authors point to a better use: cross-check the chart against the raw data to find data–visual discrepancies — [Sect. 5](https://arxiv.org/html/2606.15136).
- **Numbers worth keeping**
  - Base-prompt VLAT accuracy: Claude-4.5 79.94%, GPT-5.2 91.12%, Gemini-3 93.68% — [Sect. 3.3](https://arxiv.org/html/2606.15136).
  - Items where the model beat published human accuracy by more than 0.05: Claude 40/53, GPT 47/53, Gemini 47/53 — [Sect. 3.3.1](https://arxiv.org/html/2606.15136).
  - Few-shot and chain-of-thought prompting often hurt. Claude-4.5 fell to 57.27% with few-shot and 56.76% with CoT — [Sect. 3.3.5](https://arxiv.org/html/2606.15136).
  - Misleader identification: (2,855 misleading + 285 corrected charts) × 3 models = 9,420 trials — [Sect. 4](https://arxiv.org/html/2606.15136).
    - All models "hallucinated" misleaders, including on corrected charts.
    - Claude-4.5 hallucinated least (2,291 on misleading charts, 250 on corrected ones) and was the only model with a significantly positive coefficient for picking the right misleader — [Sects. 4.2.1–4.2.2](https://arxiv.org/html/2606.15136).
    - The most-hallucinated categories were "Small Size" and "Deceptive Labeling" — [Sect. 4.2.1](https://arxiv.org/html/2606.15136).
  - Experiment cost: GPT-5.2 about $1,169; Claude-4.5 about $554; Gemini-3 about $194 — [Sect. 5](https://arxiv.org/html/2606.15136).

#### Lo & Qu 2024, "How good (or bad) are LLMs at detecting misleading visualizations?" (VIS 2024, arXiv 2407.17291)
- **What it measures**
  - Multimodal LLMs (including GPT-4V and Copilot) prompted to find issues in misleading and valid charts. Three phases grew to 21 issue types — [Sects. 3–5](https://arxiv.org/html/2407.17291):
    - Phase 1: 30 misleading + 24 valid charts.
    - Phase 2: 30 + 12.
    - Phase 3: 63 + 12.
- **Checks a skill could enforce**
  - [RENDER+LOOK] If used, break detection into layers. Factual questions about chart type, axes, scale and encoding come first; issue questions second. Multi-round or "dynamic" chain-of-thought prompting gave more balanced results than one-shot JSON output — [Sect. 5](https://arxiv.org/html/2407.17291).
- **Numbers worth keeping**
  - Every phase showed high recall and low precision, meaning many false positives — [Table 1–3 captions](https://arxiv.org/html/2407.17291).
  - With a direct-JSON prompt, Copilot reported major issues in 74 of 75 test charts, calling only one chart valid — [Sect. 5](https://arxiv.org/html/2407.17291).
  - Models often asked for context (data source, concealed information), which helped catch fabricated data — [abstract](https://arxiv.org/html/2407.17291).
  - The table values themselves did not survive the HTML conversion.

#### Misviz MLLM baselines (Tonglet et al., arXiv Aug 2025)
- **Numbers worth keeping**
  - On 2,604 real-world charts, as % — [Table 2](https://arxiv.org/html/2508.21675):

    | Model | Accuracy | Precision | Recall | F1 | Exact match |
    |---|---|---|---|---|---|
    | GPT-4.1 | 84.1 | 84.5 | 94.3 | 79.6 | 53.6 |
    | o3 | 83.5 | 86.6 | 90.1 | 80.0 | 58.8 |

  - Most baselines favour recall over precision — [Sect. 5.4](https://arxiv.org/html/2508.21675).
  - GPT-4.1 error analysis (30 errors per dataset) — [Sect. 5.5, Table 3](https://arxiv.org/html/2508.21675):
    - About half came from misapplying misleader definitions: several lines read as "dual axis"; a pie labelled with absolute values read as "doesn't sum to 100".
    - Mis-measured pie slices and bar heights.
    - Missed inconsistent tick intervals on long axes.
    - Overwhelmed by composites of more than four charts.
    - Missed 3D effects.
  - Localization: Qwen2.5-VL-72B boxes overlapped the true misleader regions at only 13.1% IoU — [Sect. 5.6](https://arxiv.org/html/2508.21675).

#### DracoGPT (Wang, Gordon, Battle & Heer, TVCG 2025, arXiv 2408.06845)
- **What it measures**
  - Fits Draco weights to LLM rankings (DracoGPT-Rank) and LLM recommendations (DracoGPT-Recommend), then compares them with Kim et al.'s perception results — [Sects. 2–4](https://arxiv.org/html/2408.06845).
- **Checks a skill could enforce**
  - [CODE] Do not let the model's taste pick the encoding. Rank candidates with perception-derived costs (Draco-Learn or the APT ladder) and let the model explain the choice.
- **Numbers worth keeping**
  - Share of chart-pair answers matching Kim et al.'s labels: GPT-4-Turbo 63.54%, GPT-4 56.51%, GPT-3.5-Turbo 9.98% — [Sect. 3.5](https://arxiv.org/html/2408.06845).
  - Chart-cost correlations with Kim et al.'s Draco model — [Sect. 4.4.3](https://arxiv.org/html/2408.06845):
    - pooled: r = 0.36 (Rank) and 0.40 (Recommend)
    - value tasks: 0.69 and 0.67
    - summary tasks: −0.18 and −0.32, not significant
  - GPT-4-Turbo agrees with itself more than with experiments: Rank vs Recommend r = 0.70; Vega-Lite vs Altair r = 0.99 — [Sect. 4.4.3](https://arxiv.org/html/2408.06845).
  - It occasionally recommends charts that leave position channels unused while using colour or shape — [Sect. 4.4.1](https://arxiv.org/html/2408.06845).
  - Scope: all of Kim et al.'s stimuli are scatterplots with two quantitative fields and one nominal field — [Sect. 5](https://arxiv.org/html/2408.06845).

#### VisJudge-Bench (arXiv Oct 2025; recent)
- **What it measures**
  - 3,090 expert-scored real-world samples (single charts, multi-chart figures, dashboards) on fidelity, expressiveness and aesthetics. 12 MLLMs tested, including GPT-5 — [Sects. 1, 3, 5.2](https://arxiv.org/html/2510.22373).
- **Checks a skill could enforce**
  - Do not use a 1–5 model "quality score" as a gate. Scores are inflated and weakly correlated with experts, especially on aesthetics and dashboards.
- **Numbers worth keeping**
  - Aesthetic sub-dimensions: model–human correlations only 0.177–0.408, average MAE about 0.755 — [Sect. 5.2.1](https://arxiv.org/html/2510.22373).
  - Mean scores against the human mean of 3.13 — [Sect. 5.2.2](https://arxiv.org/html/2510.22373):
    - Qwen2.5-VL-7B 3.89; Claude-3.5-Sonnet 3.87; Gemini-2.0-Flash 3.64; Claude-4-Sonnet 3.56; GPT-4o 3.53; GPT-5 3.36 (all inflated)
    - Gemini-2.5-Pro 3.02 (conservative)
  - Dashboards: GPT-5 and Claude-3.5 correlated negatively with experts on data fidelity (−0.013 and −0.031) — [Sect. 5.2.3](https://arxiv.org/html/2510.22373).
  - A fine-tuned 7B "VisJudge" reaches MAE 0.421 and correlation 0.687, a 23.9% MAE cut relative to GPT-5 — [Sect. 5.2.1](https://arxiv.org/html/2510.22373).

#### The Visualization JUDGE (Berger & Liu, arXiv 2410.04280). Position paper
- **Design standards it sets**
  - Frames multimodal models as judges: input (image), judgment (against user goals), ruling (update signal).
  - Argues that language-only critique assumes the model can imagine the rendered chart, so the model should "see" the combined effect of data and spec — [Sects. 2, 4](https://arxiv.org/html/2410.04280).
- **Numbers worth keeping**
  - None (conceptual).

#### CharXiv (Wang et al., NeurIPS 2024), where models misread real charts
- **Numbers worth keeping**
  - 2,323 arXiv charts. Reasoning questions: GPT-4o 47.1%, best open model 29.2%, humans 80.5% — [abstract](https://arxiv.org/html/2406.18521).
  - On descriptive questions, GPT-4o is 7.65 points behind humans — [Sect. 4.2](https://arxiv.org/html/2406.18521).
  - Counting labelled ticks: humans 92.86%, GPT-4o 59.82%, best open model 5.80%. 20 of 24 models scored below 10% — [Sect. 4.3](https://arxiv.org/html/2406.18521).
  - Slight changes to charts or questions dropped older benchmarks' scores by up to 34.5% — [abstract](https://arxiv.org/html/2406.18521).

### Inferences
- **Models catch:** chart type, titles and labels (OCR is strong), trends, clusters, correlations, hierarchy, obviously truncated bar axes when asked, missing legends, some overplotting.
- **Models miss or get wrong:**
  - partial text overflow and clipping (VisEval)
  - integer ticks read as floats (VisEval)
  - tick and mark counts (CharXiv, AVA)
  - exact values without labels (Bendeck, Hong)
  - colour-legend mapping on multi-colour charts (Bendeck, Li)
  - inverted colour ramps (Bendeck)
  - aspect-ratio distortion (Bendeck)
  - truncated legends (VIS-Shepherd example)
  - inconsistent tick spacing (Misviz)
  - 3D effects (Misviz)
  - encoding-size measurement (Misviz)
- **Biases to design around:** over-reporting on clean charts (Lo & Qu, Seto 2026, Bendeck's area example) and inflated quality scores (VisJudge). An "any problems?" prompt will nearly always return problems. The look step needs a closed checklist of questions with code-supplied facts, and its findings should be confirmed by code where possible.

### Gaps
- Pandey & Ottley's per-task tables and model versions, and Charts-of-Thought, were not read beyond abstracts.
- No source compared a "fresh reader" (no access to code or intent) with a "self-critic" (has the code) on the same charts. The case for a fresh reader rests on inference from the bias findings above.

---

## 5. Existing agent skills and prompt packs for charts

### Takeaway
Public chart skills are mostly selection tables plus style rules plus checklists:
- **Tufte VDQI plugin:** a rubric-heavy critique and Tufte-genre SVG scripts.
- **lieflat-charts:** template-locked, opinionated, with a refusal list and a 14-item self-check.
- **K-Dense:** scientific integrity guardrails plus metadata and palette audit scripts.
- **Anthropic's data plugin:** a compact selection table and checklists, with no instruction to inspect the render.
- **OpenAI's plugins:** the most process-heavy. A pre-code "chart contract", data-sufficiency thresholds, a QA bar, screenshot-test guidance, and "inspect in the final context".

None ships a programmatic overlap or clipping checker, a plotted-data-versus-source check, metamorphic robustness tests, or a fresh-reader comprehension test. None warns that model critique over-reports and misses overflow.

### Cited Findings

#### gnurio/tufte-vdqi-plugin: `tufte-critique` and `tufte-chart` (367 stars; last push 2026-07-23)
- **Design standards it sets**
  - `tufte-chart` build checklist, B1–B7 — [skills/tufte-chart/SKILL.md](https://github.com/gnurio/tufte-vdqi-plugin/blob/main/skills/tufte-chart/SKILL.md):
    - bars from zero; no area or volume for one-dimensional quantities
    - range-frame axes
    - direct labels and no legend
    - minimal ink: no grid, box, 3D, shadows or gradients
    - one encoding per datum
    - small multiples for many series
    - deflate money series to real terms
  - Also: about 1.5:1 wider than tall; serif type; no red-vs-green contrast; inert SVG (no scripts).
  - Pick the Tufte genre from the data shape. For 20 or fewer numbers, prefer a table.
  - A "multi-render" rule draws two alternatives side by side for shapes with more than one good answer.
  - `tufte-critique` — [skills/tufte-critique/SKILL.md](https://github.com/gnurio/tufte-vdqi-plugin/blob/main/skills/tufte-critique/SKILL.md):
    - Scores nine weighted criteria: integrity 3×, proportionality 2×, data-ink 2×, typography 0.5×, others 1×.
    - Computes a lie factor (acceptable 0.95–1.05) and names chartjunk types (moiré, dreaded grid, duck, decoration).
    - A "default-challenge" rule: if the top choice is the chart an unprompted model would pick (line, bar, dot, scatter, pie), justify it or switch to a second-line genre.
    - Permits a "clean bill" for sound charts.
  - Principles are sourced to VDQI page numbers — [references/tufte-principles.md](https://github.com/gnurio/tufte-vdqi-plugin/blob/main/skills/tufte-chart/references/tufte-principles.md).
- **Checks a skill could enforce** (what it runs)
  - [CODE] Bundled stdlib scripts emit SVG for four genres. `wrap_html.py` refuses SVG with active content. `deflate.py` refuses to guess missing CPI values.
  - [FRESH READER-ish] The critique step is model judgment against the rubric, given a "description (or image, or file)".
  - What it leaves out:
    - no instruction to render and inspect for overlap or clipping
    - no data-fidelity check
    - no colour-vision simulation
    - no accessibility or alt text
    - a fixed Tufte aesthetic: never a legend, serif type
- **Numbers worth keeping**
  - Rubric weights and the lie-factor band above. No evaluation of the skill.

#### larashero3-dotcom/lieflat-charts (7,093 stars; last push 2026-11-12; SKILL.md in Chinese, about 39.5 KB)
- **Design standards it sets** — [SKILL.md](https://github.com/larashero3-dotcom/lieflat-charts/blob/main/SKILL.md)
  - Every chart must come from the repo's gallery templates. Candidates are scanned in a fixed order: main templates first, fallbacks only with a written reason.
  - Choose by data shape, and compare at least 3 candidates with reasons for rejection.
  - One chart carries one conclusion; at most 6 charts per page.
  - Mono (grey ladder) palette by default; "lightness is data".
  - Titles state a conclusion, not a chart type.
  - Bar charts never break the axis. Three honest alternatives are offered for extreme values.
  - Area encodings use `sqrt` for radii.
  - Minimum SVG font: 6.5 px on a half-width card, 5.5 px full width. Text that doesn't fit goes to hover; never shrink it.
  - Demo data is deterministic, no `Math.random`.
  - "When to say no" — [Sect. 7](https://github.com/larashero3-dotcom/lieflat-charts/blob/main/SKILL.md). Refuse:
    - broken-axis bars
    - glow, glassmorphism or 3D
    - multiple hues for a single series
    - colour for more than 6 categories
    - auto-maps without an explicit request
- **Checks a skill could enforce**
  - 14-item pre-delivery self-check — [Sect. 8](https://github.com/larashero3-dotcom/lieflat-charts/blob/main/SKILL.md):
    - value–visual proportionality (sqrt? no broken axis?)
    - palette discipline
    - label overlap, with forced minimum spacing for neighbouring peak labels
    - minimum font size
    - deterministic data
    - reveal animation and reduced-motion handling
    - `node --check` syntax pass on extracted scripts [CODE]
    - card has all four parts, with a conclusion title
    - subtitle explains the legend
    - candidate audit recorded
    - template-fidelity questions
  - Most items are self-questions with no stated mechanism. In the sections I read, I saw no screenshot or render-inspection step.
- **Numbers worth keeping**
  - The thresholds above: 6.5 / 5.5 px, 6 charts per page, more than 6 categories means no colour, at least 3 candidates.

#### K-Dense-AI/scientific-agent-skills: `matplotlib` and `scientific-visualization` (59,895 stars; pushed 2026-12-07)
- **Design standards it sets**
  - `scientific-visualization` guardrails — [skills/scientific-visualization/SKILL.md](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-visualization/SKILL.md):
    - never alter, hide or invent data
    - don't silently connect missing observations
    - don't tune axes or dual axes to exaggerate
    - treat interactive and static outputs as separate deliverables
  - Honest-encoding checks: bars include zero; uncertainty named with n; missing vs zero vs censored; scale area, not radius; label log bases; record bins; keep normalization consistent; prefer aligned panels to dual axes.
  - Accessibility: colour plus a redundant cue, and contrast audited at the rendered size.
  - `matplotlib` — [skills/matplotlib/SKILL.md](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/matplotlib/SKILL.md):
    - object-oriented API; `layout="constrained"`, with the note that neither layout engine replaces visual inspection of the export
    - shared norms and explicit limits across compared panels
    - `errorbar` takes sizes, not endpoints
    - whisker and violin-bandwidth caveats
- **Checks a skill could enforce**
  - [CODE] Bundled CLIs — [scientific-visualization SKILL.md, "Bundled CLIs"](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-visualization/SKILL.md):
    - `image_metadata.py`: DPI, dimensions, alpha, fonts in PDF
    - `palette_audit.py`: exact WCAG contrast plus pairwise CIE L* grayscale screening, labelled "a heuristic, not a standard"
    - `export_plan.py`: dated publisher rules
  - [RENDER+LOOK, human-oriented] Step 6 says to view the figure at final size, then manually review fonts, clipping, legends, scale bars, caption and alt text.
  - The slides skill's visual review renders PDF pages to images. It notes that text extraction "cannot detect visual overlap" — [scientific-slides/references/visual_review_workflow.md](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-slides/references/visual_review_workflow.md).
  - Leaves out: automated overlap detection, chart-type choice beyond "prefer position on a common scale", and any fresh-reader test.
- **Numbers worth keeping**
  - The skill quotes WCAG figures (4.5:1 text, 3:1 large text and graphics) as web guidance.

#### anthropics/knowledge-work-plugins, `data` plugin: `create-viz` and `data-visualization` (37,717 stars)
- **Design standards it sets**
  - `create-viz` — [data/skills/create-viz/SKILL.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/data/skills/create-viz/SKILL.md):
    - A 10-row relationship → chart table. It includes "two-variable comparison over time → dual-axis line or grouped bar".
    - The code template uses `seaborn-v0_8-whitegrid` and `sns.set_palette("husl")`, an insight title, readable number formats, removed top and right spines, and `savefig(dpi=150, bbox_inches='tight')`.
    - Accuracy bullets: bars from zero, no unmarked axis breaks, consistent scales, sensible precision.
    - Ends with "display the chart to the user" and suggest variations.
  - `data-visualization` — [data/skills/data-visualization/SKILL.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/data/skills/data-visualization/SKILL.md):
    - A selection guide and "when NOT to use" (pie only under 6 categories, never 3D, dual axis with caution).
    - Colour rules: at most 6–8 categorical hues; blue/orange instead of red/green.
    - Minimum 10 pt labels and 12 pt titles; time series wider than tall (2:1–3:1).
    - Pre-share accessibility checklist: works without colour, readable text, insight title, units on axes, legend not obscuring data, source noted.
    - Suggests manual colour-blind simulators (Coblis, Sim Daltonism).
- **Checks a skill could enforce**
  - Everything is a checklist. Nothing tells the agent to look at its own render or run code checks.
  - The template's `husl` palette does not match the skill's own "colorblind-friendly palette" advice. `bbox_inches='tight'` can grow the canvas around overflowing text rather than reveal it (my inference).
- **Numbers worth keeping**
  - 10 pt / 12 pt minimums; 6–8 hue cap; pie only under 6 categories.

#### openai/plugins: `data-analytics/visualize-data` and the `build-web-data-visualization` plugin (8,596 stars; pushed 2026-12-08)
- **Design standards it sets**
  - `visualize-data` — [plugins/data-analytics/skills/visualize-data/SKILL.md](https://github.com/openai/plugins/blob/main/plugins/data-analytics/skills/visualize-data/SKILL.md):
    - State the question and a one-sentence takeaway before choosing a chart.
    - Write a chart contract before any code: family and variant, data sufficiency, renderer, palette policy, non-colour distinction plan, final QA surface.
    - Build order: format, then structure, then colour, then QA.
    - Render or export in the real context, inspect, and revise.
    - Keep a chart map for multi-chart reports.
  - Data-sufficiency rules — [same file, "Selection Rules"](https://github.com/openai/plugins/blob/main/plugins/data-analytics/skills/visualize-data/SKILL.md):
    - Aim for 8–12 or more time points in a trend and 12–20 or more scatter points. Fewer than 8 suggests a table, bar or prose.
    - Before rendering, if the chart would show fewer than 8 time points, 4 categories or 8 scatter points, make one targeted attempt at a finer grain, else switch form.
    - Don't pick "line" just because the prompt says "trend".
  - Quality bar:
    - Magnitude bars from zero; delta charts may narrow the range only with exact labels and a scale cue.
    - Grain, filters, denominator and units must match the claim.
    - A subtitle carries units and n.
    - Labels, ticks, legends and annotations must not collide, clip or detach.
    - Visually identical fills fail QA; distinctions must survive grayscale.
    - No default green/red for signs.
    - Inspect in the artifact at laptop and mobile widths.
  - `build-web-data-visualization` has 18 skills.
    - Critique checklist (20 questions): insight title; key comparison dominant; legend adjacent; grayscale and 360–430 px widths; would small multiples or a table be clearer? — [assets/templates/critique-checklist.md](https://github.com/openai/plugins/blob/main/plugins/build-web-data-visualization/assets/templates/critique-checklist.md)
    - The testing skill says screenshot or image tests suit overlap, clipping, tick collisions, annotation placement and colour regressions — [skills/testing-data-visualizations/SKILL.md](https://github.com/openai/plugins/blob/main/plugins/build-web-data-visualization/skills/testing-data-visualizations/SKILL.md).
    - The test-plan template lists annotation-collision, direct-label clipping, and contrast and colour-deficiency checks — [assets/templates/visualization-test-plan.md](https://github.com/openai/plugins/blob/main/plugins/build-web-data-visualization/assets/templates/visualization-test-plan.md).
- **Checks a skill could enforce**
  - [CODE] The data-sufficiency thresholds; palette roots versus the colours actually in the exported SVG.
  - [RENDER+LOOK / screenshot tests] Overlap and clipping; inspection in the final container.
  - Leaves out: how to detect collisions programmatically for static Python charts; the reliability limits of model inspection; fresh-reader tests. It is also tightly coupled to OpenAI's MCP widgets and artifact builder.
- **Numbers worth keeping**
  - 8–12 temporal points; 12–20 scatter points; minimum 4 categories; mobile widths 360–430 px.

#### antvis/chart-visualization-skills, `chart-visualization` (547 stars), also shipped in bytedance/deer-flow
- **Design standards it sets**
  - A data-feature → chart-type guide: line or area for time; bar or column for comparison; pie or treemap for share; dual-axes for two units; and so on.
  - The chart is drawn by POSTing the data to an external AntV API, which returns an image URL — [skills/chart-visualization/SKILL.md](https://github.com/antvis/chart-visualization-skills/blob/master/skills/chart-visualization/SKILL.md).
- **Checks a skill could enforce**
  - None in the skill. The repo's eval scores generated code with rule checks (missing render, old API) and code similarity to reference code. Nothing visual — [eval/README.md](https://github.com/antvis/chart-visualization-skills/blob/master/eval/README.md).
  - The data leaves the machine, a privacy issue for analysis work (my observation).
- **Numbers worth keeping**
  - Eval cases: 174 for G2, 100 for G6, 136 for X6 (from eval file names).
  - deer-flow ships `skills/public/chart-visualization` with per-chart reference files. Seen in the file listing; SKILL.md not read in full.

#### Others seen but not opened
- From skills.sh search results: infsh-skills `data-visualization`, nickcrew `chart-builder`, neversight `visualizing-data`, mindrally `matplotlib-best-practices` — [skills.sh search results](https://skills.sh/antvis/chart-visualization-skills/chart-visualization).
- dartwork-mpl: a matplotlib layer whose GitHub description mentions an OKLCH colour system, content-aware layout and an MCP server for AI agents — [GitHub repo description](https://github.com/dartworklabs/dartwork-mpl).
- Inspect Viz publishes `llms.txt` docs for coding agents. It is built on Observable Plot — [Inspect Viz LLM assistance page, via search snippet](https://meridianlabs-ai.github.io/inspect_viz/llm-assistance.html).

### Inferences
- **Common coverage:** a chart-type table, zero baselines, colour-blind-safe hues, insight titles, sorted bars, checklists.
- **Distinctive ideas worth borrowing:**
  - Tufte's default-challenge and multi-render rules, against defaulting to the obvious chart
  - lieflat's refusal list and conclusion-per-chart rule
  - K-Dense's data-integrity guardrails and palette audit script
  - OpenAI's chart contract and data-sufficiency thresholds
- **Gaps across all of them:**
  - automatic geometry checks (overlap, clipping, minimum font at final size)
  - plotted-versus-source data checks
  - a structured look step with code-derived facts
  - a fresh-reader message check
  - robustness or metamorphic checks
  - explicit limits on trusting a model's critique

### Gaps
- Cursor rules, Codex prompts, Plotly's and Observable's LLM guidance, and the smaller skills.sh entries were not opened. I don't know whether any ships geometry checks.

---

## 6. Practical check tooling an agent can call

### Takeaway
Everything needed for [CODE] checks exists off the shelf:
- **Bounding boxes:** matplotlib `get_window_extent`; SVG or Vega scenegraph bounds.
- **Headless rendering:** vl-convert for Vega-Lite without a browser; Vega's View API in Node; screenshot tests for web charts.
- **Colour-vision simulation:** colorspacious, DaltonLens.
- **Contrast and grayscale screens:** K-Dense `palette_audit.py`, or a ΔE threshold as in VisuaLint.
- **Chart-to-table models:** DePlot, as a fresh-reader proxy for "does the chart convey its numbers?". DePlot generalizes poorly to unusual axis designs.

### Cited Findings

#### matplotlib `Artist.get_window_extent`
- **Design standards it sets / What it measures**
  - Returns the artist's bounding box in display space, ignoring clipping. The extent changes with axis limits, figure size, the canvas used when saving, and DPI. The docs warn against relying on a once-retrieved extent — [matplotlib docs](https://matplotlib.org/stable/api/_as_gen/matplotlib.artist.Artist.get_window_extent.html).
- **Checks a skill could enforce**
  - [CODE] After a final draw at the export size and DPI:
    - intersect text boxes (tick labels, annotations, legend, title) to find collisions
    - check every text box lies inside the figure bounds (clipping)
    - compare data-mark boxes with the legend box (legend covers data)
  - Compute after the final layout, because extents move with the layout engine (inference from the docs' caveat).
- **Numbers worth keeping**
  - None.

#### Vega View API, and vl-convert
- **What it offers**
  - `view.scenegraph()` returns the scenegraph. Views run headless when no container is given. `toSVG()`, `toImageURL('png')` and `toCanvas()` work server-side; in Node, `toCanvas` returns a node-canvas instance — [Vega View API docs](https://vega.github.io/vega/docs/api/view/).
  - The page does not document an item-bounds method; scenegraph item bounds were not verified.
  - vl-convert turns Vega and Vega-Lite specs into SVG, PNG, JPEG, PDF, HTML, scenegraphs and font metadata, using embedded Vega JS in V8. It needs no browser or Node.js — [vl-convert README](https://github.com/vega/vl-convert).
- **Checks a skill could enforce**
  - [CODE] Export SVG or a scenegraph and run the same overlap and overflow geometry that VisEval ran in a simulated browser — [VisEval, Sect. 3.2.3](https://arxiv.org/html/2407.00981).

#### Colour-vision simulation and contrast
- colorspacious offers colour-vision-deficiency simulation (Machado et al. 2009) and the CAM02-UCS uniform space — [README](https://github.com/njsmith/colorspacious).
- DaltonLens-Python simulates colour-vision deficiency with the Viénot 1999, Brettel 1997 or Machado 2009 models, and links a review of simulator accuracy — [README](https://github.com/DaltonLens/DaltonLens-Python). Last pushed 2021.
- **Checks a skill could enforce**
  - [CODE] Simulate deuteranopia, protanopia and tritanopia on the palette actually used.
  - [CODE] Compute pairwise colour differences among series and flag near-identical pairs. VisuaLint used CIELAB ΔE about 2.0 as its just-noticeable difference — [VisuaLint, Sect. 3](https://vis.csail.mit.edu/pubs/visualint.pdf).
  - [CODE] Contrast and grayscale screening, as in K-Dense `palette_audit.py` — [K-Dense SKILL.md](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-visualization/SKILL.md).
  - Colour-science thresholds belong to the colour/accessibility researcher.

#### DePlot and chart-to-table de-rendering
- **What it measures**
  - Plot-to-table translation followed by LLM reasoning. One-shot DePlot+LLM beat the fine-tuned state of the art by 24.0% on human-written ChartQA queries — [DePlot abstract (abstract-only read)](https://arxiv.org/abs/2212.10505).
- **Checks a skill could enforce**
  - [FRESH READER, automated] De-render the PNG and compare the recovered values and labels with the source table. PlotGen's numeric agent does this with GPT-4V — [PlotGen, Sect. 3](https://arxiv.org/html/2502.00988).
  - A large gap means the chart does not convey its numbers. Treat it as a soft signal, because extractors fail on unfamiliar designs (next bullet).
- **Numbers worth keeping**
  - A DePlot fine-tuned on synthetic matplotlib axis metadata lost about 40 points of exact match moving to real-world charts — [Misviz, Sect. 5.4](https://arxiv.org/html/2508.21675).

#### VisText (Tang, Boggust & Satyanarayan, ACL 2023), chart captions from scene graphs
- **What it measures**
  - Captions at semantic levels L1 (construction) through L3 (trends and statistics), generated from images, data tables or scene graphs — [VisText, Sects. 1, 5](https://arxiv.org/html/2307.05356).
- **Checks a skill could enforce**
  - [CODE + model] Generate alt text from the spec or scene graph and the data, not from pixels. Then verify every number in it against the data with code (inference).
- **Numbers worth keeping**
  - In a sample of 176 generated captions (512 L2/L3 statements), only about half (241/512) were factually accurate. Identity errors, such as a wrong category named for a trend, made up 22.93% — [Sect. 5.2](https://arxiv.org/html/2307.05356).
  - These are 2023 fine-tuned small models; frontier models will differ.

### Gaps
- I did not test the tools. Playwright screenshot templates exist in OpenAI's plugin (`playwright-visual-regression-starter.ts`), but I saw only the file listing.
- No source benchmarked bounding-box overlap detection against human judgments, apart from VisEval's 100% layout-check accuracy on 100 charts.

---

## 7. Synthesis: what to check by code, by rendering and looking, by a fresh reader, and what neither catches

### Takeaway
Use code for everything that has ground truth in the spec, data or geometry. That is most of what matters for "never confusing". Use the render-and-look step for gestalt problems only (crowding, hierarchy, legend-blocks-data, semantic clarity), given code-derived facts and a closed question list. Use a fresh reader to test whether the chart's message and key numbers come across, comparing the reader's answers with the data and intended takeaway, not asking it to "find problems". Treat aesthetics, context-dependent misleaders and design excellence as things no automated check covers reliably today.

### Cited Findings (allocation table, each row tied to evidence above)

| Defect | Best checker | Evidence |
|---|---|---|
| Code crashes; blank or axes-only plot | [CODE] execute; assert marks exist; up to 3 repair rounds | VisCoder: incorrect-code rate misses axes-only plots; self-debug reaches 99.4% execution on matplotlib ([Sect. 3, Table 1](https://arxiv.org/html/2506.03930)) |
| Wrong data, aggregation, sort or chart type | [CODE] compare plotted artists or SVG data with the intended spec | VisEval's legality checker via SVG deconstruction ([Sect. 3.2.2](https://arxiv.org/html/2407.00981)); ChartMimic: code-logged metrics track humans better than a GPT-4o score, r 0.768 vs 0.704 ([Table 6](https://arxiv.org/html/2406.09961)) |
| Ill-formed or non-expressive encoding (type–channel, mark–channel, duplicate channel) | [CODE] Draco or VizLinter-style rules | Draco hard constraints ([Draco 2](https://arxiv.org/html/2308.14247)); VizLinter's 41 rules ([Sect. 2.1](https://arxiv.org/html/2108.10299)); small LLMs reach only 0.07–0.68 F1 on these from specs ([2602.20137](https://arxiv.org/html/2602.20137)) |
| Text overflow, clipping, overlapping labels | [CODE] bounding boxes | GPT-4V was not accurate enough; browser-measured SVG boxes reached 100% ([VisEval, Sect. 3.2.3 and 3.3](https://arxiv.org/html/2407.00981)); GPT-4o missed a truncated legend ([VIS-Shepherd, Fig. 5](https://arxiv.org/html/2506.13326)) |
| Odd ticks (float years or counts), inverted, truncated or dual axes, inconsistent tick spacing, uneven bins | [CODE] axis metadata rules; feed ticks into any look step | Misviz linter precision 99.7% with true metadata ([Table 2](https://arxiv.org/html/2508.21675)); GPT-4V misreads integer ticks as floats without help (99% vs 92%) ([VisEval, Sect. 3.3](https://arxiv.org/html/2407.00981)); GPT-4.1 overlooks uneven ticks ([Misviz, Sect. 5.5](https://arxiv.org/html/2508.21675)) |
| Too many or indistinguishable colours; colour-vision failure | [CODE] count hues; pairwise ΔE after simulation; grayscale screen | VisuaLint ΔE about 2.0 ([Sect. 3](https://vis.csail.mit.edu/pubs/visualint.pdf)); vislint_mpl `max-colors` and `printable-colors` ([repo](https://github.com/mcnuttandrew/vislint_mpl)); models confuse colour–legend mapping ([Bendeck, Sect. 4.2](https://faculty.cc.gatech.edu/~john.stasko/papers/vis24-llm.pdf); [Li et al., Sect. 5.2.1](https://arxiv.org/html/2407.10996)) |
| Font too small at final size | [CODE] font size × export scale vs a minimum | Thresholds in skills: lieflat 6.5 / 5.5 px; Anthropic 10 pt ([lieflat](https://github.com/larashero3-dotcom/lieflat-charts/blob/main/SKILL.md); [Anthropic](https://github.com/anthropics/knowledge-work-plugins/blob/main/data/skills/data-visualization/SKILL.md)) |
| Too little data for the chosen form | [CODE] count points and categories | OpenAI thresholds: 8–12 time points, 12–20 scatter points, at least 4 categories ([visualize-data](https://github.com/openai/plugins/blob/main/plugins/data-analytics/skills/visualize-data/SKILL.md)) |
| Pattern is an artefact (draw order, sampling noise, uneven n) | [CODE + render] metamorphic tests: shuffle and pixel-diff; bootstrap, contract and randomize | Mirages ([Sect. 5.2](https://arxiv.org/html/2001.02316)); vislint_mpl representation invariance ([algebraic_rules.py](https://github.com/mcnuttandrew/vislint_mpl/blob/master/lint_rules/algebraic_rules.py)) |
| Encoding choice weaker than an alternative | [CODE] perception-based cost ranking; model explains, doesn't decide | Draco-Learn 93% vs hand-tuned 65% ([Draco 1, Sect. 6.3](https://idl.cs.washington.edu/files/2019-Draco-InfoVis.pdf)); LLM preferences diverge on summary tasks, r −0.18 / −0.32 ([DracoGPT, Sect. 4.4.3](https://arxiv.org/html/2408.06845)) |
| Instruction or intent not met; jumbled text; overcrowding; legend over data; unclear meaning of size or colour; missing legend title; weak visual hierarchy | [RENDER+LOOK] with a closed checklist; at most 2–3 rounds | Visual feedback +7.7 for GPT-4 ([MatPlotAgent, Table 4](https://arxiv.org/html/2402.11453)); removing the visual agent costs 10–15% ([PlotGen, Sect. 5](https://arxiv.org/html/2502.00988)); defect categories ([VIS-Shepherd, Table 1](https://arxiv.org/html/2506.13326)); plateau after 3 rounds ([CoDA, Sect. 5.1](https://arxiv.org/html/2510.03194)) |
| Chart doesn't convey its message or key numbers | [FRESH READER] model without code or intent states the takeaway and reads 2–3 key values; compare with data and intended takeaway in code | Frontier models read standard charts at or above human level, 80–94% on modified VLAT ([Seto 2026, Sect. 3.3](https://arxiv.org/html/2606.15136)); the authors suggest cross-checking against raw data ([Sect. 5](https://arxiv.org/html/2606.15136)); de-rendering as numeric check ([PlotGen](https://arxiv.org/html/2502.00988)) |
| Misleading by context (cherry-picked range, inappropriate scale range, concealed uncertainty) | Neither reliably. A rule linter can't see it; models hallucinate misleaders | Linter scope excludes these ([Misviz, Sect. 5.1](https://arxiv.org/html/2508.21675)); hallucinated misleaders on corrected charts ([Seto 2026, Sect. 4.2.1](https://arxiv.org/html/2606.15136)) |
| Aesthetic quality; "second-rate" design; dashboard-level fidelity | Neither reliably | Model–expert correlation on aesthetics 0.18–0.41, scores inflated; dashboards negative on fidelity ([VisJudge-Bench, Sect. 5.2](https://arxiv.org/html/2510.22373)) |

#### What the evidence says about render-and-look loops
- **Strong models gain:**
  - MatPlotAgent visual feedback: +7.72 (GPT-4) and +5.94 (GPT-3.5) — [Table 4](https://arxiv.org/html/2402.11453)
  - ChartMimic self-reflection: +3.6 for GPT-4o — [Table 5](https://arxiv.org/html/2406.09961)
  - METAL visual critique alone: +3.05 over direct (84.31 vs 81.26) — [Sect. 4.3](https://arxiv.org/html/2502.17651)
  - CoDA: +3.9 OS from 1 to 3 rounds — [Sect. 5.1](https://arxiv.org/html/2510.03194)
- **Weak models get worse.** InternVL2-8B: −5.5; InternVL2-2B: −6.6 — [ChartMimic, Table 5](https://arxiv.org/html/2406.09961).
- **Gains concentrate in text and layout.** ChartMimic: text +5.1, layout +3.9, colour +1.0 for GPT-4o. METAL's largest gains were text and layout.
- **Separating the visual critique from the code critique adds more.** +5.6% over a merged critic — [METAL, Sect. 1](https://arxiv.org/html/2502.17651).
- **Looking alone is not trustworthy for overflow and ticks.** Code-derived facts raised agreement with experts from 0.507 to 0.843 Spearman — [VisEval, Table 1](https://arxiv.org/html/2407.00981).

#### What existing chart skills cover and miss
- **Cover:** selection tables, zero-baseline rules, colour-blind palettes, insight titles, sorting, checklists.
- **Also:**
  - multiple alternatives (Tufte multi-render; lieflat's ≥3 candidates)
  - refusals (lieflat)
  - data sufficiency and a pre-code contract (OpenAI)
  - data-integrity guardrails and metadata/palette scripts (K-Dense)
- **Miss:** see the gaps in Section 5. In short: geometry checks, plotted-data checks, a structured look step with code facts, a fresh-reader message test, metamorphic robustness, and calibrated trust in model critique.

### Inferences (proposed shape for the new skill, derived from the above)
1. **Before plotting:** write a chart contract — question, one-sentence takeaway, fields, aggregation, chart family, encoding ranking rationale, data-sufficiency count. It is the reference that makes later checks possible. Together with the code checks, this is how render-and-look gains on reference-based benchmarks carry over to open-ended analysis.
2. **After rendering, [CODE] battery:**
   - executes, and marks exist
   - plotted values, order and type match the contract
   - Draco/VizLinter-style encoding rules
   - bounding-box overlap and clipping
   - tick sanity: integer ticks for counts and years; no inverted, truncated-bar or dual axes; even tick intervals
   - hue count and pairwise ΔE under colour-vision simulation
   - minimum font at export size
   - data sufficiency
   - optional metamorphic shuffle and bootstrap for bar or point charts
3. **[HYBRID] look step:** pass the PNG plus the code facts (ticks, any box clashes, the legend mapping) and ask closed questions in VIS-Shepherd's categories (compliance, clarity, semantic readability). Ask for location-specific fixes. Cap at 2–3 rounds. Do not use 1–5 quality scores as a gate.
4. **[FRESH READER]:** a separate model sees only the PNG and caption. It writes the takeaway in one sentence and reads 2–3 named values. Code compares these with the contract's takeaway and the data. A mismatch triggers a redesign: labels, annotation, or a different form. Never ask the reader "is anything misleading?"; it over-reports.
5. **Leave to the human or the writer:** aesthetic excellence and context-dependent honesty, such as whether the range or comparison is fair. Surface the choices made (range, baseline, filters) in the caption rather than claim automated assurance.

### Gaps
- No head-to-head study of fresh-reader vs self-critic vs code checks on the same charts.
- No study of how often bounding-box overlap occurs in LLM matplotlib output.
- No benchmark of design *quality* (vs fidelity) for agent-made analysis charts.

---

## Not read (or read only partly)

- **Mackinlay 1986 (APT):** not read; known only through Draco 1's reimplementation and the AVD summary.
- **Mackinlay, Hanrahan & Stolte 2007 (Show Me):** not read.
- **Voyager (2016) and Voyager 2 (CHI 2017):** not read; CompassQL HILDA paper read instead.
- **McNutt & Kindlmann 2018, "Linting for Visualization" paper:** not read; repository README and two rule files read.
- **GeoLinter (arXiv 2310.13707), vega-lite-linter code, Color Buddy (palette linting), "Linting is People!" (arXiv 2502.07649), MisVisFix (arXiv 2508.04679):** seen in search only.
- **Chat2VIS (Maddigan & Susnjak 2023):** not read; numbers via VisEval Table 3.
- **nvBench (Luo et al. 2021):** not read; facts via VisEval Sect. 3.1. nvBench 2.0: abstract only.
- **ChartGPT, Plot2Code:** abstract (and intro) only.
- **Data Formulator 1:** not read. **Data Formulator 2:** abstract and intro only.
- **Pandey & Ottley 2025:** abstract only.
- **Charts-of-Thought (arXiv 2508.04842):** fetched but not read.
- **DePlot (arXiv 2212.10505):** abstract only.
- **Misleading ChartQA (Chen et al.):** not read; via Seto 2026.
- **ChartQA, ChartBench:** not read.
- **Lo & Qu 2024:** table values not readable in the HTML; text and captions read.
- **VIS-Shepherd:** quantitative results only in figures, which could not be read as text.
- **Skills not opened:** OpenAI `visualization-strategy-and-critique` SKILL.md (downloaded, not read in full); deer-flow `chart-visualization` SKILL.md; infsh `data-visualization`; nickcrew `chart-builder`; neversight `visualizing-data`; mindrally `matplotlib-best-practices`; dartwork-mpl AI docs; Inspect Viz `llms.txt`; cursor.directory data-analyst rules; Plotly, Vega and Observable LLM guidance.
- **Tooling:** the Vega scenegraph item-bounds API was not verified. The OpenAI Playwright templates were seen only in the file listing.
