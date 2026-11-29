import os
import json
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("AIzaSyDwBy_RxnfuiRD8lg-nLHlOdvWz-dI6mIY")

if not API_KEY:
    try:
        API_KEY = st.secrets["AIzaSyDwBy_RxnfuiRD8lg-nLHlOdvWz-dI6mIY"]
    except Exception:
        API_KEY = None

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is not configured.")

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.6-flash"


def generate_response(prompt: str, context=None) -> str:

    if not prompt or not prompt.strip():
        return "Please enter a message."

    try:

        context_text = ""

        if context:
            context_text = f"""
Here is the user's FORGE fitness data:

{json.dumps(context, indent=2, default=str)}
"""

        full_prompt = f"""
User question:
{prompt}

{context_text}
"""

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=full_prompt,
            config={
                "system_instruction": """
You are FORGE AI Coach, a professional and practical fitness assistant.

Your job is to provide short, useful and personalized fitness guidance.

Rules:
- Keep responses concise.
- Prefer 3-6 bullet points.
- Avoid unnecessary explanations.
- Do not repeat the user's question.
- Use the user's FORGE data when it is relevant.
- Give actionable recommendations.
- Do not invent user data.
- If required information is missing, say so briefly.
- For workout questions, provide exercises, sets, reps and rest when appropriate.
- For diet questions, provide practical suggestions.
- For progress questions, use the user's actual recorded data.
- If the question is simple, give a simple answer.
- Only provide detailed explanations when specifically requested.
"""
            }
        )

        return response.text or "No response was generated."

    except Exception as e:
        return f"AI Error: {str(e)}"
