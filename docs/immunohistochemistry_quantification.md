# Immunohistochemistry Quantification: Reproducibility Framework

A practical framework for quantitative IHC projects in anatomy and experimental histology.

## Before imaging
Document:
- tissue and anatomical region;
- fixation and processing;
- section thickness;
- antigen retrieval;
- primary and secondary antibody identifiers and dilutions;
- detection/chromogen system;
- counterstain;
- positive and negative controls;
- batch information where relevant.

## Image acquisition
Use a predefined acquisition strategy. Record microscope or scanner, objective, camera/detector, pixel size, illumination/exposure settings and software version. Avoid changing acquisition settings between experimental groups unless scientifically necessary and transparently documented.

## Define the endpoint
Do not use an ambiguous label such as "IHC expression" alone. Define what is measured, for example:
- positive area fraction;
- number/density of positive cells;
- optical-density-derived metric;
- categorical/semiquantitative score;
- compartment-specific signal.

State the denominator and reference area.

## Segmentation and thresholding
Document:
1. color deconvolution or channel separation, if used;
2. ROI definition;
3. background handling;
4. threshold method and values;
5. object size/shape filters;
6. manual corrections;
7. excluded regions/artifacts.

Validate automated segmentation against representative images and preserve example input/output pairs.

## Sampling and independence
Multiple fields from the same specimen are repeated/nested observations. Preserve animal/specimen identifiers and avoid treating every field as an independent biological replicate.

## Quality-control record
- blinding status;
- inter/intra-observer assessment when appropriate;
- batch effects;
- excluded images and reasons;
- missing data;
- calibration checks;
- analysis software and exact version.

## Reporting principle
A reader should be able to reconstruct how stained tissue became the reported numerical endpoint. Retain original images and analysis metadata.

## Related guidance
See `microscopy_image_analysis_checklist.md` and the repository metadata template.
