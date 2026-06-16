import streamlit as st

st.set_page_config(
    page_title="Agentic KYC Platform",
    layout="wide"
)

st.sidebar.title("Agentic KYC Intelligence")

selected_customer = st.sidebar.selectbox(
    "Select Customer",
    customers_df["customer_id"]
)