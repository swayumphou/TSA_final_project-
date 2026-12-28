# Data Documentation

## Source
| Item | Detail |
|---|---|
| Dataset | PowNet v1.3: Unit Commitment / Economic Dispatch model in Python with data for Cambodian power system |
| Authors | A.F.M. Kamal Chowdhury, Jordan Kern, Thanh Duc Dang, Stefano Galelli, Rachel Koh, Ng Jia Yi |
| URL | https://zenodo.org/records/4688309 |
| DOI | 10.5281/zenodo.4688309 |
| Licence | MIT (reuse and sharing allowed with the licence notice) |
| Access date | 2026-12-20 |
| Coverage | 2014-01-01 to 2016-12-31, hourly, 26,280 rows |

## How the values were produced
The values are **simulated, not metered**. According to Chowdhury et al. (2020), reservoir inflow was estimated from gridded rainfall, a reservoir mass balance gave water release and level, and the hydropower equation converted these into available power. The daily results were then converted to hourly values.

## Files used
| File in `Model_withdata/input/` | Hourly rows |
|---|---|
| `hydro/data_camb_hydro_2014.csv` | 8,760 |
| `hydro/data_camb_hydro_2015.csv` | 8,760 |
| `data_camb_hydro_2016.csv` | 8,760 |

## Columns
| Column | Meaning | Unit |
|---|---|---|
| Year, Month, Day, Hour | Time stamp (hour 0-23) | - |
| KMCh | Kamchay | MW |
| KIR1h | Kirirom I | MW |
| KIR3h | Kirirom III | MW |
| LRCh | L.R. Chrum | MW |
| ATYh | Stung Atay | MW |
| TTYh | Stung Tatay | MW |

Dam names are matched to column codes using the dam table in the paper.

## Target construction
1. Sum the six dams for each hour.
2. Average the hourly totals within each day to get MW (daily average).

Result: 1,095 daily values. Multiply by 24 to get MWh per day.

## Quality checks
| Check | Result |
|---|---|
| Time order | Sorted in all three files |
| Duplicate timestamps | None |
| Missing timestamps | 24 hours: all of 2016-02-29 |
| Missing values | None |
| Negative values | None |
| Zero values | Present for all dams in at least one year; kept, as they may mean no water was available |
| Hourly variation | Values are constant within each day, except Kamchay on some days in 2016 |
| Maximum values | Higher in 2016 for five of six dams, e.g. Kirirom III from 11.9 to 18.0 MW |

## Planned treatment
- **29 February 2016:** report as absent and do not invent a value. Notebook 01 keeps it as a missing value (NaN) in the daily series; it is not filled, and it will not be scored in validation.
- **Zeros and high values:** keep them and report them.
- **2016 maximums:** note as a possible change in method or settings.

## Suitability
- **Target and horizon:** `hydro_mw`, total available hydropower in MW (daily average), forecast 7 days ahead.
- **History:** three years of daily values. This is more than the one year the project guide suggests for daily data, and enough for separate training, validation and test periods.
- **Seasonal cycles:** three yearly cycles, with two in training. This is too few to estimate a reliable yearly pattern.
- **Reserved test dates:** 2016-07-01 to 2016-12-31. All split dates are in the [project proposal](../docs/project_proposal.md).

## Prepared file
Notebook 02 creates `processed/train_validation.csv` from the raw files. It holds training and validation only, so the test period is not in it.

| Column | Meaning |
|---|---|
| date | Calendar day, 2014-01-01 to 2016-06-30 |
| hydro_mw | Total available hydropower, MW (daily average). Empty on 2016-02-29 |
| period | `training` or `validation` |

## Retrieval steps
1. Download `PowNet-master.zip` from the Zenodo page.
2. Extract it and find the three files listed above.
3. Copy them into `data/raw/` without editing them.

The three files are already in `data/raw/`, with the PowNet licence (`PowNet_LICENSE.txt`). On 2026-12-20 they were compared with the Zenodo archive and were identical.
