import streamlit as st

from data_loader import load_forecasts

st.set_page_config(page_title="Forecast", layout="wide")
st.title("7-day forecast")

forecasts = load_forecasts()
if forecasts is None:
    st.info("The final forecast is not ready yet. Notebook 06 will create results/forecasts.csv.")
    st.stop()

# To build: forecast table and plot for 1 to 7 January 2017
