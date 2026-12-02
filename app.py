import streamlit as st

st.set_page_config(
    page_title="CSV Data Explorer",
    page_icon="📈",
    layout="wide"
)

data_overview = st.Page(
    "pages/1_Data_Overview.py",
    title="Data Overview",
    icon="📊"
)

numeric_analysis = st.Page(
    "pages/2_Numeric_Analysis.py",
    title="Numeric Analysis",
    icon="📈"
)

graphs = st.Page(
    "pages/3_Graphs.py",
    title="Graphs",
    icon="📉"
)

navigation = st.navigation([
    data_overview,
    numeric_analysis,
    graphs
])

navigation.run()