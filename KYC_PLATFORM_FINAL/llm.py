from openai import OpenAI
import re

client = OpenAI(
    base_url="http://localhost:8000/v1",
    api_key="EMPTY"
)


def generate_explanation(
    customer_name,
    decision,
    verification_score,
    risk_level,
    fraud_score,
    pep,
    sanctioned,
    total_credit,
    total_debit,
    behavior_score
):

    prompt = f"""
    /no_think

    You are a Senior Banking Compliance Officer.

    Return ONLY the final compliance summary.

    Maximum 6 professional sentences.


    Customer Name: {customer_name}
    Verification Score: {verification_score}/100
    Risk Level: {risk_level}
    Fraud Score: {fraud_score}/100
    PEP Status: {pep}
    Sanctioned Status: {sanctioned}
    Total Credit: {total_credit}
    Total Debit: {total_debit}
    Behavior Score: {behavior_score}/100
    Decision: {decision}
    """

    response = client.chat.completions.create(
        model="Qwen/Qwen3-8B",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.1,
        max_tokens=600
    )

    output = response.choices[0].message.content

    output = re.sub(
        r"<think>.*?</think>",
        "",
        output,
        flags=re.DOTALL
    ).strip()

    return output