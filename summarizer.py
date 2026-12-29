import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
text = input("Enter your text:")
prompt = f"Summarise this text in 3 bullet points:\n\n{text}"
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)
print("\nSummary:")
print(response.text)