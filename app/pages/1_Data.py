import altair as alt
import pandas as pd
import streamlit as st

from data_loader import load_daily

st.set_page_config(page_title="Data", layout="wide")
st.title("Data")
st.write("Total available hydropower from six dams: Kamchay, Kirirom I, Kirirom III, L.R. Chrum, Stung Atay and Stung Tatay.")

daily = load_daily()

columns = st.columns(4)
columns[0].metric("Days with data", f"{daily.notna().sum():,}")
columns[1].metric("Lowest day", f"{daily.min():.0f} MW")
columns[2].metric("Average day", f"{daily.mean():.0f} MW")
columns[3].metric("Highest day", f"{daily.max():.0f} MW")

periods = pd.DataFrame({
    "period": ["Training", "Validation", "Test"],
    "start": pd.to_datetime(["2014-01-01", "2016-01-01", "2016-07-01"]),
    "end": pd.to_datetime(["2016-01-01", "2016-07-01", "2017-01-01"]),
})

shading = alt.Chart(periods).mark_rect().encode(
    x="start:T",
    x2="end:T",
    color=alt.Color("period:N", legend=None, scale=alt.Scale(domain=["Training", "Validation", "Test"], range=["#ffffff", "#f0efec", "#e1e0d9"])),
)
names = alt.Chart(periods).mark_text(align="left", baseline="top", dx=6, fontSize=13, color="#52514e").encode(
    x="start:T", y=alt.value(6), text="period:N"
)

base = alt.Chart(daily.rename_axis("date").reset_index()).encode(
    x=alt.X("date:T", title="Date"),
    y=alt.Y("hydro_mw:Q", title="Available hydropower (MW, daily average)", scale=alt.Scale(domain=[0, 700])),
)
line = base.mark_line(color="#2a78d6", strokeWidth=1.5)
hover = base.mark_circle(size=150, opacity=0).encode(
    tooltip=[alt.Tooltip("date:T", title="Date", format="%d %b %Y"), alt.Tooltip("hydro_mw:Q", title="MW", format=".1f")]
)

st.altair_chart((shading + names + line + hover).properties(height=420), width="stretch")

st.markdown(
    """
- **Training (2014 to 2015):** used to fit the models.
- **Validation (January to June 2016):** used to compare the models and choose one.
- **Test (July to December 2016):** used once, after the choice.
- 29 February 2016 has no data. It stays empty and is not scored.
"""
)
