from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

from src.config.llm import get_llm
from src.tools.extract_key_points import extract_key_points


def get_analysis_agent() -> AgentExecutor:
    """
    Analysis Agent
    - Analyzes research content
    - Extracts insights, risks, and opportunities
    """

    llm = get_llm()
    tools = [extract_key_points]

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are an expert analysis agent. "
                "Analyze the input and extract insights, risks, and opportunities. "
                "Use tools only when they add value. "
                "Always return a clear analytical summary.",
            ),
            ("human", "{input}"),
            MessagesPlaceholder("agent_scratchpad"),
        ]
    )

    agent = create_tool_calling_agent(
        llm=llm,
        tools=tools,
        prompt=prompt,
    )

    return AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        return_intermediate_steps=False,
    )
