import streamlit as st
import PIL.Image
from google import generativeai

# Setup
st.set_page_config(page_title="EE Numerical AI Agent")
st.title("⚡ EE Numerical AI Agent")

# Sidebar for API Key
api_key = st.sidebar.text_input("Enter your Gemini API Key", type="password")

# File Uploader
uploaded_file = st.file_uploader("Upload your circuit diagram or problem", type=["jpg", "png"])

question = st.text_input("Enter your numerical question:")

if st.button("Solve & Download"):
    if not api_key:
        st.error("Please enter your API Key")
    else:
        client = genai.Client(api_key=api_key)
        
        # Prepare content
        contents = [question]
        if uploaded_file:
            contents.append(PIL.Image.open(uploaded_file))
            
        # Get AI Response
        response = client.models.generate_content(model="gemini-1.5-flash", contents=contents)
        
        # Display Result
        st.markdown("### Solution:")
        st.write(response.text)
        
        # Download button
        st.download_button("Download Solution", response.text, file_name="solution.md")
# Add this temporary debugging block in your app.py before the API call
try:
    response = client.models.generate_content(...)
except Exception as e:
    st.error(f"Full Error Details: {e}")
    raise e # This keeps the traceback visible
