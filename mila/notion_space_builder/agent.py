import logging
import os

from google.adk import Agent
from google.adk.agents import SequentialAgent

from utils.environment import load_environment_variables
from utils.mcp_toolsets import get_notion_mcp_agent
from utils.models_configuration import model_gemini_25_pro
from utils.prompts_utils import simple_session_testing
import mila.notion_space_builder.prompts as prompts

load_environment_variables()
NOTION_TOKEN = os.getenv("NOTION_PLANNER_HUB_TOKEN")

notion_mcp_toolset = get_notion_mcp_agent(NOTION_TOKEN)

notion_space_creator_agent = Agent(
    name=prompts.creator_name,
    model=model_gemini_25_pro,
    description=prompts.creator_description,
    instruction=prompts.creator_instruction,
    tools=[notion_mcp_toolset],
    output_key=prompts.creator_output
)

notion_space_designer_agent = Agent(
    name=prompts.designer_name,
    model=model_gemini_25_pro,
    description=prompts.designer_description,
    instruction=prompts.designer_instruction,
    output_key=prompts.designer_output
)

notion_space_builder_agent = SequentialAgent(
    name=prompts.builder_name,
    description=prompts.builder_description,
    sub_agents=[
        notion_space_designer_agent,
        notion_space_creator_agent
    ]
)

root_agent = notion_space_builder_agent
logging.info(f"✅ {root_agent.name} defined.")


if __name__ == "__main__":
    import asyncio

    queries = [
        "Design and build a simple workspace in Notion for planning daily meals. It should be as simple as possible"
    ]
    asyncio.run(simple_session_testing(
        agent=root_agent,
        queries=queries)
    )
