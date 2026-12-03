import streamlit as st
import requests

def chatbot(API_URL):
    st.subheader("💬 Farming Chatbot")
    query = st.text_input("Ask AgriGenie...")
    if st.button("Ask"):
        res = requests.post(f"{API_URL}/genai/chat", json={"query": query})
        st.success(res.json()["answer"])