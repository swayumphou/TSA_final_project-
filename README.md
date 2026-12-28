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
| Member | GitHub username | Role |
|---|---|---|
| Nguon Nuongswayumphou (leader) | swayumphou | Repository manager |
| Cheat Kimlang | [TODO] | Data lead |
| Cheat Kimly | [TODO] | Data quality |
| Chen Fouchea | ChenFouchea | Exploration and modelling |
| Pheout Visot | [TODO] | Proposal and review |

## Data quality and limitations
- One day is absent (29 February 2016). It is reported and not filled.
- There are no duplicate timestamps, missing values or negative values.
- Some dams reach higher maximum values in 2016 than in 2014-2015, so the calculation method or settings may have changed.
- The data ends in 2016 and does not represent Cambodia's current power system.

## Method so far
1. Add the six dams for each hour, then average by day.
2. Split by date: training 2014-2015, validation January to June 2016, test July to December 2016.
3. Explore the training data only. The test period is kept for the final evaluation.
4. Forecast the next 7 days on every day from 31 December 2015 to 23 June 2016, using only values known on that day. The full rules are in the [project proposal](docs/project_proposal.md).

![Daily available hydropower, training period](results/figures/01_training_time_plot.png)

Hydropower rises strongly in the wet season and can change suddenly. Recent days are informative, and there is no weekly pattern.

## Validation results so far
| Model | MAE (MW) | RMSE (MW) |
|---|---:|---:|
| Naive baseline | 27.94 | 44.56 |
| SES (alpha = 1) | 27.94 | 44.56 |
| ARIMA(1,1,0) | 28.27 | 45.11 |
| ARIMA(5,1,0) | 27.95 | 43.92 |
| AR(11) on daily changes | 28.35 | 43.97 |

All models are scored on the same 1,225 predictions. The last three are all AR models on the daily changes, with 1, 5 and 11 past changes. The differences are too small to matter in practice: SES is the same as naive, and ARIMA(5,1,0) has the same MAE as naive and a slightly lower RMSE. For all models the error grows from about 13 MW one day ahead to about 39 MW seven days ahead. These are validation results, not final test results.

![Naive forecast and actual hydropower, validation period](results/figures/03_naive_validation.png)

![Error by days ahead for naive, ARIMA(1,1,0) and ARIMA(5,1,0), validation period](results/figures/04_model_comparison.png)

## Documents
- [Project proposal](docs/project_proposal.md)
- [Data documentation](data/README.md)
- [Team contributions](docs/team_contributions.md)
- [Notebook 01: data exploration](notebooks/project/01_data_exploration.ipynb)
- [Notebook 02: data preparation](notebooks/project/02_data_preparation.ipynb)
- [Notebook 03: naive baseline](notebooks/project/03_baseline_forecasting.ipynb)
- [Notebook 04: AR model on daily changes](notebooks/project/04_model_implementation.ipynb)
- [Notebook 04b: SES and AR(11)](notebooks/project/04b_ses_and_ar_models.ipynb), with shared code in [src/forecasting.py](src/forecasting.py)
- [Notebook 05: validation and model choice](notebooks/project/05_model_evaluation.ipynb) (in progress; the test period has not been used yet)
- [Checkpoint checklist](docs/checkpoint_checklist.md)

## How to run
1. `pip install -r requirements.txt`
2. Get the raw data by following [data/README.md](data/README.md).
3. Open the notebooks from the `notebooks/project/` folder and run them in numerical order (04b after 04).

Notebook 02 creates the data file that all later notebooks need. Notebooks 04 and 04b also read the results of notebook 03, and notebook 05 reads the results of 03, 04 and 04b. The notebooks were run with Python 3.14.

## Reference
Chowdhury, A.F.M.K., Kern, J., Dang, T.D. and Galelli, S. (2020). PowNet: A Network-Constrained Unit Commitment/Economic Dispatch Model for Large-Scale Power Systems Analysis. *Journal of Open Research Software*, 8(1), 5. https://doi.org/10.5334/jors.302

## Course materials
The setup, checklist, rubric, resource and presentation guides in `docs/`, and `results/README.md`, come from the lecturer's Project Scaffold v9.

## AI assistance
Claude (Anthropic) was used to help understand the dataset, check data quality, draft the documentation, suggest the evaluation protocol, and write and run the code and interpretation in notebooks 01 to 05 (including 04b) and `src/forecasting.py`. It also helped to join the two versions of notebooks 02 to 04 on 28 December 2026. 