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
| Nguon Nuongswayumphou (leader) | swayumphou | Naive baseline |
| Cheat Kimlang | kimlang | Data preparation |
| Cheat Kimly | CheatKimly | Data exploration |
| Chen Fouchea | ChenFouchea | Validation, model choice and test |
| Pheout Visot | | AR model on daily changes |

## Data quality and limitations
- One day is absent (29 February 2016). It is reported and not filled.
- There are no duplicate timestamps, missing values or negative values.
- Some dams reach higher maximum values in 2016 than in 2014-2015, so the calculation method or settings may have changed.
- The data ends in 2016 and does not represent Cambodia's current power system.

## Method
1. Add the six dams for each hour, then average by day.
2. Split by date: training 2014-2015, validation January to June 2016, test July to December 2016.
3. Explore the training data only. The test period is used once, after the final model is fixed. Some 2016 data was seen in an early look at the dataset, before the split was set. It was not used to choose the model.
4. Forecast the next 7 days on every day of the validation period, and later the test period, using only values known on that day. The full rules are in the [project proposal](docs/project_proposal.md).

![Daily available hydropower, training period](results/figures/01_training_time_plot.png)

Hydropower rises strongly in the wet season and can change suddenly. Recent days are informative, and there is no weekly pattern.

## Results
The final model is the **naive forecast**. We chose it from the validation results and fixed the choice before using the test period.

| Model | Validation MAE | Test MAE | Validation RMSE | Test RMSE |
|---|---:|---:|---:|---:|
| **Naive (final model)** | 27.94 | 60.76 | 44.56 | 101.79 |
| SES (alpha = 1, same as naive) | 27.94 | - | 44.56 | - |
| ARIMA(1,1,0) | 28.27 | 59.96 | 45.11 | 101.45 |
| ARIMA(5,1,0) | 27.95 | 59.16 | 43.92 | 95.65 |
| AR(11) on daily changes | 28.35 | 60.02 | 43.97 | 93.14 |

All values are in MW, over forecasts of 1 to 7 days ahead. The last three models are AR models on the daily changes, with 1, 5 and 11 past changes.

- **Validation (January to June 2016):** the models were almost equal, so we chose the simplest one.
- **Test (July to December 2016):** all errors were more than twice as large, because hydropower changed suddenly several times from September to November. Naive had the highest errors of the four models we tested: up to 1.6 MW worse in MAE and up to 8.6 MW worse in RMSE. We report this and do not change the final model after seeing the test.
- **Use:** the forecast is useful in steady periods. When hydropower changes suddenly, the operator also needs backup coal or imports: about 1 test prediction in 5 missed by more than 100 MW.

![Naive forecast and actual hydropower, test period](results/figures/05_naive_test.png)

![Naive forecast and actual hydropower, validation period](results/figures/03_naive_validation.png)

![Error by days ahead for naive, ARIMA(1,1,0) and ARIMA(5,1,0), validation period](results/figures/04_model_comparison.png)

## Final forecast
The data ends on 31 December 2016, so we forecast 1 to 7 January 2017. The naive model gives **214.9 MW for each day**. Based on past errors in December and January, the range is about 195 to 236 MW on the first day and 179 to 240 MW on the seventh day. The range is not a guarantee. All values are in [results/forecasts.csv](results/forecasts.csv).

![Forecast for 1 to 7 January 2017](results/figures/06_final_forecast.png)

## Documents
- [Project proposal](docs/project_proposal.md)
- [Data documentation](data/README.md)
- [Team contributions](docs/team_contributions.md)
- [Notebook 01: data exploration](notebooks/project/01_data_exploration.ipynb)
- [Notebook 02: data preparation](notebooks/project/02_data_preparation.ipynb)
- [Notebook 03: naive baseline](notebooks/project/03_baseline_forecasting.ipynb)
- [Notebook 04: AR model on daily changes](notebooks/project/04_model_implementation.ipynb)
- [Notebook 04b: SES and AR(11)](notebooks/project/04b_ses_and_ar_models.ipynb), with shared code in [src/forecasting.py](src/forecasting.py)
- [Notebook 05: validation, model choice and test](notebooks/project/05_model_evaluation.ipynb)
- [Notebook 06: final forecast](notebooks/project/06_final_forecast.ipynb)
- [Checkpoint checklist](docs/checkpoint_checklist.md)

## How to run
1. `pip install -r requirements.txt`
2. The raw data is already in `data/raw/`, so no download is needed. Its source is described in [data/README.md](data/README.md).
3. Open the notebooks from the `notebooks/project/` folder and run them in numerical order (04b after 04).

Notebook 02 creates the data file that all later notebooks need. Notebooks 04 and 04b also read the results of notebook 03, and notebook 05 reads the results of 03, 04 and 04b and the raw data for the test period. The notebooks were run with Python 3.14. The app was also checked with Python 3.13.

## Streamlit app (optional)
The app shows the saved results. It does not train any model. From the main project folder, run:

`python -m streamlit run app/Home.py`

| File | Purpose |
|---|---|
| `app/Home.py` | First page: final model, test error, forecast and limits |
| `app/pages/1_Data.py` | Plot of the data with the training, validation and test periods |
| `app/pages/2_Model_comparison.py` | Errors of each model, and actual against forecast values in the test period |
| `app/pages/3_Forecast.py` | Forecast for 1 to 7 January 2017 with its range |
| `app/pages/4_About.py` | Purpose, data, method, team and reference |
| `app/data_loader.py` | Reads the files in `data/` and `results/` for all pages |
| `.streamlit/config.toml` | Colours of the app |

## Reference
Chowdhury, A.F.M.K., Kern, J., Dang, T.D. and Galelli, S. (2020). PowNet: A Network-Constrained Unit Commitment/Economic Dispatch Model for Large-Scale Power Systems Analysis. *Journal of Open Research Software*, 8(1), 5. https://doi.org/10.5334/jors.302

## Course materials
The setup, checklist, rubric, resource and presentation guides in `docs/`, and `results/README.md`, come from the lecturer's Project Scaffold v9.

## AI assistance
Claude (Anthropic) was used to help understand the dataset, check data quality, understand and correct the code, and improve the code, the Streamlit app and the documents.