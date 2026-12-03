import streamlit as st
import requests

def upload_section(API_URL):
    st.subheader("📸 Upload Soil/Crop Image")
    file = st.file_uploader("Choose image", type=["jpg","png"])
    if file:
        files = {"file": file.getvalue()}
        res = requests.post(f"{API_URL}/vision/analyze", files=files)
        st.json(res.json())