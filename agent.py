from browser_use.agent.views import AgentHistoryList


from browser_use.agent.views import AgentHistoryList


from typing import Any


import os
from browser_use import Agent, ChatOpenAI
from dotenv import load_dotenv
import asyncio

OPENROUTER_API_KEY: str | None = os.getenv("OPENROUTER_API_KEY")

load_dotenv()

async def testingAgent(task):
    llm = ChatOpenAI(
        model="meta-llama/llama-3.2-3b-instruct:free",
        base_url="https://openrouter.ai/api/v1",
        api_key=OPENROUTER_API_KEY,
        )

    agent = Agent(task=task, llm=llm)
    result: AgentHistoryList[Any] = await agent.run() # type: AgentHistoryList
    print(result.final_result())
    return result.final_result()


