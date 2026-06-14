import streamlit as st

st.title("📷 Camera")

picture = st.camera_input(
    "Take Picture"
)

if picture:
    st.image(picture)