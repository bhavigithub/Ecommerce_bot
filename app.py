import streamlit as st
from google import genai
import os

from prompts import SYSTEM_PROMPT
from response_guard import is_question_allowed

# -----------------------------
# Set up Google GenAI client
# -----------------------------
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable is not set!")

client = genai.Client(api_key=api_key)

# -----------------------------
# Streamlit app configuration
# -----------------------------
st.set_page_config(
    page_title="E-Commerce Return & Refund Explainer Bot",
    page_icon="🛒",
    layout="centered"
)

st.title("🛒 E-Commerce Return & Refund Explainer Bot")
st.write("Ask questions related to return, refund, or replacement policies.")

# -----------------------------
# User input
# -----------------------------
question = st.text_input("Enter your question:")

if st.button("Get Answer"):
    if not question.strip():
        st.warning("Please enter a question.")
    elif not is_question_allowed(question):
        st.error("This question is outside the supported policy scope.")
    else:
        with st.spinner("Generating response..."):
            try:
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=SYSTEM_PROMPT + "\nUser Question: " + question
                )
                st.success("Answer")
                st.write(response.text)
            except Exception as e:
                st.error(f"Error: {e}")
