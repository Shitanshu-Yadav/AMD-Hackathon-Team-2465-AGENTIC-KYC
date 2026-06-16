import pandas as pd

from agents import *


def run_kyc():

    customers_df = pd.read_csv(
        "data/bank_customers.csv"
    )

    kyc_df = pd.read_csv(
        "data/kyc_submissions.csv"
    )

    transactions_df = pd.read_csv(
        "data/transactions.csv"
    )

    sanctions_df = pd.read_csv(
        "data/sanction_list.csv"
    )

    extraction = DocumentExtractionAgent()
    resolution = CustomerResolutionAgent()
    identity = IdentityVerificationAgent()
    finance = FinancialProfilingAgent()
    aml = AMLScreeningAgent()
    risk = RiskScoringAgent()
    review = HumanReviewAgent()
    explain = ExplainabilityAgent()
    summary = KYCSummaryAgent()
    bus = AgentMessageBus()

    results = []

    for _, kyc in kyc_df.iterrows():

        customer = customers_df[
            customers_df["customer_id"]
            == kyc["customer_id"]
        ].iloc[0]

        extracted = extraction.run(kyc)

        match_score = resolution.run(
            extracted,
            customer
        )

        identity_score = identity.run(
            extracted,
            customer
        )

        financial_score = finance.run(
            customer["customer_id"],
            transactions_df
        )

        aml_score = aml.run(
            customer["name"],
            sanctions_df
        )

        risk_score = risk.run(
            identity_score,
            financial_score,
            aml_score
        )

        decision = review.run(
            risk_score
        )

        reasons = explain.run(
            extracted,
            customer,
            aml_score,
            financial_score
        )

        kyc_summary = summary.run(
            customer,
            risk_score,
            decision,
            reasons
        )

        results.append({

            "customer_id":
            customer["customer_id"],

            "risk_score":
            risk_score,

            "decision":
            decision,

            "reasons":
            "; ".join(reasons),

            "summary":
            kyc_summary

        })

    return pd.DataFrame(results)