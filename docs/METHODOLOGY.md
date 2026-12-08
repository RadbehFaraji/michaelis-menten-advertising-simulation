# Methodology and data-generation process

## 1. Nature of the data

All observations are synthetic and generated programmatically. No real advertising campaign, platform, company, customer, or market observations were collected.

## 2. Response function

For channel \(c\), spend level \(x\), and replication \(r\), the generator computes:

\[
\mu_{c,x} = \frac{\beta_c x}{K_c+x}
\]

and adds random error:

\[
Y_{c,x,r} = \mu_{c,x} + \varepsilon_{c,x,r},
\qquad
\varepsilon_{c,x,r}\sim\mathcal{N}(0,\sigma_c^2)
\]

with \(\sigma_c=0.015\beta_c\).

## 3. Design

There are four channels and ten spend levels per channel. Each channel–spend combination is replicated three times. Therefore, the total number of observations is:

\[
4\times10\times3=120.
\]

The spend levels are 500, 1,000, 1,500, 2,500, 3,500, 5,000, 7,000, 9,000, 12,000, and 16,000.

## 4. Generating parameters

| Channel | \(\beta\) | \(K\) | \(\sigma=0.015\beta\) |
|---|---:|---:|---:|
| Social Media | 1,200 | 3,500 | 18.00 |
| Search Engine | 1,500 | 3,000 | 22.50 |
| Display Advertising | 950 | 4,200 | 14.25 |
| Video Advertising | 1,350 | 5,000 | 20.25 |

These values are fixed simulation inputs, not estimates from empirical observations.

## 5. Train/test assignment

Within each channel–spend combination, replications 1 and 2 are labeled `Train`; replication 3 is labeled `Test`. This yields 80 training observations and 40 test observations. It is a replication-based split, not a temporal or independent-market split.

## 6. Randomness and reproducibility

The script uses `numpy.random.default_rng(20261207)`. Re-running the script with the listed dependencies and the same code should reproduce the generated observations, subject to normal floating-point/library-version differences.

## 7. Parameter estimation

For each channel, the generator selects only rows labeled `Train` and estimates \(\beta\) and \(K\) by nonlinear least squares using SciPy's `least_squares`, with positive lower bounds on both parameters. The workbook reports fitting and validation summaries.

## 8. Scope

The dataset is suitable for demonstrating nonlinear saturation modeling, parameter recovery under a controlled data-generating process, train/test evaluation, and related computational exercises. It is not evidence about actual advertising effectiveness.
