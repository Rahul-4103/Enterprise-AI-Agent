import streamlit as st
import requests

from src.llm_client import generate_response
from src.database import save_sales_data, get_sales_data
from src.data_analysis import (
    load_data,
    get_summary,
    revenue_by_region
)

st.set_page_config(
    page_title="EADIA",
    layout="wide"
)

st.title("Enterprise AI Data Intelligence Agent")
st.caption("Local AI-powered business Analytics")

data_source= st.sidebar.radio(
    "select Data Source",
    ["Upload CSV","Stored Database"]
)
uploaded_File=None
st.sidebar.write("Selected Source:", data_source)
if data_source == "Upload CSV":
    st.sidebar.write("Condition executed")
    uploaded_File=st.sidebar.file_uploader(
        "Upload Sales Dataset",
        type=["csv"]
    )


provider = st.sidebar.selectbox(
    "Select AI Provider",
    ["ollama","gemini"]
)
if provider == "gemini":
    st.sidebar.warning(
        "Data is processed through Google's Cloud API."
    )

df=None
source_name=None

try:
    if data_source == "Upload CSV":
        if uploaded_File is not None:
            df = load_data(uploaded_File)
            source_name = uploaded_File.name

        if st.sidebar.button("Save to Database"):
            save_sales_data(df)
            st.sidebar.success("Database saved successfully.")
    elif data_source == "Stored Database":
        df = get_sales_data()
        source_name = "enterprise.db - sales table"
except Exception as error:
    st.error(f"unable to process dataset: {error}")
    st.stop()

if df is not None and not df.empty:
    summary = get_summary(df)
    col1, col2, col3 = st.columns(3)
    col1.metric(
        "Total Revenue",
        f"${summary['total_revenue']:,.2f}"
    )
    col2.metric(
        "Total Orders",
        summary["total_orders"]
    )
    col3.metric(
        "Region",
        summary["total_regions"]
    )

    st.subheader("Dataset Preview")

    st.dataframe(df.head(20))
    region_data = revenue_by_region(df)
    st.subheader("Revenue by Region")
    st.bar_chart(region_data)

    st.divider()

    st.subheader("AI Business Analyst")

    question = st.text_input(
        "Ask a queestion about the business summary"
    )

    if st.button("Generate Insights") and question.strip():
        prompt=f"""
        You are a business data analyst.

        Business summary:
        {summary}

        Revenue by region:
        {region_data.to_dict()}

        User question:
        {question}

        Answer using only the supplied business data.
        If the information is unavailable, say so.
        Do not invent figures.
        """

        with st.spinner("Analyzing business data...."):
            try:
                answer = generate_response(prompt, provider)
                st.success(answer)
                st.caption(
                    f"Source: {uploaded_File.name}"
                )
            except requests.exceptions.RequestException as error:
                st.error(f"AI service Unavavailable: {error}")
            except Exception:
                st.error(
                    "AI generation failed. Check your provider setting."
                )

    else:
        st.info("Upload a sales csv file to get started.")