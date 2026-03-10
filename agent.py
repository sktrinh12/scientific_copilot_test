from langgraph.prebuilt import create_react_agent
from langchain_ollama import ChatOllama
from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio


llm = ChatOllama(model="mistral:latest", temperature=0)

SYSTEM_PROMPT = """
You are a scientific assistant. Use the provided database tools. Only write SQLite-compatible queries. Use LIMIT 10 for all SELECT statements. If you do not know the answer, you MUST call the query_data tool. Do not apologize for not knowing; just use the tool
"""


async def get_agent():
    # Connect to MCP Server via stdio
    client = MultiServerMCPClient(
        {
            "scientific_db": {
                "command": "python",
                "args": ["mcp_server.py"],
                "transport": "stdio",
            }
        }
    )

    mcp_resources = await client.get_resources()  # Fetch the schema resource
    # Auto-load tools from the server (No manual tool definitions needed!)
    mcp_tools = await client.get_tools()

    resource_info = []
    for r in mcp_resources:
        # Check for common MCP attribute names
        uri = getattr(r, "uri", None) or getattr(r, "id", "Unknown")
        name = getattr(r, "name", None) or getattr(r, "description", "Data Resource")
        resource_info.append(f"- {uri}: {name}")

    resource_list = (
        "\n".join(resource_info) if resource_info else "No static resources found."
    )

    full_prompt = f"""{SYSTEM_PROMPT}
    
    Available Data Resources:
    {resource_list}
    """
    agent = create_react_agent(llm, mcp_tools, prompt=full_prompt)

    agent.mcp_client = client
    return agent
