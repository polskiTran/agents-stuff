# Experiment

Read this for a randomized test: an A/B test, a multi-variant test, a holdout of a feature. Each section below becomes a heading under Design in `study-plan.md`. The sources are listed at the end, and the section numbers cited refer to them.

## Unit and assignment

- **Randomization unit:** the user, session, device, account, market or time slot. Analyse at the same unit. When the analysis unit is smaller than the randomization unit, for example a click-through rate per page view with users randomized, compute the variance with the delta method or by bootstrapping units (Deng 2013 §4.4, Dmitriev 2017 §5.2).
- **Assignment:** how units are hashed, which keeps assignment stable across visits, and the list of concurrent experiments that could interact with this one, each with a decision on whether the two must be mutually exclusive (Fabijan 2019 §5.1).
- **Interference:** can treating one unit change another unit's outcome? Shared inventory, marketplaces, social features and shared budgets all can. When the answer is yes, randomize by cluster, market or time slot, and size the test on the number of clusters (Larsen 2024 §6). The Lyft and DoorDash pieces in `data-writing`'s `moves.md` show both the problem and a design for it.
- **Allocation:** equal splits, unless the plan says why not. With skewed measures, unequal splits distort the two tails of the test, and large shared controls interact badly with triggering and caching (Kohavi 2022 §7). Analyse only the period at full allocation, after any ramp-up.

## Who is in the test

- **Trigger condition:** the point at which a unit could first see a difference, defined from information at first exposure. Log it for control units too, so both groups are triggered the same way. State whether the estimand is the effect on triggered units or the effect diluted over everyone assigned (Kohavi 2009 §3.2.3, Fabijan 2019 §5.4).
- **Filters:** bot status, internal traffic and outlier labels are fixed at first exposure, never recomputed from behaviour after the treatment started (Fabijan 2019 §5.3).
- **Changes in who is measured:** ask whether a variant can change which units produce data at all, through crashes, speed, redirects or logging. If it can, fix it in the design, for example by logging an early first signal in both variants (Fabijan 2019 §5.2).

## Measures

- **Overall evaluation criterion (OEC):** the one primary measure, chosen for long-term value, not a short-term proxy that can be gamed. When it is a ratio, name its numerator and denominator (Kohavi 2009 §3.1, Kohavi 2013 Tenet 1). When the decision has to rest on a short-term measure, such as checkout conversion, write in the scope the long-term outcome it stands in for, and that the test does not measure it.
- **Guardrails,** each with a harm threshold that is both statistical and practical (Dmitriev 2017 §4).
- **Data-quality measures,** such as telemetry loss and bot counts, which belong to the gates.
- **Diagnostic and secondary measures,** marked as not deciding anything (Dmitriev 2017 §4).

## Size and duration

- **Minimum effect of interest** and **variance.** Take the variance from an A/A test or from historical data on the same measure and unit. At 80% power and two-sided α = 0.05, each variant needs about n = 16σ²/δ² (Kohavi 2022 §4). That formula treats units as independent. When the measure is per session and units are users with several sessions, inflate n by the design effect, measured on historical data.
- **False-positive risk.** Write the prior success rate of similar tests, π. Where none is known, published rates run from 8% to 33% of tests succeeding (Kohavi 2022 Table 2). The chance that a significant positive result is false is FPR = (α/2)(1 − π) / ((α/2)(1 − π) + power · π). At 80% power and α = 0.05, it is 22% when 10% of ideas succeed (Kohavi 2022 §3). When the risk is high, or the claim is surprising, lower α to 0.01 or 0.005 (Kohavi 2022 §3). When you keep α, write why a false win is cheap enough to accept.
- **Power from the plan, never from the result.** Power computed from the observed effect is a function of the p-value alone and says nothing new (Kohavi 2022 §5).
- **Variance reduction:** the pre-period covariate (CUPED), its window, and the rule for units with no pre-period data. The covariate must come from before the treatment started (Deng 2013 §4–6). Deng et al. report about a 50% variance reduction with one to two weeks of pre-period data. Plan with the reduction you measured on this measure, not with theirs.
- **Duration:** n divided by eligible traffic, rounded up to whole weeks, at least one week. Add a ceiling, set from the decision's deadline and from how fast units churn, because long tests lose units to cookie churn. Fix the duration before the start. Extending it after seeing results is a stopping decision made on the outcome (Kohavi 2009 §6.2.5, Dmitriev 2017 §5.6).

## Stopping and looks

Choose one:

- **Fixed horizon.** Read the result once, at the planned n. Looks before then may find bugs, but they never change the stopping time (Miller 2010).
- **A named sequential method.** A group sequential test with an alpha-spending function and a planned maximum n, or an always-valid method with its tuning parameter. Spotify uses the group sequential test. Running past the planned maximum n inflates false positives (Schultzberg and Ankargren 2023).

Place looks at the ends of whole weeks. Simulate the boundaries under no effect before the freeze: the false-positive rate across all looks comes out at α (`SKILL.md` step 8).

Separately, write a **harm-abort rule** for guardrails, with its own valid method and schedule (Kohavi 2013 §4.3). Daily harm checks can run beside weekly decision looks, for example with a Bonferroni correction over the planned number of daily checks (Schultzberg and Ankargren 2023). The daily view shows health and harm only, never the lift.

## Gates

These pass before the scorecard is read:

- **Sample ratio mismatch (SRM):** a chi-square test of the observed split against the configured one, overall, per segment and per day. Set its threshold in the plan. An SRM makes the results untrustworthy until its cause is found. About 6% of Microsoft's experiments show one (Fabijan 2019 §2.3, §4.1).
- **A/A or pre-period check:** the OEC compared between the assigned groups over the period before the test (Fabijan 2019 §5.1). It is the experiment's negative control.
- **Data quality:** telemetry loss, bot and outlier counters within their expected ranges (Dmitriev 2017 §5.1).

## Threats to plan for

- **Novelty and primacy:** plan the treatment effect by day or by visit, and on new users alone, to see whether it fades or grows (Dmitriev 2017 §5.10).
- **Segments:** list them now, defined from attributes known before the test, each with its own SRM check. Any other segment is exploratory, and a striking one becomes a new test (Kohavi 2022 §6). Shipping to one segment alone needs a planned interaction test that passes, then a new frozen test in that segment.
- **Multiplicity:** count the decision measures, variants and iterations, and set the correction or threshold for each (Dmitriev 2017 §5.8).

## Decision rule

- Map each combination of OEC and guardrail results to ship, iterate or stop.
- Say what a null result means at the planned power. A null from an underpowered test is not evidence of no effect (Dmitriev 2017 §5.4).
- A surprising or very large win goes to a replication sized for a smaller effect than the one observed (Kohavi 2013 §5.1, Gelman and Carlin 2014).

## Sources

- Kohavi, Longbotham, Sommerfield and Henne, [Controlled experiments on the web: survey and practical guide](https://ai.stanford.edu/~ronnyk/2009controlledExperimentsOnTheWebSurvey.pdf), 2009.
- Kohavi and others, [Online Controlled Experiments at Large Scale](https://ai.stanford.edu/~ronnyk/2013%20controlledExperimentsAtScale.pdf), KDD 2013.
- Dmitriev, Gupta, Kim and Vaz, [A Dirty Dozen: Twelve Common Metric Interpretation Pitfalls](https://exp-platform.com/Documents/2017-08%20KDDMetricInterpretationPitfalls.pdf), KDD 2017.
- Fabijan and others, [Diagnosing Sample Ratio Mismatch in Online Controlled Experiments](https://exp-platform.com/Documents/2019_KDDFabijanGupchupFuptaOmhoverVermeerDmitriev.pdf), KDD 2019.
- Deng, Xu, Kohavi and Walker, [Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data](https://ai.stanford.edu/~ronnyk/2013-02CUPEDImprovingSensitivityOfControlledExperiments.pdf) (CUPED), WSDM 2013.
- Kohavi, Deng and Vermeer, [A/B Testing Intuition Busters](https://airbnb.tech/wp-content/uploads/sites/19/2025/10/ABTestingIntuitionBusters.pdf), KDD 2022.
- Miller, [How Not To Run an A/B Test](https://www.evanmiller.org/how-not-to-run-an-ab-test.html), 2010.
- Gelman and Carlin, [Beyond Power Calculations](http://www.stat.columbia.edu/~gelman/research/published/retropower_final.pdf), 2014.
- Schultzberg and Ankargren, [Choosing a Sequential Testing Framework](https://engineering.atspotify.com/2023/03/choosing-sequential-testing-framework-comparisons-and-discussions), Spotify, 2023.
- Larsen, Stallrich, Sengupta, Deng, Kohavi and Stevens, [Statistical Challenges in Online Controlled Experiments: A Review of A/B Testing Methodology](https://arxiv.org/abs/2212.11366), The American Statistician, 2024.
