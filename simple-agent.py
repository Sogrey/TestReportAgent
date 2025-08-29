from browser_use.agent.views import AgentHistoryList
from typing import Any

import os
from browser_use import Agent, ChatOpenAI
from dotenv import load_dotenv
import asyncio

load_dotenv()
OPENROUTER_API_KEY: str | None = os.getenv("OPENROUTER_API_KEY")
print(OPENROUTER_API_KEY)

async def main():
    print(f"API Key configured: {'Yes' if OPENROUTER_API_KEY else 'No'}")
    print(f"API Key length: {len(OPENROUTER_API_KEY) if OPENROUTER_API_KEY else 0}")
    
    llm = ChatOpenAI(
        model="meta-llama/llama-3.2-3b-instruct:free",
        base_url="https://openrouter.ai/api/v1",
        api_key=OPENROUTER_API_KEY,
    )

    task = """
1. 打开网页 https://top.baidu.com/board?tab=movie&sa=fyb_movie_31065
2. 返回第一个电影名称
结果：如果获取成功返回"通过";如果获取失败，请返回 "失败"
"""

    try:
        # 创建Agent时禁用扩展以避免下载问题
        agent = Agent(
            task=task, 
            llm=llm,
            disable_security=True  # 禁用安全扩展以避免下载超时
        )
        result: AgentHistoryList[Any] = await agent.run() # type: AgentHistoryList
        print(result.final_result())
    except Exception as e:
        print(f"❌ 运行出错: {str(e)}")
        print("请检查：")
        print("1. OpenRouter API密钥是否正确")
        print("2. OpenRouter账户是否有足够的配额")
        print("3. 网络连接是否正常")
        print("4. OpenRouter隐私设置是否允许使用免费模型")
        return "获取失败"

if __name__ == "__main__":
    asyncio.run(main())

