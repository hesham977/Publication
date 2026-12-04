# Open Anatomy Research Toolkit

[![Tests](https://github.com/hesham977/Publication/actions/workflows/tests.yml/badge.svg)](https://github.com/hesham977/Publication/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Version](https://img.shields.io/badge/version-0.1.0-blue.svg)

An open-source, reproducibility-oriented toolkit for **anatomy, histology, histomorphometry, stereology, microscopy and experimental morphology**.

## Why this project exists

Quantitative morphology often involves repeated work that is difficult to audit later: defining sampling rules, recording microscopy metadata, separating biological from technical replication, documenting image-processing decisions, and turning measurements into reproducible summaries. This project collects practical templates, checklists and small tested utilities to make those workflows easier to document, reproduce and share.

## Quick start

Clone or download the repository, then run the synthetic worked example with Python 3:

```bash
python tools/analyze_histomorphometry.py examples/example_histomorphometry.csv --animal-table
```

Run the test suite:

```bash
python -m unittest discover -s tests -v
```

The analyzer deliberately collapses repeated measurements within each animal before group summaries so microscope fields are not silently treated as independent biological replicates.

## Scientific resources

### Quantitative morphology and microscopy
- [Histomorphometry workflow](docs/histomorphometry_workflow.md)
- [Microscopy image-analysis checklist](docs/microscopy_image_analysis_checklist.md)
- [Design-based stereology principles](docs/stereology_principles.md)
- [Immunohistochemistry quantification framework](docs/immunohistochemistry_quantification.md)
- [Electron microscopy morphometry checklist](docs/electron_microscopy_morphometry.md)
- [Statistical analysis principles](docs/statistical_analysis_principles.md)

### Experimental design and research integrity
- [ARRIVE 2.0 planning checklist](docs/experimental_design_arrive2_checklist.md)
- [Responsible AI use in anatomy and histology research](docs/ai_in_anatomy_research.md)
- [Scientific references and standards](REFERENCES.md)
- [Security and research data-safety policy](SECURITY.md)

### Reusable templates
- [Histomorphometry data template](templates/histomorphometry_data_template.csv)
- [Microscopy metadata template](templates/microscopy_metadata_template.csv)
- [Experiment manifest](templates/experiment_manifest.csv)
- [Image-analysis audit log](templates/image_analysis_audit_log.csv)
- [Data dictionary](templates/data_dictionary.md)

## Executable tools

- `tools/analyze_histomorphometry.py` — biological-replicate-aware descriptive analysis.
- `tools/summarize_measurements.py` — lightweight measurement summaries.
- `tests/` — unit tests executed automatically by GitHub Actions.
- `examples/` — clearly labelled synthetic demonstration data and usage instructions.

The current CI matrix tests supported code on Python 3.10, 3.11, 3.12 and 3.13.

## Contributing

Contributions are welcome from anatomists, histologists, morphologists, biomedical researchers, educators, students and developers. You do **not** need to be a programmer to contribute: methodological corrections, documentation, validation examples, templates and reproducibility improvements are valuable.

Start with [CONTRIBUTING.md](CONTRIBUTING.md). GitHub issue forms are available for bug reports and scientific-resource proposals, and pull requests include a research-integrity checklist.

See the [project roadmap](ROADMAP.md) for planned development.

## Scientific integrity

Example datasets are explicitly synthetic unless stated otherwise. The project does not fabricate experimental results, replace ethics approval, or substitute generic scripts for study-specific statistical, stereological or methodological expertise. Raw observations, biological sampling structure, exclusions and analysis decisions should remain auditable.

## Citation

Citation metadata are provided in [CITATION.cff](CITATION.cff). If the toolkit contributes materially to published work, please cite the repository and the original methodological sources relevant to the workflow used.

## Maintainer

**Prof. Dr. Hesham N. Mustafa**  
Professor of Clinical Anatomy  
GitHub: [@hesham977](https://github.com/hesham977)  
ORCID: [0000-0003-1188-2187](https://orcid.org/0000-0003-1188-2187)

## License

Released under the [MIT License](LICENSE).

## Disclaimer

This repository is for research and educational use. It is not validated clinical software and does not provide medical diagnosis or patient-specific clinical advice.
