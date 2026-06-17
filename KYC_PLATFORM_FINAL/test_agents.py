import pandas as pd

from agents import *

customer_id = 1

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

submitted = kyc_df[
    kyc_df["customer_id"]
    == customer_id
].iloc[0]

bank_record = bank_df[
    bank_df["customer_id"]
    == customer_id
].iloc[0]

extraction = DataExtractionAgent()

validation = KYCValidationAgent()

bank_agent = BankVerificationAgent()

txn_agent = TransactionAnalysisAgent()

risk_agent = RiskComplianceAgent()

fraud_agent = FraudDetectionAgent()

behavior_agent = CustomerBehaviorAgent()

decision_agent = DecisionAgent()

ocr = extraction.run(
    customer_id,
    kyc_df
)

kyc_result = validation.run(
    ocr,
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

behavior = behavior_agent.run(
    txn_result
)

decision = decision_agent.run(
    kyc_result,
    bank_result,
    risk_result,
    fraud_result
)

print(decision)