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

## How to run
1. `pip install -r requirements.txt`
2. Get the raw data by following [data/README.md](data/README.md).
3. Run the notebooks in `notebooks/project/` in numerical order.

## Reference
Chowdhury, A.F.M.K., Kern, J., Dang, T.D. and Galelli, S. (2020). PowNet: A Network-Constrained Unit Commitment/Economic Dispatch Model for Large-Scale Power Systems Analysis. *Journal of Open Research Software*, 8(1), 5. https://doi.org/10.5334/jors.302

## AI assistance
Claude (Anthropic) was used to help understand the dataset, check data quality, draft the documentation, and write and run the code and interpretation in notebook 01. 