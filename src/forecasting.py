"""Shared helpers so every model is evaluated in exactly the same way."""
import numpy as np
import pandas as pd


def rolling_forecasts(series, origins, forecast_fn, horizon=7):
    """Make a forecast at each origin, using only data up to and including that day.

    series      : daily values (index = date)
    origins     : the days on which a forecast is issued
    forecast_fn : function(history, horizon) -> list of `horizon` forecasts
    """
    rows = []
    for origin in origins:
        history = series[:origin]          # nothing after the origin is used
        preds = forecast_fn(history, horizon)
        for h, pred in enumerate(preds, start=1):
            target = origin + pd.Timedelta(days=h)
            rows.append({"origin": origin, "target": target, "h": h,
                         "forecast": float(pred), "actual": series[target]})
    return pd.DataFrame(rows)


def score(forecasts):
    """MAE and RMSE (same unit as the data) for each horizon and overall."""
    err = forecasts["forecast"] - forecasts["actual"]
    by_h = pd.DataFrame({
        "MAE": err.abs().groupby(forecasts["h"]).mean(),
        "RMSE": np.sqrt((err ** 2).groupby(forecasts["h"]).mean()),
    })
    by_h.loc["overall"] = [err.abs().mean(), np.sqrt((err ** 2).mean())]
    return by_h
