import streamlit as st
from risk_engine import run_kyc

st.set_page_config(
    page_title="Agentic KYC Platform",
    layout="wide"
)

st.title(
    "🏦 Agentic KYC Intelligence Platform"
)

if st.button(
    "Run KYC Verification"
):

    results_df = run_kyc()

    st.success(
        "KYC Completed"
    )

    st.dataframe(
        results_df
    )

    st.subheader(
        "Decision Distribution"
    )

    st.bar_chart(
        results_df["decision"]
        .value_counts()
    )