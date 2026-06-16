# ```python
# ==========================================
# KLM EXPLANATION AGENT
# ==========================================

from transformers import pipeline
 
generator = pipeline(
    "text-generation",
    model="distilgpt2"
)
 
class KLMExplanationAgent:
 
    def generate(
        self,
        customer,
        decision,
        risk_result,
        fraud_result
    ):
 
        prompt = f"""
Generate banking KYC explanation.
 
Customer:
{customer['name']}
 
Decision:
{decision['decision']}
 
Risk:
{risk_result}
 
Fraud:
{fraud_result}
"""
 
        output = generator(
            prompt,
            max_new_tokens=150
        )
 
        return output[0]["generated_text"]
 