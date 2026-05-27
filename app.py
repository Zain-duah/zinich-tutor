import os
import base64
import io
import streamlit as st
from groq import Groq
from pathlib import Path

st.markdown("""
<style>
    div[data-testid="stChatInput"] textarea {
        border-radius: 24px !important;
    }
    div[data-testid="stChatInput"] > div {
        border-radius: 24px !important;
        border: 1.5px solid #d0d0d0 !important;
    }
    div[data-testid="stChatInput"] > div:focus-within {
        border-color: #4a90e2 !important;
        box-shadow: 0 0 0 2px rgba(74,144,226,0.15) !important;
    }
</style>
""", unsafe_allow_html=True)

api_key = os.environ.get("GROQ_API_KEY")
if not api_key:
    st.error("GROQ_API_KEY is not set.")
    st.stop()

client = Groq(api_key=api_key)

st.title("Zinich LM Assistant")
st.caption("For Ghanaian SHS Syllabus")
st.write("Ask any question based on the new GES syllabus!")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if message.get("image"):
            img_bytes = base64.b64decode(message["image"])
            st.
