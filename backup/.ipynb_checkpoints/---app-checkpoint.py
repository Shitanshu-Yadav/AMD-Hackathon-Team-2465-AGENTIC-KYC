import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from PIL import Image
import time

from graph import run_graph

st.set_page_config(
    page_title="Agentic KYC Platform",
    page_icon="🏦",
    layout="wide"
)
st.markdown("""
# 🏦 Agentic KYC Verification Platform

### LangGraph + Pydantic + Qwen3 + vLLM + AMD ROCm

---
""")
st.sidebar.title("Bank Operations")

customer_id = st.sidebar.number_input(
    "Customer ID",
    min_value=1,
    max_value=100,
    value=1
)

verify = st.sidebar.button(
    "🚀 Start Verification"
)
if verify:

    status_box = st.empty()

    status_box.info(
        "Starting LangGraph Workflow..."
    )

    time.sleep(1)

    result = run_graph(customer_id)

    # st.subheader(
    #     "🤖 Agent Execution Timeline"
    # )

    # agents = [

    #     "OCR Extraction Agent",

    #     "KYC Validation Agent",

    #     "Bank Verification Agent",

    #     "Transaction Analysis Agent",

    #     "Risk Compliance Agent",

    #     "Fraud Detection Agent",

    #     "Decision Agent",

    #     "Qwen3 Explanation Agent"
    # ]

    # for agent in agents:

    #     st.success(
    #         f"✓ {agent} Completed"
    #     )

    #     time.sleep(0.2)
    st.subheader("🤖 Agent Execution Timeline")

             agents = [
                        "OCR",
                        "KYC",
                        "BANK",
                        "TXN",
                        "RISK",
                        "FRAUD",
                        "DECISION",
                        "QWEN3"
            ]

    pipeline_placeholder = st.empty()
    running_status = st.empty()

    for i in range(len(agents)):

        running_status.info(
        f"Running {agents[i]} Agent..."
        )

    html = """
    <div style="
        display:flex;
        justify-content:center;
        align-items:center;
        flex-wrap:nowrap;
        gap:8px;
        margin-top:10px;
        margin-bottom:10px;
        overflow-x:auto;
    ">
    """

    for j, agent in enumerate(agents):

        if j < i:
            color = "#00C853"      # completed
        elif j == i:
            color = "#FF9800"      # running
        else:
            color = "#555555"      # pending

        html += f"""
        <div style="
            background:{color};
            color:white;
            padding:10px 18px;
            border-radius:20px;
            font-weight:bold;
            min-width:90px;
            text-align:center;
            font-size:14px;">
            {agent}
        </div>
        """

        if j < len(agents) - 1:
            html += """
            <div style="
                color:white;
                font-size:22px;
                font-weight:bold;">
                →
            </div>
            """

    html += "</div>"

    pipeline_placeholder.markdown(
        html,
        unsafe_allow_html=True
    )

    time.sleep(0.6)

running_status.success(
    "✅ All Agents Completed Successfully"
)
    


    
    st.subheader(
        "📊 Verification Summary"
    )

    col1,col2,col3,col4 = st.columns(4)

    with col1:

        st.metric(
            "Decision",
            result["decision"]["decision"]
        )

    with col2:

        st.metric(
            "Risk Level",
            result["risk_result"]["risk_level"]
        )

    with col3:

        st.metric(
            "Fraud Score",
            result["fraud_result"]["fraud_score"]
        )

    with col4:

        st.metric(
            "Behavior Score",
            result["behavior_result"]["behavior_score"]
        )

    st.subheader(
        "👤 Customer Profile"
    )

    left,right = st.columns(2)

    with left:

        st.dataframe(
            pd.DataFrame(
                [result["customer"]]
            )
        )

    with right:

        image = Image.open(
            result["submitted"][
                "pan_image_path"
            ]
        )

        st.image(
            image,
            caption="Submitted PAN"
        )

    st.subheader(
        "✅ Verification Checks"
    )

    c1,c2,c3 = st.columns(3)

    c1.metric(
        "Name Match",
        "YES"
        if result["kyc_result"]["name_match"]
        else "NO"
    )

    c2.metric(
        "PAN Match",
        "YES"
        if result["kyc_result"]["pan_match"]
        else "NO"
    )

    c3.metric(
        "DOB Match",
        "YES"
        if result["kyc_result"]["dob_match"]
        else "NO"
    )

    st.subheader(
        "💳 Transaction Analytics"
    )

    transaction_chart = pd.DataFrame({

        "Type":[
            "Credit",
            "Debit"
        ],

        "Amount":[

            result["txn_result"][
                "total_credit"
            ],

            result["txn_result"][
                "total_debit"
            ]
        ]
    })

    fig = px.bar(
        transaction_chart,
        x="Type",
        y="Amount",
        title="Credit vs Debit"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader(
        "🛡 Fraud Risk Gauge"
    )

    fraud_score = result[
        "fraud_result"
    ]["fraud_score"]

    gauge = go.Figure(

        go.Indicator(

            mode="gauge+number",

            value=fraud_score,

            title={
                "text":
                "Fraud Score"
            },

            gauge={
                "axis":{
                    "range":[0,100]
                }
            }
        )
    )

    st.plotly_chart(
        gauge,
        use_container_width=True
    )
    if result["decision"]["decision"] == "HUMAN_REVIEW":

        st.error(
            "⚠ Human Review Required"
        )

        st.write(
            result["decision"]["reason"]
        )

        review = st.radio(

            "Reviewer Decision",

            [
                "Approve",
                "Reject"
            ]
        )

        remarks = st.text_area(
            "Reviewer Remarks"
        )

        if st.button(
            "Submit Review"
        ):

            st.success(
                f"Final Decision : {review}"
            )

    st.subheader(
        "🏁 Final Decision"
    )

    decision = result[
        "decision"
    ]["decision"]

    if decision == "APPROVED":

        st.success(
            decision
        )

    elif decision == "REJECTED":

        st.error(
            decision
        )

    else:

        st.warning(
            decision
        )
    st.subheader(
        "🧠 Qwen3 Compliance Explanation"
    )

    st.info(
        result["explanation"]
    )

st.markdown("""

---

## Architecture

User Query

↓


LangGraph Orchestrator

↓

Pydantic Validation Layer

↓

KYC Agents

↓

Qwen3 via vLLM

↓

Structured Response

↓

Agent Decision / UI Output

---
""")

