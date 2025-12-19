from langchain.tools import tool


@tool
def extract_key_points(research_content: str) -> str:
    """
    Extract key trends, risks, and opportunities from research content.
    """
    return research_content
