from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_mcp_adapters.tools import load_mcp_tools
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
import asyncio
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI()

stdio_server_params = StdioServerParameters(
    command="python",
    args=["D:/Udemy/MCP_SERVER/servers/math_server.py"]
)

async def main():
    async with stdio_client(stdio_server_params) as (read,write):
        async with ClientSession[read_stream=read,write_stream=write] as session:
            await session.initialize()
            tools = await session.list_tools()
            print(tools)
if __name__=="__main__":
    asyncio.run(main())