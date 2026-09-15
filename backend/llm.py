import os
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()


def get_api_key():
    """Retrieve API key from environment variable or Streamlit secrets."""
    api_key = os.getenv("GOOGLE_API_KEY")
    if api_key:
        return api_key.strip()

    try:
        if "GOOGLE_API_KEY" in st.secrets:
            return st.secrets["GOOGLE_API_KEY"].strip()
    except Exception:
        pass

    return None


def ask_ai(prompt: str) -> str:
    api_key = get_api_key()

    if not api_key:
        return (
            "⚠️ **API Key Missing**: `GOOGLE_API_KEY` was not found.\n\n"
            "If you are running on **Streamlit Cloud**, please add your Gemini API key in:\n"
            "**Manage app (lower right) → Settings (⋮) → Secrets**:\n\n"
            "```toml\n"
            "GOOGLE_API_KEY = \"your_gemini_api_key_here\"\n"
            "```"
        )

    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"⚠️ **AI Error**: {str(e)}"