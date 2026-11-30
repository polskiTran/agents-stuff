# Descriptive study

Read this when the question asks what a quantity is, or how it differs between groups, and makes no causal claim: "what share of flights before 08:00 arrived on time", "how does churn differ by plan". Each section below becomes a heading under Design in `study-plan.md`.

## The quantity and the groups

- The summary measure and its denominator, written so it passes the two-programmer test (`SKILL.md` step 1).
- The groups compared, defined by what is known at the start, such as the scheduled time rather than the actual departure time.
- Whether the data is a census of the population the question names, or a sample from it.

## Comparisons that hold something fixed

A pooled comparison mixes groups of different size and level. Plan the comparisons that hold the obvious mixing variables fixed: within carrier, within region, within plan. Write how the within-group results are combined, such as weights equal to each stratum's size in one group, and the minimum size a stratum needs to enter. Report the pooled and the within-group comparisons side by side (`data-analysis` traps, Mix shift).

## Uncertainty

A census has no sampling error. A question about a general pattern ("are early flights more punctual?") still needs an interval. Resample the unit that shares shocks, such as days that share weather, or customers who share an account manager, not the row. Plan at least one alternative resampling unit as a sensitivity analysis.

## Gates

The `data-analysis` checks that apply: keys at every grain, time coverage, and the rows that define the outcome. Add a check that each group's definition uses only fields fixed at the start.

## Forks

Cut points and bands (the hour that ends "early", the on-time line), how missing or cancelled records count, and which strata are pooled. These run as a multiverse (`SKILL.md` step 7).

## What it cannot claim

The scope line says the result describes the population and period measured, and does not show what would happen if a unit moved between groups.
