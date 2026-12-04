# Practical Principles for Design-Based Stereology

This document is an educational starting point for researchers planning quantitative morphology studies. It is not a substitute for study-specific stereological expertise.

## Why sampling design matters

Measurements made on a small set of tissue sections or microscope fields are intended to represent a larger biological structure. The sampling design therefore affects whether estimates are interpretable and reproducible.

## Core principles

### 1. Define the reference space
State the anatomical structure or region to which the estimate refers.

### 2. Use representative sampling
Use a systematic and random sampling strategy when design-based stereology is intended. Every relevant part of the reference structure should have a defined opportunity to enter the sample.

### 3. Distinguish profiles, counts, densities, and totals
A two-dimensional profile count is not automatically equivalent to a three-dimensional cell number. State exactly what is being estimated.

### 4. Define the counting rule before analysis
Document the probe, inclusion/exclusion boundaries, section sampling fraction, area sampling fraction, and thickness-related parameters where applicable.

### 5. Preserve blinding where feasible
Group labels can unintentionally influence field selection or borderline counting decisions.

### 6. Record the sampling hierarchy
Keep identifiers for animal/specimen, section, region, field, observer, and repeated measurement. This prevents fields from being mistaken for independent biological replicates.

### 7. Report the method transparently
A reader should be able to reconstruct how specimens became sections, how sections became sampled fields, and how sampled observations became the reported estimate.

## Open-source direction

The toolkit aims to provide transparent templates and small utilities that support documentation, quality control, and reproducible analysis. It does not claim that a generic script can replace appropriate stereological design.

## References
- Slomianka L. Basic quantitative morphological methods applied to the central nervous system. Journal of Comparative Neurology (2021). https://doi.org/10.1002/cne.24976
- Overk C, Mobley WC. Stereology with OPEN-Stereo: low-cost, accessible, and accurate cellular quantification. Scientific Reports (2026). https://doi.org/10.1038/s41598-025-33697-x
