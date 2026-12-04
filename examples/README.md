# Worked Example

The file `example_histomorphometry.csv` contains **synthetic demonstration data only**. It is not experimental evidence and must not be cited as a biological result.

## Run the analysis

```bash
python tools/analyze_histomorphometry.py examples/example_histomorphometry.csv --animal-table
```

## Why measurements are collapsed by animal

Several microscope fields or sections from one animal are repeated observations within the same biological subject. Treating every field as an independent biological replicate can inflate the apparent sample size.

The analyzer therefore:
1. groups measurements by experimental group, parameter, and `animal_id`;
2. calculates one mean for each animal;
3. uses those animal-level values for the group summary.

Real studies may require hierarchical, mixed-effects, repeated-measures, or other models depending on design.

## Run tests

```bash
python -m unittest discover -s tests -v
```
