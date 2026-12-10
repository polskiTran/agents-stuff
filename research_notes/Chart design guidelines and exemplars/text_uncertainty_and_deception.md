# Text on charts, uncertainty displays and misleading design: what readers take away

Research notes for a chart skill in the data-skills pack. Compiled 2026-12-07/08. Every bullet inside a source block comes from that source (link in the block heading) unless another link is given. Section, table or figure locations refer to the source's own numbering. "Full text" means I extracted and read the PDF text in this session; "abstract only" means I read only the abstract or a summary page. Quotes are limited to a few words; everything else is paraphrase. Sources marked **recent** are 2023-2026.

## Q1. Titles, captions and annotations: what should a title say, and what happens when the title and the most salient visual feature disagree?

### Takeaway
Text is the most looked-at and most recalled part of a chart, and a title that states the message makes that message more likely to be remembered. But text and picture fight: a slanted title moves what readers remember while they still call the chart neutral, yet when a caption points at a feature the chart does not make prominent, readers report the chart's most prominent feature instead. The only safe state is alignment: the title states the one claim, and the chart's design makes that claim the most salient thing on it; numbers and context go next to the marks they explain.

### Cited findings (source by source)

#### Kong, Liu & Karahalios (CHI 2018), "Frames and Slants in Titles of Visualizations on Controversial Topics" (full text) [PDF](https://mail.zcliu.cs.umd.edu/vistitles/CHI18-VisTitles.pdf)
Design standards it sets
- A title that mentions only one variable of a chart that shows two can slant the reading while looking neutral. The authors single out this "statistics frame" as possibly the most dangerous slant, because it reads as fact but steers the eye to the part of the chart that supports one side (Discussion, "The subtlety of slants in the statistics frame").
- A trend title should name the variable the trend belongs to. "Current defense budget lower than anytime" let readers think spending fell in dollars when it fell only as a share of GDP (Discussion).
- The authors suggest that systems that generate titles should rate how much of the data a title emphasises (variable, trend, single value) to judge its slant (Design Implications).

Checks a skill could enforce
- If the chart plots more than one measure, the title must name the measure its claim is about (match title nouns against series or axis labels).
- If two plotted series move in opposite directions and the title mentions only one, flag the title as one-sided and either name both or qualify the claim.
- Generate a neutral, descriptive variant of the title; if the takeaway title's claim is not true of every plotted series, rewrite it.

Numbers worth keeping
- Experiment 1 (title writing, about 111 crowd workers): frames used were open-ended 34% (N=276), statistics 30% (N=243), conflict 13% (N=105), economic 10% (N=85), human interest 7% (N=57), morality 4% (N=29), responsibility 3% (N=23) (Experiment 1 results).
- Asked for a "neutral" title, 30% of titles (N=62) still carried a slant (RQ1c).
- Experiment 2 (104 respondents): 65% of recalled main messages (N=136) reflected the title's content; title slant significantly shifted the slant of the recalled message (chi-square 27.06, df=2, p<0.001) (RQ2a).
- 33% (N=34) said they remembered none of the titles, yet many had written the title's content as the chart's main message (RQ2a).
- The information was rated neutral by 80% (attitude-consistent title), 80% (inconsistent) and 89% (irrelevant); title-attitude fit had no effect on perceived bias (chi-square 3.896, df=4, p=0.42); 44 of 104 said the chart was neutral because it "just" showed statistics (RQ2b).
- No significant effect of title slant on attitude change (Abstract).

#### Kong, Liu & Karahalios (CHI 2019), "Trust and Recall of Information across Varying Degrees of Title-Visualization Misalignment" (full text) [PDF](https://mail.zcliu.cs.umd.edu/vistitles/degree-of-misalignment-CHI19.pdf)
Design standards it sets
- Titles are not sidekicks: a title can carry the story, with the chart lending it credibility; changing the text can change a chart's message as effectively as changing the chart (Discussion, "The role of text on visual-based misinformation").
- Two kinds of misalignment are distinguished: "miscued" (the title's message differs from what the chart visually cues) and "contradictory" (the title contradicts the chart) (Abstract).
- The authors propose flagging charged words in titles and showing an alternative title rather than removing content (Discussion).

Checks a skill could enforce
- Title-data agreement: parse the title's claim (direction words such as rise, fall, higher, lower, more than; the entity named) and test it against the plotted data; fail on contradiction.
- Miscue test: if the title's claim is true only of a feature that is not the most salient one, either restyle the chart so that feature is salient or rewrite the title.
- Charged-word scan of title and caption.

Numbers worth keeping
- 100 participants per condition (miscued, contradictory), quota-matched to the US population (Participants).
- Recalled main message (Table 1): miscued, topic only 53% (105), matched title 34% (68), matched visual 14% (27); contradictory, topic 47% (93), title 32% (64), visual 21% (41).
- Across both conditions, recalled messages matched the title 133/398 times and the visual 68/398 times (Discussion).
- 72-87% rated the information neutral in every condition, close to the 80-89% in the 2018 study (RQ2a).
- For one chart, a contradictory title raised "very" or "slightly biased" ratings to 28% (6+22) versus 13 people under the miscued title (chi-square 6.915, p=0.03); no such rise for the other chart (RQ2a).
- Title judged appropriate: 79% (158/200) miscued vs 60% (120/200) contradictory (chi-square 17.03, p<0.001) (Table 5).
- As misalignment grew, title credibility fell most (by 0.72-0.73 on a 1-7 scale); visualization credibility fell 0.53-0.65 (Results, Table 4).

#### Kim, Setlur & Agrawala (CHI 2021), "Towards Understanding How Readers Integrate Charts and Captions: A Case Study with Line Charts" (full text) [PDF](https://par.nsf.gov/servlets/purl/10292826)
Design standards it sets
- When chart and caption both emphasise a high-prominence feature, readers take that feature away; when the caption describes a low-prominence feature, readers rely on the chart and report a more prominent feature instead (Abstract; Sec 4).
- To make a caption's message land: (1) redesign the chart so the described feature is prominent (zoom or crop to the right interval without removing needed information or misleading; highlight; annotate; or switch chart type), and (2) add external context (a reason or event) to the caption (Sec 5 Design Guidelines).
- Captions that only describe the axes ("basic captions", typical of auto-captioning) did not change takeaways compared with no caption (Sec 4, H1 additional results).

Checks a skill could enforce
- Compute the chart's most prominent feature (largest change, global extreme, steepest segment) and check that the title or caption names it. If the text names another feature, require visual emphasis on that feature (highlight, annotation, cropped range) or rewrite the text.
- Flag captions that only restate encodings ("Line chart of X by year").
- If the chart was cropped or zoomed to emphasise a feature, record the excluded range and check that the claim does not depend on it.
- Prefer a caption with a context clause (why or what event) for the emphasised feature.

Numbers worth keeping
- 43 single-line charts (synthetic and real); 219 participants marked prominent features (about 5 per chart); 2,168 new participants gave takeaways, 2.28 per person on average (Sec 3).
- Caption condition changed takeaway distributions (synthetic chi-square(20)=202.2, real chi-square(20)=207.6, both p<0.001) (Sec 4).
- When the caption described a non-prominent feature, readers mentioned the chart's most prominent feature significantly more often than the captioned one (Table 2, Block 4).
- Axis-only captions vs no caption: no difference (synthetic chi-square(4)=1.564, p=0.815; real chi-square(4)=7.168, p=0.127) (Sec 4).
- External context raised mentions of the captioned feature (synthetic Z=2.273, p=0.011; real Z=2.032, p=0.021) (Sec 4, H2).
- Readers reported relying on the chart more than the caption throughout; reliance on the caption dropped significantly when it described a non-prominent feature (Mann-Whitney, p<0.001) (Table 3).

#### Stokes, Setlur, Cogley, Satyanarayan & Hearst (IEEE VIS 2022, TVCG), "Striking a Balance: Reader Takeaways and Preferences when Integrating Text and Charts" (full text) [arXiv PDF](https://arxiv.org/pdf/2208.01780)
Design standards it sets (the paper's four guidelines, Sec 5)
- Annotate with relevant text rather than aiming for maximal minimalism; heavily annotated charts were preferred, not penalised for clutter.
- Pick the text's content for the takeaway you want: statistical text (a maximum, a comparison of two points) produces statistical takeaways; external context produces context takeaways; describing axes and encodings produces none; trend wording adds little because readers form trend takeaways anyway.
- Placement depends on content: encoding notes by the relevant axis; numbers and statistics by the relevant point; perceptual pattern or trend statements in the title; external context by the relevant point.
- Consider a text-only version that stands alone (some readers prefer it; it doubles as accessible text).

Checks a skill could enforce
- The title carries the pattern statement; numeric facts and event notes are anchored to the marks they describe (annotation within a set distance of its target, with a leader line, band or highlight).
- Unit and encoding notes sit by the axis, not in the title.
- A one-paragraph text version exists that states the same claim.

Numbers worth keeping
- 512 recruited on Mechanical Turk, 302 after exclusions (Sec 3.3).
- In both ranking sets the most-annotated chart ranked highest; the no-text and title-only charts ranked lowest (Sec 4.1). 14% preferred a paragraph of text to the chart (Sec 5.1).
- 736 takeaways (1.83 per person): 48 encoding-level, 132 statistical, 446 perceptual/trend, 110 context; 33.3% (245) matched an annotation on the chart (Sec 4.2).
- Context annotations made context takeaways 6.1x likelier than statistical annotations did (CI 3.85-10.11) and 3.2x likelier than trend annotations (2.16-4.79); statistical annotations made statistical takeaways about 1.6-1.8x likelier than other levels (Sec 4.2).
- Encoding notes were 11.3x likelier to be echoed when placed by the axis than in the title (CI 3.18-40.01); trend statements were echoed most when they were the title (about half as likely when placed at a point) (Sec 4.3).

#### Stokes, Bearfield & Hearst (IEEE TVCG, accepted 2023, published 2024), "The Role of Text in Visualizations: How Annotations Shape Perceptions of Bias and Influence Predictions" (full text) [arXiv PDF](https://arxiv.org/pdf/2401.04052) (recent)
Design standards it sets
- Text had a small, inconsistent effect on what readers predicted from the chart (the visual drives prediction) but a large effect on how biased they judged the author (Abstract; Sec 3.6).
- Readers whose own prediction disagreed with the chart's text rated the chart more biased, a polarising effect; the authors call on designers to mitigate this through how ideas are worded (Abstract; Sec 3.5, 4.6).
- Text placement (title vs annotation next to the data) made no difference to predictions or bias ratings; external-context text raised bias attributions (Table 1, H2.2, H3.1-3.2).

Checks a skill could enforce
- Scan title and annotations for evaluative or one-sided wording (loaded adjectives and adverbs, predictions stated as fact) and replace with a description of the data pattern.
- If text argues for an outcome the visual does not clearly show, expect it to cost credibility rather than persuade: rewrite or redesign.

Numbers worth keeping
- Study 1: 640 Prolific participants (320 bar, 320 line); Study 2: 660 (330 per chart type) (Sec 3.2, 4.1).
- Predictions aligned with the text: 57.1% for bar charts (chi-square 4.82, p=0.028, Cohen's h=0.28), 50.6% for line charts (h=0.03) (Sec 3.4.1).
- Bias appraisals matched the text's side: 67.9% bar (h=0.73), 61.5% line (h=0.46); likelihood ratings 8.24 matched vs 3.08-3.42 unmatched (Kruskal-Wallis eta-squared 0.16 bar, 0.09 line) (Sec 3.4.1).
- Readers whose prediction disagreed with the text gave bias ratings 1.24 points higher (se 0.60, p=0.039), about 5% of the scale (Sec 3.5).
- The stimuli were deliberately ambiguous (one group higher, the other rising), which splits untexted readers about 50/50 (Sec 3).

#### Borkin, Bylinskii, Kim, Bainbridge, Yeh, Borkin, Pfister & Oliva (IEEE InfoVis 2015, TVCG 2016), "Beyond Memorability: Visualization Recognition and Recall" (full text) [PDF](https://vcg.seas.harvard.edu/publications/20150101-beyond-memorability-visualization-recognition-and-recall/paper)
Design standards it sets
- Titles and supporting text should convey the message; titles belong at the top; restating the message in text ("message redundancy") improves what people recall (Abstract; Sec 6.2-6.3; Conclusions).
- When the title does not carry the message, readers fall back on paragraphs and labels; a vague title ("Broken Promises", "Cities") is recalled less well than one stating the finding (Sec 6.2).

Checks a skill could enforce
- A title exists and is placed at the top.
- The title states the finding (a claim with a verb and, where useful, the key number), not just a topic label.
- For charts meant to be remembered, the message appears at least twice (title plus annotation or subtitle).

Numbers worth keeping
- 393 visualizations, 33 eye-tracked participants, 10 s per image to encode, 2 s to recognise (Abstract; Sec 3).
- Titles were fixated 59% of the time when present; 46% of recall descriptions restated the title (Sec 6.2).
- Description quality 1.90 with a title vs 1.30 without (p<0.001; 330 visualizations), partly confounded by science figures lacking titles (Sec 6.2).
- Titles at the top were fixated 76% of the time vs 63% at the bottom; for government charts 85% vs 62% fixated and 59% vs 46% described (Sec 6.2).
- Description quality with message redundancy 1.99 vs 1.59 without (p<0.001) (Sec 6.3).

#### Ajani, Lee, Xiong, Nussbaumer Knaflic, Kemper & Franconeri (IEEE TVCG 2021/2022), "Declutter and Focus: Empirically Evaluating Design Guidelines for Effective Data Communication" (full text) [PDF](https://par.nsf.gov/servlets/purl/10350268)
Design standards it sets
- "Focus" means a headline title that describes the relevant pattern, a unique colour on the relevant subset, and annotations linked to it; "declutter" means removing non-critical gridlines, excess value labels and meaningless colour variation (Abstract).
- Decluttering alone raised perceived professionalism but did not improve memory for the story; adding focus improved memory of the highlighted pattern in both redrawings and written conclusions (Abstract; Sec 6).

Checks a skill could enforce
- A headline title that names the pattern (not only the topic).
- Only the marks the title talks about are highlighted; everything else is muted; annotations connect to highlighted marks.
- No gridlines, value labels or colour variation that carry no information.

Numbers worth keeping
- 24 undergraduates and community members (after a 17-person pilot), six chart topics in a Latin square, 10-s exposure, redraw plus free recall plus ratings (Sec 3-4).
- Redraw relevance: focused beat cluttered (estimate 0.75, p<0.001) and decluttered (0.62, p=0.007); cluttered vs decluttered no difference (0.13, p=0.81); design effect partial eta-squared 0.15 (Sec 6.1).
- Writing a story-relevant conclusion: 2.96x likelier after a focused chart than a cluttered one (p=0.006), 2.49x vs decluttered (p=0.017); decluttered vs cluttered odds ratio 1.19 (p=0.67) (Sec 6.2).
- Ratings: focused vs cluttered aesthetics +0.86 (p=0.005), professionalism +1.10 (p<0.001); decluttered vs cluttered professionalism +1.11 (p<0.001); trust did not differ significantly (Sec 6.3).
- Limits: memory tasks only, young student sample; the authors note they cannot say whether results generalise beyond memory tasks (Abstract; Limitations).

#### Hullman & Diakopoulos (IEEE InfoVis 2011, TVCG), "Visualization Rhetoric: Framing Effects in Narrative Visualization" (full text, skimmed) [PDF](https://mucollective.northwestern.edu/files/2011-VisRhetoric-InfoVis.pdf)
Design standards it sets
- Framing happens at four editorial layers: the data, the visual representation, textual annotations and interactivity (Sec 3.1).
- Rhetorical technique families: information access (omission, e.g. setting an axis range that hides inconvenient values, aggregation, or using different subsets for different groups), provenance (citing sources and methods, stating uncertainty), mapping, linguistic (irony, rhetorical questions, parallelism in titles), and procedural (default views, anchoring) (Sec 3.2).
- In their sample, uncertainty was shown more often in words than with visual encodings such as error bars (Sec 3.2.3).

Checks a skill could enforce
- Provenance: source line and method note present.
- Same inclusion rule for every plotted group (flag mixed definitions such as one subset for some countries and totals for others).
- Axis range does not silently exclude plotted values.
- Rhetorical questions or irony in titles are flagged for human review.

Numbers worth keeping
- Analysis of 51 professionally produced narrative visualizations (Sec 3.2.1). No experiment.

#### Ren, Brehmer, Lee, Höllerer & Choe (IEEE PacificVis 2017), "ChartAccent: Annotation for Data-Driven Storytelling" (full text, skimmed) [PDF](https://sites.cs.ucsb.edu/~holl/pubs/Ren-2017-PacificVis.pdf)
Design standards it sets
- Annotation design space from a survey of 106 annotated charts from six news graphics desks: four forms (text, shapes, highlights, images) applied to four target types (data items, structural chart elements such as axes, coordinate regions, earlier annotations) (Sec 3).
- Annotating a subset of marks directs attention to them before the rest; data-driven annotations (computed from the data, such as averages, ranges, trend lines) are distinguished from free text (Sec 3).

Checks a skill could enforce
- Every annotation has a target that exists in the plot (a mark, an axis value or range, a region), and is positioned at it.
- Annotation numbers are computed from the data, not typed, so they cannot drift from the plotted values (compare annotation text with computed values).

Numbers worth keeping
- 106 charts surveyed; usability study with 11 participants, 9 of whom reproduced the target annotated charts (Sec 5).

#### Lim, Pandey, Wang, Ko & Quadri (arXiv preprint 2609.17455, September 2026), "How Does Title Framing Influence Pattern Identification in Line Charts?" (full text) [arXiv PDF](https://arxiv.org/pdf/2609.17455) (recent)
Design standards it sets
- In quick viewing, longer titles that spell out the pattern raised agreement with the intended pattern; very salient shapes (one peak, a strong trend) were read correctly even under neutral or short titles; charts with irregular, multi-feature patterns split readers even with long statistical titles (Sec 4.2; Discussion).

Checks a skill could enforce
- If the intended pattern is not the dominant visual shape, do not rely on the title: simplify the chart (subset, highlight, aggregate) until it is.

Numbers worth keeping
- 47 recruited, 42 analysed; 50 real news line charts; 2,100 responses; 15 s per chart; seven fixed pattern labels (Sec 3).
- 9 of 10 charts with high-word-count titles reached over 50% agreement with the intended pattern; 7 of the 11 charts with highly salient shapes reached over 50% despite neutral or short titles; one long-title chart reached 83.3% (Sec 4.2; Discussion).
- Model terms: pattern x word count chi-square change 155.06, df=14, Cramer's V 0.19; pattern x intended message 113.42, df=14, V 0.16 (Sec 4.1).
- Caveat: a short preprint with a small sample; not yet peer reviewed as far as I could see.

### Inferences
- The data-writing rule (each figure makes one comparison and gets one sentence saying what it shows) is confirmed and should be sharpened. The sentence should (a) be the chart's title or headline at the top ([Borkin et al.](https://vcg.seas.harvard.edu/publications/20150101-beyond-memorability-visualization-recognition-and-recall/paper); [Ajani et al.](https://par.nsf.gov/servlets/purl/10350268); [Stokes et al. 2022](https://arxiv.org/pdf/2208.01780) places trend statements in the title); (b) describe the feature the chart makes most prominent ([Kim et al.](https://par.nsf.gov/servlets/purl/10292826); [Lim et al.](https://arxiv.org/pdf/2609.17455)); (c) name the exact measure and population ([Kong et al. 2018](https://mail.zcliu.cs.umd.edu/vistitles/CHI18-VisTitles.pdf)); and (d) describe rather than evaluate ([Stokes et al. 2024](https://arxiv.org/pdf/2401.04052); [Kong et al. 2019](https://mail.zcliu.cs.umd.edu/vistitles/degree-of-misalignment-CHI19.pdf)).
- Refinement: the sentence is only half the job. If the chart makes a different feature salient, readers follow the chart ([Kim et al.](https://par.nsf.gov/servlets/purl/10292826)), so the skill must check the rendered chart's salience against the sentence and redesign (highlight, subset, crop with care, annotate) until they agree ([Ajani et al.](https://par.nsf.gov/servlets/purl/10350268)).
- Refinement: "one comparison" does not mean "one piece of text". Readers prefer layered annotation, and annotations steer takeaways towards their content type ([Stokes et al. 2022](https://arxiv.org/pdf/2208.01780)). A workable rule: one claim per figure, stated in the title; supporting annotations (numbers, context) placed at the marks and all serving that claim.
- Apparent conflict: Kong 2019 found recall followed misaligned titles more than the visual (133 vs 68 of 398), while Kim 2021 found readers followed the chart when a caption pointed at a non-prominent feature. The studies differ (controversial topics with two-variable charts, slanted claims and delayed recall vs neutral line charts, template captions and immediate takeaways), and in Kong 2019 most people recalled only the topic. Both imply that a misaligned title is never safe: either it misleads (Kong) or it is ignored (Kim).
- Text changes perceived bias far more than it changes predictions ([Stokes et al. 2024](https://arxiv.org/pdf/2401.04052)), and people judge charts neutral because "it is statistics" ([Kong et al. 2018](https://mail.zcliu.cs.umd.edu/vistitles/CHI18-VisTitles.pdf)). For an agent, slanted wording buys little persuasion and risks credibility; neutral, specific claim titles are the dominant strategy.

### Gaps
- I found no controlled study read in full that compares a takeaway (claim) title with a descriptive (topic) title on accuracy for analytic charts while holding highlight and annotation constant; Ajani et al. bundle title, colour and annotation, and Borkin et al. is correlational (title presence was not randomised, as Ajani et al. note in related work).
- No study read tested whether claim titles make readers miss evidence against the claim, beyond the slant studies above.
- Recent text work found but not read because fetches failed on a rate limit: "An Analysis of Text Functions in Information Visualization" (arXiv 2507.12334, 2025) and "Comparing the Emotional Impact of Thematic Versus Episodic Framing in Visualization Text" (arXiv 2607.00103, 2026). Annotation-practice taxonomies newer than ChartAccent were not located.

## Q2. The curse of knowledge and belief effects: what do they imply for an author (or agent) checking its own chart?

### Takeaway
Once you know what a chart is "about", you see that pattern as obvious and assume others will too, even when told to set your knowledge aside. Readers, for their part, bend what they read towards what they believe (correlation estimates shift by about 0.1 r), and some designs (two-group bar charts, plain text) invite causal readings of correlational data. An author, human or agent, cannot judge its own chart by introspection: it has to test salience against the data and the rendered chart, or with a reader who lacks the backstory, and it must keep causal and strength words tied to numbers.

### Cited findings (source by source)

#### Xiong, van Weelden & Franconeri (IEEE TVCG 2020, online 2019), "The Curse of Knowledge in Visual Data Communication" (full text) [PDF](https://par.nsf.gov/servlets/purl/10196688)
Design standards it sets
- People told a backstory that made one pattern salient predicted that naive viewers would find the same pattern most salient, despite explicit instructions to ignore the backstory (Abstract; General Discussion).
- Both the story and visual annotation of the primed feature fed the effect; it persisted when the annotation was removed (Experiment 1b discussion).
- The effect is most likely when several patterns compete; one dominant pattern can mask it (Limitations).
- Suggested mitigations, explicitly untested: look at the data from a new angle (for example swap rows and columns), seek critique, and pool several viewers' readings (Potential Mitigation Strategies).

Checks a skill could enforce
- Cold-read test: give a fresh process only the rendered chart (no analysis notes) and ask for the top three patterns it sees; if the intended claim is not first, redesign or retitle.
- Enumerate the competing patterns in the plotted data (largest changes, extremes, crossings, gaps) and estimate their on-screen size; flag when a competing pattern is visually larger than the claimed one.
- Re-render with the grouping swapped and check that the claimed comparison is still the most direct one (if not, the arrangement, not the reader, is the problem).

Numbers worth keeping
- Small lab samples of psychology students: Experiment 1a N=18, 1b N=29, 1c N=21, Experiment 2 (bar graph, new story) N=17 (Participants sections).
- Experiment 1a: primed features were predicted to be more salient to naive others (Wilcoxon Z=4.03, p<0.01); salience predicted for others tracked salience to self (rs=0.55, p<0.001) (Experiment 1a results).
- Experiment 1b (no visual annotation): effect persisted; prediction-self salience relation rs=0.31, p<0.01 (Experiment 1b results).
- Experiment 2: primed features ranked higher than unprimed (Z=3.09, p<0.01) (Experiment 2 results).

#### Xiong, Shapiro, Hullman & Franconeri (IEEE VIS 2019, TVCG 2020), "Illusion of Causality in Visualized Data" (full text) [arXiv PDF](https://arxiv.org/pdf/1908.00215)
Design standards it sets
- Readers rated correlational data as causal at high levels regardless of format; in Experiment 1 causal ratings were highest for two-bar charts and text, lower for line charts and scatterplots (Abstract; Sec 4).
- When aggregation was controlled, more aggregation (fewer bins) raised perceived causality, and line and dot marks were rated slightly more causal than bars at equal aggregation (Experiments 2-3; Discussion).
- Two-bar charts seemed special: some participants linked them with controlled experiments (Limitations).
- The authors say it is too early for firm design guidelines (Limitations).

Checks a skill could enforce
- For observational data, flag causal verbs in title and caption ("causes", "leads to", "drives", "boosts", "because of") and replace them with association wording plus the comparison.
- Flag two-group bar charts built by cutting a continuous predictor (for example a median split) when the claim is about a relationship; show the unaggregated points or more bins instead.
- When groups were not randomised, require a confounding caveat in the caption.

Numbers worth keeping
- Experiment 1 (power target 136 crowd workers): causality ratings out of 100 were bar 76.6 (CI 71.5-81.8), text 71.3 (65.3-77.2), line 68.4 (62.5-74.4), scatter 67.3 (61.5-73.1); design effect small (partial eta-squared 0.026) beside the effect of how plausible the causal story was (0.274) (Sec 4 results).
- Free-text conclusions: correlation conclusions in 75.7% of line, 69.1% of scatter, 52.9% of bar and 50.0% of text trials; causal conclusions in 39.0% of text, 33.8% of bar, 20.6% of scatter and 18.4% of line trials (Sec 4).
- Experiment 2 (129 participants): two-bin displays averaged 84.8 causality vs 63.7 for sixteen bins (aggregation partial eta-squared 0.29); for line marks, 94.4 at two bins vs 54.1 at sixteen; for dot marks no significant change (Sec 5 results).

#### Xiong, Stokes, Kim & Franconeri (IEEE VIS 2022, TVCG 2023), "Seeing What You Believe or Believing What You See? Belief Biases Correlation Estimation" (full text) [arXiv PDF](https://arxiv.org/pdf/2208.04436)
Design standards it sets
- People who believed two variables should be strongly related overestimated the plotted correlation by about r=0.1; those who believed them unrelated underestimated by about r=0.1; estimates were more accurate with generic X and Y labels than with meaningful labels (Abstract).
- The authors frame the effect as a bias in what people report, not necessarily in what they see, and suggest analysis tools could ask for beliefs up front and highlight under-weighted points (Discussion, Mitigating Biases).

Checks a skill could enforce
- When the claim is about the strength of a relationship, state the statistic (r or slope, with its interval) in the caption; do not leave strength to the eye.
- Words such as "strong", "clear", "weak" in a title must be backed by a computed statistic and a stated threshold.
- Agent self-check: judge the pattern on an anonymised render (generic axis labels) before reading the labelled one, and compare both with the computed value.

Numbers worth keeping
- 748 adults recruited across the experiments (Sec 3.2); Experiment 1a analysed 295 (Sec 4.1), a replication 153, Experiment 2 300.
- With generic labels, estimates were close to truth: 0.415 and 0.401 for r=0.4 plots; 0.558 and 0.625 for r=0.6 plots (Experiment 1a results).
- Belief-driven bias of roughly plus or minus 0.1 in r (Abstract; Fig. 6).

### Inferences
- The analyst-author is the most "cursed" reader of their own chart. Telling people to ignore what they know did not work ([Xiong et al. 2020](https://par.nsf.gov/servlets/purl/10196688)). I found no evidence on whether language-model agents behave the same way, but the structure of the problem (the agent wrote the analysis narrative) suggests the skill should verify salience with computed checks and a context-free re-read, not with the agent's own sense that the point is obvious.
- Annotation is double-edged: it reliably steers naive readers to the intended feature ([Ajani et al.](https://par.nsf.gov/servlets/purl/10350268); [Kim et al.](https://par.nsf.gov/servlets/purl/10292826)), and authors overestimate how visible that feature is without it ([Xiong et al. 2020](https://par.nsf.gov/servlets/purl/10196688)). So annotate the claimed pattern explicitly rather than hoping it is seen, and make sure the annotation is honest about competing patterns.
- Readers' beliefs move their readings by an amount comparable to the effects authors often care about (0.1 in r) ([Xiong et al. 2022](https://arxiv.org/pdf/2208.04436)); printing the statistic and its uncertainty is the cheap defence.
- Causal over-reading is the default reader error for correlational charts ([Xiong et al. 2019](https://arxiv.org/pdf/1908.00215)); it is also among the misleading-reasoning patterns found in real social-media chart posts (see Q4, [Lisnic et al. blog](https://vdl.sci.utah.edu/blog/2023/04/17/misleading/)).

### Gaps
- None of the suggested curse-of-knowledge mitigations has been tested in the paper read; I found no follow-up testing them.
- No study read measured whether caption wording ("associated with" vs "leads to") changes causal ratings for the same chart.
- No evidence located on curse-of-knowledge-like errors in AI agents judging their own charts (and automated or LLM chart work is outside this researcher's scope).

## Q3. Uncertainty: how do readers misread uncertainty displays, and what can a chart do about it?

### Takeaway
Error bars and confidence intervals are misread by experts and lay readers alike. Researchers confuse standard-error and confidence-interval bars; bars with error bars make values inside the bar look likelier; hard-edged intervals turn a continuous spread into an in/out category; and showing only the uncertainty of a mean makes treatment effects look larger and individual outcomes less variable, even to data scientists and faculty. What helps is showing outcome variability (raw points, prediction intervals, distributions), frequency framing (quantile dotplots), animated draws (HOPs) where animation is possible, and gradient or violin intervals instead of crisp interval ends. Adding explanatory text helps less than changing the display. Authors mostly leave uncertainty out because they fear confusing readers.

### Cited findings (source by source)

#### Belia, Fidler, Williams & Cumming (Psychological Methods 2005), "Researchers Misunderstand Confidence Intervals and Standard Error Bars" (abstract only, via Europe PMC) [Europe PMC record](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:16392994%20AND%20SRC:MED&resultType=core&format=json)
Design standards it sets
- Authors who had published in psychology, behavioural neuroscience and medicine adjusted two means with error bars until the difference looked just significant (p<.05); many held serious misconceptions about how error bars relate to significance, did not clearly tell confidence intervals from standard-error bars, and ignored whether the means were independent or repeated measures. The authors call for clearer guidelines and less ambiguous graphical conventions (Abstract).

Checks a skill could enforce
- Every error bar is labelled with what it is (SD, SE, 95% CI, prediction interval) in the legend or caption.
- The caption says whether groups are independent or paired.
- If the claim is "A differs from B", do not leave readers to judge bar overlap: state the difference and its interval (my inference from the abstract plus Q3 sources below; the abstract itself does not prescribe a fix).

Numbers worth keeping
- 473 respondents (Abstract). Detailed results not read.

#### Cumming & Finch (American Psychologist 2005), "Inference by Eye: Confidence Intervals and How to Read Pictures of Data" (abstract only, via a library index page) [index page](https://sci.utah.edu/~kpotter/Library/Papers/cumming:2005:CIRP/index.html)
Design standards it sets
- Proposes seven "rules of eye" for reading figures with confidence intervals; the general principles visible on the page are to seek bars that relate directly to the effect of interest, be sensitive to the experimental design, and interpret the intervals (Abstract as summarised on the page).

Checks a skill could enforce
- Plot the interval of the quantity the claim is about (for a paired design, the interval of the within-subject difference, not two group intervals).

Numbers worth keeping
- None read; the seven rules themselves were not available to me.

#### Correll & Gleicher (IEEE InfoVis 2014, TVCG), "Error Bars Considered Harmful: Exploring Alternate Encodings for Mean and Error" (full text) [PDF](https://graphics.cs.wisc.edu/Papers/2014/CG14/Preprint.pdf)
Design standards it sets
- Bar charts with error bars show "within-the-bar" bias: possible outcomes inside the bar are judged likelier than equally likely ones above it, even in inferential tasks; visually symmetric encodings remove this (Sec 4).
- Gradient plots (opacity encodes uncertainty) and violin plots (width encodes it) are recommended over bars with error bars for inferential tasks; design goals include showing effect size clearly, symmetry about the mean, and promoting the right behaviour (Abstract; Sec 3.1).

Checks a skill could enforce
- For means of continuous outcomes used for inference, do not draw filled bars with error bars; use a point with an interval, a gradient interval or a violin.
- Intervals drawn symmetric about the estimate unless the distribution is genuinely skewed.

Numbers worth keeping
- 368 crowd workers across the experiments; 96 in the one-sample judgement experiment (8 per frame-by-graph cell) (Sec 4).
- Share of trials using the expected strategy: violin 89.2%, gradient 88.5%, box 87.4%, bar 83.2%; participants were more confident with the alternative encodings (Sec 4).
- Bar charts: dots below the mean (inside the bar) judged significantly likelier than dots above; not so for symmetric encodings (Sec 4, Tukey HSD).

#### Hofman, Goldstein & Hullman (CHI 2020), "How Visualizing Inferential Uncertainty Can Mislead Readers About Treatment Effects in Scientific Results" (full text) [PDF](https://mucollective.northwestern.edu/files/2020-Visualizing-Inferential-Uncertainty.pdf)
Design standards it sets
- Showing 95% confidence intervals of the means (inferential uncertainty) made readers pay more for a treatment, overstate its probability of beating control, and understate how variable individual outcomes are, compared with 95% prediction intervals (outcome uncertainty) (Abstract; Discussion).
- Adding both kinds of information to the caption shrank but did not remove the gap (Sec 4 results).
- Rescaling the axis to make CIs look less separated helped somewhat; prediction intervals and HOPs did best (Abstract).
- Misperception was largest for small effects (Cohen's d about 0.25), the most common kind in research; plus-or-minus one SE bars probably mislead more than 95% CIs (Discussion).
- Ideally show both outcome and inferential uncertainty (Discussion).

Checks a skill could enforce
- For any treatment-vs-control or A/B chart, show outcome variability (raw points, a prediction interval or the outcome distribution) beside or behind the mean and its CI.
- State the effect in outcome terms in the caption (difference in units with interval, and the chance a random treated unit beats a random control unit).
- Do not rely on caption text to correct an inferential-only display.

Numbers worth keeping
- Experiment 1: 2,400 recruited, 1,743 analysed after the attention check (Sec 4).
- Mean willingness to pay 80 vs 50 "Ice Dollars" (CI vs PI, captions matching the chart); 72 vs 54 when captions explained both; Cohen's d 0.57 and 0.36; the risk-neutral value was 17.5, and the PI group was 20-30 closer to it (Sec 4, Fig. 2).
- Experiment 2: 1,830 analysed; small effect: CI 88, rescaled CI 70, PI 52, HOPs 49 (normative 17.5); large effect (normative 65): PI and HOPs near normative, CI groups above it; no significant difference between PI and HOPs (Sec 5).

#### Zhang, Heck, Meyer, Chabris, Goldstein & Hofman (PNAS 2023), "An Illusion of Predictability in Scientific Results: Even Experts Confuse Inferential Uncertainty and Outcome Variability" (full text via PMC, extracted with the fetch tool rather than read line by line) [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10438372) (recent)
Design standards it sets
- Experts (medical providers, professional data scientists, tenure-track faculty) overestimated treatment effects when shown standard-error bars alone; adding the individual data points behind the means brought estimates close to the truth (Results, Experiments 1-3).
- Editorial judgements (appeal, sample-size adequacy, recommendation) did not change with the display, so the bias is invisible to the reader (Results).
- Recommendations: show outcome variability where possible, preferably individual outcomes alongside the estimates; avoid SE bars alone; when points are impractical (large or skewed data) consider partial dependence plots, gradient or violin plots, HOPs or quantile dotplots; present both views side by side (Discussion).

Checks a skill could enforce
- A chart of group means from an experiment must also show the observations (jittered points, or a distribution summary for large n).
- Never show SE bars alone for an effect claim.

Numbers worth keeping
- Medical providers (N=163): estimated probability of superiority 89% with SE bars vs 66% with SD bars when the truth was 72%; 86% vs 67% when the truth was 76%; only 36% of SE-first participants correctly identified what the bars showed (Experiment 1, Fig. 2, SI).
- Data scientists (about 160 analysed): 76% with SE only vs 61% with SE plus points (truth 59%); answers above 90%: 35% vs 6% (Experiment 2, Fig. 3).
- Faculty (339 completed part 2): 68% SE only vs 60% SE plus points (truth 59%); answers of 90% or more: 21% vs 11% (Experiment 3, Fig. 3).

#### Kale, Nguyen, Kay & Hullman (IEEE InfoVis 2018, TVCG 2019), "Hypothetical Outcome Plots Help Untrained Observers Judge Trends in Ambiguous Data" (full text) [PDF](https://mucollective.northwestern.edu/files/2018-HOPsTrends-InfoVis.pdf)
Design standards it sets
- When judging which of two underlying trends produced a noisy time series, people needed less evidence with HOPs (animated draws) than with error bars, and less than with static line ensembles (Abstract; Sec 4-5 results).
- Faster frame rates reduced the HOPs advantage (Sec 5 results).
- In an analysis of uncertainty graphics in the news, most reader questions involved comparisons (Sec 3).

Checks a skill could enforce
- For interactive or web output where the claim concerns a trend under sampling noise, offer HOPs at a moderate frame rate; for static output, use another display (static ensembles did worse than HOPs in this task).

Numbers worth keeping
- Experiment 1: 62 recruited, 50 analysed; just-noticeable difference lower with HOPs than error bars (estimate -0.68, CI -1.19 to -0.14, p=0.02) (Sec 4 results).
- Experiment 2: HOPs vs line ensembles estimate -1.22 (CI -2.18 to -0.26, p=0.01); fast HOPs vs ensembles -0.74 (not reliable) (Sec 5 results).
- News analysis: 64 of 87 questions (73.6%) involved comparisons (Sec 3).

#### Kale, Kay & Hullman (IEEE VIS 2020, TVCG 2021), "Visual Reasoning Strategies for Effect Size Judgments and Decisions" (full text) [arXiv PDF](https://arxiv.org/pdf/2007.14516)
Design standards it sets
- Across 95% intervals, HOPs, densities and quantile dotplots, users underestimated effect size; adding a mean mark had small biasing effects; the display that gave the least biased effect-size estimates was not the one that gave the best decisions (Abstract; Sec 5).
- Most users judged effect size by the distance between distributions or means, so designers should note when distance will mislead (Sec 6).

Checks a skill could enforce
- Print the effect size in the caption (probability of superiority or difference with interval) instead of leaving readers to infer it from visual distance.
- When axis scale makes small effects look far apart (or large ones close), say so or show the effect on a reference scale.

Numbers worth keeping
- 879 recruited, 622 analysed (Sec 3.8).
- Average effect-size estimation error in probability-of-superiority points, without means: quantile dotplots 8.6, HOPs 14.0, intervals 14.8, densities 12.4 (Sec 5).
- 357 of 442 users (80.8%) relied on distance between distributions or means (Sec 6).

#### Fernandes, Walls, Munson, Hullman & Kay (CHI 2018), "Uncertainty Displays Using Quantile Dotplots or CDFs Improve Transit Decision-Making" (full text) [PDF](https://mucollective.northwestern.edu/files/2018-UncertainBusDecisions-CHI.pdf)
Design standards it sets
- In an incentivised when-to-leave-for-the-bus task, quantile dotplots gave the best and most consistent decisions; CDF plots nearly as good; both beat textual uncertainty, whose results depended on which interval (60%, 85%, 99%) was stated; point estimates alone did worst (Abstract; Results).

Checks a skill could enforce
- For predictions that feed a decision (arrival times, demand, delivery dates), show a quantile dotplot (about 20-50 dots) or a CDF, not a point estimate or a bare text interval.

Numbers worth keeping
- 408 Mechanical Turk Masters, 40 trials each (Method).
- Quantile dotplot with 50 dots: expected payoff 97% of optimal (CI 95-98%), 5 points above the no-uncertainty control (CI 2-8); within-person SD 3 points (CI 2-4), 4 below control (Abstract).

#### Kay, Kola, Hullman & Munson (CHI 2016), "When (ish) is My Bus? User-centered Visualizations of Uncertainty in Everyday, Mobile Predictive Systems" (full text) [PDF](https://vis.mit.edu/classes/6.859/readings/pdfs/Kay-WhenishIsMyBus.pdf)
Design standards it sets
- Introduces quantile dotplots, a discrete frequency-framed version of a density plot for small screens; they reduced the variance of people's probability estimates about 1.15 times compared with density plots and gave more confident estimates (Abstract).
- Point estimate and probabilistic estimate should sit in the same place so looking at one means seeing the other (Design section).

Checks a skill could enforce
- Low-count quantile dotplots for distributions shown to non-experts; point estimate drawn on the distribution, not in a separate panel.

Numbers worth keeping
- Survey of 172 transit-app users for requirements; controlled experiment with at least 100 participants per layout (Survey; Experiment).
- About 1.15x lower variance of probability estimates with dotplots (Abstract).

#### Padilla, Kay & Hullman (book chapter, preprint 2020, published 2021/2022), "Uncertainty Visualization" (full text, personal-use preprint) [PDF](https://moodle2.units.it/pluginfile.php/466375/mod_resource/content/0/Uncertainty_Visualization_Padilla_Kay_Hullman_2020.pdf)
Design standards it sets
- Interval displays (error bars, box plots) have widely documented problems and are hard for experts and novices; errors persist even with extensive instructions (Introduction).
- "Visual boundaries = cognitive categories": a crisp boundary makes readers treat continuous uncertainty as in/out. The hurricane "cone of uncertainty" (a 66% interval on the storm's path) is read as a danger zone with safety outside it, even by people given correct instructions (Visual Boundaries section).
- The deterministic construal error (reading uncertainty as a deterministic quantity) appears with visualizations but not with text descriptions of the same information (Deterministic Construal section).
- Frequency framing (icon arrays, quantile dotplots) matches how people reason and helps low-numeracy readers; for icon arrays show the whole and use the same denominator when comparing; HOPs force viewers to account for uncertainty (Frequency Framing; HOPs sections).

Checks a skill could enforce
- No crisp-edged bands or contours for continuous uncertainty in decision charts, or pair them with a gradient or an ensemble of draws.
- Probabilities phrased as frequencies ("about 3 in 10") in captions for lay audiences; icon arrays compared on a common denominator.

Numbers worth keeping
- Review chapter; its numbers are those of the studies it summarises (cone = 66% interval).

#### Hullman (IEEE VIS 2019, TVCG 2020), "Why Authors Don't Visualize Uncertainty" (full text) [arXiv PDF](https://arxiv.org/pdf/1908.01697)
Design standards it sets
- Authors acknowledge uncertainty matters yet routinely omit it; the paper models omission as rhetoric (a cleaner, more credible-seeming message) and argues uncertainty communication limits the inferences viewers can draw (Abstract).

Checks a skill could enforce
- If a chart supports an inference (comparison of estimates, forecast, sample-based estimate), show uncertainty or say in the caption why it is omitted. An agent cannot use "no access" or "can't compute" as reasons, two of the common ones below.

Numbers worth keeping
- Of 612 visualizations in 121 articles from leading data-journalism, social-science and economic sources (February 2019), 449 (73%) presented data meant for inference, but only 14 (3%) showed uncertainty visually (Introduction).
- Survey of 90 authors plus 13 interviews: over a third said 10% or fewer of their charts showed uncertainty; a quarter said 50% or more; nearly half had planned to show it and dropped it (Sec 4).
- Reasons for dropping it: not wanting to confuse or overwhelm (53/85, 62%), no access to the uncertainty (40/85, 47%), not knowing how to calculate it (22/85, 26%), not wanting the data to seem questionable (15/85, 17%) (Sec 4.2).

#### Helske, Helske, Cooper, Ynnerman & Besançon (IEEE TVCG 2021), "Can Visualization Alleviate Dichotomous Thinking? Effects of Visual Representations on the Cliff Effect" (full text) [arXiv PDF](https://arxiv.org/pdf/2002.07671)
Design standards it sets
- Researchers' confidence drops sharply around p=0.05 (the "cliff effect"); a classic CI plot did not fix it and may worsen it relative to text with p-values; gradient and violin CI plots halved the drop (Discussion).
- Participants liked CI plots for being quick to read; a discrete violin CI was most preferred in the two-sample experiment (Sec 5-6).

Checks a skill could enforce
- No "significant / not significant" framing in titles; report the estimate and interval.
- For inferential claims near a threshold, prefer gradient or violin intervals over capped bars.

Numbers worth keeping
- 114 respondents with statistics expertise, 113 analysed (Sec 4).
- Mean drop in confidence around p=0.05: 0.29 with a classic CI (about a third of the scale) vs 0.15 for gradient and violin CIs; text with p-values in between (Sec 4 results, Fig. 4).
- Largest cliff effects among statistics and machine-learning experts (Sec 4).
- Discrete violin CI most preferred by an estimated 42% (Experiment 2 rankings).

### Inferences
- Most-supported rule: when the reader's question is about individual outcomes or the size of an effect (A/B tests, treatment comparisons), show outcome variability (raw points or a predictive distribution), not only the uncertainty of the mean ([Hofman et al.](https://mucollective.northwestern.edu/files/2020-Visualizing-Inferential-Uncertainty.pdf); [Zhang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10438372); [Padilla et al.](https://moodle2.units.it/pluginfile.php/466375/mod_resource/content/0/Uncertainty_Visualization_Padilla_Kay_Hullman_2020.pdf)).
- Text fixes less than design does: caption explanations narrowed but did not close the CI vs PI gap ([Hofman et al.](https://mucollective.northwestern.edu/files/2020-Visualizing-Inferential-Uncertainty.pdf)); textual intervals gave worse decisions than dotplots ([Fernandes et al.](https://mucollective.northwestern.edu/files/2018-UncertainBusDecisions-CHI.pdf)); instructions did not undo the cone misreading ([Padilla et al.](https://moodle2.units.it/pluginfile.php/466375/mod_resource/content/0/Uncertainty_Visualization_Padilla_Kay_Hullman_2020.pdf)). But text is still needed to label what bars mean, since even experts could not say ([Belia et al.](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:16392994%20AND%20SRC:MED&resultType=core&format=json); [Zhang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10438372)) and to print the effect size, because most readers judge it from visual distance ([Kale et al. 2021](https://arxiv.org/pdf/2007.14516)).
- Direction of bias depends on the display: inferential intervals led to overestimating effects ([Hofman et al.](https://mucollective.northwestern.edu/files/2020-Visualizing-Inferential-Uncertainty.pdf); [Zhang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10438372)), while outcome-distribution displays led to underestimating them ([Kale et al. 2021](https://arxiv.org/pdf/2007.14516)). For an A/B chart this argues for two explicit statements: "is the difference real?" (estimate and CI of the difference) and "how much does it matter per unit?" (outcome distribution or probability of superiority), each labelled with the question it answers.
- Hard edges create categories ([Padilla et al.](https://moodle2.units.it/pluginfile.php/466375/mod_resource/content/0/Uncertainty_Visualization_Padilla_Kay_Hullman_2020.pdf)); capped CIs encourage threshold thinking ([Helske et al.](https://arxiv.org/pdf/2002.07671)); filled bars bias reading towards the inside ([Correll & Gleicher](https://graphics.cs.wisc.edu/Papers/2014/CG14/Preprint.pdf)). Softer encodings (gradients, violins, dotplots, HOPs) consistently did better in the studies read.
- For forecasts and decisions, frequency displays are the best-supported static option ([Fernandes et al.](https://mucollective.northwestern.edu/files/2018-UncertainBusDecisions-CHI.pdf); [Kay et al.](https://vis.mit.edu/classes/6.859/readings/pdfs/Kay-WhenishIsMyBus.pdf)); HOPs need animation, which static agent output cannot provide ([Kale et al. 2019](https://mucollective.northwestern.edu/files/2018-HOPsTrends-InfoVis.pdf)).
- Uncertainty is the most commonly omitted element in practice (3% of inferential news charts) and authors' main fear is confusion ([Hullman 2020](https://arxiv.org/pdf/1908.01697)); the evidence above suggests the confusion comes from the encoding chosen, not from showing uncertainty as such.

### Gaps
- I did not read a 2022-2026 study specifically on A/B-test dashboards for product teams; Zhang et al. 2023 (experts reading treatment effects) is the closest. A search for forecast-display studies (for example COVID forecast visualizations) failed on a rate limit, so recent forecast-chart evidence is missing here.
- Belia et al. and Cumming & Finch were read at abstract level only; their specific error-bar overlap rules are not verified in these notes.
- Evidence that gradient or violin intervals help general audiences (not only researchers) is thinner than for dotplots; Correll & Gleicher used crowd workers, Helske et al. used experts.

## Q4. Misleading charts: which features mislead most, and how large are the effects?

### Takeaway
Two different pictures emerge. Catalogues of charts people call bad or misleading are dominated by visible construction problems: truncated axes, 3D, dual axes, missing titles and labels, and marks whose size is out of proportion to the data. But in misleading chart posts that actually circulate, the chart itself is usually fine and the deception is in the reasoning wrapped around it: cherry-picked windows, arbitrary thresholds, causal claims, missing base rates, and text that claims more than the chart shows (only 11% of misleading COVID-19 chart posts broke common design rules). Where effects were measured, truncation reliably inflates perceived effect size and is not cancelled by marking the axis break, and exaggerated titles draw eyes away from the axes. A self-check needs both a construction screen (code and render) and a claim screen (title and caption against the data).

### Cited findings (source by source)

#### Lo, Gupta, Shigyo, Wu, Bertini & Qu (EuroVis 2022, Computer Graphics Forum), "Misinformed by Visualization: What Do We Learn From Misinformative Visualizations?" (full text) [arXiv PDF](https://arxiv.org/pdf/2204.09548)
Design standards it sets
- A taxonomy of 74 issue types in 12 categories along a five-stage process from data input to interpretation; research has focused on a few tricks (truncated axis, area encoding, 3D) while informal fallacies (cherry-picking, false causal links) enter at the input and interpretation stages (Abstract; Sec 1, 4).
- Issues split into those that distort (reader gets a different message) and those that confuse (reader gets nothing) (Sec 3).

Checks a skill could enforce (the most common issues make a ready checklist)
- Construction: truncated axis, 3D, dual axis, inconsistent tick intervals, inconsistent bin sizes, inverted axis, inappropriate axis range, area or pictorial encodings, misrepresentation (marks not proportional to values).
- Completeness: title, axis titles, legend, value labels where needed, units.
- Claim: misleading claim, misleading title, misleading annotation, invalid comparison, correlation presented as causation, hidden uncertainty, selective or dubious data.

Numbers worth keeping
- 129,125 images collected; 6,500 examined; 1,979 were candidate visualizations; 1,143 were tagged with issues (Sec 1, 3).
- Most frequent issues (counts from Fig. 1): truncated axis 171 (1st), 3D (2nd), missing title 94 (3rd), dual axis 78 (4th), misrepresentation 65 (5th), missing axis title 62 (6th), inconsistent tick intervals 52 (7th), missing legend 52 (8th); also inappropriate axis range 32, area encoding 35, inverted axis 19, misleading claim 17, invalid comparison 16, correlation-not-causation 7, misleading annotation 7, hidden uncertainty 4, misleading title 3 (Sec 4; Fig. 1).

#### Lisnic, Polychronis, Lex & Kogan (CHI 2023), "Misleading Beyond Visual Tricks: How People Actually Lie with Charts" (lab blog summary only; the paper PDF was too large to fetch) [blog](https://vdl.sci.utah.edu/blog/2023/04/17/misleading/) (recent)
Design standards it sets
- In COVID-19 chart posts on Twitter, misleading posts mostly paired sound charts with faulty reasoning: cherry-picking (a favourable time window), arbitrary thresholds, causal inference from a pattern, comparing data of unequal validity (for example different testing rates), ignoring statistical nuance such as base rates, and misrepresenting scientific results.
- Most misleading charts were screenshots of official or data-portal charts, reframed by the poster's text; the authors call such charts vulnerable to misinterpretation.
- Recommendations: designers should anticipate biased readings, warn about cherry-picking and spurious correlation in exploration tools, communicate uncertainty, and annotate sharp rises or drops with their explanation.

Checks a skill could enforce
- Window robustness: re-run the claim on a wider or shifted date range; flag if it reverses.
- Thresholds in titles must come with a justification or reference.
- Normalisation: rates per population or per test where groups differ in size or exposure.
- Comparability: flag comparisons of series collected under different definitions.
- Anomalies (spikes, drops, breaks in series) get an annotation saying what happened.

Numbers worth keeping
- 10,000 Twitter posts with COVID-19 visualizations; of posts that interpreted charts, 84% were misleading; 11% of misleading posts violated common design guidelines (such as truncated or dual axes); fewer than 1% misread the chart because of a visual trick (blog).

#### Correll, Bertini & Franconeri (CHI 2020), "Truncating the Y-Axis: Threat or Menace?" (full text) [arXiv PDF](https://arxiv.org/pdf/1907.02035)
Design standards it sets
- Truncating the y-axis raises perceived effect size in both bar and line charts, and visual signals of truncation (broken axes, bars running off the chart) did not remove the effect; judgements of effect size seem visual rather than numerical (Discussion).
- The authors reject a blanket "always start at zero" rule; designers cannot avoid deciding how big an effect should look and should consider the scale of meaningful effect sizes (Discussion).
- Secondary, as cited here: Pandey et al. (CHI 2015) found people rate differences as larger in bar charts whose y-axis does not start at zero; Witt found least error in categorising effect sizes when the y-range spans about 1.5 standard deviations (Related work).

Checks a skill could enforce
- Bars (length encodings) start at zero.
- For lines and dots, choose the y-range deliberately relative to the size of a meaningful change, record the choice, and state the change in numbers in the title or an annotation.
- Do not treat an axis-break symbol as a fix for exaggeration.

Numbers worth keeping
- Experiment 1: 40 participants; truncation level strongly raised perceived severity (F(2,76)=89, p<0.0001); starting the axis at 25% rather than 0% added 0.36 on a 1-5 severity scale, while question framing changed it by only 0.07 (Experiment 1 results).
- Experiment 2: 32 participants; Experiment 3: 25 participants; design interventions did not substantially alter the exaggeration (Experiments 2-3; Discussion).

#### Lauer & O'Brien (IEEE Transactions on Professional Communication 2020), "How People Are Influenced by Deceptive Tactics in Everyday Charts and Graphs" (abstract only, via Semantic Scholar) [record](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1109/TPC.2020.3032053?fields=title,authors,year,abstract,openAccessPdf)
Design standards it sets
- Deceptive tactics made participants misread information compared with control charts for all four chart types tested (bar, line, pie, bubble); graph titles and prior data-visualization coursework did not change responses; the authors urge scrutiny of software defaults and of how readily people hand design control to software (Abstract).

Checks a skill could enforce
- Do not accept library defaults for axis ranges, aspect ratio or 3D styling without a check (inference from the abstract's warning about defaults).

Numbers worth keeping
- 329 participants, each randomly assigned one of four treatments per graph type (Abstract). Effect sizes not read.

#### Lauer & Sanchez (IEEE Transactions on Professional Communication 2023), "What Eye Tracking Can Show Us About How People Are Influenced by Deceptive Tactics in Line Graphs" (abstract only) [PDF of abstract](https://procomm.ieee.org/wp-content/uploads/2023/09/Lauer-Sanchez.pdf) (recent)
Design standards it sets
- With a rhetorically exaggerated title, participants spent significantly less time looking at both axes of line graphs; deceptive graphs drew more fixations and revisits to the plot area, while control graphs had their title and x-axis revisited more (Abstract).

Checks a skill could enforce
- Titles state magnitudes plainly (no hype words), since exaggerated titles pull attention away from the scale that would reveal the exaggeration.

Numbers worth keeping
- 57 eye-tracked participants, four line graphs (Abstract).

#### McNutt, Kindlmann & Correll (CHI 2020), "Surfacing Visualization Mirages" (full text) [arXiv PDF](https://arxiv.org/pdf/2001.02316)
Design standards it sets
- A "mirage" is a chart whose quick reading supports a message that closer inspection of the chart, data or process would undermine (Visualization Mirages section).
- Mirages arise at four stages: curating (missing or repeated records, outliers, spelling variants), wrangling (drill-down bias, different numbers of records per group, cherry-picking, analyst degrees of freedom), visualizing (non-sequitur charts, overplotting) and reading (confusing imputation, base-rate bias) (Table 1).
- Aggregates such as bar charts of means can hide distributions where a difference is driven by one outlier, a repeated value or a small sample (Fig. 1).

Checks a skill could enforce (metamorphic tests: change something that should not matter and see whether the chart's message changes)
- Shuffle: permute input row order and re-render; if pixels change, there is overplotting.
- Bootstrap: resample rows within each bar many times; if the bar order flips often, the difference is fragile (outliers or small n).
- Contract records: check for large differences in group sizes behind compared aggregates.
- Report n per group on aggregated charts.

Numbers worth keeping
- Conceptual and technique paper; no effect sizes on readers.

#### Ge, Cui & Kay (CHI 2023), "CALVI: Critical Thinking Assessment for Literacy in Visualizations" (abstract from project page, plus the follow-up A-CALVI paper; full PDF exceeded the fetch limit) [project page](https://mucollective.northwestern.edu/project/2023-calvi); [A-CALVI, arXiv 2308.14147](https://arxiv.org/html/2308.14147) (recent)
Design standards it sets
- Defines "misleaders" as construction choices that lead to conclusions the data do not support, and builds a test from a design space of misleaders by chart type (project page abstract).
- The follow-up paper reports CALVI was generated from 11 misleaders and 9 chart types; overplotting and missing data are among the hardest misleaders to spot; the two scale-manipulation misleaders (inappropriate scale range, inappropriate use of scale functions) behave alike (A-CALVI Sec 2.1, 4.6, 7.2).

Checks a skill could enforce
- Include overplotting and missing data in the self-screen, since readers rarely catch them unaided.

Numbers worth keeping
- 497 participants in the test tryout; final bank of 45 items (project page).
- In A-CALVI: the two scale-manipulation misleaders correlate at 0.75 (CI 0.58-0.89) (Sec 7.2).

#### Wainer (The American Statistician 1984), "How to Display Data Badly" (full text) [PDF](https://sites.stat.columbia.edu/gelman/communication/Wainer1984.pdf)
Design standards it sets (as twelve ironic rules for bad display)
- (1) Show as few data as possible; (2) hide the data you do show; (3) ignore the visual metaphor (marks not proportional to values); (4) only order matters; (5) graph data out of context; (6) change scales mid-axis; (7) emphasise the trivial; (8) jiggle the baseline; (9) "Austria first" (sort by something unrelated to the data, such as alphabetically); (10) label illegibly, incompletely, incorrectly or ambiguously; (11) more is murkier (extra decimal places, extra dimensions); (12) if it has been done well before, do it another way.
- The positive rule: know what the data say and let them say it with minimal adornment, regular scales and clear, full labels (Conclusion).

Checks a skill could enforce
- One scale per axis, no breaks mid-axis; aligned baselines for compared quantities; sort by value or a meaningful order unless order carries meaning; complete legible labels with units; rounding to meaningful precision; no added dimensions (3D); comparison context shown (a baseline, a prior period, a reference group).

Numbers worth keeping
- Uses a data-density index; the median graph in one government statistical source had a density of 0.6 numbers per square inch (Rule 1 discussion).

#### Cairo (W. W. Norton 2019), "How Charts Lie: Getting Smarter about Visual Information" (introduction pp. 1-7 only, scanned excerpt) [excerpt](https://lanekenworthy.net/wp-content/uploads/2020/02/reading-cairo2019pp1to7.pdf)
Design standards it sets
- Opening example: a county-level 2016 US election map, roughly 80% red by area, was used under a title about "citizens"; Cairo argued the title should match what the map shows (territory, not people), because the popular vote split 46.1% to 48.2% (Introduction).
- The book's five "charts that lie by..." chapters (poorly designed, dubious data, insufficient data, concealing or confusing uncertainty, suggesting misleading patterns) are known to me only from a search-result snippet of the table of contents, not from reading; [Lo et al.](https://arxiv.org/pdf/2204.09548) describe the book as focusing on dubious data and authors' intended messages rather than visual tricks (Sec 2).

Checks a skill could enforce
- The title's unit of analysis (people, counties, dollars, cases) matches what the marks encode; area-based maps are not used to claim counts of people without normalisation.

Numbers worth keeping
- About 80% red map area vs a 46.1%-48.2% popular vote split (Introduction).

#### Lan & Liu (arXiv 2407.11497, v3 November 2024), "'I Came Across a Junk': Understanding Design Flaws of Data Visualization from the Public's Perspective" (full text) [arXiv PDF](https://arxiv.org/pdf/2407.11497) (recent)
Design standards it sets
- A taxonomy of 76 flaws in three high-level categories (misinformation, uninformativeness, unsociability) and ten subcategories, derived from charts the public flagged as bad (Abstract; Sec 3).
- Practitioners in focus groups gave seven causes: pursuing communication intents, lack of literacy, pursuit of aesthetics, hard-to-handle data, tool limits, compromise with clients (who want something "cool", such as 3D) and poor team collaboration; the authors stress these are post-hoc explanations (Sec 4).

Checks a skill could enforce
- Proportionality: rendered bar length or area divided by value is constant across marks (a lie-factor check).
- Part-to-whole: pie and donut slices sum to 100% and categories do not overlap.
- No 3D effects; one scale per axis; no overlapping marks hiding data.

Numbers worth keeping
- 2,227 flawed visualizations from an online gallery (Sec 3).
- Most frequent flaws: data-visual disproportion 730, 3D effect 332, misuse of part-to-whole 265, irregular segmentation or shaping 210, visualization as decoration 140, too many categories or colours 139, overlapping marks 116, multiple scales 105; subcategories: inaccuracy 1,328, low readability 454, incompatibility 392, ambiguity 391, low efficiency 315 (Sec 3.3.1).
- Chart types: pie 394 (18%), donut 345 (15%), bar 343 (15%) (Sec 3.3.1).

#### Fu, Zhou, Jin, De Choudhury, Bearfield & Stasko (arXiv 2607.10523, July 2026), "How Data Narratives Go Wrong: A Taxonomy of Issues Across the Data Communication Process" (first half of the HTML read via the fetch tool) [arXiv HTML](https://arxiv.org/html/2607.10523v1) (recent, preprint)
Design standards it sets
- TIC, a taxonomy of issues in six dimensions: data, quantitative analysis, visual encoding, text and rhetoric, reasoning, and interpretation (Table II, Sec IV).
- The text dimension names numeric inaccuracy, rhetorical overstatement (hyperbole, overstated certainty), semantic ambiguity (vague scope or metric) and visual-text mismatch (title slant, misleading annotations, inaccurate description of the visual) (Table II).
- The visual dimension includes axis and scale manipulation, aspect-ratio distortion, area-as-quantity, inconsistent binning or ticks, 3D, over-annotation and clutter, missing encoding annotations, and missing visual uncertainty (Table II).
- Recommended checks for authors and editors: verify numbers against sources; check visual-text alignment (for example a "sharp decline" claim over a rising line); prompt for missing timeframe, geography and units; flag vague or overstated language; flag cherry-picking and unsupported causal links (Sec VI-D).

Checks a skill could enforce
- All of the recommended checks above are directly testable on a chart's data, title and caption.

Numbers worth keeping
- 700 narratives: 300 fact-checked claims (mostly text), 200 chart posts (100 COVID-19 visualization posts from X and 100 chart-annotation pairs from a chart fact-checking dataset), 200 items from three controversial websites (Table I).
- Overall prevalence: numeric inaccuracy 20.2%, visual-text mismatch 16.6%, selective reasoning 14.5%; in the chart-post corpus visual-text mismatch was 41.9% and causal reasoning errors 23.8% (Sec IV-C, Fig. 6).

#### Szafir (ACM Interactions 2018), "The Good, the Bad, and the Biased: Five Ways Visualizations Can Mislead (and How to Fix Them)" (abstract only, via Semantic Scholar) [record](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1145/3231772?fields=title,authors,year,abstract,openAccessPdf)
- The abstract frames the piece as a review of common practices that hinder analysis, with an opening example of a bar chart that makes one method look twice as effective when the true difference is 5%. The five ways and fixes were not read.

### Inferences
- A self-check needs two screens. Construction misleaders are detectable from code and render: truncated or arbitrary axis ranges, dual axes, 3D, disproportionate area or pictorial marks, inconsistent ticks or bins, inverted or mid-axis scale changes, irrelevant sort order, missing titles, labels, units or legend ([Wainer](https://sites.stat.columbia.edu/gelman/communication/Wainer1984.pdf); [Lo et al.](https://arxiv.org/pdf/2204.09548); [Lan & Liu](https://arxiv.org/pdf/2407.11497); [Correll et al.](https://arxiv.org/pdf/1907.02035)). Claim misleaders need the data and the text: cherry-picked windows, arbitrary thresholds, causal wording, missing normalisation, non-comparable data, outlier- or small-n-driven differences, hidden uncertainty, title-chart mismatch ([Lisnic et al. blog](https://vdl.sci.utah.edu/blog/2023/04/17/misleading/); [Fu et al.](https://arxiv.org/html/2607.10523v1); [McNutt et al.](https://arxiv.org/pdf/2001.02316)).
- Frequency is not harm. The catalogues count what people complain about; the measured harm data are thinner. The best-measured effect read here is truncation's inflation of perceived severity, robust across chart types and not fixed by break marks ([Correll et al.](https://arxiv.org/pdf/1907.02035)).
- Wording is part of deception: exaggerated titles reduce attention to axes ([Lauer & Sanchez](https://procomm.ieee.org/wp-content/uploads/2023/09/Lauer-Sanchez.pdf)), and visual-text mismatch was the most common issue in chart posts in the 2026 taxonomy ([Fu et al.](https://arxiv.org/html/2607.10523v1)). This links Q4 back to Q1: the title-data agreement check is also a deception check.
- Disagreement: [Lauer & O'Brien](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1109/TPC.2020.3032053?fields=title,authors,year,abstract,openAccessPdf) report that titles did not change answers, while Kong et al. found titles drove the recalled message ([2018](https://mail.zcliu.cs.umd.edu/vistitles/CHI18-VisTitles.pdf), [2019](https://mail.zcliu.cs.umd.edu/vistitles/degree-of-misalignment-CHI19.pdf)). The tasks differ (answering a specific question with the chart in view vs recalling the main message later), so titles may matter most for what people remember and repeat.
- Wainer's 1984 list and the 2022-2024 catalogues overlap heavily (hiding data, out-of-context graphs, scale changes, poor labels, extra dimensions), which suggests the construction screen is stable knowledge; the newer work adds the reasoning layer.

### Gaps
- Pandey et al. (CHI 2015), the main controlled study of deception effect sizes for several classic tricks, was not accessible (closed; ACM returned 403); its numbers are absent except for Correll et al.'s one-line description.
- Szafir 2018, Lauer & O'Brien 2020 and Lauer & Sanchez 2023 were read at abstract level only; CALVI and Lisnic et al. were not read in full (PDFs exceeded the fetch size limit).
- I found no study comparing the harm of different tricks on one common scale; the field reports frequencies or single-trick effects.


## Synthesis

Rules are grouped by topic. "Support" counts the sources in the notes above whose own findings or recommendations back the rule. "(abstract)" marks sources read only at abstract level; support that rests on my inference rather than on a source's own advice is labelled as inference. Source names link to the same URLs as above (the link definitions sit at the end of the file). Coverage: 37 sources, of which 5 were read at abstract level, 4 in part and 3 skimmed. Eight are recent (2023-2026): Stokes et al. 2024, Zhang et al. 2023, Lisnic et al. 2023, Lauer & Sanchez 2023, CALVI 2023, Lan & Liu 2024, and two 2026 preprints, Fu et al. and Lim et al.

### Recurring rules

#### Text: titles, captions and annotations

**R1. One claim per figure; design out competing patterns.** Support: 4.
- [Kim 2021][kim21]: readers report the chart's most prominent feature, whatever the caption says. [Lim 2026][lim26] (preprint): charts with several competing features split readers even under long, explicit titles. [Xiong curse][xiong-curse]: the author's blind spot is worst when several patterns compete. [Ajani 2021][ajani21]: focusing on one highlighted subset beat clutter for memory of the story.
- Check: list the candidate patterns in the plotted data (largest change, extremes, crossings, gaps). If a pattern other than the claimed one is visually larger, subset, highlight or split the chart.

**R2. The title states that claim as a sentence at the top: not a topic label, not a description of the encoding.** Support: 7.
- [Borkin 2016][borkin16]: titles were fixated 59% of the time when present, more often at the top (76%) than at the bottom (63%); 46% of recall descriptions restated the title; stating the message twice raised description quality (1.99 vs 1.59). [Ajani 2021][ajani21]: a headline title is part of the "focus" treatment that improved memory. [Stokes 2022][stokes22]: trend statements are echoed most when they are the title. [Lim 2026][lim26]: longer titles that spell out the pattern raised agreement. [Kong 2018][kong18]: 65% of recalled main messages reflected the title. [Kong 2019][kong19]: recalled messages matched the title about twice as often as the visual (133 vs 68 of 398). [Kim 2021][kim21]: captions that only describe the axes had no effect.
- Limits: titles shape memory more than in-the-moment reading ([Kim 2021][kim21]; [Stokes 2024][stokes24]); [Lauer & O'Brien 2020][lauer20] (abstract) found titles did not change answers.
- Check: a title exists above the plot, contains a verb, and names the measure and the direction or comparison. Reject "X by Y" and "Chart of ..." titles.

**R3. The title's claim is true of the data and describes the feature the chart makes most prominent. When they differ, change the chart (highlight, subset, annotate, careful crop) or change the title.** Support: 9.
- [Kim 2021][kim21]; [Kong 2019][kong19] (miscued and contradictory titles; title credibility fell most as misalignment grew); [Lim 2026][lim26]; [Ajani 2021][ajani21]; [Stokes 2024][stokes24] (text at odds with what readers see costs credibility); [Xiong curse][xiong-curse] (authors overrate the salience of what they already know); [Cairo 2019][cairo19] (intro only; the title must match what the marks encode); [Fu 2026][fu26] (visual-text mismatch was the most common issue in chart posts, 41.9%); [Lo 2022][lo22] (misleading title, claim and annotation categories).
- Check: parse the direction words and the entity in the title and test them on the data; fail on contradiction. Compute the most prominent feature and require the title to name it, or require the chart to emphasise the titled feature.

**R4. Wording is specific and neutral.** Name the measure, unit, population and time window; describe rather than evaluate; no hype or charged words; when two plotted series disagree, do not title only one. Support: 6.
- [Kong 2018][kong18] (one-variable "statistics frame" titles slant while looking neutral; 30% of titles written to be neutral were slanted); [Kong 2019][kong19] (flag charged words); [Stokes 2024][stokes24] (one-sided text raised perceived bias with little effect on predictions); [Fu 2026][fu26] (rhetorical overstatement; vague scope or metric); [Lauer & Sanchez 2023][lauer23] (abstract; exaggerated titles cut looking time on both axes); [Cairo 2019][cairo19] (counties are not citizens).
- Check: title nouns match a series or axis label; scan for intensifiers and evaluative adjectives; flag a title that names one of several series moving in opposite directions; time window, place and unit appear in the title, subtitle or axes.

**R5. Annotations sit at the marks they explain and serve the title's claim.** Numbers and event notes go by the point, encoding notes by the axis; anomalies get an explanation; numbers are computed from the data. Support: 5.
- [Stokes 2022][stokes22] (context annotations made context takeaways 6.1x likelier than statistical ones did; encoding notes were echoed 11.3x more often by the axis than in the title); [Ren 2017][ren17] (annotations target marks, axes or regions; data-driven annotations); [Ajani 2021][ajani21] (annotations linked to the highlighted marks); [Kim 2021][kim21] (external context raised uptake of the captioned feature); [Lisnic 2023][lisnic23] (blog; explain sharp rises and drops).
- Counterpoint: [Stokes 2024][stokes24] found placement (title vs annotation) changed neither predictions nor bias ratings, and external-context text raised bias attributions.
- Check: each annotation has a target (mark, value or range) within a set distance, with a leader line or highlight; every number in the text equals the value computed from the plotted data.

#### Uncertainty

**R6. Show uncertainty whenever the chart supports an inference** (a comparison of estimates, a forecast, a sample estimate), or say in the caption why it is absent. Support: 8.
- [Hullman 2020][hullman20] (3% of inferential news charts showed it; omission works as rhetoric); [Hofman 2020][hofman20] (show both outcome and inferential uncertainty); [Zhang 2023][zhang23]; [Padilla et al. chapter][padilla]; [Hullman & Diakopoulos 2011][hd11] (stating uncertainty as provenance); [Lisnic 2023][lisnic23] (blog); [Lo 2022][lo22] (hidden uncertainty); [Fu 2026][fu26] (missing visual uncertainty).
- Check: a chart that compares estimates or shows a forecast has an interval, band, distribution or draws, or its caption says why not.

**R7. Label exactly what an interval shows** (SD, SE, 95% CI, prediction interval) and whether groups are paired or independent; plot the interval of the quantity the claim is about. Support: 3.
- [Belia 2005][belia05] (abstract; published researchers confused CI and SE bars); [Cumming & Finch 2005][cumming05] (abstract-level summary); [Zhang 2023][zhang23] (only 36% of medical providers who saw SE bars first identified what the bars showed).
- Check: the legend or caption names the interval type and level; in paired designs the plotted interval is the interval of the difference.

**R8. For effect claims (A/B tests, treatment vs control), show outcome variability next to the estimate**: raw points, a prediction interval or the outcome distribution beside the mean and its CI. Never SE bars alone. Support: 4.
- [Hofman 2020][hofman20] (CIs vs PIs: willingness to pay 80 vs 50, d=0.57); [Zhang 2023][zhang23] (experts' overestimates shrank when the points were added); [McNutt 2020][mcnutt20] (means hide differences driven by outliers or small n); [Padilla et al. chapter][padilla] (interval displays are hard for experts and novices alike).
- Nuance: [Kale 2021][kale21] found effect sizes underestimated with outcome-distribution displays too, and the display that gave the best estimates was not the one that gave the best decisions.
- Check: charts of experimental group means also draw the observations (jittered points, or a distribution for large n), report n per group, and keep their order under a bootstrap test.

**R9. Prefer soft-edged and frequency-framed encodings.** Use a point with an interval, or gradient or violin intervals, rather than bars with error bars or hard capped intervals; quantile dotplots or CDFs for forecasts that feed decisions; animated draws (HOPs) only where animation is possible. Support: 9.
- [Correll & Gleicher 2014][cg14] (within-the-bar bias); [Helske 2021][helske21] (gradient and violin CIs halved the cliff effect, 0.15 vs 0.29); [Fernandes 2018][fernandes18] (dotplots reached 97% of the optimal payoff); [Kay 2016][kay16]; [Kale 2019][kale19]; [Kale 2021][kale21] (dotplots gave the lowest effect-size error, 8.6 vs 12.4-14.8); [Padilla et al. chapter][padilla] (visual boundaries become categories); [Hofman 2020][hofman20] (PIs and HOPs did best); [Zhang 2023][zhang23] (recommends these when plotting the points is impractical).
- Check: no filled bars with error bars for inferential means of continuous outcomes; no crisp-edged band for continuous uncertainty in a decision chart unless it is paired with a gradient or draws; forecast charts for lay readers use a dotplot or CDF.

**R10. State the magnitude in numbers.** Give the effect size or difference with its interval, the correlation, or the change; back strength words ("strong", "sharp") with computed values. Support: 4, mostly my inference from what the sources found.
- [Kale 2021][kale21] (80.8% judged effect size from visual distance); [Xiong belief][xiong-belief] (beliefs shift correlation estimates by about 0.1 r); [Hofman 2020][hofman20] (explanatory captions narrowed the CI-vs-PI gap); [Helske 2021][helske21] (all-or-nothing significance thinking).
- Caution: words correct only part of a visual impression ([Hofman 2020][hofman20]; [Correll 2020][correll20] found effect-size judgements followed the picture rather than the numbers), so R10 adds to R9 and R12; it does not replace them.
- Check: every size or strength word in the title is matched by a number in the title, subtitle or an annotation.

#### Deception screen and self-check

**R11. No causal wording, and no causal-inviting aggregation, for observational data.** Support: 4.
- [Xiong causality][xiong-causal] (two-bar charts and text read as most causal; two bins were rated 84.8 vs 63.7 for sixteen bins); [Lisnic 2023][lisnic23] (blog; causal inference from a pattern); [Fu 2026][fu26] (causal reasoning errors in 23.8% of chart posts); [Lo 2022][lo22] (correlation shown as causation).
- Check: scan the title and caption for causal verbs when the data are not from a randomised design; flag two-group bar charts made by splitting a continuous predictor.

**R12. Construction screen, run on the code and the render.** Support: 9.
- [Wainer 1984][wainer84]; [Lo 2022][lo22]; [Lan & Liu 2024][lan24]; [Correll 2020][correll20]; [Lauer & O'Brien 2020][lauer20] (abstract); [Fu 2026][fu26]; [Hullman & Diakopoulos 2011][hd11]; [CALVI][calvi]; [Szafir 2018][szafir18] (abstract).
- The most frequent catalogue items are truncated axes, 3D, missing titles and axis titles, dual axes, and marks out of proportion to values ([Lo 2022][lo22] Fig. 1; [Lan & Liu 2024][lan24] Sec 3.3.1). The best-measured harm is truncation: starting the axis at 25% rather than 0 added 0.36 on a 1-5 severity scale, and axis-break marks did not remove the effect ([Correll 2020][correll20]).
- Check: bars start at zero; line and dot y-ranges are chosen and recorded, not left to library defaults; no dual axes, 3D, mid-axis breaks or inverted axes without a stated reason; consistent ticks and bins; rendered length or area proportional to value; part-to-whole shares sum to 100%; title, axis titles, units and legend present; sort by value or by a meaningful order.

**R13. Data and reasoning screen, run on the data and the text.** Support: 8.
- [Lisnic 2023][lisnic23] (blog); [Fu 2026][fu26]; [McNutt 2020][mcnutt20]; [Lo 2022][lo22]; [Hullman & Diakopoulos 2011][hd11]; [CALVI][calvi] and [A-CALVI][acalvi] (overplotting and missing data were among the hardest misleaders to spot); [Cairo 2019][cairo19]; [Wainer 1984][wainer84] (data shown out of context).
- Check: the claim survives a wider or shifted time window; thresholds are justified; counts are normalised by population or exposure where groups differ in size; compared series share definitions and inclusion rules; n per group is shown; a row-shuffle re-render finds no overplotting; missing data are marked; a baseline or comparison period is shown.

**R14. Do not trust the author's own sense of what is obvious or neutral; test it.** Support: 3 direct, 2 partial.
- Direct: [Xiong curse][xiong-curse] (told to ignore what they knew, people still projected it onto naive viewers); [Kim 2021][kim21] (readers follow prominence, not intent); [Kong 2018][kong18] (30% of titles written to be neutral were slanted). Partial: [Lim 2026][lim26]; [Xiong belief][xiong-belief] (generic axis labels gave more accurate estimates).
- Check: a cold read of the rendered chart by a process that has not seen the analysis notes, asked for its top patterns; the claimed pattern should come first. Optionally judge a copy with generic axis labels.

**R15. Declutter, but keep the focus.** Removing clutter alone did not improve understanding; a headline, a highlight and linked annotations did. Support: 4.
- [Ajani 2021][ajani21] (decluttering raised perceived professionalism, not memory; focus made a story-relevant conclusion 2.96x likelier); [Stokes 2022][stokes22] (heavily annotated charts were preferred); [Borkin 2016][borkin16] (message redundancy); [Wainer 1984][wainer84] (minimal adornment, without hiding data).
- Counterweight: over-annotation, decoration and too many colours are catalogued flaws ([Fu 2026][fu26]; [Lan & Liu 2024][lan24]).
- Check: no gridlines, value labels or colour variation without a job; every remaining annotation serves the title's claim.

### Where sources disagree

1. **Do titles change conclusions?** Yes for recall: messages follow the title ([Kong 2018][kong18]; [Kong 2019][kong19]). No when a caption points at a feature the chart does not make prominent: readers follow the chart ([Kim 2021][kim21]). Text barely moves predictions (h=0.03-0.28) but strongly moves perceived bias (h=0.46-0.73) ([Stokes 2024][stokes24]). Titles did not change answers ([Lauer & O'Brien 2020][lauer20], abstract). My reading: the tasks differ (delayed recall, immediate takeaway, prediction, question answering). Titles govern what is remembered and how the author is judged; the picture governs what is read off. Every version argues for alignment (R3), not for persuasive titles.
2. **How much text?** More annotation was preferred and not penalised as clutter, and 14% preferred text alone ([Stokes 2022][stokes22]); declutter plus targeted annotation ([Ajani 2021][ajani21]); over-annotation and decoration are catalogued as flaws ([Fu 2026][fu26]; [Lan & Liu 2024][lan24]). Resolution (R5, R15): as much text as serves the one claim.
3. **Does context text help or hurt?** Context made the intended takeaway likelier ([Kim 2021][kim21]; [Stokes 2022][stokes22]) but raised bias attributions ([Stokes 2024][stokes24]). Keep context factual and sourced.
4. **Does placement matter?** Yes for which takeaways get echoed ([Stokes 2022][stokes22]); no for predictions or bias ratings ([Stokes 2024][stokes24]). The outcomes measured differ.
5. **Truncated axes.** Catalogues treat truncation as the top error ([Lo 2022][lo22]; [Wainer 1984][wainer84] on scale changes and baselines). [Correll 2020][correll20] shows it inflates perceived effects in bars and lines alike, yet rejects a blanket zero rule and asks designers to scale to meaningful effect sizes. Practical split: zero for bars; deliberate, recorded ranges for lines and dots, with the change stated in numbers.
6. **Over- or under-estimation of effects?** CI and SE displays led readers to overestimate effects ([Hofman 2020][hofman20]; [Zhang 2023][zhang23]); outcome-distribution displays led to underestimation ([Kale 2021][kale21]). The direction depends on display and question, so print the effect size (R10) and choose the display for the task.
7. **Is text or design the fix?** Captions narrowed but did not close the CI-vs-PI gap ([Hofman 2020][hofman20]); text intervals gave worse decisions than dotplots ([Fernandes 2018][fernandes18]); instructions did not undo the hurricane-cone misreading ([Padilla et al. chapter][padilla]). Yet the deterministic construal error appeared with visualizations and not with text ([Padilla et al. chapter][padilla]), and p-value text showed a smaller cliff effect than a classic CI plot ([Helske 2021][helske21]). Text is not uniformly weaker; it depends on which display it replaces.
8. **Preference is not accuracy.** Participants valued CI plots for being quick to read even though the classic CI plot showed the largest cliff effect ([Helske 2021][helske21]); decluttered charts looked more professional without being remembered better ([Ajani 2021][ajani21]); [Stokes 2022][stokes22] measured preference and takeaways, not accuracy. A skill should not treat "looks clean" or "readers like it" as a pass condition.
9. **How common is title-chart mismatch?** An image-based catalogue tagged few misleading titles (3), misleading claims (17) or misleading annotations (7) among 1,143 problem charts ([Lo 2022][lo22]), but studies of posts together with their text found mismatch and faulty reasoning dominant ([Fu 2026][fu26]: 41.9% visual-text mismatch in chart posts; [Lisnic 2023][lisnic23]: only 11% of misleading posts broke design rules). My inference: the mismatch mostly lives in the words around the image, so screening only the render misses it.

### Effect sizes at a glance

| What was varied | What changed | Source (location) |
|---|---|---|
| Title slant on two-variable charts | 65% of recalled main messages reflected the title; slant shifted the recalled message (chi-square 27.06, p<0.001); 80-89% still rated the chart neutral | [Kong 2018][kong18] (RQ2a-b) |
| Title misaligned with the chart | Recalled message matched the title 133 times and the visual 68 times out of 398 | [Kong 2019][kong19] (Discussion) |
| One-sided text on an ambiguous chart | Predictions barely moved (h=0.28 bar, 0.03 line); bias judgements moved a lot (h=0.73 bar, 0.46 line) | [Stokes 2024][stokes24] (Sec 3.4.1) |
| Context vs statistical annotation | Context takeaways 6.1x likelier | [Stokes 2022][stokes22] (Sec 4.2) |
| Focus (headline, highlight, linked annotation) vs clutter | Story-relevant conclusion 2.96x likelier; decluttering alone odds ratio 1.19, not significant | [Ajani 2021][ajani21] (Sec 6.2) |
| Message stated twice (title plus text) | Recall description quality 1.99 vs 1.59 | [Borkin 2016][borkin16] (Sec 6.3) |
| Two bins vs sixteen bins of correlational data | Causality rating 84.8 vs 63.7 out of 100 | [Xiong causality][xiong-causal] (Sec 5) |
| Prior belief about a relationship | Correlation estimates shifted by about ±0.1 r | [Xiong belief][xiong-belief] (Abstract; Fig. 6) |
| 95% CI vs 95% PI of a treatment | Willingness to pay 80 vs 50 (d=0.57; risk-neutral value 17.5) | [Hofman 2020][hofman20] (Sec 4) |
| SE bars vs SD bars, medical providers | Probability of superiority judged 89% vs 66% (true 72%) | [Zhang 2023][zhang23] (Exp. 1) |
| SE bars alone vs with the points, data scientists | 76% vs 61% (true 59%) | [Zhang 2023][zhang23] (Exp. 2) |
| Classic CI vs gradient or violin CI | Confidence drop at p=0.05: 0.29 vs 0.15 | [Helske 2021][helske21] (Sec 4, Fig. 4) |
| Display used to judge effect size | Error 8.6 points (quantile dotplot) vs 12.4-14.8 (density, HOPs, intervals) | [Kale 2021][kale21] (Sec 5) |
| Quantile dotplot (50 dots) for a bus decision | 97% of the optimal payoff | [Fernandes 2018][fernandes18] (Abstract) |
| Y-axis starting at 25% instead of 0 | +0.36 perceived severity on a 1-5 scale (question framing: 0.07) | [Correll 2020][correll20] (Exp. 1) |
| Inferential news charts that show uncertainty | 14 of 449 (3%) | [Hullman 2020][hullman20] (Introduction) |
| Misleading COVID-19 chart posts | 11% broke common design rules; fewer than 1% misread the chart because of a visual trick | [Lisnic 2023][lisnic23] (blog) |

### What the recent work (2023-2026) adds
- The deception problem has moved from visual tricks to the words and reasoning around sound charts ([Lisnic 2023][lisnic23]; [Fu 2026][fu26]). A self-screen that only lints the render misses most of it.
- Text's measured effect is mostly on trust: one-sided wording changes how biased the author seems far more than what readers conclude ([Stokes 2024][stokes24]).
- Confusing the uncertainty of a mean with the spread of outcomes is not a novice error: medical providers, data scientists and faculty made it ([Zhang 2023][zhang23]).
- Title wording helps most when the pattern is not already the dominant shape ([Lim 2026][lim26], preprint), so fix the chart first.
- Public complaints put disproportionate marks, 3D and part-to-whole misuse at the top ([Lan & Liu 2024][lan24]); cheap proportionality checks catch the most-flagged flaws.
- Exaggerated titles pull eyes away from the axes ([Lauer & Sanchez 2023][lauer23], abstract), and readers rarely catch overplotting or missing data unaided ([A-CALVI][acalvi]).

### Verdict on the data-writing figure rule
The rule (each figure makes one comparison and gets one sentence saying what it shows; read alone, top to bottom, the sentences make the argument) is confirmed in direction by every source that bears on it and contradicted by none. It needs five refinements:
1. **Say what the figure finds, not what it shows.** Captions that describe only the axes or encodings had no measurable effect on takeaways ([Kim 2021][kim21]; [Stokes 2022][stokes22]), and titles that state the finding were recalled better than topic labels ([Borkin 2016][borkin16]).
2. **Put the sentence on the chart as its title, at the top, and repeat it in the figure list.** Stating the message twice improved recall ([Borkin 2016][borkin16]); headline titles were part of the treatment that helped memory ([Ajani 2021][ajani21]); trend statements are echoed most from the title ([Stokes 2022][stokes22]).
3. **The sentence is only half the job.** The chart must make that claim its most prominent feature, or readers report what the chart shows instead ([Kim 2021][kim21]; [Lim 2026][lim26]; [Kong 2019][kong19]). The skill should check salience on the render and redesign until sentence and chart agree.
4. **Constrain the wording.** Name the measure, unit and scope ([Kong 2018][kong18]; [Fu 2026][fu26]); describe, do not evaluate ([Stokes 2024][stokes24]; [Lauer & Sanchez 2023][lauer23]); use association words for observational data ([Xiong causality][xiong-causal]); give the number, with its interval, when the claim is about size or strength (R10, my inference from [Kale 2021][kale21], [Hofman 2020][hofman20] and [Zhang 2023][zhang23]).
5. **"One comparison" should read "one claim".** It does not limit the chart to one piece of text: layered annotations (numbers at the marks, context for anomalies, encoding notes by the axis) helped and were preferred, provided they serve the same claim ([Stokes 2022][stokes22]; [Ajani 2021][ajani21]). Competing patterns are what must go ([Lim 2026][lim26]; [Xiong curse][xiong-curse]).

The "read the sentences alone" test is supported by message redundancy ([Borkin 2016][borkin16]) and by readers who prefer a text-only version ([Stokes 2022][stokes22]). Because text moves perceived bias strongly ([Stokes 2024][stokes24]), the stand-alone sentences must be neutral.

Suggested wording for the skill author (my synthesis, not any source's text): "Each figure makes one claim. Its title states that claim in one sentence that names the measure, unit and scope, describes the feature the chart makes most prominent, gives the number (with its interval) when the claim is about size or strength, uses association wording for observational data, and does not evaluate. Annotations at the marks serve the same claim. Read the titles alone, top to bottom: they should make the argument without the prose."

### Weak spots in the evidence
- No study read isolates a claim title against a topic title with everything else held constant: [Ajani 2021][ajani21] bundles title, colour and annotation, and [Borkin 2016][borkin16] is correlational.
- Curse-of-knowledge mitigations, including the cold-read check in R14, are untested ([Xiong curse][xiong-curse]).
- No study read tests causal against associational caption wording on the same chart.
- The harms of different misleading features have not been measured on one common scale, and Pandey et al. (CHI 2015) was not accessible.
- Samples are often small or narrow: [Ajani 2021][ajani21] N=24; [Xiong curse][xiong-curse] N=17-29 per experiment; [Lim 2026][lim26] N=42 (preprint); [Correll 2020][correll20] 25-40 per experiment. Much of the rest relies on crowd workers.
- Recent forecast-display and A/B-dashboard studies were not read (see Not read).

## Not read

Not accessible
- Pandey et al. (CHI 2015), "How Deceptive are Deceptive Visualizations?": the ACM Digital Library returned 403 and the Semantic Scholar record's abstract was cut off. The only use made of it is [Correll 2020][correll20]'s one-line description of its finding (Q4).

Abstract or summary only
- [Belia et al. 2005][belia05] (Europe PMC abstract).
- [Cumming & Finch 2005][cumming05] (summary on a library index page; the seven rules themselves were not seen).
- [Szafir 2018][szafir18] (Semantic Scholar abstract; the magazine site and ACM returned 403).
- [Lauer & O'Brien 2020][lauer20] (Semantic Scholar abstract).
- [Lauer & Sanchez 2023][lauer23] (abstract PDF).

Read in part
- [Lisnic et al. 2023][lisnic23]: the lab blog summary only; the paper PDFs exceeded the fetch size limit.
- [CALVI][calvi] (Ge, Cui & Kay 2023): the project-page abstract plus the [A-CALVI][acalvi] follow-up; the CALVI PDF exceeded the fetch size limit.
- [Cairo 2019][cairo19]: the introduction (pp. 1-7) only; the chapter list came from a search-result snippet.
- [Fu et al. 2026][fu26]: about the first half of the HTML (the fetch was truncated).
- [Zhang et al. 2023][zhang23]: through the fetch tool's extraction of the PMC full text, not line by line.
- Skimmed rather than read closely: [Hullman & Diakopoulos 2011][hd11], [Ren et al. 2017][ren17], [Padilla et al. chapter][padilla].

Found but not opened (the fetches failed on a usage limit)
- arXiv 2507.12334, "An Analysis of Text Functions in Information Visualization" (2025).
- arXiv 2607.00103, "Comparing the Emotional Impact of Thematic Versus Episodic Framing in Visualization Text" (2026).
- arXiv 2205.11911 (2022), which search results linked to text-chart integration and misinformation; title not confirmed.
- Padilla and colleagues' COVID-19 forecast-visualization studies (the search did not complete), so recent forecast-display evidence is missing.

Not pursued
- The original HOPs paper (Hullman, Resnick & Adar 2015); HOPs are covered through [Kale 2019][kale19] and [Hofman 2020][hofman20].
- Lundgard & Satyanarayan's semantic levels of chart description (used inside [Stokes 2022][stokes22]); accessibility belongs to another researcher.
- arXiv 2604.01181 (2026), on generative AI and misleading charts; LLM chart generation belongs to another researcher.
- If the brief's "Stokes & Hearst 2023" means a Stokes & Hearst paper other than [Stokes, Bearfield & Hearst 2024][stokes24], that paper was not read.

<!-- Link definitions for the Synthesis and Not read sections (same URLs as the source blocks above). -->
[kong18]: https://mail.zcliu.cs.umd.edu/vistitles/CHI18-VisTitles.pdf
[kong19]: https://mail.zcliu.cs.umd.edu/vistitles/degree-of-misalignment-CHI19.pdf
[kim21]: https://par.nsf.gov/servlets/purl/10292826
[stokes22]: https://arxiv.org/pdf/2208.01780
[stokes24]: https://arxiv.org/pdf/2401.04052
[borkin16]: https://vcg.seas.harvard.edu/publications/20150101-beyond-memorability-visualization-recognition-and-recall/paper
[ajani21]: https://par.nsf.gov/servlets/purl/10350268
[hd11]: https://mucollective.northwestern.edu/files/2011-VisRhetoric-InfoVis.pdf
[ren17]: https://sites.cs.ucsb.edu/~holl/pubs/Ren-2017-PacificVis.pdf
[lim26]: https://arxiv.org/pdf/2609.17455
[xiong-curse]: https://par.nsf.gov/servlets/purl/10196688
[xiong-causal]: https://arxiv.org/pdf/1908.00215
[xiong-belief]: https://arxiv.org/pdf/2208.04436
[belia05]: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:16392994%20AND%20SRC:MED&resultType=core&format=json
[cumming05]: https://sci.utah.edu/~kpotter/Library/Papers/cumming:2005:CIRP/index.html
[cg14]: https://graphics.cs.wisc.edu/Papers/2014/CG14/Preprint.pdf
[hofman20]: https://mucollective.northwestern.edu/files/2020-Visualizing-Inferential-Uncertainty.pdf
[zhang23]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10438372
[kale19]: https://mucollective.northwestern.edu/files/2018-HOPsTrends-InfoVis.pdf
[kale21]: https://arxiv.org/pdf/2007.14516
[fernandes18]: https://mucollective.northwestern.edu/files/2018-UncertainBusDecisions-CHI.pdf
[kay16]: https://vis.mit.edu/classes/6.859/readings/pdfs/Kay-WhenishIsMyBus.pdf
[padilla]: https://moodle2.units.it/pluginfile.php/466375/mod_resource/content/0/Uncertainty_Visualization_Padilla_Kay_Hullman_2020.pdf
[hullman20]: https://arxiv.org/pdf/1908.01697
[helske21]: https://arxiv.org/pdf/2002.07671
[lo22]: https://arxiv.org/pdf/2204.09548
[lisnic23]: https://vdl.sci.utah.edu/blog/2023/04/17/misleading/
[correll20]: https://arxiv.org/pdf/1907.02035
[lauer20]: https://api.semanticscholar.org/graph/v1/paper/DOI:10.1109/TPC.2020.3032053?fields=title,authors,year,abstract,openAccessPdf
[lauer23]: https://procomm.ieee.org/wp-content/uploads/2023/09/Lauer-Sanchez.pdf
[mcnutt20]: https://arxiv.org/pdf/2001.02316
[calvi]: https://mucollective.northwestern.edu/project/2023-calvi
[acalvi]: https://arxiv.org/html/2308.14147
[wainer84]: https://sites.stat.columbia.edu/gelman/communication/Wainer1984.pdf
[cairo19]: https://lanekenworthy.net/wp-content/uploads/2020/02/reading-cairo2019pp1to7.pdf
[lan24]: https://arxiv.org/pdf/2407.11497
[fu26]: https://arxiv.org/html/2607.10523v1
[szafir18]: https://api.semanticscholar.org/graph/v1/paper/DOI:10.1145/3231772?fields=title,authors,year,abstract,openAccessPdf
