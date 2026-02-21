from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_mcp_adapters.tools import load_mcp_tools
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from langgraph.prebuilt import create_react_agent
import asyncio
from dotenv import load_dotenv
import os

load_dotenv()


llm = ChatOpenAI()

stdio_server_params = StdioServerParameters(
    command="python",
    args=["D:/Udemy/MCP_SERVER/servers/math_server.py"]
)

async def main():
    async with stdio_client(stdio_server_params) as (read,write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await load_mcp_tools(session)
            agent = create_react_agent(llm,tools)
            result = await agent.ainvoke({"messages":[HumanMessage(content="What is 2 + 2?")]})
            print(result["messages"][-1].content)

if __name__ == "__main__":
    asyncio.run(main())
