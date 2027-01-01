import streamlit as st

from data_loader import load_model_comparison, load_test_predictions

st.set_page_config(page_title="Model comparison", layout="wide")
st.title("Model comparison")

comparison = load_model_comparison()
predictions = load_test_predictions()
st.write(f"{len(comparison)} models, {len(predictions):,} test predictions")

# To build: MAE and RMSE table, actual and forecast plot, error by days ahead
