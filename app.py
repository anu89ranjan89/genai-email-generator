import os
import streamlit as st
import requests
import json

st.title("📧 AI Email Generator")

user_input = st.text_area("Enter your email request")
tone = st.selectbox(
    "Select Email Tone",
    ["Formal", "Friendly", "Urgent"]
)

# 🔑 YOUR API KEY HERE
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if st.button("Generate Email"):

    if user_input.strip() == "":
        st.warning("Please enter a request")
    else:

        prompt = f"""
You are a professional email writing assistant.

Write a {tone.lower()} email based on the request below.

Request: {user_input}

Rules:
- Include subject line
- Maintain {tone.lower()} tone
- Keep it structured, clear, and professioinal
"""

        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }

        data = {
            "model": "llama-3.1-8b-instant",
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }

        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers=headers,
            data=json.dumps(data)
        )

        if response.status_code == 200:
            result = response.json()
            email = result["choices"][0]["message"]["content"]

            st.success("Generated Email")
            st.write(email)
        else:
            st.error(f"Error: {response.status_code}")
            st.write(response.text)