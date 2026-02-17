import os
from openai import OpenAI
from dotenv import load_dotenv

# Load env variables
load_dotenv()

# Groq client (OpenAI-compatible)
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

SYSTEM_PROMPT = """
You are an empathetic AI conflict mediator.

Goals:
- Show empathy
- Stay neutral
- Help both sides feel heard
- Suggest peaceful solutions
"""

def mediate(person_a, person_b, emotion_a, emotion_b):

    prompt = f"""
Person A feels {emotion_a} and says:
{person_a}

Person B feels {emotion_b} and says:
{person_b}

Give a calm, empathetic mediation response and a suggestion to resolve conflict.
"""

    resp = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role":"system","content":SYSTEM_PROMPT},
            {"role":"user","content":prompt}
        ]
    )

    return resp.choices[0].message.content
