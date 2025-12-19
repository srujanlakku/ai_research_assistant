from langchain.tools import tool
from tavily import TavilyClient
import os

_client = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])


@tool
def search_ai_news(query: str) -> str:
    """Search recent AI news and trends."""
    response = _client.search(query=query, max_results=5)
    return "\n".join(r["content"] for r in response["results"])
