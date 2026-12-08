# Data dictionary

## `modeling_data.csv` (7 columns)

| Column | Meaning |
|---|---|
| `Observation_ID` | Unique row identifier. |
| `Channel_EN` | Advertising channel name in English. |
| `Channel_FA` | Advertising channel name in Persian. |
| `Spend` | Simulated advertising spend level. |
| `Replication` | Replication index (1–3) within channel and spend level. |
| `Set` | `Train` for replications 1–2; `Test` for replication 3. |
| `Response_Y` | Simulated response after adding random error. |

## `full_generation_data.csv` (11 columns)

Contains all seven modeling columns plus:

| Column | Meaning |
|---|---|
| `Spend_Level_ID` | Index of the spend level (1–10). |
| `True_Mean` | Noise-free response βx/(K+x). |
| `Error_Epsilon` | Random error added to the true mean. |
| `Sigma_Error` | Channel-specific error standard deviation. |

The identity `Response_Y = True_Mean + Error_Epsilon` holds up to floating-point precision.

## Excel workbook sheets

| Sheet | Contents |
|---|---|
| `روش_تولید_داده` | Method and usage notes. |
| `داده_مدلسازی` | Modeling dataset. |
| `داده_تولید` | Full generated dataset. |
| `آمار_توصیفی` | Descriptive statistics. |
| `پارامترهای_مولد` | Simulation input parameters. |
| `برازش_اعتبارسنجی` | Parameter fitting and train/test metrics. |
| `پیش‌بینی_باقیمانده` | Fitted responses and residuals. |
| `تخصیص_بودجه` | Budget allocation analysis. |
