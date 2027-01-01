import streamlit as st

from data_loader import load_daily

st.set_page_config(page_title="Data", layout="wide")
st.title("Data")

daily = load_daily()
st.write(f"{daily.notna().sum():,} daily values, {daily.index[0].date()} to {daily.index[-1].date()}")

# To build: time plot with the training, validation and test periods
