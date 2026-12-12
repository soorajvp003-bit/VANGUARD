# Data directory

The NASA source archive and extracted text files belong under `raw/CMAPSS/`. Derived labels, split partitions, and scaled variants are written under `interim/` or `processed/`. Raw, interim, and processed files are excluded from Git so benchmark data is not redistributed accidentally.

Use `scripts/acquire_cmapss_fd001.py` to download and validate the official NASA archive. The script does not overwrite differing files. Source links, schema, characteristics, and local archive checksums are documented in `docs/dataset_documentation.md` and the local `raw/CMAPSS/manifest.json`.
