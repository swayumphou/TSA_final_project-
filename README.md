# Hydroelectric Energy Forecasting: Daily Available Hydropower in Cambodia

TSA301 semester final project | DSE Year 3, M1 | Group 08 | Royal University of Phnom Penh


## Overview
We forecast Cambodia's total available hydropower for the next 7 days, to support planning of coal generation and electricity imports.

| Item | Value |
|---|---|
| Target | Total available hydropower from six domestic dams |
| Unit | MW (daily average) |
| Frequency | Daily |
| Forecast horizon | 7 days ahead |
| Coverage | 2014-01-01 to 2016-12-31 (1,095 days; 2016-02-29 absent) |
| Source | PowNet v1.3, https://zenodo.org/records/4688309 |

**Important:** the target is simulated from rainfall and reservoir models. It is not metered generation.

## Team
| Member | Role |
|---|---|
| Nguon Nuongswayumphou | Repository manager |
| Cheat Kimlang | Data lead |
| Cheat Kimly | Data quality |
| Chen Fouchea | Exploration and modelling |
| Pheout Visot | Proposal and review |

## Documents
- [Project proposal](docs/project_proposal.md)
- [Data documentation](data/README.md)
- [Team contributions](docs/team_contributions.md)
- Data exploration: `notebooks/project/01_data_exploration.ipynb`

## Methodology
| Notebook | Purpose |
|---|---|
| `01_data_exploration` | Quality checks, time plot and ACF (training data only) |
| `02_data_preparation` | Daily series, 29 Feb 2016 handling, data split, saves `data/processed/daily_hydro.csv` |
| `03_baseline_forecasting` | Evaluation protocol and naive baseline |
| `04_model_implementation` | SES and AR models, comparison with the baseline |

Shared evaluation code is in `src/forecasting.py`.

**Data split**
| Period | Dates |
|---|---|
| Training | 2014-01-01 to 2015-12-31 |
| Validation | 2016-01-01 to 2016-06-30 |
| Test | 2016-07-01 to 2016-12-31 (kept for the final evaluation) |

**Evaluation protocol:** rolling origin. On each day from 2015-12-31 to 2016-06-23, each model forecasts the next 1-7 days using only data up to that day. Parameters are fitted on training data only. Forecasts are scored with MAE and RMSE (MW). 29 Feb 2016 (imputed) is not used as an origin or scored.

## Preliminary validation results
| Model | MAE 1 day ahead | MAE 7 days ahead | MAE overall | RMSE overall |
|---|---|---|---|---|
| Naive | 12.7 | 39.2 | 28.0 | 44.7 |
| SES (alpha = 1) | 12.7 | 39.2 | 28.0 | 44.7 |
| AR(11) on day-to-day change | 13.5 | 39.2 | 28.5 | 44.1 |

All values in MW. Neither additional model beats the naive baseline in a meaningful way, and the largest errors occur at the start of the wet season. See notebook 04 for details. Files: `results/validation_metrics.csv`, `results/validation_forecasts.csv`, `results/figures/`.

## How to run
1. `pip install -r requirements.txt`
2. Get the raw data by following [data/README.md](data/README.md).
3. Run the notebooks in `notebooks/project/` in numerical order, from that folder. Notebook 02 creates the processed file used by notebooks 03 and 04.

## Reference
Chowdhury, A.F.M.K., Kern, J., Dang, T.D. and Galelli, S. (2020). PowNet: A Network-Constrained Unit Commitment/Economic Dispatch Model for Large-Scale Power Systems Analysis. *Journal of Open Research Software*, 8(1), 5. https://doi.org/10.5334/jors.302

## AI assistance
Claude (Anthropic) was used to help understand the dataset, check data quality, draft the documentation, and write and run the code and interpretation in notebooks 01-04 and `src/forecasting.py`. 