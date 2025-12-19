from langchain.tools import tool
from src.config.llm import get_llm


@tool
def summarize_text(text: str) -> str:
    """Summarize long research text."""
    llm = get_llm()
    return llm.invoke(f"Summarize the following:\n{text}").content
