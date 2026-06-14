import streamlit as st
import sys
import os

# src folder add to path
sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            "..",
            "src"
        )
    )
)

from rag_chain import ask_medical_question
from load_db import vectorstore

st.title("💬 AI Medical Chatbot")

# Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

query = st.text_area(
    "Describe your symptoms"
)

if st.button("Ask"):

    answer = ask_medical_question(
        query,
        vectorstore
    )

    st.session_state.messages.append(
        {
            "question": query,
            "answer": answer
        }
    )

# Display Chat History
for msg in st.session_state.messages:

    st.markdown("### 🧑 User")
    st.write(msg["question"])

    st.markdown("### 🩺 Assistant")
    st.write(msg["answer"])