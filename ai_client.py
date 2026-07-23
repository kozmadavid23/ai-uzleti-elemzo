"""
ai_client.py
------------
Vékony wrapper a Google Gemini API köré. Ezt a fájlt nem kell
módosítani - a main.py és a prompt_lab.py ezt hívja.

A thin wrapper around the Google Gemini API. You shouldn't need
to modify this file - main.py and prompt_lab.py call into it.

Ingyenes API kulcs igényléséhez: https://aistudio.google.com/app/apikey
(Nem kell hozzá bankkártya.)

Get a free API key here: https://aistudio.google.com/app/apikey
(No credit card required.)
"""

import os
from google import genai
from dotenv import load_dotenv

# Betölti a .env fájlban lévő GEMINI_API_KEY változót.
load_dotenv()

MODEL_NAME = "gemini-flash-latest"


def get_client() -> genai.Client:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "Nem található GEMINI_API_KEY. Másold le a .env.example fájlt "
            "'.env' néven, és illeszd be bele a saját, ingyenes API kulcsodat.\n"
            "(No GEMINI_API_KEY found. Copy .env.example to '.env' and add "
            "your own free API key.)"
        )
    return genai.Client(api_key=api_key)


def ask_gemini(prompt: str, model: str = MODEL_NAME) -> str:
    """Elküld egy promptot a Gemini modellnek, és visszaadja a válasz szövegét."""
    client = get_client()
    response = client.models.generate_content(
        model=model,
        contents=prompt,
    )
    return response.text
