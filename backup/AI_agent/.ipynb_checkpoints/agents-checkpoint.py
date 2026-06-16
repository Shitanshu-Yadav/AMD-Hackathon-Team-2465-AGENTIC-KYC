# ```python
import pandas as pd

# ==========================================
# AGENT 1
# DATA EXTRACTION AGENT
# ==========================================

class DataExtractionAgent:

    def run(
        self,
        customer_id,
        kyc_df,
        bank_df
    ):

        kyc_row = kyc_df[
            kyc_df["customer_id"] == customer_id
        ].iloc[0]

        bank_row = bank_df[
            bank_df["customer_id"] == customer_id
        ].iloc[0]

        # Simulated OCR extraction
        extracted_data = {
            "name": bank_row["name"],
            "pan": bank_row["pan"],
            "dob": bank_row["dob"]
        }

        return extracted_data


# ==========================================
# AGENT 2
# KYC VALIDATION AGENT
# ==========================================

class KYCValidationAgent:

    def run(
        self,
        extracted,
        submitted
    ):

        name_match = (
            extracted["name"].strip().upper()
            ==
            submitted["submitted_name"].strip().upper()
        )

        pan_match = (
            extracted["pan"].strip().upper()
            ==
            submitted["submitted_pan"].strip().upper()
        )

        dob_match = (
            extracted["dob"]
            ==
            submitted["submitted_dob"]
        )

        status = (
            "PASS"
            if (
                name_match
                and pan_match
                and dob_match
            )
            else "HUMAN_REVIEW"
        )

        reasons = []

        if not name_match:
            reasons.append(
                "Name mismatch"
            )

        if not pan_match:
            reasons.append(
                "PAN mismatch"
            )

        if not dob_match:
            reasons.append(
                "DOB mismatch"
            )

        return {
            "status": status,
            "name_match": name_match,
            "pan_match": pan_match,
            "dob_match": dob_match,
            "reasons": reasons
        }


# ==========================================
# AGENT 3
# BANK VERIFICATION AGENT
# ==========================================

class BankVerificationAgent:

    def run(
        self,
        submitted,
        bank
    ):

        score = 0

        if (
            submitted["submitted_name"]
            ==
            bank["name"]
        ):
            score += 33

        if (
            submitted["submitted_pan"]
            ==
            bank["pan"]
        ):
            score += 34

        if (
            submitted["submitted_dob"]
            ==
            bank["dob"]
        ):
            score += 33

        return {
            "verification_score": score,
            "verified": score >= 90
        }


# ==========================================
# AGENT 4
# TRANSACTION ANALYSIS AGENT
# ==========================================

class TransactionAnalysisAgent:

    def run(
        self,
        customer_id,
        txn_df
    ):

        customer_txns = txn_df[
            txn_df["customer_id"]
            ==
            customer_id
        ]

        total_credit = customer_txns[
            customer_txns["txn_type"]
            ==
            "CREDIT"
        ]["amount"].sum()

        total_debit = customer_txns[
            customer_txns["txn_type"]
            ==
            "DEBIT"
        ]["amount"].sum()

        max_txn = customer_txns[
            "amount"
        ].max()

        high_value_flag = (
            max_txn > 100000
        )

        return {
            "total_credit": total_credit,
            "total_debit": total_debit,
            "max_transaction": max_txn,
            "high_value_flag": high_value_flag
        }


# ==========================================
# AGENT 5
# RISK AGENT
# ==========================================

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

        pep = row["pep"]
        sanctioned = row["sanctioned"]
        high_risk_country = row["high_risk_country"]

        if sanctioned == "Y":

            level = "HIGH"

        elif pep == "Y":

            level = "MEDIUM"

        elif high_risk_country == "Y":

            level = "MEDIUM"

        else:

            level = "LOW"

        return {
            "pep": pep,
            "sanctioned": sanctioned,
            "high_risk_country": high_risk_country,
            "risk_level": level
        }


# ==========================================
# AGENT 6
# DECISION AGENT
# ==========================================

class DecisionAgent:

    def run(
        self,
        kyc_result,
        bank_result,
        risk_result
    ):

        if risk_result["sanctioned"] == "Y":

            return {
                "decision": "REJECTED",
                "reason":
                "Customer present in sanctions list"
            }

        if kyc_result["status"] == "HUMAN_REVIEW":

            return {
                "decision": "HUMAN_REVIEW",
                "reason":
                ", ".join(
                    kyc_result["reasons"]
                )
            }

        if not bank_result["verified"]:

            return {
                "decision": "HUMAN_REVIEW",
                "reason":
                "Bank verification failed"
            }

        if risk_result["risk_level"] == "HIGH":

            return {
                "decision": "HUMAN_REVIEW",
                "reason":
                "High risk customer"
            }

        return {
            "decision": "APPROVED",
            "reason":
            "All checks passed"
        }


class CustomerBehaviorAgent:

    def run(self, txn_result):

        score = 100

        if txn_result["high_value_flag"]:
            score -= 30

        if txn_result["total_debit"] > txn_result["total_credit"]:
            score -= 10

        if score >= 80:
            category = "NORMAL"

        elif score >= 50:
            category = "WATCH"

        else:
            category = "RISKY"

        return {
            "behavior_score": score,
            "behavior_category": category
        }
# ```
