from google import genai
from dotenv import load_dotenv
import os

# Load API key from .env file
load_dotenv()

# Configure Gemini with API key
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# Function to ask Gemini
def ask_gemini(system_prompt, user_message):
    prompt = f"{system_prompt}\n\n{user_message}"
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt
    )
    return response.text

# Test with finance question
system = "You are an expert in banking. Answer precisely and concisely."
question = "Explain Basel III capital requirements in 3 bullet points."

response = ask_gemini(system, question)
print("=== Gemini Response ===")
print(response)