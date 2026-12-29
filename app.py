import streamlit as st
import os
from dotenv import load_dotenv
from google import genai
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
st.title("AI Text Summarizer")
st.write("Paste your text below and get a summary in 3 bullet points.")
text = st.text_area("Enter your text:", height=200)
if st.button("Summarize"):
    if text:
        prompt = f"Summarize this textin 3 bullet points:\n\n{text}"
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )
        st.subheader("Summary:")
        st.write(response.text)
    else:
        st.warning("Please enter some text first.")