# Campanian Ignimbrite findspots as RO-Crate

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25293887.svg)](https://doi.org/10.5281/zenodo.25293887)

Concept DOI (all versions): [10.5281/zenodo.25293887](https://doi.org/10.5281/zenodo.25293887); version v1.0.0: [10.5281/zenodo.25293888](https://doi.org/10.5281/zenodo.25293888)

FAIR Digital Object (RO-Crate 1.1) packaging the CIDOC CRM / Fuzzy Spatial Linking Turtle graph of Campanian Ignimbrite (CI) findspots.

- `ro-crate-metadata.json`: crate metadata (authors, licence, file hashes, triple counts)
- `rdf/ci_findspots.ttl`: 12 archaeological findspots (3364 triples)
- `rdf/ci_site_annotations.ttl`: site annotations (64 triples)

Source: [GeoScience-FAIRification-LOD](https://github.com/Research-Squirrel-Engineers/GeoScience-FAIRification-LOD), commit `eec8fe52166ae8053b82b3f8a4b97d61dd9a9f1f`; software DOI [10.5281/zenodo.18814640](https://doi.org/10.5281/zenodo.18814640).

Rebuild: `python build_rocrate.py <path-to-source-repo> . --config ci_config.json`

## Licence
Data and metadata: CC-BY-4.0 (see `LICENSE`). Build script: MIT.
