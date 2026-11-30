# Observational causal study

Read this for a causal question about a treatment that already happened, where someone other than you decided who got it: a feature rollout, a price change, a policy, a self-selected behaviour. The method is **target trial emulation**: write the randomized experiment that would answer the question, then imitate each of its parts with the data you have (Hernán and Robins 2016). Each section below becomes a heading under Design in `study-plan.md`.

During this design, fit only models of treatment given covariates. Keep the outcome columns out of every design query (Rubin 2008 §1.2, §3.3).

## The target trial

Write the trial you would run if you could, as one paragraph. Then fill in its seven parts (Hernán and Robins 2016, Table 1):

1. **Eligibility.** Rules that can be checked at or before **time zero**, plus the history the data must hold for each rule to be checkable. No rule may look forward: "active in week 4" or "ever used X" selects on what happened after the start.
2. **Treatment strategies.** Each strategy is an action with a start, an end and a grace period: "X shown at signup and left on" against "X hidden". Compare units that start a strategy at time zero. Comparing current users with never-users matches no trial (Hernán and Robins 2016, "Treatment strategies").
3. **Assignment.** Who decided which units got the treatment (users themselves, a rollout schedule, a targeting model, a sales team), and what each one could see when deciding. What they saw are the **key covariates**, whether or not the data holds them (Rubin 2008 §3.4).
4. **Follow-up.** It starts at time zero and ends at the outcome window, an end date, or loss from the data. Units that leave the data after time zero are censored, not excluded.
5. **Outcome.** The variable, its window and its source. Say whether being treated could change how often the outcome gets recorded.
6. **Causal contrast.** The effect of being assigned or offered the strategy (the intention-to-treat analogue), the effect of following it (per protocol), or both. A per-protocol effect needs adjustment for what happens after time zero, so writing "per protocol" alone is not enough (Hernán and Robins 2016).
7. **Analysis plan.** The estimator, from the steps below.

**Time zero** is the moment eligibility is met, the strategy is assigned and follow-up starts, all at once. When a unit is eligible at several moments, use the first one, or treat each moment as its own trial and correct the variance for repeated units. When starting a strategy takes time ("adopts X within 7 days"), clone each unit into both strategies and censor each clone when its data stop fitting. Labelling units by whether they adopted later builds in **immortal time**: the adopters had to survive long enough to adopt (Hernán and Robins 2016, "Defining time zero", "Specifying a grace period"). When the comparison group comes from another source with no enrollment moment, such as a survey panel, give it the treated group's calendar time zero, and list the mismatch as an emulation gap.

The trial's parts are the estimand's attributes. For each event after time zero (the user turns X off, changes plan, deletes the account), name its strategy from ICH E9(R1):

- **treatment policy:** the outcome counts regardless;
- **composite:** the event becomes part of the outcome, so deletion counts as not retained;
- **while on treatment:** the outcome is counted up to the event;
- **hypothetical:** the outcome had the event not happened, with the scenario stated;
- **principal stratum:** the effect among units who would have the event. Never form this stratum from the events actually observed.

## Identification

Name the design family and the source of variation, in one paragraph that includes the institutional argument for why the variation is as good as random (Angrist and Pischke 2010). Each family brings its own threat checks, fixed in the plan:

| Family | Variation | Threat checks |
| --- | --- | --- |
| Difference-in-differences or event study | Staggered or partial rollout | Enough pre-periods to see each group's trend. The event-study pattern before the rollout. |
| Regression discontinuity | A threshold on a score | Bunching at the cutoff. Jumps in pre-treatment covariates at the cutoff. Estimates over narrowing windows. |
| Instrumental variable | Something that moves treatment and touches the outcome only through it | First-stage strength. A written list of other channels from the instrument to the outcome, each argued away. |
| Selection on observables | Adjustment for the key covariates | The causal diagram, balance, overlap, negative controls, a sensitivity analysis for unmeasured confounding. |

The checks for each family are aimed at the threats to that design. They are not a search over specifications (Angrist and Pischke 2010, pp.12–16).

Selection on observables usually has no institutional reason why treatment was as good as random. Then the answer rests entirely on there being no unmeasured confounder, and the confidence label in the report says so.

## The causal diagram and the adjustment set

- Draw the diagram as an edge list. Mark each node observed or unobserved. Add a node for how units got into the data, because a sample selected on a consequence of the treatment builds in bias. Justify each important missing edge, because a missing edge is an assumption (Cunningham, *Mixtape*, ch. 3).
- Every adjustment variable is measured before time zero. A variable the treatment could change, or one caused by both treatment and outcome (a **collider**), stays out (Rubin 2008 §2.1, Angrist and Pischke 2010 p.7).
- The sources differ on which set to use. The diagram view adjusts for a minimal set that blocks every backdoor path (Cunningham). The potential-outcomes view adjusts for all proper pre-treatment variables (Imbens 2020, Rubin 2008). When the two give different sets, plan both, with the minimal set as the main estimate and the inclusive set as a sensitivity analysis. They become two rows in the fork table.
- The functional form is a fork too: linear terms or splines, interactions, matching or weighting or regression. When the adjustment sets agree, it is often the fork that moves the estimate most.

## Diagnostics, run blind

These run before the freeze, without outcomes (Rubin 2008 §3.3–§4.4):

- **Size.** The number of treated and comparison units after eligibility, and whether that is enough for the minimum effect of interest.
- **Overlap.** The distribution of the propensity score in each group. Units with no comparable counterpart get no estimate. Restrict the population to the region of overlap, and rewrite the estimand's population to match.
- **Balance.** A table of key covariates by group after adjustment, including key covariates left out of the model, with the threshold for "balanced" set in the plan. Re-specify the treatment model until balance holds. Rubin allows this iteration because no outcome is involved.
- **Effective n.** Balance can hold while a few comparison units carry most of the weight. Report the effective sample size of each group after weighting or matching, and the share of weight on the heaviest units. Size the study on the effective n (`SKILL.md` step 6).
- **Negative control outcome before the start.** An outcome measured before time zero, such as the same measure a year earlier, is blind, so it runs here as a gate. When it shows an "effect", the adjustment has not removed the difference between the groups. Redesign while still blind, or go on and lower the confidence label, and write which one in the plan.
- **Data fitness.** Can each field mean what the plan needs it to mean? Check the codes with the people who know the data. When the key covariates are missing or poorly measured, the honest result may be that this dataset cannot answer the question (Rubin 2008 §3.5, FDA 2023).

## Negative controls and sensitivity

- **Negative control outcome after the start:** an outcome the treatment cannot affect, such as behaviour on a surface the treatment never touched. A nonzero effect there signals confounding (Hernán and Robins 2016).
- **Negative control treatment** or **placebo window:** a treatment with no expected effect (Hernán and Robins 2016), or the same comparison over a window when nothing changed (Angrist and Pischke 2010).
- **Sensitivity:** one analysis per key assumption, on the same estimand, changing one assumption at a time. For unmeasured confounding, find the tipping point: how strong a confounder would have to be to erase the effect (ICH E9(R1) A.5.2).
- **Multiverse:** the fork table from step 7 of `SKILL.md`, run in full.

## Emulation gaps

List each way the emulation differs from the target trial, with the direction you expect that difference to bias the answer (Hernán and Robins 2016, Discussion). Those differences become limitations in `data-writing`.

## Worked example

This is an illustration of how the parts map onto a product question. It is not taken from the sources.

Question: does feature X cause retention?

> Among accounts eligible at their first session after X became available (account at least 30 days old, on a platform that supports X, no exposure to X in the prior 30 days), the difference in the share retained at day 28 (at least one qualifying session in days 22 to 28) between "starts using X within 7 days and keeps it on" and "does not start using X within 7 days". Account deletion counts as not retained (composite). Plan changes are ignored (treatment policy). It is estimated over all eligible accounts.

The 7-day grace period means using clones. The assignment is self-selection, so the key covariates are what drives early use of X, such as prior activity, account age, team size and acquisition channel. A negative control outcome is use of an unrelated feature in the 30 days before time zero.

## Sources

- Hernán and Robins, [Using Big Data to Emulate a Target Trial When a Randomized Trial Is Not Available](https://pmc.ncbi.nlm.nih.gov/articles/PMC4832051/), American Journal of Epidemiology, 2016.
- Rubin, [For objective causal inference, design trumps analysis](https://arxiv.org/abs/0811.1640), Annals of Applied Statistics, 2008.
- Angrist and Pischke, [The Credibility Revolution in Empirical Economics](https://www.nber.org/system/files/working_papers/w15794/w15794.pdf), JEP, 2010. Page numbers refer to the NBER working paper version.
- [ICH E9(R1): Estimands and Sensitivity Analysis in Clinical Trials](https://database.ich.org/sites/default/files/E9-R1_Step4_Guideline_2019_1203.pdf), 2019.
- Cunningham, [Causal Inference: The Mixtape](https://mixtape-1ed.netlify.app/03-Directed_Acyclical_Graphs.html), first edition, chapters 3 and 4.
- Imbens, [Potential Outcome and Directed Acyclic Graph Approaches to Causality](https://arxiv.org/abs/1907.07271), 2020.
- FDA, [Considerations for the Use of Real-World Data and Real-World Evidence](https://www.fda.gov/media/171667/download), 2023.
