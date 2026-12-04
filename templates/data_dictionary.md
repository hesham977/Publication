# Data Dictionary

## Histomorphometry measurement template

| Field | Meaning |
|---|---|
| sample_id | Unique specimen/sample identifier |
| group | Experimental group |
| animal_id | Biological subject identifier when applicable |
| tissue | Tissue or organ |
| region | Defined anatomical region or ROI |
| parameter | Measurement name |
| value | Numeric measurement |
| unit | Measurement unit |
| observer | Person or pipeline producing the measurement |
| notes | Optional quality-control or contextual note |

## Recommended principles

- Use stable identifiers rather than names.
- Do not place identifiable patient information in this repository.
- Keep units explicit.
- Keep raw observations separate from derived summaries.
- Record exclusions and corrections in an auditable manner.
- Preserve the biological sampling hierarchy so technical replicates are not treated as independent subjects.
