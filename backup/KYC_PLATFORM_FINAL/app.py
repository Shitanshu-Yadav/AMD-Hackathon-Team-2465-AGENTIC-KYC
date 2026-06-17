import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from PIL import Image
import time

from graph import run_graph

st.set_page_config(
    page_title="Digital KYC Verification Portal",
    page_icon="🏦",
    layout="wide"
)

# -----------------------------
# BANK THEME
# -----------------------------

st.markdown("""
<style>

.main{
    background-color:#f4f7fb;
}

[data-testid="stSidebar"]{
    background-color:#003366;
}

[data-testid="stSidebar"] *{
    # color:white;
    color:#a35252;
}

.bank-header{
    background:linear-gradient(
    90deg,
    #003366,
    #0055A4
    );

    color:white;
    padding:25px;
    border-radius:12px;
    text-align:center;
    margin-bottom:20px;
}

.metric-card{
    background:white;
    padding:15px;
    border-radius:10px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# HEADER
# -----------------------------

st.markdown("""
<div class="bank-header">

<h1>🏦 Digital KYC Verification Portal</h1>

<h4>Retail Banking Operations Dashboard</h4>

<p>
LangGraph • Pydantic • Qwen3 • AMD ROCm
</p>

</div>
""", unsafe_allow_html=True)

# -----------------------------
# SIDEBAR
# -----------------------------

st.sidebar.title("🏦 Bank Employee Portal")

st.sidebar.markdown("---")

st.sidebar.write("Customer Verification")
st.sidebar.write("Risk Assessment")
st.sidebar.write("Fraud Detection")
st.sidebar.write("Compliance Monitoring")

st.sidebar.markdown("---")

customer_id = st.sidebar.number_input(
    "Customer ID",
    min_value=1,
    max_value=100,
    value=1
)

verify = st.sidebar.button(
    "🚀 Verify Customer"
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
    
    # ============================
    # AGENT EXECUTION TIMELINE
    # ============================

    # =====================================
    # AGENT EXECUTION PIPELINE
    # =====================================

    st.subheader("🤖 KYC Verification Journey")

    agents = [
        "OCR",
        "KYC",
        "BANK",
        "TXN",
        "RISK",
        "FRAUD",
        "DECISION",
        "SUMMARY"
    ]

    agent_messages = {
        "OCR": "Extracting PAN information...",
        "KYC": "Validating customer submission...",
        "BANK": "Matching with bank records...",
        "TXN": "Analyzing transactions...",
        "RISK": "Running compliance screening...",
        "FRAUD": "Calculating fraud indicators...",
        "DECISION": "Generating decision...",
        "SUMMARY": "Generating explanation..."
    }

    status_placeholder = st.empty()

    progress_placeholder = st.empty()

    progress_bar = st.progress(0)

    for i in range(len(agents)):

        percent = int(
            ((i + 1) / len(agents)) * 100
            )

        status_placeholder.info(
            f"{percent}% | {agent_messages[agents[i]]}"
        )

        flow = ""

        for j, agent in enumerate(agents):

            if j < i:
                flow += f"🟩 {agent}"

            elif j == i:
                flow += f"🟧 {agent}"

            else:
                flow += f"⬜ {agent}"

            if j < len(agents)-1:
                flow += " ➜ "

        progress_placeholder.markdown(flow)

        progress_bar.progress(percent)

        time.sleep(0.2)

    status_placeholder.success(
        "✅ Verification Completed"
    )

    
    


    
    # st.subheader(
    # "👤 Customer Information & Submitted PAN"
    # )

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

    # =====================================
    # CUSTOMER SNAPSHOT
    # =====================================

    


    st.subheader(
        "👤 Customer Information & Submitted PAN"
    )

    left, right = st.columns([2,1])

    with left:

        customer_view = pd.DataFrame({

            "Field":[
                "Name",
                "PAN",
                "DOB",
                "Mobile",
                "Occupation",
                "Annual Income",
                "Account Type"
            ],

            "Value":[
                result["customer"]["name"],
                result["customer"]["pan"],
                result["customer"]["dob"],
                result["customer"]["mobile"],
                result["customer"]["occupation"],
                result["customer"]["annual_income"],
                result["customer"]["account_type"]
            ]
        })

        st.dataframe(
            customer_view,
            use_container_width=True
        )

    with right:

        image = Image.open(
            result["submitted"][
                "pan_image_path"
            ]
        )

        st.image(
            image,
            caption="Customer Submitted PAN Card",
            use_container_width=True
        )

    
    # =====================================
    # COMPLIANCE SCORECARDS
    # =====================================

    st.subheader("📊 Compliance Scorecards")

    col1,col2,col3,col4 = st.columns(4)

    with col1:
        st.metric(
            "Verification Score",
            result["bank_result"]["verification_score"]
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
        "🧠 Compliance Explanation "
    )

    st.info(
        result["explanation"]
    )


    # st.subheader("🤖 AI Compliance Officer Report")

    # st.success(result["explanation"])

    st.download_button(
        "📄 Download Compliance Report",
        result["explanation"],
        file_name=f"KYC_Report_{customer_id}.txt"
    )

# st.markdown("""

# ---

# ## Architecture

# User Query

# ↓


# LangGraph Orchestrator

# ↓

# Pydantic Validation Layer

# ↓

# KYC Agents

# ↓

# Qwen3 via vLLM

# ↓

# Structured Response

# ↓

# Agent Decision / UI Output

# ---
# """)

