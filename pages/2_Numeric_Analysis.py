import streamlit as st
import pandas as pd

st.title("📈 Numeric Analysis")

if "df" in st.session_state:
    df = st.session_state["df"]

    # Numeric Analysis
    with st.container(border=True):
        st.subheader("Numeric Analysis")

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns.to_list()

        numeric_columns = [
            col for col in numeric_columns
            if not col.lower().endswith("id")
        ]

        selected_column = st.selectbox(
            "Select a numeric column",
            numeric_columns
        )

        data = df[selected_column].dropna()

        col1, col2, col3 = st.columns(3)

        col1.metric("Mean", round(data.mean(), 2))
        col2.metric("Median", round(data.median(), 2))
        col3.metric("Mode", data.mode().iloc[0])

    # Data Filtering
    with st.container(border=True):
        st.subheader("Filter Data")

        filter_column = st.selectbox(
            "Choose a column to filter",
            df.columns,
            key="filter_column"
        )

        filter_value = st.selectbox(
            "Choose a value",
            df[filter_column].dropna().unique(),
            key="filter_value"
        )

        filtered_df = df[df[filter_column] == filter_value]

        st.write(f"Filtered rows: {filtered_df.shape[0]}")

        st.dataframe(
            filtered_df,
            use_container_width=True
        )

        csv = filtered_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Filtered Data",
            data=csv,
            file_name="filtered_data.csv",
            mime="text/csv"
        )

else:
    st.warning("Please upload a CSV file on the Data Overview page first.")