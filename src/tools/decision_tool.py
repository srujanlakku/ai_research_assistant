from langchain.tools import tool
from src.config.llm import get_llm


@tool
def generate_business_decisions(analysis: str) -> str:
    """Generate business recommendations from analysis."""
    llm = get_llm()
    prompt = (
        "Based on the following analysis, produce:\n"
        "1. Business impact\n"
        "2. Risks\n"
        "3. Recommended actions\n\n"
        f"{analysis}"
    )
    return llm.invoke(prompt).content
