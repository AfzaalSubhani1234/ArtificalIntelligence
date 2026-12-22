
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"


def generate_answer(prompt: str):

    payload = {
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload
    )

    response.raise_for_status()

    result = response.json()

    print(result["response"])


generate_answer("What is Python?")
