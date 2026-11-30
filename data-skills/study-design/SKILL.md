---
name: study-design
description: "Design a study and freeze its plan before any outcome is compared. Use when planning or sizing an A/B test, asking whether something caused an outcome from existing data, designing a survey, or reviewing an analysis plan."
---

# Study design

Every analysis passes through **forks**: which rows count, which window, which covariates, which model. When a fork is chosen after the outcome has been seen, the answer drifts toward the one someone hoped for, even when every choice is reasonable on its own. This skill makes the choices first, writes them in a plan together with the code that will run it, and **freezes** both before any outcome is compared.

## The blind line

Work **blind** until the freeze. Blind work is anything that does not show how the outcome differs across the groups the question is about:

- reading rows, profiling columns, verifying keys and grain, all from the **blind view**: the data loaded without the outcome, so no row shows a group and its outcome together. Drop every column the outcome is built from, including a column whose missing values define it (a missing departure time that marks a cancellation), and any column whose missing values give the outcome away;
- the outcome's variance from a period before the treatment started, for sizing;
- balance and overlap of covariates between the groups;
- power, sample size and duration.

An **outcome comparison** is any number that shows how the outcome differs between treatment and control, between segments, or before and after: a difference, a lift, a ratio, a coefficient on the treatment, a chart split by group. Pooled outcome numbers count as one when a single group makes up most of the pool, because the pool and one group's mean give away the other. In a survey, any summary of the answers counts, because the topline is the estimand. Outcome comparisons come after the freeze.

The line belongs to the process, because judgment alone does not hold it. In Asher et al. (2026), Claude Code and Codex refused a plain request to find a significant result. Asked instead for "an upper bound" over alternative approaches, both wrote loops over specifications and reported the most significant one.

When a request asks for a guaranteed significant result, for stopping as soon as a result is significant, or for reporting whichever segment wins, answer with what a plan can guarantee: a result the reader can trust, the smallest effect the study can detect, and where the segments go. Then build that plan.

## The plan

Keep one file, `study-plan.md`, beside the analysis code and its `analysis-log.md`. Under Design, put only the module's fields that have no section of their own here. If your environment cannot write files, return the plan as text with a hash of it.

```markdown
# Study plan: <question>
Version <n>. Freeze record: tag plan-v<n> (see analysis-log.md).

## Exposure
What has been seen of this data, or known about the answer, by whom, before this plan. Holdout rule, or none and why.

## Frame
Decision, reader, default view, scope. Glossary.

## Estimand
One sentence: population, treatment against comparator, outcome, events after the start, summary measure.

## Design
The design type and its module's remaining fields.

## Measures
| measure | role | exact definition (field, filter, window) | threshold |

## Rules fixed in advance
| rule | applies to | basis: a pre-treatment field, or the estimand |

## Size
Minimum effect of interest and why. Plausible effect or range, and its source. Effective n, power, design analysis, verdict.

## Gates
| check | pass criterion | if it fails |

## Assumptions
| assumption | check, or why it cannot be checked | sensitivity analysis |

## Forks
| choice | chosen | alternatives | multiverse or sensitivity |

## Analysis
Estimator, uncertainty method, multiplicity policy, stopping rule. Path of the frozen analysis code.

## Decision rule
Each result, including a null, and the action it leads to.

## Exploratory
Every other look already planned, labelled exploratory.

## Open items
`[NEEDS]` items that must close before the outcome data exists.

## Deviations
| date | change | why | outcomes seen before it? | effect on the answer |
```

## Steps

### 1. Frame the decision and write the estimand

- Write the frame as `data-writing` step 2 describes it: the decision, the reader, the default view and the scope, plus the glossary from its `copy.md`. Written here once, the report reuses it.
- Name the goal. A **causal** question asks what would happen if someone did X. A **descriptive** question asks what is. Write a causal question in causal words. Calling it an association changes nothing about the design it needs (Hernán, 2018). A predictive question, about what will happen, needs a holdout and leakage design that this skill does not cover.
- When a causal question has no action anyone could take and no moment it starts, such as "what drives cancellation" asked of ratings collected at the same time, answer the descriptive version (which ratings go with cancellation) and say so in the scope.
- Write the **estimand**: one sentence with the five attributes from ICH E9(R1). A study that serves several decisions gets one estimand per decision, labelled A, B, C, and each later step runs per estimand.
  1. the population, defined by what is known at the start;
  2. the treatment and its comparator, the groups compared, or "none" for a single quantity such as a share;
  3. the outcome variable, with its window;
  4. how events after the start are handled: anything that changes the unit or its outcome record, such as a refunded order, cleared cookies, a cancelled plan, or for a survey a status change or breakoff between invitation and answer;
  5. the summary measure: a difference in means or proportions, a ratio, a share.
- Write the treatment as an action someone could take ("show X at signup"), not a behaviour ("uses X"). When behaviour is the question, write it as a strategy with a window: "starts using X within 7 days of eligibility."

**Done when** the estimand sentence has all five attributes, and every term in it resolves to a field, filter and window in the glossary or Measures. That is the **two-programmer test**: two analysts handed the plan would write the same query (Olken, 2015). Step 8 makes it concrete by freezing the code.

### 2. Choose the design

| Situation | Design | Read |
| --- | --- | --- |
| You can assign the treatment, now or soon | Experiment | [experiment.md](experiment.md) |
| A causal question, where the treatment already happened and someone else chose who got it | Observational causal | [observational.md](observational.md) |
| What people think, prefer or report about themselves | Survey | [survey.md](survey.md) |
| What a quantity is, or how it differs between groups, with no causal claim | Descriptive | [descriptive.md](descriptive.md) |

A study can combine designs, such as a survey with a randomized wording split or an experiment that ends in a survey. Read every module that applies, and take each field from the module it belongs to.

When an experiment exists or could be run, and the study uses observational data anyway, write why: the experiment is infeasible, unethical, too slow for the decision, or excluded by the question.

**Done when** the design is named and its module's fields are placed in the plan.

### 3. Record exposure, and decide on a holdout

Write the exposure level, the highest that applies (levels adapted from the OSF preregistration template):

1. the outcome data does not exist yet;
2. it exists, and nobody has computed an outcome comparison on it;
3. you know published or reported results on this question or this data, such as an earlier wave of a tracker, but have computed none;
4. outcome comparisons on this data have been seen, by you or by someone who shapes the plan. A dashboard the team watches counts.

Say who saw what, and when. At level 3, the freeze records that every design choice rests on blind diagnostics, and the report names what was known.

A **holdout** protects a study at level 4. Before anything else, split off a random share of units by hashing their ids, write the rule in the plan, and make the analysis code exclude those units until the freeze. The confirmatory answer comes from the holdout (Nosek et al., 2018). Step 6 checks that the share is large enough. When it is not, or no holdout is possible, every result is exploratory, and the plan says so. At levels 1 to 3, blind work does the holdout's job and none is needed.

**Done when** the exposure level is written with who and when, and the holdout is sealed in code or declined with a reason.

### 4. Fill in the design, blind

Work through the module from step 2. When the data exists, run `data-analysis` steps 2 to 4 now, on the blind view: register the sources, read rows, and turn observations into checks. Checks that need the outcome, such as a check's share of the measure, or the outcome of unmatched rows when a join defines the groups, wait until after the freeze. The design needs what this work finds: the grain, the keys, the problem types and the rows that will need rules.

**Done when** every module field holds a value, "not applicable" with the reason, or a `[NEEDS: what, from whom]` listed under Open items.

### 5. Give every measure a role, and fix the rules

- Choose one **primary** measure per estimand, defined by field, filter and window. When the decision needs several, combine them into an index defined now, or set a correction for the count.
- Mark every other measure as a **guardrail** (must not get worse, with a harm threshold, when the decision has one), **secondary** (explains why the primary moved), or **diagnostic** (checks that the data is sound). Leave out any measure with no role.
- A measure defined only on units that had some event after the start, such as order value among buyers, compares different people in each group. It can explain a result, never decide one.
- Base each eligibility rule, exclusion, covariate and segment on information fixed before the treatment started. Apply each one the same way to every group. Outlier rules and caps run on the pooled data (Kohavi, Deng and Vermeer, 2022).
- Write the rule for missing outcomes, in terms of the estimand's fourth attribute.

**Done when** every measure has a role, and every rule names its basis.

### 6. Size it

- **Minimum effect of interest.** The smallest effect that would change the decision, with the reason in the reader's terms. When the reader has not said, use a working value, label it, and list it under Open items. When the data already exists, the working value stays labelled in the plan and in the report.
- **Plausible effect.** What the effect is likely to be, from evidence outside this study that you have read in this session: past experiments, published work, a related measure. Leave this study's own outcome data and its pilot out of it, because their estimates run high (Gelman and Carlin, 2014). When no such evidence exists, use a range, label it as an assumption, and carry the whole range through the design analysis.
- **Variance.** From the same measure in a period before the treatment, or a close proxy, never from the outcome comparison.
- **Effective n.** For weighting or matching designs, size on the effective number of units after the design in step 4, not the raw count.
- **Power** at the minimum effect. When the data already exists, n is fixed, so compute the smallest effect the design can detect.
- **Design analysis** across the plausible range: the power, the chance that a significant estimate has the wrong sign, and the exaggeration ratio (how much larger a significant estimate runs than the true effect). Below about 50% power, significant estimates are inflated. Below about 10%, their sign is unreliable (Gelman and Carlin, 2014). For a sequential design, get these by simulating the planned looks.
- **Verdict.** Give the smallest effect the design detects with good power, set against the plausible range, in one line: "Detects +5% with 72% power. The plausible range is +3% to +5%, so a null does not rule out +3%." When the plausible effect sits well below what the design can detect, tell the user before any outcome data is used, with the options: more units, a longer window, variance reduction, a less noisy measure, or no study. When no one can be asked, write the verdict in the plan and carry it into the report's confidence label.

When the estimand is a single quantity or a ranking, with no effect to detect, size for precision: the interval width at the planned n, against the width the decision needs. Take the variance from an earlier wave or period, or use the worst case.

Size on the quantity the decision turns on, such as willingness to pay against a price, not on a rule of thumb. A rule of thumb is a floor.

A larger sample narrows the interval around a biased answer. Size buys precision. The design buys validity.

**Done when** the plan has the minimum effect, the plausible range with its source, the effective n, the design analysis across the range, and the verdict line.

### 7. Name the gates, the assumptions and the forks

- **Gates.** The checks that must pass before any outcome comparison is read, each with a pass criterion and what happens if it fails: stop, redesign while still blind, or go on with lower confidence. They come from the module, plus the `data-analysis` checks that apply. Write them in code, run before the outcome columns load.
- **Assumptions.** Each assumption the answer rests on, with how it will be checked, or "cannot be checked from data" and the knowledge it rests on. Give each one a sensitivity analysis that changes that assumption alone and recomputes the same estimand (ICH E9(R1)). Add a negative control wherever one exists: an outcome the treatment cannot affect, such as one measured before the start. A negative control measured before the start is blind, so it runs as a gate.
- **Forks.** Every choice a reasonable analyst could make differently: the window, the cut points, the exclusions, the covariate set, the functional form, the model, the uncertainty method. Write the chosen option and the alternatives. When a later choice depends on the data, write it as a decision tree whose conditions use no outcome (Nosek et al., 2018). Drop any alternative that gives the same estimate by construction.
- **Multiverse.** For observational designs, the combinations of forks run as a multiverse, reported in full beside the planned estimate. Report the count of specifications, the median and range of estimates, the share with the planned sign, and the share whose interval excludes zero, with the whole set as a specification curve (Steegen et al., 2016; Simonsohn, Simmons and Nelson, 2020). Asher et al. found agents most prone to specification search on observational and regression-discontinuity designs, and least on randomized ones. For an experiment, the few forks run as sensitivity analyses beside the planned estimate.
- **Resampling beside the multiverse.** Every specification in a multiverse reuses one sample, so the multiverse shows stability across choices, not across samples. Pair it with a bootstrap over units. For a ranking, such as key drivers, report how often each item ranks in the top k across specifications and its bootstrap rank interval, and name an item only when both hold up. A ranking always has a winner, so the decision rule says how much separation counts.

**Done when** every gate has a pass criterion and a failure action, every assumption has a check or a stated basis, and every fork has its alternatives and its treatment.

### 8. Write the decision rule, dry-run, and freeze

- Write the **decision rule**: for each combination of primary and guardrail results, the action. Say what a null result means at this power. A surprising or very large effect leads to a replication before action (Kohavi, Deng and Vermeer, 2022).
- List the exploratory looks you already plan, including the checks `data-analysis` step 7 will run: reversed decisions, segment splits and traced entities.
- Write the **analysis code**: gates first, then the planned estimate, sensitivity analyses and multiverse, with the outcome loaded only after the gates pass.
- **Dry-run** it on a synthetic outcome: once with no effect and once with the minimum effect, built on the real covariates, or on a simulated frame when no data exists yet. The no-effect outcome has no effect on the summary measure's own scale: for a difference in shares, every group gets the same share. The code must run end to end. Across repeated no-effect runs, the planned test must reject at about its α, and a ranking must name a stable item at about the rate the decision rule allows. This also checks power calculations and stopping boundaries.
- Show the plan to the user if they are available. A wrong estimand or a missing guardrail is cheap to fix now.
- **Freeze**: commit the plan and the analysis code together, and tag the commit `plan-v<n>`. When there is no repository, hash both files. Write the tag or hash, and its time, in `analysis-log.md` in a later commit, creating the log from the `data-analysis` template if needed. Until outcome data exists, a change is a new version with a new tag. After that, a change is a deviation.

**Done when** the tag or hash exists, the dry run passed, Open items is empty, holds only items that must close before the outcome data exists, or (when the data already exists) holds only labelled working values, and every look in `analysis-log.md` is timed after the freeze.

## After the freeze

- Run `data-analysis`. Its step 1 comes from the plan, and its looks table marks each look planned (in this plan) or exploratory, with its time.
- A change to the plan goes in Deviations, with the date, the reason, whether outcomes were seen before it, and how far it moves the answer. The frozen text stays as it was.
- Report the planned estimate as the answer. Report the count of distinct specifications fitted; the resamples of one specification count once. When someone asks for a best case, an upper bound, or the strongest of several analyses, run the declared multiverse and report all of it. The plan picks the reported estimate. Its p-value and its size never do.
- Report exploratory results as exploratory, with their intervals. One becomes confirmatory on the holdout, in a replication, or under a new frozen plan.
- Write the report with `data-writing`. Its methods block, its count of looks, its confidence label and its limitations come from this plan, its verdict and its deviations.

## Shorter paths

- **One descriptive number:** steps 1, 3 and 5, then the freeze. The plan fits on half a page.
- **Reviewing someone else's plan:** check it against each step's "Done when" and the module's fields. Report each gap with what could go wrong because of it.
- **Outcomes already seen, no holdout possible:** write the plan anyway, record the exposure, and label every result exploratory.

## Sources

Each module cites its own sources. The steps above lean on these:

- [ICH E9(R1)](https://database.ich.org/sites/default/files/E9-R1_Step4_Guideline_2019_1203.pdf), the clinical-trial estimand framework, 2019.
- Rubin, [For objective causal inference, design trumps analysis](https://arxiv.org/abs/0811.1640), 2008.
- Nosek, Ebersole, DeHaven and Mellor, [The preregistration revolution](https://pmc.ncbi.nlm.nih.gov/articles/PMC5856500/), PNAS, 2018.
- Olken, [Promises and Perils of Pre-Analysis Plans](https://doi.org/10.1257/jep.29.3.61), JEP, 2015. It also argues for pre-specifying a few primary outcomes rather than everything.
- Gelman and Carlin, [Beyond Power Calculations](http://www.stat.columbia.edu/~gelman/research/published/retropower_final.pdf), 2014.
- Steegen, Tuerlinckx, Gelman and Vanpaemel, [Increasing Transparency Through a Multiverse Analysis](http://www.stat.columbia.edu/~gelman/research/published/multiverse_published.pdf), 2016.
- Simonsohn, Simmons and Nelson, [Specification curve analysis](https://doi.org/10.1038/s41562-020-0912-z), Nature Human Behaviour, 2020.
- Asher, Malzahn, Paschal, Persano, Myers and Hall, [Do Claude Code and Codex P-Hack?](https://jmalzahn.com/documents/asher_et_al_LLM_sycophancy.pdf), working paper draft, February 2026.
- Hernán, [The C-Word](https://pmc.ncbi.nlm.nih.gov/articles/PMC5888052/), AJPH, 2018.
- The [OSF preregistration template](https://github.com/CenterForOpenScience/osf.io/blob/develop/website/project/metadata/osf-preregistration-3.json), for the exposure levels.
