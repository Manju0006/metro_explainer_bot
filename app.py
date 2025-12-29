import streamlit as st
import os
from google import genai

st.set_page_config(page_title="Metro Rail Explainer Bot")

st.title("🚇 Metro Rail Passenger Guidance & Operations Explainer Bot")

SYSTEM_PROMPT = """
You explain metro rail passenger procedures only.
Do NOT sell tickets.
Do NOT give real-time schedules.
Explain rules, processes, and safety clearly.
"""

client = genai.Client(
    api_key=os.getenv("AIzaSyDsDlpLBgG0z7MS5YOwxh4F1krKVoxhV1s")
)

question = st.text_input("Ask your question:")

if question:
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[
            {"role": "system", "parts": [{"text": SYSTEM_PROMPT}]},
            {"role": "user", "parts": [{"text": question}]}
        ]
    )

    st.write(response.text)
