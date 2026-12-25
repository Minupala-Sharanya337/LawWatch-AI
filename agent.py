import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("Gemini API key was not found; check your .env file.")

client = genai.Client(api_key=api_key)

def test_gemini_connection():
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="Introduce yourself in one sentence.",
    )
    return response.text


if __name__ == "__main__":
    try:
        result = test_gemini_connection()
        print("Gemini API connection successful and response received:")
        print("Response:", result)
    except Exception as error:
        print("Error occurred while connecting to Gemini API:")
        print("Error:", error)
   