# core/llm_factory.py
import os
import requests

def get_llm():
    """Return a local Ollama model wrapper that mimics the LangChain interface."""

    model = os.getenv("OLLAMA_MODEL", "mistral")

    class OllamaWrapper:
        def invoke(self, prompt: str) -> str:
            response = requests.post(
                "http://localhost:11434/api/generate",
                json={"model": model, "prompt": prompt, "stream": False}
            )
            if response.status_code == 200:
                data = response.json()
                return data.get("response", "")
            else:
                raise RuntimeError(f"Ollama error {response.status_code}: {response.text}")

    return OllamaWrapper()
