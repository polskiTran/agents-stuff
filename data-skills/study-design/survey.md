# Survey

Read this when the question is what people think, prefer or report about themselves: an attitude or brand survey, a customer survey, a concept test, a conjoint or MaxDiff study. A survey can go wrong at every step between the population you care about and the number you report: who could be reached, who was sampled, who answered, what each question measured, and how the data was processed. That chain is **total survey error** (Groves and Lyberg 2010). Each section below becomes a heading under Design in `study-plan.md`, except where the plan already has a section of its own for it: Size and precision goes under Size, and the quality, missing-data and weighting rules go under Rules fixed in advance. Fix every field before fielding.

## Blind work in a survey

Almost every column in a survey is an answer, so the blind view is the frame, the paradata (timestamps, device, completion status) and the design variables (version, split, order). Quality flags such as speeding and straightlining print counts only. A soft launch or pilot is read for the gates (completion, breakoff points, timing, routing errors) and not for its answers. The risk window runs from the first completes to the freeze of the analysis code. Freeze that code before fieldwork closes.

## Why a survey

Name the decision the estimates feed, and the other sources you considered first: existing data, behavioural logs, administrative records, interviews. People's reports and their behaviour differ. When the question is about behaviour and the logs can answer it, the logs win (AAPOR Best Practices). When the plan links answers to customer records, write which consent or privacy sign-off covers it.

## Population, frame and sample

- **Target population.** Who, where and when, as rules a respondent can be screened against (AAPOR Code III.A.4).
- **Frame.** The list or source used to reach people: a customer list, a panel, an address list. Name the gap between frame and population, meaning who has no chance of being included. Online frames undercover older, lower-income and rural people (AAPOR Best Practices).
- **Sample type.** Probability, nonprobability (opt-in panel, river, intercept), AI-generated, or combined. For panels, name the suppliers, how sources are blended and de-duplicated, the quotas and the incentives (AAPOR Code III.A.5, ESOMAR 28 Questions).
- **Inviting a whole customer list.** Inviting everyone on the list makes the invitation a census, but the people who answer choose themselves. At low response rates, treat the completes as a self-selected sample with model-based intervals. The records you hold on every person in the frame, such as orders, tenure and cancellations, are the best benchmark for nonresponse bias, because they exist for responders and non-responders alike (Groves 2006).
- **Mode and language.** Web, phone, mail, in person, or a mix. A change of mode against an earlier wave breaks the trend (Pew, "Writing Survey Questions").

## Size and precision

- Name the quantity the sample is sized for: a share, a mean, a difference between groups, a conjoint part-worth.
- **Probability sample:** the worst-case margin of error, at p = 0.5, with the finite population correction when the sample is a large share of a small population (Orme §7.2–7.4).
- **Nonprobability sample:** a model-based interval with a different name, such as a credibility interval, and its assumptions. A margin of sampling error does not apply (AAPOR Best Practices, AAPOR Code III.A.8).
- **Net Promoter Score:** the share of promoters minus the share of detractors. With shares P and D, its variance is (P + D − (P − D)²) / n, so 1/n is the worst case.
- **Trends against an earlier wave:** size the trend on the units that get the same version as the earlier wave. A split sample halves that n. Reweight both waves to the same frame before comparing them.
- **Subgroups:** the minimum n for each subgroup you will compare. Orme recommends at least 200 per compared group in conjoint studies.
- **Conjoint (choice-based):** respondents × tasks × alternatives per task ÷ the largest number of levels in any attribute should be at least 500, and preferably 1,000 or more (Orme §7.5). That rule is a floor. When the decision turns on one quantity, such as willingness to pay against a price, size it by simulating choices from assumed part-worths. Holdout tasks come on top of the design tasks and are left out of estimation (Orme §7.5).
- **MaxDiff:** about 4 to 5 items per set, never more than half the items, and each item shown at least 3 times per respondent (Sawtooth, MaxDiff technical paper).

A bigger opt-in sample narrows the interval around a biased number. In Pew's 2018 test, the best weighting at n = 8,000 was 0.2 points better than at n = 2,000, while average bias stayed about 6 points (Mercer, Lau and Kennedy 2018).

## Instrument

- **Exact wording** of every question, its response options, its scale labels and its instructions, with the source of any item reused from another survey.
- **Wording rules:** one concept per question. Plain words. Options that are exhaustive and mutually exclusive. No double negatives. Wording that does not lean one way. Face-saving wording for behaviour people over-report (Pew; AAPOR Best Practices).
- **Format:** a forced choice between two balanced statements instead of agree or disagree, which invites acquiescence. A yes or no for each item instead of select-all-that-apply (Pew; Krosnick and Presser 2010).
- **Options:** about four or five for an unordered list (Pew). For rating scales, Krosnick and Presser find about 7 points often works best, mostly from evidence in visual modes. Decide whether to offer "don't know" and write the reason. AAPOR includes it where appropriate. Krosnick and Presser find it does not improve data quality.
- **Order:** randomize unordered lists, and reverse ordinal scales for half the sample. For each key question, list the questions just before it, because earlier questions change later answers. Pew reports 88% against 78% dissatisfied, depending on whether a presidential approval question came first.
- **Trends:** the wording, position and mode match the earlier wave exactly. When a change is needed, run both versions on split samples, assigned at random, and take the trend from the old version alone (AAPOR Best Practices; Pew). For a trend item, matching the earlier wave outranks the format, option and order rules above. Leave it out of any scale reversal the earlier wave did not have.
- **A standard scale** the reader's team already reports, such as the 0 to 10 recommend question, outranks the scale-length guidance. Write the reason in the plan.
- **One quantity, one measure.** When a direct question and a conjoint both measure the same quantity, such as willingness to pay, they will disagree. Pick one as primary before fielding, or drop the duplicate.
- **Pretest:** cognitive interviews with people like the target sample, then a pilot of the whole procedure, then a retest after revisions (Krosnick and Presser 2010; AAPOR Best Practices).

## Rules fixed before fielding

- **Quality rules:** thresholds for speeding, straightlining, duplicates, bots, failed attention checks and inconsistent answers (AAPOR task force on non-probability sampling 2013; ESOMAR).
- **Missing-data codes:** separate codes for breakoff, skipped, "don't know" and refused (AAPOR Best Practices).
- **Nonresponse:** report the response rate, or the participation rate for opt-in samples. Judge bias by comparing respondents with the frame or with benchmarks on variables known for both, not by the rate itself. Groves (2006) found response rates a weak predictor of nonresponse bias.
- **Weighting:** the variables, each justified by how it relates to both who responded and the outcome, the sources of the population totals, the method, trimming, and at least one alternative weighting as a sensitivity analysis. Pew found that the choice of variables mattered more than the method (Mercer, Lau and Kennedy 2018).
- **Key drivers:** a regression of an outcome, such as cancellation intent, on ratings collected at the same time shows which ratings go with the outcome, not what causes it. Report it as descriptive. Rank drivers with the multiverse and the bootstrap together (`SKILL.md` step 7), because related ratings trade places from one specification to the next.
- **Error register:** each part of the total survey error chain, with its mitigation or the risk you accept (Groves and Lyberg 2010).

## Synthetic respondents

Answers simulated by a language model may enter the plan only as one of two things:

- **Screening ideas**, labelled exploratory, before human data is collected.
- **Extrapolation to new features within a category**, after fine-tuning on a human study from the same category and population (Brand, Israeli and Ngwe).

Both Brand et al. and Bisbee et al. (2024) stress that a failure cannot be seen without human answers to compare against.

They never supply a population estimate, a subgroup difference, a driver or regression result, or a sample size. Bisbee et al. (2024) found that 48% of regression coefficients from synthetic data differed significantly from those in the human data, and about a third of those had the opposite sign. Synthetic variance was too small, and results shifted between model versions. Brand et al. found no demographic segment represented well. When synthetic data is used, freeze the model and version, prompts, temperature, number of draws and run dates in the plan, and disclose the sample as AI-generated (AAPOR Code, 2026 revision).

## Disclosure

The report carries the AAPOR Code III.A items: the sponsor, the exact wording, the population, the frame, the sample type and recruitment, the mode, the field dates, the precision, the weighting, the quality rules and any AI use. `data-writing` puts them in the methods block.

## Sources

- Groves and Lyberg, [Total Survey Error: Past, Present, and Future](https://academic.oup.com/poq/article/74/5/849/1817502), Public Opinion Quarterly, 2010.
- Groves, [Nonresponse Rates and Nonresponse Bias in Household Surveys](https://academic.oup.com/poq/article/70/5/646/4084443), Public Opinion Quarterly, 2006.
- AAPOR, [Best Practices for Survey Research](https://aapor.org/standards-and-ethics/best-practices/), and [Code of Professional Ethics and Practices, disclosure standards](https://aapor.org/standards-and-ethics/disclosure-standards/).
- AAPOR, [Report of the Task Force on Non-Probability Sampling](https://aapor.org/wp-content/uploads/2022/11/NPS_TF_Report_Final_7_revised_FNL_6_22_13-2.pdf), 2013.
- Pew Research Center, [Writing Survey Questions](https://www.pewresearch.org/writing-survey-questions/).
- Mercer, Lau and Kennedy, [For Weighting Online Opt-In Samples, What Matters Most?](https://www.pewresearch.org/methods/2018/01/26/for-weighting-online-opt-in-samples-what-matters-most/), Pew Research Center, 2018.
- Krosnick and Presser, [Question and Questionnaire Design](https://web.stanford.edu/dept/communication/faculty/krosnick/docs/2010/2010%20Handbook%20of%20Survey%20Research.pdf), Handbook of Survey Research, 2010.
- Orme, [Sample Size Issues for Conjoint Analysis](https://content.sawtoothsoftware.com/assets/dd3f6a38-285f-441f-a88c-678d7c8aaffb), Sawtooth Software.
- Sawtooth Software, [The MaxDiff System Technical Paper](https://content.sawtoothsoftware.com/assets/cb58ce5e-9d49-4d3c-b066-24bb735ad26d), 2020.
- ESOMAR, [28 Questions to Help Buyers of Online Samples](https://ana.esomar.org/api/public/document/file_renderer/7820), 2012.
- Bisbee, Clinton, Dorff, Kenkel and Larson, [Synthetic Replacements for Human Survey Data? The Perils of Large Language Models](https://doi.org/10.1017/pan.2024.5), Political Analysis, 2024.
- Brand, Israeli and Ngwe, [Using LLMs for Market Research](https://www.hbs.edu/ris/Publication%20Files/23-062_7ae4d4a2-2c5c-4da2-a0ea-5e3d0dd5fb5c.pdf), HBS Working Paper 23-062.
