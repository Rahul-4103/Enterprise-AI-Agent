import requests
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen3:4b"

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.1-flash-lite"
)

def generate_ollama_response(prompt: str) -> str:
    payload={
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "think": False,
        "options":{
            "temperature": 0.2,
            "num_predict": 250,
            "num_ctx": 2048
        }

    }
    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=500
    )
    response.raise_for_status()
    return response.json()["response"]

def generate_gemini_response(prompt: str) -> str:
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key or not api_key.strip():
        raise ValueError("API key missing.")

    client = genai.Client(api_key=api_key.strip())

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response")

    return response.text
def generate_response(prompt: str, provider: str = "ollama") -> str:

    providers = {
        "ollama": generate_ollama_response,
        "gemini": generate_gemini_response
    }

    if provider not in providers:
        raise ValueError("Unsupported AI Provider.")
    return providers[provider](prompt)
    