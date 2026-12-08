# Simulated Michaelis–Menten Dataset for Advertising Budget Allocation

[![Version](https://img.shields.io/badge/version-1.0.0-blue)]()

## Dataset status

**This repository contains synthetic, computer-generated data. It does not contain observations collected from real companies, advertising platforms, customers, or markets.** It is intended for methodological demonstration, model fitting, validation, and computational experiments.

## Overview

The dataset represents advertising response with a Michaelis–Menten saturation function:

\[
y = \frac{\beta x}{K+x} + \varepsilon
\]

where:

- \(x\): advertising spend;
- \(\beta\): asymptotic response parameter;
- \(K\): half-saturation spend level;
- \(\varepsilon\): normally distributed random error;
- \(y\): simulated response.

The simulation uses four advertising channels, ten spend levels per channel, and three replications per channel–spend combination, resulting in **120 observations**.

## Repository contents

| Path | Description |
|---|---|
| `data/modeling_data.csv` | Seven-column modeling dataset supplied with the project (120 rows). |
| `data/full_generation_data.csv` | Eleven-column generated dataset, including the true mean and error terms (120 rows). |
| `data/simulation_workbook.xlsx` | Original Excel workbook with eight analytical/documentation sheets. |
| `src/generate_data.py` | Reproducible generation script; writes the full generated dataset to `data/`. |
| `src/generate_data_original.py` | Original supplied generation script, preserved without edits. |
| `docs/METHODOLOGY.md` | Data-generating process, design, and modeling notes. |
| `docs/DATA_DICTIONARY.md` | Column definitions and workbook sheet inventory. |
| `docs/PERSIAN_UPLOAD_GUIDE.md` | Persian step-by-step publication guide. |
| `zenodo_metadata_template.md` | Metadata to copy into Zenodo; author details and license must be completed by the depositor. |

## Simulation design

The generation script specifies the following channel-level parameters:

| Channel | \(\beta\) | \(K\) | Error SD (\(0.015\beta\)) |
|---|---:|---:|---:|
| Social Media | 1,200 | 3,500 | 18.0 |
| Search Engine | 1,500 | 3,000 | 22.5 |
| Display Advertising | 950 | 4,200 | 14.25 |
| Video Advertising | 1,350 | 5,000 | 20.25 |

The spend levels are 500, 1,000, 1,500, 2,500, 3,500, 5,000, 7,000, 9,000, 12,000, and 16,000.

For each channel and spend level, replications 1 and 2 are assigned to `Train`, and replication 3 is assigned to `Test` (80 training and 40 test observations overall).

## Reproducibility

Requirements are listed in `requirements.txt`. From the repository root, run:

```bash
python -m pip install -r requirements.txt
python src/generate_data.py
```

The script uses NumPy's `default_rng` with seed `20261207`. It generates the 120-row dataset and fits the Michaelis–Menten function separately for each channel on the training observations using SciPy nonlinear least squares.

## Analytical workbook

The Excel workbook contains these eight sheets:

1. `روش_تولید_داده` — data-generation method and usage notes;
2. `داده_مدلسازی` — seven-column modeling dataset;
3. `داده_تولید` — eleven-column generation dataset;
4. `آمار_توصیفی` — descriptive statistics;
5. `پارامترهای_مولد` — generating parameters;
6. `برازش_اعتبارسنجی` — model fitting and validation results;
7. `پیش‌بینی_باقیمانده` — fitted values and residuals;
8. `تخصیص_بودجه` — budget allocation analysis.

## Important interpretation limits

- The data are synthetic; estimates and validation metrics describe this simulation only.
- The four channels and their parameter values are design choices in the generator, not empirical estimates of actual advertising markets.
- The `Train`/`Test` split is replication-based within each spend level, not a time-based split.
- The data should not be described in a paper as observed real-world campaign data.

## Citation

## Published Dataset

The dataset is published on Mendeley Data:

**DOI:** [https://doi.org/10.17632/tx6rv7xr8r.1](https://doi.org/10.17632/tx6rv7xr8r.1)

**Citation:**

Faraji, R. (2026). *Simulated Michaelis–Menten dataset for advertising budget allocation* (Version 1) [Data set]. Mendeley Data. https://doi.org/10.17632/tx6rv7xr8r.1

The dataset consists of synthetic data generated using a Michaelis–Menten response model. See the Mendeley Data record for the published dataset and its documentation.
## License

The depositor must select and confirm a license before public release. See `LICENSE_SELECTION_REQUIRED.txt` and `zenodo_metadata_template.md`.
