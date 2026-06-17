import pandas as pd


class DataExtractionAgent:

    def run(self, customer_id, kyc_df):

        row = kyc_df[
            kyc_df["customer_id"] == customer_id
        ].iloc[0]

        extracted_data = {

            "name":
                row["submitted_name"],

            "pan":
                row["submitted_pan"],

            "dob":
                row["submitted_dob"]
        }

        return extracted_data

#         PAN OCR Data
#     VS
#  Customer Submitted Data

class KYCValidationAgent:

    def run(
        self,
        extracted,
        submitted
    ):

        reasons = []

        if extracted["name"] != submitted["submitted_name"]:

            reasons.append(
                "Name mismatch"
            )

        if extracted["pan"] != submitted["submitted_pan"]:

            reasons.append(
                "PAN mismatch"
            )

        if extracted["dob"] != submitted["submitted_dob"]:

            reasons.append(
                "DOB mismatch"
            )

        if len(reasons) > 0:

            return {

                "status":
                    "HUMAN_REVIEW",

                "reasons":
                    reasons,

                "name_match":
                    extracted["name"]
                    ==
                    submitted["submitted_name"],

                "pan_match":
                    extracted["pan"]
                    ==
                    submitted["submitted_pan"],

                "dob_match":
                    extracted["dob"]
                    ==
                    submitted["submitted_dob"]
            }

        return {

            "status":
                "PASSED",

            "reasons":
                [],

            "name_match":
                True,

            "pan_match":
                True,

            "dob_match":
                True
        }

# Customer Submitted Data
# VS
# Bank Master Data
class BankVerificationAgent:

    def run(
        self,
        submitted,
        bank_record
    ):

        score = 0

        if submitted["submitted_name"] == bank_record["name"]:

            score += 25

        if submitted["submitted_pan"] == bank_record["pan"]:

            score += 25

        if submitted["submitted_dob"] == bank_record["dob"]:

            score += 25

        if str(submitted["mobile"]) == str(bank_record["mobile"]):

            score += 25

        return {

            "verified":
                score >= 75,

            "verification_score":
                score
        }

# Transaction Analysis Agent

class TransactionAnalysisAgent:

    def run(
        self,
        customer_id,
        txn_df
    ):

        txns = txn_df[
            txn_df["customer_id"]
            ==
            customer_id
        ]

        credit = txns[
            txns["txn_type"]
            ==
            "CREDIT"
        ]["amount"].sum()

        debit = txns[
            txns["txn_type"]
            ==
            "DEBIT"
        ]["amount"].sum()

        max_txn = txns[
            "amount"
        ].max()

        return {

            "total_credit":
                credit,

            "total_debit":
                debit,

            "max_transaction":
                max_txn,

            "high_value_flag":
                max_txn > 80000
        }

# Risk Compliance Agent
class RiskComplianceAgent:

    def run(
        self,
        customer_id,
        risk_df
    ):

        row = risk_df[
            risk_df["customer_id"]
            ==
            customer_id
        ].iloc[0]

        risk_level = "LOW"

        if row["sanctioned"] == "Y":

            risk_level = "HIGH"

        elif row["pep"] == "Y":

            risk_level = "MEDIUM"

        return {

            "pep":
                row["pep"],

            "sanctioned":
                row["sanctioned"],

            "high_risk_country":
                row["high_risk_country"],

            "risk_level":
                risk_level
        }

# Fraud Detection Agent

class FraudDetectionAgent:

    def run(
        self,
        customer_id,
        fraud_df
    ):

        row = fraud_df[
            fraud_df["customer_id"]
            ==
            customer_id
        ].iloc[0]

        fraud_score = 0

        if row["multiple_pan_flag"] == "Y":

            fraud_score += 40

        if row["duplicate_mobile_flag"] == "Y":

            fraud_score += 30

        if row["suspicious_activity_flag"] == "Y":

            fraud_score += 30

        return {

            "fraud_score":
                fraud_score,

            "fraud_risk":
                "HIGH"
                if fraud_score >= 60
                else "LOW",

            "multiple_pan_flag":
                row["multiple_pan_flag"],

            "duplicate_mobile_flag":
                row["duplicate_mobile_flag"],

            "suspicious_activity_flag":
                row["suspicious_activity_flag"]
        }

# Customer Behavior Agent
class CustomerBehaviorAgent:

    def run(
        self,
        txn_result
    ):

        score = 100

        if txn_result["high_value_flag"]:

            score -= 30

        if txn_result["total_debit"] > txn_result["total_credit"]:

            score -= 20

        category = "NORMAL"

        if score < 80:

            category = "WATCH"

        if score < 50:

            category = "RISKY"

        return {

            "behavior_score":
                score,

            "behavior_category":
                category
        }

# Decision Agent

class DecisionAgent:

    def run(
        self,
        kyc_result,
        bank_result,
        risk_result,
        fraud_result
    ):

        if kyc_result["status"] == "HUMAN_REVIEW":

            return {

                "decision":
                    "HUMAN_REVIEW",

                "reason":
                    ",".join(
                        kyc_result["reasons"]
                    )
            }

        if risk_result["sanctioned"] == "Y":

            return {

                "decision":
                    "REJECTED",

                "reason":
                    "Customer in sanction list"
            }

        if fraud_result["fraud_risk"] == "HIGH":

            return {

                "decision":
                    "HUMAN_REVIEW",

                "reason":
                    "High fraud score"
            }

        if not bank_result["verified"]:

            return {

                "decision":
                    "HUMAN_REVIEW",

                "reason":
                    "Bank verification failed"
            }

        return {

            "decision":
                "APPROVED",

            "reason":
                "All checks passed"
        }