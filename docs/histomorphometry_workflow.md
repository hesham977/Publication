# Histomorphometry Workflow

This practical workflow is intended for quantitative anatomy and histology projects.

## 1. Define the measurement plan

Before collecting measurements, specify:

- tissue and anatomical region;
- experimental groups;
- primary and secondary morphometric parameters;
- unit of measurement;
- number of sections per specimen;
- number of fields per section;
- magnification;
- image-analysis software;
- blinding strategy where applicable.

## 2. Standardize image acquisition

Use consistent microscope settings, magnification, illumination, image dimensions, and calibration across groups whenever possible.

## 3. Record measurements

Use a structured table such as the template in `templates/histomorphometry_data_template.csv`.

Each row should represent a single recorded observation with sufficient identifiers to trace it to the specimen, group, tissue, region, parameter, and observer.

## 4. Quality control

Recommended checks include:

- calibration verification;
- missing-value review;
- outlier inspection;
- duplicate-measurement checks;
- inter-observer or intra-observer agreement when appropriate.

## 5. Analysis

Select statistical methods based on the study design, distribution, dependency structure, and number of groups. Keep raw data separate from processed results.

## 6. Reproducibility

Document:

- software versions;
- analysis steps;
- exclusions;
- transformations;
- statistical tests;
- figure-generation procedures.

## 7. Reporting

Report the sampling strategy, measurement definitions, units, software, blinding, and statistical approach clearly enough for another researcher to reproduce the workflow.
