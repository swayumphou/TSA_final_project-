import altair as alt
import streamlit as st

from data_loader import load_daily, load_forecasts

st.set_page_config(page_title="Forecast", layout="wide")
st.title("7-day forecast")
st.write("The data ends on 31 December 2016, so the forecast is for 1 to 7 January 2017.")

forecasts = load_forecasts()
last = forecasts.iloc[-1]

columns = st.columns(3)
columns[0].metric("Forecast for each day", f"{last['forecast_mw']:.1f} MW")
columns[1].metric("Low value on day 7", f"{last['low_mw']:.1f} MW")
columns[2].metric("High value on day 7", f"{last['high_mw']:.1f} MW")

recent = load_daily()["2016-12-01":].rename("mw").rename_axis("date").reset_index().assign(line="Actual")
future = forecasts[["date", "forecast_mw"]].rename(columns={"forecast_mw": "mw"}).assign(line="Forecast")

colors = alt.Scale(domain=["Actual", "Forecast"], range=["#2a78d6", "#eb6834"])
y_axis = alt.Y("mw:Q", title="Available hydropower (MW, daily average)", scale=alt.Scale(domain=[0, 350]))

band = alt.Chart(forecasts).mark_area(color="#eb6834", opacity=0.2).encode(x="date:T", y="low_mw:Q", y2="high_mw:Q")
tooltip = [alt.Tooltip("date:T", title="Date", format="%d %b %Y"), alt.Tooltip("line:N", title="Line"), alt.Tooltip("mw:Q", title="MW", format=".1f")]
actual_line = alt.Chart(recent).mark_line(strokeWidth=2, point=alt.OverlayMarkDef(size=40)).encode(
    x=alt.X("date:T", title="Date", axis=alt.Axis(format="%d %b", tickCount=6)), y=y_axis, color=alt.Color("line:N", title=None, scale=colors, legend=alt.Legend(orient="top")), tooltip=tooltip
)
forecast_line = alt.Chart(future).mark_line(strokeWidth=2, point=alt.OverlayMarkDef(size=70)).encode(
    x="date:T", y=y_axis, color=alt.Color("line:N", title=None, scale=colors), tooltip=tooltip
)
st.altair_chart((band + actual_line + forecast_line).properties(height=400), width="stretch")
st.caption("The light area is the range. It holds the middle 80% of past errors in December and January. It is not a guarantee.")

table = forecasts[["date", "forecast_mw", "low_mw", "high_mw"]].copy()
table["date"] = table["date"].dt.strftime("%d %b %Y")
table.columns = ["Date", "Forecast (MW)", "Low (MW)", "High (MW)"]
st.dataframe(table.style.format(precision=1), hide_index=True, width="stretch")

st.markdown(
    """
**How to use it:** plan coal and imports with the forecast value, and keep backup for the low value. Make a new forecast every day.

**Limits:** there is no data for January 2017, so we cannot check this forecast. In the wet season, the range must be much wider.
"""
)
