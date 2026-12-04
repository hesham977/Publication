# Microscopy Image Analysis Checklist

A practical checklist for documenting quantitative microscopy and histology workflows.

## Before measurement
- Define the biological question and primary outcome before inspecting group differences.
- Define the tissue, anatomical region, stain/marker, experimental unit, and sampling unit.
- Record microscope, objective, magnification, camera/scanner, pixel size, and acquisition settings.
- Keep acquisition settings consistent across groups when the scientific design permits.
- Define inclusion and exclusion criteria before analysis.
- Use masking/blinding to group assignment where feasible.

## Sampling
- Describe how sections and fields are selected.
- Prefer a systematic, random, or otherwise explicitly justified sampling strategy.
- Record the number of specimens, sections per specimen, and fields per section.
- Avoid selecting only visually striking or convenient fields.

## Image processing
Document every operation that can influence measurement:
1. file conversion;
2. cropping;
3. background correction;
4. filtering;
5. thresholding;
6. segmentation;
7. region-of-interest definition;
8. object exclusion rules;
9. measurement extraction.

Keep unmodified source images separate from processed derivatives.

## Quantification
For each parameter, define:
- biological meaning;
- operational measurement definition;
- unit;
- software/tool and version;
- whether measurement is manual, semi-automated, or automated;
- observer identity or analysis pipeline version.

## Quality control
- Verify spatial calibration.
- Inspect missing and impossible values.
- Check segmentation/thresholding against representative images.
- Assess repeated measurements when observer variability matters.
- Record exclusions and their reasons rather than silently deleting observations.

## Reporting
Report enough information for another researcher to understand how an image became a numerical result. Where possible, share analysis code, parameter settings, templates, and non-sensitive example data.

## References
- Schmied C, et al. Community-developed checklists for publishing images and image analyses. Nature Methods (2024). https://doi.org/10.1038/s41592-023-01987-9
- Meyerholz DK, Beck AP. Principles and approaches for reproducible scoring of tissue stains in research. Laboratory Investigation (2018). https://doi.org/10.1038/s41374-018-0057-0
