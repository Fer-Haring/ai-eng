import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.environ["NVIDIA_API_KEY"],
)

resp = client.chat.completions.create(
    model="qwen/qwen4-35b-a3b",
    messages=[
        {"role": "system", "content": "Eres un profe breve."},
        {"role": "user", "content": "¿Qué es un token en un LLM?"},
    ],
    temperature=0.5,
    max_tokens=1500,
)

print(resp.choices[0].message.content)
print("tokens:", resp.usage)


