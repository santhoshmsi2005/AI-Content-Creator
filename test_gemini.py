import os

from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Explain Generative AI in simple words."
    )

    print(response.text)

except errors.ServerError as error:
    print("Gemini server is temporarily unavailable.")
    print("Please try again later.")
    print("Error:", error)

except errors.APIError as error:
    print("Gemini API error:", error)