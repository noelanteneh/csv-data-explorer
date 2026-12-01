import streamlit as st
import pandas as pd 
st.set_page_config(
  page_title="CSV Data Explorer",
  page_icon="📈",
 layout='wide' )

st.title("📈 CSV Data Explorer")
st.write("Upload a CSV file and explore your data")

uploaded_file=st.file_uploader("Choose a CSV file",type=["csv"])
if uploaded_file is not None:
    df=pd.read_csv(uploaded_file)
    st.success("Dataset uploded successfully!")
    # data overview

    st.subheader("Dataset Overview")
    col1,col2,col3,col4=st.columns(4)
    with col1:
        st.metric("Rows",df.shape[0])
    with col2:
        st.metric("Columns",df.shape[1])
    with col3:
        st.metric("Missing Values",df.isnull().sum().sum())
    with col4:
        st.metric("Duplicated Values",df.duplicated().sum().sum())

    # data preview
    with st.expander("Show Dataset"):
            st.dataframe(
            df,
            use_container_width=True
        )

   

   # numerical analysis
    with st.container(border=True):
        st.subheader("Numeric Analysis")
        numeric_columns=df.select_dtypes(include='number').columns.to_list()
        numeric_columns=[col for col in numeric_columns if not col.endswith("id")]
        selected_column=st.selectbox("select a numeric column",numeric_columns)
    
        data =df[selected_column].dropna()
        col1,col2,col3=st.columns(3)
        col1.metric("Mean",round(data.mean(),2))
        col2.metric("Median",round(data.median(),2))
        col3.metric("Mode",data.mode().iloc[0])

        
    # data filtering
    with st.container(border=True):
        st.subheader("Filter Data")
        filter_column=st.selectbox("choose a colum to filter",df.columns,key="filter_column")
        filter_value=st.selectbox("choose a value",df[filter_column].dropna().unique(),key="filter_value")
        filtered_df=df[df[filter_column] == filter_value]
        st.write(f"Filtered rows:{filtered_df.shape[0]}")
        

    st.dataframe(
        filtered_df,
        use_container_width=True
    )


else:
    st.info("Upload a CSV file to get started")

        
                    
                
        
    