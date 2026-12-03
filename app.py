import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.title("🌱 AgriGenie - Smart Farming Assistant")

# Farmer Profile
st.sidebar.header("👨‍🌾 Farmer Profile")
name = st.sidebar.text_input("Name")
location = st.sidebar.text_input("Location")
crop = st.sidebar.text_input("Crop") 
if st.sidebar.button("Save Profile"):
    requests.post(f"{API_URL}/auth/register", json={
        "name": name, "location": location, "crop": crop
    })
    st.sidebar.success("Profile saved!")

# Upload Image
st.title("Crop Image Analyzer")

uploaded_file = st.file_uploader("Upload an image", type=["jpg", "png", "jpeg"])

if uploaded_file:
    # Save the uploaded file temporarily
    with open("temp_upload.jpg", "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Send to FastAPI endpoint
    res = requests.post(
        "http://127.0.0.1:8000/vision/analyze",
        files={"file": open("temp_upload.jpg", "rb")}
    )

    # Display human-readable response
    st.text(res.text)
# Chatbot
st.title("AgriGenie - Gemini Chat")

prompt = st.text_area("Enter your prompt here:")

if st.button("Get Recommendation"):
    if not prompt:
        st.warning("Please enter a prompt.")
    else:
        try:
            # Use the API_URL variable consistently
            res = requests.post(f"{API_URL}/genai/chat", json={"prompt": prompt})

            # Ensure we can handle non-JSON responses
            try:
                res_json = res.json()
            except ValueError:
                st.error(f"Response is not valid JSON:\n{res.text}")
                res_json = None

            if res_json:
                if "answer" in res_json:
                    st.write("*Gemini Response:*")
                    st.write(res_json["answer"])
                elif "error" in res_json:
                    st.error(f"Error from server: {res_json['error']}")
                else:
                    st.error("Unknown response structure from server.")
        except requests.exceptions.RequestException as e:
            st.error(f"Request failed: {e}")