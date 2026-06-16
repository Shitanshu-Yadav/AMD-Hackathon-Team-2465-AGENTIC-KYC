from rapidfuzz import fuzz


class DocumentExtractionAgent:

    def run(self,row):

        return {

            "name":row["submitted_name"],
            "pan":row["submitted_pan"],
            "aadhaar":row["submitted_aadhaar"],
            "address":row["submitted_address"]

        }


class CustomerResolutionAgent:

    def run(self,extracted,customer):

        name_score = fuzz.ratio(
            extracted["name"],
            customer["name"]
        )

        pan_score = 100 if (
            extracted["pan"]
            == customer["pan"]
        ) else 0

        aadhaar_score = 100 if (
            extracted["aadhaar"]
            == customer["aadhaar"]
        ) else 0

        return round(

            name_score*0.2 +
            pan_score*0.4 +
            aadhaar_score*0.4

        ,2)


class IdentityVerificationAgent:

    def run(self,extracted,customer):

        score = 0

        if extracted["name"] == customer["name"]:
            score += 40

        if extracted["pan"] == customer["pan"]:
            score += 30

        if extracted["aadhaar"] == customer["aadhaar"]:
            score += 30

        return score


class FinancialProfilingAgent:

    def run(
        self,
        customer_id,
        transactions_df
    ):

        txns = transactions_df[
            transactions_df["customer_id"]
            == customer_id
        ]

        return txns["amount"].mean()


class AMLScreeningAgent:

    def run(
        self,
        customer_name,
        sanctions_df
    ):

        if customer_name in sanctions_df["name"].values:
            return 0

        return 100


class RiskScoringAgent:

    def run(
        self,
        identity,
        financial,
        aml
    ):

        financial_score = min(
            financial/1000,
            100
        )

        score = (

            identity*0.4 +
            financial_score*0.3 +
            aml*0.3

        )

        return round(score,2)


class HumanReviewAgent:

    def run(self,risk_score):

        if risk_score >= 80:
            return "APPROVED"

        elif risk_score >= 60:
            return "REVIEW"

        return "ESCALATE"


class ExplainabilityAgent:

    def run(
        self,
        extracted,
        customer,
        aml,
        financial
    ):

        reasons = []

        if extracted["pan"] == customer["pan"]:
            reasons.append(
                "PAN Matched"
            )

        if extracted["aadhaar"] == customer["aadhaar"]:
            reasons.append(
                "Aadhaar Matched"
            )

        if aml == 100:
            reasons.append(
                "AML Clear"
            )

        if financial > 50000:
            reasons.append(
                "Healthy Financial Profile"
            )

        return reasons


class KYCSummaryAgent:

    def run(
        self,
        customer,
        risk,
        decision,
        reasons
    ):

        return f"""
Customer: {customer['name']}

Risk Score: {risk}

Decision: {decision}

Reasons:
{','.join(reasons)}
"""


class AgentMessageBus:

    def run(
        self,
        sender,
        receiver,
        message
    ):

        return {

            "sender":sender,
            "receiver":receiver,
            "message":message

        }