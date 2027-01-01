import altair as alt
import streamlit as st

from data_loader import load_model_comparison, load_test_predictions

st.set_page_config(page_title="Model comparison", layout="wide")
st.title("Model comparison")

st.subheader("Errors of each model (MW)")
comparison = load_model_comparison()
table = comparison[["validation_mae_mw", "test_mae_mw", "validation_rmse_mw", "test_rmse_mw"]]
table.columns = ["Validation MAE", "Test MAE", "Validation RMSE", "Test RMSE"]
st.dataframe(table.style.format("{:.2f}"), width="stretch")
st.caption("Lower is better. The final model is naive. It was chosen from the validation errors, before the test.")

st.subheader("Look at the test period")
predictions = load_test_predictions()

left, right = st.columns(2)
model = left.selectbox("Model", comparison.index)
step = right.slider("Days ahead", 1, 7, 7)

chosen = predictions[(predictions["model"] == model) & (predictions["step"] == step)]
error = chosen["actual_mw"] - chosen["forecast_mw"]

columns = st.columns(2)
columns[0].metric("Average error (MAE)", f"{error.abs().mean():.1f} MW")
columns[1].metric("Errors over 100 MW", f"{100 * (error.abs() > 100).mean():.0f}% of days")

lines = chosen.rename(columns={"actual_mw": "Actual", "forecast_mw": "Forecast"}).melt(
    id_vars="target", value_vars=["Actual", "Forecast"], var_name="line", value_name="mw"
)
base = alt.Chart(lines).encode(
    x=alt.X("target:T", title="Date", axis=alt.Axis(format="%b %Y", tickCount="month")),
    y=alt.Y("mw:Q", title="Available hydropower (MW, daily average)", scale=alt.Scale(domain=[0, 700])),
    color=alt.Color("line:N", title=None, scale=alt.Scale(domain=["Actual", "Forecast"], range=["#2a78d6", "#eb6834"]), legend=alt.Legend(orient="top", symbolType="stroke", symbolSize=400)),
)
plot = base.mark_line(strokeWidth=2).encode(
    strokeDash=alt.StrokeDash("line:N", title=None, scale=alt.Scale(domain=["Actual", "Forecast"], range=[[1, 0], [6, 4]]))
)
hover = base.mark_circle(size=150, opacity=0).encode(
    tooltip=[alt.Tooltip("target:T", title="Date", format="%d %b %Y"), alt.Tooltip("line:N", title="Line"), alt.Tooltip("mw:Q", title="MW", format=".1f")]
)
st.altair_chart((plot + hover).properties(height=400), width="stretch")
day_word = "day" if step == 1 else "days"
st.caption(f"Each forecast value was made {step} {day_word} before the date shown.")
