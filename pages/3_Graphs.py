import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 Graphs")

if "df" in st.session_state:
    df = st.session_state["df"]

    # Graphs
    with st.container(border=True):
        st.subheader("Graphs")

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns.to_list()

        graph_column = st.selectbox(
            "Select a column",
            numeric_columns,
            key="graph_column"
        )

        graph_type = st.selectbox(
            "Select a graph type",
            ["Histogram", "Box plot"]
        )

        if graph_type == "Histogram":
            bins = st.slider(
                "Number of bins",
                min_value=5,
                max_value=100,
                value=20
            )

            fig = px.histogram(
                df,
                x=graph_column,
                nbins=bins,
                title=f"Distribution of {graph_column}"
            )

        else:
            fig = px.box(
                df,
                y=graph_column,
                title=f"Box plot of {graph_column}"
            )

        st.plotly_chart(fig, use_container_width=True)

else:
    st.warning("Please upload a CSV file on the Data Overview page first.")