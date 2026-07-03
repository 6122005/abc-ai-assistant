# import os

# import google.generativeai as genai

# from dotenv import load_dotenv

# load_dotenv()

# genai.configure(
#     api_key=os.getenv("GOOGLE_API_KEY")
# )

# model = genai.GenerativeModel(
#     "gemini-2.5-flash"
# )


# def ask_ai(prompt: str):

#     response = model.generate_content(prompt)

#     return response.text.strip()

# import os
# import streamlit as st
# import google.generativeai as genai
# from dotenv import load_dotenv

# load_dotenv()

# api_key = os.getenv("GOOGLE_API_KEY")

# # Use Streamlit Secrets if .env is not available
# if not api_key:
#     api_key = st.secrets.get("GOOGLE_API_KEY")

# genai.configure(api_key=api_key)

# model = genai.GenerativeModel("gemini-2.5-flash")


# def ask_ai(prompt):
#     response = model.generate_content(prompt)
#     return response.text.strip()

import os
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    api_key = st.secrets.get("GOOGLE_API_KEY")

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")


def ask_ai(prompt):
    response = model.generate_content(prompt)
    return response.text.strip()