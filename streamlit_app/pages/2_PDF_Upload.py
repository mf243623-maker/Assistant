import streamlit as st

st.title("📄 Upload Medical PDF")

pdf = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if pdf:
    st.success("PDF Uploaded")