# Statistical Analysis Principles for Quantitative Morphology

This guide focuses on data structure and transparent analysis. It does not prescribe one statistical test for every experiment.

## Start with the experimental unit
Before testing group differences, identify the independent biological unit defined by the design. Do not infer n from the number of sections, fields, cells or pixels.

## Preserve hierarchy
A useful dataset can retain:
`group -> animal/specimen -> section -> field -> object/measurement`.

Depending on the design, valid approaches may include aggregation at the biological-unit level or hierarchical/mixed-effects modelling. The choice should be justified before interpreting p-values.

## Descriptive statistics
Report biological n and useful distribution summaries. Depending on the data, these can include mean and SD, median and interquartile range, confidence intervals, and individual biological-unit values.

## Assumptions
For inferential analyses, document relevant assumptions and diagnostics rather than selecting a test solely from a normality-test p-value.

## Effect sizes and uncertainty
Whenever feasible, report the estimated magnitude of the effect and uncertainty, not only whether a threshold for statistical significance was crossed.

## Multiple outcomes
Distinguish primary from secondary/exploratory outcomes. If many hypotheses are tested, address multiplicity in a way appropriate to the scientific question.

## Missing data and exclusions
Never silently remove inconvenient observations. Record missingness, exclusions, reasons and whether rules were predefined.

## Reproducible output
Keep:
- raw data read-only;
- cleaning/transformation steps scripted;
- analysis code versioned;
- software/package versions recorded;
- figures generated from analysis-ready data when possible.

## Important limitation
A generic open-source toolkit cannot determine the correct statistical model without the study design. Seek statistical expertise for complex, confirmatory or high-stakes analyses.
