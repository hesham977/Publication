# End-to-End Reproducible Workflow

This workflow turns a structured histomorphometry CSV file into validated, auditable animal-level and group-level outputs.

## 1. Validate the input

```bash
python tools/validate_histomorphometry.py examples/example_histomorphometry.csv
```

The validator checks:
- required columns;
- empty group, animal, or parameter identifiers;
- invalid and non-finite numeric values;
- identical duplicate rows;
- inconsistent units within a parameter.

The validator does not silently edit source data.

## 2. Run the pipeline

```bash
python tools/run_pipeline.py examples/example_histomorphometry.csv --outdir analysis_output
```

The pipeline writes:

- `analysis_output/animal_level_summary.csv`
- `analysis_output/group_level_summary.csv`

## 3. Biological replication rule

Repeated fields or sections from the same animal are first collapsed to an animal-level mean. Group summaries are then calculated from those independent biological-unit values.

This default prevents a common form of pseudoreplication in simple animal-based morphology examples.

## 4. Interpret with design context

These summaries are descriptive. Real experiments may require mixed-effects, hierarchical, repeated-measures, robust, nonparametric, or other models. The study design determines the appropriate inferential analysis.

## 5. Keep the audit trail

For reproducible work, retain:
- the original input file;
- the validator output;
- the exact code/version;
- the generated animal-level table;
- the generated group-level table;
- any exclusion log;
- software and environment details.
