# Electron Microscopy Morphometry Checklist

A documentation framework for quantitative transmission/scanning electron microscopy studies.

## Specimen preparation
Record, as applicable:
- primary fixation;
- buffer;
- postfixation;
- dehydration;
- embedding medium;
- section thickness;
- contrast/staining procedure;
- grid type;
- instrument and accelerating voltage.

## Sampling
Predefine the anatomical region and the rule for selecting blocks, sections and fields. Avoid selecting fields because they contain a desired ultrastructural feature.

## Acquisition metadata
Record:
- microscope model;
- detector/camera;
- accelerating voltage;
- nominal magnification;
- calibrated pixel size;
- image dimensions;
- acquisition software/version;
- date/batch when relevant.

## Quantitative endpoints
Define each endpoint operationally. Examples may include organelle profile area, membrane length, numerical density, volume fraction or thickness. A 2D profile metric should not be described as a 3D quantity without a valid stereological basis.

## Image integrity
Keep original micrographs unchanged. Document processing applied to derivatives used for analysis or publication. Apply global adjustments consistently and disclose nonlinear operations.

## Nested structure
Preserve specimen -> block -> section -> field -> object identifiers. The statistical experimental unit should follow the study design rather than defaulting to the number of micrographs or objects.

## Reproducibility package
For a publishable workflow, retain:
- raw/source images;
- representative annotated ROIs;
- calibration information;
- analysis parameters;
- code/macros;
- excluded-image log;
- versioned output tables.
