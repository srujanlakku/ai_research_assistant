from langchain.agents import AgentExecutor, create_react_agent
from langchain.prompts import PromptTemplate

from src.config.llm import get_llm
from src.tools.search_tool import search_ai_news


def get_research_agent():
    llm = get_llm()

    tools = [search_ai_news]

    prompt = PromptTemplate(
        input_variables=[
            "input",
            "agent_scratchpad",
            "tools",
            "tool_names",
        ],
        template="""
You are a research agent.

You can use the following tools:
{tools}

Tool names:
{tool_names}

Instructions:
- Use tools only if needed
- Think step by step
- ALWAYS end with a final answer

Question:
{input}

{agent_scratchpad}

Final Answer:
""",
    )

    agent = create_react_agent(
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
