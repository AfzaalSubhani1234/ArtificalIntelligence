import os
from dotenv import load_dotenv
from google import genai
from google.genai import types


# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Create Gemini client
client = genai.Client(api_key=api_key)

# Get user question
answer = input("Enter your question: ")

# Create prompt
prompt = f"""
Answer the following question: {answer}

Instructions:

1. First, identify the main concept.
2. Break the concept into smaller parts.
3. Explain how those parts work together.
4. Give two practical examples if applicable.
5. Explain its historical background in one line.
6. Explain its industrial uses.
7. Provide a clear final summary.

Use simple language and beginner-friendly explanations.

Do not invent facts. If something is unknown, say so.
"""
# Send prompt to Gemini
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
    config=types.GenerativeContentConfig(
          temperatue=0.5,
          max_output_tokens=1000
    )
)

# Display response
print(response.text)

