
import os

from openai import OpenAI


api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("OPENAI_API_KEY is not set.")

client = OpenAI(api_key=api_key)

def call_llm(prompt):
    response = client.chat.completions.create(
        model = "gpt-4o-mini",
        messages  = [
            {"role" : "user", "content" : prompt}
        ]
        )
    return response.choices[0].message.content

user_prompt = input("Enter your prompt for the LLM:")

result = call_llm(user_prompt)  

print("Response from the LLM:", result)
