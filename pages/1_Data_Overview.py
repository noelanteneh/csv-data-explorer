import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="CSV Data Explorer",
    page_icon="📈",
    layout="wide"
)

st.title("📈 CSV Data Explorer")
st.write("Upload a CSV file and explore your data")

uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"]
)

if uploaded_file is not None:
    st.session_state["df"] = pd.read_csv(uploaded_file)

if "df" in st.session_state:
    df = st.session_state["df"]

    st.success("Dataset uploaded successfully!")

    # Dataset overview
    st.subheader("Dataset Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Rows", df.shape[0])

    with col2:
        st.metric("Columns", df.shape[1])

    with col3:
        st.metric("Missing Values", df.isnull().sum().sum())

    with col4:
        st.metric("Duplicated Values", df.duplicated().sum())

    # Data preview
    with st.expander("Show Dataset"):
        st.dataframe(df, use_container_width=True)

else:
    st.warning("Please upload a CSV file to get started.")