# Project Proposal (A3.1)

**Topic approval status:** [TODO: Pending / Revise / Approved]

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

The forecast is actionable if it arrives before the weekly plan is set and its error is small compared with the generation being planned.

## 3. Data suitability
- **Source:** PowNet v1.3 (MIT licence). See [data/README.md](../data/README.md).
- **History:** 1,095 daily values, enough for a 7-day horizon with separate training, validation and test periods.
- **Seasonality:** only three annual cycles, and two in training. This is weak evidence for estimating yearly seasonality.
- **Why daily:** the source files are hourly, but nearly all values are one daily value repeated 24 times. Treating them as hourly would overstate the amount of information.

## 4. Planned data split
| Period | Dates | Days |
|---|---|---|
| Training | 2014-01-01 to 2015-12-31 | 730 |
| Validation | 2016-01-01 to 2016-06-30 | 181 |
| Test | 2016-07-01 to 2016-12-31 | 184 |

The split is chronological. Exploration for modelling uses training data only, and the test period is kept for the final evaluation.

**Disclosure:** 2016 data was examined in a preliminary look at the dataset, before this split was set. Those results will not be used to choose models.

## 5. Tentative models
- **Baseline:** naive forecast (the latest observed value is used for all 7 days).
- **Additional taught model:** SES or AR, chosen after checking stationarity on the training data.
- **Later, if justified:** ARIMA or SARIMA.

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
