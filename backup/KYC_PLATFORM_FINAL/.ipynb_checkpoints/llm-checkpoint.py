from openai import OpenAI
import re

client = OpenAI(
    base_url="http://localhost:8000/v1",
    api_key="EMPTY"
)

def generate_explanation(...):

    response = client.chat.completions.create(
        model="Qwen/Qwen3-8B",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_tokens=300
    )

    output = response.choices[0].message.content

    # Remove Qwen thinking block
    output = re.sub(
        r"<think>.*?</think>",
        "",
        output,
        flags=re.DOTALL
    ).strip()

    return output