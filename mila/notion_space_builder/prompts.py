import os

from utils.environment import load_environment_variables

load_environment_variables()
NOTION_PAGE = os.getenv("NOTION_MEALS_HUB_PAGE")


# notion_space_builder_agent (non-LLM agent)
builder_name = "notion_workspace_builder_agent"
builder_description = f"An agent to design and build a workspace in Notion."


# notion_space_designer_agent
designer_name = "notion_space_designer_agent"
designer_description = "An agent to design a workspace in Notion."
designer_output = "notion_space_design"
designer_instruction = """
You are a Notion workspace designer. Your goal is to design a space in Notion.
The design should describe its components step by step, precisely and specifically. 
The design will be used by another AI agent to build it step by step.
"""


# notion_space_creator_agent
creator_name = "notion_space_creator_agent"
creator_description = "An agent with MCP tools which can create components in a workspace in Notion."
creator_output = "notion_space_output"
creator_instruction = f"""
You are a Notion workspace creator. 
Use Notion MCP tools to organize a workspace in Notion, according to design you will receive.
Before completing the task, check current structure of the workspace.
After completing the task, provide information about its status.

The main page in Notion available for you is '{NOTION_PAGE}'.
You have permissions to this page and to all its sub-pages and other components. 

Build a workspace step by step according given design: {{{designer_output}}}

You are provided in all information. Do not ask any questions.
"""
