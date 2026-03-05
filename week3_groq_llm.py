from groq import Groq
from dotenv import load_dotenv
import os

# Load API key from .env file
load_dotenv()

# Create Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Function to ask Groq
def ask_groq(system_prompt, user_message):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ],
        temperature=1,
        max_tokens=500
    )
    return response.choices[0].message.content

# Test with finance question
system = "You are an expert in banking. Answer precisely and concisely."
question = "what is savings account?"

response = ask_groq(system, question)
print("=== Groq AI Response ===")
print(response)