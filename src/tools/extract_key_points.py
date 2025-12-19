from langchain.tools import tool
from src.config.llm import get_llm


@tool
def extract_key_points(research_content: str) -> str:
    """
    Extract key points, risks, and opportunities from research content.
    """
    llm = get_llm()
    prompt = f"""
Extract the key points, risks, and opportunities from the following content.

Content:
{research_content}

Return a concise, structured analysis.
"""
    return llm.invoke(prompt)
