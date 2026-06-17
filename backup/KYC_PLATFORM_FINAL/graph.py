from typing import TypedDict

import pandas as pd

from agents import *
from llm import generate_explanation

class GraphState(TypedDict):

    customer_id: int

    extracted: dict

    kyc_result: dict

    bank_result: dict

    txn_result: dict

    risk_result: dict

    fraud_result: dict

    behavior_result: dict

    decision: dict

    explanation: str

kyc_df = pd.read_csv(
    "data/customer_kyc_submission.csv"
)

bank_df = pd.read_csv(
    "data/bank_customer_master.csv"
)

txn_df = pd.read_csv(
    "data/transactions.csv"
)

risk_df = pd.read_csv(
    "data/risk_master.csv"
)

fraud_df = pd.read_csv(
    "data/fraud_signals.csv"
)

extraction_agent = DataExtractionAgent()

validation_agent = KYCValidationAgent()

bank_agent = BankVerificationAgent()

txn_agent = TransactionAnalysisAgent()

risk_agent = RiskComplianceAgent()

fraud_agent = FraudDetectionAgent()

behavior_agent = CustomerBehaviorAgent()

decision_agent = DecisionAgent()

def run_graph(customer_id):

    submitted = kyc_df[
        kyc_df["customer_id"]
        == customer_id
    ].iloc[0]

    bank_record = bank_df[
        bank_df["customer_id"]
        == customer_id
    ].iloc[0]

    extracted = extraction_agent.run(
        customer_id,
        kyc_df
    )

    kyc_result = validation_agent.run(
        extracted,
        submitted
    )

    bank_result = bank_agent.run(
        submitted,
        bank_record
    )

    txn_result = txn_agent.run(
        customer_id,
        txn_df
    )

    risk_result = risk_agent.run(
        customer_id,
        risk_df
    )

    fraud_result = fraud_agent.run(
        customer_id,
        fraud_df
    )

    behavior_result = behavior_agent.run(
        txn_result
    )

    decision = decision_agent.run(
        kyc_result,
        bank_result,
        risk_result,
        fraud_result
    )

    explanation = generate_explanation(
        customer_name=bank_record["name"],
        decision=decision["decision"],
        verification_score=bank_result["verification_score"],
        risk_level=risk_result["risk_level"],
        fraud_score=fraud_result["fraud_score"],
        pep=risk_result["pep"],
        sanctioned=risk_result["sanctioned"],
        total_credit=txn_result["total_credit"],
        total_debit=txn_result["total_debit"],
        behavior_score=behavior_result["behavior_score"],
        
    )

    return {

        "customer":
            bank_record,

        "submitted":
            submitted,

        "extracted":
            extracted,

        "kyc_result":
            kyc_result,

        "bank_result":
            bank_result,

        "txn_result":
            txn_result,

        "risk_result":
            risk_result,

        "fraud_result":
            fraud_result,

        "behavior_result":
            behavior_result,

        "decision":
            decision,

        "explanation":
            explanation
    }

