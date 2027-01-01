# Results
Store final plots, forecasts and model comparison tables here. Label units, timestamps, forecast horizon and evaluation period. Do not store sensitive data. Update the README with interpretation, not just screenshots.

## Files to create using your own data
- `model_comparison.csv`: one row per model, with evaluation period/protocol, horizon, validation MAE/RMSE and final test metrics when available under the frozen evaluation procedure. Use the same evaluation conditions for model comparisons.
- `forecasts.csv`: future timestamp, forecast value, target units, and prediction interval bounds if appropriate. These are future forecasts, not validation predictions.
- `validation_naive.csv` (created by notebook 03): validation predictions of the naive baseline, with forecast day (`origin`), target day, days ahead (`step`), forecast and actual value in MW.
- `validation_arima.csv` (created by notebook 04): the same columns for ARIMA(1,1,0) and ARIMA(5,1,0), with the model name in `model`.
- `validation_ses_ar.csv` (created by notebook 04b): the same columns for SES and AR(11) on the daily changes. `validation_ses_ar_metrics.csv` is the summary table for those models and naive, in MW.
- `test_predictions.csv` (created by notebook 05): the same columns for the test period, July to December 2016.
- `figures/`: labelled time plots, actual-versus-forecast plots, model comparison and final forecast visualizations.

Do not fill final results with the fictional practice example. Do not tune the model using the held-out test results.
