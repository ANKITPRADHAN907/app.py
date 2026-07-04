import streamlit as st
import PIL.Image
from google import genai  # Use this new import

st.set_page_config(page_title="EE Numerical AI Agent")
st.title("⚡ EE Numerical AI Agent")

# Sidebar for API Key
api_key = st.sidebar.text_input("Enter your Gemini API Key", type="password")

# 1. Initialize client ONLY if the key is provided
client = None
if api_key:
    client = genai.Client(api_key=api_key)

# File Uploader
uploaded_file = st.file_uploader("Upload your circuit diagram or problem", type=["jpg", "png"])
question = st.text_input("Enter your numerical question:")

if st.button("Solve & Download"):
    if not api_key or not client:
        st.error("Please enter your API Key in the sidebar first.")
    else:
        # 2. Now 'client' is defined, we can use it
        contents = [question]
        if uploaded_file:
            contents.append(PIL.Image.open(uploaded_file))
            
        try:
            response = client.models.generate_content(
                model="gemini-1.5-flash", 
                contents=contents
            )
            st.markdown("### Solution:")
            st.write(response.text)
            st.download_button("Download Solution", response.text, file_name="solution.md")
        except Exception as e:
            st.error(f"Error during API call: {e}")
try:
            # UPDATE THIS LINE to a supported model
            response = client.models.generate_content(
                model="gemini-2.5-flash", 
                contents=contents
            )
            st.markdown("### Solution:")
            st.write(response.text)
            st.download_button("Download Solution", response.text, file_name="solution.md")
