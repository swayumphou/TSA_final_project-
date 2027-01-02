import pandas as pd
import streamlit as st

st.set_page_config(page_title="About", layout="wide")
st.title("About this project")
st.write("This is the TSA301 final project of Group 08, DSE Year 3, Royal University of Phnom Penh.")

st.subheader("Purpose")
st.write("We forecast the total available hydropower from six dams in Cambodia for the next 7 days. The forecast can help a grid operator plan coal generation and electricity imports.")

st.subheader("Data")
st.markdown(
    """
- **Source:** [PowNet v1.3](https://zenodo.org/records/4688309), MIT licence.
- **Period:** 1 January 2014 to 31 December 2016.
- **Unit:** MW (daily average). We add the six dams for each hour, then average by day.
- **Important:** the values are simulated from rainfall and reservoir models. They are not metered generation.
"""
)

st.subheader("Method")
st.markdown(
    """
1. Fit the models on 2014 to 2015.
2. Compare them on January to June 2016 and choose the final model.
3. Test once on July to December 2016, after the choice.

**MAE** is the average size of the error. **RMSE** is similar, but large errors count more. Both are in MW, and lower is better.
"""
)

st.subheader("Team")
team = pd.DataFrame(
    [
        ["Nguon Nuongswayumphou (leader)", "Naive baseline"],
        ["Cheat Kimlang", "Data preparation"],
        ["Cheat Kimly", "Data exploration"],
        ["Chen Fouchea", "Validation, model choice and test"],
        ["Pheout Visot", "AR model on daily changes"],
    ],
    columns=["Member", "Role"],
)
st.dataframe(team, hide_index=True, width="stretch")

st.subheader("Reference")
st.markdown(
    "Chowdhury, A.F.M.K., Kern, J., Dang, T.D. and Galelli, S. (2020). PowNet: A Network-Constrained Unit Commitment/Economic Dispatch Model "
    "for Large-Scale Power Systems Analysis. *Journal of Open Research Software*, 8(1), 5. https://doi.org/10.5334/jors.302"
)
st.markdown("The code and notebooks are on [GitHub](https://github.com/swayumphou/TSA_final_project-).")
st.caption("AI assistance: Claude (Anthropic) helped with this project, including writing this page. See the README for details.")
