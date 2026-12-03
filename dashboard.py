import streamlit as st

def show_dashboard(data):
    st.subheader("📊 Farming Dashboard")
    st.write("Irrigation Schedule:", data.get("irrigation", "N/A"))
    st.write("Fertilizer Plan:", data.get("fertilizer", "N/A"))
    st.write("Yield Projection:", data.get("yield", "N/A"))