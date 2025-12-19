from src.agents.research_agent import get_research_agent
from src.agents.analysis_agent import get_analysis_agent


def _extract_output(result: dict) -> str:
    """
    Robustly extract the final text from any LangChain agent result.
    """
    if not result:
        return ""

    # Standard AgentExecutor output
    if "output" in result and result["output"]:
        return result["output"]

    # Some agents return final_answer
    if "final_answer" in result and result["final_answer"]:
        return result["final_answer"]

    # Tool / message based agents
    messages = result.get("messages")
    if messages:
        for msg in reversed(messages):
            if hasattr(msg, "content") and msg.content:
                return msg.content

    return ""


def run_pipeline(query: str) -> dict:
    research_agent = get_research_agent()
    analysis_agent = get_analysis_agent()

    # Step 1: Research
    research_result = research_agent.invoke({"input": query})
    research_output = _extract_output(research_result)

    # Step 2: Analysis
    analysis_result = analysis_agent.invoke({"input": research_output})
    analysis_output = _extract_output(analysis_result)

    return {
        "summary": research_output.strip(),
        "analysis": analysis_output.strip(),
    }
