import streamlit as st

from data_loader import load_forecasts, load_model_comparison

st.set_page_config(page_title="Cambodia hydropower forecast", layout="wide")

st.title("Daily available hydropower in Cambodia")
st.write("A 7-day forecast of the total available hydropower from six dams, to support planning of coal generation and electricity imports.")
st.caption("TSA301 final project, Group 08. The data is simulated (PowNet v1.3), not metered generation.")

naive = load_model_comparison().loc["Naive"]
forecasts = load_forecasts()

left, middle, right = st.columns(3)
left.metric("Final model", "Naive")
middle.metric("Average test error (MAE)", f"{naive['test_mae_mw']:.1f} MW")
right.metric("Forecast, 1-7 Jan 2017", f"{forecasts['forecast_mw'].iloc[0]:.1f} MW")

st.subheader("What we found")
st.markdown(
    """
- **The naive model uses the latest value for all 7 days.** On validation, more complex models were not clearly better, so we chose the simplest one.
- **On the test, naive was slightly worse than the other models.** We chose it before the test, so we did not change it afterwards.
- **The forecast works best in steady periods.** When hydropower changes suddenly, the operator also needs backup coal or imports.
"""
)

st.subheader("Limits")
st.markdown(
    """
- The values come from a simulation, so they do not show real plant output.
- The data ends on 31 December 2016. This is not a forecast for today.
"""
)
