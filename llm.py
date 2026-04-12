#llm.py
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_mistralai import ChatMistralAI

load_dotenv()

def get_llm(provider="gemini"):
    if provider == "gemini":
        # api_key = os.getenv("GEMINI_02")
        api_key = os.getenv("GOOGLE_CLOUD")
        if not api_key: raise ValueError("gemini api key missing")
        return ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0, google_api_key=api_key)

    elif provider == "mistral":
        api_key = os.getenv("MISTRAL")
        if not api_key: raise ValueError("mistral api key missing")
        return ChatMistralAI(model="mistral-medium-latest", temperature=0, mistral_api_key=api_key)

    raise ValueError(f"Unsupported provider: {provider}")