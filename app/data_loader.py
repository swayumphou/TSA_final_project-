"""Load the project files for the app. The app only reads files; the notebooks create them."""
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
DAMS = ["KMCh", "KIR1h", "KIR3h", "LRCh", "ATYh", "TTYh"]


@st.cache_data
def load_daily():
    """Total hydropower of the six dams, MW (daily average), prepared as in notebook 02."""
    files = [ROOT / "data" / "raw" / f"data_camb_hydro_{year}.csv" for year in (2014, 2015, 2016)]
    raw = pd.concat([pd.read_csv(file) for file in files], ignore_index=True)
    raw["time"] = pd.to_datetime(raw[["Year", "Month", "Day", "Hour"]])
    return raw.set_index("time")[DAMS].sum(axis=1).resample("D").mean().rename("hydro_mw")


@st.cache_data
def load_model_comparison():
    """Validation and test errors of each model (created by notebook 05)."""
    return pd.read_csv(RESULTS / "model_comparison.csv", index_col="model")


@st.cache_data
def load_test_predictions():
    """Every forecast made in the test period (created by notebook 05)."""
    return pd.read_csv(RESULTS / "test_predictions.csv", parse_dates=["origin", "target"])


def load_forecasts():
    """Final 7-day forecast, or None until notebook 06 has created it."""
    file = RESULTS / "forecasts.csv"
    return pd.read_csv(file) if file.exists() else None
