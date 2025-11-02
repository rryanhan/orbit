import os
from langchain.llms import HuggingFaceHub

# Modular LLM factory to easily swap out LLMs in the future
def get_llm():
    """Return the HF Minstral model as LangChain LLM"""
    return HuggingFaceHub(
        repo_id=os.getenv("HF_MODEL", "minstralai/Mistral-7B-Instruct"),
        model_kwargs={"temperature": float(os.getenv("MODEL_TEMP", 0.2))}
    )