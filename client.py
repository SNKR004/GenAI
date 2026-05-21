from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_ollama import ChatOllama
import asyncio

async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["mathserver.py"],
                "transport": "stdio"
            },
            "weather": {
                "url": "http://127.0.0.1:8000/mcp",
                "transport": "streamable_http"
            }
        }
    )

    tools = await client.get_tools()
    print(tools)

    model = ChatOllama(model="qwen2.5")

    agent = create_agent(model=model, tools=tools)

    math_resp = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "What's (3+5)*12?"
                }
            ]
        }
    )

    print("Math response:", math_resp["messages"][-1].content)

    weather_resp = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "What's the weather like in Kakinada?"
                }
            ]
        }
    )

    print("Weather response:", weather_resp["messages"][-1].content)

asyncio.run(main())