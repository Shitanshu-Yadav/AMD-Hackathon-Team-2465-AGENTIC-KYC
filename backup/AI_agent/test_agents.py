import pandas as pd

from agents import *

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

customer_id = 1

submitted = kyc_df[
    kyc_df["customer_id"] == customer_id
].iloc[0]

bank = bank_df[
    bank_df["customer_id"] == customer_id
].iloc[0]

extraction_agent = DataExtractionAgent()

validation_agent = KYCValidationAgent()

bank_agent = BankVerificationAgent()

txn_agent = TransactionAnalysisAgent()

risk_agent = RiskComplianceAgent()

decision_agent = DecisionAgent()

extracted = extraction_agent.run(
    customer_id,
    kyc_df,
    bank_df
)

kyc_result = validation_agent.run(
    extracted,
    submitted
)

bank_result = bank_agent.run(
    submitted,
    bank
)

txn_result = txn_agent.run(
    customer_id,
    txn_df
)

risk_result = risk_agent.run(
    customer_id,
    risk_df
)

decision = decision_agent.run(
    kyc_result,
    bank_result,
    risk_result
)

print(extracted)
print(kyc_result)
print(bank_result)
print(txn_result)
print(risk_result)
print(decision)