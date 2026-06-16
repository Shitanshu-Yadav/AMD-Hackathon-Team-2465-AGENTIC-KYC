import streamlit as st
import pandas as pd
import time
from PIL import Image
import plotly.express as px

from agents import *

st.set_page_config(
    page_title="Agentic KYC Verification",
    layout="wide"
)

# ===============================
# LOAD DATA
# ===============================

kyc_df = pd.read_csv("data/customer_kyc_submission.csv")
bank_df = pd.read_csv("data/bank_customer_master.csv")
txn_df = pd.read_csv("data/transactions.csv")
risk_df = pd.read_csv("data/risk_master.csv")

# ===============================
# TITLE
# ===============================

st.title("🏦 Agentic KYC Verification Platform")
st.markdown("Bank Employee Dashboard")

# ===============================
# SIDEBAR
# ===============================

st.sidebar.header("Customer Search")

customer_id = st.sidebar.number_input(
    "Customer ID",
    min_value=1,
    max_value=100,
    value=1
)

verify = st.sidebar.button("Start Verification")

# ===============================
# MAIN
# ===============================

if verify:

# =====================================
# ENTERPRISE AGENT PIPELINE
# =====================================

st.subheader("🤖 Agent Execution Pipeline")

current_agent = st.empty()
pipeline_placeholder = st.empty()

agents = [
    "OCR",
    "KYC",
    "BANK",
    "TXN",
    "RISK",
    "BEHAVIOR",
    "FRAUD",
    "DECISION"
]

def update_pipeline(step):

    html = """
    <div style="
        display:flex;
        align-items:center;
        justify-content:center;
        gap:8px;
        margin-bottom:20px;
        flex-wrap:wrap;
    ">
    """

    for i, agent in enumerate(agents):

        if i < step:
            color = "#00C853"      # completed green
        elif i == step:
            color = "#FF9800"      # running orange
        else:
            color = "#2E2E2E"      # pending grey

        html += f"""
        <div style="
            background:{color};
            color:white;
            padding:12px 18px;
            border-radius:12px;
            font-weight:bold;
            min-width:110px;
            text-align:center;
            box-shadow:0px 2px 5px rgba(0,0,0,0.3);
        ">
            {agent}
        </div>
        """

        if i < len(agents)-1:
            html += """
            <div style="
                color:#00BFFF;
                font-size:28px;
                font-weight:bold;
            ">
                ➜
            </div>
            """

    html += "</div>"

    pipeline_placeholder.markdown(
        html,
        unsafe_allow_html=True
    )

# =====================================
# AGENT 1
# =====================================

update_pipeline(0)
current_agent.info("🔍 Running OCR Extraction Agent")

time.sleep(0.7)

extraction_agent = DataExtractionAgent()
extracted = extraction_agent.run(
    customer_id,
    kyc_df,
    bank_df
)

# =====================================
# AGENT 2
# =====================================

update_pipeline(1)
current_agent.info("📄 Running KYC Validation Agent")

time.sleep(0.7)

validation_agent = KYCValidationAgent()
kyc_result = validation_agent.run(
    extracted,
    submitted
)

# =====================================
# AGENT 3
# =====================================

update_pipeline(2)
current_agent.info("🏦 Running Bank Verification Agent")

time.sleep(0.7)

bank_agent = BankVerificationAgent()
bank_result = bank_agent.run(
    submitted,
    customer
)

# =====================================
# AGENT 4
# =====================================

update_pipeline(3)
current_agent.info("💳 Running Transaction Analysis Agent")

time.sleep(0.7)

txn_agent = TransactionAnalysisAgent()
txn_result = txn_agent.run(
    customer_id,
    txn_df
)

# =====================================
# AGENT 5
# =====================================

update_pipeline(4)
current_agent.info("⚠ Running Risk Compliance Agent")

time.sleep(0.7)

risk_agent = RiskComplianceAgent()
risk_result = risk_agent.run(
    customer_id,
    risk_df
)

# =====================================
# AGENT 6
# =====================================

update_pipeline(5)
current_agent.info("📈 Running Behavior Analysis Agent")

time.sleep(0.7)

behavior_agent = CustomerBehaviorAgent()
behavior = behavior_agent.run(
    txn_result
)

# =====================================
# AGENT 7
# =====================================

update_pipeline(6)
current_agent.info("🛡 Running Fraud Detection Agent")

time.sleep(0.7)

fraud_score = int(
    (
        txn_result["total_credit"]
        +
        txn_result["total_debit"]
    ) % 100
)

if fraud_score > 70:
    fraud_risk = "HIGH"
elif fraud_score > 40:
    fraud_risk = "MEDIUM"
else:
    fraud_risk = "LOW"

fraud_result = {

    "fraud_score": fraud_score,

    "fraud_risk": fraud_risk
}

# =====================================
# AGENT 8
# =====================================

update_pipeline(7)
current_agent.info("🧠 Running Decision Agent")

time.sleep(0.7)

decision_agent = DecisionAgent()

decision = decision_agent.run(
    kyc_result,
    bank_result,
    risk_result,
    fraud_result
)

# =====================================
# COMPLETED
# =====================================

final_html = """
<div style="
display:flex;
justify-content:center;
gap:8px;
flex-wrap:wrap;
">
"""

for agent in agents:

    final_html += f"""
    <div style="
        background:#00C853;
        color:white;
        padding:12px 18px;
        border-radius:12px;
        font-weight:bold;
        min-width:110px;
        text-align:center;
        box-shadow:0px 2px 5px rgba(0,0,0,0.3);
    ">
        {agent}
    </div>
    """

final_html += "</div>"

pipeline_placeholder.markdown(
    final_html,
    unsafe_allow_html=True
)

current_agent.success(
    "✅ All Agents Completed Successfully"
)

    # ===========================
    # CUSTOMER PROFILE
    # ===========================

    st.header("Customer Profile")

    col1, col2 = st.columns(2)

    with col1:
        st.write(customer)

    with col2:
        try:
            img = Image.open(submitted["pan_image_path"])
            st.image(img, caption="PAN Card")
        except:
            st.warning("PAN image not found")

    # ===========================
    # RESULTS
    # ===========================

    st.header("Verification Results")

    st.json(kyc_result)
    st.json(bank_result)
    st.json(risk_result)
    st.json(behavior)

    # ===========================
    # CHARTS
    # ===========================

    chart_df = pd.DataFrame({
        "Type": ["Credit", "Debit"],
        "Amount": [
            txn_result["total_credit"],
            txn_result["total_debit"]
        ]
    })

    fig = px.bar(chart_df, x="Type", y="Amount", title="Transaction Summary")
    st.plotly_chart(fig, use_container_width=True)

    risk_chart = pd.DataFrame({
        "Risk": ["PEP", "Sanction", "Country"],
        "Value": [
            1 if risk_result["pep"] == "Y" else 0,
            1 if risk_result["sanctioned"] == "Y" else 0,
            1 if risk_result["high_risk_country"] == "Y" else 0
        ]
    })

    pie = px.pie(risk_chart, names="Risk", values="Value", title="Risk Indicators")
    st.plotly_chart(pie, use_container_width=True)

    # ===========================
    # METRICS
    # ===========================

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Risk Level", risk_result["risk_level"])

    with col2:
        st.metric("Fraud Score", fraud_result["fraud_score"])

    with col3:
        st.metric("Behavior Score", behavior["behavior_score"])

    # ===========================
    # TRANSACTIONS
    # ===========================

    st.subheader("Customer Transactions")

    customer_txn = txn_df[txn_df["customer_id"] == customer_id]
    st.dataframe(customer_txn, use_container_width=True)

    # ===========================
    # FINAL DECISION
    # ===========================

    st.header("Final Decision")

    if decision["decision"] == "APPROVED":
        st.success(decision["decision"])
    elif decision["decision"] == "REJECTED":
        st.error(decision["decision"])
    else:
        st.warning(decision["decision"])

    st.write(decision["reason"])

    # ===========================
    # HUMAN REVIEW
    # ===========================

    if decision["decision"] == "HUMAN_REVIEW":

        st.warning("Manual Verification Required")

        reviewer = st.selectbox(
            "Reviewer Decision",
            ["Approve", "Reject"]
        )

        remarks = st.text_area("Reviewer Remarks")

        if st.button("Submit Review"):
            st.success(f"Final Decision : {reviewer}")

    # ===========================
    # AI SUMMARY
    # ===========================

    st.header("AI Compliance Summary")

    summary = f"""
Customer ID {customer_id} was verified.

Name Match: {kyc_result['name_match']}
PAN Match: {kyc_result['pan_match']}
DOB Match: {kyc_result['dob_match']}

Risk Level: {risk_result['risk_level']}
Fraud Risk: {fraud_result['fraud_risk']}
Behavior Category: {behavior['behavior_category']}

Final Decision: {decision['decision']}
"""

    st.text_area("Generated Explanation", summary, height=250)


