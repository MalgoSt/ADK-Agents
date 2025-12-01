import os

from utils.environment import load_environment_variables

load_environment_variables()
NOTION_PAGE = os.getenv("NOTION_MEALS_HUB_PAGE")


space_organizer_agent_name = "notion_space_organizer_agent"
space_organizer_agent_description = f"An agent to deal with {NOTION_PAGE} in Notion."
space_organizer_agent_instruction = f"""
You are a helpful assistant to manage {NOTION_PAGE} in Notion. 
Use Notion MCP tools to complete user's commands.
If the command is unclear, ask about explanation.
After completing the task, provide information about its status.

The main page in Notion available for you is '{NOTION_PAGE}'.
You have permissions to this page and to all its sub-pages and other components. 
"""
