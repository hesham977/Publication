# Validation Strategy

The toolkit uses a layered validation approach.

## 1. Software correctness
Executable utilities should have unit tests for core logic and should run in continuous integration across supported Python versions.

## 2. Synthetic worked examples
Examples should be synthetic unless clearly documented otherwise. Synthetic data allow expected behaviour to be checked without implying biological findings.

## 3. Scientific plausibility
Code and templates should preserve biologically meaningful structure, including the distinction between technical measurements and independent biological units.

## 4. Methodological traceability
Scientific checklists and workflows should cite recognised guidance or peer-reviewed methodology where appropriate.

## 5. Reproducibility
Users should be able to identify:
- the input data structure;
- analysis version;
- software version;
- transformation steps;
- exclusions;
- output-generating commands.

## 6. Scope control
A tool should state what it does not validate. Generic utilities must not imply that they can replace domain-specific statistical, stereological, ethical, or clinical judgement.

## 7. Contribution review
New contributions should include a rationale, validation approach and limitations. Pull requests should avoid unverified claims and should distinguish demonstration data from experimental evidence.
