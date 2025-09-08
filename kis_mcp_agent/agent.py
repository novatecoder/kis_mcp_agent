from google.adk.agents import Agent

from .prompt import agent_instruction
from .tools.tools import get_current_date, mcp_tools, search_tool


root_agent = Agent(
    model="gemini-2.5-flash",
    name="software_assistant",
    instruction=agent_instruction,
    tools=[get_current_date, mcp_tools],
)
