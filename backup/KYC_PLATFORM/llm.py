def generate_explanation(
    customer_name,
    decision,
    risk_level,
    fraud_risk
):

    if decision == "APPROVED":

        return (
            f"{customer_name}'s identity was "
            f"successfully verified using the "
            f"submitted PAN document. "
            f"Bank records matched the "
            f"customer profile without "
            f"discrepancies. "
            f"No significant fraud or "
            f"compliance concerns were "
            f"detected. "
            f"The customer is recommended "
            f"for KYC approval."
        )

    if decision == "REJECTED":

        return (
            f"{customer_name} was identified "
            f"as a high-risk customer during "
            f"verification. Compliance checks "
            f"indicated policy violations. "
            f"The account does not satisfy "
            f"banking requirements. "
            f"KYC is recommended for rejection."
        )

    return (
        f"The customer profile contains "
        f"inconsistencies requiring further "
        f"review. Automated verification "
        f"could not confidently validate "
        f"all submitted information. "
        f"A bank officer should manually "
        f"verify the case. "
        f"The request has been escalated."
    )