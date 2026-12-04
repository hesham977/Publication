# Responsible AI Use in Anatomy and Histology Research

AI can assist research workflows, but generated output must not be treated as scientific evidence without verification.

## Appropriate support roles
Potential uses include:
- drafting code that is subsequently reviewed and tested;
- generating documentation and data dictionaries;
- suggesting test cases;
- explaining code;
- helping structure reproducible workflows;
- assisting literature-search planning;
- improving accessibility of technical documentation.

## Human verification is required
For scientific use:
- verify generated code against known or synthetic examples;
- check calculations independently;
- verify citations against the original source;
- do not invent missing experimental values;
- do not allow AI-generated labels to become ground truth without an appropriate validation process;
- document material AI assistance when journal, institution or funder policy requires it.

## Image-analysis AI
For machine-learning image analysis, document:
- model/method and exact version;
- pretrained versus retrained versus de novo model;
- training, validation and test-set separation;
- annotation/ground-truth process;
- representative failures;
- preprocessing;
- inference parameters;
- model/code availability where possible.

Validation images must be independent of training data when evaluating generalisation.

## Privacy and research integrity
Do not upload identifiable patient data, confidential datasets, unpublished sensitive material or restricted third-party data to systems unless their governance and permissions explicitly allow it.

## Principle
AI should increase reproducibility and transparency, not obscure how a scientific result was obtained.
