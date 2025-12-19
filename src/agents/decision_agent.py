from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder

from src.config.llm import get_llm
from src.tools.decision_tool import generate_business_decisions


def get_decision_agent():
    llm = get_llm(force="groq")

    tools = [generate_business_decisions]

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "You generate business decisions from analysis."),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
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
    )
