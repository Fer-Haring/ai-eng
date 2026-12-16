import os

from openai import OpenAI
from dotenv import load_dotenv
load_dotenv(override=True)

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.environ["NVIDIA_API_KEY"],
)
messages = [{"role": "system", "content": "You are a helpful assistant."}]

while True:
    user_text = input("You: ").strip()
    if user_text.lower() in {"exit", "quit"}:
        break
    if not user_text:
        continue

    messages.append({"role": "user", "content": user_text})
    try:
        response = client.chat.completions.create(
            model="qwen/qwen4-35b-a3b",
            messages=messages,
        )
        assistant_text = response.choices[0].message.content or ""
        messages.append({"role": "assistant", "content": assistant_text})
        print(f"Assistant: {assistant_text}")
    except Exception as e:
        messages.pop()  # Remove the message that did not receive a response.
        print(f"Error: {e}")
