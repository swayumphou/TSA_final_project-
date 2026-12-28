# Project Proposal (A3.1)

| Field | Detail |
|---|---|
| Group | 08 |
| Team leader | Nguon Nuongswayumphou |
| Members | Nguon Nuongswayumphou, Cheat Kimlang, Cheat Kimly, Chen Fouchea, Pheout Visot |
| Project title | Hydroelectric Energy Forecasting: Daily Available Hydropower in Cambodia |
| Category | Energy |
| Repository | https://github.com/swayumphou/TSA_final_project- |
| **Topic approval status** | **Revise** (class registration sheet, checked 2026-12-28) |

### Response to the lecturer's feedback
Feedback on the registration sheet, checked 2026-12-28:

| Feedback | Response |
|---|---|
| Provide the exact dataset file | Three files from PowNet v1.3 (https://zenodo.org/records/4688309): `data_camb_hydro_2014.csv`, `data_camb_hydro_2015.csv` and `data_camb_hydro_2016.csv`. Unchanged copies are in `data/raw/`. |
| Verify `hydro_mw` and its unit | We calculate `hydro_mw`: the sum of the six dam columns for each hour, averaged by day. The unit is MW (daily average). |
| Location | Six dams in Cambodia: Kamchay, Kirirom I, Kirirom III, L.R. Chrum, Stung Atay and Stung Tatay. |
| Time coverage and observation count | 2014-01-01 to 2016-12-31: 26,280 hourly rows, which give 1,095 daily values. 29 February 2016 is absent. |
| Actual hydro generation versus capacity or simulated output | **Simulated output.** The values are the power that the PowNet authors calculated from rainfall and reservoir models. They are not metered generation and not installed capacity. |
| Align the grid-planning decision with the 7-day target | Each day, the operator arranges coal generation and imports for the next 7 days. Our forecast gives one value for each of those same 7 days and can be updated every day. |

An earlier comment asked whether we forecast generation or demand. We forecast the **supply side, not demand**.

## 1. Forecasting question
What will Cambodia's total available hydropower be on each of the next 7 days?

| Field | Response |
|---|---|
| Intended user | A grid operator planning Cambodia's electricity supply |
| Decision | How much coal generation and imported electricity to arrange for the next 7 days |
| Target and unit | Total available hydropower from six domestic dams, MW (daily average) |
| Time index and frequency | Calendar date, daily |
| Forecast horizon | 7 days ahead; a new forecast can be issued each day |

## 2. Why forecasting is useful
Available hydropower changes strongly between the dry and wet seasons. In the PowNet model, hydropower is the lowest-cost source, and coal, imports and oil supply the rest.

- **Low forecast:** arrange more coal generation or imports.
- **High forecast:** reduce planned coal generation and imports.

The forecast is actionable if it arrives before the plan for those 7 days is set and its error is small compared with the generation being planned.

## 3. Data suitability
- **Source:** PowNet v1.3 (MIT licence). See [data/README.md](../data/README.md).
- **History:** 1,095 daily values, enough for a 7-day horizon with separate training, validation and test periods.
- **Seasonality:** only three annual cycles, and two in training. This is weak evidence for estimating yearly seasonality.
- **Why daily:** the source files are hourly, but nearly all values are one daily value repeated 24 times. Treating them as hourly would overstate the amount of information.
- **Quality checks:** no duplicate timestamps, missing values or negative values. One day, 29 February 2016, is absent and is not filled.

### Initial findings (training data only)
![Daily available hydropower, training period](../results/figures/01_training_time_plot.png)

- **Level:** the average is 257 MW, ranging from 49 to 571 MW.
- **Seasons:** hydropower is lowest around March to May and highest from June to September, apart from a sharp drop in October of both years.
- **Dependence:** autocorrelation is 0.97 at lag 1 and falls slowly, so recent values are informative and the series does not look stationary. There is no weekly pattern.
- **Main risk:** sudden changes. The largest one-day rise was 244 MW, while a typical daily change is 7 MW.

The full analysis is in [notebook 01](../notebooks/project/01_data_exploration.ipynb).

## 4. Planned data split
| Period | Dates | Days |
|---|---|---|
| Training | 2014-01-01 to 2015-12-31 | 730 |
| Validation | 2016-01-01 to 2016-06-30 | 181 |
| Test | 2016-07-01 to 2016-12-31 | 184 |

The split is chronological. Exploration for modelling uses training data only, and the test period is kept for the final evaluation.

- **Why these dates:** training covers two full years, so it includes two dry and two wet seasons. Validation and test each hold about 25 separate 7-day periods.
- **Why not a random split:** it would let the models learn from days after the ones they predict, which is impossible in real use.
- **Weakness:** validation covers January to June and test covers July to December, so validation does not include the peak of the wet season.

### Evaluation protocol
Every model is tested with the same rules:

| Rule | Our choice |
|---|---|
| When we forecast | Every day from 2015-12-31 to 2016-06-23 (176 forecasts), each for the next 7 days |
| What the model may use | Only values up to the day the forecast is made |
| How we score | MAE and RMSE in MW, over all 7 days together |
| 29 February 2016 | Not scored, because it has no data |

This gives 1,232 predictions for each model, of which 1,225 are scored.

**Disclosure:** 2016 data was examined in a preliminary look at the dataset, before this split was set. Those results will not be used to choose models.

## 5. Tentative models
- **Baseline:** naive forecast (the latest observed value is used for all 7 days).
- **Additional taught model:** AR on the daily changes, because the original series is not shown to be stationary but the changes are. We test 1 and 5 past changes, written ARIMA(1,1,0) and ARIMA(5,1,0).
- **More past changes:** we also test 11, written AR(11), because AIC prefers it when up to 14 are allowed.
- **SES:** tested, but it gives the same forecast as naive (alpha = 1).
- **Later, if justified:** other ARIMA or SARIMA models.

Models will be compared using MAE and RMSE, both in MW, on the same forecast dates and horizons.

## 6. Limitations
- The target is simulated, not metered, so results describe modelled water availability rather than actual plant output.
- Some dams reach higher maximum values in 2016 than in 2014-2015, so the calculation method or capacity settings may have changed.
- The data ends in 2016 and does not represent Cambodia's current power system.
- The forecast is one input to planning, not a guarantee of supply.

## 7. Alternative topic
Daily PM2.5 in Phnom Penh, Cambodia (category: Environment). Source: Open-Meteo Air Quality API, https://open-meteo.com/en/docs/air-quality-api. These values also come from a model (CAMS), not a monitoring station.

## 8. Team plan
| Date | Milestone |
|---|---|
| 21 Dec 2026 | A3.1: proposal, data documentation, exploration |
| 25 Dec 2026 | A3.2: baseline and additional model |
| 30 Dec 2026 | A3.3: validation and evaluation |
| 4 Jan 2027 | A4.1 portfolio, presentation and A4.2 individual defence |

Roles are listed in [team_contributions.md](team_contributions.md).
